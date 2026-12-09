"""Small lossless-enough HTML tree for the saved Justice pages (stdlib only)."""
from html.parser import HTMLParser
from dataclasses import dataclass, field
import re


@dataclass(eq=False)
class Element:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)
    parent: object = None

    def has(self, cls):
        return cls in self.attrs.get('class', '').split()

    def walk(self):
        yield self
        for child in self.children:
            if isinstance(child, Element):
                yield from child.walk()

    def text(self, clean=True):
        if clean and (self.has('wb-invisible') or
                      (self.tag == 'a' and self.attrs.get('href', '').startswith('#end'))):
            return ''
        return ''.join(c if isinstance(c, str) else c.text(clean) for c in self.children)

    def find_class(self, cls):
        return next((e for e in self.walk() if e.has(cls)), None)

    def ancestors(self):
        e = self.parent
        while e is not None:
            yield e
            e = e.parent


class Tree(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.root = Element('document')
        self.stack = [self.root]
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        e = Element(tag, dict(attrs), parent=self.stack[-1])
        self.stack[-1].children.append(e)
        if tag not in {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'param', 'source', 'track', 'wbr'}:
            self.stack.append(e)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                self.stack = self.stack[:i]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def norm(text):
    return re.sub(r'\s+', ' ', text).strip()
