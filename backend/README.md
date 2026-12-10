# Backend: AG2 agents over AG-UI

`agent_server.py` (FastAPI, port 8651; the doc uses 8000) serves one AG-UI endpoint per agent, each an AG2 `Agent`
wrapped in `AGUIStream`.

| File | What |
|---|---|
| `agent_server.py` | `POST /default`: the agent for every page that shows only frontend code (`ADDED:`, no Vue page gives an AG2 agent). Mounts the page agents below. `GET /health` for `start-all.sh` and CI. |
| `pages/shared_state/agent.py` | Shared State page's `agent.py`, verbatim, at `/shared-state/chat`. `long_running_task.py`: the page's second block, kept as published, not served. |
| `pages/hitl/agent.py` | HITL Overview step 1 `agent.py`, verbatim, at `/hitl/chat`. `tools.py`: step 2 (interrupts), kept as published; its frontend is React only. |
| `pages/subagents/agent.py` | Sub-agents step 1 `agent.py` (`Agent.as_tool()`), verbatim, at `/subagents/chat`. |
| `pages/tool_rendering/agent.py` | Tool Call Rendering's backend block, verbatim; it imports modules the page never shows and builds no server, so it is not served. |

## Run

```bash
cp ../.env.example .env   # set OPENAI_API_KEY
uv sync
uv run --env-file .env python agent_server.py
```
