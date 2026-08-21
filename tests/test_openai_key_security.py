import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ORIGIN_CODES = ROOT / "origin-codes"
OPENAI_KEY_PATTERN = re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{12,}\b")


class OpenAIKeySecurityTests(unittest.TestCase):
    def test_python_sources_do_not_contain_hardcoded_openai_keys(self):
        offenders = []
        for path in ORIGIN_CODES.rglob("*.py"):
            source = path.read_text(encoding="utf-8")
            if OPENAI_KEY_PATTERN.search(source):
                offenders.append(str(path.relative_to(ROOT)))

        self.assertEqual([], offenders)


if __name__ == "__main__":
    unittest.main()
