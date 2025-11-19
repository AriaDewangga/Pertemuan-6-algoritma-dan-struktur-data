# Program menghitung total belanja dengan diskon

# 1. Input jumlah item
jumlah_item = int(input("Masukkan jumlah item belanja: "))

# 2 & 3. Input harga tiap item dan simpan dalam list
daftar_harga = []
for i in range(jumlah_item):
    harga = int(input(f"Masukkan harga item ke-{i+1}: "))
    daftar_harga.append(harga)

# Hitung total
total = sum(daftar_harga)

# 4. Hitung diskon jika total >= 300000 (10%)
if total >= 300000:
    diskon = total * 0.10
else:
    diskon = 0

# Total akhir
total_akhir = total - diskon

# 5. Tampilkan rincian
print("\n--- Rincian Belanja ---")
print("Daftar harga        :", daftar_harga)
print("Total sebelum diskon:", total)
print("Diskon              :", int(diskon))
print("Total akhir         :", int(total_akhir))