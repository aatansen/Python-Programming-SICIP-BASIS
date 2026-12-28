# 2.3 Networking with the socket module
import socket

hostname = socket.gethostname()
print("Hostname:", hostname)
print("Local IP:", socket.gethostbyname("localhost"))

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Socket created.")
server.close()
