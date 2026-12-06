import socket
import unittest

from server.config import HOST, PORT


class TestServer(unittest.TestCase):

    def test_server_config(self):
        self.assertEqual(HOST, "127.0.0.1")
        self.assertEqual(PORT, 5000)

    def test_socket_creation(self):
        server_socket = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        self.assertIsNotNone(server_socket)

        server_socket.close()


if __name__ == "__main__":
    unittest.main()