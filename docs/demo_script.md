# NextStep demo script (target 8–10 min, four merged segments)

Use fictional student information only. Never show an API key on screen.

| Segment | Presenter | Time | Content |
|---|---|---|---|
| 1 | Enrique | ~1:00 | Why we built NextStep: students who re-enrolled after stopping out and need one manageable next step. May reuse existing footage. |
| 2 | Jasper | ~2:30 | Intro and architecture (talking points below) |
| 3 | Meredith | ~3:00 | Live end-to-end demo in Practice, then Live AI mode; a no-match career case; the sources panel |
| 4 | Travis | ~2:30 | Guardrails (privacy redaction, prompt-injection block), tests and evaluation results, honest limitations |

## Jasper's talking points (intro and architecture)
1. Problem: returning students can stall on work/family, finances or academic barriers; generic chatbots can invent programs or facts.
2. Three course techniques combined:
   - **RAG:** local TF-IDF retrieval over a reviewed support guide and program directory (`nextstep/retrieval.py`).
   - **Structured output:** the model returns a Pydantic `Plan`; program and source IDs are checked against allowed candidates (`nextstep/models.py`, `pipeline.validate_plan`).
   - **Guardrails:** input redaction, injection screening, and output checks (`nextstep/safety.py`).
3. Pipeline order (`nextstep/pipeline.py`): validate, redact, injection check, match programs, retrieve evidence, generate, verify output.
4. Design decision: fail closed. If anything fails validation, no unchecked response is shown.
5. Practice mode (rule-based, no API) vs Live AI mode (OpenAI, `store=False`).
6. Hand off to Meredith for the live demo.

## Merging
Each person records a screen segment; Jasper merges them into one MP4 and checks the total is 8–10 minutes and that each person's contribution is visible.
