import unittest

from markdown_blocks import markdown_to_blocks, \
                block_to_block_type, BlockType, \
                markdown_to_html_node


class TestMarkdownBlocks(unittest.TestCase):
    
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

    def test_mtb_extra_newlines(self):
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


    def test_btb_heading(self):
        headings = ["# hello",
            "## hello",
            "### hello",
            "#### hello",
            "##### hello",
            "###### hello"
        ]
        too_many = "####### hello"
        no_space = "#hello"
        for h in headings:
            self.assertEqual(block_to_block_type(h), BlockType.HEADING)
        self.assertEqual(block_to_block_type(too_many), BlockType.PARAGRAPH)
        self.assertEqual(block_to_block_type(no_space), BlockType.PARAGRAPH)

    def test_btb_code(self):
        text = """```
        def test():
            return "hello"
```"""
        self.assertEqual(block_to_block_type(text), BlockType.CODE)

    def test_btb_quote(self):
        text = """> test
> test2
> test3"""
        self.assertEqual(block_to_block_type(text), BlockType.QUOTE)

    def test_btb_unordered(self):
        text = """- item
- item
- item"""
        self.assertEqual(block_to_block_type(text), BlockType.UNORDERED_LIST)
    
    def test_btb_ordered(self):
        text = """1. item
2. item
3. item"""
        self.assertEqual(block_to_block_type(text), BlockType.ORDERED_LIST)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_quote(self):
        md = """
> this is
> a quote
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>this is\na quote</blockquote></div>"
        )
    
    def test_unordered(self):
        md = """
- this
- is
- a
- list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>this</li><li>is</li><li>a</li><li>list</li></ul></div>"
        )

    def test_ordered(self):
        md = """
1. this
2. is
3. a
4. list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>this</li><li>is</li><li>a</li><li>list</li></ol></div>"
        )

    def test_header(self):
        md = " test"
        for i in range(1, 7):
            node = markdown_to_html_node("#"*i+md)
            html = node.to_html()
            self.assertEqual(html, f"<div><h{i}>test</h{i}></div>")

    def test_quote(self):
        md = """
Here's the deal, **I like Tolkien**.

> "I am in fact a Hobbit in all but size."
> 
> -- J.R.R. Tolkien
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>Here's the deal, <b>I like Tolkien</b>.</p><blockquote>\"I am in fact a Hobbit in all but size.\"\n\n-- J.R.R. Tolkien</blockquote></div>"
        )

