# AstroTools

**Reusable Python utilities for astronomical data management and scientific computing workflows.**

AstroTools is a modular Python library providing reusable functions for inspecting, validating, organizing and tracking astronomical datasets. It is designed to help researchers and scientific software developers incorporate common data-management operations into their own Python applications, processing scripts and automated workflows.

Rather than imposing a fixed processing pipeline, AstroTools exposes independent functions that users can import, configure and combine according to their requirements.

## Project goals

Scientific data workflows often involve repeated operations such as:

- Inspecting astronomical FITS files and their metadata.
- Checking file structure and required metadata keywords.
- Calculating checksums to support data-integrity verification.
- Creating inventories of dataset directories.
- Executing external scientific processing commands.
- Recording workflow parameters, input files and processing status.
- Supporting reproducible and traceable data-processing activities.

AstroTools provides reusable building blocks for these operations.

## Main capabilities

| Module | Function | Description |
|---|---|---|
| `fits.py` | `inspect_fits()` | Inspects FITS files and extracts HDU information, headers and image dimensions. |
| `validation.py` | `validate_fits()` | Checks FITS file readability and required primary-header keywords. |
| `integrity.py` | `calculate_checksum()` | Calculates file checksums using configurable hash algorithms and chunk-based reading. |
| `dataset.py` | `create_manifest()` | Creates dataset inventories, file-size summaries and optional SHA-256 checksums. |
| `execution.py` | `run_command()` | Executes external commands and captures output, errors, return codes and execution duration. |
| `provenance.py` | `create_provenance()` | Records workflow information, input files, parameters, software details and processing status. |

The functions are independent and can be used individually or combined into larger workflows.

## Supported data and use cases

### Astronomical data

AstroTools supports FITS (Flexible Image Transport System) files through Astropy.

Potential input datasets include:

- Astronomical observation images.
- FITS files containing scientific image data.
- FITS products with relevant metadata and header information.

The FITS inspection and validation functions operate on files supplied by the user.

Astronomical observations can be obtained independently from public resources such as ESA ESASky and NASA's Mikulski Archive for Space Telescopes (MAST). Users can then apply AstroTools to compatible files stored locally.

AstroTools does not currently provide direct archive downloads or archive-service integrations.

### General scientific datasets

The dataset inventory and checksum functions are not restricted to FITS files. They can operate on directories containing different types of scientific data files and processing outputs.

This makes them useful for dataset organization, file-integrity checks and basic data-management tasks.

## Modular design and workflow integration

AstroTools is designed as a library rather than a standalone application.

Users can import only the functions they need, provide their own file paths and parameters, and combine operations within their existing software.

For example, a custom workflow could:

1. Inspect an astronomical observation.
2. Validate its FITS structure and metadata.
3. Calculate a checksum.
4. Add the file to a dataset inventory.
5. Record the processing parameters and workflow status.

These operations can be incorporated into:

- Individual Python analysis scripts.
- Automated data-processing workflows.
- Linux command-line environments.
- Scientific data-management applications.
- Larger processing systems.
- HPC workflows and scheduler-based environments.

The modular structure allows common operations to be reused without requiring users to adopt a predefined application or processing sequence.

## Installation

Clone the repository:

```bash
git clone https://github.com/AmaniAppNest/astrotools.git
cd astrotools
```

Install the library:

```bash
pip install -e .
```

For development and testing:

```bash
pip install -e ".[dev]"
```

Alternatively, dependencies can be installed using:

```bash
pip install -r requirements.txt
```

## Basic usage

Import the functions required by your application:

```python
from astrotools import (
    inspect_fits,
    validate_fits,
    calculate_checksum,
    create_manifest,
    create_provenance,
)
```

Inspect a FITS observation:

```python
metadata = inspect_fits("data/observation.fits")
print(metadata)
```

Validate the observation:

```python
validation = validate_fits(
    "data/observation.fits",
    required_keywords=["OBJECT"],
)

print(validation)
```

Calculate a checksum:

```python
checksum = calculate_checksum("data/observation.fits")
print(checksum)
```

Create a dataset inventory:

```python
manifest = create_manifest(
    "data",
    include_checksums=True,
)

print(manifest)
```

Record workflow provenance:

```python
record = create_provenance(
    workflow="observation_inspection",
    inputs=["data/observation.fits"],
    parameters={"validation_keyword": "OBJECT"},
    status="success",
    include_checksums=True,
    output_path="results/provenance.json",
)
```

Users can combine these functions with their own scientific processing code and workflow logic.

## Examples

The `examples/` directory contains practical demonstrations:

