import math

#definisikan kelas dasar shape
class Shape:
    def hitung_luas(self):
        pass
    
#definisikan kelas turunan square yang mewarisi dari shape
class Square(Shape):
    def __init__(self, sisi):
        self.sisi = sisi
        
    def hitung_luas(self):
        return self.sisi ** 2
    
#definisikan kelas turunan circle yang mewarisi dari shape
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
        
    def hitung_luas(self):
        return math.pi * self.radius ** 2
    
#definisikan kelas turunan triangle yang mewarisi dari shape
class Triangle(Shape):
    def __init__(self, alas, tinggi):
        self.alas = alas
        self.tinggi = tinggi
        
    def hitung_luas(self):
        return 0.5 * self.alas * self.tinggi
    
#program utama
if __name__ == "__main__":
    bentuk1 = Square(5)
    bentuk2 = Circle(3)
    bentuk3 = Triangle(4, 6)
    
    daftar_bentuk = [bentuk1, bentuk2, bentuk3]
    
    for bentuk in daftar_bentuk:
        luas = bentuk.hitung_luas()
        if isinstance(bentuk, Square):
            print(f"luas persegi: {luas}")
        elif isinstance(bentuk, Circle):
            print(f"luas lingkaran: {luas}")
        elif isinstance(bentuk, Triangle):
            print(f"luas segitiga: {luas}")