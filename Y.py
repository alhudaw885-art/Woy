import requests
import os
from dotenv import load_dotenv

# Memuat data dari file .env (rahasia)
load_dotenv()

# Mengambil API KEY dari environment variable, bukan ditulis langsung
API_KEY = os.getenv("INDOSMM_API_KEY")
API_URL = "https://indosmm.id/api/v2"

def cek_saldo():
    if not API_KEY:
        return "Error: API Key tidak ditemukan di file .env"
    
    data = {
        'key': API_KEY,
        'action': 'balance'
    }
    try:
        response = requests.post(API_URL, data=data, timeout=10)
        hasil = response.json()
        return hasil.get('balance', "Gagal")
    except:
        return "Error Koneksi"

def kirim_order(link):
    data = {
        'key': API_KEY,
        'action': 'add',
        'service': '5622',
        'link': link,
        'quantity': 1000
    }
    try:
        res = requests.post(API_URL, data=data)
        return res.json()
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    print(f"Saldo Akun: {cek_saldo()}")
    target = input("Masukkan Link TikTok: ")
    if target:
        print(kirim_order(target))
