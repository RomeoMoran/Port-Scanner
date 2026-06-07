import socket
import threading
from datetime import datetime

open_ports = []
lock = threading.Lock()

def scan_port(host, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((host, port))
    sock.close()
    if result == 0:
        with lock:
            open_ports.append(port)

def scan_target(host, start_port, end_port):
    print(f"Scanning {host} port {start_port}-{end_port}...")
    start_time = datetime.now()

    threads = []
    for port in range(start_port, end_port + 1):
        t = threading.Thread(target=scan_port, args=(host, port))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    open_ports.sort()
    duration = datetime.now() - start_time
    print(f"Finished in: {duration.total_seconds():.2f}s")
    print(f"Open ports: {open_ports if open_ports else 'tidak ada'}")

scan_target("127.0.0.1", 1, 1024)