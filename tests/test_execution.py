import sys
import pytest

from astrotools import run_command


def test_successful_command():
    result = run_command([
        sys.executable, "-c", "print('Scientific task completed')"
    ])

    assert result["status"] == "success"
    assert result["return_code"] == 0
    assert "Scientific task completed" in result["stdout"]


def test_failed_command():
    result = run_command([
        sys.executable, "-c", "raise SystemExit(2)"
    ])

    assert result["status"] == "failed"
    assert result["return_code"] == 2


def test_command_timeout():
    result = run_command(
        [sys.executable, "-c", "import time; time.sleep(3)"],
        timeout=1,
    )

    assert result["status"] == "timeout"


def test_execution_log(tmp_path):
    log = tmp_path / "logs" / "execution.log"

    run_command(
        [sys.executable, "-c", "print('Test output')"],
        log_file=log,
    )

    assert log.is_file()
    assert "Test output" in log.read_text(encoding="utf-8")


def test_invalid_command():
    with pytest.raises(ValueError):
        run_command([])