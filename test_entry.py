"""Local checks for the phone-at-1% excuse entry.

Mirrors the bounty gate: the program writes UTF-8 text of
1 to 140 characters, not only whitespace, to /output/entry.txt.
Also pins the exact line so a stray edit cannot silently
change the judged text.
"""

import importlib.util
import os
import tempfile
import unittest

EXPECTED = (
    "Blame yourself: at 1% you used me as a flashlight "
    "to find my charger, and I was lying on it."
)


def load_main():
    here = os.path.dirname(os.path.abspath(__file__))
    spec = importlib.util.spec_from_file_location(
        "entry_main", os.path.join(here, "main.py")
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class EntryTest(unittest.TestCase):
    def test_exact_line_and_length(self):
        module = load_main()
        self.assertEqual(module.ENTRY, EXPECTED)
        self.assertEqual(len(module.ENTRY), 92)

    def test_gate_bounds(self):
        self.assertGreaterEqual(len(EXPECTED), 1)
        self.assertLessEqual(len(EXPECTED), 140)
        self.assertTrue(EXPECTED.strip())

    def test_writes_output_file(self):
        module = load_main()
        with tempfile.TemporaryDirectory() as tmp:
            target = os.path.join(tmp, "nested", "entry.txt")
            module.OUTPUT_PATH = target
            module.main()
            with open(target, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), EXPECTED)


if __name__ == "__main__":
    unittest.main()
