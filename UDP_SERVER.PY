import socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)
server_socket.bind(("127.0.0.1", 5000))
print("UDP Server is ready...")
while True:
    message, client_address = server_socket.recvfrom(1024)
    print("Message from client:", message.decode())
    response = "Message received by server"
    server_socket.sendto(
        response.encode(),
        client_address
    )