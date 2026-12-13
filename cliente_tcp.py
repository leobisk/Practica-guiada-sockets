import socket

HOST = "127.0.0.1"
PORT = 5000
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
    try:
        cliente.connect((HOST, PORT))
        seguir = True
        while seguir:
            mensaje = input("> ")
            cliente.sendall((mensaje + "\n").encode())
            buffer = b""
            while b"\n" not in buffer:
                respuesta = cliente.recv(1024)
                if respuesta == b"":
                    print("Servidor desconectado")
                    seguir = False
                    break
                buffer += respuesta
            else:
                if mensaje.upper() == "SALIR":
                    seguir = False
                print(buffer[0:-1].decode())
    except ConnectionRefusedError:
        print("No hay servidor escuchando")
    except BrokenPipeError:
        print("Servidor desconectado")
