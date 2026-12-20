# qa-automation-suite

![Tests](https://github.com/busuiocion/qa-automation-suite/actions/workflows/tests.yml/badge.svg)

Practice project for test automation in Python. UI, API and accessibility tests, run with GitHub Actions on every push and pull request.

## What's covered

- UI tests with Selenium, built on the Page Object Model: navigation, mobile menu, FAQ, contact form validation
- Basic checks on every page in the sitemap: title, `lang`, one h1, meta description, skip link
- Broken link check on every page in the sitemap
- Accessibility: axe-core on every page at desktop and mobile size, fails on any WCAG 2.2 A/AA violation
- API tests with requests, through small client classes:
  - JSONPlaceholder: full CRUD, PUT vs PATCH, JSON schema contract checks, 404s, nested resources, response time
  - restful-booker: token auth, a fresh booking per test with cleanup, rejects bad passwords and bad tokens
- Every PR runs the tests and an automated code review in GitHub Actions

## Layout

```
pages/          page objects and shared components (nav menu, FAQ, contact form)
clients/        api clients, one base class plus one per api
tests/          test files, fixtures in conftest.py
tests/data/     test data used by data-driven tests
tests/schemas/  json schemas for api contract checks
config.py       base urls and credentials, can be overridden with env vars
```

## Running it

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest -v
```

Some useful variations:

```bash
CI=true pytest -v                       # headless, same as GitHub Actions
pytest tests/test_contact_form.py -v    # one file
BASE_URL=https://staging.example.com pytest   # another environment
```

Run a slice of the suite:

```bash
pytest -m smoke        # quick check, under a minute
pytest -m api          # api only, no browser
pytest -n auto         # everything, in parallel
pytest --html=report.html --self-contained-html   # with the html report
```

## Notes

- The contact form tests never send a real message. They only submit invalid data or use a stubbed request.
- axe only catches part of accessibility issues, so this doesn't replace manual testing with a keyboard and screen readers.
- To add a test case for invalid emails, add a line to `tests/data/invalid_emails.json`.
- Pipeline: ruff lint and format check, tests run in parallel with pytest-xdist (full suite in under a minute), HTML report with a screenshot on every UI failure
- Nightly full run at 13:00 UTC with retries for flaky tests, quarantine marker keeps known-flaky tests off PRs
- Test markers: `smoke`, `api`, `ui`, `a11y`, `links`, `quarantine`