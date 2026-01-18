import socket  #creates TCP connections
import ssl #adds TLS encryption over TCP
import os #used to set environment variables

# Tells Python’s TLS engine: “Log all TLS session keys into ssl_keys.log”
os.environ['SSLKEYLOGFILE'] = os.path.join(os.getcwd(), 'ssl_keys.log')

# This context:Enables secure defaults, Uses strong ciphers, Supports certificate-based authentication.
# The SSL context controls encryption algorithms and certificate usage.
context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)

# “The server loads its certificate and private key to authenticate itself during the TLS handshake.”
context.load_cert_chain(certfile="certs/server.crt", keyfile="server.key")

# This creates a TCP socket using IPv4.
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Server runs locally (localhost),Port 4444
server.bind(('127.0.0.1', 4444))
# Accepts one client at a time
server.listen(1)
print("Server listening on 127.0.0.1:4444...")

# At this stage, communication is not secure.
conn, addr = server.accept()
# The wrap_socket function upgrades a normal TCP socket into a TLS-secured socket.
secure_conn = context.wrap_socket(conn, server_side=True)
print("Secure connection established!")

while True:
    data = secure_conn.recv(1024)
    if not data:
        break
    print("Received:", data.decode())
    msg = input("Server send: ")
    secure_conn.send(msg.encode())

secure_conn.close()
server.close()