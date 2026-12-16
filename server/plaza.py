"""Export a fixed offline client and a scene extension / 导出离线客户端和场景扩展。"""

import argparse
import json
from pathlib import Path
from .scene_node import ROOT, CATALOG, OBJECTS, digest, fixture, export

PATH = "/earth-online/experiences/v1/demo-east.json"


def files():
    resources = fixture("east")
    pin = json.loads(resources[CATALOG])["regions"][0]["package"]
    manifest = json.loads(resources[OBJECTS + pin])["manifest"]
    data = (ROOT / "examples/plaza.json").read_bytes()
    spec = json.loads(data)
    if (spec["region"] != manifest["region"] or
            spec["feature"] not in {item["id"] for item in manifest["features"]}):
        raise ValueError("Unknown anchor / 未知场景锚点")
    # Only the bundled fixture may drive this demo / 仅允许内置样例驱动演示。
    page = (ROOT / "web/plaza.html").read_text(encoding="utf8")
    embedded = page.split('<script type="application/json" id="spec">')[1].split("</script>")[0]
    if json.loads(embedded) != spec:
        raise ValueError("Fixture mismatch / 内置样例不一致")
    resources[PATH] = json.dumps({
        "package": pin, "experience": digest(data), "version": "1"
    }).encode()
    resources[OBJECTS + digest(data)] = data
    resources["/index.html"] = page.encode()
    return resources


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    export(files(), parser.parse_args().folder)
