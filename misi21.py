print("masukan umur dalam hari: ")
u  = int(input())
t  = (u//365)   # t=400//365=1
st = (u%365)    # st=400%365=365
b  = (st//30)   # b=35//30=1
h = (st%30)    # sb=35%30=5
print(f"umur: ")
print(f"{t} tahun")
print(f"{b} bulan")
print(f"{h} hari")


# 1 tahun = 365 hari
# 1 bulan = 30 hari

# Masukkan umur (hari) : 400

# Umur
# 1 tahun
# 1 bulan
# 5 hari