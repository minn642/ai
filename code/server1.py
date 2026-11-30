import socket
from http.server import SimpleHTTPRequestHandler, HTTPServer
hostname= socket.gethostname()
print("호스트 이름",hostname)

ip=socket.gethostbyname(socket.gethostname())
print("IP 주소",ip)

HttpServer = HTTPServer((ip, 8080), SimpleHTTPRequestHandler)

HttpServer.serve_forever()
