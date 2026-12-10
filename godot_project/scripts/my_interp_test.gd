extends SceneTree
## my_interp_test.gd - uji paksa pada joint bahu rig (Node3D), urutan Euler bawaan Godot (YXZ).
## Jalankan: godot --headless --script my_interp_test.gd
##
## Bagian 1: pose terkunci (pitch = 90). Tiga kombinasi (yaw, roll) dengan yaw-roll sama
##           harus menghasilkan orientasi yang sama.
## Bagian 2: gerakan dari pose A ke pose B dengan dua cara:
##           (a) Euler: tiap sudut di-lerp sendiri-sendiri
##           (b) quaternion: slerp
##           diukur: panjang lintasan (derajat), laju sudut maks/min.

const N := 30
const A_DEG := Vector3(0, 0, 0)        # (pitch, yaw, roll)
const B_DEG := Vector3(90, 90, 90)

func angle_between(q1: Quaternion, q2: Quaternion) -> float:
	var d: float = abs(q1.dot(q2))
	return rad_to_deg(2.0 * acos(clamp(d, 0.0, 1.0)))

func euler_node(e_deg: Vector3) -> Node3D:
	var n := Node3D.new()
	n.rotation_order = EULER_ORDER_YXZ
	n.rotation = Vector3(deg_to_rad(e_deg.x), deg_to_rad(e_deg.y), deg_to_rad(e_deg.z))
	return n

func _init() -> void:
	print("rotation_order bawaan: ", Node3D.new().rotation_order, " (2 = YXZ)")
	print("== Bagian 1: pitch = 90, (yaw, roll) dengan selisih 10")
	var ref := euler_node(Vector3(90, 20, 10)).quaternion
	for yr in [Vector2(15, 5), Vector2(10, 0)]:
		var q := euler_node(Vector3(90, yr.x, yr.y)).quaternion
		print("  (yaw=%d, roll=%d) vs (20,10): sudut beda = %.6f deg" % [yr.x, yr.y, angle_between(ref, q)])

	print("== Bagian 2: A=", A_DEG, " B=", B_DEG)
	var qa := euler_node(A_DEG).quaternion
	var qb := euler_node(B_DEG).quaternion
	var geo := angle_between(qa, qb)
	print("  jarak geodesik A-B = %.2f deg" % geo)
	for mode in ["euler", "slerp"]:
		var prev := qa
		var total := 0.0
		var vmin := 1e9
		var vmax := 0.0
		for k in range(1, N + 1):
			var t := float(k) / N
			var q: Quaternion
			if mode == "euler":
				q = euler_node(A_DEG.lerp(B_DEG, t)).quaternion
			else:
				q = qa.slerp(qb, t)
			var d := angle_between(prev, q)
			total += d
			vmin = min(vmin, d)
			vmax = max(vmax, d)
			prev = q
		print("  %-5s: panjang lintasan = %.2f deg, laju maks/min = %.2f" % [mode, total, vmax / max(vmin, 1e-9)])
	quit()
