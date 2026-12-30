# Lab 1 — Version Control Systems

**Student:** Eyerusalem Atnafu Wondimu

## Objective
Practice basic version control with Git and GitHub: create a repository, track changes, commit work, connect a remote repository, and use branches.

## Commands practiced

```bash
git config --global user.name "Eyerusalem Atnafu Wondimu"
git config --global user.email "YOUR_EMAIL@example.com"
git init
git status
git add .
git commit -m "Initial commit"
git branch
git switch -c feature-update
git add .
git commit -m "Update practical files"
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
git push -u origin feature-update
git pull
```

## Notes
- `git init` creates a local Git repository.
- `git status` shows the state of tracked and untracked files.
- `git add` stages changes.
- `git commit` saves a snapshot locally.
- A branch allows work to be developed separately.
- A pull request is used on GitHub to propose and review changes before merging.

**Important:** Replace the email and repository URL with your own details. Run the commands on your computer; do not submit this command list as proof that commands were executed.
