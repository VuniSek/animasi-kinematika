"""my_ik_both.py - IK 2-bone: solusi siku-atas DAN siku-bawah, diverifikasi dengan FK.

Memakai 2 bone pertama lengan saya (34 cm dan 26 cm). Targetnya posisi
pergelangan dari my_chain.py, jadi IK harus mengembalikan sudut lokal terukur
(theta1 = 0, theta2 = 70.43).
"""
import math
from fk import Bone, forward_kinematics
from ik import solve_two_bone_ik, UnreachableTarget

L1, L2 = 34.0, 26.0
target = (42.708915, 24.498057)           # pergelangan hasil FK (A1)

th1_up, th2_up = solve_two_bone_ik(L1, L2, target)   # siku-atas (dosen)

# siku-bawah: cermin terhadap garis bahu-target -> theta2 = -theta2_atas
tx, ty = target
th2_dn = -th2_up
adj = math.degrees(math.atan2(L2 * math.sin(math.radians(th2_dn)),
                              L1 + L2 * math.cos(math.radians(th2_dn))))
th1_dn = math.degrees(math.atan2(ty, tx)) - adj

for nama, t1, t2 in (("siku-atas ", th1_up, th2_up), ("siku-bawah", th1_dn, th2_dn)):
    pos, _ = forward_kinematics([Bone(L1, t1), Bone(L2, t2)])
    x, y = pos[-1]
    err = math.hypot(x - tx, y - ty)
    print(f"{nama}: theta1={t1:8.3f}  theta2={t2:8.3f}  FK -> ({x:.3f}, {y:.3f})  error={err:.2e}")

try:
    solve_two_bone_ik(L1, L2, (70.0, 0.0))
except UnreachableTarget as e:
    print("target tak terjangkau ditolak:", e)
