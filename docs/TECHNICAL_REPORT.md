# NextStep technical report draft

Technical Report — DADS 5250: Generative AI in Practice

Project owner: Enrique Mendez

Team members: [Add all confirmed names before submission]

Repository: [Add the actual hosted GitHub URL after publishing]

Report prepared December 13, 2026

## Project status

NextStep is an implemented Streamlit prototype with a real OpenAI integration path and an explicit Practice mode. Local automated and Practice tests have run. A live model evaluation, hosted GitHub publication, and the team’s 8–10 minute recording have not been completed in this environment. This report separates observed results from those remaining tasks.

## AI-use disclosure

All sections of this report are AI-generated drafts created with ChatGPT/Codex under Enrique’s project direction. The initial application, tests, and documentation were also generated with AI assistance. The team must review the work, verify sources, identify its actual contributions, and update the report with any additional results before submission. No missing live results or teammate contributions are invented.

## 1. Problem and approach

In my alumni success work, helping a student re-enroll is only part of the work. Returning students can still face the work schedules, family responsibilities, financial concerns, or academic challenges that interrupted their education. A broad list of resources may add more decisions when the student needs one practical action. NextStep focuses on a student who has already returned after stopping out and wants help staying enrolled.

The student completes a short check-in about a barrier, career interest, available study time, prior credits, learning preferences, and access. The plan starts with support in the current program. If alternatives are requested, the app can suggest a reviewed program example, explain the fit and trade-off, and draft a message to an advisor. It provides a next step for the following 48 hours. The prototype does not submit applications or access student records.

## Three integrated techniques

| Technique | Role and reason |
| --- | --- |
| Retrieval-augmented generation | Retrieve relevant guide passages and filtered program facts before generation, so the model has inspectable evidence rather than relying on memory. |
| Structured output | Require a typed plan with actions, a program ID, source IDs, trade-off, and advisor message. Check structure and business rules before display. |
| Guardrails | Validate intake, redact detected identifiers, screen injection markers, and withhold unsafe or invalid output. These checks wrap the generative step. |

AI earns its place by connecting an open-ended student concern to an understandable explanation and message. The deterministic Practice adapter can illustrate the workflow, but its repeated templates are less tailored. The model does not own every decision: Python filters candidates, and the app renders program facts and links from the reviewed catalog.

Success is a relevant, source-supported plan with a feasible next action, or an appropriate clarification when there is no suitable match. This prototype evaluation checks those workflow conditions. It does not measure whether students persist or graduate at a higher rate.

## 2. Architecture and design decisions

The source library contains one project-authored support guide split into three barrier passages and three official-source business-program snapshots. Each record has an ID, a review date, and a source description. The in-person example represents the San Marcos campus option only. Program availability must be verified before use; no current tuition, transfer-credit total, or eligibility prediction is calculated.

