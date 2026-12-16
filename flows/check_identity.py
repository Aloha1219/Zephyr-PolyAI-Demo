# check_identity: Function step in the Verify Caller flow
#
# Reads the entities collected by the Collect Details step and decides verification in code.
# The model never decides whether a caller is verified.
#
# Note: at runtime, collected entities are available in conv.entities, not conv.state.
# Single attempt by design: the platform has no documented way to reset collected entities,
# and looping back re-fired the condition on stale values.


def check_identity(conv: Conversation, flow: Flow):
    PROFILES = {"482913": {"zip": "85004", "first_name": "Jack",
                           "destination": "Denver", "travel_date": "2027-08-20"}}  # test identity only

    conv.state.idv_attempts = (conv.state.idv_attempts or 0) + 1

    def entity_digits(name):
        ent = conv.entities.get(name) if hasattr(conv.entities, "get") else getattr(conv.entities, name, None)
        raw = str(ent.value) if ent else ""
        raw = raw.split(".")[0]  # drop a trailing ".0" if a number comes through as decimal
        return "".join(c for c in raw if c.isdigit())

    trip = entity_digits("trip_number")
    zip_code = entity_digits("zip_code")

    p = PROFILES.get(trip)

    if p and p["zip"] == zip_code:
        conv.state.is_verified = True
        conv.state.first_name = p["first_name"]
        conv.state.destination = p["destination"]
        conv.state.travel_date = p["travel_date"]
        conv.log.info("idv_success", attempts=conv.state.idv_attempts)
        flow.goto_step("Share Saved Trip", "verified")
        return

    conv.log.info("idv_fail", attempts=conv.state.idv_attempts)
    flow.goto_step("Verification Failed", "failed")
