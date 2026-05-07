"""
Servidor local para el proyecto.
Ejecutar: python server.py
Luego abrir: http://localhost:8000
"""
import http.server
import webbrowser
import threading
import os

PORT = 8000
os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()
    def log_message(self, fmt, *args):
        print(f"  [{self.address_string()}] {fmt % args}")

print("=" * 45)
print("  Heart Disease Classifier — Servidor")
print("=" * 45)
print(f"\n  URL: http://localhost:{PORT}")
print("  Presiona Ctrl+C para detener\n")

threading.Timer(1.2, lambda: webbrowser.open(f'http://localhost:{PORT}')).start()

with http.server.HTTPServer(('', PORT), Handler) as httpd:
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n  Servidor detenido.")
