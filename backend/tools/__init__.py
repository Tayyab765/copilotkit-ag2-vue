# ADDED: the Tool Call Rendering page's agent.py imports these names from a `tools` package the page never shows.
# get_weather_impl returns sample data with the six fields the page's get_weather reads. The other names are only
# imported by the excerpt, never used: stand-ins so the import works.


def get_weather_impl(city: str) -> dict:
    return {
        "city": city,
        "temperature": 68,
        "feels_like": 66,
        "humidity": 55,
        "wind_speed": 9,
        "conditions": "Partly Cloudy",
    }


def _not_shown(*_args, **_kwargs):
    raise NotImplementedError("not shown on the doc page")


query_data_impl = manage_sales_todos_impl = get_sales_todos_impl = _not_shown
schedule_meeting_impl = search_flights_impl = build_a2ui_operations_from_tool_call = _not_shown
RENDER_A2UI_TOOL_SCHEMA: dict = {}
