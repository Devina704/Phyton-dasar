# Persegi
s = int(input("Masukkan sisi persegi: "))
kel_persegi = 4 * s
luas_persegi = s * s
print("Keliling persegi:", kel_persegi)
print("Luas persegi:", luas_persegi)

# Persegi Panjang
p = int(input("Masukkan panjang: "))
l = int(input("Masukkan lebar: "))
kel_pp = 2 * (p + l)
luas_pp = p * l
print("Keliling persegi panjang:", kel_pp)
print("Luas persegi panjang:", luas_pp)

# Trapesium
a = int(input("Masukkan sisi atas: "))
b = int(input("Masukkan sisi bawah: "))
t = int(input("Masukkan tinggi: "))
sisi_miring = int(input("Masukkan sisi miring: "))
luas_trap = 0.5 * (a + b) * t
kel_trap = a + b + t + sisi_miring
print("Luas trapesium:", luas_trap)
print("Keliling trapesium:", kel_trap)
