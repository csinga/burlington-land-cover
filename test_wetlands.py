import json
from pathlib import Path
import unittest

import wetlands as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_incomplete_row(self):
        self.sample["cover"][0].pop()
        with self.assertRaises(ValueError):
            model.analyze(self.sample)

    def test_diagonal_split(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["wetland_patches_ha"], [0.27, 0.09])
        self.assertEqual(r["farm_town_edge_m"], 120)


if __name__ == "__main__":
    unittest.main()
