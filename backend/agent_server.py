# ADDED: the agent server of this harness. The Vue quickstart (docs.copilotkit.ai/vue/ag2) sets up only CopilotKit's
# BuiltInAgent and shows no AG2 agent or server. The AG2 agent shape below is the one the AG2 Vue pages themselves
# publish (Shared State, HITL, Sub-agents: an `Agent` wrapped in `AGUIStream`, dispatched from a FastAPI POST route).
#   POST /default            every guide page that shows only frontend code (no AG2 agent on the page)
#   /shared-state/chat       Shared State page's agent.py         (backend/pages/shared_state/agent.py, verbatim)
#   /hitl/chat               HITL Overview page's step-1 agent.py (backend/pages/hitl/agent.py, verbatim)
#   /subagents/chat          Sub-agents page's step-1 agent.py    (backend/pages/subagents/agent.py, verbatim)
#   /tool-rendering/chat     Tool Call Rendering page's agent.py  (backend/pages/tool_rendering/agent.py: the page's
#                            get_weather verbatim; the agent around it is ADDED)
# Port 8651 (doc: 8000). Each page module is loaded on its own, so one that fails to import (its traceback goes to
# the log) cannot take the other agents down.
import importlib
import os
import traceback

from fastapi import FastAPI, Header
from fastapi.responses import StreamingResponse

from ag2 import Agent
from ag2.ag_ui import AGUIStream, RunAgentInput
from ag2.config import OpenAIResponsesConfig

# ADDED: no Vue page gives an agent for the frontend-only pages. Same model as the pages' own agents, with a neutral
# prompt, so each page's own frontend tools, context and components are the only thing that shapes the answer.
agent = Agent(
    name="assistant",
    prompt="You are a helpful assistant. Use the tools the app gives you when they fit the request.",
    config=OpenAIResponsesConfig(model="gpt-6-luna"),
)

stream = AGUIStream(agent)
app = FastAPI()


@app.post("/default")  # CHANGED: the pages' `/chat` route, at the runtime key's name
async def run_agent(
    message: RunAgentInput,
    accept: str | None = Header(None),
) -> StreamingResponse:
    return StreamingResponse(
        stream.dispatch(message, accept=accept),
        media_type=accept or "text/event-stream",
    )


def _load(module: str, attr: str):  # CHANGED: isolated loading of each page module
    try:
        obj = getattr(importlib.import_module(module), attr)
        print(f"loaded {module}.{attr}", flush=True)
        return obj
    except Exception:
        print(f"FAILED {module}.{attr}", flush=True)
        traceback.print_exc()
        return None


# CHANGED: no page says how to serve its agent.py next to others; each page's own `app` (route /chat) is mounted.
for prefix, module in {
    "/shared-state": "pages.shared_state.agent",
    "/hitl": "pages.hitl.agent",
    "/subagents": "pages.subagents.agent",
    "/tool-rendering": "pages.tool_rendering.agent",
}.items():
    page_app = _load(module, "app")
    if page_app is not None:
        app.mount(prefix, page_app)


@app.get("/health")  # CHANGED: readiness check for start-all.sh / CI
async def health() -> dict[str, str]:
    return {"status": "ok"}


if __name__ == "__main__":  # CHANGED: port 8651 (doc: 8000)
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8651")))
