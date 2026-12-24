import math

print("apa koordinat dari titik pertama?: ")
print("x1: ")
x1 = int(input())
print("y1: ")
y1 = int(input())

print("apa koordinat dari titik kedua?: ")
print("x2: ")
x2 = int(input())
print("y2: ")
y2 = int(input())

jarak = math.sqrt(((x2-x1)**2)+((y2-y1)**2))

print(f"jarak kedua titik sama dengan {jarak:.4f}")



#          _________________________________
# Jarak = √(x₂ - x₁)² + (y₂ - y₁)²

# Koordinat titik pertama
# x1 : 1
# y1 : 7

# Koordinat titik kedua
# x2 : 5
# y2 : 9

# Jarak kedua titik = 4.4721

