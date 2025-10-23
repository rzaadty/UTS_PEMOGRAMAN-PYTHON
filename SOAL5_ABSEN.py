import os
import csv
import json
import logging

# Setup logging sederhana
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

folder = "data"
csv_file = os.path.join(folder, "presensi.csv")
json_file = os.path.join(folder, "ringkasan.json")

# 1) Buat folder 'data' jika belum ada
try:
    if not os.path.exists(folder):
        os.makedirs(folder)
        logging.info(f"Folder '{folder}' berhasil dibuat.")
    else:
        logging.info(f"Folder '{folder}' sudah ada.")
except Exception as e:
    logging.error(f"Gagal membuat folder '{folder}': {e}")

# 2) Baca data CSV yang sudah ada
data_presensi = []
try:
    if os.path.exists(csv_file):
        with open(csv_file, mode="r", newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # convert dari string list ke list int jika kolom hadir_uts berisi "0,1,1" misal
                if row["hadir_uts"]:
                    row["hadir_uts"] = [int(x) for x in row["hadir_uts"].split(",")]
                else:
                    row["hadir_uts"] = []
                data_presensi.append(row)
        logging.info("Data CSV berhasil dibaca.")
    else:
        logging.info("Belum ada data presensi sebelumnya.")
except Exception as e:
    logging.error(f"Gagal membaca CSV: {e}")

# 3) Menu tambah/edit presensi
while True:
    print("\nMenu:")
    print("1. Tambah mahasiswa baru")
    print("2. Edit presensi mahasiswa")
    print("3. Selesai input")
    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == "1":
        nim = input("NIM: ")
        if any(d["nim"] == nim for d in data_presensi):
            print("NIM sudah ada, gunakan menu edit untuk menambahkan presensi.")
        else:
            nama = input("Nama: ")
            hadir = []
            while True:
                h = input("Hadir UTS (0=Tidak hadir, 1=Hadir, tekan Enter untuk selesai): ")
                if h == "":
                    break
                elif h in ("0", "1"):
                    hadir.append(int(h))
                else:
                    print("Input tidak valid, masukkan 0 atau 1 atau Enter untuk selesai.")
            data_presensi.append({"nim": nim, "nama": nama, "hadir_uts": hadir})
            logging.info(f"Mahasiswa {nama} berhasil ditambahkan.")

    elif pilihan == "2":
        if not data_presensi:
            print("Belum ada data mahasiswa. Tambahkan mahasiswa dulu.")
            continue
        print("Daftar mahasiswa:")
        for idx, d in enumerate(data_presensi, start=1):
            hadir_count = d["hadir_uts"].count(1)
            tidak_hadir_count = d["hadir_uts"].count(0)
            print(f"{idx}. {d['nim']} | {d['nama']} | Hadir: {hadir_count}, Tidak hadir: {tidak_hadir_count}")
        nim_edit = input("Masukkan NIM mahasiswa yang ingin ditambahkan presensi: ")
        found = False
        for d in data_presensi:
            if d["nim"] == nim_edit:
                found = True
                while True:
                    h = input("Hadir UTS baru (0=Tidak hadir, 1=Hadir, tekan Enter untuk selesai): ")
                    if h == "":
                        break
                    elif h in ("0", "1"):
                        d["hadir_uts"].append(int(h))
                        logging.info(f"Presensi baru untuk {d['nama']} ditambahkan.")
                    else:
                        print("Input tidak valid, masukkan 0 atau 1 atau Enter untuk selesai.")
                break
        if not found:
            print("NIM tidak ditemukan.")

    elif pilihan == "3":
        break
    else:
        print("Pilihan tidak valid.")

# 4) Tulis CSV (simpan list hadir_uts sebagai string '0,1,1')
try:
    with open(csv_file, mode="w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["nim", "nama", "hadir_uts"])
        writer.writeheader()
        for d in data_presensi:
            hadir_str = ",".join(str(x) for x in d["hadir_uts"])
            writer.writerow({"nim": d["nim"], "nama": d["nama"], "hadir_uts": hadir_str})
    logging.info(f"CSV '{csv_file}' berhasil diperbarui.")
except Exception as e:
    logging.error(f"Gagal menulis CSV: {e}")

# 5) Buat JSON ringkasan per siswa
try:
    total_mahasiswa = len(data_presensi)
    total_hadir_global = sum(d["hadir_uts"].count(1) for d in data_presensi)
    total_tidak_hadir_global = sum(d["hadir_uts"].count(0) for d in data_presensi)
    ringkasan_per_siswa = []

    for d in data_presensi:
        jumlah_hadir = d["hadir_uts"].count(1)
        jumlah_tidak_hadir = d["hadir_uts"].count(0)
        total_sesi = len(d["hadir_uts"])
        persentase = (jumlah_hadir / total_sesi * 100) if total_sesi > 0 else 0
        ringkasan_per_siswa.append({
            "nim": d["nim"],
            "nama": d["nama"],
            "jumlah_hadir": jumlah_hadir,
            "jumlah_tidak_hadir": jumlah_tidak_hadir,
            "persentase_hadir": persentase
        })

    ringkasan = {
        "total_mahasiswa": total_mahasiswa,
        "total_hadir_global": total_hadir_global,
        "total_tidak_hadir_global": total_tidak_hadir_global,
        "detail_per_siswa": ringkasan_per_siswa
    }

    with open(json_file, "w") as f:
        json.dump(ringkasan, f, indent=4)
    logging.info(f"Ringkasan JSON '{json_file}' berhasil dibuat.")
except Exception as e:
    logging.error(f"Gagal menulis JSON: {e}")

# 6) Tampilkan ringkasan akhir
print("\n=== Ringkasan Kehadiran ===")
print(f"Total mahasiswa: {total_mahasiswa}")
print(f"Total hadir (global): {total_hadir_global}")
print(f"Total tidak hadir (global): {total_tidak_hadir_global}")
print("\nDetail per siswa:")
for siswa in ringkasan_per_siswa:
    print(f"{siswa['nim']} | {siswa['nama']} | Hadir: {siswa['jumlah_hadir']} | Tidak hadir: {siswa['jumlah_tidak_hadir']} | Persentase: {siswa['persentase_hadir']:.2f}%")
