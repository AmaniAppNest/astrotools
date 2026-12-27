"""Example of submitting and monitoring scientific jobs with Slurm."""

import shutil
from pathlib import Path

from astrotools import run_command


def main():
    required_commands = ["sbatch", "squeue", "sacct"]

    for command in required_commands:
        if shutil.which(command) is None:
            print(f"Slurm command '{command}' is not available.")
            print("This example requires access to a Slurm HPC environment.")
            return

    job_script = Path("examples/analysis_job.sh")

    if not job_script.is_file():
        print(f"Job script not found: {job_script}")
        return

    print("Submitting scientific job...")

    submission = run_command(
        ["sbatch", str(job_script)]
    )

    print("Submission status:", submission["status"])
    print("Output:", submission["stdout"])
    print("Error:", submission["stderr"])

    if submission["status"] != "success":
        return

    print("\nChecking Slurm queue...")

    queue = run_command(["squeue", "--me"])

    print(queue["stdout"])

    print("\nChecking job accounting...")

    accounting = run_command(
        ["sacct", "--user", str(__import__("getpass").getuser())]
    )

    print(accounting["stdout"])


if __name__ == "__main__":
    main()