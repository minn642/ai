#import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        #파일로 불러오는 코드 작성(함수에 직접 입력 -> 변수 입력 -> 파일 불러오기)
        with open("code/my.html","r", encoding="utf-8") as f:
            content = f.read()
            #print(content)

        content_bytes = content.encode('utf-8')
        
        #content = "<html><head></head><body><h1>Hello, World!</h1></body></html>"
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.send_header('Content-length', str(len(content_bytes)))
        self.end_headers()
        #self.wfile.write(b'Hello, World!')
        self.wfile.write(content_bytes)

HttpServer = HTTPServer(("0.0.0.0", 8080), MyHandler)

HttpServer.serve_forever()
