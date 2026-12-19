import json
from pathlib import Path

import pytest

from clients.booking_client import BookingClient
from config import BOOKER_PASS, BOOKER_USER

BOOKING = json.loads((Path(__file__).parent / "data" / "booking.json").read_text())


@pytest.fixture
def booker(api):
    return BookingClient(api)


# log in once for the whole file
@pytest.fixture(scope="module")
def token(api):
    t = BookingClient(api).login(BOOKER_USER, BOOKER_PASS)
    assert t, "login failed"
    return t


# every test gets its own booking, deleted after the test
@pytest.fixture
def booking_id(booker, token):
    r = booker.create(BOOKING)
    assert r.status_code == 200
    new_id = r.json()["bookingid"]
    yield new_id
    booker.delete(new_id, token)


# created booking reads back exactly as sent
@pytest.mark.smoke
def test_create_booking(booker, booking_id):
    r = booker.get(booking_id)
    assert r.status_code == 200
    assert r.json() == BOOKING


# wrong password gets no token
def test_login_bad_password(booker):
    assert booker.login(BOOKER_USER, "wrong") is None


# PUT with a valid token replaces the booking
def test_update_booking(booker, booking_id, token):
    changed = {**BOOKING, "firstname": "Ion"}
    r = booker.update(booking_id, changed, token)
    assert r.status_code == 200
    assert r.json() == changed


# PATCH only touches the field we send
def test_patch_booking(booker, booking_id, token):
    r = booker.patch(booking_id, {"totalprice": 200}, token)
    assert r.status_code == 200
    assert r.json() == {**BOOKING, "totalprice": 200}


# bad token can't change anything
def test_update_with_bad_token_forbidden(booker, booking_id):
    r = booker.update(booking_id, BOOKING, "not-a-real-token")
    assert r.status_code == 403
    assert booker.get(booking_id).json() == BOOKING


# delete returns 201 on this api, then the booking is gone
def test_delete_booking(booker, booking_id, token):
    assert booker.delete(booking_id, token).status_code == 201
    assert booker.get(booking_id).status_code == 404


pytestmark = pytest.mark.api
