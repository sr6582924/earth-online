import json
import re
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def read_json(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


class ExampleTests(unittest.TestCase):
    def setUp(self):
        schema = read_json("schema/region.schema.json")
        Draft202012Validator.check_schema(schema)
        self.validator = Draft202012Validator(schema)
        self.west = read_json("examples/west.json")
        self.east = read_json("examples/east.json")

    def test_manifests(self):
        for region in (self.west, self.east):
            self.validator.validate(region)
            w, s, e, n = region["bounds"]
            self.assertLess(w, e)
            self.assertLess(s, n)
            for group in ("assets", "features"):
                ids = [item["id"] for item in region[group]]
                self.assertEqual(len(ids), len(set(ids)))
            assets = {a["id"] for a in region["assets"]}
            for feature in region["features"]:
                self.assertIn(feature["asset"], assets)

    def test_shared_edge(self):
        self.assertNotEqual(self.west["region"], self.east["region"])
        _, south, edge, north = self.west["bounds"]
        left, bottom, _, top = self.east["bounds"]
        self.assertEqual((edge, south, north), (left, bottom, top))

    def test_invalid_region_paths(self):
        west, south, east, _ = self.west["bounds"]
        cases = (
            ({"bounds": [west, south, east, 91]}, "$.bounds[3]", "maximum"),
            ({"version": "9.9"}, "$.version", "const"),
            # Unexpected keys are reported on the containing object. / 额外字段的错误位置为所属对象。
            ({"extra": True}, "$", "additionalProperties"),
        )
        for change, path, rule in cases:
            with self.subTest(change=change):
                region = {**self.west, **change}
                errors = self.validator.iter_errors(region)
                self.assertEqual([(e.json_path, e.validator) for e in errors], [(path, rule)])

    def test_invalid_evidence(self):
        self.west["features"][0]["evidence"] = "unclear"
        self.assertFalse(self.validator.is_valid(self.west))

    def test_missing_license(self):
        del self.east["assets"][0]["license"]
        self.assertFalse(self.validator.is_valid(self.east))

    def test_local_links(self):
        for folder in (ROOT, ROOT / "docs"):
            for page in folder.glob("*.md"):
                for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                    if ":" not in link:
                        path = page.parent / link.split("#")[0]
                        self.assertTrue(path.exists(), f"{page.name} -> {link}")
