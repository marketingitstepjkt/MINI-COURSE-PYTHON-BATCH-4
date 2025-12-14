# Percabangan kita gunakan untuk membuat keputusan
# Program akan menjalankan kode yang sesuai kriteria

# Contoh if sederhana
nilai_siswa = 80

if nilai_siswa > 75:
    print("Selamat kamu lulus")

# Contoh if - else
umur = 16

if umur >= 17:
    print("Kamu sudah dewasa, punya KTP")
else:
    print("Kamu belom dewasa, belom punya KTP")

# Contoh if - elif - else. Kondisi banyak
temperature = 20

if temperature <= 20:
    print("Dingin")
elif temperature <= 30:
    print("Cukup")
elif temperature >= 31:
    print("Panas")
else:
    print("Program error")