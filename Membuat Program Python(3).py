# Program menghitung jumlah angka genap dan ganjil

# 1. Menerima input 5 angka dari user
angka_list = []
for i in range(5):
    angka = int(input(f"Masukkan angka ke-{i+1}: "))
    angka_list.append(angka)

# 2. Simpan ke dalam list (sudah dilakukan di atas)

# 3. Hitung jumlah genap dan ganjil
genap = 0
ganjil = 0

for angka in angka_list:
    if angka % 2 == 0:
        genap += 1
    else:
        ganjil += 1

# Tampilkan hasil
print("\n--- Hasil ---")
print("List angka:", angka_list)
print("Jumlah angka genap :", genap)
print("Jumlah angka ganjil:", ganjil)