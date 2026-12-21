## Agent skills

### Issue tracker

Issues and specs live in GitHub Issues on `raadon96/factory-pulse`, managed with the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.


## Git

### Workflow

#### Branches

- `main`: release branch and GitHub default.
- `dev`: integration branch.
- Never commit to `main` directly; fixes go through `dev` and a release.

#### Feature work

- Branch off `dev`, never `main`.
- Worktrees default to `main`, so base them on `dev` explicitly.
- For work on a GitHub issue, create the branch with `gh issue develop <issue> --base dev --name <branch> --checkout`. This links the branch to the issue, in its Development section. For a worktree, drop `--checkout`, then `git fetch` and base the worktree on the new branch.
- For a branch with no issue (see Branch naming), use `git switch -c <branch> dev`.
- The pre-commit hook runs the checks on `git commit`; if a commit prints no hook output, run `uv run pre-commit install`.

### Branch naming

Format: `<type>/<issue-number>-<short-slug>`

Types (use only these):
- `feat` – new feature or capability
- `fix` – bug fix
- `refactor` – code restructuring without behavior change
- `docs` – documentation only
- `test` – adding or fixing tests
- `chore` – maintenance (config, dependencies, `.gitignore`, cleanup)

Rules:
- Always include the GitHub issue number. If there is no issue, ask before creating the branch; once approved, name it `<type>/<short-slug>`.
- If a change spans several types, pick the main one.

### Attribution

- Never credit Claude or Claude Code as a contributor: no `Co-Authored-By` trailer in commits, no "Generated with Claude Code" line in PR bodies, issues or comments.
