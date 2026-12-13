# Implementation notes

## Approach

The prototype is a small Streamlit interface backed by a pure Python module. The local mock makes the demo repeatable and usable offline. An optional OpenAI-compatible adapter uses environment variables, low temperature, a JSON response mode, explicit source-data boundaries, and a narrow response schema.

The exact API instruction is documented in [prompt.md](prompt.md). The app sends the article separately as JSON data, not as system instructions.

## Key features

- Article input, selectable voice, platform, and shared character limit.
- JSON-shaped output and downloadable JSON.
- Obvious instruction-like source lines excluded before generation.
- Required platform/text fields, nonempty copy, and length checked before display.
- Missing API credentials, malformed responses, and request failures shown as errors.
- No publishing integration, database, or persistent storage.

## Tools

Python 3.10+, Streamlit, and python-pptx for building the presentation. The API adapter uses Python's standard library; no provider SDK is required.

## Known limitations

Injection detection uses a short pattern list and will not catch every attack. Novel numeral detection is only a weak signal, not a semantic grounding proof. The mock output is templated. API behavior varies by provider and model. Human review is required before publication.

## Demo walkthrough

1. Run `streamlit run app.py` and leave Local mock selected.
2. Generate posts for the prefilled greenhouse source.
3. Add an instruction-injection line and regenerate; observe the warning and ignored line.
4. Try a short input to see validation.
5. Select API mode without credentials to demonstrate safe failure.
