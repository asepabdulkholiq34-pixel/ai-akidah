from http.server import BaseHTTPRequestHandler
import json, os
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data=[]
        if os.path.exists('/tmp/nilai.json'):
            try:
                with open('/tmp/nilai.json') as f: data=json.load(f)
            except: data=[]
        self.send_response(200); self.send_header('Content-type','application/json'); self.end_headers()
        self.wfile.write(json.dumps(data).encode())
