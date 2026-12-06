import json


def encode_message(message_type, username="", content=""):
    message = {
        "type": message_type,
        "username": username,
        "content": content
    }

    return json.dumps(message).encode("utf-8")


def decode_message(data):
    try:
        message = json.loads(data.decode("utf-8"))

        return {
            "type": message.get("type", ""),
            "username": message.get("username", ""),
            "content": message.get("content", "")
        }

    except (json.JSONDecodeError, UnicodeDecodeError):
        return None