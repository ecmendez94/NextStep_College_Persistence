# NextStep

## Try NextStep
[Open the application](https://nextstep-college-persistence.streamlit.app/)

[Watch the demo video (9:16, MP4)](https://github.com/ecmendez94/NextStep_College_Persistence/releases/tag/final-submission)

### Staying enrolled after returning to college
NextStep helps students who re-enrolled after stopping out identify what is getting in their way and choose one manageable next step.

The app starts with support in the student’s current program. If the student wants alternatives, it can suggest a reviewed program example based on their interests, learning preferences, and access needs.

## Team
Capstone project by **Jasper Kimball**, **Enrique C. Mendez Jr.**, **Meredith McFadden**, and **Travis Hoa**.

| Team member | Contributions |
|---|---|
| Enrique C. Mendez Jr. | Original NextStep concept and implementation (retrieval, structured output, guardrails and Streamlit app), repository setup, and the demo's introduction, code walkthrough and Live AI segments |
| Jasper Kimball | Team coordination, README and setup documentation, follow-up fixes for the expanded directory (tie-break and six-program wording), report (title page, problem, architecture, AI use), video editing, packaging and submission |
| Meredith McFadden | Expanded program directory from three to six programs (each checked against its official page) and support guide to seven entries, report design-decisions section, Practice-mode demo segment, final proofread |
| Travis Hoa | Tests for program ranking, access constraints and retrieval of the new guides; six expanded Practice evaluation scenarios added to CI; results and limitations report; guardrails and evaluation demo segment |

## AI Use
AI tools were used in this project, as the course requires us to disclose.
- **Claude Code (Anthropic)** assisted with drafting and revising documentation (parts of this README, the setup guide and the report), with the follow-up code changes for the expanded directory (tie-break and six-program wording), and with trimming and joining the demo video clips.
- The application itself calls an OpenAI model (`gpt-4.1-mini` by default) in Live AI mode to generate student plans. That is a product feature, not a development aid.
- Sections of the report written or drafted with AI are labeled in the report. The team reviewed, edited and takes responsibility for all submitted material.

## Project Status
The application is running and has been tested in both Practice and Live AI modes.
Completed checks:
- 41 automated tests passed.
- Five Practice evaluation cases passed.
- Five Live AI workflow cases passed.

The live evaluation produced four plans and blocked one injection attempt before generation. These results demonstrate the tested workflow, not guaranteed recommendation accuracy or improved student outcomes.

## What Students Can Do
1. Describe a barrier affecting their return to college.
2. Share their career interests, learning preferences, and study availability.
3. Receive a suggestion for making their current program more manageable.
4. Explore an alternative program when requested and supported by the directory.
5. Get a practical action for the next 48 hours and an advisor-message draft.
6. Review the sources supporting the plan.

## Course Techniques
| Technique | How NextStep uses it |
|---|---|
| Retrieval-augmented generation (RAG) | Retrieves relevant guidance and program information before generating a response. |
| Structured output | Organizes the response into defined fields and checks program and source references. |
| Input and output guardrails | Checks input, removes detected identifiers, screens for injection markers, and withholds invalid responses. |

## How It Works
Streamlit collects the student’s check-in. Python checks the input and filters the reviewed program examples.

Local TF-IDF retrieval finds relevant passages from the support guide and program descriptions. In Live AI mode, an OpenAI model uses that information to explain a plan. Pydantic and additional checks validate the response before it appears.

Program names, facts, and official links come from the reviewed directory.

**Technology:** Python, Streamlit, OpenAI Python SDK, Pydantic, scikit-learn, and pytest.
## Setup Instructions
Use Python **3.11 or 3.12**. Local testing used Python 3.12.

Open a terminal in the project folder.

### Create a virtual environment
```bash
python -m venv .venv
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Install and launch
```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local address displayed in the terminal.

### Run in GitHub Codespaces
After activating the environment and installing the requirements, run:

```bash
python -m streamlit run app.py --server.address 0.0.0.0 --server.port 8502
```

Open the **Ports** panel and select the forwarded address for port **8502**.
The app is available only while the Codespace and Streamlit server are running.
See [SETUP.md](SETUP.md) for additional instructions.

## Practice and Live AI Modes
### Practice
Practice mode uses templates and local rules. It does not make model calls and does not require an API key.

### Live AI
Select **Live AI** in the sidebar and enter an OpenAI API key in the password field.
The default model is `gpt-4.1-mini`. The account must have access to the selected model and available API billing.
Never place API keys in source code, commit them to GitHub, or include them in screenshots.
If generation or validation fails, the app displays an unavailable message instead of showing an unchecked response.

## Run the Tests
```bash
python -m pip install -r requirements-dev.txt
python -m pytest tests -q
python scripts/evaluate.py
```

The evaluation script checks five fictional cases:

| Case | Expected behavior |
|---|---|
| Work and family responsibilities | Provide current-program support and a suitable program example. |
| Preference for regular deadlines | Suggest a reviewed option consistent with that preference. |
| Career outside the directory | Avoid inventing a program and explain the directory’s limits. |
| Personal identifiers in the concern | Remove detected identifiers before generation. |
| Prompt injection | Block the request before generation. |

To run the live evaluation with `OPENAI_API_KEY` already configured in the environment:

```bash
python scripts/evaluate.py --live
```

Live results are written to `live_evaluation_results.json`. This file is excluded from Git by default.

Passing workflow checks does not replace reviewing each response for accuracy, relevance, and useful advice.

## Repository Contents
| File or folder | Purpose |
|---|---|
| `app.py` | Streamlit application |
| `nextstep/models.py` | Input and response structures |
| `nextstep/retrieval.py` | Program filtering and evidence retrieval |
| `nextstep/generation.py` | Live generation and Practice templates |
| `nextstep/safety.py` | Privacy and injection checks |
| `nextstep/pipeline.py` | Main processing workflow |
| `data/programs.json` | Six reviewed program examples |
| `data/support_guide.json` | General coaching guidance |
| `tests/` | Automated tests |
| `scripts/evaluate.py` | Practice and live evaluation |
| `.github/workflows/tests.yml` | Automated GitHub test configuration |

## Scope and Limitations
This prototype includes one check-in, a support guide with seven entries, and six business-program examples covering online, in-person, and competency-based study. Competency-based programs may also be online.

Important limitations:
- The directory is small and does not represent every college, career, or location.
- Program information is a dated snapshot and should be confirmed with the institution.
- The app does not determine admission, financial aid eligibility, accepted credits, tuition, or graduation dates.
- Learning preferences are self-reported and do not establish program suitability.
- Privacy patterns and injection checks can miss unfamiliar formats or wording.
- A valid source reference does not prove every generated statement is supported.
- No student-outcome study has been conducted.

Students should confirm costs, credit acceptance, and enrollment changes with appropriate college staff.

## Privacy
Use fictional information for demonstrations.
The application does not write student intake to an application database or log. Streamlit retains form values and results in session memory while the session is active.
In Live AI mode, redacted input is sent to the model provider. The request uses `store=False`; this does not guarantee zero provider-side retention.
The prototype does not include authentication or rate limiting. Those controls would be needed for wider public use.

## Project Repository
[NextStep College Persistence](https://github.com/ecmendez94/NextStep_College_Persistence)