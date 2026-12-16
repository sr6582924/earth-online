"""Check the plaza extension / 验证广场扩展。"""

import json
import unittest

from jsonschema import Draft202012Validator

from server.plaza import PATH, files
from server.scene_node import CATALOG, OBJECTS, ROOT, digest, fixture


class PlazaTests(unittest.TestCase):
    def setUp(self):
        self.resources = files()
        self.link = json.loads(self.resources[PATH])
        self.raw = self.resources[OBJECTS + self.link["experience"]]
        self.spec = json.loads(self.raw)

    def test_scene_stays_independent(self):
        for key, data in fixture("east").items():
            self.assertEqual(self.resources[key], data)
        entry, = json.loads(self.resources[CATALOG])["regions"]
        self.assertEqual(entry["package"], self.link["package"])
        self.assertEqual(digest(self.raw), self.link["experience"])
        package = json.loads(self.resources[OBJECTS + entry["package"]])
        self.assertEqual(self.spec["feature"], package["manifest"]["features"][0]["id"])

    def test_limited_fields(self):
        schema = json.loads((ROOT / "schema/experience.schema.json").read_bytes())
        Draft202012Validator.check_schema(schema)
        check = Draft202012Validator(schema)
        check.validate(self.spec)
        self.assertFalse(check.is_valid(dict(self.spec, script="disabled")))
        self.assertFalse(check.is_valid(dict(self.spec, badgeCoins=-5)))
        self.assertLessEqual(self.spec["badgeCoins"], self.spec["quest"]["coins"])

    def test_offline_client(self):
        page = self.resources["/index.html"].decode()
        self.assertIn("default-src 'none'", page)
        self.assertNotIn("<iframe", page)
        self.assertNotIn("<script src", page)
