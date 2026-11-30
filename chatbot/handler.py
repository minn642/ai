from http.server import BaseHTTPRequestHandler
import json
from urllib.parse import urlparse, parse_qs
class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        print("get방식의 함수 호출")
        #/path일때 index.html 파일 로드하기
        if self.path.startswith("/chat"):
                query = urlparse(self.path).query
                data = parse_qs(query)

                qusetion = data["question"][0]
                self.send_response(200)
                self.send_header("Content-Type", "text/plain; charset=utf-8")
                self.end_headers()
                self.wfile.write("get방식의 chat경로를 호출했습니다.".encode("utf-8"))

        elif self.path == "/":
            with open("chatbot/index.html", "rb") as f:
                    html = f.read()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Type", str(len(html)))
            self.end_headers()
            self.wfile.write(html) 

    def do_POST(self):
        print("post방식의 함수 호출")
        """
        if self.path.startswith("/chat"):
            #post방식으로 json형식의 입력 데이터가 올 때 처리하는 코드
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length)
            data = json.loads(body.decode("utf-8"))
            question = data["question"]
            print(question)
            #질문 받은 내용을 이용하여 어떤 결과를 도출
            contents={"변수":"변수는 값을 저장하는 메모리 공간입니다.",
                      "함수":"함수는 명령어의 축소판입니다.",
                      "조건문":"조건문은 조건에 맞으면 코드가 실행됩니다.",
                      "반복문":"반복문은 같은 내용을 여러번 출력합니다."
                      }
            
            for title, content in contents.items():
                if title in question:
                      answer=content
                      break
                else:
                    answer="해당값을 찾을 수 없습니다."
            #도출된 결과를 write함수로 웹브라우저에 전달
            self.send_response(200)
            self.send_header("Content-Type", "text/pain; charset=utf-8")
            self.end_headers()
            #self.wfile.write("post방식의 chat경로를 호출했습니다.".encode("utf-8"))
            self.wfile.write(answer.encode("utf-8"))
            """
        if self.path.startswith("/chat"):
            query = urlparse(self.path).query
            data = parse_qs(query)
        else:
            answer="해당값을 찾을 수 없습니다."
            
            qusetion = data["question"][0]
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            data=json.dump({"question":qusetion, "answer":answer})
            self.wfile.write(data.encode("utf-8"))