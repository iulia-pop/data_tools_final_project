# Changelog

All notable changes to this project are documented in this file.

The format follows a simplified version of "Keep a Changelog".


## [1.0.0] - 2026-02-20

### Added
- Data cleaning pipeline (`clean_data.py`)
- Analysis script (`analyze.py`)
- Automated workflow using Makefile
- SHA-256 checksum generation for raw files

### Changed
- Harmonized schema differences between 2022 and 2023 datasets
- Standardized category labels and string formatting
- Implemented environment reproducibility using requirements.txt

### Fixed
- Removed duplicate records based on `record_id`
- Filtered invalid negative values in `value` column
- Corrected inconsistent category naming conventions