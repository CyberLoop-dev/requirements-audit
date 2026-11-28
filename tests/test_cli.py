import tempfile
import unittest
from pathlib import Path
from requirements_audit.cli import audit


class AuditTests(unittest.TestCase):
    def test_detects_duplicates_and_unpinned(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "requirements.txt"
            path.write_text("requests>=2\nrequests==2.3\nflask\n", encoding="utf-8")
            result = audit(path)
            self.assertEqual(len(result["duplicate_names"]), 1)
            self.assertEqual(result["unpinned"][0]["name"], "flask")


if __name__ == "__main__":
    unittest.main()
