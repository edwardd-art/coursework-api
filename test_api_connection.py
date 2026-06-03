import requests
import sys


def test_nominatim():
    print("Testing Nominatim API...")
    headers = {"User-Agent": "TestApp/1.0 (test@example.com)"}
    params = {"q": "Russia", "format": "json", "limit": 1}

    try:
        response = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params=params,
            headers=headers,
            timeout=30
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            if data:
                print(f"Found: {data[0].get('display_name')[:100]}...")
                print(f"Bounding box: {data[0].get('boundingbox')}")
            else:
                print("No results")
        else:
            print(f"Error: {response.text[:200]}")
    except Exception as e:
        print(f"Exception: {e}")


def test_opensky():
    print("\nTesting OpenSky API...")
    params = {
        "lamin": 41.0,
        "lamax": 82.0,
        "lomin": 19.0,
        "lomax": 169.0
    }

    try:
        response = requests.get(
            "https://opensky-network.org/api/states/all",
            params=params,
            timeout=30
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            states = data.get("states", [])
            print(f"Found {len(states)} aircraft")
            if states:
                print(f"First aircraft: {states[0][:5]}")
        else:
            print(f"Error: {response.text[:200]}")
    except Exception as e:
        print(f"Exception: {e}")


if __name__ == "__main__":
    test_nominatim()
    test_opensky()