import socket
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT))
    servidor.listen()
    print(f"Servidor escuchando en {HOST}:{PORT}")
    conexion, direccion = servidor.accept()
    with conexion:
        print("Cliente conectado:", direccion)
        conexion.settimeout(10)
        seguir = True
        while seguir:
            buffer = b""
            while b"\n" not in buffer:  # \n marca fin del mensaje
                try:
                    datos = conexion.recv(1024)
                except socket.timeout:
                    print("Tiempo agotado")
                    seguir = False
                    break
                if datos == b"":
                    print("Cliente desconectado")
                    seguir = False
                    break
                buffer += datos
            else:
                mensaje = buffer[:-1].decode()
                partes = mensaje.split("|")
                comando = partes[0].upper()
                if comando == "HOLA":
                    conexion.sendall(("OK|" + partes[1] + "\n").encode())
                elif comando == "HORA":
                    conexion.sendall(("OK|" + str(datetime.now().time())[0:8] + "\n").encode())
                elif comando == "SALIR":
                    conexion.sendall("BYE\n".encode())
                    break
                else:
                    conexion.sendall("COMANDO DESCONOCIDO\n".encode())


print("Terminando ejecución")
