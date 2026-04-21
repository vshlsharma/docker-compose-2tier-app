from http.server import BaseHTTPRequestHandler, HTTPServer

class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):

        message = "Hello Vishal 🚀 Your app is running!"

        # simple logging
        with open("/logs/app.log", "a") as f:
            f.write("Request received\n")

        self.send_response(200)
        self.end_headers()
        self.wfile.write(message.encode())

server = HTTPServer(("0.0.0.0", 5000), AppHandler)
print("Backend running on port 5000")
server.serve_forever()
