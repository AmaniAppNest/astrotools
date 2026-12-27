import json

import pytest

from astrotools import create_provenance


def test_create_provenance():
    result = create_provenance(
        workflow="astronomical_processing",
        inputs=["observation.fits"],
        outputs=["processed.fits"],
        parameters={"threshold": 0.5},
    )

    assert result["workflow"] == "astronomical_processing"
    assert result["status"] == "success"
    assert result["inputs"][0]["path"] == "observation.fits"
    assert result["outputs"] == ["processed.fits"]
    assert result["parameters"]["threshold"] == 0.5


def test_provenance_with_checksums(tmp_path):
    input_file = tmp_path / "observation.fits"
    input_file.write_bytes(b"test astronomical data")

    result = create_provenance(
        workflow="test_workflow",
        inputs=[input_file],
        include_checksums=True,
    )

    assert "sha256" in result["inputs"][0]
    assert len(result["inputs"][0]["sha256"]) == 64


def test_provenance_json_export(tmp_path):
    output = tmp_path / "results" / "provenance.json"

    create_provenance(
        workflow="test_workflow",
        output_path=output,
    )

    assert output.is_file()

    with output.open(encoding="utf-8") as file:
        saved = json.load(file)

    assert saved["workflow"] == "test_workflow"


def test_invalid_workflow():
    with pytest.raises(ValueError):
        create_provenance(workflow="")


def test_invalid_status():
    with pytest.raises(ValueError):
        create_provenance(
            workflow="test_workflow",
            status="unknown",
        )