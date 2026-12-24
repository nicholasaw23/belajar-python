print("Masukan jumlah kembalian: ")
k = int(input())  # 576730
u100 = (k//100000)  # 576730//100000 = 0
s100 = (k%100000)

u50 = (s100//50000)
s50 = (s100%50000)

u20 = (s50//20000)
s20 = (s50%20000)

u10 = (s20//10000)
s10 = (s20%10000)

u5 = (s10//5000)
s5 = (s10%5000)

u2 = (s5//2000)
s2 = (s5%2000)

u1 = (s2//1000)
s1 = (s2%1000)  # s1 = 730

# 576730

u0500 = (s1//500)
s0500 = (s1%500)

u0200 = (s0500//200)
s0200 = (s0500%200)

u0100 = (s0200//100)
s0100 = (s0200%100)

u0050 = (s0100//50)
s0050 = (s0100%50)

u0010 = (s0050//10)

print(f"===== Uang Kertas =====")
print(f"")
print(f"Rp100.000 : {u100} lembar")
print(f"Rp50.000  : {u50} lembar")
print(f"Rp20.000  : {u20} lembar")
print(f"Rp10.000  : {u10} lembar")
print(f"Rp5.000   : {u5} lembar")
print(f"Rp2.000   : {u2} lembar")
print(f"")
print(f"===== Uang Logam =====")
print(f"")
print(f"Rp1.000   : {u1} keping")
print(f"Rp500     : {u0500} keping")
print(f"Rp200     : {u0200} keping")
print(f"Rp100     : {u0100} keping")
print(f"Rp50      : {u0050} keping")
print(f"Rp10      : {u0010} keping")


# Algoritma -> langkah-langkah dalam menyelesaikan masalah

# Algoritma Runtunan

# if


# Masukkan jumlah kembalian : Rp576730

# ===== Uang Kertas =====

# Rp100.000 : 5 lembar
# Rp50.000  : 1 lembar
# Rp20.000  : 1 lembar
# Rp10.000  : 0 lembar
# Rp5.000   : 1 lembar
# Rp2.000   : 0 lembar

# ===== Uang Logam =====


# Rp1.000 : 1 keping
# Rp500   : 1 keping   730
# Rp200   : 1 keping
# Rp100   : 0 keping
# Rp50    : 0 keping
# Rp10    : 3 keping

# Uang kertas

# Rp100.000
# Rp50.000
# Rp20.000
# Rp10.000
# Rp5.000
# Rp2.000

# Uang logam

# Rp1.000
# Rp500
# Rp200
# Rp100
# Rp50
# Rp10