import socket

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("0.0.0.0", 6000))
server_socket.listen(1)

print("Servidor TCP esperando conexión...")
conn, addr = server_socket.accept()
print(f"Conectado con {addr}")

data = conn.recv(1024).decode()
print("Petición recibida:", data)

conn.sendall(b"Respuesta del servidor (2 vias)")

conn.close()
