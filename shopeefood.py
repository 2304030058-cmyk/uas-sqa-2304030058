# Program Simulasi Pemesanan ShopeeFood

def hitung_total(harga, jumlah, ongkir, diskon=0):
    total = (harga * jumlah) + ongkir - diskon
    return max(0, total)


def tampilkan_pesanan(nama, total):
    print("=== SIMULASI SHOPEEFOOD ===")
    print("Nama Makanan:", nama)
    print("Total Pembayaran: Rp", total)


if __name__ == "__main__":
    makanan = "Nasi Goreng"
    harga = 20000
    jumlah = 2
    ongkir = 10000
    diskon = 5000

    total = hitung_total(harga, jumlah, ongkir, diskon)
    tampilkan_pesanan(makanan, total)
