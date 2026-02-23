from enum import Enum
from leafnode import LeafNode

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"

class TextNode():
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if self.text == other.text and self.text_type == other.text_type and self.url == other.url:
            return True
        return False

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node: TextNode):

    text_type_to_html_tag = {
        TextType.BOLD: "b",
        TextType.TEXT: None,
        TextType.IMAGE: "img",
        TextType.ITALIC: "i",
        TextType.CODE: "code",
        TextType.LINK: "a"
    }

    if text_node.text_type not in TextType:
        raise Exception("Provide a valid text type.")

    if text_node.text_type is TextType.IMAGE:
        return LeafNode(text_type_to_html_tag[text_node.text_type], "", {"src": text_node.url, "alt": text_node.text})
    elif text_node.text_type is TextType.LINK:
        return LeafNode(text_type_to_html_tag[text_node.text_type], text_node.text, {"href": text_node.url})

    else:
        return LeafNode(text_type_to_html_tag[text_node.text_type], text_node.text)

