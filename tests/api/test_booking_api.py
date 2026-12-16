import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_get_all_bookings():
    response = requests.get(BASE_URL + "/booking", timeout=30)
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_missing_booking():
    response = requests.get(BASE_URL + "/booking/999999999", timeout=30)
    assert response.status_code == 404