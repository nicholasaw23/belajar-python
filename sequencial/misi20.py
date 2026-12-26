print("Masukkan durasi (detik) olahraga : ")
do = int(input())
t  = (do//(60*60*24*7*4*12))
st = (do%(60*60*24*7*4*12))
b  = (st//(60*60*24*7*4))
sb = (st%(60*60*24*7*4))
m  = (sb//(60*60*24*7))
sm = (sb%(60*60*24*7))
h  = (sm//(60*60*24))
sh = (sm%(60*60*24))
j  = (sh//(60*60))
sj = (sh%(60*60))
m  = (sj//60)
d  = (sj%60)
print(f"durasi olahraga adalah: {t}:{b}:{m}:{h}:{j}:{m}:{d}")

# PR
# tahun:bulan:minggu:hari:jam:menit:detik



# jam:menit:detik

# Masukkan durasi (detik) : 556

# Hasil = 0:9:16