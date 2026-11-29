import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ROOT / "greet.py"), *args],
        check=False,
        capture_output=True,
        text=True,
    )


class TestGreet(unittest.TestCase):
    def test_text_output_unchanged(self):
        result = run("world")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "hello, world\n")

    def test_json_flag(self):
        result = run("--json", "world")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), {"message": "hello, world"})


if __name__ == "__main__":
    unittest.main()
