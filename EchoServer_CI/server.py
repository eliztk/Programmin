import socket

HOST = "127.0.0.1"
PORT = 9000


def create_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)

    return server


def handle_client(conn, addr, client_number):
    print(f"\n[{client_number}] Підключився клієнт: {addr}")

    with conn:
        while True:
            data = conn.recv(1024)

            if not data:
                break

            message = data.decode("utf-8")
            print(f"[{client_number}] Отримано: {message}")

            conn.sendall(data)

        print(f"[{client_number}] З'єднання завершено")


def start_server():
    client_number = 0

    with create_server() as server:
        print(f"Сервер запущено на {HOST}:{PORT}")
        print("Очікування підключень...")

        while True:
            conn, addr = server.accept()
            client_number += 1

            handle_client(conn, addr, client_number)


def main():
    start_server()


if __name__ == "__main__":
    main()
