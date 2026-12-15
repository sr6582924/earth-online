"""Scene transport interoperability / 场景传输互操作测试。"""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import unittest

from server.scene_node import CATALOG, OBJECTS, export, fetch, fixture, get, local_node, pack


class SceneNodeTests(unittest.TestCase):
    def setUp(self):
        self.files = fixture("west")
        self.entry = json.loads(self.files[CATALOG])["regions"][0]
        self.pin = self.entry["package"]
        self.manifest = json.loads(self.files[OBJECTS + self.pin])["manifest"]
        self.model_path = next(k for k, v in self.files.items() if v.startswith(b"glTF"))

    def test_region_routing(self):
        with local_node(fixture("east")) as east, local_node(self.files) as west:
            source, region, model = fetch([east, west], "demo-west", self.pin)
            self.assertEqual((source, region, model), (west, self.manifest, self.files[self.model_path]))
            with self.assertRaises(LookupError):
                fetch([west], "demo-east", self.pin)

    def test_corruption_and_offline(self):
        with local_node(self.files) as good:
            for key in (OBJECTS + self.pin, self.model_path, CATALOG):
                with local_node({**self.files, key: b"damaged"}) as bad:
                    self.assertEqual(fetch([bad, good], "demo-west", self.pin)[0], good)
                    with self.assertRaises(LookupError):
                        fetch([bad], "demo-west", self.pin)
            # Last server has stopped / 上一个节点已关闭。
            self.assertEqual(fetch([bad, good], "demo-west", self.pin)[0], good)

    def test_wrong_head_and_plain_http(self):
        with local_node(self.files) as west:
            with self.assertRaises(LookupError):
                fetch([west], "demo-west", "0" * 64)
        with self.assertRaises(ValueError):
            get("http://node.example", CATALOG, 100)

    def test_pack_and_independent_static_server(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            model, meta = root / "example.glb", root / "manifest.json"
            model.write_bytes(self.files[self.model_path])
            meta.write_text(json.dumps(self.manifest), encoding="utf8")
            with self.assertRaises(ValueError):
                pack(meta, model)
            self.manifest["features"][0]["review"] = "accepted"
            meta.write_text(json.dumps(self.manifest), encoding="utf8")
            files = pack(meta, model)
            pin = json.loads(files[CATALOG])["regions"][0]["package"]
            self.assertNotEqual(pin, self.pin)
            export(files, root / "public")
            with self.assertRaises(FileExistsError):
                export(files, root / "public")
            handler = partial(SimpleHTTPRequestHandler, directory=str(root / "public"))
            with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
                worker = Thread(target=server.serve_forever, args=(0.05,), daemon=True)
                worker.start()
                try:
                    origin = f"http://127.0.0.1:{server.server_port}"
                    self.assertEqual(fetch([origin], "demo-west", pin)[2], model.read_bytes())
                finally:
                    server.shutdown()
                    worker.join()
