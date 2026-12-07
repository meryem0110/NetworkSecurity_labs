
import ssl
import json
import secrets
import threading
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "0.0.0.0"
PORT = 8443

BASE_DIR = Path(__file__).resolve().parent
CERT_FILE = BASE_DIR / "certs" / "server.crt"
KEY_FILE = BASE_DIR / "certs" / "server.key"

sessions = {}
sessions_lock = threading.Lock()

class HTTPSHandler(BaseHTTPRequestHandler):


    def send_json(self, status, data, cookie=None):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))

        if cookie is not None:
            self.send_header("Set-Cookie", cookie)

        self.end_headers()
        self.wfile.write(body)


    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self.end_headers()

        elif self.path == "/me":
            cookie_header = self.headers.get("Cookie", "")
            cookies = SimpleCookie()

            try:
                cookies.load(cookie_header)
                token = cookies["session"].value if "session" in cookies else None
            except Exception:
                token = None

            with sessions_lock:
                user = sessions.get(token)

            if user is None:
                self.send_json(401, {"error": "Unauthorized"})
                return

            self.send_json(200, {"user": user})

        else:
            self.send_error(404)


    def do_POST(self):
        if self.path != "/login":
            self.send_error(404)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            data = json.loads(self.rfile.read(length))

            if not isinstance(data, dict):
                raise ValueError()

            user = data.get("user")
            password = data.get("password")

            if not isinstance(user, str):
                raise ValueError()

        except (ValueError, UnicodeDecodeError):
            self.send_json(400, {"error": "Invalid JSON"})
            return

        if password != "netsec":
            self.send_json(401, {"error": "Unauthorized"})
            return

        token = secrets.token_urlsafe(32)

        with sessions_lock:
            sessions[token] = user

        cookie = f"session={token}; Secure; HttpOnly; Path=/"
        self.send_json(200, {"user": user}, cookie=cookie)


server = ThreadingHTTPServer((HOST, PORT), HTTPSHandler)

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(
    certfile=str(CERT_FILE),
    keyfile=str(KEY_FILE)
)

server.socket = context.wrap_socket(
    server.socket,
    server_side=True
)

print("Server HTTPS in ascolto sulla porta 8443...")

server.serve_forever()
