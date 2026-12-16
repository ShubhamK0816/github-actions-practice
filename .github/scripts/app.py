from http.server import HTTPServer, BaseHTTPRequestHandler
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Hello from Docker built by GitHub Actions!")

if __name__ == "__main__":
    print("Server running on port 8080...")
    HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()