# File Integrity Verification

SHA-256 checksums were generated for all raw dataset files using the Windows `certutil` tool.

## Generate Checksums

From the project root:

    certutil -hashfile data\raw\records_2022.csv SHA256 > data\raw\checksums.sha256
    certutil -hashfile data\raw\records_2023.csv SHA256 >> data\raw\checksums.sha256

## Verify Integrity

To verify file integrity, rerun:

    certutil -hashfile data\raw\records_2022.csv SHA256
    certutil -hashfile data\raw\records_2023.csv SHA256

If the generated SHA-256 hash matches the stored value in `checksums.sha256`, the file has not been modified.

Any change to the raw dataset will result in a different checksum.