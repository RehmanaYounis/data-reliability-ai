import random
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from uuid import UUID

from data_reliability_ai.ingestion.events import EventType, PlatformEvent


def generate_events(
    count: int,
    seed: int = 42,
    start: datetime = datetime(2026, 1, 1, tzinfo=UTC),
) -> Iterator[PlatformEvent]:
    if count < 0:
        raise ValueError("count must be non-negative")

    rng = random.Random(seed)
    event_types = tuple(EventType)

    for index in range(count):
        user = rng.randint(1, 100)
        session = rng.randint(1, 5)

        yield PlatformEvent(
            event_id=UUID(int=rng.getrandbits(128), version=4),
            user_id=f"user_{user}",
            session_id=f"user_{user}_session_{session}",
            event_type=rng.choice(event_types),
            occurred_at=start + timedelta(seconds=index),
        )
