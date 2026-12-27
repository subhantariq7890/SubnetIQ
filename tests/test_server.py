import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from main import Handler


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = "http://127.0.0.1:" + str(cls.server.server_port)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_static_routes(self):
        for route, expected in [("/", "text/html"), ("/style.css", "text/css"), ("/app.js", "text/javascript")]:
            with self.subTest(route=route):
                with urlopen(self.url + route, timeout=3) as r:
                    self.assertEqual(r.status, 200)
                    self.assertEqual(r.headers.get_content_type(), expected)
                    self.assertTrue(r.read())

    def request(self, data):
        return urlopen(Request(self.url + "/api/analyze", data=json.dumps(data).encode(),
                               headers={"Content-Type": "application/json"}), timeout=3)

    def test_calculation(self):
        with self.request({"ip": "192.168.100.10", "mask": "/24"}) as r:
            result = json.load(r)
            self.assertEqual(result["cidr"], "192.168.100.0/24")
            self.assertEqual(result["usable_hosts"], 254)

    def test_invalid_calculation(self):
        with self.assertRaises(HTTPError) as cm:
            self.request({"ip": "invalid", "mask": "24"})
        self.assertEqual(cm.exception.code, 400)
        self.assertIn("valid IPv4", json.load(cm.exception)["error"])

    def test_no_arbitrary_file_access(self):
        with self.assertRaises(HTTPError) as cm:
            urlopen(self.url + "/subnet_calculator.py", timeout=3)
        self.assertEqual(cm.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
