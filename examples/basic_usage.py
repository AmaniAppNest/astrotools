"""Basic examples of using AstroTools as a reusable Python library."""

from astrotools import (
    inspect_fits,
    validate_fits,
    calculate_checksum,
    create_manifest,
    create_provenance,
)


# 1. Inspect an astronomical FITS observation.
metadata = inspect_fits("data/observation.fits")
print("FITS metadata:")
print(metadata)


# 2. Validate the FITS file.
validation = validate_fits(
    "data/observation.fits",
    required_keywords=["OBJECT"],
)
print("\nValidation:")
print(validation)


# 3. Calculate a file checksum.
checksum = calculate_checksum("data/observation.fits")
print("\nSHA-256 checksum:")
print(checksum)


# 4. Create an inventory of a dataset directory.
manifest = create_manifest(
    "data",
    include_checksums=True,
)
print("\nDataset inventory:")
print(manifest)


# 5. Record the processing parameters and input file.
provenance = create_provenance(
    workflow="basic_observation_inspection",
    inputs=["data/observation.fits"],
    parameters={"validation_keyword": "OBJECT"},
    status="success",
    include_checksums=True,
)
print("\nWorkflow provenance:")
print(provenance)