import socket

def enviar_mensaje(sock, mensaje):
    sock.sendall(mensaje.encode())

def recibir_mensaje(sock):
    data = sock.recv(1024)
    return data.decode()

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 7000))

enviar_mensaje(client_socket, "Hola servidor confiable")
respuesta = recibir_mensaje(client_socket)
print("Respuesta recibida:", respuesta)

client_socket.close()
