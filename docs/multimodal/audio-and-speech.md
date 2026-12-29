# Audio and Speech — Ears and a Voice

Speech is the oldest interface humans have, and now models speak it natively. Two directions matter: [ASR (Speech Recognition)](../../GLOSSARY.md#speech-recognition-asr) turns voice into text or tokens; [TTS (Text-to-Speech)](../../GLOSSARY.md#text-to-speech-tts) turns text or tokens back into voice.

## The shorthand analogy

Raw audio is a firehose: 16,000 samples per second. Nobody feeds that to a transformer directly. An **audio tokenizer** (often called a neural codec) compresses sound into a stream of discrete [tokens](../../GLOSSARY.md#token) — roughly 25–75 tokens per second of speech, a few hundred times smaller than the raw wave. The model then reads and writes audio tokens exactly like word tokens, which is how one brain can listen, reason, and reply in voice.

![Audio tokens: a sound wave compressed into a token stream](../../assets/audio-tokens.svg)

## Three ways to build a voice agent

| Architecture | How it works | Latency | Weakness |
|---|---|---|---|
| Pipeline | ASR → text model → TTS | 1–3 s per turn | Tone, interruption, and nuance lost at each hand-off |
| Speech-to-speech | Audio tokens in, audio tokens out, one model | ~300–800 ms | Harder to audit; pricier per minute |
| Hybrid | Streaming ASR + text brain + streaming TTS | ~600 ms–1.5 s | Engineering effort to overlap the stages |

Humans notice gaps above roughly 500 ms in conversation. A natural voice agent therefore streams everything: it starts speaking before it has finished thinking, and it must handle **barge-in** — stopping mid-sentence when you interrupt, like a polite person.

## The latency budget

A realtime turn is a relay race. Typical budget for a snappy reply:

- Detect you stopped talking (endpointing): 200–400 ms of silence — the hidden tax.
- First model tokens: 200–500 ms ([TTFT](../../GLOSSARY.md#ttft-time-to-first-token) thinking time included).
- First audio out: 100–300 ms after that.
- Network round trips: 50–200 ms, worse on mobile.

Add them up and the pipeline design — overlapping stages, small fast models for chit-chat, big models only when needed — matters more than any single model's speed.

## Practical notes

- **Transcription quality** collapses with accents, jargon, and noisy rooms; give the recognizer a vocabulary hint list (names, product terms) when the [API](../../GLOSSARY.md#api-application-programming-interface) allows.
- **Diarization** (who spoke when) is a separate skill from transcription; meetings need both.
- **Voice cloning** from a few seconds of audio is now easy — consent and fraud controls are product requirements, not afterthoughts.
- Music and sound effects use the same token trick; a song is just a longer, more structured token stream.

> **3 things to remember**
> 1. Audio becomes tokens via a neural codec — then one model can listen and speak.
> 2. Conversation feels broken above ~500 ms gaps; stream every stage.
> 3. Pipelines are auditable, speech-to-speech is natural — choose per use case.

**Go deeper:** [What is multimodal?](what-is-multimodal.md) · [Inference and serving](../04-inference-and-serving.md) · [Glossary](../../GLOSSARY.md)
