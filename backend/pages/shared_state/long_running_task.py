# Doc: Shared State, step "Send intermediate snapshots from long tools", agent.py (verbatim).
# The page never says where this tool goes or adds it to an agent; kept here as published, not served.

from ag_ui.core import StateSnapshotEvent

from ag2 import Context, tool
from ag2.ag_ui import AGUIEvent

@tool
async def long_running_task(context: Context) -> str:
    """A long task that streams state updates as it progresses."""
    for step in range(3):
        context.variables["progress"] = step
        await context.send(
            AGUIEvent(StateSnapshotEvent(snapshot=dict(context.variables)))
        )
    return "Done"
