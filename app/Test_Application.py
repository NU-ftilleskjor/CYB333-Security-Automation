# Import subprocess to run external commands, such as the ping command below.
import subprocess


def ping_host(host_ip):

    """Pings a host and returns True if the host is reachable."""

    # Security test modes: enable only one implementation at a time.
    # Flawed mode: uncomment the shell=True command below; expect a shell-injection finding.
    # Safe mode: keep the argument list and shell=False; expect no shell=True finding.
    # This script currently runs in Flawed mode.
    # Intentional flaw to trigger a security vulnerability: using shell=True with user input
    # command = f"ping -c 1 {host_ip}"
    # subprocess.run(command, shell=True)

    # Use shell=False to confirm security vulnerability check against false positives
    command = ["ping", "-c", "1", host_ip]
    subprocess.run(command, shell=False)


# Ping the test host (localhost) using the safe implementation.
if __name__ == "__main__":
    ping_host("127.0.0.1")
