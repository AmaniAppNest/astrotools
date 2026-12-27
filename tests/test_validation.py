import numpy as np
from astropy.io import fits

from astrotools import validate_fits


def create_test_fits(path):
    data = np.ones((10, 10))
    header = fits.Header()
    header["OBJECT"] = "Test observation"
    header["TELESCOP"] = "Test telescope"
    fits.writeto(path, data, header)


def test_valid_fits(tmp_path):
    path = tmp_path / "valid.fits"
    create_test_fits(path)

    result = validate_fits(path, ["OBJECT", "TELESCOP"])

    assert result["valid"] is True
    assert result["issues"] == []


def test_missing_keyword(tmp_path):
    path = tmp_path / "missing_keyword.fits"
    create_test_fits(path)

    result = validate_fits(path, ["OBJECT", "INSTRUME"])

    assert result["valid"] is False
    assert any("INSTRUME" in issue for issue in result["issues"])


def test_missing_file():
    result = validate_fits("missing.fits")

    assert result["valid"] is False


def test_invalid_fits(tmp_path):
    path = tmp_path / "invalid.fits"
    path.write_text("Not a FITS file")

    result = validate_fits(path)

    assert result["valid"] is False