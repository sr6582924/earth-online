"""Bilingual navigation checks / 双语导航检查"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def pages():
    yield from ROOT.glob("*.md")
    for folder in ROOT.iterdir():
        if folder.is_dir() and not folder.name.startswith("."):
            yield from folder.glob("*.md")


class DocumentationTests(unittest.TestCase):
    def test_pairs_and_language_links(self):
        for page in pages():
            with self.subTest(page=page.name, folder=page.parent.name):
                zh = page.name.endswith(".zh-CN.md")
                if page.name == "apache-2.0.zh-CN.md":
                    peer = "../LICENSE"
                elif zh:
                    peer = page.name.replace(".zh-CN.md", ".md")
                else:
                    peer = page.stem + ".zh-CN.md"
                text = page.read_text(encoding="utf-8")
                self.assertIn(f"({peer})", text.splitlines()[0])
                self.assertTrue((page.parent / peer).is_file())
                if zh:
                    self.assertRegex(text, r"[\u4e00-\u9fff]")
                for target in re.findall(r"\]\(([^)]+)\)", text):
                    if ":" in target:
                        continue
                    path = target.split("#")[0]
                    self.assertTrue((page.parent / path).exists(), target)
                    if zh and path.endswith(".md") and path != peer:
                        self.assertTrue(path.endswith(".zh-CN.md"), target)

    def test_inline_templates(self):
        templates = list((ROOT / ".github").rglob("*.md"))
        self.assertGreaterEqual(len(templates), 3)
        for path in templates:
            text = path.read_text(encoding="utf-8")
            for line in text.splitlines():
                if line.startswith(("## ", "name:", "about:", "- [ ]")):
                    self.assertRegex(line, r"[A-Za-z]")
                    self.assertRegex(line, r"[\u4e00-\u9fff]")
