import socket

def run_client():

    HOST ='127.0.0.1'  
    PORT = 5000         # The port used by the server

    # Create an IPv4 TCP socket and connect to the server
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))
        
        # Send data (must be encoded to bytes)
        message = "Hello, Server!"
        client_socket.sendall(message.encode("utf-8"))
        
        # Receive up to 1024 bytes from the server
        data = client_socket.recv(1024)

    print(f"Received from server: {data.decode('utf-8')}")
