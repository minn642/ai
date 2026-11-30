
from flask import Flask, jsonify
from flask import request

app = Flask(__name__)

# 메인 페이지
@app.route("/f")
def home1():
    return "Hello, Flask Server!"

@app.route("/your name")
def home2():
    return "my name is GyeongMin"

@app.route("/menu")
def getmenu():
    id = request.args.get("id")
    if id =="1":
        item="짜장"
    elif id =="2":
        item="짬뽕"
    elif id =="3":
        item="탕수육"
    elif id =="4":
        item="메뉴없음"
    return f"주문하신 메뉴는 {item}입니다."

# GET 요청
#@app.route("/hello", methods=["GET"])
#def hello():
    return jsonify({
        "message": "Hello World"
    })

# POST 요청
@app.route("/data", methods=["POST"]) # @ <= 데코레이션
def receive_data():
    data = request.get_json()

    return jsonify({
        "status": "success",
        "received": data
    })

# 서버 실행
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )   #서버 만들기(주소, 포트번호 필요)
