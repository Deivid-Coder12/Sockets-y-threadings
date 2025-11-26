import socket
import threading

# IP y puerto del servidor al que nos conectaremos
HOST = 'localhost'
PORT = 12345


def recibir_mensajes(sock):
    # Hilo para recibir mensajes del servidor
    while True:
        try:
            # Recibir datos del servidor
            data = sock.recv(1024)

            # Si no llega nada, el servidor se cierra
            if not data:
                print("Servidor desconectado.")
                break

            # Muestra mensaje del servidor
            print("\nServidor:", data.decode('utf-8'))
            print("Tú: ", end="", flush=True)

        except ConnectionResetError:
            print("Se perdió la conexión con el servidor.")
            break


def Inicio_cliente():
    #function main del cliente

    # Crear socket TCP
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Intentar conectar al servidor
        sock.connect((HOST, PORT))
        print(f"Conectado al servidor en {HOST}:{PORT}")

        # Iniciar un hilo para recibir mensajes simultáneamente
        threading.Thread(
            target=recibir_mensajes,
            args=(sock,),
            daemon=True
        ).start()

        # Bucle principal, este envia los mensajes
        while True:
            msg = input("Tú: ")

            # Comando para cerrar el cliente
            if msg.lower() == "salir":
                break

            # Enviar mensaje al servidor
            sock.send(msg.encode('utf-8'))

    except ConnectionRefusedError:
        print("No se pudo conectar al servidor (no está ejecutándose).")

    finally:
        # Cerrar conexión
        sock.close()
        print("Conexión cerrada.")


if __name__ == "__main__":
    Inicio_cliente()
