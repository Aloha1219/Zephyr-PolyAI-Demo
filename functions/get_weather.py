# get_weather: global function (Build > Tools)
#
# LLM description:
#   Gets the expected weather for the caller's travel destination and date. Call this for every
#   destination the caller names, including unfamiliar ones. This function decides which
#   destinations are supported and handles all errors.
#
# LLM parameters:
#   destination (string): City the caller is traveling to.
#   travel_date (string): The travel date the caller said, as YYYY-MM-DD, resolved to the next
#       upcoming occurrence. Leave empty if the caller has not said a date. Never assume or
#       default a date.


def get_weather(conv: Conversation, destination: str, travel_date: str):
    import datetime as dt

    FIXTURE = {  # demonstration values from the assessment brief
        "denver":  {"name": "Denver",  "temp_f": 82, "conditions": "sunny"},
        "atlanta": {"name": "Atlanta", "temp_f": 91, "conditions": "partly cloudy"},
        "seattle": {"name": "Seattle", "temp_f": 72, "conditions": "cloudy"},
    }
    FAILURE_TRIGGERS = {"outage city": "outage", "timeout town": "timeout",
                        "glitch city": "invalid_data", "bad data bay": "invalid_data"}

    def failure(reason):
        conv.state.weather_failures = (conv.state.weather_failures or 0) + 1
        conv.log.info("weather_fallback", reason=reason, count=conv.state.weather_failures)
        if conv.state.weather_failures >= 2:
            return {"utterance": "The weather service still isn't responding, and I don't want to guess. "
                                 "I can connect you with a team member, or you can try again later. "
                                 "Which would you prefer?"}
        return {"utterance": "I'm having trouble reaching the weather service right now, and I don't "
                             "want to give you a guess. Want me to try again?"}

    def fetch_forecast(key):
        # Stands in for the live API call (production: conv.api.open_meteo.forecast)
        mode = FAILURE_TRIGGERS.get(key) or ("outage" if conv.state.force_failure else None)
        if mode == "timeout":
            raise TimeoutError("weather service did not respond within 3 s")
        if mode == "outage":
            raise ConnectionError("weather service unavailable (503)")
        if mode == "invalid_data":
            return {"temp_f": 999, "conditions": None}
        return FIXTURE[key]

    def is_valid(data):
        t = data.get("temp_f")
        return isinstance(t, (int, float)) and -80 < t < 140 and bool(data.get("conditions"))

    dest = (destination or "").strip()
    if not dest:
        return {"content": "Ask which city the caller is traveling to. Do not guess."}
    key = dest.lower()

    # Controllable failure paths: outage, timeout, invalid data
    if key in FAILURE_TRIGGERS or conv.state.force_failure:
        try:
            data = fetch_forecast(key)
        except TimeoutError:
            return failure("timeout")
        except ConnectionError:
            return failure("outage")
        if not is_valid(data):
            return failure("invalid_data")

    # Unsupported destination: never invent weather
    if key not in FIXTURE:
        return {"utterance": f"Sorry, I don't have weather for {dest}. I can help with Denver, "
                             "Atlanta, or Seattle. Which would you like?"}

    # Stale data guard: a new destination clears the old forecast, the date is kept
    prev_dest, prev_date = conv.state.destination, conv.state.travel_date
    dest_changed = bool(prev_dest) and prev_dest.lower() != key
    if dest_changed:
        conv.state.last_forecast = None
        conv.log.info("destination_changed", old=prev_dest, new=dest)
    conv.state.destination = FIXTURE[key]["name"]

    date_str = travel_date or prev_date
    if not date_str:
        return {"content": f"Destination saved as {dest}. Ask what date they are traveling. Do not restart."}
    try:
        date = dt.date.fromisoformat(date_str)
    except ValueError:
        return {"content": "The date was unclear. Ask the caller to repeat the travel date."}
    today = dt.date.today()
    if date < today:
        # Callers mean the next occurrence; the model may not know the current year
        next_year = today.year if (date.month, date.day) >= (today.month, today.day) else today.year + 1
        date = date.replace(year=next_year)
    conv.state.travel_date = date.isoformat()
    spoken = f"{date:%B} {date.day}"
    prefix = f"Keeping your date as {spoken}. " if dest_changed and date.isoformat() == prev_date else ""

    if (date.month, date.day) != (8, 20):
        return {"utterance": f"{prefix}I only have weather for August 20 right now. "
                             "Would you like to check that date instead?"}

    # Same fetch and validate path a live API response would take
    try:
        data = fetch_forecast(key)
    except (TimeoutError, ConnectionError):
        return failure("outage")
    if not is_valid(data):
        return failure("invalid_data")

    conv.state.last_forecast = {**data, "date": date.isoformat(), "source": "sample"}
    if conv.state.sample_disclosed:
        lead = "From the same sample data, "
    else:
        lead = "Quick note, I'm using sample demo data, not a live forecast. "
        conv.state.sample_disclosed = True
    return {"utterance": f"{prefix}{lead}{data['name']} on {spoken} shows {data['temp_f']} "
                         f"degrees and {data['conditions']}. Anything else for your trip?"}
