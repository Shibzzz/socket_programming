import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("0.0.0.0", 9090))
server_socket.listen(1)
print("[+] Server is listening on port 9090...")

client_socket, client_addr = server_socket.accept()
print(f"[+] Connection received from {client_addr}")

data = client_socket.recv(1024).decode()
print(f"[+] Client says: {data}")

client_socket.send("Hello from server!".encode())

client_socket.close()
server_socket.close()
