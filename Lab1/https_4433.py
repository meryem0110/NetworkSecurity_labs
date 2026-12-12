
import ssl
import hashlib
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# HTTPS server configuration
HOST = "0.0.0.0"
PORT = 4433

# Locate the server certificate and private key
BASE_DIR = Path(__file__).resolve().parent
CERT_FILE = BASE_DIR / "certs" / "server.crt"
KEY_FILE = BASE_DIR / "certs" / "server.key"


class HTTPSHandler(BaseHTTPRequestHandler):
    # Use HTTP/1.1 for the TCP-based serve
    protocol_version = "HTTP/1.1"

    def invia_risposta(self, codice, contenuto=b"", tipo="text/plain"):
        # Send a response with the required HTTP headers
        self.send_response(codice)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(contenuto)))
        # Advertise HTTP/3 availability on UDP port 4433
        self.send_header("Alt-Svc", 'h3=":4433"')
        self.end_headers()
        self.wfile.write(contenuto)

    def do_GET(self):
        if self.path == "/":
            # Return an empty successful response
            self.invia_risposta(200)

        elif self.path == "/proto":
            # Identify the protocol used by this server
            self.invia_risposta(200, b"HTTP/1.1")

        else:
            self.invia_risposta(404)

    def do_POST(self):
        if self.path != "/hash":
            self.invia_risposta(404)
            return
        # Read the request body according to Content-Length
        lunghezza = int(self.headers.get("Content-Length", "0"))
        contenuto = self.rfile.read(lunghezza)

        # Calculate the SHA-256 digest of the received data
        digest = hashlib.sha256(contenuto).hexdigest()
        self.invia_risposta(200, digest.encode("ascii"))

# Create the multithreaded HTTPS server
server = ThreadingHTTPServer((HOST, PORT), HTTPSHandler)

# Configure TLS using the server certificate and private key
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(
    certfile=str(CERT_FILE),
    keyfile=str(KEY_FILE)
)

# Enable TLS for incoming TCP connections
server.socket = context.wrap_socket(
    server.socket,
    server_side=True
)

print("Server HTTPS TCP in ascolto sulla porta 4433...")

server.serve_forever()
