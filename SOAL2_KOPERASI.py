# Program Koperasi: Analisis Setoran Mingguan

# Inisialisasi daftar untuk menyimpan setoran
setoran = []

# Loop untuk meminta 3 input
for i in range(1, 4):
    nilai = input(f"Masukkan setoran ke-{i}: ")
    
    # Cek apakah input 'O' (tidak valid)
    if nilai.upper() == '0':
        print("Input tidak valid!")
        exit()  # hentikan program
    
    # Cek apakah input bisa diubah jadi angka
    try:
        jumlah = float(nilai)
        setoran.append(jumlah)
    except ValueError:
        print("Input tidak valid!")
        exit()

# Hitung total setoran
total = sum(setoran)
print(f"Total setoran: {total}")

# Analisis jumlah setoran
if total < 300000:
    print("Rendah")
elif total < 600000:
    print("Sedang")
else:
    print("Tinggi")
