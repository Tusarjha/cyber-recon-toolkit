import socket
import hashlib
import base64


def pause():
    input("\nPress Enter to continue...")


def port_scan():
    print("\n--- Port Scanner ---")
    host = input("Enter host (example: google.com): ").strip()

    try:
        ip = socket.gethostbyname(host)
    except:
        print("Could not resolve host.")
        pause()
        return

    try:
        s_port = int(input("Enter start port: "))
        e_port = int(input("Enter end port: "))
    except:
        print("Please enter valid port numbers.")
        pause()
        return

    if s_port < 1 or e_port > 65535 or s_port > e_port:
        print("Invalid port range.")
        pause()
        return

    print(f"\nScanning {host} ({ip}) from port {s_port} to {e_port}...\n")

    open_ports = []

    for port in range(s_port, e_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        res = sock.connect_ex((ip, port))

        if res == 0:
            open_ports.append(port)
            try:
                name = socket.getservbyport(port)
                print(f"Port {port} is OPEN ({name})")
            except:
                print(f"Port {port} is OPEN")

        sock.close()

    if len(open_ports) == 0:
        print("\nNo open ports found in this range.")
    else:
        print(f"\nTotal open ports found: {len(open_ports)}")

    pause()


def dns_lookup():
    print("\n--- DNS Lookup ---")
    host = input("Enter domain name: ").strip()

    try:
        ip = socket.gethostbyname(host)
        print(f"IP address of {host}: {ip}")
    except:
        print("DNS lookup failed.")

    pause()


def hash_gen():
    print("\n--- Hash Generator ---")
    txt = input("Enter text: ")

    md5 = hashlib.md5(txt.encode()).hexdigest()
    sha1 = hashlib.sha1(txt.encode()).hexdigest()
    sha256 = hashlib.sha256(txt.encode()).hexdigest()

    print("\nMD5   :", md5)
    print("SHA1  :", sha1)
    print("SHA256:", sha256)

    pause()


def b64_encode():
    print("\n--- Base64 Encode ---")
    txt = input("Enter text: ")
    data = txt.encode()
    enc = base64.b64encode(data)
    print("Encoded text:")
    print(enc.decode())
    pause()


def b64_decode():
    print("\n--- Base64 Decode ---")
    txt = input("Enter base64 text: ")

    try:
        data = base64.b64decode(txt)
        print("Decoded text:")
        print(data.decode())
    except:
        print("Invalid base64 text.")

    pause()


def banner_grab():
    print("\n--- Banner Grabber ---")
    host = input("Enter host: ").strip()

    try:
        port = int(input("Enter port: "))
    except:
        print("Invalid port number.")
        pause()
        return

    try:
        ip = socket.gethostbyname(host)
    except:
        print("Could not resolve host.")
        pause()
        return

    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        sock.connect((ip, port))
        sock.send(b"HEAD / HTTP/1.1\r\nHost: " + host.encode() + b"\r\n\r\n")
        banner = sock.recv(1024)
        print("\nBanner / Response:")
        print(banner.decode(errors="ignore"))
        sock.close()
    except:
        print("Could not grab banner.")

    pause()


def menu():
    while True:
        print("\n==============================")
        print("     CYBER RECON TOOLKIT")
        print("==============================")
        print("1. Port Scanner")
        print("2. DNS Lookup")
        print("3. Hash Generator")
        print("4. Base64 Encode")
        print("5. Base64 Decode")
        print("6. Banner Grabber")
        print("7. Exit")

        ch = input("\nEnter choice: ").strip()

        if ch == "1":
            port_scan()
        elif ch == "2":
            dns_lookup()
        elif ch == "3":
            hash_gen()
        elif ch == "4":
            b64_encode()
        elif ch == "5":
            b64_decode()
        elif ch == "6":
            banner_grab()
        elif ch == "7":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()
