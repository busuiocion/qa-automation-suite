# qa-automation-suite

![Tests](https://github.com/busuiocion/qa-automation-suite/actions/workflows/tests.yml/badge.svg)

Practice project for test automation in Python. API, UI and accessibility tests, run with GitHub Actions on every push.

- API tests use requests against JSONPlaceholder
- UI tests use Selenium against conformaccess.net
- Accessibility tests run axe-core on a few pages of the same site and fail on any WCAG 2.2 A/AA violation

## Running it

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest -v
```

Chrome runs headless when `CI` is set, so `CI=true pytest -v` runs it the same way as GitHub Actions.

## Notes

axe only catches part of accessibility issues, so this doesn't replace manual testing with a keyboard and screen readers. It's mainly here to catch regressions.

To add a page to the accessibility check, add its path to `PAGES` in `tests/test_accessibility.py`.