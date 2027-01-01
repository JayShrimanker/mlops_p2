
# Data Preprocessing Pipeline

## Project Overview
This project implements a data preprocessing pipeline using Python and Pandas. It performs missing value detection, missing value handling, duplicate row detection and duplicate row removal on a movie dataset.

## Objectives
- Identify missing values in the dataset.
- Fill missing values using statistical methods.
- Detect duplicate records.
- Remove duplicate records.
- Automate the preprocessing operations.

## Dataset
- Dataset Name: movies.csv
- Format: CSV
- Input: Original unprocessed movie dataset.

## Technologies Used
- Python
- Pandas
- Git
- GitHub
- VS Code

## Project Structure

```text
mlops_p2/
│
├── movies.csv
├── detect_missing.py
├── handle_missing.py
├── detect_duplicates.py
├── remove_duplicates.py
├── run_pipeline.py
└── README.md
```

## Preprocessing Operations

### 1. Missing Value Detection
Identifies and displays the number of missing values in each column.

### 2. Missing Value Handling
- Numerical columns: Median
- Categorical columns: Mode
- Handles completely empty columns using default values.

### 3. Duplicate Detection
Identifies and displays duplicate records in the dataset.

### 4. Duplicate Removal
Removes duplicate records while retaining the first occurrence.

## Output Files
- missing_filled.csv: Dataset after handling missing values.
- final_dataset.csv: Final preprocessed dataset after removing duplicates.

## Execution

Install Pandas:

```bash
python -m pip install pandas
```

Run individual preprocessing scripts or execute the complete pipeline:

```bash
python run_pipeline.py
```

## Contributors

- Contributor 1: Missing Value Detection and Handling.
- Contributor 2: Duplicate Detection and Removal.

## Version Control
Git and GitHub are used for version control and collaboration through branches, commits, pushes, pulls and pull requests.

## Final Project Completion

The data preprocessing pipeline has been successfully completed and executed.

The following operations were performed:
1. Missing values were detected and handled using median and mode.
2. Duplicate records were detected in the dataset.
3. Duplicate records were removed while retaining the first occurrence.
4. The complete preprocessing workflow was automated using Python.

The final processed dataset was successfully generated as `final_dataset.csv`.

Both contributors completed their assigned tasks and collaborated using Git and GitHub through cloning, branching, committing, pushing, pulling and merging.

**Project Status: Successfully Completed.**