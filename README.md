# Agentic Software Factory

A multi-agent system that turns a one-line app idea into working, tested Python code. Specialized AI agents handle requirements, design, coding, testing and debugging, and an orchestrator connects them.

The core agent loop is adapted from my Project 1: [link to Project 1 repo]

Demo video: [link]

## How it works

```
Idea -> Requirements -> Design -> Coder -> Tester -> pytest check
                                                        |
                                              fail -> Debugger -> pytest (max 3 attempts)
                                                        |
                                                      pass -> done
```

| Agent | Input | Output | Tools |
|---|---|---|---|
| Requirements | One-line idea | `spec.md` (overview, requirements) | none |
| Design | Spec | `design.md` (files, functions, storage, how to run) | none |
| Coder | Spec + design | App files in `workspace/app/` | read, list, edit, run |
| Tester | Spec, design, code | `test_app.py` + report | read, list, edit, run |
| Debugger | pytest failure output | Fixed code | read, list, edit, run |

The **orchestrator** (`factory.py`) is a plain Python script, not an AI. It passes each agent's output to the next one, runs pytest itself, and decides pass or fail from pytest's exit code rather than trusting the model's text.

## Design decisions

- **Built from scratch, no frameworks.** One reusable `Agent` class: same loop, different prompt, tools and model per agent.
- **ReAct-style tool loop.** The model requests a tool, the code runs it, and the result goes back until the model replies in plain text or hits `max_steps`.
- **Per-agent tool permissions.** Requirements and design agents get no tools.
- **Sandboxed file tools.** `safe_path` blocks any path outside `workspace/app/`.
- **Pytest is the source of truth.** The tester writes tests, but the pass/fail decision is made by real pytest.
- **Bounded loops.** Step limit per agent and a 3-attempt cap on the fix loop.
- **Error recovery.** Invalid tool calls and API errors are fed back to the model instead of crashing; rate limits are handled with waits.
- **Logging.** Every tool call is written to `logs/<agent>.jsonl`.

## Project structure

```
core/        Agent class and tools
agents/      One file per agent (prompt, tools, settings)
factory.py   Orchestrator
app.py       Streamlit UI
evaluate.py  Evaluation harness
workspace/   Output of the latest run
results/     Saved output and table from evaluation runs
logs/        Agent logs
```

## Setup

```
pip install groq python-dotenv pytest streamlit
```

Create a `.env` file (see `.env.example`):

```
GROQ_API_KEY=your_key_here
```

## Usage

Command line:
```
python factory.py "a simple calculator that does addition and subtraction"
```

Web UI:
```
streamlit run app.py
```

Evaluation harness:
```
python evaluate.py
```

## Evaluation

`evaluate.py` runs the factory on several app ideas and records results in `results/results.md`.

| Idea | Finished | Tests pass | Fix attempts | Time (s) |
|---|---|---|---|---|
| calculator | True | True | 0 | 225 |
| unit_converter | True | True | 0 | 287 |

The sample is small because the Groq free tier limits tokens per day. The debug loop was demonstrated separately by deliberately breaking `calculate()`: 3 tests failed, the debugger fixed it, and pytest then passed.

## Limitations

- `run_command` uses `shell=True`, so only the file tools are sandboxed, not shell commands.
- Tests are written by an AI, so a pass means "passed its own tests", not "is correct". Human review is still needed.
- Interactive code that uses `input()` is only partly tested.
- Generated designs sometimes differ from the code that is written.
- Small evaluation set, limited by free-tier quota.
- Each run overwrites `workspace/`.

## Future work

Documentation agent, reviewer agent, per-run folders, memory of past fixes, an LLM-based router, safer command execution.
