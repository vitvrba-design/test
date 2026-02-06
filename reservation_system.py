from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from typing import Dict, List


WEEKDAY_NAMES = {
    0: "Monday",
    1: "Tuesday",
    2: "Wednesday",
    3: "Thursday",
    4: "Friday",
    5: "Saturday",
    6: "Sunday",
}


@dataclass(frozen=True)
class Reservation:
    reservation_id: int
    guest_name: str
    room_number: int
    check_in: date
    check_out: date


class HotelReservationSystem:
    """Simple in-memory reservation system for a hotel with 72 rooms.

    Business constraints:
    - Hotel has exactly 72 rooms (1..72).
    - Reservations are accepted only if every reserved night is Monday-Friday.
    """

    TOTAL_ROOMS = 72

    def __init__(self) -> None:
        self._reservations: Dict[int, Reservation] = {}
        self._next_id = 1

    def create_reservation(self, guest_name: str, check_in: date, check_out: date) -> Reservation:
        self._validate_dates(check_in, check_out)

        room = self._find_available_room(check_in, check_out)
        if room is None:
            raise ValueError("No available rooms for the selected date range.")

        reservation = Reservation(
            reservation_id=self._next_id,
            guest_name=guest_name,
            room_number=room,
            check_in=check_in,
            check_out=check_out,
        )
        self._reservations[self._next_id] = reservation
        self._next_id += 1
        return reservation

    def cancel_reservation(self, reservation_id: int) -> None:
        if reservation_id not in self._reservations:
            raise ValueError(f"Reservation with id {reservation_id} does not exist.")
        del self._reservations[reservation_id]

    def list_reservations(self) -> List[Reservation]:
        return sorted(self._reservations.values(), key=lambda r: r.reservation_id)

    def _validate_dates(self, check_in: date, check_out: date) -> None:
        if check_out <= check_in:
            raise ValueError("check_out must be after check_in.")

        day = check_in
        while day < check_out:
            if day.weekday() > 4:
                weekday_name = WEEKDAY_NAMES[day.weekday()]
                raise ValueError(
                    f"Reservations are allowed only Monday-Friday. Invalid date: {day} ({weekday_name})."
                )
            day += timedelta(days=1)

    def _find_available_room(self, check_in: date, check_out: date) -> int | None:
        for room in range(1, self.TOTAL_ROOMS + 1):
            if self._is_room_available(room, check_in, check_out):
                return room
        return None

    def _is_room_available(self, room_number: int, check_in: date, check_out: date) -> bool:
        for reservation in self._reservations.values():
            if reservation.room_number != room_number:
                continue

            overlap = not (
                check_out <= reservation.check_in
                or check_in >= reservation.check_out
            )
            if overlap:
                return False
        return True
