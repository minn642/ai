from http.server import BaseHTTPRequestHandler
import json
from urllib.parse import urlparse, parse_qs
class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path.startswith("/chat"):
            query = urlparse(self.path).query
            data = parse_qs(query)
        
            qusetion = data["question"][0]
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
        elif self.path == "/":
                    with open("test/index.html", "rb") as f:
                            html = f.read()
                    self.send_response(200)
                    self.send_header("Content-Type", "text/html; charset=utf-8")
                    self.send_header("Content-Type", str(len(html)))
                    self.end_headers()
                    self.wfile.write(html) 
    
        
    def do_POST(self):
        if self.path.startswith("/"):
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length)
            data = json.loads(body.decode("utf-8"))
            question = data["question"]
            print(question)
            contents = {
                        "변수": """
                    변수는 데이터를 저장하는 공간입니다.

                    a = 10
                    b = 20
                    result = a + b

                    print(result)

                    a와 b에 각각 10과 20을 저장하고,
                    두 값을 더한 결과를 출력합니다.
                    """,

                        "조건문": """
                    조건문은 특정 조건에 따라 프로그램의 실행 흐름을 변경합니다.

                    if a > b:
                        print("a가 큽니다.")
                    else:
                        print("b가 크거나 같습니다.")
                    """,

                        "반복문": """
                    반복문은 동일한 작업을 여러 번 실행할 때 사용합니다.

                    for i in range(5):
                        print(i)

                    0부터 4까지 총 5번 반복합니다.
                    """,

                        "함수": """
                    함수는 반복적으로 사용하는 코드를 하나의 이름으로 묶은 것입니다.

                    def add(a, b):
                        return a + b

                    result = add(10, 20)
                    print(result)
                    """
                              }
                    
            #for title, content in contents.items():
            if self.path.startswith("/chat"):
            #전달된 입력값 받기
                length = int(self.headers.get("Content-Length", 0))
                body = self.rfile.read(length)
                data = json.loads(body.decode("utf-8"))
                question = data["question"]
                print(question)
            
            #질문 받은 내용을 이용하여 어떤 결과를 도출
            contents = {
                        "변수": """
                    변수는 데이터를 저장하는 공간입니다.

                    a = 10
                    b = 20
                    result = a + b

                    print(result)

                    a와 b에 각각 10과 20을 저장하고,
                    두 값을 더한 결과를 출력합니다.
                    """,

                        "조건문": """
                    조건문은 특정 조건에 따라 프로그램의 실행 흐름을 변경합니다.

                    if a > b:
                        print("a가 큽니다.")
                    else:
                        print("b가 크거나 같습니다.")
                    """,

                        "반복문": """
                    반복문은 동일한 작업을 여러 번 실행할 때 사용합니다.

                    for i in range(5):
                        print(i)

                    0부터 4까지 총 5번 반복합니다.
                    """,

                        "함수": """
                    함수는 반복적으로 사용하는 코드를 하나의 이름으로 묶은 것입니다.

                    def add(a, b):
                        return a + b

                    result = add(10, 20)
                    print(result)
                    """
                    }
            for title, content in contents.items():
                if title in question:
                    answer=content
                    break
                else:
                    answer="해당값을 찾을 수 없습니다."   

            #도출된 결과를 write함수로 웹브라우저에 전달함
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            data=json.dumps({"question":question, "answer":answer})
            print(data)
            self.wfile.write(data.encode("utf-8")) 