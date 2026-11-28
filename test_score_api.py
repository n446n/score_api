from fastapi.testclient import TestClient
import pytest
import score_api

@pytest.fixture
def temp_client(tmp_path, monkeypatch):
    monkeypatch.setattr(score_api, "DB_FILE", str(tmp_path / "test.db"))
    score_api.create_db()
    return TestClient(score_api.app)

def test_add_score(temp_client):                    #追加テスト
    response = temp_client.post("/scores", json={"name": "テスト", "subject": "国語", "score": 50})
    data = response.json()
    assert response.status_code == 200
    assert data["name"] == "テスト"
    assert data["id"] == 1

def test_get_scores(temp_client):                   #一覧テスト
    temp_client.post("/scores", json={"name": "テスト", "subject": "国語", "score": 50})
    response = temp_client.get("/scores")
    data = response.json()
    assert response.status_code == 200
    assert len(data["scores"]) == 1

def test_get_subject_avg(temp_client):               #科目平均テスト
    temp_client.post("/scores", json={"name": "テスト1", "subject": "国語", "score": 40})
    temp_client.post("/scores", json={"name": "テスト2", "subject": "国語", "score": 60})
    temp_client.post("/scores", json={"name": "テスト1", "subject": "数学", "score": 60})
    temp_client.post("/scores", json={"name": "テスト2", "subject": "数学", "score": 80})
    response = temp_client.get("/scores/average")
    data = response.json()
    assert len(data["scores"]) == 2
    for i in data["scores"]:
        if i["subject"] == "国語":
            assert i["average"] == 50.0
        elif i["subject"] == "数学":
            assert i["average"] == 70.0

def test_subject_total(temp_client):                 #科目合計テスト
    temp_client.post("/scores", json={"name": "テスト1", "subject": "国語", "score": 40})
    temp_client.post("/scores", json={"name": "テスト2", "subject": "国語", "score": 60})
    temp_client.post("/scores", json={"name": "テスト1", "subject": "数学", "score": 60})
    temp_client.post("/scores", json={"name": "テスト2", "subject": "数学", "score": 80})
    response = temp_client.get("/scores/total")
    data = response.json()
    assert len(data["scores"]) == 2
    for i in data["scores"]:
        if i["subject"] == "国語":
            assert i["total"] == 100.0
        elif i["subject"] == "数学":
            assert i["total"] == 140.0

def test_get_name_avg(temp_client):                  #人平均テスト
    temp_client.post("/scores", json={"name": "テスト1", "subject": "国語", "score": 40})
    temp_client.post("/scores", json={"name": "テスト2", "subject": "国語", "score": 60})
    temp_client.post("/scores", json={"name": "テスト1", "subject": "数学", "score": 60})
    temp_client.post("/scores", json={"name": "テスト2", "subject": "数学", "score": 80})
    response = temp_client.get("/scores/name/average")
    data = response.json()
    assert len(data["scores"]) == 2
    for i in data["scores"]:
        if i["name"] == "テスト1":
            assert i["average"] == 50.0
        elif i["name"] == "テスト2":
            assert i["average"] == 70.0

def test_name_total(temp_client):                     #人合計テスト
    temp_client.post("/scores", json={"name": "テスト1", "subject": "国語", "score": 40})
    temp_client.post("/scores", json={"name": "テスト2", "subject": "国語", "score": 60})
    temp_client.post("/scores", json={"name": "テスト1", "subject": "数学", "score": 60})
    temp_client.post("/scores", json={"name": "テスト2", "subject": "数学", "score": 80})
    response = temp_client.get("/scores/name/total")
    data = response.json()
    assert len(data["scores"]) == 2
    for i in data["scores"]:
        if i["name"] == "テスト1":
            assert i["total"] == 100.0
        elif i["name"] == "テスト2":
            assert i["total"] == 140.0
