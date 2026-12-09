"""Deterministic format regressions; not model-adherence evaluation."""
import random
import unittest
from generate_card import build_card, COUNT_RULES, FIELDS, render

class GeneratorTests(unittest.TestCase):
    def setUp(self):
        self.pools = {f:[f.upper()+"_"+str(i) for i in range(4)] for f in FIELDS}

    def test_seed_and_cardinality(self):
        a=build_card(random.Random(42),self.pools,{},-1)
        b=build_card(random.Random(42),self.pools,{},-1)
        self.assertEqual(a,b)
        for field, (lo,hi) in COUNT_RULES.items():
            self.assertTrue(lo<=len(a[field])<=hi)
        self.assertTrue(render(a).startswith("【PERSONA_LOAD】\n"))

    def test_invalid_user_cardinality(self):
        for user in [{"species":[]},{"species":["A","B"]},{"trait":["A","B","C","D"]}]:
            with self.assertRaises(ValueError):
                build_card(random.Random(0),self.pools,user,-1)

    def test_optional_empty_and_signal(self):
        a=build_card(random.Random(0),self.pools,{"behavior":[]},0)
        self.assertEqual(a["behavior"],[])
        self.assertEqual(a["signal"],[])
        b=build_card(random.Random(0),self.pools,{},1)
        self.assertEqual(len(b["signal"]),1)

    def test_small_wildcard_pool(self):
        self.pools["trait"]=["ONE"]
        for seed in range(10):
            a=build_card(random.Random(seed),self.pools,{},-1)
            self.assertEqual(a["trait"],["ONE"])

if __name__=="__main__":
    unittest.main()
