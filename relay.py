import socket
import threading

clients = []

def handle_client(conn, addr):
    print(f"[+] Connected: {addr}")
    clients.append(conn)

    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break

            for c in clients:
                if c != conn:
                    c.send(data)

    except:
        pass

    print(f"[-] Disconnected: {addr}")
    clients.remove(conn)
    conn.close()

def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("0.0.0.0", 8000))
    server.listen()

    print("[*] Relay server running on port 8000")

    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr)).start()

if __name__ == "__main__":
    main()
