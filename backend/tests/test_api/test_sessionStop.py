import requests 

def test_post_sessionStop(test_started_task):
    id = test_started_task
    pause_count = 1
    payload = {
        "id": id,
        "end_time": "2026-08-04 21:51:56",
        "statusType": "doing",
    } 
    response = requests.post(f"http://localhost:5000/api/taskStopSession/{id}", json=payload)

    assert response.status_code == 201
    data = response.json()
    
    assert data["success"] is True
    assert data["statusType"] == "doing"
    assert data["id"] == id
    assert data["end_time"] == "2026-08-04 21:51:56"
    assert data["pause_count"] >= pause_count