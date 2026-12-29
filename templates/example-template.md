# Example: <Name>

- **Concept taught:** <link to doc section>
- **File:** `examples/<name>.py`
- **Dependencies:** standard library only (preferred) / list any others
- **Needs:** <nothing / local Ollama / [API](../GLOSSARY.md#api-application-programming-interface) key in env var NAME>

## Run
```bash
python3 examples/<name>.py
```

## Expected output
```text
<paste real output from actually running it>
```

## What to notice
2–3 bullets: the idea the reader should take away, and what production
systems do differently.

## Rules
- Docstring in the code repeats: concept, run instructions, requirements.
- Secrets only via environment variables; never hardcode or commit keys.
- Deterministic and offline if at all possible.
