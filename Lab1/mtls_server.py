
import ssl
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# mTLS server configuration
HOST = "0.0.0.0"
PORT = 8444

# Paths to the server certificate, private key and trusted CA
BASE_DIR = Path(__file__).resolve().parent

CERT_FILE = BASE_DIR / "certs" / "server.crt"
KEY_FILE = BASE_DIR / "certs" / "server.key"
CA_FILE = BASE_DIR / "certs" / "ca.crt"


class MTLSHandler(BaseHTTPRequestHandler):

    # Only the whoami endpoint is supported
    def do_GET(self):
        if self.path != "/whoami":
            self.send_error(404)
            return

        # Retrieve the client certificate from the TLS connection
        certificato = self.connection.getpeercert()

        nome = None

        # Extract the Common Name (CN) from the certificate subject
        for attributi in certificato.get("subject", []):
            for chiave, valore in attributi:
                if chiave == "commonName":
                    nome = valore

        # Reject the request if no Common Name was found
        if nome is None:
            self.send_error(403)
            return

        risposta = nome.encode("utf-8")

        # Return the authenticated client's Common Name
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(risposta)))
        self.end_headers()
        self.wfile.write(risposta)

# Create the HTTP server on port 8444
server = ThreadingHTTPServer((HOST, PORT), MTLSHandler)

# Configure TLS for the server
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

context.load_cert_chain(
    certfile=str(CERT_FILE),
    keyfile=str(KEY_FILE)
)

# Load the CA certificate used to verify client certificates
context.load_verify_locations(cafile=str(CA_FILE))

# Require clients to present a valid certificate
context.verify_mode = ssl.CERT_REQUIRED

# Enable TLS on the server socket
server.socket = context.wrap_socket(
    server.socket,
    server_side=True
)

print("Server mTLS in ascolto sulla porta 8444...")

server.serve_forever()
