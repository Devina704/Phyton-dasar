#definisikan kelas dasar Vehicle
class Vehicle:
    def __init__(self, merk, tahun, warna):
        self.merk = merk
        self.tahun = tahun
        self.warna = warna
        
    def tampilkan_info(self):
        print(f"merk: {self.merk}")Z
        print(f"tahun: {self.tahun}")
        print(f"warna: {self.warna}")
        
#definisikan kelas turunan car yang mewarisi dari Vehicle
class Car(Vehicle):
    def __init__(self, merk, tahun, warna, model):
        #panggil konstruktor kelas dasar
        super().__init__(merk, tahun, warna)
        self.model = model
        
    def tampilkan_info(self):
        #panggil metode kelas dasar untuk menampilkan info kendaraan
        super().tampilkan_info()
        print(f"model: {self.model}")
        
#program utama
if __name__ == "__main__":
    car = Car("toyota", 2022, "merah", "camry")
    
    print("info kendaraan:")
    car.tampilkan_info()