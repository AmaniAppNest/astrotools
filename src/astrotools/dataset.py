"""Dataset inventory and manifest utilities."""

import json
from pathlib import Path

from .integrity import calculate_checksum


def create_manifest(directory, include_checksums=False, output_path=None):
    """Create an inventory of files in a dataset directory."""

    root = Path(directory)

    if not root.is_dir():
        raise NotADirectoryError(f"Dataset directory not found: {root}")

    files = []

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue

        entry = {
            "file_name": path.name,
            "relative_path": str(path.relative_to(root)),
            "size_bytes": path.stat().st_size,
        }

        if include_checksums:
            entry["sha256"] = calculate_checksum(path)

        files.append(entry)

    manifest = {
        "dataset_directory": str(root.resolve()),
        "file_count": len(files),
        "total_size_bytes": sum(item["size_bytes"] for item in files),
        "files": files,
    }

    if output_path is not None:
        output = Path(output_path)
        output.parent.mkdir(parents=True, exist_ok=True)

        with output.open("w", encoding="utf-8") as file:
            json.dump(manifest, file, indent=4)

    return manifest