import pytest
from axe_selenium_python import Axe

BASE_URL = "https://conformaccess.net"

# Pages to check. Add more paths here later; each one becomes its own test.
PAGES = ["/", "/services", "/about", "/how-we-test"]

# Only run rules for WCAG 2.0 / 2.1 / 2.2, levels A and AA
WCAG_AA_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]


@pytest.mark.parametrize("path", PAGES)
def test_page_has_no_wcag_aa_violations(driver, path):
    driver.get(BASE_URL + path)

    axe = Axe(driver)
    axe.inject()                       # puts axe-core's JavaScript into the page
    results = axe.run(options={
        "runOnly": {"type": "tag", "values": WCAG_AA_TAGS}
    })

    violations = results["violations"]

    # Build a readable report in case the test fails
    report = ""
    for v in violations:
        report += f"\n[{v['impact']}] {v['id']}: {v['help']}"
        report += f"\n   affects {len(v['nodes'])} element(s) -> {v['helpUrl']}"

    assert len(violations) == 0, f"{path} has {len(violations)} violation(s):{report}"