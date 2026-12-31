"""Static search metadata / 静态搜索元数据。"""

import unittest
import xml.etree.ElementTree as ET

from web.build_en import DOCS, render


class HomepageTests(unittest.TestCase):
    def test_static_languages(self):
        self.assertEqual(render(), (DOCS / "en.html").read_text(encoding="utf8"))
        base = "https://sr6582924.github.io/earth-online/"
        urls = {"zh-CN": base, "en": base + "en.html"}
        sitemap = ET.parse(DOCS / "sitemap.xml")
        self.assertCountEqual([e.text for e in sitemap.findall(".//{*}loc")], urls.values())
        for lang, url in urls.items():
            page = (DOCS / ("index.html" if lang == "zh-CN" else "en.html")).read_text(encoding="utf8")
            self.assertIn(f'<html lang="{lang}">', page)
            self.assertIn(f'rel="canonical" href="{url}"', page)
            for other, target in urls.items():
                self.assertIn(f'rel="alternate" hreflang="{other}" href="{target}"', page)
            self.assertNotIn("noindex", page.lower())
