import unittest
from aether.lexer import lex
from aether.interp import Interpreter

def run(src):
    out = []
    Interpreter(out=out).load(src)
    return out

class ScientificLex(unittest.TestCase):
    def test_integer_scientific(self):
        toks = [t for t in lex("1e3") if t.kind != "eof"]
        self.assertEqual(len(toks), 1)
        self.assertEqual(toks[0].kind, "num")
        self.assertEqual(toks[0].val, 1000)
        self.assertEqual(run("print(1e3)"), ["1000"])

    def test_signed_exponent_and_decimal(self):
        self.assertEqual(run("print(1.5e2)"), ["150"])
        self.assertEqual(run("print(2.5e-1)"), ["0.25"])
