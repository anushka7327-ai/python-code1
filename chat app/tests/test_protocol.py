import unittest

from shared.protocol import encode_message, decode_message


class TestProtocol(unittest.TestCase):

    def test_encode_message(self):
        message = encode_message(
            "chat",
            "Rahul",
            "Hello!"
        )

        self.assertIsInstance(message, bytes)

    def test_decode_message(self):
        encoded = encode_message(
            "chat",
            "Rahul",
            "Hello!"
        )

        decoded = decode_message(encoded)

        self.assertEqual(decoded["type"], "chat")
        self.assertEqual(decoded["username"], "Rahul")
        self.assertEqual(decoded["content"], "Hello!")

    def test_invalid_message(self):
        invalid_data = b"this is not json"

        result = decode_message(invalid_data)

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()