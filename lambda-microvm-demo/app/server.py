"""Tiny HTTP server that runs inside the MicroVM and executes whatever it is sent."""
import json
import os
import subprocess
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# Import everything up front: after the demo wipes the disk, nothing new can be loaded
if os.environ.get("INSIDE_MICROVM") != "1":
    sys.exit("This server runs any command it receives. It only starts inside the MicroVM.")

STARTED = time.time()
NOTES = []  # lives in memory only


class Handler(BaseHTTPRequestHandler):
    def reply(self, data):
        body = json.dumps(data).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def status(self):
        # Uses Python only, so it still works when /bin is gone
        return {
            "root_folder": sorted(os.listdir("/")),
            "ls_exists": os.path.exists("/bin/ls"),
            "bash_exists": os.path.exists("/bin/bash"),
            "notes_in_memory": NOTES,
            "process_id": os.getpid(),
            "seconds_since_start": round(time.time() - STARTED),
        }

    def do_GET(self):
        self.reply(self.status())

    def do_POST(self):
        raw = self.rfile.read(int(self.headers.get("Content-Length") or 0))

        # Lambda calls this during the image build, before taking the snapshot
        if self.path == "/aws/lambda-microvms/runtime/v1/ready":
            return self.reply({})

        data = json.loads(raw or b"{}")
        if self.path == "/remember":
            NOTES.append(data["note"])
            return self.reply(self.status())

        if self.path == "/run":
            try:
                done = subprocess.run(
                    ["bash", "-c", data["command"]],
                    capture_output=True, text=True, errors="replace", timeout=45,
                )
                return self.reply(
                    {"exit_code": done.returncode, "stdout": done.stdout[-2000:], "stderr": done.stderr[-600:]}
                )
            except (OSError, subprocess.TimeoutExpired) as error:
                return self.reply({"exit_code": None, "stdout": "", "stderr": str(error)})

        self.send_error(404)


ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
