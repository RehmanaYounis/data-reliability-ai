import pytest

from data_reliability_ai.generator import generate_events


def test_event_count():
    assert len(list(generate_events(100))) == 100


def test_unique_event_ids():
    events = list(generate_events(100))

    assert len({event.event_id for event in events}) == 100


def test_reproducibility():
    first = list(generate_events(100, seed=42))
    second = list(generate_events(100, seed=42))

    assert first == second


def test_different_seeds():
    first = list(generate_events(100, seed=42))
    second = list(generate_events(100, seed=43))

    assert first != second


def test_event_ordering():
    timestamps = [
        event.occurred_at for event in generate_events(100)
    ]

    assert timestamps == sorted(timestamps)


def test_empty_workload():
    assert list(generate_events(0)) == []


def test_negative_count():
    with pytest.raises(ValueError):
        list(generate_events(-1))