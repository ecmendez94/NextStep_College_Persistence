# NextStep
### Staying enrolled after returning to college

NextStep helps students who re-enrolled after stopping out turn a barrier into one manageable action. It starts with support in the student's current program. When a student requests alternatives, it can suggest a reviewed business-program example that matches stated access and learning preferences.

**Project status:** implemented and locally tested. The included results are from **Practice mode**, not live AI. GitHub publication and a team-recorded 8–10 minute demonstration still need to be completed. The repository does not include a fabricated recording or live-model score.

## Start here

Requires Python **3.11 or 3.12**. Run these commands from the extracted repository folder:

```bash
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate
```

```powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Then install and run:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

**No API key?** Leave **Practice** selected. The app runs end to end using clearly labeled templates, local retrieval, validation, and safeguards.

**Ready for AI?** Select **Live AI** in the sidebar and enter your OpenAI API key. The default configurable model is `gpt-4.1-mini`; your account must have access to a model supporting Responses structured outputs. API calls use your account's billing. A ChatGPT subscription does not supply an API key.

See [SETUP.md](SETUP.md) for detailed setup, environment variables, troubleshooting, and deployment notes.

## What a student does

1. Confirm they returned to college after stopping out.
2. Describe one barrier and select work/family, finances, or academic support.
3. Indicate career interests, format preferences, study time, and access needs.
4. Receive a current-program action, an optional program example, a trade-off, a 48-hour next step, and an advisor-message draft.
5. Inspect sources and download the validated plan as JSON.

The sample directory contains **three business programs**, not a comprehensive college search. In-person matching is limited to the San Marcos campus example and requires the student's affirmative access selection. No match leads to clarification or a coach referral. The matcher never infers eligibility, accepted credits, net cost, or graduation time.

## Three techniques that work together

| Technique | Job in NextStep | Why it belongs |
|---|---|---|
| Retrieval-augmented generation (RAG) | Retrieve guide passages and eligible program facts before the model call | Grounds the explanation in inspectable evidence |
| Structured output | OpenAI Responses returns a Pydantic `Plan`; business rules check its fields, source IDs, and program ID | Prevents unstructured prose or an invented program from becoming the displayed recommendation |
| Input/output guardrails | Check inputs, redact supported identifiers, flag injection markers, and withhold invalid or unsafe output | Provides checks on both sides of the generative step |

AI is responsible for interpreting the student's free-text situation and connecting it to an appropriate explanation, practical action, trade-off, and advisor message. Python narrows the candidates and verifies constraints. Without AI, the app falls back only when the user explicitly chooses Practice: the resulting language is less tailored and template-based.

## Architecture

```mermaid
flowchart TD
    A["Student check-in"] --> B["Validate, redact, screen"]
    B --> C["Filter reviewed program examples"]
    C --> D["Retrieve guide and program evidence"]
    D --> E["Live AI plan or explicit practice template"]
    E --> F["Validate schema, IDs, and output"]
    F --> G["Display sourced next step"]
    B --> H["Clarify or stop"]
    F --> H
```

The prototype uses local **TF-IDF retrieval with cosine similarity**, rather than the proposal's planned embedding/FAISS index. With six small evidence records, this keeps setup simple and avoids embedding calls. This is lexical RAG, not CLIP or semantic embedding search. Synonyms and nuanced matching remain limitations.

**Stack:** Python, Streamlit, OpenAI Python SDK, Pydantic, scikit-learn, pytest. There is no database, autonomous tool execution, campus-system connection, or automatic application submission.

## Repository guide

| Path | Contents |
|---|---|
| `app.py` | Streamlit interface and safe rendering |
| `nextstep/models.py` | Typed intake, plan, and result contracts |
| `nextstep/retrieval.py` | Source loading, preference matching, lexical retrieval |
| `nextstep/generation.py` | Live AI adapter, instructions, and explicit Practice adapter |
| `nextstep/safety.py` | Identifier patterns, redaction, injection markers, output checks |
| `nextstep/pipeline.py` | Ordered workflow and source/program validation |
| `data/programs.json` | Three dated official-source program snapshots |
| `data/support_guide.json` | One team-authored guide split into three barrier passages |
| `tests/` | Unit, integration, and Streamlit interface checks |
| `scripts/evaluate.py` | Five-case workflow evaluation; optional live run |
| `evaluation_results.json` | Actual Practice evaluation results |
| `docs/` | Architecture, source notes, evaluation discussion, recording plan, report |
| `.github/workflows/tests.yml` | GitHub Actions for Python 3.11 and 3.12 |

## Run the checks

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python scripts/evaluate.py
```

Observed locally: **41 tests passed** and **5/5 Practice cases passed**. These checks cover constraints, source references, input redaction, injection markers, invalid output, API failure handling, mocked live-adapter behavior, and form submission. They do not establish live-model quality, student outcomes, or general security.

To evaluate the real model after configuring the key:

```bash
python scripts/evaluate.py --live
```

This creates `live_evaluation_results.json`, ignored by Git because it may contain generated content. Review each live explanation for relevance, supported claims, useful next steps, and tone. Do not replace the Practice results with an unrun or assumed live score. Inspect model latency and errors on your own account.

## Safety and limitations

- Use fictional data in the course demo. The app does not detect every name, identifier, or indirect attack.
- Identifier detection is pattern-based; candidate card numbers and IBANs are not checksum-validated. False positives and missed formats are possible.
- Keyword injection screening can miss paraphrases and can flag harmless discussion of attacks.
- Source IDs prove which evidence was supplied, not that every generated sentence is entailed by it. Human review remains necessary.
- The directory is a dated snapshot. Links must be rechecked before use; there is no runtime web search or tuition comparison.
- Learning preferences are self-reported inputs, not a validated assessment or admission decision.
- Redacted intake reaches the model in Live AI mode. `store=False` disables response storage for that request; it is not a promise that no provider-side retention occurs.
- Student intake is not written to an application database or log. Streamlit holds widget values and plans in session memory; use **Clear my session** or close the session when finished.
- API failures produce an explicit unavailable message. The app never silently labels a template as live AI.
- This local prototype has no authentication or rate limiting. Add those before public deployment.

## Put it on GitHub

The ZIP is a repository-ready source folder, not an already-hosted GitHub URL. See [GITHUB_SETUP.md](GITHUB_SETUP.md) for browser-upload and Git commands. Do not upload `.env`, `.venv`, API keys, real student data, or generated live evaluations.

## Course submission

The implemented scope is one check-in, one guide, three reviewed business examples, and one next step. The report distinguishes implemented features, observed local tests, and work still needed. The recording guide supplies a nine-minute walkthrough. Record the actual app with **Live AI** after configuring your own account if you want the presentation to demonstrate real generation.

## Team and AI use

Project owner: **Enrique Mendez**. Other member names and actual contributions were not provided. Complete [docs/TEAM.md](docs/TEAM.md) before submission; proposed roles are not evidence that work was performed.

ChatGPT/Codex generated the initial code, tests, report draft, and documentation under Enrique's direction. The included support guide is AI-assisted coaching content, not a published institutional policy. The team must inspect the implementation, rerun checks, verify sources, and explain what it understands and changed. No unseen live API results or teammate contributions are claimed.
