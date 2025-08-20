import http.server
import socketserver
import webbrowser
import sys

PORT = 8000

if __name__ == "__main__":
    url = "http://localhost:{}".format(PORT)
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"Serving at {url}")
        if '--url' in sys.argv:
            webbrowser.open(url)
        httpd.serve_forever()
