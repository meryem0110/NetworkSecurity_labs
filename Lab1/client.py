
import socket

# Connect to the TCP server running on localhost, port 9001

with socket.create_connection(("127.0.0.1", 9001)) as client:
    with client.makefile("r", encoding="ascii") as risposte:    # read server responses line by line using ASCII encoding

        # Store a key-value pair on the server
        client.sendall(b"SET nome Maria\n")
        print("Risposta SET:", risposte.readline().strip())

        # Retrieve the value associated with the key "nome"
        client.sendall(b"GET nome\n")
        print("Risposta GET:", risposte.readline().strip())
