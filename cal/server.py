from http.server import HTTPServer
from handler import CalculatorHandler

HTTPServer(('0.0.0.0', 8000), CalculatorHandler).serve_forever()
