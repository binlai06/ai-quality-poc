"""Shared pytest fixtures."""

import warnings
from collections.abc import Callable, Iterator

import pytest
import requests

from framework import config
from framework.api.auth_client import AuthClient
from framework.api.booking_client import BookingClient
from framework.api.message_client import MessageClient
from framework.api.room_client import RoomClient
from framework.booking_helper import BookingHelper
from framework.cleanup import BookingCleanup, MessageCleanup, RoomCleanup
from framework.factories.room_factory import RoomFactory
from framework.models.auth import LoginResponse
from framework.models.room import Room


@pytest.fixture(scope="session")
def base_url() -> str:
    """Overrides pytest-playwright's base_url so UI tests use framework/config.py.

    Read at call time, so RBP_BASE_URL set before the session starts is honoured.
    """
    return config.settings.base_url


@pytest.fixture(scope="session")
def auth_client() -> Iterator[AuthClient]:
    """One AuthClient per test session, closed at the end."""
    with AuthClient() as client:
        yield client


@pytest.fixture(scope="session")
def auth_token(auth_client: AuthClient) -> str:
    """Admin token, logged in once per session (once per worker under xdist)."""
    settings = config.settings
    response = auth_client.login(settings.admin_username, settings.admin_password)
    if response.status_code != 200:
        pytest.fail(f"admin login failed: {response.status_code}")
    return LoginResponse.model_validate(response.json()).token


@pytest.fixture(scope="session")
def proxy_room_client() -> Iterator[RoomClient]:
    """Room endpoints through the UI proxy."""
    with RoomClient.via_proxy() as client:
        yield client


@pytest.fixture(scope="session")
def service_room_client() -> Iterator[RoomClient]:
    """Room service called directly."""
    with RoomClient.direct() as client:
        yield client


@pytest.fixture
def room_cleanup(
    service_room_client: RoomClient, auth_token: str
) -> Iterator[RoomCleanup]:
    """Deletes every room a test registers with `track()`, after the test."""
    cleanup = RoomCleanup(service_room_client, auth_token)
    yield cleanup
    cleanup.delete_all()


def _find_room_by_name(client: RoomClient, name: str) -> Room:
    """Find a room by the name we sent: a create response can be wrong (bug D)."""
    listing = client.list_rooms()
    if listing.status_code != 200:
        pytest.fail(f"room lookup failed: {listing.status_code}")
    for item in listing.json()["rooms"]:
        if item["roomName"] == name:
            return Room.model_validate(item)
    pytest.fail(f"room {name} was created but is not in the room list")


@pytest.fixture
def room_from_response(
    service_room_client: RoomClient,
) -> Callable[[requests.Response, str], Room]:
    """Resolve a room create response to the room that was actually asked for.

    RBP bug D (issue #26): with creates in flight on several xdist workers, POST /room can
    answer with another request's room. `--dist loadfile` only serialises one file, and the
    `created_room` fixture is used from five files, so creates do overlap. Any test that
    needs its own room must go through this instead of trusting the response body.
    """

    def resolve(response: requests.Response, expected_name: str) -> Room:
        room = Room.model_validate(response.json())
        if room.roomName != expected_name:
            warnings.warn(
                "RBP bug D: room response was another request's room "
                f"(asked for {expected_name}, got {room.roomName})",
                stacklevel=2,
            )
            room = _find_room_by_name(service_room_client, expected_name)
        return room

    return resolve


@pytest.fixture
def created_room(
    service_room_client: RoomClient,
    auth_token: str,
    room_cleanup: RoomCleanup,
    room_from_response: Callable[[requests.Response, str], Room],
) -> Room:
    """A fresh room, created through the room service and deleted after the test."""
    payload = RoomFactory.build()
    response = service_room_client.create_room(payload.model_dump(), auth_token)
    room_cleanup.track(response)
    if response.status_code != 201:
        pytest.fail(f"room setup failed: {response.status_code}")
    return room_from_response(response, payload.roomName)


@pytest.fixture(scope="session")
def message_client() -> Iterator[MessageClient]:
    """Message service called directly."""
    with MessageClient.direct() as client:
        yield client


@pytest.fixture
def message_cleanup(
    message_client: MessageClient, auth_token: str
) -> Iterator[MessageCleanup]:
    """Deletes every message whose subject a test registers with `track()`, after the test."""
    cleanup = MessageCleanup(message_client, auth_token)
    yield cleanup
    cleanup.delete_all()


@pytest.fixture(scope="session")
def booking_client() -> Iterator[BookingClient]:
    """Booking service called directly."""
    with BookingClient.direct() as client:
        yield client


@pytest.fixture
def booking_cleanup(
    booking_client: BookingClient,
    message_client: MessageClient,
    auth_token: str,
    created_room: Room,
) -> Iterator[BookingCleanup]:
    """Deletes tracked bookings and their messages. Depends on `created_room` so it runs first."""
    cleanup = BookingCleanup(booking_client, message_client, auth_token)
    yield cleanup
    cleanup.delete_all()


@pytest.fixture
def booking_helper(
    booking_client: BookingClient, booking_cleanup: BookingCleanup
) -> BookingHelper:
    """Creates bookings with exact stays; the cleanup deletes them and their messages."""
    return BookingHelper(booking_client, booking_cleanup)
