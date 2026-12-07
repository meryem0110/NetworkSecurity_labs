
import ssl
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "0.0.0.0"
PORT = 8444

BASE_DIR = Path(__file__).resolve().parent

CERT_FILE = BASE_DIR / "certs" / "server.crt"
KEY_FILE = BASE_DIR / "certs" / "server.key"
CA_FILE = BASE_DIR / "certs" / "ca.crt"


class MTLSHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path != "/whoami":
            self.send_error(404)
            return

        certificato = self.connection.getpeercert()

        nome = None

        for attributi in certificato.get("subject", []):
            for chiave, valore in attributi:
                if chiave == "commonName":
                    nome = valore

        if nome is None:
            self.send_error(403)
            return

        risposta = nome.encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(risposta)))
        self.end_headers()
        self.wfile.write(risposta)


server = ThreadingHTTPServer((HOST, PORT), MTLSHandler)

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

context.load_cert_chain(
    certfile=str(CERT_FILE),
    keyfile=str(KEY_FILE)
)

context.load_verify_locations(cafile=str(CA_FILE))

context.verify_mode = ssl.CERT_REQUIRED

server.socket = context.wrap_socket(
    server.socket,
    server_side=True
)

print("Server mTLS in ascolto sulla porta 8444...")

server.serve_forever()