| File | Purpose |
|---|---|
| `basic_usage.py` | Demonstrates importing and calling individual AstroTools functions. |
| `shell_workflow.py` | Combines FITS inspection, validation, checksums, dataset inventory and provenance recording. |
| `slurm_workflow.py` | Demonstrates checking for Slurm commands and submitting and monitoring a job in a Slurm-enabled environment. |
| `analysis_job.sh` | Example Slurm batch job script. |

Run the basic example:

```bash
python examples/basic_usage.py
```

Run the combined workflow:

```bash
python examples/shell_workflow.py
```

The Slurm example requires a configured HPC environment with Slurm commands available:

```bash
python examples/slurm_workflow.py
```

Actual Slurm job submission and execution require access to a suitable cluster.

## Testing

AstroTools uses pytest for automated testing.

Run the test suite:

```bash
pytest -v
```

The current test suite contains 26 tests covering:

- FITS inspection.
- FITS validation.
- File checksums.
- Dataset inventory generation.
- External command execution.
- Workflow provenance records.

**Current test result: 26 passed.**

## Project structure

```text
astrotools/
│
├── data/
│   └── observation.fits
│
├── examples/
│   ├── basic_usage.py
│   ├── shell_workflow.py
│   ├── slurm_workflow.py
│   └── analysis_job.sh
│
├── src/
│   └── astrotools/
│       ├── __init__.py
│       ├── fits.py
│       ├── validation.py
│       ├── integrity.py
│       ├── dataset.py
│       ├── execution.py
│       └── provenance.py
│
├── tests/
│   ├── test_fits.py
│   ├── test_validation.py
│   ├── test_integrity.py
│   ├── test_dataset.py
│   ├── test_execution.py
│   └── test_provenance.py
│
├── pyproject.toml
├── requirements.txt
├── LICENSE
└── README.md
```

## Technologies

- Python
- Astropy
- NumPy
- pytest
- Linux and command-line environments
- Slurm workflow example

## Scope and development status

AstroTools is an evolving scientific software project.

The current implementation focuses on reusable utilities for astronomical file inspection, validation, data integrity, dataset inventory, command execution and workflow provenance.

It provides building blocks that can be integrated into larger scientific processing environments. It is not a complete astronomical data centre, archive-ingestion service or image-analysis package.

The Slurm example demonstrates an intended integration pattern, but actual execution on an HPC cluster requires separate environment-specific testing.

## License

This project is distributed under the MIT License.# AstroTools

**Reusable Python utilities for astronomical data management and scientific computing workflows.**

AstroTools is a modular Python library providing reusable functions for inspecting, validating, organizing and tracking astronomical datasets. It is designed to help researchers and scientific software developers incorporate common data-management operations into their own Python applications, processing scripts and automated workflows.

Rather than imposing a fixed processing pipeline, AstroTools exposes independent functions that users can import, configure and combine according to their requirements.

## Project goals

Scientific data workflows often involve repeated operations such as:

- Inspecting astronomical FITS files and their metadata.
- Checking file structure and required metadata keywords.
- Calculating checksums to support data-integrity verification.
- Creating inventories of dataset directories.
- Executing external scientific processing commands.
- Recording workflow parameters, input files and processing status.
- Supporting reproducible and traceable data-processing activities.

AstroTools provides reusable building blocks for these operations.

## Main capabilities

| Module | Function | Description |
|---|---|---|
| `fits.py` | `inspect_fits()` | Inspects FITS files and extracts HDU information, headers and image dimensions. |
| `validation.py` | `validate_fits()` | Checks FITS file readability and required primary-header keywords. |
| `integrity.py` | `calculate_checksum()` | Calculates file checksums using configurable hash algorithms and chunk-based reading. |
| `dataset.py` | `create_manifest()` | Creates dataset inventories, file-size summaries and optional SHA-256 checksums. |
| `execution.py` | `run_command()` | Executes external commands and captures output, errors, return codes and execution duration. |
| `provenance.py` | `create_provenance()` | Records workflow information, input files, parameters, software details and processing status. |

The functions are independent and can be used individually or combined into larger workflows.

## Supported data and use cases

### Astronomical data

AstroTools supports FITS (Flexible Image Transport System) files through Astropy.

Potential input datasets include:

- Astronomical observation images.
- FITS files containing scientific image data.
- FITS products with relevant metadata and header information.

The FITS inspection and validation functions operate on files supplied by the user.

Astronomical observations can be obtained independently from public resources such as ESA ESASky and NASA's Mikulski Archive for Space Telescopes (MAST). Users can then apply AstroTools to compatible files stored locally.

AstroTools does not currently provide direct archive downloads or archive-service integrations.

### General scientific datasets

The dataset inventory and checksum functions are not restricted to FITS files. They can operate on directories containing different types of scientific data files and processing outputs.

