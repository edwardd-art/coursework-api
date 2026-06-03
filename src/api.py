from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
import requests


class BaseAPI(ABC):
    @abstractmethod
    def get_country_bbox(self, country_name: str) -> Optional[List[float]]:
        pass

    @abstractmethod
    def get_aeroplanes_in_bbox(self, bbox: List[float]) -> List[Dict[str, Any]]:
        pass


class AeroplanesAPI(BaseAPI):
    OPENSKY_URL = "https://opensky-network.org/api/states/all"

    # Встроенные координаты для популярных стран
    COUNTRY_BBOX = {
        "russia": [40.0, 80.0, 20.0, 180.0],
        "usa": [24.0, 49.0, -125.0, -66.0],
        "germany": [47.0, 55.0, 5.0, 15.0],
        "france": [41.0, 51.0, -5.0, 9.0],
        "uk": [49.0, 59.0, -8.0, 2.0],
        "china": [18.0, 54.0, 73.0, 135.0],
        "japan": [30.0, 46.0, 128.0, 146.0],
        "canada": [41.0, 83.0, -141.0, -52.0],
        "australia": [-44.0, -9.0, 113.0, 154.0],
        "india": [6.0, 36.0, 68.0, 98.0],
        "brazil": [-34.0, 6.0, -74.0, -34.0],
        "spain": [36.0, 44.0, -9.0, 4.0],
        "italy": [35.0, 47.0, 6.0, 19.0],
    }

    def get_country_bbox(self, country_name: str) -> Optional[List[float]]:
        """
        Получает bounding box страны из встроенной базы.
        """
        country_lower = country_name.lower()

        if country_lower in self.COUNTRY_BBOX:
            bbox = self.COUNTRY_BBOX[country_lower]
            print(f"Координаты для '{country_name}' найдены в базе")
            return bbox

        # Если страны нет в базе
        print(f"Страна '{country_name}' не найдена в базе. Доступные страны: {', '.join(self.COUNTRY_BBOX.keys())}")
        return None

    def get_aeroplanes_in_bbox(self, bbox: List[float]) -> List[Dict[str, Any]]:
        """
        Получает данные о самолётах через OpenSky API.
        """
        try:
            params = {
                "lamin": bbox[0],
                "lamax": bbox[1],
                "lomin": bbox[2],
                "lomax": bbox[3],
            }
            response = requests.get(self.OPENSKY_URL, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            return data.get("states", [])

        except requests.RequestException as e:
            print(f"Ошибка при запросе к OpenSky: {e}")
            return []