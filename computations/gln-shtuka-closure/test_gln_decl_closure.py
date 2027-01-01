#!/usr/bin/env python3
"""Unit tests for the deterministic reading-aid policy (not Lean tests)."""
import unittest
from gln_decl_closure import declarations, inventory


class LexicalTests(unittest.TestCase):
    def names(self, source, root):
        return [d.name for d in inventory(root, declarations(source))]

    def test_ambiguous_open_never_chooses_first(self):
        src = """
namespace A
def choice := 0
end A
namespace B
def choice := 1
end B
section
open B A
def target := choice
end
def outside := choice
"""
        self.assertEqual(self.names(src, "target"), ["A.choice", "B.choice", "target"])
        self.assertEqual(self.names(src, "outside"), ["outside"])

    def test_unresolved_field_revisited_for_later_owners(self):
        src = """
namespace A
structure Actor where
def Actor.In := retag
def retag := 0
end A
namespace B
structure Actor where
def Actor.In := 1
end B
namespace Unrelated
namespace W
def ignored := 0
end W
end Unrelated
def reveal := (A.Actor, B.Actor)
def target := (W.In, reveal)
"""
        names = self.names(src, "target")
        self.assertIn("A.Actor.In", names)
        self.assertIn("B.Actor.In", names)
        self.assertIn("A.retag", names)
        self.assertNotIn("Unrelated.W.ignored", names)

    def test_nested_comments_strings_and_literal_sorry(self):
        src = '''
def ghost := 0
def clean := "sorry ghost \\" and /-" -- sorry ghost
/- /- def fake := sorry -/
def fake2 := sorry -/
def raw := r#"sorry ghost \" still literal"#
def hole : True := sorry
'''
        ds = declarations(src)
        self.assertFalse(ds["clean"].sorry)
        self.assertFalse(ds["raw"].sorry)
        self.assertTrue(ds["hole"].sorry)
        self.assertNotIn("fake", ds)
        self.assertNotIn("fake2", ds)
        self.assertEqual(self.names(src, "clean"), ["clean"])
        self.assertEqual(self.names(src, "raw"), ["raw"])

    def test_selective_and_one_shot_open(self):
        src = """
namespace A
def first := 0
def second := 1
end A
section
open A (first)
def selective := (first, second)
end
open A in
def temporary := second
def not_seen := second
def absolute := _root_.A.second
"""
        self.assertEqual(self.names(src, "selective"), ["A.first", "selective"])
        self.assertEqual(self.names(src, "temporary"), ["A.second", "temporary"])
        self.assertEqual(self.names(src, "not_seen"), ["not_seen"])
        self.assertEqual(self.names(src, "absolute"), ["A.second", "absolute"])


if __name__ == "__main__":
    unittest.main()
