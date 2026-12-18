from http.server import BaseHTTPRequestHandler
import json, os
class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        data={"kelas":"10 AKL","level":"1","materi":"sabar"}
        if os.path.exists('/tmp/config.json'):
            try:
                with open('/tmp/config.json') as f: data=json.load(f)
            except: pass
        self.send_response(200); self.send_header('Content-type','application/json'); self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    def do_POST(self):
        length=int(self.headers.get('Content-Length',0))
        body=self.rfile.read(length)
        try:
            d=json.loads(body)
            with open('/tmp/config.json','w') as f: json.dump(d,f)
        except: pass
        self.send_response(200); self.send_header('Content-type','application/json'); self.end_headers()
        self.wfile.write(json.dumps({"ok":True}).encode())
