# Class Induk
class FashionItem:
    def __init__(self, brand):
        self.brand = brand
        self._price = 0.0  # Atribut dengan akses modifier protected

    def set_price(self, price):
        self._price = price

    def get_price(self):
        return self._price
    
    def display_info(self):
        print(f"Brand: {self.brand}")

# Anak Class 1: Accessories (inheritance dari Fashion)
class Accessories(FashionItem):
    def __init__(self, brand, acc_type, acc_size, material):
        super().__init__(brand)
        self.material = material
        self.acc_type = acc_type
        self.acc_size = acc_size

    def set_material(self, material):
        self.material = material

    def display_info(self):  # Polimorfisme (overriding method display_details)
        print(f"Brand: {self.brand}, Type: {self.acc_type}, Size: {self.acc_size}, Material: {self.material}")

# Anak Class 2: Shoes
class Shoes(FashionItem):
    def __init__(self, brand, style, shoes_size):
        super().__init__(brand)
        self.style = style
        self.shoes_size = shoes_size

    def display_info(self):
        print(f"Brand: {self.brand}, Style: {self.style}, Size: {self.shoes_size}")

    def calculate_discount(self, discount_rate):
        discounted_price = self.get_price() - (self.get_price() * discount_rate)
        return discounted_price

# Class Anak dari Accessories
class Jewelry(Accessories):
    def __init__(self, brand, acc_type, size, material, jewelry_type):
        super().__init__(brand, acc_type, size, material)
        self.jewelry_type = jewelry_type 

    def get_jewelry_type(self):
        return self.jewelry_type

    def set_jewelry_type(self, jewelry_type):
        self.jewelry_type = jewelry_type

    def display_info(self):
        super().display_info()

# Fungsi untuk mengonversi total harga barang
def harga_barang(barang):
    harga = "Rp {:,.2f}".format(barang)
    return harga

# Transaksi Pembelian
def main():
    # Inisialisasi barang
    shoes = Shoes("Nike", "Sneakers", 42)
    shoes.set_price(1000000)  

    jewelry = Jewelry("Tiffany", "Necklace", "Medium", "Gold", "Necklace")
    jewelry.set_price(2000000)

    accessories = Accessories("Chanel", "Handbag", "Medium", "Leather")
    accessories.set_price(1500000)

    # Menghitung total harga setelah diskon
    total_price = shoes.calculate_discount(0.1) + jewelry.get_price() + accessories.get_price()

    # Menampilkan informasi barang  
    print("Barang yang dibeli:")
    shoes.display_info()
    jewelry.display_info()
    accessories.display_info()

    # Contoh penggunaan percabangan
    if total_price > 4000000:
        print("Anda mendapatkan diskon tambahan!")
    else:
        print("Belanja Anda tidak memenuhi syarat untuk diskon tambahan.")

    print(f"Total harga setelah diskon: {harga_barang(total_price)}")

# Memanggil fungsi main
main()
