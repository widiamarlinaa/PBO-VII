class PerpusItem:
    def __init__(self, judul, subjek):
        self.judul = judul
        self.subjek = subjek
    
    def LokasiPenyimpanan(self):
        print("Lokasi Penyimpanan belum diimplementasikan.")
    
    def info(self):
        print("Info : ", self.judul)
    
    
class Katalog:
    def cari(self, judul):
        print("Mencari item dengan judul:", )
        
class Mengambil:
    def __init__(self, perpusitem, katalog):
        self.perpusitem = perpusitem
        self.katalog = katalog
    
    
class DVD(PerpusItem):
    def __init__(self, judul, subjek, aktor, genre):
        super().__init__(judul, subjek)
        self.aktor = aktor
        self.genre = genre
        
class Majalah(PerpusItem):
    def __init__(self, judul, subjek, volume, issue):
        super().__init__(judul, subjek)
        self.volume = volume
        self.issue = issue
        
class Buku(PerpusItem):
    def __init__(self, judul, subjek, isbn, pengarangs, jmlhal, ukuran):
        super().__init__(judul, subjek)
        self.isbn = isbn
        self.pengarangs = pengarangs
        self.jmlhal = jmlhal
        self.ukuran = ukuran
        
class Pengarang:
    def __init__(self, nama):
        self.nama = nama
        
    def info(self):
        print("Informasi Pengarang:", self.nama)
    
    def cari(self, judul):
        print(f"Mencari karya oleh pengarang {self.nama} dengan judul {judul}.")
        
class Ambil:
    def __init__(self, buku, pengarang):
        self.buku = buku
        self.pengarang = pengarang
        
        
#membuat objek perpus
obj_perpus = PerpusItem("Laskar Pelangi", "Cerita Fiksi")

#Objek katalog
obj_katalog = Katalog()

#objek mengambil
mengambil = Mengambil(obj_perpus, obj_katalog)

#objek dvd
obj_dvd = DVD("Harry Potter", "Cerita Fiksi", "J.K Rowling", "Fantasi")

#objek majalah
obj_majalah = Majalah("Bobo", "Dongeng Anak", "volume 5", "Issue 2")

#objek buku
obj_buku = Buku("Max Havelaar", "Novel", 998943, "Multatuli", 580, "20,5 x 12,8")

#objek pengarang
obj_pengarang = Pengarang("Multatuli")

#objek ambil
ambil = Ambil(obj_buku, obj_pengarang)

obj_perpus.info()
obj_perpus.LokasiPenyimpanan()
obj_katalog.cari("Novel")
obj_pengarang.info()
obj_pengarang.cari("Max Havelaar")