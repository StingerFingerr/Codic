"""Check that Python can read and write a temporary file."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


class SmokeTest(unittest.TestCase):
    def test_temporary_file_round_trip(self):
        message = "Codic smoke test"
        with TemporaryDirectory() as directory:
            path = Path(directory) / "smoke-test.txt"
            path.write_text(message, encoding="utf-8")
            self.assertEqual(path.read_text(encoding="utf-8"), message)


if __name__ == "__main__":
    unittest.main()
