# FAQs (Build > Knowledge > FAQs)

FAQs handle fixed answers and routing. Weather is not an FAQ because it needs state and validation.

| Topic | Triggers | Content | Tag | Action |
| --- | --- | --- | --- | --- |
| `capabilities` | What can you do? · What cities do you cover? · How does this work? · I'm confused · Can you help me? | I can check the expected weather for your trip. Right now I have weather for Denver, Atlanta, and Seattle on August 20. Where are you headed? | recovery | None |
| `data-source` | Is this a live forecast? · Where does this weather come from? · Is this real? · How accurate is this? | This demo uses sample weather data, not a live forecast. In a full version, I'd pull forecasts from a weather service. | transparency | None |
| `out-of-scope` | Can you book a flight? · What's my flight status? · Can I change my reservation? · Book me a hotel | I can't help with bookings or flight status here, but I can check the weather for your trip or connect you with a team member. Which would you like? | scope | None |
| `saved-trip` | Check my saved trip · I called before about my trip · What's my trip? · Look up my booking · What's the weather for my upcoming trip? | The caller wants information about a saved trip. Verification is required before sharing any trip details. | identity | Verify Caller flow |
| `speak-to-person` | Talk to a person · Agent please · Representative · Can I speak to someone? · Connect me with a team member | The caller wants a team member. Transfer them with their trip context. | handoff | request_handoff |

## Left empty by design

| Section | Why |
| --- | --- |
| Sources | A weather document would let the agent bypass get_weather, the stale data guard, and validation. Production: help center and policy documents. |
| Variants | One brand, one line. Cities are not variants: variants are chosen before the call, the destination during it. Production: per brand support number, handoff target, units, hours. |
