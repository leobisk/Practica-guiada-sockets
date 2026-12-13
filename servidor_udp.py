import socket

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as servidor:
    servidor.bind(("127.0.0.1", 5001))
    datos, direccion = servidor.recvfrom(1024)
    print(datos.decode())
    servidor.sendto(b"OK UDP", direccion)
