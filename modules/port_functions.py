import socket

def scan_port(target, port):

    scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    scanner.settimeout(1)

    result = scanner.connect_ex((target, port))
    scanner.close() 
    return result
def grab_banner(target, port):

    try:
        scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        scanner.settimeout(10)

        scanner.connect((target, port))

        request = (
            f"GET / HTTP/1.0\r\n"
            f"Host: {target}\r\n"
            "Connection: close\r\n"
            "\r\n"
        ).encode()
        scanner.sendall(request)
        print("Request sent.")
        response = b""

        while True:
            try:
                data= scanner.recv(1024)

                print("Received bytes", len(data))

                if not data:
                    break

                response += data

            except socket.timeout:
                print("Socket Timed Out.")
                break

        scanner.close()
        return response.decode(errors="ignore")
    
    except Exception as e:
        return f"Error: {e}"