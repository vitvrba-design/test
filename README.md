# Hotelový rezervační systém (72 pokojů)

Jednoduchý rezervační systém v Pythonu, který splňuje podmínky:

- hotel má **72 pokojů**,
- rezervace jsou povoleny **pouze od pondělí do pátku** (žádný den pobytu nesmí vycházet na sobotu nebo neděli).

## Jak použít

```python
from datetime import date
from reservation_system import HotelReservationSystem

system = HotelReservationSystem()
reservation = system.create_reservation(
    guest_name="Jan Novák",
    check_in=date(2026, 3, 2),
    check_out=date(2026, 3, 6),
)

print(reservation)
```

## Spuštění testů

```bash
python -m unittest -v
```
