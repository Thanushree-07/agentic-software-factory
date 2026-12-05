
from groq import Groq
from core.tools import make_tools,TOOL_SCHEMAS
import json
import os
class Agent:
    def __init__(self,name,role,system_prompt,tool_names=None,root="workspace/app",model="openai/gpt-oss-120b", max_steps=20):
        self.name=name
        self.role=role
        self.system_prompt=system_prompt
        self.client=Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.tool_names = tool_names or []
        self.root = root
        self.model = model
        self.max_steps=max_steps

    def log(self,entry):
        os.makedirs("logs",exist_ok=True)
        with open(f"logs/{self.name}.jsonl","a",encoding="utf-8")as f:
            f.write(json.dumps(entry,default=str)+"\n")


    def run(self,user_input):
        messages=[
            {
                "role":"system",
                "content":self.system_prompt
            },
            {
                "role":"user",
                "content":user_input
            }

        ]

        if not self.tool_names:
        
            response=self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.2,
                

            )
            text= response.choices[0].message.content
            self.log({"final": text})
            return text
        func=make_tools(self.root)
        schemas=[]
        for i in self.tool_names:
            schemas.append(TOOL_SCHEMAS[i])
        for i in range(1,self.max_steps+1):
            try:
                msg=self.client.chat.completions.create(
                    model=self.model,
                    messages=messages,
                    tools=schemas,
                    temperature=0.2,

                ).choices[0].message
            except Exception as e:
                self.log({"step": i, "api_error": str(e)})
                continue

            if not msg.tool_calls:
                self.log({"step":i,"final":msg.content})
                return msg.content or "(no reply)"
            messages.append(msg)
            for call in msg.tool_calls:
                name=call.function.name
                args=None
                try:

                    args=json.loads(call.function.arguments)
                    if name not in self.tool_names:
                        result=f"error"
                    else:
                        result=func[name](**args)
                except Exception as e:
                    result = f"Tool error: {e}"

                print(f"[{self.name}] step {i}: {name} {args}")
                self.log({"step":i, "tool": name, "args": args,
                           "result": str(result)[:500]})
                messages.append({
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": str(result),
                })

        return "STOPPED: step limit reached"
