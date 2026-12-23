# ==========================================
# PROYEK MINI: KASIR & PEMECAH KEMBALIAN
# Tanpa if-else, loop, dan def
# ==========================================

print("=" * 42)
print("   KASIR CERDAS - TOKO BANGLADESH")
print("=" * 42)

# 1. Input Data Transaksi
nama_pembeli = input("Nama Pembeli       : ")
item_1 = input("Nama Barang 1      : ")
harga_1 = int(input("Harga Barang 1 (Rp): "))
qty_1 = int(input("Jumlah Barang 1    : "))

item_2 = input("Nama Barang 2      : ")
harga_2 = int(input("Harga Barang 2 (Rp): "))
qty_2 = int(input("Jumlah Barang 2    : "))

uang_bayar = int(input("Uang Dibayar (Rp)  : "))

# 2. Perhitungan Tagihan & Status (Boolean & Aritmatika)
sub_1 = harga_1 * qty_1
sub_2 = harga_2 * qty_2
subtotal = sub_1 + sub_2

# Diskon otomatis 10% jika subtotal >= 50000 (trik perkalian boolean: True=1, False=0)
dapat_diskon = subtotal >= 50000
diskon = int(subtotal * 0.10) * int(dapat_diskon)
total_bayar = subtotal - diskon

# Status kecukupan uang & hitung kembalian
uang_cukup = uang_bayar >= total_bayar
kembalian = (uang_bayar - total_bayar) * int(uang_cukup)

# 3. Pemecah Kembalian Cerdas (Operator // dan %)
sisa = kembalian

lbr_50k = sisa // 50000
sisa = sisa % 50000

lbr_20k = sisa // 20000
sisa = sisa % 20000

lbr_10k = sisa // 10000
sisa = sisa % 10000

lbr_5k = sisa // 5000
sisa = sisa % 5000

lbr_2k = sisa // 2000
sisa = sisa % 2000

lbr_1k = sisa // 1000
sisa = sisa % 1000

koin_500 = sisa // 500
sisa = sisa % 500

koin_200 = sisa // 200
sisa = sisa % 200

koin_100 = sisa // 100
sisa = sisa % 100

# 4. Cetak Struk Belanja
print("\n" + "=" * 42)
print("              STRUK BELANJA")
print("=" * 42)
print(f"Pembeli          : {nama_pembeli}")
print("-" * 42)
print(f"{item_1:<18} x{qty_1:<3} : Rp {sub_1:>12,}")
print(f"{item_2:<18} x{qty_2:<3} : Rp {sub_2:>12,}")
print("-" * 42)
print(f"Subtotal                : Rp {subtotal:>12,}")
print(f"Dapat Diskon 10%?       : {dapat_diskon}")
print(f"Potongan Diskon         : Rp {diskon:>12,}")
print(f"TOTAL BAYAR             : Rp {total_bayar:>12,}")
print(f"UANG BAYAR              : Rp {uang_bayar:>12,}")
print(f"Uang Cukup?             : {uang_cukup}")
print(f"KEMBALIAN               : Rp {kembalian:>12,}")
print("-" * 42)
print("RINCIAN PECAHAN KEMBALIAN:")
print(f"Rp 50.000 : {lbr_50k} lembar")
print(f"Rp 20.000 : {lbr_20k} lembar")
print(f"Rp 10.000 : {lbr_10k} lembar")
print(f"Rp  5.000 : {lbr_5k} lembar")
print(f"Rp  2.000 : {lbr_2k} lembar")
print(f"Rp  1.000 : {lbr_1k} lembar")
print(f"Rp    500 : {koin_500} koin")
print(f"Rp    200 : {koin_200} koin")
print(f"Rp    100 : {koin_100} koin")
print(f"Sisa <100 : Rp {sisa}")
print("=" * 42)
print("     TERIMA KASIH ATAS KUNJUNGAN ANDA")
print("=" * 42)