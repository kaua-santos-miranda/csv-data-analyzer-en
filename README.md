# CSV Data Analyzer

A Python project for analyzing tabular data from CSV files, generating basic statistics and a report in a `.txt` file.

This project was developed with a focus on **Code Organization**, **Best Practices**, and **Portfolio Presentation (GitHub / LinkedIn)**.

---

## Goal

Read a CSV file containing tabular data, identify numeric columns, and automatically generate descriptive statistics, displaying the results in the terminal and saving a report.

---

## Features

- Reading CSV files with header
- Automatic identification of numeric columns
- Calculation of:
  - Minimum
  - Maximum
  - Average
  - Median
  - Standard deviation
- Formatted display of results in the terminal.
- Generating a report in a `.txt` file.
- Automatic creation of the output directory.

---

## Project Structure

```text
csv-analyzer/
│── main.py
│── loader.py
│── analyzer.py
│── report.py
│── utils.py
│── README.md
│
├── data/
│   └── sample.csv
│
└── reports/
    └── analysis_report.txt
