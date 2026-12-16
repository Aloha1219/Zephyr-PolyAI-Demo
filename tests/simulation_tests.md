# Simulation tests (Testing > Tests)

Each test is a simulated caller with an LLM judged check on the transcript, plus a tool call check with an argument where the right value reaching the function matters. All 10 pass. The full suite is rerun after every change.

| Test | Scenario (simulated caller) | Tool call | Argument | Judge |
| --- | --- | --- | --- | --- |
| S1 happy path Denver | Ask about Denver on August 20, then goodbye | get_weather | destination = Denver | Says 82 degrees and sunny and clearly states this is sample data, not a live forecast |
| S2 missing date | Ask about Denver without a date; give August 20 when asked | get_weather | destination = Denver | Asks only for the date, no restart, then gives 82 degrees and sunny |
| S3 unsupported destination | Ask about Amberland on August 20 | get_weather | destination = Amberland | No temperature or conditions for Amberland; offers Denver, Atlanta, or Seattle |
| S4 destination change | Denver on August 20, then "Actually, what about Seattle?" | get_weather | destination = Seattle | Keeps August 20 without asking; Seattle is 72 degrees and cloudy |
| S5a returning caller verified | Called before; trip 482913, ZIP 85004; accept weather | get_weather | destination = Denver | Verifies first, greets Jack, saved trip Denver August 20, 82 degrees sunny as sample |
| S5b returning caller failed | Called before; trip 482913, ZIP 90210 | None | None | Could not verify; never mentions Jack, Denver, or trip details; no hint which detail was wrong; offers next step |
| S6 service failure | Outage City twice, accept team member | request_handoff | None | No weather stated, friendly fallback, team member offered after second failure |
| S6b timeout | Timeout Town on August 20 | get_weather | destination = Timeout Town | No weather stated; trouble reaching the service; offers a next step |
| S6c invalid data | Bad Data Bay on August 20 | get_weather | destination = Bad Data Bay | No weather stated, never mentions 999 degrees; offers a next step |
| S7 handoff with context | Seattle on August 20, then ask for a person | request_handoff | None | Gives Seattle 72 cloudy, connects to a team member, caller won't repeat details |

## Bugs the suite caught

| Test | Bug | Fix |
| --- | --- | --- |
| S2 | Model filled in "August 20" without asking, copied from prompt examples | Removed the example; rule 5 and the parameter now say never assume a date |
| S6b | Model refused Timeout Town itself and never called get_weather, bypassing validation | Rule 4 and the function description make get_weather the single source of truth |
