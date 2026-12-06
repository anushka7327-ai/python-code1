import socket
import threading

HOST = "127.0.0.1"
PORT = 5000


def receive_messages(client_socket):
    while True:
        try:
            message = client_socket.recv(1024).decode("utf-8")

            if not message:
                break

            print(f"\n{message}")

        except ConnectionError:
            print("\nServer se connection lost ho gaya.")
            break


def main():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((HOST, PORT))
        print("Server se connected!")
        
        username = input("Apna username enter karo: ")
        client_socket.send(username.encode("utf-8"))

        receive_thread = threading.Thread(
            target=receive_messages,
            args=(client_socket,)
        )
        receive_thread.daemon = True
        receive_thread.start()

        while True:
            message = input()

            if message.lower() == "/quit":
                break

            client_socket.send(message.encode("utf-8"))

    except ConnectionRefusedError:
        print("Server se connection nahi ho paya.")
        print("Check karo ki server running hai.")

    finally:
        client_socket.close()
        print("Connection closed.")


if __name__ == "__main__":
    main()