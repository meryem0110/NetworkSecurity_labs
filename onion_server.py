
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ultimo_token = ""
token_lock = threading.Lock()


class OnionHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self.end_headers()
        else:
            self.send_error(404)

    def do_POST(self):
        global ultimo_token

        if self.path != "/claim":
            self.send_error(404)
            return

        try:
            lunghezza = int(self.headers.get("Content-Length", "0"))

            if lunghezza < 0 or lunghezza > 1048576:
                self.send_error(400)
                return

            dati = self.rfile.read(lunghezza)
            token = dati.decode("utf-8")

        except (ValueError, UnicodeDecodeError):
            self.send_error(400)
            return

        with token_lock:
            ultimo_token = token

        self.send_response(200)
        self.send_header("Content-Length", "0")
        self.end_headers()


class VPNHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path != "/claim":
            self.send_error(404)
            return

        with token_lock:
            token = ultimo_token

        risposta = token.encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(risposta)))
        self.end_headers()
        self.wfile.write(risposta)


def avvia_server_onion():
    server = ThreadingHTTPServer(
        ("127.0.0.1", 8091),
        OnionHandler
    )

    print("Server Onion locale attivo sulla porta 8091...")
    server.serve_forever()


thread = threading.Thread(
    target=avvia_server_onion,
    daemon=True
)
thread.start()

server_vpn = ThreadingHTTPServer(
    ("0.0.0.0", 8090),
    VPNHandler
)

print("Server VPN attivo sulla porta 8090...")
server_vpn.serve_forever()
