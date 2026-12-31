"""Build the crawlable English page / 生成无需 JavaScript 的英文主页。"""

from html import escape, unescape
from pathlib import Path
import re

DOCS = Path(__file__).resolve().parents[1] / "docs"


def render():
    page = (DOCS / "index.html").read_text(encoding="utf8")
    page = re.sub(r'<span\s+data-en="([^"]+)"\s*>[^<]*</span\s*>',
                  lambda m: "<span>" + escape(unescape(m[1])) + "</span>", page)
    if "data-en=" in page:
        raise ValueError("Untranslated markup / 存在未处理的翻译标记")
    page = page.replace('lang="zh-CN"', 'lang="en"', 1)
    page = re.sub(r'<title>.*?</title>',
                  '<title>Earth Online | Open-Source 3D Earth and AI Mapping</title>', page)
    page = re.sub(r'<meta name="description" content="[^"]+"',
                  '<meta name="description" content="Explore Earth Online, a community-built 3D Earth project. Try distributed scene nodes, read the Earth World Protocol draft and contribute to AI-assisted mapping."', page)
    page = re.sub(r'(<link rel="canonical" href="[^"]+/)"', r'\1en.html"', page)
    page = page.replace('lang="en" hreflang="en" href="en.html">EN',
                        'lang="zh-CN" hreflang="zh-CN" href="./">中文')
    page = page.replace('地球示意图，可拖动或用方向键旋转',
                        'Illustrative globe. Drag or use arrow keys to rotate.')
    return page.replace('.zh-CN.md"', '.md"')


if __name__ == "__main__":
    (DOCS / "en.html").write_text(render(), encoding="utf8", newline="\n")
