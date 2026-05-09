import socket
import threading

host = '0.0.0.0'
port = 9999

def manejar_cliente(conn, addr):
    print(f"[+] Conexión establecida con {addr}")

    with conn:
        with open("archivo_archivo.txt", "a") as f:
            while True:
                try:
                    data = conn.recv(1024)
                    if not data:
                        break

                    texto = data.decode('utf-8')
                    f.write(f"{addr}: {texto}\n")
                    f.flush()

                except:
                    break

    print(f"[-] Conexión cerrada con {addr}")


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((host, port))
    s.listen(5)

    print(f"[SERVIDOR] Escuchando en {host}:{port}")

    while True:
        conn, addr = s.accept()

        # Crear hilo por cliente
        hilo = threading.Thread(target=manejar_cliente, args=(conn, addr))
        hilo.start()