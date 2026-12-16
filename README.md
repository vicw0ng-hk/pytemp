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

uv installs the exact Python version pinned in `.python-version` (currently 3.15.3). Add dependencies with `mise exec -- uv add PACKAGE` or `mise exec -- uv add --dev PACKAGE`, and commit the updated `uv.lock`. To make the template yours, change the project name and description in `pyproject.toml`, rename `src/pytemp/` and update its test imports, then run `mise exec -- uv lock`.

To refresh dependencies, run `mise exec -- uv lock --upgrade` and then `mise run check`. Prereleases are excluded by default for this template. When updating Python, edit `.python-version` too; update `requires-python` in `pyproject.toml` if the minimum supported minor version changes.

## Commands

| Command | What it does |
| --- | --- |
| `mise run check` | Check formatting, lint, types, and unit tests without editing source files |
| `mise run format` | Apply Ruff formatting |
| `mise run fix` | Apply safe Ruff lint fixes |
| `mise run format:check` | Check Ruff formatting |
| `mise run lint` | Run Ruff lint rules |
| `mise run typecheck` | Run Pyrefly |
| `mise run test` | Run pytest; use `mise run test -- -k NAME` to select tests |
| `mise run coverage` | Report line and branch coverage without enforcing a percentage |

Run focused tests while editing and use `mise run check` before handing off. The check tasks share a `uv sync --locked` step and then run from that environment without resyncing or rewriting `uv.lock`. Use `format` and `fix` when you intend to edit files.

Every commit runs the whole gate, including doc-only commits. GitHub Actions runs it independently on pull requests and pushes to `main` or `master`. For downstream projects, make the CI check required if it should gate merging. When a suite grows, keep quick unit checks local and add slower integration or compatibility checks in CI.

For bug fixes, aim for a regression test that fails before the fix. The starter also has a Hypothesis example: a greeting must preserve its input even for empty or arbitrary Unicode names. Use coverage to find untested behavior, not as a substitute for good assertions.

## Coding agents

Start Codex or Claude Code from the repo root after setup. Codex loads `.codex/hooks.json`; approve the project Stop hook in `/hooks` if prompted. Claude Code loads `.claude/settings.json`; use `/hooks` to confirm the Stop hook is active. Restart existing sessions after adding the configuration.

Both Stop hooks run `mise run check`. On the first failure the hook asks the agent to fix it. It runs the checks again after that retry and warns instead of blocking forever if they still fail. The Git hook and CI remain independent checks. The supplied Codex command uses a POSIX shell (macOS/Linux).

Both agents use [the same project instructions](AGENTS.md). For substantial changes, consider an independent review: give a second reviewer the original requirements and the diff, and have a human review any changes to the checks themselves. If agents work in parallel, use separate Git worktrees and virtual environments.

## References

- [FastAPI's full-stack template](https://github.com/fastapi/full-stack-fastapi-template) uses uv, centralized tool config, and repo-local pre-commit hooks.
- [Requests](https://github.com/psf/requests) uses a `src/` package layout and runs its local test command in GitHub Actions.

## License

This template is licensed under the [GNU Affero General Public License v3.0](LICENSE) (`AGPL-3.0-only`).
