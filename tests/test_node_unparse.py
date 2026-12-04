import unittest
from aether.parser import parse
from aether.unparse import ex

class UnparseEscape(unittest.TestCase):
    def test_quotes_and_backslashes_round_trip_in_projection(self):
        src = r'let s = "say \"hi\" and \\ path"'
        ast = parse(src)
        # first decl is a let; get the string expr
        # program.decls[0] should be a Let-like node
        decl = ast["decls"][0]
        # find the string node
        def find_str(n):
            if isinstance(n, dict):
                if n.get("k") == "Str":
                    return n
                for v in n.values():
                    r = find_str(v)
                    if r is not None:
                        return r
            if isinstance(n, list):
                for v in n:
                    r = find_str(v)
                    if r is not None:
                        return r
            return None
        node = find_str(decl)
        self.assertIsNotNone(node)
        text = ex(node)
        self.assertIn('\\"', text)
        self.assertTrue(text.startswith('"') and text.endswith('"'))
        # re-lex/parse the projected literal
        again = parse("let t = " + text)
        node2 = find_str(again["decls"][0])
        self.assertEqual(node["parts"], node2["parts"])
