"""Utilities for inspecting astronomical FITS files."""

from pathlib import Path

from astropy.io import fits


def inspect_fits(file_path):
    """
    Inspect a FITS file and return its basic metadata.

    Parameters
    ----------
    file_path : str or pathlib.Path
        Path to the FITS file.

    Returns
    -------
    dict
        File metadata, HDU information and image dimensions.
    """
    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(f"FITS file not found: {path}")

    result = {
        "file_name": path.name,
        "file_size_bytes": path.stat().st_size,
        "hdus": [],
    }

    try:
        with fits.open(path, mode="readonly", memmap=True) as hdul:
            result["number_of_hdus"] = len(hdul)

            for index, hdu in enumerate(hdul):
                info = {
                    "index": index,
                    "type": type(hdu).__name__,
                    "name": hdu.name,
                    "header": dict(hdu.header),
                    "dimensions": None,
                    "data_type": None,
                }

                if hdu.data is not None:
                    info["dimensions"] = list(hdu.data.shape)
                    info["data_type"] = str(hdu.data.dtype)

                result["hdus"].append(info)

    except Exception as exc:
        raise ValueError(f"Unable to read FITS file {path}: {exc}") from exc

    return result
