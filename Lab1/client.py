
import socket

with socket.create_connection(("127.0.0.1", 9001)) as client:
    with client.makefile("r", encoding="ascii") as risposte:

        client.sendall(b"SET nome Maria\n")
        print("Risposta SET:", risposte.readline().strip())

        client.sendall(b"GET nome\n")
        print("Risposta GET:", risposte.readline().strip())
