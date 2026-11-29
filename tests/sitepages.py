from urllib.parse import urlparse
import xml.etree.ElementTree as ET

import requests

BASE_URL = "https://conformaccess.net"


# pull every page path from sitemap.xml so new pages get tested automatically
def get_site_pages():
    resp = requests.get(f"{BASE_URL}/sitemap.xml", timeout=10)
    resp.raise_for_status()

    # sitemap uses a namespace, findall returns nothing without it
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    root = ET.fromstring(resp.content)

    # keep just the path part, e.g. /services
    paths = []
    for loc in root.findall("sm:url/sm:loc", ns):
        paths.append(urlparse(loc.text.strip()).path or "/")
    return paths