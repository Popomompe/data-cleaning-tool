"""Clean and validate a CSV of contact records.

Usage:
    python clean_data.py sample_data/contacts_raw.csv
Writes <name>_clean.csv and <name>_rejected.csv next to the input file.
"""
import csv
import re
import sys
from pathlib import Path

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
FIELDS = ["name", "email", "phone", "city"]


def clean_name(value):
    return " ".join(value.split()).title()


def clean_email(value):
    return value.strip().lower()


def clean_phone(value):
    """Return a South African number as +27XXXXXXXXX, or '' if it is invalid."""
    digits = re.sub(r"\D", "", value)
    if digits.startswith("27") and len(digits) == 11:
        digits = digits[2:]
    elif digits.startswith("0") and len(digits) == 10:
        digits = digits[1:]
    if len(digits) == 9:
        return "+27" + digits
    return ""


def clean_row(row):
    """Return (clean_row, reason). reason is None when the row is valid."""
    out = {
        "name": clean_name(row.get("name", "")),
        "email": clean_email(row.get("email", "")),
        "phone": clean_phone(row.get("phone", "")),
        "city": " ".join(row.get("city", "").split()).title(),
    }
    if not out["name"]:
        return out, "missing name"
    if not EMAIL_RE.match(out["email"]):
        return out, "invalid email"
    if not out["phone"]:
        return out, "invalid phone"
    return out, None


def process(rows):
    clean, rejected, seen = [], [], set()
    for row in rows:
        cleaned, reason = clean_row(row)
        if reason is None and cleaned["email"] in seen:
            reason = "duplicate email"
        if reason:
            rejected.append({**cleaned, "reason": reason})
        else:
            seen.add(cleaned["email"])
            clean.append(cleaned)
    return clean, rejected


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 1
    src = Path(argv[1])
    with open(src, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    clean, rejected = process(rows)
    write_csv(src.with_name(src.stem + "_clean.csv"), clean, FIELDS)
    write_csv(src.with_name(src.stem + "_rejected.csv"), rejected, FIELDS + ["reason"])
    print(f"{len(rows)} rows read: {len(clean)} kept, {len(rejected)} rejected")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
