"""my_spline.py - Catmull-Rom melalui titik-titik lengan saya sendiri.

Titik kontrol = posisi joint lengan hasil FK (data A1):
bahu, siku, pergelangan, ujung jari. Panjang 34/26/19 cm, sudut lokal 0/70.43/8.26.
Kurva halus ini melewati keempat joint.
"""
from fk import Bone, forward_kinematics
from spline import sample_path

L = [34.0, 26.0, 19.0]
theta = [0.0, 70.43, 8.26]
control, _ = forward_kinematics([Bone(l, t) for l, t in zip(L, theta)])
SPS = 4                                    # sampel per segmen
pts = sample_path(control, samples_per_segment=SPS)

nama = ["bahu", "siku", "pergelangan", "ujung jari"]
print(f"{len(control)} titik kontrol -> {len(pts)} titik hasil sampling")
for i, (x, y) in enumerate(pts):
    print(f"  s{i:02d}: ({x:7.3f}, {y:7.3f})")

for k, (c, n) in enumerate(zip(control, nama)):
    s = pts[k * SPS]
    err = max(abs(s[0] - c[0]), abs(s[1] - c[1]))
    print(f"{n:12s} ({c[0]:.3f}, {c[1]:.3f}) = sampel s{k*SPS:02d} ({s[0]:.3f}, {s[1]:.3f}), selisih {err:.1e}")
