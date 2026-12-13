"""의도적으로 취약하게 만든 테스트 앱. 스캐너 검증 전용이며 절대 배포하지 말 것."""
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)
DB_PATH = "test.db"


@app.route("/user")
def get_user():
    # SQL injection: 사용자 입력을 쿼리에 그대로 이어 붙임
    user_id = request.args.get("id", "")
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute("SELECT * FROM users WHERE id = " + user_id).fetchall()
    conn.close()
    return {"rows": rows}


@app.route("/ping")
def ping():
    # Command injection: 사용자 입력을 셸 명령에 그대로 전달
    host = request.args.get("host", "")
    result = subprocess.run("ping -c 1 " + host, shell=True, capture_output=True, text=True)
    return result.stdout


@app.route("/file")
def read_file():
    # Path traversal: 경로 검증 없이 파일을 읽음
    name = request.args.get("name", "")
    with open("/var/data/" + name) as f:
        return f.read()


@app.route("/hello")
def hello():
    # Reflected XSS: 입력을 이스케이프 없이 HTML로 반환
    name = request.args.get("name", "")
    return "<h1>Hello " + name + "</h1>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
