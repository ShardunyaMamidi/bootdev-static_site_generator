import unittest

from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_with_props(self):
        # Testing a link with a class and href
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com", "class": "primary-btn"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com" class="primary-btn">Click me!</a>')

    def test_leaf_to_html_no_tag(self):
        # Testing raw text (no wrapping tag)
        node = LeafNode(None, "Just some plain text here.")
        self.assertEqual(node.to_html(), "Just some plain text here.")

    def test_leaf_to_html_header(self):
        # Testing a different tag type with a single prop
        node = LeafNode("h1", "Title of My Page", {"id": "main-header"})
        self.assertEqual(node.to_html(), '<h1 id="main-header">Title of My Page</h1>')

    def test_leaf_to_html_empty_props(self):
        # Testing an empty dictionary for props
        node = LeafNode("span", "Empty props test", {})
        self.assertEqual(node.to_html(), "<span>Empty props test</span>")