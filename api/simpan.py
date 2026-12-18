from http.server import BaseHTTPRequestHandler
import json
# Untuk demo: simpan di memori Vercel (sementara). Untuk permanen, pakai Firebase.
DATA = []
class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length)
        try:
            d = json.loads(body)
            DATA.append(d)
            # Simpan ke file sementara
            with open('/tmp/nilai.json','w') as f:
                json.dump(DATA, f)
        except: pass
        self.send_response(200); self.send_header('Content-type','application/json'); self.end_headers()
        self.wfile.write(json.dumps({"ok": True}).encode())
