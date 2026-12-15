import unittest
from packages.mdcore import render

class CoreTests(unittest.TestCase):
    def test_heading(self):
        self.assertEqual(render('# Hello'), '<h1>Hello</h1>')
    def test_escape(self):
        self.assertEqual(render('<script>'), '<p>&lt;script&gt;</p>')
    def test_empty(self):
        self.assertEqual(render('  '), '')
    def test_level(self):
        self.assertEqual(render('###### x'), '<h6>x</h6>')
