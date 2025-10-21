#Studi kasus: Prodi ingin menampilkan jadwal per hari. 
def jadwal_hari(hari):
    """
    Menampilkan jadwal kuliah berdasarkan hari.
    """
# menyimpan daftar jadwal dalam bentuk list dua dimensi, berisi pasangan [hari, mata kuliah].
    jadwal = [
        ["Senin", "Algoritma dan Pemrograman"],
        ["Selasa", "Struktur Data"],
        ["Rabu", "Basis Data"],
        ["Kamis", "Pemrograman Web"],
        ["Jumat", "Jaringan Komputer"]
    ]

    for item in jadwal:
        if item[0].lower() == hari.lower():
            return f"Jadwal hari {hari}: {item[1]}"
    return "Hari tidak ditemukan."

# menulis 1 kalimat pencarian untuk mengecek satu persatu isi list
# === Pemanggilan lewat input terminal ===
hari_input = input("Masukkan nama hari: ")
print(jadwal_hari(hari_input))