# Presentation outline

The script `scripts/build_presentation.py` creates `Generative_AI_Content_Repurposing_Assistant.pptx` from these project points.

1. **Generative AI Content Repurposing Assistant** — internship prototype; standalone simulated client.
2. **Problem and goal** — make approved article content easier to reuse without adding claims.
3. **User journey** — paste source, choose voice/platform/limit, generate, review, export JSON.
4. **Architecture** — Streamlit UI → source cleaning → local mock or API adapter → contract validation → drafts.
5. **Safety and contract** — source treated as data, injection-like lines excluded, uncertainty disclosed, strict fields/length.
6. **Acceptance examples** — normal, incomplete, malformed, and instruction injection.
7. **Limitations and next steps** — semantic grounding is heuristic; human review; test against approved model and diverse adversarial inputs.
8. **Demo** — show sample run and safe failure behavior.
