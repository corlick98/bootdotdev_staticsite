import unittest

from textnode import TextNode, TextType, \
    text_node_to_html_node, split_nodes_delimiter, \
    extract_markdown_images, extract_markdown_links, \
    split_nodes_link, split_nodes_image, \
    text_to_textnodes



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

    def test_split_nodes_delimiters(self):
        node = TextNode("This is text with a `code block` word", TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        correct_out = [
            TextNode("This is text with a ", TextType.PLAIN),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.PLAIN),
        ]
        self.assertListEqual(new_nodes, correct_out)

    def test_split_no_delimiters(self):
        node = TextNode(self.text, TextType.PLAIN)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual([node], new_nodes)

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.PLAIN,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.PLAIN),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.PLAIN),
                TextNode(
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.PLAIN,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.PLAIN),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.PLAIN),
                TextNode(
                    "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"
                ),
            ],
            new_nodes,
        )

    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        self.assertListEqual(
            [
                TextNode("This is ", TextType.PLAIN),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.PLAIN),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.PLAIN),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.PLAIN),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.PLAIN),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            nodes
        )


if __name__ == "__main__":
    unittest.main()
