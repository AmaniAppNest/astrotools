import numpy as np
import pytest
from astropy.io import fits

from astrotools import inspect_fits


def create_test_fits(path):
    data = np.ones((100, 200))
    header = fits.Header()
    header["OBJECT"] = "Test observation"
    fits.writeto(path, data, header)


def test_inspect_valid_fits(tmp_path):
    file_path = tmp_path / "test.fits"
    create_test_fits(file_path)

    result = inspect_fits(file_path)

    assert result["file_name"] == "test.fits"
    assert result["number_of_hdus"] == 1
    assert result["hdus"][0]["dimensions"] == [100, 200]
    assert result["hdus"][0]["header"]["OBJECT"] == "Test observation"


def test_inspect_missing_file():
    with pytest.raises(FileNotFoundError):
        inspect_fits("missing.fits")


def test_inspect_invalid_fits(tmp_path):
    file_path = tmp_path / "invalid.fits"
    file_path.write_text("This is not a FITS file")

    with pytest.raises(ValueError):
        inspect_fits(file_path)


def test_inspect_file_size(tmp_path):
    file_path = tmp_path / "test.fits"
    create_test_fits(file_path)

    result = inspect_fits(file_path)

    assert result["file_size_bytes"] > 0