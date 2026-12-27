import json
import pytest

from astrotools import create_manifest


def test_create_manifest(tmp_path):
    (tmp_path / "observation1.fits").write_bytes(b"data1")
    (tmp_path / "observation2.fits").write_bytes(b"data2")

    result = create_manifest(tmp_path)

    assert result["file_count"] == 2
    assert result["total_size_bytes"] == 10


def test_manifest_with_checksums(tmp_path):
    path = tmp_path / "observation.fits"
    path.write_bytes(b"astronomical data")

    result = create_manifest(tmp_path, include_checksums=True)

    assert "sha256" in result["files"][0]
    assert len(result["files"][0]["sha256"]) == 64


def test_manifest_json_export(tmp_path):
    (tmp_path / "observation.fits").write_bytes(b"data")
    output = tmp_path / "results" / "manifest.json"

    create_manifest(tmp_path, output_path=output)

    assert output.is_file()

    with output.open(encoding="utf-8") as file:
        saved = json.load(file)

    assert saved["file_count"] == 1


def test_missing_directory():
    with pytest.raises(NotADirectoryError):
        create_manifest("missing_dataset")