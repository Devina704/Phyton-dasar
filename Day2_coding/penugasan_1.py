#fungsi untuk menghitung rata-rata dari sejumlah angka
def hitung_rata_rata(angka):
    total = sum(angka)
    rata_rata = total / len(angka)
    return rata_rata
    
#fungsi untuk mandapatkan input angka dari pengguna
def input_angka():
    angka = []
    while True:
        try:
            bilangan = float(input("masukan angka (0 untuk mengakhiri): "))
            if bilangan == 0:
                break
            angka.append(bilangan)
        except valueError:
            print("masukan angka yang valid.")
    return angka

#program utama
if __name__ == "__main__":
    print("program menghitung rata-rata")
    daftar_angka = input_angka()
    
    if daftar_angka:
        rata_rata = hitung_rata_rata(daftar_angka)
        print(f"rata-rata dari angka-angka yang dimasukan adalah: {rata_rata:.2f}")
    else:
        print("tidak ada angka yang dimasukan.")