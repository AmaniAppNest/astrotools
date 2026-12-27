"""Utilities for recording scientific workflow provenance."""

import json
from datetime import datetime, timezone
from pathlib import Path

from .integrity import calculate_checksum


def create_provenance(
    workflow,
    inputs=None,
    outputs=None,
    parameters=None,
    status="success",
    software_name="AstroTools",
    software_version="0.1.0",
    include_checksums=False,
    output_path=None,
):
    """
    Create a provenance record for a scientific workflow.

    Parameters
    ----------
    workflow : str
        Name of the scientific workflow.
    inputs : list, optional
        Input file paths.
    outputs : list, optional
        Output file paths.
    parameters : dict, optional
        Processing parameters.
    status : str
        Workflow status, e.g. success or failed.
    software_name : str
        Name of the software used.
    software_version : str
        Software version.
    include_checksums : bool
        Calculate SHA-256 checksums for existing input files.
    output_path : str or Path, optional
        Save the provenance record as JSON.

    Returns
    -------
    dict
        Scientific workflow provenance record.
    """
    if not isinstance(workflow, str) or not workflow.strip():
        raise ValueError("workflow must be a non-empty string")

    if status not in {"success", "failed", "running"}:
        raise ValueError("status must be success, failed or running")

    inputs = inputs or []
    outputs = outputs or []
    parameters = parameters or {}

    input_records = []

    for item in inputs:
        path = Path(item)

        record = {"path": str(path)}

        if include_checksums and path.is_file():
            record["sha256"] = calculate_checksum(path)

        input_records.append(record)

    record = {
        "workflow": workflow,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "status": status,
        "inputs": input_records,
        "outputs": [str(item) for item in outputs],
        "parameters": parameters,
        "software": {
            "name": software_name,
            "version": software_version,
        },
    }

    if output_path is not None:
        destination = Path(output_path)
        destination.parent.mkdir(parents=True, exist_ok=True)

        with destination.open("w", encoding="utf-8") as file:
            json.dump(record, file, indent=4)

    return record