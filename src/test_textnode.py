import unittest

from textnode import TextNode, TextType, text_node_to_html_node



class TestTextNode(unittest.TestCase):
    text = "This is a text node"
    url = "This is a url"
    def test_eq(self):
        node = TextNode(self.text, TextType.BOLD)
        node2 = TextNode(self.text, TextType.BOLD)
        self.assertEqual(node, node2)

    def test_neq(self):
        node = TextNode(self.text, TextType.BOLD)
        node2 = TextNode(self.text, TextType.ITALIC)
        node3 = TextNode(self.text+" hello", TextType.BOLD)
        node4 = TextNode(self.text, TextType.BOLD, self.url)
        # test different text type
        self.assertNotEqual(node, node2)
        # test different text
        self.assertNotEqual(node, node3)
        # test different url
        self.assertNotEqual(node, node4)

    def test_bold(self):
        node = TextNode(self.text, TextType.BOLD)
        self.assertEqual(repr(node), f"TextNode({self.text}, bold, None)")

    def test_italic(self):
        node = TextNode(self.text, TextType.ITALIC)
        self.assertEqual(repr(node), f"TextNode({self.text}, italic, None)")

    def test_code(self):
        node = TextNode(self.text, TextType.CODE)
        self.assertEqual(repr(node), f"TextNode({self.text}, code, None)")

    def test_link(self):
        node = TextNode(self.text, TextType.LINK, self.url)
        self.assertEqual(repr(node), f"TextNode({self.text}, link, {self.url})")

    def test_image(self):
        node = TextNode(self.text, TextType.IMAGE, self.url)
        self.assertEqual(repr(node), f"TextNode({self.text}, image, {self.url})")

    def test_plain_to_html(self):
        node = TextNode(self.text, TextType.PLAIN)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, self.text)

    def test_bold_to_html(self):
        node = TextNode(self.text, TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, self.text)

    def test_italic_to_html(self):
        node = TextNode(self.text, TextType.ITALIC)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "i")
        self.assertEqual(html_node.value, self.text)

    def test_code_to_html(self):
        node = TextNode(self.text, TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, self.text)
        
    def test_link_to_html(self):
        node = TextNode(self.text, TextType.LINK, self.url)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, self.text)
        self.assertEqual(html_node.props["href"], self.url)

    def test_image_to_html(self):
        node = TextNode(self.text, TextType.IMAGE, self.url)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props["src"], self.url)
        self.assertEqual(html_node.props["alt"], self.text)



if __name__ == "__main__":
    unittest.main()