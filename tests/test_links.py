import pytest
import requests

from config import BASE_URL
from tests.links import internal_links
from tests.sitepages import get_site_pages

pytestmark = pytest.mark.links

PAGES = get_site_pages()


# one plain http session for all link checks
@pytest.fixture(scope="module")
def web():
    with requests.Session() as session:
        session.headers["User-Agent"] = "qa-automation-suite link check"
        yield session


# every internal link on the page has to load, report all broken ones at once
@pytest.mark.parametrize("path", PAGES)
def test_no_broken_internal_links(web, path):
    page_url = BASE_URL + path
    r = web.get(page_url, timeout=10)
    assert r.status_code == 200

    broken = []
    for link in sorted(internal_links(r.text, page_url)):
        status = web.get(link, timeout=10).status_code
        if status >= 400:
            broken.append(f"{status} {link}")

    assert not broken, f"{path} has broken links:\n" + "\n".join(broken)
