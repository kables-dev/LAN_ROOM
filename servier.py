import socket

def run_server():
    # '0.0.0.0' allows connections from any device on the local network
    HOST = '127.0.0.1'  
    PORT = 5000       # Use any non-privileged port (1024 - 65535)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen()

        print(f"Server listening on port {PORT}...")

        # Wait for a client to connect
        conn, addr = server_socket.accept()

        with conn: 
            data = conn.recv(1024)
            print(data)
            conn.sendall(b"connection stable")
