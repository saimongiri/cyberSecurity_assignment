import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('localhost', 8080))
server_socket.listen(5)
print("Server is listening on port 8080")
client_socket, client_address = server_socket.accept()
password = "123456"
data = client_socket.recv(1024).decode()
if data == password:
    client_socket.send(b"Password is correct")
    print(f"Connection from {client_address}")
    data = client_socket.recv(1024)
    if data.decode() == "Hello, Server!":
        client_socket.send(b"Hello, Client! Your message is received")
    else:
        client_socket.send(b"Message is incorrect")
        client_socket.close()
    client_socket.close()
else:
    server_socket.send(b"Password is incorrect")
    server_socket.close()
server_socket.close()