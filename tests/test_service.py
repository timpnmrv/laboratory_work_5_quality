from datetime import datetime

import pytest

from app.service import book_room


def at(hour, minute=0):
    return datetime(2030, 1, 15, hour, minute)


@pytest.mark.unit
def test_book_free_room(fake_rooms, fake_bookings):
    booking = book_room(1, "Анна", at(10), at(11), fake_rooms, fake_bookings)
    assert fake_bookings.added == [booking]


@pytest.mark.unit
def test_missing_room(fake_rooms, fake_bookings):
    before = fake_bookings.added.copy()
    with pytest.raises(LookupError):
        book_room(2, "Анна", at(10), at(11), fake_rooms, fake_bookings)
    assert fake_bookings.added == before


@pytest.mark.unit
@pytest.mark.parametrize("end", [at(10), at(9)])
def test_invalid_interval(end, fake_rooms, fake_bookings):
    before = fake_bookings.added.copy()
    with pytest.raises(ValueError):
        book_room(1, "Анна", at(10), end, fake_rooms, fake_bookings)
    assert fake_bookings.added == before


@pytest.mark.unit
@pytest.mark.parametrize("start, end, overlaps", [
    (at(9), at(10), False),
    (at(11), at(12), False),
    (at(9, 30), at(10, 30), True),
    (at(10, 30), at(11, 30), True),
    (at(10), at(11), True),
    (at(9), at(12), True),
    (at(10, 15), at(10, 45), True),
])
def test_overlap(start, end, overlaps, fake_rooms, fake_bookings):
    book_room(1, "Анна", at(10), at(11), fake_rooms, fake_bookings)
    before = fake_bookings.added.copy()

    if overlaps:
        with pytest.raises(ValueError):
            book_room(1, "Борис", start, end, fake_rooms, fake_bookings)
        assert fake_bookings.added == before
    else:
        booking = book_room(1, "Борис", start, end, fake_rooms, fake_bookings)
        assert fake_bookings.added == before + [booking]
