import os,json
import subprocess


def make_tools(root):
    root=os.path.abspath(root)
    os.makedirs(root,exist_ok=True)
    def safe_path(path):
        full=os.path.abspath(os.path.join(root,path))
        try:
            inside=os.path.commonpath([root,full])==root
        except ValueError:
            inside=False
        if not inside:
            raise ValueError(f"Path '{path}' is outside the workspace folder")
        return full
    def read_file(path):
        path=safe_path(path)
        try:
            with open(path,"r",encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            return f"coudnt open tthe file ,{e}"

    def list_files(path="."):
        try:
            path=safe_path(path)
            items=[]
            for i in sorted(os.listdir(path)):
                is_dir=os.path.is_dir(os.path.join(path,i))
                if i is is_dir:
                    items.append(i+"/")
                else:
                    items.append(i)
            return items
        except Exception as e:
            return f"error {e}"
    def edit_file(path,content):
        try:
            full = safe_path(path)
            folder = os.path.dirname(full)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(full, "w", encoding="utf-8") as f:
                f.write(content)
            return f"Wrote {path}"
        except Exception as e:
            return f"Error: could not write file: {e}"
    def run_command(command):
        try:
            r=subprocess.run(command,shell=True,capture_output=True,text=True,timeout=30,cwd=root,)
            return (r.stdout + r.stderr) or "(no output)"
        except subprocess.TimeoutExpired:
            return "Error: command timed out after 30 seconds"
        except Exception as e:
            return f"Error: {e}"
    return {
    "read_file": read_file,
    "list_files": list_files,
    "edit_file": edit_file,
    "run_command": run_command,
}
import os
import subprocess


def make_tools(root):
    """Create the 4 tool functions, all locked to one root folder."""
    root = os.path.abspath(root)
    os.makedirs(root, exist_ok=True)

    def safe_path(path):
        full = os.path.abspath(os.path.join(root, path))
        try:
            inside = os.path.commonpath([root, full]) == root
        except ValueError:
            inside = False
        if not inside:
            raise ValueError(f"Path '{path}' is outside the workspace folder")
        return full

    def read_file(path):
        try:
            with open(safe_path(path), "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            return f"Error: could not read file: {e}"

    def list_files(path="."):
        try:
            full = safe_path(path)
            items = []
            for name in sorted(os.listdir(full)):
                is_dir = os.path.isdir(os.path.join(full, name))
                items.append(name + "/" if is_dir else name)
            return "\n".join(items) or "(empty folder)"
        except Exception as e:
            return f"Error: {e}"

    def edit_file(path, content):
        try:
            full = safe_path(path)
            folder = os.path.dirname(full)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(full, "w", encoding="utf-8") as f:
                f.write(content)
            return f"Wrote {path}"
        except Exception as e:
            return f"Error: could not write file: {e}"

    def run_command(command):
        try:
            r = subprocess.run(
                command, shell=True, capture_output=True,
                text=True, timeout=30, cwd=root,
            )
            return (r.stdout + r.stderr) or "(no output)"
        except subprocess.TimeoutExpired:
            return "Error: command timed out after 30 seconds"
        except Exception as e:
            return f"Error: {e}"

    return {
        "read_file": read_file,
        "list_files": list_files,
        "edit_file": edit_file,
        "run_command": run_command,
    }


TOOL_SCHEMAS = {
    "read_file": {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read the contents of a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "path of the file to read"}
                },
                "required": ["path"],
            },
        },
    },
    "list_files": {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List all files in a folder",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "folder to list"}
                },
                "required": [],
            },
        },
    },
    "edit_file": {
        "type": "function",
        "function": {
            "name": "edit_file",
            "description": "Create a file or replace its ENTIRE contents. Send the full text.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "path of the file to write"},
                    "content": {"type": "string", "description": "full new content of the file"},
                },
                "required": ["path", "content"],
            },
        },
    },
    "run_command": {
        "type": "function",
        "function": {
            "name": "run_command",
            "description": "Run a command in the terminal and return its output",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {"type": "string", "description": "the command to run"}
                },
                "required": ["command"],
            },
        },
    },
}
