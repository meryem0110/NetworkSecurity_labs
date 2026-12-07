
import ssl
import hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "0.0.0.0"
PORT = 4433

BASE_DIR = Path(__file__).resolve().parent
CERT_FILE = BASE_DIR / "certs" / "server.crt"
KEY_FILE = BASE_DIR / "certs" / "server.key"


class HTTPSHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def invia_risposta(self, codice, contenuto=b"", tipo="text/plain"):
        self.send_response(codice)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(contenuto)))
        self.send_header("Alt-Svc", 'h3=":4433"')
        self.end_headers()
        self.wfile.write(contenuto)

    def do_GET(self):
        if self.path == "/":
            self.invia_risposta(200)

        elif self.path == "/proto":
            self.invia_risposta(200, b"HTTP/1.1")

        else:
            self.invia_risposta(404)

    def do_POST(self):
        if self.path != "/hash":
            self.invia_risposta(404)
            return

        lunghezza = int(self.headers.get("Content-Length", "0"))
        contenuto = self.rfile.read(lunghezza)

        digest = hashlib.sha256(contenuto).hexdigest()
        self.invia_risposta(200, digest.encode("ascii"))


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

print("Server HTTPS TCP in ascolto sulla porta 4433...")

server.serve_forever()
