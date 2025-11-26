import socket
import threading

# Dirección IP y puerto donde escuchará el servidor
HOST = 'localhost'
PORT = 12345


def handle_client(client_socket, address):
    """
    Función que maneja a cada cliente por separado.
    Se ejecuta en un hilo (thread) independiente.
    """
    print(f"[+] Cliente conectado: {address}")

    try:
        while True:
            # Recibe datos desde el cliente (máximo 1024 bytes)
            data = client_socket.recv(1024)

            # Si no llega nada, el cliente se desconectó
            if not data:
                print(f"[-] Cliente desconectado: {address}")
                break

            # Convertimos los bytes a string
            message = data.decode('utf-8')
            print(f"[{address}] {message}")

            # El servidor responde
            client_socket.send("Mensaje recibido ✔️".encode('utf-8'))

    except ConnectionResetError:
        # Error típico cuando el cliente se desconecta sin avisar
        print(f"[!] Cliente desconectado abruptamente: {address}")

    finally:
        # Siempre cerrar la conexión al final
        client_socket.close()


def start_server():
    """Función principal que arranca el servidor."""
    
    # Crear el socket (IPv4 + TCP)
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Enlazar el socket a la IP y puerto
    server.bind((HOST, PORT))

    # Poner el servidor a escuchar conexiones entrantes
    server.listen()

    print(f"Servidor escuchando en {HOST}:{PORT}")

    try:
        while True:
            # Espera bloqueante (hasta que un cliente se conecte)
            client_socket, address = server.accept()

            # Crear un hilo por cada cliente conectado
            thread = threading.Thread(
                target=handle_client,
                args=(client_socket, address),
                daemon=True  # El hilo se cierra al cerrar el programa
            )
            thread.start()  # Inicia el hilo

    except KeyboardInterrupt:
        # Permite cerrar el servidor con Ctrl+C
        print("\n[!] Servidor detenido manualmente.")

    finally:
        # Cerrar socket del servidor
        server.close()


if __name__ == "__main__":
    # Llamamos al servidor solo si se ejecuta este archivo
    start_server()
