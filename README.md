# Data Cleaning Tool

A small Python script that cleans and validates a CSV of contact records. Rows that pass are written to a clean file. Rows that fail are written to a separate file with the reason, so nothing is silently dropped.

## What it does

- Trims extra spaces and fixes name and city capitalisation
- Lowercases emails and checks they have a valid format
- Converts South African phone numbers to `+27XXXXXXXXX` and rejects invalid ones
- Removes duplicate records by email

## Run it

Requires Python 3.8 or newer. There are no external dependencies.

```
python clean_data.py sample_data/contacts_raw.csv
```

This creates `contacts_raw_clean.csv` and `contacts_raw_rejected.csv` in `sample_data/`.

## Run the tests

```
python -m unittest discover tests
```
## Sample Output & Tests
<img width="1920" height="1080" alt="Screenshot (205)" src="https://github.com/user-attachments/assets/78c26da0-2a2c-440c-b71b-ad496e4f403b" />


## Why I built it

I wanted to replace repetitive manual data entry and checking with a repeatable script, and to practise writing small, testable functions.

## Possible next steps

- Accept column names as command-line options
- Add a summary report of rejected rows by reason
