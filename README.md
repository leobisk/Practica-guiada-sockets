# Ciclo de vida del socket

Servidor TCP:  socket() → bind() → listen() → accept() → recv()/sendall() → close()

Cliente TCP:  socket() → connect() → sendall()/recv() → close()


# Socket servidor vs. socket de conexión

- El servidor solo escucha y acepta nuevas conexiones.
- Cada conexion es un socket nuevo para cada cliente.

# Servidor ejecutandose

<img src="./images/servidor-ejecutandose.png" />

# Conexion con el cliente
<img src="./images/conexion-cliente.png" />

# Prueba de protocolo simple

<img src="./images/comunicacion.png" />

# Documentacion de errores

### Conexion del cliente a servidor no disponible
Resultado: Excepcion ConnectionRefusedError

Solución: Manjejar la excepcion con try/except, asegurarse que el servidor está activo y esperando conexiones

### Ejecutar el mismo servidor 2 veces
Resultado: Exepcion Adress Already in use

Solución: Manejar con try/except, cerrar el servidor viejo / usar otro puerto

### Servidor Cierra sin avisar

Resultado: Excepcion en el cliente Reset/Broken Pipe

Solución: manejar con try/except


# Conlclusión del mini-reto

El servidor secuencial no puede atender a más de un cliente porque el socket principal de escucha no puede recuperar el foco para aceptar la nueva conexión hasta que termine por completo el contexto de la última.

Para arreglar esto primero necesitariamos un bucle en el socket principal para aceptar las conexiones, al recibir una nueva conexion la deberemos manejar lo antes posible en otro hilo para permitir la concurrencia de conexiones.


# Log de commits

* 2a50513 Mini-Reto
* 62a95e1 prueba con udp
* 88c07bf Documentacion de errores
* 6a5eb45 Protocolo basico con buffer para mensajes de más de 1024 bytes
* c29e869 añadir timeout
* 26a39ee Bucle para comunicacion tcp bidireccional
* fd90154 Enviar datos en ambas direcciones (tcp)
* a0c1031 Enviando datos con tcp
* c83b70c Crear cliente tcp
* d2bdda1 Activar SO_REUSEADDR para facilitar reinicios durante pruebas
* 4db4952 crear servidor tcp
* 11b28b6 Crear archivos iniciales
