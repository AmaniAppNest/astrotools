"""Data integrity utilities for astronomical datasets."""

import hashlib
from pathlib import Path


def calculate_checksum(file_path, algorithm="sha256", chunk_size=8 * 1024 * 1024):
    """
    Calculate a file checksum using chunk-based reading.

    Parameters
    ----------
    file_path : str or pathlib.Path
        Path to the file.
    algorithm : str
        Hash algorithm (default: sha256).
    chunk_size : int
        Number of bytes read per iteration (default: 8 MiB).

    Returns
    -------
    str
        Hexadecimal checksum.
    """
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    try:
        digest = hashlib.new(algorithm)
    except ValueError as exc:
        raise ValueError(f"Unsupported hash algorithm: {algorithm}") from exc

    with path.open("rb") as file:
        while chunk := file.read(chunk_size):
            digest.update(chunk)

    return digest.hexdigest()
