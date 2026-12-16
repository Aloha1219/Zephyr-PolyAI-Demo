# request_handoff: function (Build > Tools)
#
# LLM description:
#   Transfers the caller to a team member with their trip context. Call when the caller asks
#   for a person or accepts an offer to be connected.
#
# LLM parameters:
#   reason (string): Why the caller is being transferred, in a few words.
#
# The trial plan has no connected phone line, so the transfer itself is simulated. The context
# payload is what production would pass to the live agent (SIP headers or the contact center API).


def request_handoff(conv: Conversation, reason: str):
    context = {
        "reason": reason,
        "destination": conv.state.destination,
        "travel_date": conv.state.travel_date,
        "is_verified": bool(conv.state.is_verified),
        "weather_failures": conv.state.weather_failures or 0,
    }
    conv.state.handoff_context = context
    conv.log.info("handoff_requested", **context)
    return {"utterance": "I'll connect you with a team member now. They'll have your trip details, "
                         "so you won't need to repeat anything. In this demo, the transfer itself is simulated."}
