# Voice settings (Channels > Voice)

| Area | Setting | Choice | Why |
| --- | --- | --- | --- |
| Model | Mode | Modular | Transcript separates a mishearing from a model error |
| Model | Language model | Raven 3.5 | Only model on the free trial |
| Model | Speech recognition | Auto | Change only if tests show errors |
| Model | Speech end delay | 1000 ms | Callers pause while reading digits |
| Model | Barge in | On, including first turn, max 10 | Callers can answer over the greeting; long demo calls |
| Voices | Voice | Callum | |
| Call | Greeting | "This call will be recorded for training and quality purposes. Hey there, I'm Zephyr, a virtual assistant specializing in trip weather. Where are you headed, and when?" | Recording notice, AI disclosure, scope, and next step up front |
| Call | Style prompt | Speak warmly and naturally. Say dates as words, like "August twentieth". Say temperatures as "eighty two degrees". When reading back a trip number, say each digit separately with a short pause. | Spoken form, separate from behavior rules |
| Call | Filler phrases, ambience, CSAT | Off | Functions return instantly; not in scope |
| Vocabulary | Keyphrases | Denver, Atlanta, Seattle (default); Amberland, Outage City, Timeout Town, Glitch City (about halfway) | Invented names need boosting; maximum risks false matches |
| Vocabulary | Transcript correction | "amber land" to "Amberland" (substring) | Speech recognition may split the invented word |
