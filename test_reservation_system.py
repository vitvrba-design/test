import unittest
from datetime import date

from reservation_system import HotelReservationSystem


class HotelReservationSystemTests(unittest.TestCase):
    def setUp(self) -> None:
        self.system = HotelReservationSystem()

    def test_create_valid_weekday_reservation(self) -> None:
        reservation = self.system.create_reservation(
            "Alice", date(2026, 3, 2), date(2026, 3, 6)
        )
        self.assertEqual(reservation.room_number, 1)
        self.assertEqual(reservation.guest_name, "Alice")

    def test_reject_weekend_dates(self) -> None:
        with self.assertRaisesRegex(ValueError, "Monday-Friday"):
            self.system.create_reservation(
                "Bob", date(2026, 3, 6), date(2026, 3, 9)
            )

    def test_capacity_72_rooms(self) -> None:
        for i in range(72):
            reservation = self.system.create_reservation(
                f"Guest-{i}", date(2026, 3, 2), date(2026, 3, 3)
            )
            self.assertEqual(reservation.room_number, i + 1)

        with self.assertRaisesRegex(ValueError, "No available rooms"):
            self.system.create_reservation(
                "Overflow", date(2026, 3, 2), date(2026, 3, 3)
            )

    def test_cancel_reservation_frees_room(self) -> None:
        reservation = self.system.create_reservation(
            "Charlie", date(2026, 3, 2), date(2026, 3, 3)
        )
        self.system.cancel_reservation(reservation.reservation_id)

        new_reservation = self.system.create_reservation(
            "Dana", date(2026, 3, 2), date(2026, 3, 3)
        )
        self.assertEqual(new_reservation.room_number, 1)


if __name__ == "__main__":
    unittest.main()
