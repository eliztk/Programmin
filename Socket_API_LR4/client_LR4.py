import socket

HOST = "127.0.0.1"
PORT = 9000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))

    print("Підключено до сервера!")
    print("Введіть 'exit', щоб завершити з'єднання.")

    while True:
        message = input("Ваше повідомлення: ")

        if message.lower() == "exit":
            break

        client.sendall(message.encode("utf-8"))

        data = client.recv(1024)

        print("Відповідь сервера:", data.decode("utf-8"))

print("З'єднання закрито.")

