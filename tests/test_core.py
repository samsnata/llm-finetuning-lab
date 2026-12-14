import unittest
from src.core import Example,split
class Tests(unittest.TestCase):
    def test_group_stability(self):
        s=split([Example("a","one","yes"),Example("a","two","yes")])
        self.assertTrue(len(s["train"])==2 or len(s["validation"])==2)
    def test_leakage_rejected(self):
        with self.assertRaises(ValueError): split([Example("a","same","a"),Example("b","same","b")])
if __name__=="__main__": unittest.main()
