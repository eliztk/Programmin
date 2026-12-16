import socket

HOST = "127.0.0.1"
PORT = 9000

client_number = 0

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((HOST, PORT))
    server.listen(5)

    print(f"Сервер запущено на {HOST}:{PORT}")
    print("Очікування підключень...")

    while True:
        conn, addr = server.accept()
        client_number += 1

        with conn:
            print(f"\n[{client_number}] Підключився клієнт: {addr}")

            while True:
                data = conn.recv(1024)

                if not data:
                    break

                message = data.decode("utf-8")
                print(f"[{client_number}] Отримано: {message}")

                conn.sendall(data)

            print(f"[{client_number}] З'єднання завершено")
