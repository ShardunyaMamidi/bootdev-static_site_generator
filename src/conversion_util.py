from textnode import TextType, TextNode
import re
import constants
from leafnode import LeafNode
from blocktype import markdown_to_blocks, block_to_block_type, BlockType
from textnode import text_node_to_html_node
from parentnode import ParentNode

#This is function is for bold, italic, code...
def split_nodes_delimiter(old_nodes, delimiter, text_type):
    new_nodes = []
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_nodes.append(node)
            continue
            
        parts = node.text.split(delimiter)
        if len(parts) % 2 == 0:
            raise Exception(f"Invalid Markdown syntax: delimiter '{delimiter}' not closed.")
            
        for i in range(len(parts)):
            if parts[i] == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(parts[i], TextType.TEXT))
            else:
                new_nodes.append(TextNode(parts[i], text_type))
                
    return new_nodes

def extract_markdown_images(text):
    return re.findall(constants.REGEX_IMAGE, text)

def extract_markdown_links(text):
    return re.findall(constants.REGEX_REG_LINK, text)

def split_nodes_image(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
            
        original_text = node.text
        images = extract_markdown_images(original_text)
        
        if len(images) == 0:
            new_nodes.append(node)
            continue
            
        for image_alt, image_url in images:
            sections = original_text.split(f"![{image_alt}]({image_url})", 1)
            
            if len(sections) != 2:
                raise Exception("Invalid markdown, image is section not closed")
            
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
                
            new_nodes.append(TextNode(image_alt, TextType.IMAGE, image_url))
            
            original_text = sections[1]
            
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
            
    return new_nodes
        

def split_nodes_link(old_nodes):
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
            
        original_text = node.text
        images = extract_markdown_links(original_text)
        
        if len(images) == 0:
            new_nodes.append(node)
            continue
            
        for link_text, link_url in images:
            sections = original_text.split(f"[{link_text}]({link_url})", 1)
            
            if len(sections) != 2:
                raise Exception("Invalid markdown, link section is not closed")
            
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
                
            new_nodes.append(TextNode(link_text, TextType.LINK, link_url))
            
            original_text = sections[1]
            
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
            
    return new_nodes

def text_to_textnodes(text):
    parentNode = TextNode(text, TextType.TEXT, url=None)
    return split_nodes_delimiter(
        split_nodes_delimiter(
            split_nodes_delimiter(
                split_nodes_image(split_nodes_link([parentNode]))
                , "**"
                , TextType.BOLD)
            ,"_"
            , TextType.ITALIC)
        , "`"
        , TextType.CODE)



def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    block_nodes = []

    for block in blocks:
        block_type = block_to_block_type(block)
        
        match block_type:
            case BlockType.PARAGRAH:
                block_nodes.append(create_paragraph_node(block))
            case BlockType.CODE:
                block_nodes.append(create_code_node(block))
            case BlockType.QUOTE:
                block_nodes.append(create_quote_node(block))
            case BlockType.UNORDERED_LIST:
                block_nodes.append(create_unordered_list_node(block))
            case BlockType.ORDERED_LIST:
                block_nodes.append(create_ordered_list_node(block))
            case BlockType.HEADING:
                block_nodes.append(create_heading_node(block))

    return ParentNode("div", block_nodes)

def text_to_children(text):
    """Converts raw text into a list of HTML nodes (inline parsing)"""
    text_nodes = text_to_textnodes(text)
    return [text_node_to_html_node(tn) for tn in text_nodes]

def create_paragraph_node(block):
    return ParentNode("p", text_to_children(block))

def create_heading_node(block):
    level = 0
    for char in block:
        if char == "#": level += 1
        else: break
    content = block[level + 1:].strip()
    return ParentNode(f"h{level}", text_to_children(content))

def create_code_node(block):
    content = block.strip("`").strip()
    code_leaf = LeafNode("code", content)
    return ParentNode("pre", [code_leaf])

def create_quote_node(block):
    lines = [line.lstrip(">").strip() for line in block.split("\n")]
    content = " ".join(lines)
    return ParentNode("blockquote", text_to_children(content))

def create_unordered_list_node(block):
    items = block.split("\n")
    li_nodes = [ParentNode("li", text_to_children(item[2:])) for item in items]
    return ParentNode("ul", li_nodes)

def create_ordered_list_node(block):
    items = block.split("\n")
    li_nodes = []
    for item in items:
        start_index = item.find(" ") + 1
        li_nodes.append(ParentNode("li", text_to_children(item[start_index:])))
    return ParentNode("ol", li_nodes)



