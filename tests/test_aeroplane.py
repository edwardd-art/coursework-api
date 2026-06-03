import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

import pytest
from aeroplane import Aeroplane


def test_aeroplane_creation():
    a = Aeroplane("abc123", "UAL123", "USA", 250.5, 10000.0, 10100.0)
    assert a.icao24 == "abc123"
    assert a.callsign == "UAL123"
    assert a.origin_country == "USA"
    assert a.velocity == 250.5
    assert a.baro_altitude == 10000.0


def test_aeroplane_velocity_comparison():
    a1 = Aeroplane("a", "C1", "US", 100.0, 5000.0, 5100.0)
    a2 = Aeroplane("b", "C2", "RU", 200.0, 6000.0, 6100.0)
    assert a1 < a2
    assert a2 > a1


def test_aeroplane_from_state_vector():
    state = ["abc123", "UAL123", "USA", None, None, 10, 20, 10500.0, False, 250.5, 90, 0, [], 10600.0]
    a = Aeroplane.from_state_vector(state)
    assert a.icao24 == "abc123"
    assert a.callsign == "UAL123"
    assert a.velocity == 250.5
    assert a.baro_altitude == 10500.0