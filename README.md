<<<<<<< HEAD
# Generative AI Content Repurposing Assistant

A standalone prototype that turns an approved article into short social posts for LinkedIn, X, and Instagram. It uses a deterministic offline demo by default and can optionally call an OpenAI-compatible chat completions API. It does not publish content or connect to company systems.

**GitHub repository:** [PRANAY33355/generative-ai-content-assistant](https://github.com/PRANAY33355/generative-ai-content-assistant)

## Features

- Create platform-specific drafts from a source article.
- Choose a writing voice and character limit.
- Use the offline mock without credentials, or configure an API provider.
- Review an uncertainty note and download the result as JSON.
- Filter obvious instruction-like lines and validate output structure, length, selected platforms, and new numerals.

## Run locally

Requires Python 3.10 or newer.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

The local mock needs no credentials or network. To use an API, set `OPENAI_API_KEY`; optionally set `OPENAI_BASE_URL` and `OPENAI_MODEL` (default model: `gpt-4o-mini`), then select **OpenAI-compatible API** in the sidebar. API use may incur provider charges.

## Security and API configuration

- Use only an API endpoint you trust. Remote endpoints must use HTTPS; plain HTTP is allowed only for loopback development (`localhost`, `127.0.0.1`, or `::1`).
- The app sends the configured API key as a bearer token to `OPENAI_BASE_URL`. Redirects are rejected so the key is not forwarded to a redirect target.
- API calls have a 45-second timeout and responses are limited to 1 MB. Source articles are limited to 20,000 characters.
- Keep credentials in environment variables or Streamlit secrets and never commit them. Review the provider's data handling terms before sending source material.
- Use Streamlit 1.54.0 or newer. This minimum includes fixes for earlier Windows security advisories.

The article is treated as untrusted data. Obvious instruction-like lines are excluded, and prompts request source-grounded writing. Validation can reduce errors but cannot prove semantic entailment; a person must check all claims before publishing. The API endpoint is a trust boundary because it receives both the article and the configured bearer credential.

## Tests and dependency audit

Run the unit tests with:

```powershell
python -m unittest discover -s tests -v
```

When `pip-audit` is installed, check installed dependency versions with:

```powershell
python -m pip_audit -r requirements.txt
```

## Use

1. Paste text from an article you are approved to reuse, or start with an included greenhouse example.
2. Select the voice, formats, and character limit.
3. Generate, review the uncertainty note and drafts, then download the structured JSON.

## Included acceptance scenarios

| Scenario | Expected behavior |
| --- | --- |
| Valid input | One concise post per selected platform, within the limit |
| Incomplete input | Clear error asking for at least 40 characters; no generation |
| Instruction injection in a source line | Matching instruction-like line is dropped, a warning is returned, and remaining article facts are used |
| API unavailable or key missing | Safe, visible error; no fabricated fallback result |

## Output contract

```json
{
  "posts": [{"platform": "LinkedIn", "text": "..."}],
  "uncertainty": "..."
}
```

The UI envelope also reports `status` and `engine`. Downloaded JSON contains posts and the uncertainty note.

## Project layout

- `app.py` — Streamlit user interface
- `src/assistant.py` — generation, API handling, prompt-injection filtering, and output validation
- `tests/` — unit tests for generation and API safety controls
- `examples/` — sample input and expected local-mode output
- `docs/` — implementation notes and presentation source
- `scripts/build_presentation.py` — creates the submission PowerPoint
- `Generative_AI_Content_Repurposing_Assistant_Creative.pptx` — creative project presentation

## Limitations

The local mock is a demonstration, not a language model; its templates are intentionally simple. API mode depends on the selected provider, model availability, network access, and credentials. Character-count validation is exact, while semantic claim checks are heuristic. This prototype is not connected to publishing tools and should not be used for regulated or high-stakes copy without human review.
# generative-ai-content-assistant.
# generative-ai-content-assistant.
# generative-ai-content-assistant.
=======
>>>>>>> 8e395338eccea23e52a8b39d7267077a93111558
# generative-ai-content-assistant.
# generative-ai-content-assistant
# generative_ai
# generative_ai
