from enum import Enum
import re

class BlockType(Enum):
    PARAGRAH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown):
    return [block.strip() for block in markdown.split("\n\n") if block.strip()]

def block_to_block_type(block):
    #Heading
    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING

    #Code
    if block.startswith("```") and block.endswith("```"):
        return BlockType.CODE

    #Quote
    lines = block.split("\n")
    if block.startswith(">"):
        if all(line.startswith(">") for line in lines):
            return BlockType.QUOTE

    #Unordered list
    if block.startswith("* ") or block.startswith("- "):
        if all(line.startswith("* ") or line.startswith("- ") for line in lines):
            return BlockType.UNORDERED_LIST

    #ordered list
    if block.startswith("1. "):
        is_ordered = True
        for i in range(len(lines)):
            if not lines[i].startswith(f"{i + 1}. "):
                is_ordered = False
                break
        if is_ordered:
            return BlockType.ORDERED_LIST

    # 6. Default: If no patterns match, it's a paragraph
    return BlockType.PARAGRAH

