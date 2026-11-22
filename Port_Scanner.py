# Import socket, time, and datetime modules for network communication and time tracking
import socket
import time
import datetime

# Define the PortScanner class to handle port scanning functionality
class PortScanner:
    # Initialize the PortScanner with a target IP address or hostname
    def __init__(self, target):
        self.target = target
        self.open_ports = []
    # Add a port to the list of open ports
    def add_port(self, port):
        self.open_ports.append(port)
    # Check if a specific port is open on the target with timeout handling to avoid long waits for closed ports
    def is_open(self, port):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            result = s.connect_ex((self.target, port))
            return result == 0
    # Scan a list of ports and report their status (open or closed)
    def scan(self, ports):
        for port in ports:
            if self.is_open(port):
                self.add_port(port)
                print(f"Port {port} is Open")
            else:
                print(f"Port {port} is Closed")
            time.sleep(0.1)  # Add a small delay to avoid overwhelming the target
# Define the main function to handle user input and initiate the port scanning process
def main():
    # Get the target IP address or hostname from the user
    target = input("Enter the target IP address or hostname: ")
    # Resolve the hostname to an IP address and handle potential errors
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Error: Unable to resolve hostname. Please check the target address.")
        return
    # Prompt the user to choose between scanning a common range of ports or custom ports
    choice = input("Scan type -- '1. Scan common ports' '2. Scan custom range' \nChoose scan type (1 or 2):")
    if choice == '1':
        ports = [21, 22, 80, 443, 8080, 3306]
    elif choice == '2':
        # Get the custom port range from the user and validate the input
        try:
            range_start = int(input("Enter the starting port number: "))
            range_end = int(input("Enter the ending port number: "))
            if not (0 <= range_start <= 65535 and 0 <= range_end <= 65535 and range_start <= range_end):
                print("Error: Port numbers must be in the range 0-65535 and starting port less than ending port.")
                return
        except ValueError:
            print("Error: Please enter valid integer values for port numbers.")
            return
        ports = list(range(range_start, range_end + 1))
    else:
        print("Invalid choice. Please select either 1 or 2.")
        return
    # Start the timer and print the start time of the port scanning process
    start_time = time.time()
    format = "%Y-%m-%d %H:%M:%S"
    print(f"Starting Port Scanner at {datetime.datetime.now().strftime(format)}")
    # Create an instance of PortScanner and initiate the scanning process
    scanner = PortScanner(target)
    scanner.scan(ports)
    # Calculate and print the elapsed time for the port scanning process, along with the list of open ports found
    elapsed_time = time.time() - start_time
    print(f"Port scanning completed in {elapsed_time:.2f} seconds")
    print(f"Open ports: {scanner.open_ports if scanner.open_ports else 'None'}")
# Run the main function if the script is executed directly
if __name__ == "__main__":
    main()
