import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from clean_data import clean_phone, clean_row, process


class CleanPhoneTests(unittest.TestCase):
    def test_local_format(self):
        self.assertEqual(clean_phone("082 555 0134"), "+27825550134")

    def test_international_format(self):
        self.assertEqual(clean_phone("+27 71 555 0199"), "+27715550199")

    def test_invalid(self):
        self.assertEqual(clean_phone("12345"), "")


class CleanRowTests(unittest.TestCase):
    def test_normalises_name_and_email(self):
        row, reason = clean_row({"name": "  thandi  nkosi ", "email": "A@B.com",
                                 "phone": "0825550134", "city": "johannesburg"})
        self.assertIsNone(reason)
        self.assertEqual(row["name"], "Thandi Nkosi")
        self.assertEqual(row["email"], "a@b.com")

    def test_invalid_email_rejected(self):
        _, reason = clean_row({"name": "A", "email": "bad@x", "phone": "0825550134", "city": ""})
        self.assertEqual(reason, "invalid email")


class ProcessTests(unittest.TestCase):
    def test_duplicates_are_rejected(self):
        rows = [
            {"name": "A", "email": "a@x.com", "phone": "0825550134", "city": ""},
            {"name": "A", "email": "A@x.com", "phone": "0825550134", "city": ""},
        ]
        clean, rejected = process(rows)
        self.assertEqual(len(clean), 1)
        self.assertEqual(rejected[0]["reason"], "duplicate email")


if __name__ == "__main__":
    unittest.main()
