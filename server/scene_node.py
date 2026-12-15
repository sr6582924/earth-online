"""Static scene node prototype / 静态场景节点原型。"""

import argparse
from contextlib import contextmanager, ExitStack
from hashlib import sha256
from http.client import HTTPConnection, HTTPSConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import struct
from threading import Event, Thread
from urllib.parse import urlsplit


CATALOG = "/earth-online/v1/catalog.json"
OBJECTS = "/earth-online/v1/objects/"
LIMIT = 16 * 1024 * 1024
ROOT = Path(__file__).resolve().parents[1]


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode()


def digest(data):
    return sha256(data).hexdigest()


def building(height):
    """Generate a synthetic, self-contained GLB / 生成独立的合成建筑 GLB。"""
    vertices = [(x, y, z) for y in (0, height)
                for x, z in ((-5, -5), (5, -5), (5, 5), (-5, 5))]
    indices = [0, 1, 2, 0, 2, 3, 4, 6, 5, 4, 7, 6]
    for a in range(4):
        b = (a + 1) % 4
        indices.extend([a, a + 4, b, b, a + 4, b + 4])
    binary = b"".join(struct.pack("<3f", *v) for v in vertices) + bytes(indices)
    data = encode({
        "asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": [0]}],
        "nodes": [{"mesh": 0}],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}, "indices": 1}]}],
        "buffers": [{"byteLength": len(binary)}],
        "bufferViews": [{"buffer": 0, "byteLength": 96},
                        {"buffer": 0, "byteOffset": 96, "byteLength": 36}],
        "accessors": [
            {"bufferView": 0, "componentType": 5126, "count": 8, "type": "VEC3",
             "min": [-5, 0, -5], "max": [5, height, 5]},
            {"bufferView": 1, "componentType": 5121, "count": 36, "type": "SCALAR"}],
    })
    data += b" " * (-len(data) % 4)
    return (struct.pack("<4sII", b"glTF", 2, 28 + len(data) + len(binary))
            + struct.pack("<I4s", len(data), b"JSON") + data
            + struct.pack("<I4s", len(binary), b"BIN\0") + binary)


def fixture(side):
    if side not in ("west", "east"):
        raise ValueError(side)
    region = json.loads((ROOT / "examples" / (side + ".json")).read_bytes())
    model = building(12 if side == "west" else 18)
    region["assets"][0].update(kind="model", source="Earth Online synthetic box")
    return bundle(region, model)


def bundle(region, model):
    if not 0 < len(model) <= LIMIT or not model.startswith(struct.pack("<4sII", b"glTF", 2, len(model))):
        raise ValueError("Invalid GLB header or size / GLB 文件头或大小无效")
    asset, = region["assets"]
    if asset["kind"] != "model" or any(f["asset"] != asset["id"] for f in region["features"]):
        raise ValueError("Expected one referenced model / 需要一个被引用的模型")
    package = encode({"version": "1", "manifest": region,
                      "objects": [{"asset": asset["id"], "sha256": digest(model),
                                   "bytes": len(model), "type": "model/gltf-binary"}]})
    entry = {"region": region["region"], "revision": region["revision"],
             "bounds": region["bounds"], "package": digest(package)}
    catalog = encode({"version": "1", "regions": [entry]})
    if len(catalog) > 262144 or len(package) > 1048576:
        raise ValueError("Metadata too large / 元数据过大")
    return {CATALOG: catalog,
            OBJECTS + digest(package): package, OBJECTS + digest(model): model}


def pack(manifest, glb):
    from jsonschema import Draft202012Validator

    region = json.loads(manifest.read_bytes())
    schema = json.loads((ROOT / "schema/region.schema.json").read_bytes())
    Draft202012Validator(schema).validate(region)
    w, s, e, n = region["bounds"]
    features = region["features"]
    if not (w < e and s < n) or len({f["id"] for f in features}) != len(features):
        raise ValueError("Invalid bounds or feature IDs / 边界或地物编号无效")
    if any(f["review"] != "accepted" for f in features):
        raise ValueError("Review required / 需要审核通过")
    with glb.open("rb") as stream:
        return bundle(region, stream.read(LIMIT + 1))


def export(files, folder):
    folder.mkdir(parents=True, exist_ok=False)
    for endpoint, data in files.items():
        target = folder / endpoint.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


@contextmanager
def local_node(files, port=0):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            body = files.get(self.path)
            if body is None:
                self.send_error(404)
                return
            self.send_response(200)
            mime = "model/gltf-binary" if body.startswith(b"glTF") else "application/json"
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    with ThreadingHTTPServer(("127.0.0.1", port), Handler) as http:
        worker = Thread(target=http.serve_forever, args=(0.05,), daemon=True)
        worker.start()
        try:
            yield f"http://127.0.0.1:{http.server_port}"
        finally:
            http.shutdown()
            worker.join()


