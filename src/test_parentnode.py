import unittest

from parentnode import ParentNode
from leafnode import LeafNode
from blocktype import markdown_to_blocks

class TestParentNode(unittest.TestCase):
    def test_to_html_with_multiple_children(self):
    # Testing a flat list of several children
        node = ParentNode(
            "p",
            [
                LeafNode("b", "Bold text"),
                LeafNode(None, "Normal text"),
                LeafNode("i", "italic text"),
                LeafNode(None, "Normal text"),
            ],
        )
        self.assertEqual(
            node.to_html(),
            "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>"
        )

    def test_to_html_with_nested_parents(self):
        # Testing deep recursion (Grandchild -> Child -> Parent)
        node = ParentNode(
            "div",
            [
                ParentNode(
                    "span",
                    [LeafNode("b", "Deeply nested")],
                    {"class": "inner-span"}
                )
            ],
            {"id": "outer-div"}
        )
        expected = '<div id="outer-div"><span class="inner-span"><b>Deeply nested</b></span></div>'
        self.assertEqual(node.to_html(), expected)

    def test_to_html_with_no_children_raises_error(self):
        # Testing the error handling for missing children
        node = ParentNode("div", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_with_no_tag_raises_error(self):
        # Testing the error handling for missing tag
        node = ParentNode(None, [LeafNode("b", "test")])
        with self.assertRaises(ValueError):
            node.to_html()

    def test_to_html_complex_structure(self):
        # A more realistic "real world" snippet
        node = ParentNode(
            "nav",
            [
                LeafNode("a", "Home", {"href": "/"}),
                LeafNode("a", "About", {"href": "/about"}),
            ],
            {"class": "navbar"}
        )
        expected = '<nav class="navbar"><a href="/">Home</a><a href="/about">About</a></nav>'
        self.assertEqual(node.to_html(), expected)

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
            """
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

* This is a list
* with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "* This is a list\n* with items",
            ],
        )

    def test_markdown_to_blocks_newlines(self):
        # Testing multiple newlines between blocks
        md = """
This is **bolded** paragraph


This is another paragraph
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph",
            ],
        )

    def test_markdown_to_blocks_whitespace(self):
        # Testing "dirty" whitespace (spaces on a "blank" line)
        md = "Block 1\n\n  \n\nBlock 2"
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "Block 1",
                "Block 2",
            ],
        )

    def test_markdown_to_blocks_trailing_whitespace(self):
        # Testing leading/trailing whitespace around the blocks themselves
        md = "   Block 1 with spaces   \n\nBlock 2\n\n\n"
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "Block 1 with spaces",
                "Block 2",
            ],
        )