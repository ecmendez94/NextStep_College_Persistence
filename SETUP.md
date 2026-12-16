# Setup instructions

## 1. Extract the files

Download and extract the ZIP. Open a terminal **inside the folder containing `app.py`**. Keep `data/` and `nextstep/` beside it. You do not run the app by pasting the entire folder into one notebook cell.

## 2. Check Python

```bash
python --version
```

Use Python 3.11 or 3.12. On some Macs the command is `python3`; on Windows `py -3.12` may be the available launcher.

## 3. Create a private environment

```bash
python -m venv .venv
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If activation is restricted, you can call `.venv\Scripts\python.exe` directly instead of changing your machine's security policy.

## 4. Install and start

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Visit the URL printed in the terminal. Start in **Practice** mode and submit a fictional concern. Stop the server with Ctrl+C in the terminal.

## 5. Turn on real AI

Select **Live AI** in the sidebar. Enter an OpenAI API key using the password field; do not paste it into source code or GitHub. You can instead set the environment variable in your terminal before starting Streamlit.

macOS/Linux, hidden input:

```bash
read -s OPENAI_API_KEY
export OPENAI_API_KEY
python -m streamlit run app.py
```

For Windows or if you are unfamiliar with shell variables, the app's password field is simpler. The default model is configurable in the sidebar or through `OPENAI_MODEL`.

An active API key, available model, and API billing are required. If the request fails or output validation fails, the app reports that no validated response can be displayed. It does not print provider errors or silently switch modes.

## 6. Check the project

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
python scripts/evaluate.py
```

For live evaluation, set `OPENAI_API_KEY` in the shell and run:

```bash
python scripts/evaluate.py --live
```

Review the generated explanations yourself. A passing workflow check is not proof that the writing is good or that every claim is supported.

## Common problems

| Problem | What to do |
|---|---|
| `No module named streamlit` | Install requirements with the same Python used to launch Streamlit |
| Port 8501 is busy | Run `python -m streamlit run app.py --server.port 8502` |
| App cannot find the source files | Restore the `data/` directory next to `app.py` |
| No program is suggested | Check the career field, format, internet access, campus access, and study-time responses; the directory only contains three business examples |
| Live mode cannot produce a plan | Check API access, billing, network, and model choice; use Practice to test the interface independently |
| Student information appears in a test | Use only the fictional fixtures and review the privacy limitations; do not use real student records |

## Optional Streamlit Community Cloud deployment

Push the source folder to GitHub, select `app.py` as the entrypoint, and use the platform's secrets/settings for credentials. Before making it public, add authentication and rate limiting and review institutional privacy requirements. No public deployment has been performed in this package.
