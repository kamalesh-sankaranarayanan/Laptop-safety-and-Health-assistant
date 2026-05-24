import socket

host = "0.0.0.0"
port = 9999

server = socket.socket()
server.bind((host, port))
server.listen(1)

print("Waiting for message...")

while True:
    conn, addr = server.accept()
    data = conn.recv(1024).decode()

    print("MESSAGE RECEIVED:", data)

    conn.close()