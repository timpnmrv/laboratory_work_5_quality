from datetime import datetime

import pytest

from app.models import Booking, Room
from app.repositories import BookingRepository, RoomRepository
from app.service import book_room


@pytest.mark.integration
def test_booking_saved(db_session):
    room = Room(name="Алтай", capacity=4)
    db_session.add(room)
    db_session.flush()

    start = datetime(2030, 1, 15, 10)
    end = datetime(2030, 1, 15, 11)
    rooms = RoomRepository(db_session)
    bookings = BookingRepository(db_session)
    booking = book_room(room.id, "Анна", start, end, rooms, bookings)

    row = (
        db_session.query(Booking.room_id, Booking.start_time, Booking.end_time)
        .filter(Booking.id == booking.id)
        .one()
    )
    assert row.room_id == room.id
    assert row.start_time == start
    assert row.end_time == end
