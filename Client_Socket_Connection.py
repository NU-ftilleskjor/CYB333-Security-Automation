# import the socket module to enable network communication
import socket

# Variables for the server connection
HOST = 'localhost'
PORT = 12345

def main():
    # Open connection to the server
    try:
        # Create a socket and connect to the server
        # Connection will automatically close when the block is exited
        with socket.create_connection((HOST, PORT), timeout=5) as client_socket:
            # print address information to the console
            print(f"Connected to server at {HOST}:{PORT}")
            # Send a message to the server
            message = input("Enter message to send to server: ")
            client_socket.sendall(message.encode('utf-8'))
            client_socket.shutdown(socket.SHUT_WR)
            # Receive response from the server
            data = client_socket.recv(1024)
            message = data.decode('utf-8')
            # print received message to the console
            print(f"Received from server: {message}")
        print("Connection closed.")
    # Handle connection errors and print respective messages to the console
    except ConnectionRefusedError:
        print(f"Unable to connect to the server from the client at {HOST}:{PORT}")

# Run the main function if this script is executed directly
if __name__ == "__main__":
    main()