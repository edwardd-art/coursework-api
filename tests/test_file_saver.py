import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
import tempfile
import json
from aeroplane import Aeroplane
from file_saver import JSONSaver


def test_json_saver_add_and_load():
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tmp:
        filename = tmp.name

    saver = JSONSaver(filename)
    a = Aeroplane("abc", "TEST", "USA", 100.0, 5000.0, 5100.0)
    saver.add_aeroplane(a)

    loaded = saver.load_all()
    assert len(loaded) == 1
    assert loaded[0].icao24 == "abc"

    os.unlink(filename)


def test_json_saver_filter_by_country():
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tmp:
        filename = tmp.name

    saver = JSONSaver(filename)
    a1 = Aeroplane("a", "C1", "USA", 100.0, 5000.0, 5100.0)
    a2 = Aeroplane("b", "C2", "Russia", 200.0, 6000.0, 6100.0)
    saver.add_aeroplane(a1)
    saver.add_aeroplane(a2)

    usa_planes = saver.get_aeroplanes_by_country("USA")
    assert len(usa_planes) == 1

    os.unlink(filename)


def test_json_saver_delete():
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tmp:
        filename = tmp.name

    saver = JSONSaver(filename)
    a = Aeroplane("abc", "TEST", "USA", 100.0, 5000.0, 5100.0)
    saver.add_aeroplane(a)

    assert saver.delete_aeroplane("abc") is True
    assert len(saver.load_all()) == 0

    os.unlink(filename)