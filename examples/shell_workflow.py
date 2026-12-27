"""Example astronomical data workflow using AstroTools."""

from pathlib import Path

from astrotools import (
    inspect_fits,
    validate_fits,
    calculate_checksum,
    create_manifest,
    create_provenance,
)


def main():
    data_directory = Path("data")

    if not data_directory.is_dir():
        print("Data directory not found.")
        return

    fits_files = sorted(data_directory.glob("*.fits"))

    if not fits_files:
        print("No FITS files found.")
        return

    for fits_file in fits_files:
        print(f"\nProcessing: {fits_file.name}")

        metadata = inspect_fits(fits_file)
        print("FITS metadata:", metadata)

        validation = validate_fits(fits_file)

        if not validation["valid"]:
            print("Validation failed:", validation["issues"])
            continue

        checksum = calculate_checksum(fits_file)
        print("SHA-256:", checksum)

        create_provenance(
            workflow="astronomical_data_inspection",
            inputs=[fits_file],
            parameters={"validation": "FITS structure"},
            status="success",
            include_checksums=True,
            output_path=Path("results") / f"{fits_file.stem}_provenance.json",
        )

    manifest = create_manifest(
        data_directory,
        include_checksums=True,
        output_path="results/dataset_manifest.json",
    )

    print("\nDataset inventory:")
    print("Files:", manifest["file_count"])
    print("Total bytes:", manifest["total_size_bytes"])


if __name__ == "__main__":
    main()