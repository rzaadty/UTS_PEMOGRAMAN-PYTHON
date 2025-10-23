# Data jadwal per hari (contoh)
jadwal = {
    "Senin": ["Matematika", "Fisika", "Bahasa Inggris"],
    "Selasa": ["Kimia", "Biologi", "Pemrograman"],
    "Rabu": ["Sejarah", "Ekonomi", "Olahraga"],
    "Kamis": ["Pemrograman", "Bahasa Inggris", "Fisika"],
    "Jumat": ["Matematika", "Kimia", "Olahraga"]
}

def jadwal_hari(hari):
    """
    Menampilkan jadwal mata kuliah untuk hari tertentu.
    Pencarian dilakukan dengan mengecek satu per satu isi list hari yang tersedia.
    """
    # normalisasi input supaya case-insensitive
    hari = hari.capitalize()
    
    if hari in jadwal:
        return jadwal[hari]
    else:
        return "Hari tidak tersedia."

# Contoh pemanggilan
hari_input = input("Masukkan nama hari: ")
print(f"Jadwal {hari_input}: {jadwal_hari(hari_input)}")
