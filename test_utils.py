import unittest
import urllib.request

class TestUtilityKit(unittest.TestCase):
    def test_github_reachable(self):
        with urllib.request.urlopen("https://github.com", timeout=5) as res:
            self.assertEqual(res.status, 200)

if __name__ == "__main__":
    unittest.main()
