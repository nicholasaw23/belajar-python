print("berapakah nilai A?: ")
a = int(input())
print("berapakah nilai B?: ")
b = int(input())
print("berapakah nilai C?: ")
c = int(input())
t = (a + b + abs(a - b))//2
t2 = (t + c + abs(t - c))//2
print(f"skor terbesar adalah {t2}")


# a  b c
# 8  4 2

# t  c
# 4  2


# a  b  c
# 7 14 106
#   t  106
#      106
# (t,c)


# a b c
# 7 2 10
# t   10
#     10
# (t,c)




# terbesar(a, b) = (a + b + |a - b|) / 2
# terbesar(5, 3) = (5 + 3 + |5 - 3|) / 2
# terbesar(5, 3) = (8 + |2|) / 2
# terbesar(5, 3) = (8 + 2) / 2
# terbesar(5, 3) = 10 / 2
# terbesar(5, 3) = 5

# terbesar(a, b) = (a + b + |a - b|) / 2
# terbesar(1, 4) = (1 + 4 + |1 - 4|) / 2
# terbesar(1, 4) = (5 + |-3|) / 2
# terbesar(1, 4) = (5 + 3) / 2
# terbesar(1, 4) = 8 / 2
# terbesar(1, 4) = 4

# 7 14 106
#   x 106
#      106

# 7 2 10
# x   10
#     10


# Skor pemain pertama : 7
# Skor pemain kedua   : 14
# Skor pemain ketiga  : 106

# Skor tertinggi adalah 106.