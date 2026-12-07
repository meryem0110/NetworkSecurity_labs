import socket
import struct
import zlib
import itertools

HOST = "0.0.0.0"
PORT = 9101

KEY = bytes.fromhex("139d53cbe5f004eb3b8b9e")

CHALLENGE_HANDLE = 0x0012
COMMAND_HANDLE = 0x0015
STATUS_HANDLE = 0x0017

OPCODE_UNLOCK = 0x01

# Il lock ha già visto counter fino a 719: partiamo da 720+
counter_gen = itertools.count(720)


def build_frame(opcode: int, counter: int, challenge: bytes) -> bytes:
    plaintext = bytes([opcode]) + struct.pack("<H", counter) + challenge
    crc = zlib.crc32(plaintext) & 0xFFFFFFFF
    plaintext += struct.pack("<I", crc)
    return bytes(b ^ k for b, k in zip(plaintext, KEY))


def handle_connection(conn, addr):
    with conn:
        rf = conn.makefile("r")
        wf = conn.makefile("w")
        for line in rf:
            msg = line.strip()
            if not msg:
                continue
            parts = msg.split()
            if len(parts) != 3:
                continue
            cmd, handle_s, value = parts
            try:
                handle = int(handle_s, 16)
            except ValueError:
                continue

            if cmd == "NOTIFY" and handle == CHALLENGE_HANDLE:
                challenge = bytes.fromhex(value)
                counter = next(counter_gen)
                frame = build_frame(OPCODE_UNLOCK, counter, challenge)
                reply = f"WRITE 0x{COMMAND_HANDLE:04X} {frame.hex()}"
                print("TX:", reply, flush=True)
                wf.write(reply + "\n")
                wf.flush()
            elif cmd == "NOTIFY" and handle == STATUS_HANDLE:
                print("Status:", value, flush=True)


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"In ascolto su {HOST}:{PORT}", flush=True)
        while True:
            conn, addr = server.accept()
            try:
                handle_connection(conn, addr)
            except (BrokenPipeError, ConnectionResetError, OSError) as e:
                print("Errore:", e, flush=True)


if __name__ == "__main__":
    main()