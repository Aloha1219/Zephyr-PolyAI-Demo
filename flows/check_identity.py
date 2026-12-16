# check_identity: Function step in the Verify Caller flow
#
# Reads the entities collected by the Collect Details step and decides verification in code.
# The model never decides whether a caller is verified.
#
# Note: at runtime, collected entities are available in conv.entities, not conv.state.
# Single attempt per call, enforced below: after a failed check, later tries always fail.
# The platform has no documented way to reset collected entities,
# and looping back re-fired the condition on stale values.

def check_identity(conv: Conversation, flow: Flow):
    PROFILES = {"482913": {"zip": "85004", "first_name": "Jack",
                           "destination": "Denver", "travel_date": "2027-08-20"}}

    def entity_digits(name):
        ent = conv.entities.get(name) if hasattr(conv.entities, "get") else getattr(conv.entities, name, None)
        raw = str(ent.value) if ent else ""
        raw = raw.split(".")[0]  # drop a trailing ".0" if a number comes through as decimal
        return "".join(c for c in raw if c.isdigit())

    trip = entity_digits("trip_number")
    zip_code = entity_digits("zip_code")
    conv.log.info("idv_input", has_trip=bool(trip), has_zip=bool(zip_code))

    # One attempt per call: after a failed check, later tries in the same call always fail
    locked = (conv.state.idv_attempts or 0) >= 1 and not conv.state.is_verified
    if trip and zip_code:
        conv.state.idv_attempts = (conv.state.idv_attempts or 0) + 1

    p = None if locked else PROFILES.get(trip)

    if p and p["zip"] == zip_code:
        conv.state.is_verified = True
        conv.state.first_name = p["first_name"]
        conv.state.destination = p["destination"]
        conv.state.travel_date = p["travel_date"]
        conv.log.info("idv_success", attempts=conv.state.idv_attempts)
        flow.goto_step("Share Saved Trip", "verified")
        # Speak the saved trip here so it is always said before the step can exit.
        from datetime import date
        d = date.fromisoformat(p["travel_date"])
        spoken_date = f"{d.strftime('%B')} {d.day}"
        return {"utterance": f"Thanks, {p['first_name']}. Your saved trip is to {p['destination']} on {spoken_date}. Would you like me to check the weather there?"}

    conv.state.is_verified = False
    conv.log.info("idv_fail", attempts=conv.state.idv_attempts, locked=locked)
    flow.goto_step("Verification Failed", "failed")
