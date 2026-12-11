# Loan Analysis Task

A small Python project demonstrating file handling and basic statistical analysis on a real-world loan dataset using NumPy.

## Overview

The script `loan_analysis.py`:

1. Imports NumPy.
2. Opens `Loan_prediction_dataset.csv` with `open()`, reads its contents into a variable, and closes the file.
3. Loads the `LoanAmount` column into a NumPy array using `np.genfromtxt()` with the `delimiter=","` parameter.
4. Removes missing values (empty `LoanAmount` cells are parsed as `NaN`).
5. Calculates and prints the mean, median, and standard deviation of the loan amounts using `np.mean()`, `np.median()`, and `np.std()`.

## Dataset

`Loan_prediction_dataset.csv` contains loan information including:

- `Loan_ID`
- `Gender`
- `Married`
- `Dependents`
- `Education`
- `Self_Employed`
- `ApplicantIncome`
- `CoapplicantIncome`
- `LoanAmount`
- `Loan_Amount_Term`
- `Credit_History`
- `Property_Area`
- `Loan_Status`

The dataset has 614 records. The `LoanAmount` column is in thousands and contains some missing values.

## Requirements

- Python 3.9+
- NumPy (see `requirements.txt`)

## Setup

Create and activate a virtual environment (optional but recommended):

```bash
py -m venv .venv
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the script from this directory:

```bash
py loan_analysis.py
```

## Expected Output

```text
Number of loan amounts: 592
Mean loan amount:   146.41
Median loan amount: 128.00
Standard deviation: 85.52
```

## Notes

- The file is explicitly closed with `csv_file.close()` after reading.
- `skip_header=1` ignores the CSV header row.
- `usecols=(8,)` selects the `LoanAmount` column (0-based index 8).
- Missing loan amounts are excluded before computing the statistics so they do not distort the results.
