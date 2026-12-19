import json
from pathlib import Path

import pytest

from pages.contact_form import API_PATH, FIELDS
from pages.home_page import HomePage

DATA = Path(__file__).parent / "data"
INVALID_EMAILS = json.loads((DATA / "invalid_emails.json").read_text())
VALID_EMAILS = json.loads((DATA / "valid_emails.json").read_text())

VALID = {"cf-name": "Test", "cf-email": "test@example.com", "cf-message": "test only"}
REQUIRED_ERRORS = {
    "cf-name": "Please enter your name.",
    "cf-email": "Please enter your email address.",
    "cf-message": "Please tell us a bit about your project.",
}


def fill_except(form, skip, **override):
    values = {**VALID, **override}
    values[skip] = ""
    form.fill(name=values["cf-name"], email=values["cf-email"], message=values["cf-message"])


# the endpoint sends a real email, so it's blocked at network level and stubbed in the
# page. the default stub answers 500: if validation ever breaks, nothing gets sent
@pytest.fixture
def form(driver):
    driver.execute_cdp_cmd("Network.enable", {})
    driver.execute_cdp_cmd("Network.setBlockedURLs", {"urls": [f"*{API_PATH}*"]})
    contact = HomePage(driver).open().contact
    contact.stub_api(status=500, body={"ok": False})
    return contact


# empty submit: every field gets its error, marked invalid, focus on the first one
def test_empty_submit_shows_all_errors(form):
    form.submit_expecting_errors()

    for field, message in REQUIRED_ERRORS.items():
        assert form.error_text(field) == message
        assert form.is_invalid(field), f"{field} not marked aria-invalid"
    assert form.focused_id() == "cf-name"
    assert form.sent_requests() == []


# one field missing: only that one is flagged, and focus goes to it
@pytest.mark.parametrize("field", FIELDS)
def test_only_missing_field_flagged(form, field):
    fill_except(form, field)
    form.submit_expecting_errors()

    assert form.error_text(field) == REQUIRED_ERRORS[field]
    for other in set(FIELDS) - {field}:
        assert not form.error_text(other), f"{other} flagged but was filled"
    assert form.focused_id() == field
    assert form.sent_requests() == []


# spaces only counts as empty
@pytest.mark.parametrize("field", ["cf-name", "cf-message"])
def test_whitespace_only_rejected(form, field):
    fill_except(form, field)
    form.type_into(field, "   ")
    form.submit_expecting_errors()

    assert form.error_text(field) == REQUIRED_ERRORS[field]
    assert form.sent_requests() == []


# every bad format from the data file gets rejected, focus lands on the email field
@pytest.mark.parametrize("email", INVALID_EMAILS)
def test_invalid_email_rejected(form, email):
    form.fill(name="Test", email=email, message="test only")
    form.submit_expecting_errors()

    assert "valid email" in form.error_text("cf-email")
    assert not form.error_text("cf-name")
    assert not form.error_text("cf-message")
    assert form.focused_id() == "cf-email"
    assert form.sent_requests() == []


# good addresses aren't rejected. message left empty so the submit still stops
@pytest.mark.parametrize("email", VALID_EMAILS)
def test_valid_email_accepted(form, email):
    form.fill(name="Test", email=email)
    form.submit_expecting_errors()

    assert not form.error_text("cf-email"), f"{email!r} rejected"
    assert not form.is_invalid("cf-email")
    assert form.focused_id() == "cf-message"
    assert form.sent_requests() == []


# screen readers read the error because the field points at it
def test_errors_linked_with_aria_describedby(form):
    for field in FIELDS:
        assert f"{field}-err" in form.described_by(field)


# fixing a field clears its error right away, others stay
@pytest.mark.parametrize("field", FIELDS)
def test_typing_clears_error(form, field):
    form.submit_expecting_errors()
    form.type_into(field, VALID[field])

    assert not form.error_text(field)
    assert not form.is_invalid(field)
    for other in set(FIELDS) - {field}:
        assert form.error_text(other), f"{other} error cleared by typing in {field}"


# typing clears the error even if the email is still bad, the next submit brings it back
def test_resubmit_revalidates(form):
    form.fill(name="Test", email="bad", message="test only")
    form.submit_expecting_errors()
    form.type_into("cf-email", "-still-bad")
    assert not form.error_text("cf-email")

    form.submit_expecting_errors()
    assert "valid email" in form.error_text("cf-email")
    assert form.sent_requests() == []


# Enter in a text field submits the form like the button does
def test_enter_key_submits(form):
    form.submit_with_enter("cf-name")

    for field in FIELDS:
        assert form.error_text(field)
    assert form.sent_requests() == []


# valid submit: right payload goes out, success message shows, form is cleared
def test_successful_submit(form):
    form.stub_api(status=200, body={"ok": True})
    form.fill(name="Test", email="  test@example.com ", message="test only")
    form.submit()

    state, text = form.wait_for_result()
    assert state == "success"
    assert "your message is on its way" in text
    assert form.sent_requests() == [
        {
            "name": "Test",
            "email": "test@example.com",
            "message": "test only",
            "source": "",
            "company": "",
            "type": "quote",
        }
    ]
    for field in FIELDS:
        assert form.value(field) == ""
    assert form.submit_button().is_enabled()


# server failure: error message with the fallback email, and nothing the user typed is lost
@pytest.mark.parametrize("status, body", [(500, {"ok": False}), (200, {"ok": False})], ids=["http-500", "ok-false"])
def test_failed_submit_keeps_input(form, status, body):
    form.stub_api(status=status, body=body)
    form.fill(name="Test", email="test@example.com", message="test only")
    form.submit()

    state, text = form.wait_for_result()
    assert state == "error"
    assert "something went wrong" in text.lower()
    assert "info@conformaccess.net" in text
    for field, value in VALID.items():
        assert form.value(field) == value
    assert form.submit_button().is_enabled()


pytestmark = pytest.mark.ui
