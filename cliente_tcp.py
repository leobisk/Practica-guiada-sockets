import socket

HOST = "127.0.0.1"
PORT = 5000
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
    try:
        cliente.connect((HOST, PORT))
    except ConnectionRefusedError:
        print("No hay servidor escuchando")
