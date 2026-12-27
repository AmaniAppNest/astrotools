"""Utilities for executing and monitoring scientific commands."""

import subprocess
import time
from pathlib import Path


def run_command(command, timeout=None, working_directory=None, log_file=None):
    """
    Execute an external command and capture its output.

    Parameters
    ----------
    command : list
        Command and arguments, e.g. ["python", "analysis.py"].
    timeout : float, optional
        Maximum execution time in seconds.
    working_directory : str or Path, optional
        Directory in which to execute the command.
    log_file : str or Path, optional
        Optional path for saving execution logs.

    Returns
    -------
    dict
        Execution status, output, error, return code and duration.
    """
    if not isinstance(command, (list, tuple)) or not command:
        raise ValueError("command must be a non-empty list or tuple")

    if not all(isinstance(arg, str) for arg in command):
        raise TypeError("All command arguments must be strings")

    if timeout is not None and timeout <= 0:
        raise ValueError("timeout must be greater than zero")

    start_time = time.time()

    try:
        completed = subprocess.run(
            command,
            cwd=working_directory,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            shell=False,
        )

        return_code = completed.returncode
        stdout = completed.stdout
        stderr = completed.stderr
        status = "success" if return_code == 0 else "failed"

    except subprocess.TimeoutExpired as exc:
        return_code = None
        stdout = exc.stdout or ""
        stderr = exc.stderr or ""
        status = "timeout"

    except FileNotFoundError as exc:
        return_code = None
        stdout = ""
        stderr = str(exc)
        status = "failed"

    end_time = time.time()

    result = {
        "command": list(command),
        "status": status,
        "return_code": return_code,
        "stdout": stdout,
        "stderr": stderr,
        "start_time": start_time,
        "end_time": end_time,
        "duration_seconds": end_time - start_time,
    }

    if log_file is not None:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)

        with log_path.open("w", encoding="utf-8") as file:
            file.write(f"Command: {command}\n")
            file.write(f"Status: {status}\n")
            file.write(f"Return code: {return_code}\n")
            file.write(f"Duration: {result['duration_seconds']:.4f} seconds\n")
            file.write("\n--- Standard output ---\n")
            file.write(stdout)
            file.write("\n--- Standard error ---\n")
            file.write(stderr)

    return result