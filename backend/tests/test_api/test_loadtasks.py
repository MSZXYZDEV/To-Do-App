import requests

def test_get_task():
    response = requests.get("http://localhost:5000/api/tasks")

    assert response.status_code == 200

    data = response.json()
    # assert data["id"]
    # assert "todo" in data["status"]
    # assert "Zadanie" in data
    assert data