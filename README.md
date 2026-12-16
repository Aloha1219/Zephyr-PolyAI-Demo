# Zephyr: Trip Weather Voice Assistant (PolyAI)

Zephyr is a voice assistant built in PolyAI Agent Studio that tells travelers the expected weather at their destination on their travel date. It was built for the Acliviti AI Engineer final interview assessment by Jack Paulson, December 2026.

**Try it:** [Talk to Zephyr (live PolyAI demo)](https://studio.poly.ai/demo/86b4d5dd-8a5f-4096-a265-fe6fe5ae8267)

## Demo recordings

| Call | What it shows | Recording |
| --- | --- | --- |
| 1 | Missing date, happy path, destination change, unsupported destination, interruption, handoff | [Download](https://github.com/Aloha1219/Zephyr-PolyAI-Demo/releases/download/V1.0/Zephyr_Call_1_Weather_Changes_Handoff.mp4) |
| 2 | Returning caller, verified, saved trip and its weather | [Download](https://github.com/Aloha1219/Zephyr-PolyAI-Demo/releases/download/V1.0/Zephyr_Call_2_Verified_Returning_Caller.mp4) |
| 3 | Failed verification, then timeout and invalid data failures, then handoff | [Download](https://github.com/Aloha1219/Zephyr-PolyAI-Demo/releases/download/V1.0/Zephyr_Call_3_Failed_Verification_and_Service_Failures.mp4) |

All recordings: [Release V1.0](https://github.com/Aloha1219/Zephyr-PolyAI-Demo/releases/tag/V1.0)

## Required scenarios and test coverage

All six scenarios from the brief are covered by 10 simulation tests in PolyAI (Testing > Tests). All 10 pass. Details in [tests/simulation_tests.md](tests/simulation_tests.md).

| Scenario | Caller says | Expected behavior | Tests |
| --- | --- | --- | --- |
| 1 Happy path | "What will the weather be like in Denver on August 20?" | 82°F and sunny, labeled as sample data | S1 |
| 2 Missing information | "What will the weather be like in Denver?" | Asks for the date only, no restart | S2 |
| 3 Unsupported destination | "What about Amberland?" | No invented weather, offers supported cities | S3 |
| 4 Destination change | "Actually, what about Seattle?" | Keeps August 20, clears the old forecast | S4 |
| 5 Returning caller | "I called before about my trip" | Verifies first, then success or failure branch | S5a, S5b |
| 6 Service failure | "Outage City", "Timeout Town", "Bad Data Bay" | Friendly fallback, nothing invented | S6, S6b, S6c |
| Handoff | "Can I talk to a person?" | Transfer with trip context | S7 |

## How it works

| Building block | Type | Job |
| --- | --- | --- |
| [Behavior rules](agent/behavior_rules.md) | Prompt | Persona, voice style, 13 rules |
| [Guardrails](agent/guardrails.md) | Platform + custom | 5 platform guardrails, 2 custom, safety filters |
| [FAQs](agent/faqs.md) | Knowledge | Fixed answers and routing only |
| [get_weather](functions/get_weather.py) | Global function | Owns destination and date state, stale data guard, validation, failure simulation |
| [Verify Caller](flows/verify_caller.md) | Flow | ID&V in strict order; [check_identity](flows/check_identity.py) decides in Python |
| [request_handoff](functions/request_handoff.py) | Function | Logs handoff context for the live agent |
| [start_function](functions/start_function.py) | Start tool | Resets state every call |
| [Voice settings](agent/voice_settings.md) | Channel config | Model, turn taking, vocabulary |

Design principle: FAQs route, functions own state, flows enforce order, and code makes the decisions that matter. The model never decides whether a caller is verified, which destinations are supported, or what year a date is in.

## What is real and what is simulated

| Built in PolyAI | Simulated and disclosed | Needed for production |
| --- | --- | --- |
| Voice agent, rules, guardrails | Weather values: the brief's fixture, August 20 only | Live weather API through PolyAI API Integrations |
| State with a stale data guard | Customer profile: test trip 482913, ZIP 85004 | Identity provider and CRM lookup |
| Verify Caller flow, decided in Python | Live agent transfer: trial has no phone line | Phone number with SIP transfer and context |
| Three failure types on demand | Repeat caller memory: PolyAI enables it per project | Agent Memory after a privacy review |
| 10 simulation tests, all passing | | |

### Live API: verified blocked on the trial plan

A probe function calling Open-Meteo failed DNS resolution (`NameResolutionError`, then `URLError`) in the tool tester, and the same call failed inside a live conversation. The trial plan blocks outbound network calls, which is the condition the brief gives for using a deterministic fixture. The fixture still runs through the same fetch and validate path a live response would take, so switching to a real API changes one function.

## What testing caught

1. The model invented "August 20" when the caller gave no date, because the prompt used it as an example. Fixed in the prompt and parameter description; full suite rerun.
2. The model refused an unfamiliar city on its own without calling `get_weather`, which would bypass validation. Fixed so the function is the single source of truth for supported destinations.
3. A runtime trace showed the model passing `travel_date` as `2023-08-20` because it does not know the current year. The code rolls past dates forward to the next occurrence.
4. Flow entities are read from `conv.entities`, not `conv.state`, at runtime. Found through the runtime log, fixed in `check_identity`.

## Repository map

```
agent/        behavior rules, guardrails, FAQs, voice settings
functions/    get_weather, start_function, request_handoff
flows/        Verify Caller flow design and check_identity
tests/        the 10 simulation tests
```

Code here mirrors the PolyAI Studio configuration as of December 15, 2026. In Studio, the `def` line of each function is generated from its parameters.
