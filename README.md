# pytemp

A Python starter with a `src/` package layout, a locked uv environment, and one check command for local development, commits, agents, and CI.

## Getting started

Create a repo with GitHub's **Use this template** button, then clone it. Install [mise](https://mise.jdx.dev/getting-started.html) and make sure `mise` is on the `PATH` seen by Git and your coding agents. From the repo root:

```sh
mise trust       # review and trust this checkout's mise.toml
mise install     # installs the pinned uv version
mise run setup   # uv installs Python and dependencies; pre-commit installs the Git hook
mise run check
```

uv selects a managed Python 3.13 interpreter using `.python-version`. Add dependencies with `mise exec -- uv add PACKAGE` or `mise exec -- uv add --dev PACKAGE`, and commit the updated `uv.lock`. To make the template yours, change the project name and description in `pyproject.toml`, rename `src/pytemp/` and update its test imports, then run `mise exec -- uv lock`.

## Commands

| Command | What it does |
| --- | --- |
| `mise run check` | Run all checks below without editing source files |
| `mise run format` | Apply Ruff formatting |
| `mise run format:check` | Check Ruff formatting |
| `mise run lint` | Run Ruff lint rules |
| `mise run typecheck` | Run Pyrefly |
| `mise run test` | Run pytest; use `mise run test -- -k NAME` to select tests |

Every commit runs the whole gate, including doc-only commits. GitHub Actions runs the same gate on pull requests and pushes to `main` or `master`.

## Coding agents

Start Codex or Claude Code from the repo root after setup. Codex loads `.codex/hooks.json`; approve the project Stop hook in `/hooks` if prompted. Claude Code loads `.claude/settings.json`; use `/hooks` to confirm the Stop hook is active. Restart existing sessions after adding the configuration.

Both Stop hooks run `mise run check`. On the first failure the hook asks the agent to fix it. It runs the checks again after that retry and warns instead of blocking forever if they still fail. The Git hook and CI remain independent checks. The supplied Codex command uses a POSIX shell (macOS/Linux).

## References

- [FastAPI's full-stack template](https://github.com/fastapi/full-stack-fastapi-template) uses uv, centralized tool config, and repo-local pre-commit hooks.
- [Requests](https://github.com/psf/requests) uses a `src/` package layout and runs its local test command in GitHub Actions.

## License

This template is licensed under the [GNU Affero General Public License v3.0](LICENSE) (`AGPL-3.0-only`).
