
import asyncio
import hashlib
from pathlib import Path

from aioquic.asyncio import serve, QuicConnectionProtocol
from aioquic.h3.connection import H3Connection, H3_ALPN
from aioquic.h3.events import HeadersReceived, DataReceived
from aioquic.quic.configuration import QuicConfiguration
from aioquic.quic.events import ProtocolNegotiated

HOST = "0.0.0.0"
PORT = 4433

BASE_DIR = Path(__file__).resolve().parent
CERT_FILE = BASE_DIR / "certs" / "server.crt"
KEY_FILE = BASE_DIR / "certs" / "server.key"

class HTTP3Protocol(QuicConnectionProtocol):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.http = None
        self.requests = {}

    def quic_event_received(self, event):

        if isinstance(event, ProtocolNegotiated):
            if event.alpn_protocol == "h3":
                self.http = H3Connection(self._quic)

        if self.http is None:
            return

        for http_event in self.http.handle_event(event):

            stream_id = http_event.stream_id

            if isinstance(http_event, HeadersReceived):
                headers = dict(http_event.headers)

                method = headers.get(b":method", b"").decode()
                path = headers.get(b":path", b"").decode()

                self.requests[stream_id] = {
                    "method": method,
                    "path": path,
                    "body": bytearray()
                }

            elif isinstance(http_event, DataReceived):
                if stream_id in self.requests:
                    self.requests[stream_id]["body"].extend(
                        http_event.data
                    )

            if (
                isinstance(http_event, (HeadersReceived, DataReceived))
                and http_event.stream_ended
                and stream_id in self.requests
            ):
                self.handle_request(stream_id)

    def handle_request(self, stream_id):

        request = self.requests.pop(stream_id)

        method = request["method"]
        path = request["path"]
        body = bytes(request["body"])

        if method == "GET" and path == "/":
            status = 200
            response = b""

        elif method == "GET" and path == "/proto":
            status = 200
            response = b"HTTP/3"

        elif method == "POST" and path == "/hash":
            status = 200
            response = hashlib.sha256(body).hexdigest().encode()

        else:
            status = 404
            response = b"Not Found"

        self.http.send_headers(
            stream_id=stream_id,
            headers=[
                (b":status", str(status).encode()),
                (b"content-type", b"text/plain"),
                (b"content-length", str(len(response)).encode())
            ]
        )

        self.http.send_data(
            stream_id=stream_id,
            data=response,
            end_stream=True
        )

        self.transmit()

        print(f"HTTP/3 {method} {path} -> {status}", flush=True)

async def main():

    configuration = QuicConfiguration(
        is_client=False,
        alpn_protocols=H3_ALPN
    )

    configuration.load_cert_chain(
        certfile=str(CERT_FILE),
        keyfile=str(KEY_FILE)
    )

    server = await serve(
        HOST,
        PORT,
        configuration=configuration,
        create_protocol=HTTP3Protocol
    )

    print("Server HTTP/3 QUIC attivo sulla porta UDP 4433...")

    try:
        await asyncio.Event().wait()
    finally:
        server.close()

if __name__ == "__main__":
    asyncio.run(main())