import socket

# Crear socket UDP
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_addr = ("127.0.0.1", 5000)  # dirección y puerto del servidor
msg = "Hola servidor UDP"

# Enviar mensaje
client_socket.sendto(msg.encode(), server_addr)

# Recibir respuesta
data, _ = client_socket.recvfrom(1024)
print("Respuesta del servidor:", data.decode())

client_socket.close()
