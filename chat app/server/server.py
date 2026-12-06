import socket
import threading

from config import HOST, PORT


clients = []
usernames = []


def broadcast(message):
    for client in clients:
        try:
            client.send(message)
        except:
            remove_client(client)


def remove_client(client):
    if client in clients:
        index = clients.index(client)
        clients.remove(client)
        client.close()

        if index < len(usernames):
            username = usernames[index]
            usernames.remove(username)

            broadcast(f"{username} left the chat.".encode("utf-8"))


def handle_client(client):
    try:
        username = client.recv(1024).decode("utf-8")

        if not username:
            remove_client(client)
            return

        usernames.append(username)
        clients.append(client)

        print(f"{username} joined the chat.")

        broadcast(f"{username} joined the chat.".encode("utf-8"))

        while True:
            message = client.recv(1024)

            if not message:
                break

            print(f"{username}: {message.decode('utf-8')}")

            broadcast(
                f"{username}: {message.decode('utf-8')}".encode("utf-8")
            )

    except ConnectionError:
        pass

    finally:
        remove_client(client)


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.bind((HOST, PORT))
    server.listen()

    print(f"Server started on {HOST}:{PORT}")
    print("Waiting for clients...")

    while True:
        client, address = server.accept()

        print(f"New connection: {address}")

        thread = threading.Thread(
            target=handle_client,
            args=(client,)
        )

        thread.start()


if __name__ == "__main__":
    start_server()