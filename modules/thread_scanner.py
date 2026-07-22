import threading
from modules.port_functions import scan_port
from modules.service_names import services

lock = threading.Lock()

def scan_single_port(target, port, report):

    result = scan_port(target, port)

    if result == 0:

        service = services.get(port, "Unknown Service")

        output = f"[+] Port {port} is OPEN --> {service}"

        with lock:
            print(output)
            report.write(output + "\n")