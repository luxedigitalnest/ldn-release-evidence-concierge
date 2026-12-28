import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from server import Handler, PAGE

class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
        cls.base=f'http://127.0.0.1:{cls.server.server_port}'
    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown();cls.server.server_close();cls.thread.join()
    def test_only_demo_served(self):
        with urllib.request.urlopen(self.base+'/',timeout=2) as r:
            self.assertEqual(r.read(),PAGE);self.assertEqual(r.status,200)
            self.assertEqual(r.headers['X-Content-Type-Options'],'nosniff')
        for path in ['/server.py','/live-evidence.json','/.env','/../connector.py','/github-release-evidence']:
            with self.subTest(path=path),self.assertRaises(urllib.error.HTTPError) as err:
                urllib.request.urlopen(self.base+path,timeout=2)
            self.assertEqual(err.exception.code,404); err.exception.close()
    def test_head(self):
        with urllib.request.urlopen(urllib.request.Request(self.base+'/',method='HEAD'),timeout=2) as r:
            self.assertEqual(r.status,200); self.assertEqual(r.read(),b'')

if __name__=='__main__':unittest.main()
