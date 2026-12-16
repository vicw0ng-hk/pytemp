import subprocess
from pathlib import Path
from unittest.mock import patch

from scripts.check_on_stop import run_checks


def test_pass_allows_stop(tmp_path: Path) -> None:
    with patch("scripts.check_on_stop.subprocess.run") as run:
        run.return_value = subprocess.CompletedProcess(["mise"], 0, "5 passed")

        assert run_checks(tmp_path, stop_hook_active=False) == {}
        assert run.call_args.args[0] == ["mise", "run", "check"]
        assert run.call_args.kwargs["cwd"] == tmp_path


def test_first_failure_blocks_stop(tmp_path: Path) -> None:
    with patch("scripts.check_on_stop.subprocess.run") as run:
        run.return_value = subprocess.CompletedProcess(["mise"], 1, "pytest failed")

        result = run_checks(tmp_path, stop_hook_active=False)

    assert result["decision"] == "block"
    assert "pytest failed" in result["reason"]


def test_repeat_failure_warns_without_blocking(tmp_path: Path) -> None:
    with patch("scripts.check_on_stop.subprocess.run") as run:
        run.return_value = subprocess.CompletedProcess(["mise"], 1, "Ruff failed")

        result = run_checks(tmp_path, stop_hook_active=True)

    assert set(result) == {"systemMessage"}
    assert "Ruff failed" in result["systemMessage"]


def test_missing_mise_reports_setup_failure(tmp_path: Path) -> None:
    with patch(
        "scripts.check_on_stop.subprocess.run", side_effect=FileNotFoundError("mise")
    ):
        result = run_checks(tmp_path, stop_hook_active=False)

    assert result["decision"] == "block"
    assert "Could not run `mise run check`" in result["reason"]
