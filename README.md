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

`.python-version` selects the Python 3.15 series; `requires-python` declares the minimum supported version. A fresh environment can pick up a newer patch supported by uv without editing the Python pin. To update an existing uv-managed installation, run `mise exec -- uv python upgrade 3.15` and then `mise run check`. If uv doesn't know about a new patch yet, update the uv version in `mise.toml` first. Pin a full patch if you need identical interpreters across environments.

Dev dependencies are unversioned in `pyproject.toml`; `uv.lock` records the exact versions used by checks. For an unbounded PyPI dev dependency, use `mise exec -- uv add --dev --raw PACKAGE`. Keep bounds when they express real compatibility requirements, such as the separately resolved `uv_build` backend.

Run `mise exec -- uv lock --upgrade` and `mise run check` to update packages manually. The template excludes prereleases and configures Dependabot to propose weekly lockfile and GitHub Actions updates for review. To rename the starter, update the project metadata, rename `src/pytemp/`, update the test imports, and run `mise exec -- uv lock`.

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

Every commit runs the whole gate, including doc-only commits. GitHub Actions runs the same command on Linux and macOS, listing each pytest test by name (including Hypothesis tests) and reporting branch coverage from that run. Coverage has no pass threshold. If CI should gate merges, make both matrix checks required in your repository rules.

For bug fixes, aim for a regression test that fails before the fix. The starter also has a Hypothesis example: a greeting must preserve its input even for empty or arbitrary Unicode names. Use coverage to find untested behavior, not as a substitute for good assertions.

## Coding agents

Start Codex or Claude Code from the repo root after setup. Codex loads `.codex/hooks.json`; approve the project Stop hook in `/hooks` if prompted. Claude Code loads `.claude/settings.json`; use `/hooks` to confirm the Stop hook is active. Restart existing sessions after adding the configuration.

Both Stop hooks run `mise run check`. On the first failure the hook asks the agent to fix it. It runs the checks again after that retry and warns instead of blocking forever if they still fail. The Git hook and CI remain independent checks. The supplied Codex command uses a POSIX shell (macOS/Linux).

Both agents use [the same project instructions](AGENTS.md). For substantial changes, consider an independent review: give a second reviewer the original requirements and the diff, and have a human review any changes to the checks themselves. If agents work in parallel, use separate Git worktrees and virtual environments.

## References

- [FastAPI's full-stack template](https://github.com/fastapi/full-stack-fastapi-template) uses uv and repo-local pre-commit hooks. Its [backend workflow](https://github.com/fastapi/full-stack-fastapi-template/blob/master/.github/workflows/test-backend.yml) reports coverage from the CI test run.
- [Requests](https://github.com/psf/requests) uses a `src/` package layout and runs its local test command in GitHub Actions.
- [PyPA's sample project](https://github.com/pypa/sampleproject/blob/main/.github/workflows/test.yml) tests on an OS matrix. This template covers the two platforms supported by its Stop hook commands.
- [uv's Python and lockfile guides](https://docs.astral.sh/uv/concepts/python-versions/) distinguish version requests from installed runtimes; [locked dependencies](https://docs.astral.sh/uv/concepts/projects/sync/#upgrading-locked-package-versions) stay unchanged until explicitly upgraded.
- [GitHub's Dependabot configuration reference](https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#versioning-strategy) describes lockfile-only updates.

## License

This template is licensed under the [GNU Affero General Public License v3.0](LICENSE) (`AGPL-3.0-only`).
