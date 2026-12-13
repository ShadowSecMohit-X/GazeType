from http.server import BaseHTTPRequestHandler, HTTPServer
import subprocess
import sys

TARGET_SCRIPT = "app.py"
proc = None


class Handler(BaseHTTPRequestHandler):
    def _set_headers(self, code=200):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_OPTIONS(self):
        self._set_headers(204)

    def do_POST(self):
        global proc
        if self.path == "/start-camera":
            if proc is None or proc.poll() is not None:
                proc = subprocess.Popen([sys.executable, TARGET_SCRIPT])
                self._set_headers(200)
                self.wfile.write(b'{"status":"started","script":"app.py"}')
            else:
                self._set_headers(200)
                self.wfile.write(b'{"status":"already_running","script":"app.py"}')
        else:
            self._set_headers(404)
            self.wfile.write(b'{"error":"not_found"}')

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    print(f"GazeType Bridge active -> launching {TARGET_SCRIPT} on Start Camera")
    HTTPServer(("127.0.0.1", 5050), Handler).serve_forever()