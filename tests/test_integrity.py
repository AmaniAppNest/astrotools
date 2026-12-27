import hashlib

import pytest

from astrotools import calculate_checksum


def test_checksum_matches_sha256(tmp_path):
    file_path = tmp_path / "sample.fits"
    content = b"synthetic astronomical data"
    file_path.write_bytes(content)

    expected = hashlib.sha256(content).hexdigest()

    assert calculate_checksum(file_path) == expected


def test_checksum_missing_file():
    with pytest.raises(FileNotFoundError):
        calculate_checksum("missing.fits")


def test_checksum_invalid_chunk_size(tmp_path):
    file_path = tmp_path / "sample.dat"
    file_path.write_bytes(b"test")

    with pytest.raises(ValueError):
        calculate_checksum(file_path, chunk_size=0)


def test_checksum_chunked_reading(tmp_path):
    file_path = tmp_path / "large_sample.dat"
    content = b"A" * 10000
    file_path.write_bytes(content)

    expected = hashlib.sha256(content).hexdigest()

    assert calculate_checksum(file_path, chunk_size=1024) == expected
