from htmlnode import HtmlNode
from leafnode import LeafNode

class ParentNode(HtmlNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, value=None, children=children, props=props)

    #recursion
    def to_html(self):
        if self.tag is None:
            raise ValueError("No value")
        if self.children is None:
            raise ValueError("No Children available")

        child_html = ""

        for child in self.children:
            child_html += child.to_html()

        return f"<{self.tag}{self.props_to_html()}>{child_html}</{self.tag}>"
