while True:
    nilai = int(input("Masukkan nilai siswa: "))

    if nilai >= 75:
        print("Tuntas")
        break
    else:
        ulang = input("Apakah ingin mengulang? (Ya/Tidak): ")

        if ulang.lower() != "ya":
            print("Tidak Tuntas")
            break
