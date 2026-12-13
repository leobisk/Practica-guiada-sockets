## Documentacion de errores
### Conexion del cliente a servidor no disponible
Resultado: Excepcion ConnectionRefusedError

Solución: Manjejar la excepcion con try/except, asegurarse que el servidor está activo y esperando conexiones

### Ejecutar el mismo servidor 2 veces
Resultado: Exepcion Adress Already in use

Solución: Manejar con try/except, cerrar el servidor viejo / usar otro puerto

### Servidor Cierra sin avisar

Resultado: Excepcion en el cliente Reset/Broken Pipe

Solución: manejar con try/except
