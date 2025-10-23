def hitung_ongkir(berat_kg, kota, asuransi=False):
    """
    Menghitung total ongkir berdasarkan kota tujuan, berat, dan opsi asuransi.
    """
    tarif_dasar = {
        "Jakarta": 10000,
        "Bandung": 12000,
        "Surabaya": 15000,
        "Yogyakarta": 13000,
        "Medan": 18000
    }

    if kota not in tarif_dasar:
        return f"Kota {kota} belum tersedia di layanan RapidSend."

    total = tarif_dasar[kota] + (2000 * berat_kg)
    if asuransi:
        total += 3000

    return total


# Contoh pemanggilan fungsi
print(hitung_ongkir(2, "Jakarta"))          # Tanpa asuransi
print(hitung_ongkir(5, "Surabaya", True))   # Dengan asuransi
