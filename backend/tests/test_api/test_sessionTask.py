import requests 

def test_post_sessionStart(test_task):
    id = test_task
    payload = {
        "id": id,
        "start_time": "2026-08-04 21:51:56",
        "statusType": "doing",
    }

    response = requests.post(f"http://localhost:5000/api/taskStartSession/{id}", json=payload)

    assert response.status_code == 201
    data = response.json()

    assert data["success"] is True
    assert data["start_time"] == "2026-08-04 21:51:56"
    assert data["statusType"] == "doing"
    assert data["id"] == id


    