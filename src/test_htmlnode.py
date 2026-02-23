import unittest

from htmlnode import HtmlNode


class TestHtmlNode(unittest.TestCase):
    def test_eq(self):
        node = HtmlNode("")
        node2 = HtmlNode("")
        self.assertEqual(node, node2)

    def test_neq(self):
        node = HtmlNode("This is a text node")
        node2 = HtmlNode("This is a text node")
        self.assertEqual(node, node2)

    def test_neq_children(self):
        node = HtmlNode("This is a text node")
        node2 = HtmlNode("This is a text node")
        self.assertEqual(node, node2)

    def test_eq_value(self):
        node = HtmlNode("This is a text node")
        node2 = HtmlNode("This is a text node")
        self.assertEqual(node, node2)


if __name__ == "__main__":
    unittest.main()