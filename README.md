# Git sandbox

A small place to try branches, commits and GitHub Actions. The tests create temporary repositories and never push.

With Git, Make and Python 3.11+ installed, run

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-dev.txt
make verify
```

`make test` runs the Git exercises with the standard library. `make build` writes a checked ZIP of the latest commit to `build/test.zip`. Uncommitted edits stay out of it.

Pushes run the checks immediately unless the branch starts with `codex/`, `dependabot/` or `pr/`. Use those prefixes for pull requests. To check one before opening a PR, use **Actions → Verify → Run workflow** and select the branch. Every PR update runs the full suite and supersedes the previous run for that PR.
