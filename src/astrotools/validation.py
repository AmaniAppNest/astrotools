"""Validation utilities for astronomical FITS files."""

from pathlib import Path
from astropy.io import fits


def validate_fits(file_path, required_keywords=None):
    """Validate a FITS file and check required primary-header keywords."""
    path = Path(file_path)
    issues = []

    if not path.is_file():
        return {
            "file_name": path.name,
            "valid": False,
            "issues": [f"File not found: {path}"],
        }

    try:
        with fits.open(path, mode="readonly", memmap=True) as hdul:
            hdul.verify("exception")

            if required_keywords:
                header = hdul[0].header
                for keyword in required_keywords:
                    if keyword not in header:
                        issues.append(
                            f"Required FITS keyword missing: {keyword}"
                        )

    except Exception as exc:
        issues.append(f"FITS validation failed: {exc}")

    return {
        "file_name": path.name,
        "valid": not issues,
        "issues": issues,
    }