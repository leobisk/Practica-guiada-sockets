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