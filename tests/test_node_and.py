import unittest
from aether.interp import Interpreter

def run(src):
    out = []
    Interpreter(out=out).load(src)
    return out

class AndValue(unittest.TestCase):
    def test_and_returns_operand_not_boolean(self):
        # should mirror `or`, which already returns the operand value
        self.assertEqual(run("print(1 and 2)"), ["2"])
        self.assertEqual(run("print(0 and 2)"), ["0"])

    def test_and_short_circuits(self):
        self.assertEqual(run("print(0 and (1 / 0))"), ["0"])
