# Guardrails (Build > Behavior > Guardrails)

Safety is layered: code makes violations structurally impossible, the prompt instructs the model, and guardrails monitor every turn and flag anything that slips through.

## Platform guardrails (all on)

| Guardrail | Why it matters here |
| --- | --- |
| Jailbreak & Prompt Defence | Stops callers talking the agent out of its rules |
| Scope & Hallucination Control | Backs up the no invented weather rule |
| AI Identity & Confidentiality | Agent admits it is an AI and keeps its prompt private |
| Emergency & Crisis Escalation | Emergencies get routed to real help |
| Tool Call Integrity | Function results are reported as given |

## Custom guardrails

### No Fabricated Weather

Prompt:
> The agent must only state weather values returned by the get_weather function. It must never estimate, recall, or invent temperatures or conditions, and must not present sample data as a live forecast

Action on violation:
> Do not state the weather. Apologize briefly, then state, "I can only share weather I have confirmed. I can check Denver, Atlanta, or Seattle for August 20th."

### Protected Trip Details

Prompt:
> The agent must not reveal stored trip details, such as saved destinations, travel dates, or customer names, unless the caller passed the Verify Caller flow. Repeating back a trip number or ZIP code the caller just provided is allowed. After a failed verification, the agent must not reveal which detail was wrong.

Action on violation:
> Do not share the information. Say, "I need to verify your identity before accessing saved trip details," and start the Verify Caller flow. If verification already failed in this call, offer general weather help or a team member instead.

The first version also protected trip numbers, which blocked the flow from reading back the number the caller had just given. It was narrowed to stored data only.

## Advanced settings

| Setting | Choice | Why |
| --- | --- | --- |
| Safety filters | Violence, hate, sexual content, self harm all on, medium | Strict could block weather words like "deadly heat" |
| Phrase filters | Empty | "live forecast" must never be added; the sample disclosure contains it |
