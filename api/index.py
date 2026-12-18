from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json

# Kata kunci untuk tiap materi
KUNCI = {
    "sabar": ["sabar", "syukur", "tawakal", "menahan", "ikhlas", "allah", "berusaha"],
    "tauhid": ["rububiyah", "uluhiyah", "mencipta", "menyembah", "allah", "dukun", "syirik"],
    "riya": ["riya", "niat", "pamer", "takabur", "ikhlas", "allah", "hati"],
    "pemimpin": ["amanah", "jujur", "adil", "tanggung jawab", "shiddiq", "fathanah", "pemimpin"]
}

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        materi = query.get("materi", ["sabar"])[0]
        jawaban = query.get("jawaban", [""])[0].lower()
        level = query.get("level", ["3"])[0]

        kunci = KUNCI.get(materi, [])
        ketemu = [k for k in kunci if k in jawaban]
        # Nilai dasar dari jumlah kata kunci + panjang jawaban
        nilai = 40 + len(ketemu) * 8 + min(20, len(jawaban) // 50)
        nilai = min(100, nilai)

        if nilai >= 90:
            feedback = "MasyaAllah, jawabanmu lengkap! Sudah ada definisi, contoh, dan sikap. Pertahankan!"
            saran = "Tambahkan dalil Al-Quran / Hadits biar nilainya 100."
        elif nilai >= 70:
            feedback = f"Bagus! Kamu sudah menyebut {len(ketemu)} kata kunci: {', '.join(ketemu)}. Sudah paham materinya."
            saran = "Lengkapi lagi. Tambahkan contoh dalam kehidupan sehari-hari dan dalilnya."
        elif nilai >= 50:
            feedback = "Cukup, tapi masih kurang lengkap. Kamu baru menyebut sedikit kata kunci."
            saran = "Coba jawab: Apa definisinya? Apa contohnya? Bagaimana sikapmu? Jawab 3 itu."
        else:
            feedback = "Maaf, jawaban masih terlalu pendek / belum mengarah ke materi. Coba baca soal lagi ya."
            saran = "Tulis minimal 3 kalimat: definisi, contoh, dan sikapmu."

        self.send_response(200)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"nilai": nilai, "feedback": feedback, "saran": saran}).encode())
