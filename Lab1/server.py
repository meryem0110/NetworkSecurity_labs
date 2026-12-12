
import socket
import threading

# TCP server configuration
HOST = "0.0.0.0"
PORT = 9001

# Shared dictionary used to store key-value pairs

memoria = {}
memoria_lock = threading.Lock()

# Handle requests from each connected client
def gestisci_client(conn):
    with conn:
        buffer = ""

        while True:
            data = conn.recv(1024)

            if not data:
                break

            buffer += data.decode("ascii")

            # TCP data may arrive in multiple segments
            # Process only complete commands ending with a newline
            while "\n" in buffer:
                comando, buffer = buffer.split("\n", 1)
                comando = comando.rstrip("\r")
                print("COMANDO RICEVUTO:", repr(comando), flush=True)

                if comando == "PING":
                    risposta = "PONG"


                elif comando == "ECHO":

                    risposta = ""


                elif comando.startswith("ECHO "):

                    risposta = comando[5:]

                elif comando.startswith("SET "):
                    parti = comando.split(" ", 2)

                    if len(parti) == 3 and parti[1] and parti[2]:
                        with memoria_lock: # store the value while protecting shared data
                            memoria[parti[1]] = parti[2]
                        risposta = "OK"
                    else:
                        risposta = "ERR"

                elif comando.startswith("GET "):
                    parti = comando.split(" ")

                    if len(parti) == 2 and parti[1]:
                        with memoria_lock: # read the stored value safely across multiple threads
                            risposta = memoria.get(
                                parti[1], "NOT_FOUND"
                            )
                    else:
                        risposta = "ERR"

                else:
                    risposta = "ERR"

                print("RISPOSTA INVIATA:", repr(risposta), flush=True)

                conn.sendall(
                    (risposta + "\n").encode("ascii")
                )


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen()

print("Server TCP in ascolto sulla porta 9001...")

try:
    while True:
        conn, addr = server.accept()

        print("Client collegato:", addr)

        thread = threading.Thread( # Create a separate thread for each client connection
            target=gestisci_client,
            args=(conn,),
            daemon=True
        )

        thread.start()

except KeyboardInterrupt:
    print("Server interrotto.")

finally:
    server.close()
