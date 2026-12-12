
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Shared token received through the onion service
ultimo_token = ""

# Protect the shared token from concurrent access
token_lock = threading.Lock()


class OnionHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        # The root endpoint confirms that the onion site is available
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self.end_headers()
        else:
            self.send_error(404)

    def do_POST(self):
        global ultimo_token

        # Accept tokens only through the /claim endpoint
        if self.path != "/claim":
            self.send_error(404)
            return

            # Read the request body and validate its length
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

        # Store the most recently received token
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

        # Read the token stored by the onion server
        with token_lock:
            token = ultimo_token

        risposta = token.encode("utf-8")

        # Return the token as plain text
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(risposta)))
        self.end_headers()
        self.wfile.write(risposta)

    # Local server receiving requests forwarded by Tor
def avvia_server_onion():
    server = ThreadingHTTPServer(
        ("127.0.0.1", 8091),
        OnionHandler
    )

    print("Server Onion locale attivo sulla porta 8091...")
    server.serve_forever()


# Run the onion backend in a separate thread
thread = threading.Thread(
    target=avvia_server_onion,
    daemon=True
)
thread.start()

# Start the HTTP server accessible through WireGuard
server_vpn = ThreadingHTTPServer(
    ("0.0.0.0", 8090),
    VPNHandler
)

print("Server VPN attivo sulla porta 8090...")
server_vpn.serve_forever()
