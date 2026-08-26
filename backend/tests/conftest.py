import pytest
import requests

@pytest.fixture
def test_task():
    payload = {
        "nameTask": "TEST TASK",
        "descriptionTask": "Task created for tests",
        "statusType": "todo",
        "datetime": "2026-08-09 02:47",
        "priorityType": "hard",
        "typeOfTask": "typePractice",
        "createtime": "2026-08-06 05:47",
        "estimate_time": 7200,
        "difficulty_user": 3
    }

    response = requests.post("http://localhost:5000/api/submit", json=payload)
    assert response.status_code == 201

    task_id = response.json()["id"]

    yield task_id

    requests.delete(f"http://localhost:5000/api/delete/{task_id}")

@pytest.fixture
def test_started_task(test_task):
    payload = {
        "start_time": "2026-08-04 21:51:56", 
        "statusType": "doing"
    }

    response = requests.post(f"http://localhost:5000/api/taskStartSession/{test_task}", json=payload)

    assert response.status_code == 201

    yield test_task