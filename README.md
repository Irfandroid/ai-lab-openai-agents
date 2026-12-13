# OpenAI Agents SDK

A tool-using agent with an input guardrail that trips before the model runs.

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py          # http://127.0.0.1:8797
pytest -q
```

## What it shows

- Real Agent, function_tool, and Runner.run.
- Weather tool answers from a small station table.
- Input guardrail blocks prompt-injection patterns.
- Tests point the SDK at a local mock endpoint.

## Result

| Metric | Value |
|---|---|
| Runner | Runner.run |
| Tool | get_weather |
| Guardrail | input tripwire |
| Model | local endpoint |

Part of [AI Portfolio Lab](https://github.com/Irfandroid/ai-portfolio-lab). MIT licensed.
