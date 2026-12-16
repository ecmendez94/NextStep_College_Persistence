# NextStep GitHub Guide

## Project repository
**Repository:** https://github.com/ecmendez94/NextStep_College_Persistence

**Author and sole contributor:** Enrique C. Mendez Jr.

The repository is published on GitHub and includes the application, README, setup instructions, tests, and project documentation.

## Work in GitHub Codespaces
1. Open the repository link above.
2. Select **Code → Codespaces**.
3. Open your existing codespace or create a new one.
4. Follow `SETUP.md` to install dependencies and run the application.

Changes made in Codespaces must be committed and pushed to appear in the GitHub repository.

## Save and publish updates
Run these commands from the repository folder:

```bash
git status
git add .
git commit -m "Update NextStep project"
git push origin main
```

Review the files listed by `git status` before staging them. Use a commit message that describes your changes.

## Download and run on another computer
```bash
git clone https://github.com/ecmendez94/NextStep_College_Persistence.git
cd NextStep_College_Persistence
```

Then follow `SETUP.md`.

## Check the project
With the Python environment activated, run:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest tests -q
python scripts/evaluate.py
```

The standard evaluation uses Practice mode. Live AI evaluation requires a valid API key and a separate run.