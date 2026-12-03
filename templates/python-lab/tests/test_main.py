import unittest
from main import main

class ScaffoldTest(unittest.TestCase):
    def test_entry(self):
        self.assertIn("Lab scaffold ready", main())
