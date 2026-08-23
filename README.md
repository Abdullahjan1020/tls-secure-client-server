# 🔒 TLS Secure Client-Server (Python)

A Python-based client-server application that communicates over TLS (the same encryption tech behind HTTPS). It shows how certificate-based authentication and encrypted communication work in practice, and includes traffic analysis using OpenSSL and Wireshark.

## What it does

- Sets up a secure connection between a client and a server using TLS
- Uses certificates to verify the identity of both sides before any data is exchanged
- Encrypts all communication between the client and server
- Lets you inspect the encrypted traffic with Wireshark to see that it can't be read in plain text

## Files in this project

| File / Folder | What it does |
|----------------|---------------|
| `server.py` | Starts the secure server and waits for a client to connect |
| `client.py` | Connects to the server over a TLS-secured connection |
| `certs/` | Contains the certificates used to verify and secure the connection |

## How to run it

1. Make sure you have Python installed on your computer
2. Download or clone this repository
3. Open two terminal windows in the project folder
4. In the first terminal, start the server:

```bash
python server.py
```

5. In the second terminal, start the client:

```bash
python client.py
```

6. (Optional) Open Wireshark while the client and server are talking to see that the traffic is encrypted and unreadable

## Requirements

- Python 3
- OpenSSL (used to generate/verify certificates)
- Wireshark (optional, only needed if you want to inspect the traffic)

## About

This project was built to understand how secure, real-world communication works — covering certificate-based authentication, encryption, and how to verify that a connection is actually secure by analyzing the traffic itself.