This makes them useful for dataset organization, file-integrity checks and basic data-management tasks.

## Modular design and workflow integration

AstroTools is designed as a library rather than a standalone application.

Users can import only the functions they need, provide their own file paths and parameters, and combine operations within their existing software.

For example, a custom workflow could:

1. Inspect an astronomical observation.
2. Validate its FITS structure and metadata.
3. Calculate a checksum.
4. Add the file to a dataset inventory.
5. Record the processing parameters and workflow status.

These operations can be incorporated into:

- Individual Python analysis scripts.
- Automated data-processing workflows.
- Linux command-line environments.
- Scientific data-management applications.
- Larger processing systems.
- HPC workflows and scheduler-based environments.

The modular structure allows common operations to be reused without requiring users to adopt a predefined application or processing sequence.

## Installation

Clone the repository:

```bash
git clone https://github.com/AmaniAppNest/astrotools.git
cd astrotools
```

Install the library:

```bash
pip install -e .
```

For development and testing:

```bash
pip install -e ".[dev]"
```

Alternatively, dependencies can be installed using:

```bash
pip install -r requirements.txt
```

## Basic usage

Import the functions required by your application:

```python
from astrotools import (
    inspect_fits,
    validate_fits,
    calculate_checksum,
    create_manifest,
    create_provenance,
)
```

Inspect a FITS observation:

```python
metadata = inspect_fits("data/observation.fits")
print(metadata)
```

Validate the observation:

```python
validation = validate_fits(
    "data/observation.fits",
    required_keywords=["OBJECT"],
)

print(validation)
```

Calculate a checksum:

```python
checksum = calculate_checksum("data/observation.fits")
print(checksum)
```

Create a dataset inventory:

```python
manifest = create_manifest(
    "data",
    include_checksums=True,
)

print(manifest)
```

Record workflow provenance:

```python
record = create_provenance(
    workflow="observation_inspection",
    inputs=["data/observation.fits"],
    parameters={"validation_keyword": "OBJECT"},
    status="success",
    include_checksums=True,
    output_path="results/provenance.json",
)
```

Users can combine these functions with their own scientific processing code and workflow logic.

## Examples

The `examples/` directory contains practical demonstrations:

| File | Purpose |
|---|---|
| `basic_usage.py` | Demonstrates importing and calling individual AstroTools functions. |
| `shell_workflow.py` | Combines FITS inspection, validation, checksums, dataset inventory and provenance recording. |
| `slurm_workflow.py` | Demonstrates checking for Slurm commands and submitting and monitoring a job in a Slurm-enabled environment. |
| `analysis_job.sh` | Example Slurm batch job script. |

Run the basic example:

```bash
python examples/basic_usage.py
```

Run the combined workflow:

```bash
python examples/shell_workflow.py
```

The Slurm example requires a configured HPC environment with Slurm commands available:

```bash
python examples/slurm_workflow.py
```

Actual Slurm job submission and execution require access to a suitable cluster.

## Testing

AstroTools uses pytest for automated testing.

Run the test suite:

```bash
pytest -v
```

The current test suite contains 26 tests covering:

- FITS inspection.
- FITS validation.
- File checksums.
- Dataset inventory generation.
- External command execution.
- Workflow provenance records.

**Current test result: 26 passed.**

## Project structure

```text
astrotools/
│
├── data/
│   └── observation.fits
│
├── examples/
│   ├── basic_usage.py
│   ├── shell_workflow.py
│   ├── slurm_workflow.py
│   └── analysis_job.sh
│
├── src/
│   └── astrotools/
│       ├── __init__.py
│       ├── fits.py
│       ├── validation.py
│       ├── integrity.py
│       ├── dataset.py
│       ├── execution.py
│       └── provenance.py
│
├── tests/
│   ├── test_fits.py
│   ├── test_validation.py
│   ├── test_integrity.py
│   ├── test_dataset.py
│   ├── test_execution.py
│   └── test_provenance.py
│
├── pyproject.toml
├── requirements.txt
├── LICENSE
└── README.md
```

## Technologies

- Python
- Astropy
- NumPy
- pytest
- Linux and command-line environments
- Slurm workflow example

## Scope and development status

AstroTools is an evolving scientific software project.

The current implementation focuses on reusable utilities for astronomical file inspection, validation, data integrity, dataset inventory, command execution and workflow provenance.

It provides building blocks that can be integrated into larger scientific processing environments. It is not a complete astronomical data centre, archive-ingestion service or image-analysis package.

The Slurm example demonstrates an intended integration pattern, but actual execution on an HPC cluster requires separate environment-specific testing.

## License

This project is distributed under the MIT License.