import socket

def enviar_mensaje(conn, mensaje):
    conn.sendall(mensaje.encode())

def recibir_mensaje(conn):
    data = conn.recv(1024)
    return data.decode()

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("0.0.0.0", 7000))
server_socket.listen(1)

print("Servidor confiable esperando...")
conn, addr = server_socket.accept()
print("Conectado con", addr)

msg = recibir_mensaje(conn)
print("Mensaje recibido:", msg)

enviar_mensaje(conn, "Mensaje entregado correctamente")

conn.close()
