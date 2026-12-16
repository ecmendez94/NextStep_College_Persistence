# Publish this repository to GitHub

No GitHub account was connected while this package was built. These steps create the real hosted repository using your account.

## Simple browser method

1. Sign in to GitHub and choose **New repository**.
2. Name it `nextstep-college-persistence`. Choose visibility according to your course's sharing requirements.
3. Create the empty repository.
4. Choose **uploading an existing file** or **Add file → Upload files**.
5. Upload the **contents** of this extracted folder so `README.md` and `app.py` are at the repository root. Do not upload only the ZIP.
6. Include `.github/workflows/tests.yml` and `.streamlit/config.toml` if your file browser hides dot folders. Git is the more reliable method for those.
7. Commit the files. Verify that the README renders, the `data/` directory is present, and the Actions tests run.
8. Copy your actual repository URL into the course submission and `docs/TEAM.md`.

## Git command method

Run inside the extracted folder after creating an empty GitHub repository:

```bash
git init -b main
git add .
git commit -m "Build NextStep college persistence prototype"
git remote add origin https://github.com/YOUR-USERNAME/nextstep-college-persistence.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your real account name. Authenticate through GitHub's supported sign-in flow. Never put an API token or password in the remote URL.

## Before sharing

- Run the tests and inspect the app.
- Add confirmed teammate names and actual contributions.
- Keep `.env`, `.venv`, credentials, and real student records out of Git.
- Use the real repository URL; a local folder or ZIP is not a hosted GitHub repository.
