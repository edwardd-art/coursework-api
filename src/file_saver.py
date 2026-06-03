from abc import ABC, abstractmethod
import json
import os
from typing import List, Optional
from aeroplane import Aeroplane


class BaseFileSaver(ABC):
    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        pass

    @abstractmethod
    def get_aeroplanes_by_country(self, country: str) -> List[Aeroplane]:
        pass

    @abstractmethod
    def delete_aeroplane(self, icao24: str) -> bool:
        pass

    @abstractmethod
    def load_all(self) -> List[Aeroplane]:
        pass


class JSONSaver(BaseFileSaver):
    def __init__(self, filename: str = "aeroplanes.json"):
        self.filename = filename
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Создаёт файл с пустым списком, если не существует"""
        if not os.path.exists(self.filename):
            with open(self.filename, 'w', encoding='utf-8') as f:
                json.dump([], f, ensure_ascii=False, indent=2)
        else:
            # Проверяем, что файл не пустой и содержит валидный JSON
            try:
                with open(self.filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                if not isinstance(data, list):
                    # Если файл содержит не список, перезаписываем
                    with open(self.filename, 'w', encoding='utf-8') as f:
                        json.dump([], f, ensure_ascii=False, indent=2)
            except (json.JSONDecodeError, FileNotFoundError):
                # Если файл повреждён или пустой, перезаписываем
                with open(self.filename, 'w', encoding='utf-8') as f:
                    json.dump([], f, ensure_ascii=False, indent=2)

    def _load_data(self) -> List[dict]:
        """Загружает данные из JSON"""
        with open(self.filename, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _save_data(self, data: List[dict]) -> None:
        """Сохраняет данные в JSON"""
        with open(self.filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет самолёт в JSON"""
        data = self._load_data()
        aeroplane_dict = {
            "icao24": aeroplane.icao24,
            "callsign": aeroplane.callsign,
            "origin_country": aeroplane.origin_country,
            "velocity": aeroplane.velocity,
            "baro_altitude": aeroplane.baro_altitude,
            "geo_altitude": aeroplane.geo_altitude
        }
        # Проверяем, нет ли уже такого самолёта (по icao24)
        existing = [item for item in data if item.get("icao24") == aeroplane.icao24]
        if not existing:
            data.append(aeroplane_dict)
            self._save_data(data)

    def get_aeroplanes_by_country(self, country: str) -> List[Aeroplane]:
        """Возвращает самолёты по стране регистрации"""
        data = self._load_data()
        result = []
        for item in data:
            if item.get("origin_country", "").lower() == country.lower():
                result.append(Aeroplane(
                    icao24=item["icao24"],
                    callsign=item["callsign"],
                    origin_country=item["origin_country"],
                    velocity=item["velocity"],
                    baro_altitude=item["baro_altitude"],
                    geo_altitude=item["geo_altitude"]
                ))
        return result

    def delete_aeroplane(self, icao24: str) -> bool:
        """Удаляет самолёт по ICAO24"""
        data = self._load_data()
        for i, item in enumerate(data):
            if item.get("icao24") == icao24:
                data.pop(i)
                self._save_data(data)
                return True
        return False

    def load_all(self) -> List[Aeroplane]:
        """Загружает все самолёты из файла"""
        data = self._load_data()
        result = []
        for item in data:
            result.append(Aeroplane(
                icao24=item["icao24"],
                callsign=item["callsign"],
                origin_country=item["origin_country"],
                velocity=item["velocity"],
                baro_altitude=item["baro_altitude"],
                geo_altitude=item["geo_altitude"]
            ))
        return result