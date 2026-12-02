# ============================================================
#  PERAN 4: Ekspor / Impor File, Error Handling & Laporan
# ============================================================
#  (Bagian dari program utama — digabungkan ke file utama, tidak dijalankan sendiri)
def simpan_csv():
    nama_file = input("\nNama file untuk menyimpan (cth: nilai.csv): ").strip()
    try:
        with open(nama_file, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["nis", "nama", "tugas", "uts", "uas"])
            for s in data_siswa:
                writer.writerow([s["nis"], s["nama"], s["tugas"],
                                 s["uts"], s["uas"]])
        print(f"{len(data_siswa)} data berhasil disimpan ke {nama_file}")
    except OSError as e:
        print(f"Gagal menyimpan file: {e}")


def muat_csv():
    nama_file = input("\nNama file yang dimuat (cth: nilai.csv): ").strip()
    try:
        with open(nama_file, "r") as f:
            reader = csv.DictReader(f)
            data_siswa.clear()
            for baris in reader:
                tugas = float(baris["tugas"])
                uts = float(baris["uts"])
                uas = float(baris["uas"])
                na = hitung_nilai_akhir(tugas, uts, uas)
                data_siswa.append({
                    "nis": baris["nis"],
                    "nama": baris["nama"],
                    "tugas": tugas,
                    "uts": uts,
                    "uas": uas,
                    "nilai_akhir": na,
                    "predikat": tentukan_predikat(na),
                    "status": status_kelulusan(na),
                })
        print(f"{len(data_siswa)} data berhasil dimuat dari {nama_file}")
    except FileNotFoundError:
        print("File tidak ditemukan.")
    except (ValueError, KeyError):
        print("Format file tidak sesuai.")


