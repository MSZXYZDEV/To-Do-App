import requests

def test_delete_task(test_task):
    id = test_task

    response = requests.delete(f"http://localhost:5000/api/delete/{id}")

    assert response.status_code == 200
    data = response.json()

    assert data["status"] == "ok"
    assert data["message"] == "Task został usunięty"
    assert data["id"] == id
