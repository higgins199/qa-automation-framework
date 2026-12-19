import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_get_all_bookings():
    response = requests.get(BASE_URL + "/booking", timeout=30)
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_missing_booking():
    response = requests.get(BASE_URL + "/booking/999999999", timeout=30)
    assert response.status_code == 404


def test_wrong_address_returns_404():
    response = requests.get(BASE_URL + "/lol", timeout=30)
    assert response.status_code == 404


def new_booking_data(firstname):
    return {
        "firstname": firstname,
        "lastname": "Tester",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-01", "checkout": "2027-01-05"},
        "additionalneeds": "Breakfast",
    }


def test_create_and_read_booking():
    created = requests.post(
        BASE_URL + "/booking",
        json=new_booking_data("Ibrahim"),
        headers={"Accept": "application/json"},
        timeout=30,
    )
    assert created.status_code == 200
    booking_id = created.json()["bookingid"]

    fetched = requests.get(BASE_URL + "/booking/" + str(booking_id), timeout=30)
    assert fetched.status_code == 200
    assert fetched.json()["firstname"] == "Ibrahim"


def test_delete_booking_without_login_is_refused():
    created = requests.post(
        BASE_URL + "/booking",
        json=new_booking_data("Ade"),
        headers={"Accept": "application/json"},
        timeout=30,
    )
    booking_id = created.json()["bookingid"]

    response = requests.delete(BASE_URL + "/booking/" + str(booking_id), timeout=30)
    assert response.status_code == 403

def test_get_booking_with_id_zero():
    response = requests.get(BASE_URL + "/booking/0", timeout=30)
    assert response.status_code == 404