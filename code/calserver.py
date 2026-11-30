from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json

# -------------------------
# 계산 함수
# -------------------------

def calculate(a, b, op):

    if op == "+":
        return a + b

    elif op == "-":
        return a - b

    elif op == "*":
        return a * b

    elif op == "/":
        if b == 0:
            return "0으로 나눌 수 없습니다."
        return a / b

    else:
        return "잘못된 연산자입니다."

# -------------------------
# 웹 요청 처리
# -------------------------

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):

        # 메인 페이지
        if self.path == "/":

            with open("code/index.html", "rb") as f:
                html = f.read()

            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()

            self.wfile.write(html)

        # 계산 요청
        elif self.path.startswith("/calculate"):

            # 전달받은 데이터 추출
            query = urlparse(self.path).query
            data = parse_qs(query)

            a = float(data["a"][0])
            b = float(data["b"][0])
            op = data["op"][0]

            # 계산 함수 호출
            result = calculate(a, b, op)

            # JSON으로 변환
            response = json.dumps(
                {"result": result},
                ensure_ascii=False
            )

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()

            self.wfile.write(response.encode("utf-8"))

# -------------------------
# 서버 실행
# -------------------------

host = "0.0.0.0"
port = 8000

server = HTTPServer((host, port), MyHandler)

print("계산기 서버 실행")
print("http://127.0.0.1:8000")

server.serve_forever()