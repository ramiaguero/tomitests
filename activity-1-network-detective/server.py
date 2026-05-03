from http.server import HTTPServer, BaseHTTPRequestHandler

class DetectiveHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.send_header('X-Clue', 'Try accessing the /secret path')
            self.end_headers()
            self.wfile.write(b"<h1>Welcome, Network Detective!</h1><p>You successfully connected to the server.</p>")
        elif self.path == '/secret':
            if self.headers.get('X-Secret-Code') == 'open-sesame':
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(b'{"message": "Congratulations! You mastered HTTP headers and DNS resolution!"}')
            else:
                self.send_response(403)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b"Forbidden: You need the right HTTP header (X-Secret-Code) to access this.")
        else:
            self.send_response(404)
            self.send_header('Content-type', 'text/plain')
            self.end_headers()
            self.wfile.write(b"404 Not Found - Nothing to see here.")

if __name__ == '__main__':
    # Listen on all interfaces, port 8080
    server_address = ('0.0.0.0', 8080)
    httpd = HTTPServer(server_address, DetectiveHandler)
    print("Server running on port 8080. Start your investigation!")
    httpd.serve_forever()
