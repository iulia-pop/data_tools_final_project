# -----------------------------
# Data Tool Project Pipeline
# -----------------------------

PYTHON = python

RAW_2022 = data/raw/records_2022.csv
RAW_2023 = data/raw/records_2023.csv

CLEANED = data/processed/cleaned_data.csv
REPORT = reports/summary_report.md


# Default target
all: $(CLEANED) $(REPORT)


# Step 1: Clean data
$(CLEANED): $(RAW_2022) $(RAW_2023)
	$(PYTHON) src/clean_data.py


# Step 2: Generate report
$(REPORT): $(CLEANED)
	$(PYTHON) src/analyze.py


# Clean generated files
clean:
	if exist data\processed rmdir /s /q data\processed
	if exist reports rmdir /s /q reports
	mkdir data\processed
	mkdir reports


# Force full rebuild
rebuild: clean all