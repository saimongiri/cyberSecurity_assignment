import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(('localhost', 8080))
print("Connected to server")
password = input("Enter the password: ")
client_socket.send(password.encode())
data = client_socket.recv(1024)
print(data.decode())
if data.decode('utf-8') == "Password is correct":
    message = 'Hello, Server!'
    client_socket.send(message.encode())
    data = client_socket.recv(1024)
    print(data.decode())
else:
    print("Password is incorrect")
    client_socket.close()
client_socket.close()