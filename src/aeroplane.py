from typing import Optional


class Aeroplane:
    """Класс для работы с информацией о самолёте"""

    def __init__(
        self,
        icao24: str,
        callsign: str,
        origin_country: str,
        velocity: Optional[float],
        baro_altitude: Optional[float],
        geo_altitude: Optional[float]
    ):
        self._icao24 = icao24
        self._callsign = callsign.strip() if callsign else "N/A"
        self._origin_country = origin_country
        self._velocity = self._validate_float(velocity, "скорость")
        self._baro_altitude = self._validate_float(baro_altitude, "барометрическая высота")
        self._geo_altitude = self._validate_float(geo_altitude, "геометрическая высота")

    @staticmethod
    def _validate_float(value: Optional[float], name: str) -> float:
        if value is None:
            return 0.0
        try:
            return float(value)
        except (TypeError, ValueError):
            print(f"Некорректное значение для {name}: {value}, установлено 0")
            return 0.0

    @property
    def icao24(self) -> str:
        return self._icao24

    @property
    def callsign(self) -> str:
        return self._callsign

    @property
    def origin_country(self) -> str:
        return self._origin_country

    @property
    def velocity(self) -> float:
        return self._velocity

    @property
    def baro_altitude(self) -> float:
        return self._baro_altitude

    @property
    def geo_altitude(self) -> float:
        return self._geo_altitude

    # Сравнение по скорости
    def __lt__(self, other: 'Aeroplane') -> bool:
        return self._velocity < other._velocity

    def __le__(self, other: 'Aeroplane') -> bool:
        return self._velocity <= other._velocity

    def __gt__(self, other: 'Aeroplane') -> bool:
        return self._velocity > other._velocity

    def __ge__(self, other: 'Aeroplane') -> bool:
        return self._velocity >= other._velocity

    def __eq__(self, other: 'Aeroplane') -> bool:
        return self._velocity == other._velocity

    # Сравнение по высоте
    def higher_than(self, other: 'Aeroplane') -> bool:
        return self._baro_altitude > other._baro_altitude

    def lower_than(self, other: 'Aeroplane') -> bool:
        return self._baro_altitude < other._baro_altitude

    @classmethod
    def from_state_vector(cls, state: list) -> 'Aeroplane':
        """Создаёт объект из вектора состояния OpenSky"""
        return cls(
            icao24=state[0],
            callsign=state[1] or "N/A",
            origin_country=state[2],
            velocity=state[9] if len(state) > 9 else None,
            baro_altitude=state[7] if len(state) > 7 else None,
            geo_altitude=state[13] if len(state) > 13 else None
        )

    def __str__(self) -> str:
        return (f"Aeroplane({self._callsign}, {self._origin_country}, "
                f"скорость={self._velocity} м/с, высота={self._baro_altitude} м)")

    def __repr__(self) -> str:
        return self.__str__()