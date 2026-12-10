import socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)
message = input("Enter message: ")
client_socket.sendto(
    message.encode(),
    ("127.0.0.1", 5000)
)
response, server_address = client_socket.recvfrom(1024)
print("Response from server:", response.decode())
client_socket.close() 