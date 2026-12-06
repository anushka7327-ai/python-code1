# Python Chat Application

A simple multi-client chat application built with Python sockets.

## 📁 Project Structure

```text
chat_app/
│
├── client/
│   ├── __init__.py
│   ├── client.py
│   └── config.py
│
├── server/
│   ├── __init__.py
│   ├── server.py
│   ├── client_handler.py
│   └── config.py
│
├── shared/
│   ├── __init__.py
│   └── protocol.py
│
├── tests/
│   ├── test_server.py
│   └── test_protocol.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Features

* Multiple clients can connect to the server.
* Users can choose a username.
* Users can send messages.
* Messages are broadcast to connected clients.
* Users are notified when someone joins or leaves.
* Uses TCP sockets for communication.
* Uses threading for handling multiple clients.
* Uses JSON for message formatting.

## 🛠️ Technologies

* Python 3
* Socket Programming
* Threading
* JSON
* Unit Testing

## ⚙️ Requirements

Python 3.8 or newer is recommended.

This project currently uses only Python's built-in modules, so no external packages are required.

## ▶️ Running the Server

From the project root directory:

```bash
python server/server.py
```

You should see:

```text
Server started on 127.0.0.1:5000
Waiting for clients...
```

## ▶️ Running the Client

Open another terminal and run:

```bash
python client/client.py
```

Enter a username when asked.

To test multiple users, open multiple terminals and run the client in each one.

## 🧪 Running Tests

From the project root:

```bash
python -m unittest discover
```

You should see:

```text
OK
```

## 💬 Example

User 1:

```text
Username: Rahul
Hello everyone!
```

User 2:

```text
Username: Aman
Hi Rahul!
```

The server broadcasts messages to the connected clients.

## 🔮 Future Improvements

* Private messaging
* Chat history
* User authentication
* GUI client
* Online/offline status
* Database support
* Better error handling
* Message timestamps

## 📄 License

This project is created for learning and educational purposes.
