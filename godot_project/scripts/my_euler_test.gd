extends SceneTree
## my_euler_test.gd - ukur gimbal lock di Godot (urutan Euler bawaan YXZ).
## Jalankan: godot --headless --script my_euler_test.gd
##
## Ukuran: untuk pose Euler (x, y, z), ubah x, y, z masing-masing sedikit (eps).
## Tiap perubahan memutar model mengelilingi suatu sumbu. Jika sumbu hasil
## perubahan y dan z SEJAJAR (sudut 0 atau 180 derajat) dan volume tiga sumbu = 0,
## satu derajat kebebasan hilang (gimbal lock).

const EPS := 1e-2

func rotvec(base: Vector3, i: int) -> Vector3:
	var b0 := Basis.from_euler(base, EULER_ORDER_YXZ)
	var e := base
	e[i] += EPS
	var b1 := Basis.from_euler(e, EULER_ORDER_YXZ)
	var d := b1 * b0.inverse()            # putaran kecil yang terjadi (kerangka dunia)
	# untuk putaran kecil, vektor putar = bagian antisimetris matriks
	var w := Vector3(0.5 * (d.y.z - d.z.y), 0.5 * (d.z.x - d.x.z), 0.5 * (d.x.y - d.y.x))
	return w / EPS                         # laju putar per radian perubahan sudut Euler

func _init() -> void:
	print("pitch(x)  sudut(dyaw,droll)  volume(dpitch,dyaw,droll)")
	for x_deg in [0.0, 45.0, 80.0, 89.0, 90.0]:
		var base := Vector3(deg_to_rad(x_deg), deg_to_rad(20.0), deg_to_rad(10.0))
		var vx := rotvec(base, 0)
		var vy := rotvec(base, 1)
		var vz := rotvec(base, 2)
		var ang := rad_to_deg(acos(clamp(vy.normalized().dot(vz.normalized()), -1.0, 1.0)))
		var vol: float = abs(vx.dot(vy.cross(vz)))
		print("%6.1f    %8.3f deg        %.5f" % [x_deg, ang, vol])
	quit()
