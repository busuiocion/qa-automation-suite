from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

from config import BASE_URL


# grabs every href from the <a> tags on a page
class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.hrefs.append(href)


# internal links only, made absolute, skip anchors, mailto and tel
def internal_links(html, page_url):
    parser = LinkParser()
    parser.feed(html)
    host = urlparse(BASE_URL).netloc
    links = set()
    for href in parser.hrefs:
        if href.startswith(("#", "mailto:", "tel:", "javascript:")):
            continue
        url = urljoin(page_url, href).split("#")[0]
        if urlparse(url).netloc == host:
            links.add(url)
    return links
