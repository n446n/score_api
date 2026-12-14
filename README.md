# Score API

テストの点数をSQLテーブルに保存し、科目毎・人毎に合計と平均を計算するAPIです。
FastAPI と SQLite で作っています。

## 作った理由

いろいろなツールを実務へ向け、学習も兼ねて作成しています。

今回は、pytest でのテストの書き方を学ぶために作りました。

## 使っている技術

- Python 3
- FastAPI
- SQLite（標準ライブラリの `sqlite3`）
- Pydantic（リクエストの形の定義）
- pytest（テスト）

## エンドポイント一覧

| メソッド | URL | 内容 |
|---|---|---|
| POST | `/scores` | 1件追加 |
| GET | `/scores` | 一覧を取得 |
| GET | `/scores/average` | 科目ごとの平均点 |
| GET | `/scores/total` | 科目ごとの合計点 |
| GET | `/scores/name/average` | 人ごとの平均点 |
| GET | `/scores/name/total` | 人ごとの合計点 |

## 動かし方

### 1. インストール

```bash
pip install -r requirements.txt
```

### 2. 起動

```bash
python -m uvicorn score_api:app --reload
```

ブラウザで `http://127.0.0.1:8000/docs` を開くと、すべての機能を画面から試せます。初回起動時に score.db が自動で作られ、ダミーのデータ25件が登録されます。

### 3. テスト

```bash
python -m pytest
```

## 工夫した点

- pytest実行時にDBに書き込まないように、テスト用のDBを一時的に作成する形にしました
- DBが空の場合のみサンプルデータが入る形にしました

## 今後やりたいこと

- データの更新、削除や絞り込み機能を追加する