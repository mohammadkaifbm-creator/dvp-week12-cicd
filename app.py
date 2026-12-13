from http.server import BaseHTTPRequestHandler, HTTPServer

def get_message():
    return "Hello from DVP Week 12 CI/CD Pipeline!"

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(get_message().encode("utf-8"))

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5000), SimpleHandler)
    print("Server running on port 5000...")
    server.serve_forever()
