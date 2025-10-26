# ChatSocket en Python

## Descripción
Proyecto de chat **cliente-servidor** en Python usando **sockets TCP**, que permite comunicación en tiempo real.  
**Comportamientos especiales:**  
- `"adios"` → el servidor responde `"hasta luego"` y ambos cierran la conexión siguiendo el **four-way handshake**.  
- `"hoy"` → devuelve la fecha actual.  
- `"python"` → devuelve información sobre el lenguaje.  
- Otros mensajes → el servidor solicita un nuevo texto al usuario para continuar la conversación.

## Tecnologías usadas
- Python 3  
- Sockets TCP (`socket`)  
- Colorama (colores en consola)  
- Datetime (fecha y hora)  
- Time (simulación de procesos de consulta)

## Cómo ejecutar
1. Clonar o descargar el repositorio.  
2. Abrir una terminal y ejecutar el servidor:
```bash
python servidor.py
## Palabras clave
Python, TCP, Sockets, Cliente-Servidor, Chat, Networking, Four-way handshake, Conexión controlada, Socket programming, Fecha, Mensajes
#en la terminal 
python cliente.py
Escribir mensajes en el cliente y ver las respuestas del servidor.

Comportamiento especial

"adios" → cierre controlado con "hasta luego"

"hoy" → devuelve la fecha actual

"python" → devuelve información sobre el lenguaje

Otros mensajes → permite continuar la conversación


