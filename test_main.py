import unittest, json
from pathlib import Path
from main import run


class Checks(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(Path("sample.json").read_text(encoding="utf8"))

    def test_demo(self):
        result = run(self.data)
        self.assertTrue(result)
        json.dumps(result, allow_nan=False)

    def test_hidden_regression(self):
        r = run(self.data)
        self.assertEqual(r["accuracy"]["candidate"], 0.75)
        self.assertTrue(r["failures"][1]["regression"])

    def test_empty(self):
        self.assertRaises(ValueError, run, [])
