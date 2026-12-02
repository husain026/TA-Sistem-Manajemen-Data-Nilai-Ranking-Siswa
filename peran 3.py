# ============================================================
#  PERAN 3: Sorting Peringkat & Searching
# ============================================================
#  (Bagian dari program utama — digabungkan ke file utama, tidak dijalankan sendiri)
def bubble_sort_nilai(daftar):
    """Mengurutkan salinan daftar dari nilai akhir tertinggi ke terendah."""
    hasil = daftar[:]
    n = len(hasil)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if hasil[j]["nilai_akhir"] < hasil[j + 1]["nilai_akhir"]:
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
    return hasil


def bubble_sort_nama(daftar):
    """Mengurutkan salinan daftar berdasarkan abjad nama (A-Z)."""
    hasil = daftar[:]
    n = len(hasil)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if hasil[j]["nama"].lower() > hasil[j + 1]["nama"].lower():
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
    return hasil


def tampilkan_ranking():
    if not data_siswa:
        print("\nBelum ada data.")
        return
    peringkat = bubble_sort_nilai(data_siswa)
    print("\n===== PERINGKAT KELAS =====")
    print(f"{'Rank':<6}{'NIS':<10}{'Nama':<22}{'Nilai Akhir':>12}  Predikat")
    print("-" * 60)
    for i, s in enumerate(peringkat, start=1):
        print(f"{i:<6}{s['nis']:<10}{s['nama']:<22}"
              f"{s['nilai_akhir']:>12.2f}  {s['predikat']}")


def cari_data():
    if not data_siswa:
        print("\nBelum ada data.")
        return
    kata = input("\nMasukkan NIS atau nama yang dicari: ").strip().lower()
    ditemukan = []
    for s in data_siswa:  # linear search
        if s["nis"].lower() == kata or kata in s["nama"].lower():
            ditemukan.append(s)
    if ditemukan:
        tampilkan_data(ditemukan, "HASIL PENCARIAN")
    else:
        print("Data tidak ditemukan.")


