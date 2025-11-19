# Program menu nama

daftar_nama = []

while True:
    print("\n===== MENU =====")
    print("1. Tambah nama")
    print("2. Hapus nama")
    print("3. Tampilkan semua nama")
    print("4. Keluar")

    pilihan = input("Pilih menu (1-4): ")

    # 1. Tambah nama
    if pilihan == "1":
        nama = input("Masukkan nama yang ingin ditambahkan: ")
        daftar_nama.append(nama)
        print(f"Nama '{nama}' berhasil ditambahkan.")

    # 2. Hapus nama
    elif pilihan == "2":
        nama = input("Masukkan nama yang ingin dihapus: ")
        if nama in daftar_nama:
            daftar_nama.remove(nama)
            print(f"Nama '{nama}' berhasil dihapus.")
        else:
            print(f"Nama '{nama}' tidak ditemukan.")

    # 3. Tampilkan semua nama
    elif pilihan == "3":
        print("\n---- Daftar Nama ----")
        if len(daftar_nama) == 0:
            print("<kosong>")
        else:
            for i, n in enumerate(daftar_nama, start=1):
                print(f"{i}. {n}")

    # 4. Keluar
    elif pilihan == "4":
        print("Program selesai. Terima kasih!")
        break

    # Jika input tidak valid
    else:
        print("Pilihan tidak valid. Silakan masukkan angka 1-4.")