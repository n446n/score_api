from pydantic import BaseModel
from fastapi import FastAPI
import sqlite3

app = FastAPI()

DB_FILE = "score.db"

sample_scores = [
    {"name": "佐藤", "subject": "国語", "score": 30},
    {"name": "佐藤", "subject": "数学", "score": 60},
    {"name": "佐藤", "subject": "英語", "score": 75},
    {"name": "佐藤", "subject": "理科", "score": 55},
    {"name": "佐藤", "subject": "社会", "score": 80},
    {"name": "山田", "subject": "国語", "score": 70},
    {"name": "山田", "subject": "数学", "score": 85},
    {"name": "山田", "subject": "英語", "score": 65},
    {"name": "山田", "subject": "理科", "score": 90},
    {"name": "山田", "subject": "社会", "score": 72},
    {"name": "鈴木", "subject": "国語", "score": 88},
    {"name": "鈴木", "subject": "数学", "score": 45},
    {"name": "鈴木", "subject": "英語", "score": 92},
    {"name": "鈴木", "subject": "理科", "score": 60},
    {"name": "鈴木", "subject": "社会", "score": 77},
    {"name": "高橋", "subject": "国語", "score": 66},
    {"name": "高橋", "subject": "数学", "score": 78},
    {"name": "高橋", "subject": "英語", "score": 54},
    {"name": "高橋", "subject": "理科", "score": 83},
    {"name": "高橋", "subject": "社会", "score": 69},
    {"name": "中村", "subject": "国語", "score": 91},
    {"name": "中村", "subject": "数学", "score": 52},
    {"name": "中村", "subject": "英語", "score": 73},
    {"name": "中村", "subject": "理科", "score": 48},
    {"name": "中村", "subject": "社会", "score": 86},
]

def create_db():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("CREATE TABLE IF NOT EXISTS scores (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, subject TEXT, score INTEGER)")
    conn.commit()
    conn.close()

create_db()

conn = sqlite3.connect(DB_FILE)
row = conn.execute("SELECT id FROM scores LIMIT 1").fetchone()
if row is None:
    for r in sample_scores:
        conn.execute("INSERT INTO scores (name, subject, score) VALUES (?, ?, ?)", (r["name"], r["subject"], r["score"]))
    conn.commit()
conn.close()

class ScoreIn(BaseModel):
    name: str
    subject: str
    score: int

@app.post("/scores")                   #追加
def add(add_score: ScoreIn):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.execute("INSERT INTO scores (name, subject, score) VALUES(?, ?, ?)", (add_score.name, add_score.subject, add_score.score))
    conn.commit()
    add_id = cur.lastrowid
    conn.close()
    return {"id": add_id, "name": add_score.name,"subject": add_score.subject, "score": add_score.score}

@app.get("/scores")                   #一覧
def get_scores():
    conn = sqlite3.connect(DB_FILE)
    rows = conn.execute("SELECT id, name, subject, score FROM scores").fetchall()
    conn.close()
    result = []
    for row in rows:
        result.append({"id": row[0], "name": row[1], "subject": row[2], "score": row[3]})
    return {"scores": result}

@app.get("/scores/average")                   #科目平均
def get_subject_avg():
    conn = sqlite3.connect(DB_FILE)
    average = conn.execute("SELECT subject, AVG(score) FROM scores GROUP BY subject").fetchall()
    conn.close()
    result = []
    for row in average:
        result.append({"subject": row[0], "average": row[1]})
    return {"scores": result}

@app.get("/scores/total")                   #科目合計
def get_subject_total():
    conn = sqlite3.connect(DB_FILE)
    total = conn.execute("SELECT subject, SUM(score) FROM scores GROUP BY subject").fetchall()
    conn.close()
    result = []
    for row in total:
        result.append({"subject": row[0], "total": row[1]})
    return {"scores": result}

@app.get("/scores/name/average")             #人平均
def get_name_average():
    conn = sqlite3.connect(DB_FILE)
    average = conn.execute("SELECT name, AVG(score) FROM scores GROUP BY name").fetchall()
    conn.close()
    result = []
    for row in average:
        result.append({"name": row[0], "average": row[1]})
    return {"scores": result}

@app.get("/scores/name/total")                   #人合計
def get_name_total():
    conn = sqlite3.connect(DB_FILE)
    total = conn.execute("SELECT name, SUM(score) FROM scores GROUP BY name").fetchall()
    conn.close()
    result = []
    for row in total:
        result.append({"name": row[0], "total": row[1]})
    return {"scores": result}