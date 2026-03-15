import socket
import threading
import sys


def connect_to_server():
    print("Введіть дані з ngrok (наприклад, 0.tcp.eu.ngrok.io та 15432)")
    host = input("Host: ").strip()
    if not host:
        host = 'localhost'
        port = 9999
    else:
        port = int(input("Port: "))

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.connect((host, port))
        return sock
    except Exception as e:
        print(f"Не вдалося підключитися: {e}")
        sys.exit()


client_socket = connect_to_server()

name = input("Введіть ваше ім'я: ")
client_socket.send(name.encode('utf-8'))


def receive_messages():
    while True:
        try:
            message = client_socket.recv(1024).decode()
            if message:
                print(message.strip())
            else:
                print("З'єднання розірвано сервером.")
                client_socket.close()
                break
        except Exception as e:
            print(f"Ви відключилися. {e}")
            client_socket.close()
            break


threading.Thread(target=receive_messages, daemon=True).start()

print("Ви в чаті! Напишіть 'exit' щоб вийти.")

while True:
    try:
        msg = input()
        if msg.lower() == 'exit':
            client_socket.close()
            break
        client_socket.send(msg.encode())
    except Exception as a:
        break

