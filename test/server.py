from http.server import ThreadingHTTPServer
from handler import Handler
Server = ThreadingHTTPServer(("0.0.0.0", 9000), Handler)
Server.serve_forever()