# Verify Caller flow

Built with the PolyAI no code flow editor (Build > Flows). Started by the `saved-trip` FAQ or by behavior rule 9 through the auto generated `start_verify_caller` tool.

```
Collect Details (Step)
   | details_collected  [requires trip_number and zip_code]
   v
check_identity (Function step, Python)
   | verified ------------------> Share Saved Trip (Step) --trip_shared--> Exit Flow
   | failed --------------------> Verification Failed (Step) --failure_explained--> Exit Flow
```

## Steps

### Collect Details (start step)

Prompt:
> Tell the caller you need to verify their identity before accessing saved trip details. Collect their six digit trip number, then their billing zip code, one at a time. Read the trip number back digit by digit to confirm. Never say you are verifying or checking. Only ask for the details. Never tell the caller they are verified. You do not know the result.

Entities:

| Name | Type | Why |
| --- | --- | --- |
| `trip_number` | Number | Six digits, validated by the platform |
| `zip_code` | Free Text | Number type would drop leading zeros (02139) |

### check_identity (Function step)

See [check_identity.py](check_identity.py). Python decides the result and routes with `flow.goto_step`. One attempt per call is enforced in code: after a failed check, later tries in the same call always fail. The function logs only whether each detail was present, never the values.

### Share Saved Trip

> Greet the caller by first_name. Tell them their saved trip is to destination on travel_date. Offer to check the weather for it.

### Verification Failed

> Say: "I wasn't able to verify those details, so I can't access saved trip information. I can still check weather for any destination, or connect you with a team member. Which would you prefer?"

## Conditions

| From | Label | Description |
| --- | --- | --- |
| Collect Details | `details_collected` | The caller has provided both their trip number and billing ZIP code. |
| check_identity | `verified` | Routed by code |
| check_identity | `failed` | Routed by code |
| Share Saved Trip | `trip_shared` | The agent has already told the caller their saved trip, and the caller has replied to it. |
| Verification Failed | `failure_explained` | The agent has already said the verification failure message, and the caller has replied to it. |

Exit conditions require the caller to reply. Without that, the flow exited before the step spoke and the main agent improvised.

## Test identity

Trip number `482913`, billing ZIP `85004`. Saved trip: Denver, August 20. Test data only.
