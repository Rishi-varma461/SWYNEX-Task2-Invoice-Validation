\# SWYNEX Task 2 – Automate Invoice Validation



\## 1. Project Overview

This project automates invoice validation using Python. It checks invoice data, validates positive quantities, and calculates invoice totals using the Decimal module.



\## 2. Technologies Used

\- Python 3

\- CSV module

\- Decimal module

\- pathlib module



\## 3. Input Files

\- `parsed\_invoices.csv` – Output generated from Task 1.

\- `practice-data.csv` – Original synthetic practice data.

\- `data-dictionary.csv` – Description of input fields.



\## 4. Validation Rules

\- All required fields must contain values.

\- Quantity must be a positive integer.

\- Unit price must be a valid non-negative decimal.

\- Tax rate must be a valid non-negative decimal.

\- Invalid records are recorded in the error log.



\## 5. Invoice Calculation

\- Subtotal = Quantity × Unit Price

\- Tax Amount = Subtotal × Tax Rate / 100

\- Invoice Total = Subtotal + Tax Amount



The Decimal module is used for accurate financial calculations. Monetary results are rounded to two decimal places using ROUND\_HALF\_UP.



\## 6. Output Files

\- `validated\_invoices.csv` – Contains valid invoices and calculated amounts.

\- `validation\_errors.log` – Contains validation errors.

\- `validation-template.csv` – Records test cases and results.



\## 7. How to Run

1\. Install Python 3.

2\. Keep the input CSV and Python script in the same folder.

3\. Open Command Prompt in the project folder.

4\. Run:



&#x20;  `python invoice\_validator.py`



5\. To test another input file, run:



&#x20;  `python invoice\_validator.py test-invalid.csv`



\## 8. Testing

Four test cases were performed:

\- Normal input: 160 valid invoices and 0 errors.

\- Missing input file: 0 valid invoices and 1 error.

\- Zero quantity: 1 valid invoice and 1 error.

\- Negative unit price: 1 valid invoice and 1 error.



All four tests produced the expected results.



\## 9. Assumptions and Limitations

\- The practice data is synthetic.

\- Tax rate is treated as a percentage.

\- Negative unit prices and negative tax rates are rejected.

\- The program processes CSV files only.

\- Invalid rows are logged and excluded from the validated output.

\- This is a local practice project, not a production invoice-processing system.



\## 10. Workflow

Task 1 CSV Parser → parsed\_invoices.csv → invoice\_validator.py → validated\_invoices.csv and validation\_errors.log.



