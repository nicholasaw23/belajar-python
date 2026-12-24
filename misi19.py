print("Berapa jumlah uang yang akan ditarik?: ")
ud = int(input())
u100 = (ud//100000)
s100 = (ud%100000)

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

print(f"Rp100.000 : {u100} lembar.")
print(f"Rp50.000  : {u50} lembar.")
print(f"Rp20.000  : {u20} lembar.")
print(f"Rp10.000  : {u10} lembar.")
print(f"Rp5.000   : {u5} lembar.")
print(f"Rp2.000   : {u2} lembar.")
print(f"Rp1.000   : {u1} lembar.")




# 576000 // 100000 = 5 lembar
# 576000 % 100000 = 76000 (sisa)

# 76000 // 50000 = 1 lembar
# 76000 % 50000 = 26000

# 26000 // 20000 = 1 lembar
# 26000 % 20000 = 6000

# 6000 // 10000 = 0 lembar
# 6000 % 10000 = 6000

# 6000 // 5000 = 1 lembar
# 6000 % 5000 = 1000

# 1000 // 2000 = 0 lembar
# 1000 % 2000 = 1000

# 1000 // 1000 = 1 lembar


# Jumlah uang yang akan ditarik : 576000

# Pecahan yang dikeluarkan
# Rp100.000 : 5 lembar
# Rp50.000  : 1 lembar
# Rp20.000  : 1 lembar
# Rp10.000  : 0 lembar
# Rp5.000   : 1 lembar
# Rp2.000   : 0 lembar
# Rp1.000   : 1 lembar

# 2 % 5 = 2
# 3 % 5 = 3
# 4 % 5 = 4
# 5 % 5 = 0
# 6 % 5 = 1
# 7 % 5 = 2
# 13 % 5 = 3
# 15 % 5 = 0