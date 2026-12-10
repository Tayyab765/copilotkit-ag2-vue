# Doc: HITL Overview, step "Approve a tool call with interrupts", tools.py (verbatim).
# The page's frontend for it is React only (page.tsx, useInterrupt from @copilotkit/react-core); not served.

from typing import Annotated

from pydantic import Field

from ag2 import Context, tool
from ag2.middleware.builtin.tools.approval import ApprovalRequired

@tool(
    description="Save a city to the user's favorites. The user confirms before anything is saved.",
    middleware=[
        ApprovalRequired("Save this city to your favorites?\n{tool_arguments}", allow_always=False)
    ],
)
async def save_favorite_city(
    context: Context,
    city: Annotated[str, Field(description="The city name to save, e.g. 'Lisbon'")],
) -> list[str]:
    favorites = list(context.variables.get("favorites", []))
    if city not in favorites:
        favorites.append(city)
    context.variables["favorites"] = favorites
    return favorites
