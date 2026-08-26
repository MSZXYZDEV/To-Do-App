import requests

def test_post_task():
    payload = {
        "nameTask": "Test task",
        "descriptionTask": "shortly description test task",
        "statusType": "todo",
        "datetime": "2026-08-09 02:47",
        "priorityType": "hard",
        "typeOfTask": "typePractice",
        "createtime": "2026-08-06 05:47",
        "estimate_time": 7200,
        "difficulty_user": 3
    }
    response = requests.post("http://localhost:5000/api/submit",
                             json=payload
                            )

    assert response.status_code == 201
    data = response.json()
    assert data["status"] == "ok"
    assert data["id"] is not None
    assert "Test task" in data["message"]
