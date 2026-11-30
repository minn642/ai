#import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        content = "<html><head></head><body><h1>Hello, World!</h1></body></html>"
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.send_header('Content-length', str(len(content)))
        self.end_headers()
        #self.wfile.write(b'Hello, World!')
        self.wfile.write(content.encode('utf-8'))

HttpServer = HTTPServer(("0.0.0.0", 8080), MyHandler)

HttpServer.serve_forever()
