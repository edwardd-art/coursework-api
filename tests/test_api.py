import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from unittest.mock import patch, Mock
from api import AeroplanesAPI


def test_get_country_bbox_success():
    """Тест для страны из встроенной базы"""
    api = AeroplanesAPI()
    bbox = api.get_country_bbox("Russia")
    # Проверяем, что координаты России из встроенной базы
    assert bbox == [40.0, 80.0, 20.0, 180.0]


def test_get_country_bbox_not_found():
    """Тест для страны, которой нет в базе"""
    api = AeroplanesAPI()
    bbox = api.get_country_bbox("UnknownCountry123")
    assert bbox is None


def test_get_country_bbox_case_insensitive():
    """Тест: регистр не имеет значения"""
    api = AeroplanesAPI()
    bbox1 = api.get_country_bbox("russia")
    bbox2 = api.get_country_bbox("RUSSIA")
    bbox3 = api.get_country_bbox("Russia")
    assert bbox1 == bbox2 == bbox3 == [40.0, 80.0, 20.0, 180.0]