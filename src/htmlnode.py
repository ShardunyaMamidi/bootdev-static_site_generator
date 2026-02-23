import functools

class HtmlNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        formatted = "" 
        if self.props:
            for ele in self.props:
                to_add = " " + ele + "=" + "\"" + self.props[ele] + "\"" 
                formatted += to_add

        return formatted

    def __repr__(self):
        return f"({self.tag}, {self.value}, {self.children}, {self.props})"

        if not isinstance(other, HtmlNode):
            return False
        return (
            self.tag == other.tag and
            self.value == other.value and
            self.children == other.children and
            self.props == other.props
        )
        
