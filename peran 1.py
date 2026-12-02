data_siswa = []


def input_data():
    while True:
        print("\n=== INPUT DATA ===")
        nama = input("Nama  : ")
        kelas = input("Kelas : ")

        while True:
            try:
                nilai = float(input("Nilai : "))
                break
            except ValueError:
                print("Nilai harus berupa angka!")

        data_siswa.append({"nama": nama, "kelas": kelas, "nilai": nilai})
        print("Data berhasil ditambahkan.")

        print("\n1. Tambah data lagi")
        print("2. Close (kembali ke menu)")
        pilihan = input("Pilih: ")

        if pilihan == "1":
            continue
        elif pilihan == "2":
            break
        else:
            print("Pilihan tidak valid, kembali ke menu.")
            break


def menu():
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Input data")

        print("0. Keluar")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            input_data()
        elif pilihan == "0":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid!")


menu()