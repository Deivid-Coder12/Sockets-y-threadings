# Sistema Cliente-Servidor en Python  
Este proyecto implementa un sistema simple de comunicación entre un servidor y uno o varios clientes utilizando sockets en Python.  
Todo está organizado usando clases para mayor claridad, escalabilidad y mantenibilidad.

---

## Características del proyecto

- Comunicación cliente-servidor mediante sockets TCP.
- Manejo de múltiples clientes (en hilos).
- Código estructurado en clases.
- Ejemplo claro y fácil de ejecutar.
- Incluye validaciones básicas y cierre adecuado de conexiones.

---

## Archivos del proyecto

### 1. `server.py`
Contiene:
- Clase `Server`
- Manejo de múltiples clientes con hilos
- Impresión de mensajes recibidos
- Respuestas automáticas a los clientes

### 2. `client.py`
Contiene:
- Clase `Client`
- Envío de mensajes al servidor
- Recepción de respuestas
- Cierre seguro de la conexión

---

## Cómo ejecutar el proyecto

### 1. Iniciar el servidor

En una terminal:

```bash
python server.py
```

Salida esperada:

```
Servidor escuchando en localhost:5000
Cliente conectado desde ('127.0.0.1', 52637)
```

---

### 2. Iniciar uno o varios clientes

En otra terminal (o varias):

```bash
python client.py
```

El cliente mostrará:

```
Conectado al servidor.
> 
```

Escribe un mensaje y presiona Enter para enviarlo.

---

## Ejemplo de uso

### Servidor muestra:

```
[Cliente 1] Hola servidor
[Cliente 1] ¿Cómo estás?
```

### Cliente muestra:

```
Servidor: Mensaje recibido: Hola servidor
Servidor: Mensaje recibido: ¿Cómo estás?
```

---

## Estructura del código

```
/proyecto-sockets
│── server.py
│── client.py
│── README.md
```

---

## Requisitos

- Python 3.8 o superior
- No requiere librerías externas

---

## Notas

Este proyecto es ideal para aprender:
- Cómo funcionan los sockets
- Cómo estructurar código con clases
- Procesos concurrentes con hilos
- Bases para construir aplicaciones de red más complejas



