import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from unittest.mock import patch, Mock
from main import user_interaction


def test_user_interaction_country_not_found(capsys):
    """Тест: ввод несуществующей страны"""
    with patch('builtins.input', return_value='UnknownCountry123'):
        user_interaction()
    captured = capsys.readouterr()
    assert "Страна 'UnknownCountry123' не найдена в базе" in captured.out


def test_user_interaction_empty_country(capsys):
    """Тест: пустой ввод страны"""
    with patch('builtins.input', return_value=''):
        user_interaction()
    captured = capsys.readouterr()
    assert "Название страны не может быть пустым" in captured.out


def test_user_interaction_russia(capsys):
    """Тест: ввод страны Russia"""
    with patch('builtins.input', side_effect=['Russia', '5', '']):
        with patch('src.api.AeroplanesAPI.get_aeroplanes_in_bbox', return_value=[]):
            user_interaction()
    captured = capsys.readouterr()
    assert "Координаты для 'Russia' найдены в базе" in captured.out