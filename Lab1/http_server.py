
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from urllib.parse import urlparse, parse_qs
import threading

# Network configuration
HOST = "0.0.0.0"
PORT = 8080

notes = {}
next_id = 1
notes_lock = threading.Lock()


class HTTPHandler(BaseHTTPRequestHandler):


    def do_GET(self):
        url = urlparse(self.path)

        if url.path == "/":
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self.end_headers()

        elif url.path == "/echo":
            parametri = parse_qs(url.query, keep_blank_values=True)
            messaggio = parametri.get("msg", [""])[0]

            risposta = json.dumps({"msg": messaggio}).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(risposta)))
            self.end_headers()
            self.wfile.write(risposta)
        elif url.path.startswith("/notes/"):
            id_testo = url.path[len("/notes/"):]

            if not id_testo.isdecimal():
                self.send_error(404)
                return

            identificativo = int(id_testo)

            with notes_lock:
                testo = notes.get(identificativo)

            if testo is None:
                self.send_error(404)
                return

            risposta = json.dumps({
                "id": identificativo,
                "text": testo
            }).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(risposta)))
            self.end_headers()
            self.wfile.write(risposta)


        else:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()



    def do_POST(self):
        global next_id

        if self.path != "/notes":
            self.send_error(404)
            return

        content_type = self.headers.get("Content-Type", "")

        if content_type.split(";")[0].strip().lower() != "application/json":
            self.send_error(415)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(length)
            dati = json.loads(body)

            if not isinstance(dati, dict):
                raise ValueError("Il JSON deve essere un oggetto")

            testo = dati.get("text")

            if not isinstance(testo, str):
                raise ValueError("Il campo text deve essere una stringa")

        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            self.send_error(400)
            return

        with notes_lock:
            identificativo = next_id
            next_id += 1
            notes[identificativo] = testo

        risposta = json.dumps({"id": identificativo}).encode("utf-8")

        self.send_response(201)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(risposta)))
        self.end_headers()
        self.wfile.write(risposta)


    def do_DELETE(self):
        url = urlparse(self.path)

        if not url.path.startswith("/notes/"):
            self.send_error(404)
            return

        id_testo = url.path[len("/notes/"):]

        if not id_testo.isdecimal():
            self.send_error(404)
            return

        identificativo = int(id_testo)

        with notes_lock:
            if identificativo not in notes:
                self.send_error(404)
                return

            del notes[identificativo]

        self.send_response(204)
        self.send_header("Content-Length", "0")
        self.end_headers()



    def do_PUT(self):
        url = urlparse(self.path)

        if url.path == "/notes" or url.path.startswith("/notes/"):
            self.send_response(405)
            self.send_header("Allow", "GET, POST, DELETE")
            self.send_header("Content-Length", "0")
            self.end_headers()
        else:
            self.send_error(404)




server = ThreadingHTTPServer((HOST, PORT), HTTPHandler)

print("Server HTTP in ascolto sulla porta 8080...")

server.serve_forever()
