import unittest
from blocktype import block_to_block_type, BlockType

class TestBlockType(unittest.TestCase):
    def test_headings(self):
        self.assertEqual(block_to_block_type("# h1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("### h3"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("###### h6"), BlockType.HEADING)
        # Invalid: more than 6 hashes
        self.assertEqual(block_to_block_type("####### h7"), BlockType.PARAGRAH)
        # Invalid: no space after hashes
        self.assertEqual(block_to_block_type("##heading"), BlockType.PARAGRAH)

    def test_code(self):
        self.assertEqual(block_to_block_type("```\ncode\n```"), BlockType.CODE)
        self.assertEqual(block_to_block_type("```code```"), BlockType.CODE)
        # Invalid: missing closing backticks
        self.assertEqual(block_to_block_type("```\ncode"), BlockType.PARAGRAH)

    def test_quote(self):
        self.assertEqual(block_to_block_type("> quote"), BlockType.QUOTE)
        self.assertEqual(block_to_block_type("> line 1\n> line 2\n> line 3"), BlockType.QUOTE)
        # Invalid: one line missing the '>'
        self.assertEqual(block_to_block_type("> line 1\nline 2"), BlockType.PARAGRAH)

    def test_unordered_list(self):
        self.assertEqual(block_to_block_type("* item 1\n* item 2"), BlockType.UNORDERED_LIST)
        self.assertEqual(block_to_block_type("- item 1\n- item 2"), BlockType.UNORDERED_LIST)
        # Invalid: mixing markers is usually fine, but missing a space is not
        self.assertEqual(block_to_block_type("*item1"), BlockType.PARAGRAH)
        # Invalid: middle line missing marker
        self.assertEqual(block_to_block_type("* 1\n2"), BlockType.PARAGRAH)

    def test_ordered_list(self):
        self.assertEqual(block_to_block_type("1. first\n2. second\n3. third"), BlockType.ORDERED_LIST)
        # Invalid: starts at 2
        self.assertEqual(block_to_block_type("2. second\n3. third"), BlockType.PARAGRAH)
        # Invalid: bad increment
        self.assertEqual(block_to_block_type("1. first\n3. third"), BlockType.PARAGRAH)
        # Invalid: missing space
        self.assertEqual(block_to_block_type("1.first"), BlockType.PARAGRAH)

    def test_paragraph(self):
        self.assertEqual(block_to_block_type("This is just a normal paragraph."), BlockType.PARAGRAH)
        self.assertEqual(block_to_block_type("   Indented paragraph"), BlockType.PARAGRAH)