import threading


class ClientHandler:
    def __init__(self, client_socket, address, server):
        self.client_socket = client_socket
        self.address = address
        self.server = server
        self.username = None

    def send_message(self, message):
        try:
            self.client_socket.send(message.encode("utf-8"))
        except ConnectionError:
            self.disconnect()

    def receive_messages(self):
        try:
            self.username = self.client_socket.recv(1024).decode("utf-8")

            if not self.username:
                self.disconnect()
                return

            print(f"{self.username} joined from {self.address}")

            self.server.broadcast(
                f"{self.username} joined the chat."
            )

            while True:
                message = self.client_socket.recv(1024).decode("utf-8")

                if not message:
                    break

                print(f"{self.username}: {message}")

                self.server.broadcast(
                    f"{self.username}: {message}"
                )

        except ConnectionError:
            pass

        finally:
            self.disconnect()

    def start(self):
        thread = threading.Thread(
            target=self.receive_messages
        )

        thread.daemon = True
        thread.start()

    def disconnect(self):
        if self.client_socket:
            try:
                self.client_socket.close()
            except:
                pass

        if self in self.server.clients:
            self.server.clients.remove(self)

        if self.username:
            print(f"{self.username} left the chat.")

            self.server.broadcast(
                f"{self.username} left the chat."
            )

            self.username = None