import socket

# Crear socket UDP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind(("0.0.0.0", 5000))  # escucha en puerto 5000

print("Servidor UDP esperando mensajes...")

while True:
    data, addr = server_socket.recvfrom(1024)  # recibe mensaje
    print(f"Mensaje recibido de {addr}: {data.decode()}")
    server_socket.sendto(b"Mensaje recibido!", addr)  # responde
