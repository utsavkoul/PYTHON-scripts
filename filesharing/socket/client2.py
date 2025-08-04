import socket

# Server host and port (must match server settings)
HOST = 'localhost'
PORT = 9090

def start_client():
    # Create a TCP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        # Connect to the server
        client_socket.connect((HOST, PORT))
        print(f"Connected to server at {HOST}:{PORT}")

        # Sending multiple messages to the server
        while True:
            message = input("Enter message to send (type 'bye' to quit): ")

            # Send message to server
            client_socket.sendall(message.encode())

            # Receive server's response
            response = client_socket.recv(1024)
            print(f"Server response: {response.decode()}")

            # Exit condition
            if message.lower() == 'bye':
                print("Disconnecting from server.")
                break

if _name_ == "_main_":
    start_client()