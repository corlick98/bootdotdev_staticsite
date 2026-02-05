import unittest

from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    value = "test value"
    children = []
    props = {
        "href": "https://www.google.com",
        "target": "_blank",
    }
    def test_repr(self):
        node = HTMLNode("a", self.value, self.children, self.props)
        self.assertEqual(repr(node), f"HTMLNode(a, {self.value}, {self.children}, {self.props})")

    def test_props_to_html(self):
        node = HTMLNode(None, None, None, self.props)
        self.assertEqual(node.props_to_html(), " href=\"https://www.google.com\" target=\"_blank\"")
        node2 = HTMLNode()
        self.assertEqual(node2.props_to_html(), "")
        node3 = HTMLNode(None, None, None, {})
        self.assertEqual(node3.props_to_html(), "")
