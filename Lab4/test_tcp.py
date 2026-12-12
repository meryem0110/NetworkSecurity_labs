import socket

# Create a pair of connected sockets for local communication testing
server, client = socket.socketpair()
# Automatically close both sockets after the test
with server, client:
    # Send a test message from the server socket
    server.sendall(b"TEST\n")
    # Receive the message through the client socket
    risposta = client.recv(1024)
    # Display the received message
    print("Received message:", risposta.decode().strip())
    # Verify that the received data matches the original message
    print("Verification:", risposta == b"TEST\n")