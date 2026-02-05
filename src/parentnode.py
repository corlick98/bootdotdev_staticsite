from htmlnode import HTMLNode

class ParentNode(HTMLNode):

    def __init__(self, tag, children,  props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Parent node tag can not be None")
        if self.children is None:
            raise ValueError("Parent node children can not be None")
        out = f"<{self.tag}{self.props_to_html()}>"
        for child in self.children:
            out += child.to_html()
        out += f"</{self.tag}>"
        return out

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"
