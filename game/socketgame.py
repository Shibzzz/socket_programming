import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("0.0.0.0", 9090))
server_socket.listen(1)
print("[+] waiting for a player to connect..")

client_socket, client_addr = server_socket.accept()
print(f"[+] Player connected from {client_addr}")

secret_word = input("Enter secret word:").strip().lower()
hint=input("Enter the hint:").strip()
max_attempts = 5

client_socket.send(f"HINT:{hint}\nAttempts Allowed: {max_attempts}".encode())


attempts_left = max_attempts


while attempts_left > 0:
    guess = client_socket.recv(1024).decode().strip().lower()

    if guess == secret_word:
        client_socket.send("Correct! 🎉 You guessed the word!\n".encode())
        print("[+] Player WON!")
        break
    else:
        attempts_left -= 1
        if attempts_left > 0:
            client_socket.send(f"Wrong! ❌ Try again. Attempts left: {attempts_left}".encode())
        else:
            client_socket.send(f"Out of attempts! The word was '{secret_word}'. Game Over! ❌".encode())
            print("[+] Player LOST!")

client_socket.close()
server_socket.close()