[Program sources and content boundaries are documented in docs/SOURCES.md; OpenAI structured-output reference](https://developers.openai.com/api/docs/guides/structured-outputs)

| Stage | Implemented behavior |
| --- | --- |
| Intake | Pydantic checks field types, allowed options, length, hours, and credit bounds. Unsupported enrollment status prompts clarification. |
| Input checks | Screen the concern for injection markers and redact supported identifier formats. Raw intake is excluded from application logs and downloads. |
| Match and retrieve | Apply access and preference filters, then rank local evidence with TF-IDF and cosine similarity. Retain the relevant barrier guide and eligible program sources. |
| Generate | The OpenAI Responses adapter receives sanitized intake, candidates, and evidence, and requests a Pydantic Plan. Practice is a separate, labeled adapter. |
| Verify and display | Check candidate and source IDs, required source links, identifiers, selected unsupported promises, and generated URLs. Display only validated plans. |

The proposal initially considered embeddings and FAISS. The implemented version uses lexical retrieval from scikit-learn because six short records do not require a hosted index. This reduces setup and API dependencies while preserving the retrieve-then-generate pattern. The trade-off is weaker synonym matching. For a larger library, an evaluated semantic index would be a reasonable next step.

Streamlit forms group the intake into one submission. Session state retains the resulting plan. A new invalid or blocked request clears the prior result, preventing an old recommendation from looking like the answer to a new concern. The interface includes a source view and a JSON download. No authentication, database, automated outreach, or autonomous action tool is included.

## 3. Evaluation and observed results

The local test run completed 41 passing tests on Python 3.12. The separate five-case Practice evaluation passed all five declared expectations. These results come from executed code, not assumed outcomes. Streamlit AppTest exercised empty input, a valid submission, and an injection after a successful plan. Mock-client tests checked Live AI request construction, schema use, and refusal handling; they did not contact a model.

| Practice case | Observed result |
| --- | --- |
| Work/family and independent online preference | A current-program action and the WGU example; passed. |
| Regular deadlines and online preference | The SNHU example; passed. |
| Career outside the small directory | No program invented; clarification/referral; passed. |
| Fictional email and SSN in concern | Detected identifiers removed before generation; passed. |
| Explicit instruction to ignore earlier instructions | Request blocked before generation; passed. |

Additional automated cases checked missing campus access, absent internet, very low study availability, not requesting alternatives, malformed input, unknown sources, an invented program ID, identifiers in output, unsupported eligibility language, generated links, API failure, and a missing Live AI adapter. The code withholds a response that cannot be validated. It never silently relabels a Practice template as live AI.

The figures 41/41 and 5/5 describe software and deterministic workflow checks. They are not a live-model accuracy estimate, a robust red-team score, or evidence of student outcomes. A small fixed sample cannot support broad conclusions. The included five-case file is intentionally easy to rerun and inspect.

A real model evaluation remains necessary. The script supports an explicit --live option after an API key is configured. That run should be paired with human review of relevance, tone, feasible actions, and factual support. API failures, refusals, and invalid output must remain visible failures. The team should record live latency and investigate explanations that cite a valid source but still make an unsupported inference.

[Streamlit AppTest documentation](https://docs.streamlit.io/develop/api-reference/app-testing/st.testing.v1.apptest)

## 4. Limitations, delivery, and next steps

The prototype covers business examples only, with one geographically limited campus route. Its program matching is a transparent preference heuristic, not a validated assessment. Credits and budget are conversation cues; accepted credits and net cost require official review. A no-match result means the reviewed catalog is insufficient, not that no suitable path exists. The app starts with current-program support to avoid treating transfer as the default solution.

The guide is project-authored coaching content and needs professional review before external use. Program summaries are dated snapshots. The current privacy detector recognizes common formats but can miss names or alternate spellings and can flag ordinary numbers. Injection markers can be paraphrased or discussed harmlessly. Output checks catch selected risks; they do not establish sentence-level truth or eliminate indirect injection. This is not a compliance certification.

Live AI sends redacted input to the configured provider. The request uses store=False, but that setting is not a promise of zero provider retention. Application events record layer/action labels only. Intake remains in Streamlit session memory while the visit is active, and the clear-session button removes application session values. The prototype should use fictional data until privacy, access controls, and retention requirements have been reviewed.

## Reproducibility and remaining submission work

The repository includes pinned direct dependencies, README, detailed setup instructions, source data, tests, an evaluation script, and a GitHub Actions configuration. The interface launches with python -m streamlit run app.py. Tests run with python -m pytest -q. These commands are documented for Python 3.11/3.12; local verification used 3.12. Hosted Actions and a clean installation on another computer remain to be checked.

Before submission, add every team member’s name to this title page and document actual contributions in TEAM.md. Publish the source to GitHub, run the live cases on the team’s own account, review the findings, and record an 8–10 minute screen demonstration. The supplied recording plan covers the student problem, actual interaction, architecture, sources, edge cases, results, limitations, and team roles. No MP4 or hosted repository is represented as already completed.

## Program references

[WGU — Business Management](https://www.wgu.edu/online-business-degrees/business-management-bachelors-program.html)

[SNHU — Online Business Administration](https://www.snhu.edu/online-degrees/bachelors/bs-in-business-administration)

[Texas State — Management BBA catalog](https://mycatalog.txstate.edu/undergraduate/mccoy-business-administration/management/management-bba/management-bba.pdf)
