# Excel Data Cleaning & Reporting (Python + Pandas)

## Overview

This project solves a common real-world problem: messy Excel files that are difficult to analyze.

It automatically cleans, standardizes, and transforms raw data into a structured and readable business report.

Instead of spending hours manually fixing data, this script produces a clean report in seconds.

---

## Input (Raw Data)

The script is designed to handle common data issues such as:

* inconsistent names (e.g., "alice", "ALICE", " Alice ")
* extra spaces in text fields
* invalid values (e.g., "abc" in price column)
* inconsistent formatting across rows

---

## Output (Clean Report)

The script generates a clean Excel report with:

* total_spent per customer
* number of purchases
* average price
* maximum price
* minimum price

The final data is:

* standardized
* cleaned
* aggregated
* sorted for easy reading

---

## What this script handles

* Fixes inconsistent names and text formatting
* Removes invalid or corrupted data
* Cleans extra spaces automatically
* Converts text values into proper numeric data
* Groups and summarizes data per customer
* Generates a structured summary report

---

## Result

Instead of manually cleaning data for hours, this script produces a structured and analysis-ready report in seconds.

---

## Technologies Used

* Python
* Pandas
* OpenPyXL (Excel export)

---

## How to Run

```bash
pip install pandas openpyxl
python src/clean_sales.py
```

---

## Project Structure

```
excel-data-cleaning/
│
├── data/
│   ├── sales_raw.xlsx
│   └── clean_report.xlsx
│
├── src/
│   └── clean_sales.py
│
└── README.md
```

---

## Use Case (Freelance Perspective)

This type of solution is useful for:

* cleaning messy Excel or CSV files from clients
* preparing data for reporting and business analysis
* automating repetitive data cleaning tasks
* transforming raw exports into usable insights

---

## Freelance Offer

I can help clean and structure your Excel or CSV files, automate reporting, and prepare your data for analysis using Python and Pandas.

---

## Author

Michel Brochu
