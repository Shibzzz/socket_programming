import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 9090))

# Initial message + hint
message = client_socket.recv(1024).decode()
print(message)

while True:
    guess = input("Enter your guess: ")
    client_socket.send(guess.encode())

    response = client_socket.recv(1024).decode()
    print(response)

    if "Correct" in response or "Game Over" in response:
        break

client_socket.close()
