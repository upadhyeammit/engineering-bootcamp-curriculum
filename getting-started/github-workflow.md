# Git and GitHub Workflow

## The basic idea

Git records changes to files over time. A Git repository is a project whose history is tracked by Git. GitHub hosts repositories online and provides collaboration features.

## Essential vocabulary

- **Working tree:** the files currently checked out on your computer.
- **Commit:** a saved checkpoint in the repository history.
- **Branch:** a separate line of work.
- **Remote:** a repository location outside the local working copy.
- **Push:** send local commits to a remote repository.
- **Pull:** bring remote changes into the local repository.

## First-time identity setup

Use your own name and email address. Do not use another learner's identity.

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
git config --global --list
```

Replace the example values before running the commands.

## Everyday workflow

From inside a repository:

```bash
git status
git add path/to/file
git diff --cached
git commit -m "Describe the change"
git status
```

Only add files that you intend to include. Inspect staged changes before committing.

## Working with GitHub

Clone a repository using its HTTPS or SSH URL, depending on the authentication method configured on the workstation:

```bash
git clone REPOSITORY_URL
cd REPOSITORY_DIRECTORY
```

After committing local work, push the branch when ready:

```bash
git push
```

The first push of a new branch may require an upstream command suggested by Git.

## Good commit messages

Prefer short messages that describe the change:

- `Add input validation to marks calculator`
- `Document Linux file permissions lab`
- `Fix SQL query for course results`

Avoid messages such as `changes`, `final`, or `stuff`.

## Important safety

Never commit passwords, tokens, private keys, recovery codes, database credentials, or personal data. If a secret is committed, deleting it in a later commit does not make it safe; tell the mentor immediately and rotate the exposed credential.
