import socket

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
        while True:
            try:
                datos = conexion.recv(1024)
            except socket.timeout:
                print("Tiempo agotado")
                break
            if datos == b"":
                print("Cliente desconectado")
                break
            mensaje = datos.decode()
            conexion.sendall(("ECO: " + mensaje).encode())
            if mensaje.upper() == "SALIR":
                break

print("Terminando ejecución")
