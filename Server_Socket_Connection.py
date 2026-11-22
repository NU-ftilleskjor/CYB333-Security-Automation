# importing the socket module to enable network communication
import socket

# DEFINED VARIABLES for the server connection
HOST = 'localhost'
PORT = 12345

def main():
    # Open connection to the server
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
            # Set socket options to allow reuse of the address
            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind((HOST, PORT)) 
            server_socket.listen() 
            # Allow Windows to check for CTRL+C to terminate the server gracefully every 1 second
            server_socket.settimeout(1.0)
            # print address information to the console
            print(f"Server listening on {HOST}:{PORT}")
            
            # Accept a connection from a client in a loop
            while True:
                # accept timeout if no connection is made on Windows OS
                try:
                    conn, addr = server_socket.accept()
                except socket.timeout:
                    continue
                
                with conn:
                    # print address information to the console
                    print(f"Connected by {addr}")
                    # Inner loop to receive data from the connected client and to exit when the client disconnects
                    while True:
                        # Receive data from the client
                        data = conn.recv(1024)
                        if not data:
                            break
                        message = data.decode('utf-8')
                        # print received message to the console
                        print(f"Received from client: {message}")
                        # Send a response back to the client
                        response = f"Server received: {message}"
                        conn.sendall(response.encode('utf-8'))
                    # print client disconnection information to the console
                    print(f"Connection with {addr} closed.")
    # handle connection errors and print respective messages to the console
    except KeyboardInterrupt:
        print("\nServer shutting down.")

# Run the main function if this script is executed directly
if __name__ == "__main__":
    main() 