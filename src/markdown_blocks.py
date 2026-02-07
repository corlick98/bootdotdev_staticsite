from enum import Enum
import re
from htmlnode import HTMLNode
from leafnode import LeafNode
from textnode import text_to_textnodes, text_node_to_html_node
from parentnode import ParentNode

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"


def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    output = []
    for block in blocks:
        block = block.strip()
        if len(block) > 0:
            output.append(block)
    return output

def block_to_block_type(block):
    if re.search(r"^#{1,6} .?", block):
        return BlockType.HEADING
    if block[0:3] == "```" and block[-3:] == "```":
        return BlockType.CODE
    quote = True
    lines = block.split("\n")
    for line in lines:
        if line[0:2] != "> ":
            quote = False
            break
    if quote:
        return BlockType.QUOTE
    unordered = True
    for line in lines:
        if line[0:2] != "- ":
            unordered = False
            break
    if unordered:
        return BlockType.UNORDERED_LIST
    ordered = True
    for line in lines:
        if not re.search(r"^\d?\. .?", line):
            ordered = False
            break
    if ordered:
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH
    
def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    doc = ParentNode("div", [])
    for block in blocks:
        btype = block_to_block_type(block)
        match btype:
            case BlockType.PARAGRAPH:
                out = handle_paragrpah(block)
                p = ParentNode("p", out)
                doc.children.append(p) 
            case BlockType.HEADING:
                h_level = 0
                i=0
                while block[i] == "#":
                    i+=1
                    h_level+=1
                n = ParentNode(f"h{h_level}", handle_paragrpah(block[i+1:]))
                doc.children.append(n)
            case BlockType.CODE:
                c = LeafNode("code", block[3:-3].lstrip())
                p = ParentNode("pre", [c])
                doc.children.append(p)
            case BlockType.QUOTE:
                text = ""
                for line in block.split("\n"):
                    text += line[2:] + "\n"
                n = LeafNode("blockquote", text[:-1])
                doc.children.append(n)
            case BlockType.UNORDERED_LIST:
                l = []
                for line in block.split("\n"):
                    l.append(ParentNode("li", handle_paragrpah(line[2:])))
                doc.children.append(ParentNode("ul", l))
            case BlockType.ORDERED_LIST:
                l = []
                for line in block.split("\n"):
                    l.append(ParentNode("li", handle_paragrpah(line[line.find(" ")+1:])))
                doc.children.append(ParentNode("ol", l))
    return doc

def handle_paragrpah(txt):
    nodes = text_to_textnodes(txt.replace("\n", " "))
    out = []
    for n in nodes:
        out.append(text_node_to_html_node(n))
    return out

