from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
from calculator import Calculator

class CalculatorHandler(BaseHTTPRequestHandler):

    #필요로 하는 객체를 미리 생성(전역객체)
    calc = Calculator()

    def do_GET(self):
        #url을 해석하여 계산처리를 위한 객체 생성
        #url을 분석, html파일 전송(파일리더 후 전송)
        #/cal명령(path)은 화면을 띄우는 명령
        if self.path =="/" or self.path =="/cal":
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            with open('cal/index.html', 'rb') as file:
                self.wfile.write(file.read())
        #localhost:8000/calculate?a=10&b=20&op=+
        #localhost:8000/calculate?a=10&b=20&op=%2B
        # let url = "/?a=" + a + "&b=" + b + "&op=" + encodeURIComponent(op);
        elif self.path.startswith("/calculate"):
            # 전달받은 데이터 추출
            query = urlparse(self.path).query
            #print(query)
            data = parse_qs(query)
            #print(data)
            a = float(data["a"][0])
            b = float(data["b"][0])
            op = data["op"][0]
            print(a,b,op)
            #result = a + b
            result = self.calc.calculate(a,b,op)

            senddata=f'{{\"a\":\"{a}\",\"b\":\"{b}\",\"op\":\"{op}\",\"result\":\"{result}\"}}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(senddata.encode("utf-8"))
        #elif self.path.startswith("/fetch"):
        #    self.send_response(200)
         #   self.send_header('Content-type', 'text/html')
          #  self.end_headers()
           # with open('fetchtest.html', 'rb') as file:
            #    self.wfile.write(file.read())

        elif self.path =="/fetch":
                    self.send_response(200)
                    self.send_header('Content-type', 'text/html')
                    self.end_headers()
                    with open('cal/fetch.html', 'rb') as file:
                        self.wfile.write(file.read())

        elif self.path =="/fetch2":
                            self.send_response(200)
                            self.send_header('Content-type', 'text/html')
                            self.end_headers()
                            with open('cal/fetch2.html', 'rb') as file:
                                self.wfile.write(file.read())

        elif self.path =="/mycal":
                                    self.send_response(200)
                                    self.send_header('Content-type', 'text/html')
                                    self.end_headers()
                                    with open('cal/mycal.html', 'rb') as file:
                                        self.wfile.write(file.read())

        elif self.path.startswith("/myintro"):
                    senddata=json.dumps({"name":"홍길동","age":20,"address":"서울시 강남구",
                                         "intro":"function(){return `안녕하세요 저는 ${this.name}입니다. 나이는 ${this.age}살이고, 주소는 ${this.address}입니다.`}"})
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json; charset=utf-8")
                    self.end_headers()
                    self.wfile.write(senddata.encode("utf-8"))
        
        else:
            print("잘못된 요청입니다.")