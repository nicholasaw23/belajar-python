print("Apa kode barang pertama?: ")
kp = input()
print(f"berapa jumlah barang {kp}?: ")
jb = int(input())
print(f"berapa harga satuan barang {kp}?: ")
sb = int(input())

print("Apa kode barang kedua?: ")
kp2 = input()
print(f"berapa jumlah barang {kp2}?: ")
jb2 = int(input())
print(f"berapa harga satuan barang {kp2}?: ")
sb2 = int(input())

tkp = jb * sb
tkp2 = jb2 * sb2
tp = tkp + tkp2

print(f"total pembayaran adalah Rp{tp}")






# ========== Kasir Mini ==========

# Kode barang pertama : BRG001
# Jumlah              : 2
# Harga satuan        : 15000

# Kode barang kedua   : BRG002
# Jumlah              : 4
# Harga satuan        : 5000

# -------------------------------
# Total pembayaran : Rp50.000