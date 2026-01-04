import socket
s = socket.socket()
s.connect(("127.0.0.1", 2222))
print(s.recv(1024))
s.close()