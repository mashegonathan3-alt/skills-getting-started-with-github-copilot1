from fastapi.testclient import TestClient

from src.app import activities, app


client = TestClient(app)


def test_signup_rejects_duplicate_registration():
    email = "michael@mergington.edu"
    participants_before = activities["Chess Club"]["participants"].copy()

    response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )

    assert response.status_code == 400
    assert response.json() == {"detail": "Student is already signed up"}
    assert activities["Chess Club"]["participants"] == participants_before


def test_unregister_removes_student_from_activity():
    email = "test-unregister@mergington.edu"
    signup_response = client.post(
        "/activities/Chess%20Club/signup",
        params={"email": email},
    )
    assert signup_response.status_code == 200

    response = client.delete(
        "/activities/Chess%20Club/participants",
        params={"email": email},
    )

    assert response.status_code == 200
    assert response.json() == {"message": f"Unregistered {email} from Chess Club"}
    assert email not in activities["Chess Club"]["participants"]


def test_unregister_returns_404_for_unregistered_student():
    response = client.delete(
        "/activities/Chess%20Club/participants",
        params={"email": "not-registered@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Student is not signed up for this activity"
    }
