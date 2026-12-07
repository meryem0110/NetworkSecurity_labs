import socket

server, client = socket.socketpair()

with server, client:
    server.sendall(b"TEST\n")

    risposta = client.recv(1024)

    print("Messaggio ricevuto:", risposta.decode().strip())
    print("Verifica:", risposta == b"TEST\n")