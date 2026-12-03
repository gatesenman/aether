import os, tempfile, unittest
from aether.history import History, ast_hash

class HistoryTextIdentity(unittest.TestCase):
    def test_comment_only_edit_is_reversible(self):
        p = os.path.join(tempfile.mkdtemp(), "h.json")
        h = History(p)
        a = "let x = 1\n"
        b = "let x = 1\n// note\n"
        self.assertEqual(ast_hash(a), ast_hash(b))
        h.commit(a, "human", "base")
        h.commit(b, "human", "comment")
        self.assertEqual(h.undo(), a)
        self.assertEqual(h.redo(), b)
        # both texts must survive a reload
        h2 = History(p)
        self.assertEqual(h2.undo(), a)
        self.assertEqual(h2.redo(), b)
