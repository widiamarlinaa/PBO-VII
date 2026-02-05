import mysql.connector

# Koneksi ke server MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",  
    password="",  
    database="5220411233"
)

cursor = conn.cursor()

# Buat tabel jewelry
cursor.execute("""
    CREATE TABLE IF NOT EXISTS jewelry (
        id INT AUTO_INCREMENT PRIMARY KEY,
        brand VARCHAR(255),
        price DECIMAL(10, 2),
        jewelry_type VARCHAR(255)
    )
""")
conn.commit()

# Buat tabel accessories
cursor.execute("""
    CREATE TABLE IF NOT EXISTS accessories (
        id INT AUTO_INCREMENT PRIMARY KEY,
        brand VARCHAR(255),
        price DECIMAL(10, 2),
        acc_type VARCHAR(255),
        acc_size VARCHAR(255),
        material VARCHAR(255)
    )
""")
conn.commit()

# Buat tabel shoes
cursor.execute("""
    CREATE TABLE IF NOT EXISTS shoes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        brand VARCHAR(255),
        price DECIMAL(10, 2),
        style VARCHAR(255),
        shoes_size INT
    )
""")
conn.commit()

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

        # Insert data ke dalam tabel sesuai tipe item
        item_type = self.__class__.__name__.lower()
        cursor.execute(f"""
            INSERT INTO {item_type} (brand, price)
            VALUES (%s, %s)
        """, (self.brand, self.get_price()))
        conn.commit()

# Class Anak 1: Accessories (inheritance dari Fashion)
class Accessories(FashionItem):
    def __init__(self, brand, acc_type, acc_size, material):
        super().__init__(brand)
        self.material = material
        self.acc_type = acc_type
        self.acc_size = acc_size

    def set_material(self, material):
        self.material = material

    def display_info(self):  # Polimorfisme (overriding method display_info)
        print(f"Brand: {self.brand}, Type: {self.acc_type}, Size: {self.acc_size}, Material: {self.material}")

        # Insert data ke dalam tabel accessories
        cursor.execute("""
            INSERT INTO accessories (brand, price, acc_type, acc_size, material)
            VALUES (%s, %s, %s, %s, %s)
        """, (self.brand, self.get_price(), self.acc_type, self.acc_size, self.material))
        conn.commit()

# Class Anak 2: Shoes
class Shoes(FashionItem):
    def __init__(self, brand, style, shoes_size):
        super().__init__(brand)
        self.style = style
        self.shoes_size = shoes_size

    def display_info(self):
        print(f"Brand: {self.brand}, Style: {self.style}, Size: {self.shoes_size}")

        # Insert data ke dalam tabel shoes
        cursor.execute("""
            INSERT INTO shoes (brand, price, style, shoes_size)
            VALUES (%s, %s, %s, %s)
        """, (self.brand, self.get_price(), self.style, self.shoes_size))
        conn.commit()

    def calculate_discount(self, discount_rate):
        discounted_price = self.get_price() - (self.get_price() * discount_rate)
        return discounted_price

# Class Anak 3 dari Accessories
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

        # Insert data ke dalam tabel jewelry
        cursor.execute("""
            INSERT INTO jewelry (brand, price, jewelry_type)
            VALUES (%s, %s, %s)
        """, (self.brand, self.get_price(), self.jewelry_type))
        conn.commit()

# Fungsi untuk mengonversi total harga barang
def harga_barang(barang):
    harga = "Rp {:,.2f}".format(barang)
    return harga

# Transaksi Pembelian
def main():
    # Inisialisasi barang
    items_data = [
        ("Nike", "Sneakers", 42, 1000000),
        ("Tiffany", "Necklace", "Medium", "Gold", "Necklace", 2000000),
        ("Chanel", "Handbag", "Medium", "Leather", 1500000),
        ("Adidas", "Running Shoes", 39, 800000),
        ("Pandora", "Bracelet", "Small", "Silver", "Bracelet", 1200000),
        ("Gucci", "Belt", "Medium", "Leather", 900000),
        ("Sketcher", "Sneakers", 40, 1000000),
        ("YSL", "Necklace", "Medium", "Gold", "Necklace", 1000000),
    ]

    for data in items_data:
        if len(data) == 4:
            item = Shoes(*data[:3])
            item.set_price(data[3])
        elif len(data) == 6:
            item = Jewelry(*data[:5])
            item.set_price(data[5])
        elif len(data) == 5:
            item = Accessories(*data[:4])
            item.set_price(data[4])

        item.display_info()

    # percabangan
    total_price = 0
    for data in items_data:
        if len(data) == 4:
            total_price += Shoes(*data[:3]).calculate_discount(0.1) + Shoes(*data[:3]).get_price()
        elif len(data) == 6:
            total_price += Jewelry(*data[:5]).get_price()
        elif len(data) == 5:
            total_price += Accessories(*data[:4]).get_price()

    if total_price > 4000000:
        print("Anda mendapatkan diskon tambahan!")
    else:
        print("Belanja Anda tidak memenuhi syarat untuk diskon tambahan.")

    print(f"Total harga setelah diskon: {harga_barang(total_price)}")

# Memanggil fungsi main
main()

# Tutup koneksi setelah selesai
conn.close()