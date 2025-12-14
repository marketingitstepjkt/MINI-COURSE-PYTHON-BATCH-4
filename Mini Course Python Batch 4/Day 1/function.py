# Blok kode yang bisa dipanggil berkali-kali
# Kata kuncinya 'def' lalu buat nama functionnya

# Fungsi tanpa paramater
def sapa_user():
    print("Halo selamat datang di kelas Python")

sapa_user()

# Fungsi dengan paramater
def sapa_nama(nama: str):
    print("Halo", nama)

sapa_nama("Bayu")

def penjumlahan(angka_kesatu: int, angka_kedua: int):
    hasil = angka_kesatu + angka_kedua
    print(hasil)

penjumlahan(10, 5)
