# start_function: Start tool (Build > Tools > Start and end tool calls)
# Runs once at the start of every call. Resets all state so nothing leaks between sessions.


def start_function(conv: Conversation):
    conv.state.destination = None
    conv.state.travel_date = None
    conv.state.last_forecast = None
    conv.state.weather_failures = 0
    conv.state.sample_disclosed = False
    conv.state.is_verified = False
    conv.state.idv_attempts = 0
    conv.state.force_failure = False   # set True to make every weather lookup fail
    return str()  # play the configured greeting
