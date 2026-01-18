import socket
import ssl
import os
os.environ['SSLKEYLOGFILE'] = os.path.join(os.getcwd(), 'ssl_keys.log')

context = ssl.create_default_context(ssl.Purpose.SERVER_AUTH)
# The client verifies the server’s identity using the certificate before starting encrypted communication.
context.load_verify_locations("certs/server.crt")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Server hostname verification ensures the certificate matches the intended server
secure_client = context.wrap_socket(client, server_hostname="localhost")

secure_client.connect(('127.0.0.1', 4444))
print("Secure connection established!")

while True:
    msg = input("Client send: ")
    secure_client.send(msg.encode())
    data = secure_client.recv(1024)
    if not data:
        break
    print("Received:", data.decode())

secure_client.close()