def get(origin, path, limit):
    # Only use operator-configured origins / 仅访问运营者指定的源站。
    url = urlsplit(origin)
    if not url.hostname or url.username is not None or url.path not in ("", "/") or url.query or url.fragment:
        raise ValueError("Expected an origin / 请指定源站地址")
    if url.scheme == "https":
        cls = HTTPSConnection
    elif url.scheme == "http" and url.hostname == "127.0.0.1":
        cls = HTTPConnection
    else:
        raise ValueError("HTTPS required / 需要 HTTPS")
    conn = cls(url.hostname, url.port, timeout=3)
    try:
        conn.request("GET", path, headers={"Accept-Encoding": "identity"})
        response = conn.getresponse()
        if response.status != 200 or response.getheader("Content-Encoding", "identity") != "identity":
            raise ValueError("Invalid response / 响应无效")
        data = response.read(limit + 1)
        if len(data) > limit:
            raise ValueError("Size limit / 超出大小限制")
        return data
    finally:
        conn.close()


def verified(origin, key, limit):
    if not isinstance(key, str) or not re.fullmatch("[0-9a-f]{64}", key):
        raise ValueError("Invalid digest / 摘要无效")
    data = get(origin, OBJECTS + key, limit)
    if digest(data) != key:
        raise ValueError("Digest mismatch / 摘要不匹配")
    return data


def fetch(origins, region, pin):
    """Only accept a preselected package / 仅接受预先指定的资产包。"""
    for origin in origins:
        try:
            catalog = json.loads(get(origin, CATALOG, 262144))
            if catalog["version"] != "1":
                continue
            entry = next(r for r in catalog["regions"]
                         if r["region"] == region and r["package"] == pin)
            package = json.loads(verified(origin, pin, 1048576))
            manifest = package["manifest"]
            if package["version"] != "1" or any(
                manifest[k] != entry[k] for k in ("region", "bounds", "revision")
            ):
                continue
            obj, = package["objects"]
            size = obj["bytes"]
            if (type(size) is not int or not 0 < size <= LIMIT
                    or obj["type"] != "model/gltf-binary"
                    or not any(a["id"] == obj["asset"] and a["kind"] == "model"
                               for a in manifest["assets"])):
                continue
            blob = verified(origin, obj["sha256"], size)
            if len(blob) == size and blob.startswith(struct.pack("<4sII", b"glTF", 2, size)):
                return origin, manifest, blob
        except (OSError, HTTPException, KeyError, TypeError, ValueError, StopIteration,
                RecursionError, OverflowError):
            continue
    raise LookupError("No verified replica / 无可验证副本")


def demo():
    west, east = fixture("west"), fixture("east")
    with ExitStack() as stack:
        main = stack.enter_context(local_node(west))
        backup = stack.enter_context(local_node(west.copy()))
        neighbor = stack.enter_context(local_node(east))
        for files, expected in [(west, main), (east, neighbor), (west, backup)]:
            row = json.loads(files[CATALOG])["regions"][0]
            source, manifest, blob = fetch([main, neighbor, backup], row["region"], row["package"])
            if source != expected:
                raise RuntimeError(source)
            print(manifest["region"], source, len(blob), digest(blob))
            if source == main:
                west_path = OBJECTS + row["package"]
                # Corrupt only the first node / 仅模拟主节点内容损坏。
                west[west_path] = b"damaged"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("demo")
    for name in ("export", "serve"):
        cmd = sub.add_parser(name)
        cmd.add_argument("side", choices=("west", "east"))
        if name == "export":
            cmd.add_argument("folder", type=Path)
        else:
            cmd.add_argument("--port", type=int, default=8080)
    packer = sub.add_parser("pack")
    for key in ("manifest", "glb", "folder"):
        packer.add_argument(key, type=Path)
    client = sub.add_parser("fetch")
    client.add_argument("region")
    client.add_argument("pin")
    client.add_argument("output", type=Path)
    client.add_argument("origins", nargs="+")
    args = parser.parse_args()
    if args.cmd == "demo":
        demo()
    elif args.cmd == "fetch":
        source, _, data = fetch(args.origins, args.region, args.pin)
        with args.output.open("xb") as stream:
            stream.write(data)
        print(source, digest(data))
    else:
        files = (pack(args.manifest, args.glb) if args.cmd == "pack"
                 else fixture(args.side))
        print(files[CATALOG].decode())
        if args.cmd in ("export", "pack"):
            export(files, args.folder)
        else:
            with local_node(files, args.port) as origin:
                print(origin + CATALOG, flush=True)
                try:
                    Event().wait()
                except KeyboardInterrupt:
                    pass


if __name__ == "__main__":
    main()
