import socket
import argparse
from concurrent.futures import ThreadPoolExecutor

parser = argparse.ArgumentParser(description="Simple TCP port scanner with banner grabbing")
parser.add_argument("target", help="IP address or hostname to scan")
parser.add_argument("-s", "--start", type=int, default=1, help="first port (default 1)")
parser.add_argument("-e", "--end", type=int, default=1024, help="last port (default 1024)")
parser.add_argument("-t", "--threads", type=int, default=100, help="number of threads (default 100)")
parser.add_argument("-o", "--output", help="save results to this file")
args = parser.parse_args()

def grab_banner(s):
    # Try 1: some services send a banner as soon as you connect
    try:
        data = s.recv(1024)
        if data:
            return data.decode(errors="ignore").strip()
    except socket.timeout:
        pass
    except OSError:
        return ""

    # Try 2: others wait for a request, so send a basic HTTP one
    try:
        s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
        data = s.recv(1024)
        if data:
            return data.decode(errors="ignore").strip()
    except (socket.timeout, OSError):
        pass
    return ""

def scan_port(port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((args.target, port))
    if result != 0:
        s.close()
        return None
    s.settimeout(1.5)  # allow more time to wait for a banner
    banner = grab_banner(s)
    s.close()
    return (port, banner)

print(f"Scanning {args.target} from port {args.start} to {args.end}...")

with ThreadPoolExecutor(max_workers=args.threads) as executor:
    results = executor.map(scan_port, range(args.start, args.end + 1))

open_ports = [r for r in results if r is not None]

lines = []
for port, banner in open_ports:
    if banner:
        short = " | ".join(banner.splitlines())[:100]
        lines.append(f"Port {port} is open - {short}")
    else:
        lines.append(f"Port {port} is open - no banner")

for line in lines:
    print(line)

print(f"Scan complete. {len(open_ports)} open port(s) found.")

if args.output:
    with open(args.output, "w") as f:
        f.write(f"Scan of {args.target} (ports {args.start}-{args.end})\n")
        for line in lines:
            f.write(line + "\n")
    print(f"Results saved to {args.output}")