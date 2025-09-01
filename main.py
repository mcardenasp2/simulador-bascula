import socket
import time
import random

HOST = '0.0.0.0'
PORT = 4001

def generar_peso():
    return f"{round(random.uniform(0.00, 25.00), 2)} LB\n"

def iniciar_simulador():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PORT))
        servidor.listen(1)
        print(f"[SIMULADOR] Báscula simulada en {HOST}:{PORT}")

        while True:  # Permite nuevas conexiones tras una desconexión
            conn, addr = servidor.accept()
            print(f"[SIMULADOR] Conectado por {addr}")

            with conn:
                try:
                    while True:
                        peso = generar_peso()
                        conn.sendall(peso.encode('utf-8'))
                        print(f"{peso.strip()} LB")
                        time.sleep(0.1)
                except (ConnectionResetError, BrokenPipeError, ConnectionAbortedError):
                    print("[SIMULADOR] Cliente desconectado.")
                    continue  # Espera otro cliente

if __name__ == '__main__':
    iniciar_simulador()
