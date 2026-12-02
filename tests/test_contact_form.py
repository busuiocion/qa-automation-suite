import json
from pathlib import Path

import pytest

from pages.contact_form import FIELDS
from pages.home_page import HomePage

INVALID_EMAILS = json.loads((Path(__file__).parent / "data" / "invalid_emails.json").read_text())


@pytest.fixture
def form(driver):
    return HomePage(driver).open().contact


# empty submit: every field gets an error, marked invalid, focus on the first one
def test_empty_submit_shows_all_errors(form):
    form.submit_expecting_errors()

    for field in FIELDS:
        assert form.error_text(field), f"{field} has no error message"
        assert form.is_invalid(field), f"{field} not marked aria-invalid"
    assert form.focused_id() == "cf-name"


# every bad format from the data file gets rejected, focus lands on the email field
@pytest.mark.parametrize("email", INVALID_EMAILS)
def test_invalid_email_rejected(form, email):
    form.fill(name="Test", email=email, message="test only")
    form.submit_expecting_errors()

    assert "valid email" in form.error_text("cf-email")
    assert not form.error_text("cf-name")
    assert form.focused_id() == "cf-email"


# screen readers read the error because the field points at it
def test_errors_linked_with_aria_describedby(form):
    for field in FIELDS:
        assert form.described_by(field) == f"{field}-err"


# fixing a field clears its error right away, others stay
def test_typing_clears_error(form):
    form.submit_expecting_errors()
    form.type_into("cf-name", "Ion")

    assert not form.error_text("cf-name")
    assert not form.is_invalid("cf-name")
    assert form.error_text("cf-email")