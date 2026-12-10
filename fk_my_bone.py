"""my_chain.py - FK lengan saya sendiri (Lab 1 / A1).

Rantai 3-bone: lengan atas, lengan bawah, tangan.
Panjang diukur dengan penggaris (cm). Sudut diukur di Inkscape dari foto.
Acuan: x = arah bahu -> siku, y = ke atas, sudut positif naik dari +x.
Sudut LOKAL (bukan global): tiap sudut relatif terhadap bone sebelumnya.
"""
import math
from fk import Bone, forward_kinematics

# data ukur
L = [34.0, 26.0, 19.0]                 # cm
G = [0.0, 70.43, 78.69]                # sudut global terhadap horizontal (derajat)
# G1 = 0 adalah ASUMSI (lengan atas rata di meja), bukan hasil ukur.

theta = [G[0], G[1] - G[0], G[2] - G[1]]   # sudut lokal
bones = [Bone(l, t) for l, t in zip(L, theta)]
positions, angles = forward_kinematics(bones)

print("sudut lokal :", [round(t, 2) for t in theta])
names = ["bahu", "siku", "pergelangan", "ujung jari"]
for n, (x, y) in zip(names, positions):
    print(f"{n:12s}: ({x:.3f}, {y:.3f}) cm")
print("sudut global:", [round(a, 2) for a in angles])

# langkah per bone untuk dicocokkan dengan hitungan tangan
x = y = 0.0
for i, (l, g) in enumerate(zip(L, angles), start=1):
    c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
    x += l * c; y += l * s
    print(f"bone {i}: cos={c:.5f} sin={s:.5f}  l*cos={l*c:.3f} l*sin={l*s:.3f}  -> ({x:.3f}, {y:.3f})")