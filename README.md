# Port Scanner

Simple port scanner built with Python's standard library.
Uses threading for fast concurrent scanning.

## Features
- TCP connect scan
- Multi-threaded — scans 1024 ports in under 1 second
- Detects open ports on any host

## Requirements
- Python 3.6+
- No external libraries needed (stdlib only)

## Usage
```bash
# Scan localhost (safe to test)
python scanner.py
```

## Example Output
```
Scanning 127.0.0.1 port 1-1024...
Selesai dalam 0.65s
Port terbuka: [135, 445]
```
## How It Works
1. Creates one thread per port
2. Each thread attempts a TCP connection
3. If connection succeeds (result = 0), port is recorded as open
4. All threads run concurrently for fast scanning

## Common Ports
| Port | Service |
|------|---------|
| 80   | HTTP    |
| 135  | RPC     |
| 443  | HTTPS   |
| 445  | SMB     |
| 3306 | MySQL   |

## Disclaimer
This tool is for **educational purposes only**.
Only scan systems you own or have explicit permission to test.
Unauthorized port scanning may be illegal in your country.