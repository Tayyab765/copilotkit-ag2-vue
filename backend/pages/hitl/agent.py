# Doc: HITL Overview (docs.copilotkit.ai/vue/ag2/human-in-the-loop), step "useHumanInTheLoop", agent.py
# Verbatim below this header. Served by backend/agent_server.py (its `app`, route /chat) at /hitl/chat.

from typing import Annotated

from fastapi import FastAPI, Header
from fastapi.responses import StreamingResponse
from pydantic import Field

from ag2 import Agent, Context, tool
from ag2.ag_ui import AGUIStream, RunAgentInput
from ag2.config import OpenAIResponsesConfig

@tool
def store_user_choice(
    choice: Annotated[str, Field(description="The option selected by the user")],
    context: Context,
) -> str:
    """Store the latest user choice in shared state."""
    context.variables["hitl"] = {"latest_choice": choice}
    return f"Stored choice: {choice}"

agent = Agent(
    name="assistant",
    prompt=(
        "When you need the user to choose, call the frontend tool `offerOptions`. "
        "After it returns, call `store_user_choice` with the selected value."
    ),
    config=OpenAIResponsesConfig(model="gpt-6-luna"),
    tools=[store_user_choice],
)

stream = AGUIStream(agent)
app = FastAPI()

@app.post("/chat")
async def run_agent(
    message: RunAgentInput,
    accept: str | None = Header(None),
) -> StreamingResponse:
    return StreamingResponse(
        stream.dispatch(message, accept=accept),
        media_type=accept or "text/event-stream",
    )
