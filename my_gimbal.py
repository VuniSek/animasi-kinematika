"""my_gimbal.py - gimbal lock untuk urutan komposisi saya: R = Rx(a) @ Rz(b) @ Ry(c).

Urutan awal modul : R = Rz(roll) @ Ry(yaw) @ Rx(pitch)   -> sumbu tengah = Y (yaw)
Urutan saya       : R = Rx(a)    @ Rz(b)   @ Ry(c)        -> sumbu tengah = Z
"""
import math
from quaternion import euler_xyz_to_matrix   # urutan awal (Rz Ry Rx), milik dosen


def rx(a):
    a = math.radians(a); c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0], [0, c, -s], [0, s, c]]

def ry(a):
    a = math.radians(a); c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]

def rz(a):
    a = math.radians(a); c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]

def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

def m_new(a, b, c):
    """urutan saya: Rx(a) @ Rz(b) @ Ry(c)"""
    return mm(mm(rx(a), rz(b)), ry(c))

def maxdiff(m, n):
    return max(abs(m[i][j] - n[i][j]) for i in range(3) for j in range(3))

pairs = [(20, 10), (15, 5), (10, 0)]    # selisih 10 derajat

print("== Urutan awal Rz.Ry.Rx : yaw (tengah) = 90, (pitch, roll) = pasangan di atas")
base = euler_xyz_to_matrix(pairs[0][0], 90, pairs[0][1])
for p, r in pairs[1:]:
    print(f"  (p={p:>2}, r={r:>2}) vs (p=20, r=10): maks selisih = "
          f"{maxdiff(base, euler_xyz_to_matrix(p, 90, r)):.2e}")

print("== Urutan saya Rx.Rz.Ry : z (tengah) = 90, (a, c) = pasangan di atas")
base = m_new(pairs[0][0], 90, pairs[0][1])
for a, c in pairs[1:]:
    print(f"  (a={a:>2}, c={c:>2}) vs (a=20, c=10): maks selisih = "
          f"{maxdiff(base, m_new(a, 90, c)):.2e}   <- terkunci")

print("== Urutan saya Rx.Rz.Ry : yaw (y) = 90, (a, b) = pasangan yang sama")
base = m_new(pairs[0][0], pairs[0][1], 90)
for a, b in pairs[1:]:
    print(f"  (a={a:>2}, b={b:>2}) vs (a=20, b=10): maks selisih = "
          f"{maxdiff(base, m_new(a, b, 90)):.2e}   <- tidak terkunci")
