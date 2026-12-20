import pytest
from axe_selenium_python import Axe
from selenium.webdriver.support.ui import WebDriverWait
from sitepages import BASE_URL, get_site_pages

pytestmark = pytest.mark.a11y

PAGES = get_site_pages()
WCAG_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]

# mobile too, layout is different and target size issues show up there
VIEWPORTS = {"desktop": (1280, 900), "mobile": (375, 812)}


# axe scan on every page x every viewport, WCAG A/AA rules only
@pytest.mark.parametrize("viewport", VIEWPORTS)
@pytest.mark.parametrize("path", PAGES)
def test_no_axe_violations(driver, path, viewport):
    driver.set_window_size(*VIEWPORTS[viewport])
    driver.get(BASE_URL + path)

    # wait for entrance animations (fade-ins) to finish, mid-fade colors give false contrast failures
    WebDriverWait(driver, 5).until(
        lambda d: d.execute_script("return document.getAnimations().every(a => a.playState !== 'running')")
    )

    # inject axe into the page and run it
    axe = Axe(driver)
    axe.inject()
    results = axe.run(options={"runOnly": {"type": "tag", "values": WCAG_TAGS}})
    violations = results["violations"]

    # readable list of what failed, shows up in the pytest output
    report = ""
    for v in violations:
        report += f"\n[{v['impact']}] {v['id']}: {v['help']} ({len(v['nodes'])} elements)"
        report += f"\n  {v['helpUrl']}"
        # first few failing elements, with axe's own reason (colors and ratio for contrast)
        for node in v["nodes"][:3]:
            target = ", ".join(str(t) for t in node.get("target", []))
            lines = (node.get("failureSummary") or "").strip().splitlines()
            reason = lines[-1].strip() if lines else ""
            report += f"\n    -> {target}"
            report += f"\n       {reason}"

    assert not violations, f"{path} ({viewport}): {len(violations)} violation(s){report}"
