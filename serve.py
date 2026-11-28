#!/usr/bin/env python3
"""Serve "Guess the Kopitiam Drink" from this laptop, with no internet needed.

1. Connect this laptop and the players' phones to the same Wi-Fi
   (a phone hotspot or a travel router works well).
2. Run:  python3 serve.py        (or: python3 serve.py 8080 to pick a port)
3. Your browser opens the Game Master QR screen. Players scan it and play.

Uses only Python's standard library. Press Ctrl+C to stop.
"""
import http.server
import os
import socket
import socketserver
import sys
import webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
FIRST_PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000


def lan_addresses():
    """Best guess at this laptop's address on the local network."""
    found = []
    try:
        probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        probe.connect(("10.254.254.254", 1))  # nothing is sent; this just picks a route
        found.append(probe.getsockname()[0])
        probe.close()
    except OSError:
        pass
    try:
        for info in socket.getaddrinfo(socket.gethostname(), None, socket.AF_INET):
            address = info[4][0]
            if address not in found:
                found.append(address)
    except OSError:
        pass
    found = [a for a in found if not a.startswith("127.")]
    return found or ["127.0.0.1"]


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = dict(http.server.SimpleHTTPRequestHandler.extensions_map)
    extensions_map[".html"] = "text/html; charset=utf-8"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=HERE, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def log_message(self, fmt, *args):
        try:
            if self.command == "GET" and self.path.split("?")[0] in ("/", "/index.html"):
                print("  A phone opened the game: " + self.client_address[0], flush=True)
        except Exception:
            pass  # never let logging break a request


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def main():
    server = None
    for port in range(FIRST_PORT, FIRST_PORT + 20):
        try:
            server = Server(("0.0.0.0", port), Handler)
            break
        except OSError:
            continue
    if server is None:
        sys.exit("No free port found near {}. Try: python3 serve.py 9000".format(FIRST_PORT))

    port = server.server_address[1]
    addresses = lan_addresses()
    play = "http://{}:{}/".format(addresses[0], port)
    print("")
    print("Guess the Kopitiam Drink is running on this laptop.")
    print("  Players open:   " + play)
    for extra in addresses[1:]:
        print("  (or try        http://{}:{}/ )".format(extra, port))
    print("  QR screen:      " + play + "#qr   (opening it in your browser now)")
    print("")
    print("If phones can't open it: allow Python through the firewall when asked,")
    print("check the phones are on the same Wi-Fi, and turn off mobile data on")
    print("Android phones for a moment. Press Ctrl+C to stop.")
    print("", flush=True)
    try:
        webbrowser.open(play + "#qr")
    except Exception:
        pass
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
