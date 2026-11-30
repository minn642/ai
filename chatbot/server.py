#from http.server import HTTPServer
#from handler import CalculatorHandler


from http.server import HTTPServer
from handler import Handler
Server = HTTPServer(("0.0.0.0", 8000), Handler)
Server.serve_forever()

#메소드 테스트
#curl -X GET http://localhost:8000
#curl -X POST http://localhost:8000
#관련프로그램 : postman, 썬더