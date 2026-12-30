# Listens on port 8080
# Replies to a GET request with a short line of text
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Mortgage platform is running")

server = HTTPServer(("", 8080), Handler)
server.serve_forever()
