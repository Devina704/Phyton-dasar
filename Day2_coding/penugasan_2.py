#definisikan kelas contact
class Contact:
    def __init__(self, nama, nomor_telepon, email):
        self.nama = nama
        self.nomor_telepon = nomor_telepon
        self.email = email
        
    def tampilkan_info(self):
        print(f"nama: {self.nama}")
        print(f"nomor telepon: {self.nomor_telepon}")
        print(f"email: {self.email}")
        print()
        
#definisikan kelas addressbook untuk mengelola daftar kontak
class AddressBook:
    def __init__(self):
        self.daftar_kontak = []
        
    def tambah_kontak(self, kontak):
        self.daftar_kontak.append(kontak)
        
    def tampilkan_semua_kontak(self):
        print("daftar kontak")
        for kontak in self.daftar_kontak:
            kontak.tampilkan_info()
            
#program utama
if __name__ == "__main__":
    address_book = AddressBook()
    
    while True:
        print("menu:")
        print("1. tambah kontak")
        print("2. tampilkan semua kontak")
        print("3. keluar")
        
        pilihan = input("pilih menu (1/2/3):")
        
        if pilihan == "1":
            nama = input("nama: ")
            nomor_telepon = input("nomor telepon: ")
            email = input("email: ")
            kontak_baru = Contact(nama, nomor_telepon, email)
            address_book.tambah_kontak(kontak_baru)
        elif pilihan == "2":
            address_book.tampilkan_semua_kontak()
        elif pilihan == "3":
            break
        else:
            print("pilihan tidak valid. silahkan pilih menu yang benar.")