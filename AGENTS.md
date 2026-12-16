# Project instructions

- Keep package code under `src/` and tests under `tests/`.
- Use uv for Python and dependencies and mise for project commands. Justify new dependencies and commit the updated `uv.lock`.
- Read the relevant code and tests first. Keep changes focused and preserve public behavior unless the task calls for changing it.
- For bug fixes, reproduce the bug with a failing regression test before fixing it when practical. Run focused tests as you work. Keep unit tests independent of external services and production credentials.
- Do not bypass hooks, weaken assertions, skip tests, or silence lint or type errors to get a green check. Explain any necessary exception and flag changes to tests, tool configuration, hooks, or CI for human review.
- Review the final diff and run `mise run check` before handoff. Report what you ran and any failures or checks you could not run.
