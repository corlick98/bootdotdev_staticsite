from enum import Enum
from leafnode import LeafNode
import re

class TextType(Enum):
    PLAIN = "plain"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"

class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        return isinstance(other, TextNode) and \
        self.text == other.text and \
        self.text_type == other.text_type and \
        self.url == other.url

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node):
    match text_node.text_type:
        case TextType.PLAIN:
            return LeafNode(None, text_node.text)
        case TextType.BOLD:
            return LeafNode("b", text_node.text)
        case TextType.ITALIC:
            return LeafNode("i", text_node.text)
        case TextType.CODE:
            return LeafNode("code", text_node.text)
        case TextType.LINK:
            return LeafNode("a", text_node.text, {"href":text_node.url})
        case TextType.IMAGE:
            return LeafNode("img", "", {"src":text_node.url, "alt":text_node.text})

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    output = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            output.append(node)
            continue
        parts = node.text.split(delimiter, 2)
        if len(parts) == 1:
            output.append(node)
            continue
        if len(parts) < 3:
            raise Exception("missing closing delimiter")
        if len(parts) > 3:
            raise Exception("too many delimiters")
        output.append(TextNode(parts[0], TextType.PLAIN))
        output.append(TextNode(parts[1], text_type))
        output.extend(split_nodes_delimiter([TextNode(parts[2], TextType.PLAIN)], delimiter, text_type))
    return output
        
def extract_markdown_images(text):
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)

def extract_markdown_links(text):
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    return re.findall(pattern, text)

def split_nodes_image(old_nodes):
    output = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            output.append(node)
            continue
        matches = extract_markdown_images(node.text)
        if len(matches) == 0:
            output.append(node)
            continue
        text = node.text
        for m in matches:
            alt, link = m
            sections = text.split(f"![{alt}]({link})", 1)
            output.append(TextNode(sections[0], TextType.PLAIN))
            output.append(TextNode(alt, TextType.IMAGE, link))
            text = sections[1]
        if len(text) > 0:
            output.append(TextNode(text, TextType.PLAIN))
    return output
        
def split_nodes_link(old_nodes):
    output = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            output.append(node)
            continue
        matches = extract_markdown_links(node.text)
        if len(matches) == 0:
            output.append(node)
            continue
        text = node.text
        for m in matches:
            alt, link = m
            sections = text.split(f"[{alt}]({link})", 1)
            output.append(TextNode(sections[0], TextType.PLAIN))
            output.append(TextNode(alt, TextType.LINK, link))
            text = sections[1]
        if len(text) > 0:
            output.append(TextNode(text, TextType.PLAIN))
    return output

def text_to_textnodes(text):
    nodes = [TextNode(text, TextType.PLAIN)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes