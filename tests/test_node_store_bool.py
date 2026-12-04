import unittest
from aether.storage import Store

class StoreBoolCoerce(unittest.TestCase):
    def setUp(self):
        self.st = Store(":memory:")
        self.st.ensure({"name": "Flag", "fields": [{"name": "on", "type": {"name": "Bool"}}]})

    def test_true_strings_case_insensitive(self):
        rec = self.st.insert("Flag", {"on": "TRUE"})
        self.assertIs(rec["on"], True)
        rec2 = self.st.insert("Flag", {"on": "True"})
        self.assertIs(rec2["on"], True)

    def test_false_strings_case_insensitive(self):
        rec = self.st.insert("Flag", {"on": "FALSE"})
        self.assertIs(rec["on"], False)
        rec2 = self.st.insert("Flag", {"on": "False"})
        self.assertIs(rec2["on"], False)
        rec3 = self.st.insert("Flag", {"on": "off"})
        self.assertIs(rec3["on"], False)
