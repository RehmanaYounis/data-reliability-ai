from datetime import UTC, datetime
from uuid import uuid4

import pytest
from pydantic import ValidationError

from data_reliability_ai.ingestion.events import EventType, PlatformEvent


@pytest.fixture
def event_data():
    return {
        "event_id": uuid4(),
        "user_id": "user_1",
        "session_id": "session_1",
        "event_type": "like",
        "occurred_at": datetime.now(UTC),
    }


def test_valid_event(event_data):
    event = PlatformEvent(**event_data)

    assert event.event_type == EventType.LIKE


@pytest.mark.parametrize(
    "field, value",
    [
        ("event_id", "invalid-uuid"),
        ("user_id", ""),
        ("session_id", ""),
        ("event_type", "unknown"),
        ("occurred_at", datetime(2026, 1, 1)),
        ("unexpected_field", "invalid"),
    ],
)
def test_invalid_event(event_data, field, value):
    event_data[field] = value

    with pytest.raises(ValidationError):
        PlatformEvent(**event_data)
