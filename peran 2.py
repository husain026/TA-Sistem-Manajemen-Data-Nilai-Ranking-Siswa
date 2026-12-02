def statistik_kelas():
    if not data_siswa:
        print("\nBelum ada data untuk dihitung statistiknya.")
        return
    total = 0
    tertinggi = data_siswa[0]
    terendah = data_siswa[0]
    jumlah_lulus = 0

    for s in data_siswa:
        total += s["nilai_akhir"]
        if s["nilai_akhir"] > tertinggi["nilai_akhir"]:
            tertinggi = s
        if s["nilai_akhir"] < terendah["nilai_akhir"]:
            terendah = s
        if s["status"] == "Lulus":
            jumlah_lulus += 1

    rata_rata = total / len(data_siswa)
    print("\n===== STATISTIK KELAS =====")
    print(f"Jumlah siswa      : {len(data_siswa)}")
    print(f"Rata-rata kelas   : {rata_rata:.2f}")
    print(f"Nilai tertinggi   : {tertinggi['nilai_akhir']:.2f} "
          f"({tertinggi['nama']})")
    print(f"Nilai terendah    : {terendah['nilai_akhir']:.2f} "
          f"({terendah['nama']})")
    print(f"Lulus             : {jumlah_lulus} siswa")
    print(f"Tidak lulus       : {len(data_siswa) - jumlah_lulus} siswa")

