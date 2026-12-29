"""Exercise the same checks used by the CI policy job and repository admins."""
import sys
import tempfile
import unittest
from pathlib import Path

from check_settings import REQUIRED, missing


class SettingsTest(unittest.TestCase):
    def test_all_enabled(self):
        self.assertEqual(missing({key: {"status": "enabled"} for key in REQUIRED}), [])

    def test_disabled_missing_and_hidden(self):
        self.assertTrue(missing(None))
        for key in REQUIRED:
            with self.subTest(key=key):
                settings = {name: {"status": "enabled"} for name in REQUIRED}
                settings[key]["status"] = "disabled"
                self.assertEqual(missing(settings), [key])
                del settings[key]
                self.assertEqual(missing(settings), [key])


class TypeTest(unittest.TestCase):
    def test_contracts(self):
        import ci_type_hygiene_guard as guard

        with tempfile.TemporaryDirectory() as root:
            source = Path(root) / "example.py"
            source.write_text("def name(value: str) -> str: return value.strip()\n")
            self.assertFalse(any(guard.collect(root)[1].values()))
            for rule, code in {
                "dynamic-attr": "hasattr(value, 'columns')",
                "object-annotation": "def f(x: object) -> None: pass",
                "explicit-any": "def f(x: Any) -> None: pass",
                "explicit-cast": "cast(str, value)",
                "missing-annotations": "def f(x): pass",
                "bare-type-ignore": "x = 1  # type: ignore",
                "bare-generic": "def f(x: list) -> None: pass",
            }.items():
                with self.subTest(rule=rule):
                    source.write_text(code + "\n")
                    self.assertTrue(guard.collect(root)[1][rule])


if __name__ == "__main__":
    sys.path.insert(0, str(Path(sys.argv.pop(1)).resolve() / "bin/ci"))
    unittest.main()
