import numpy as np
from scipy.spatial import cKDTree

# --- Номинальные параметры модели ---
lat_const = 3.52     # Параметр ГЦК-решетки никеля
R_spiral = 150.0     # Радиус спирали (Å)
R_wire = 10.0        # Радиус проволоки (Å)
height = 240.0       # Высота (Å)
n_turns = 4          # Количество витков
box_size = 400.0     # Размер расчетного блока

# 1. Построение математической оси спирали
theta = np.linspace(0, n_turns * 2 * np.pi, 1000)
x_s = R_spiral * np.cos(theta) + box_size/2
y_s = R_spiral * np.sin(theta) + box_size/2
z_s = np.linspace(0, height, 1000) + (box_size - height)/2
spiral_points = np.column_stack((x_s, y_s, z_s))

# 2. Генерация сплошного блока ГЦК-никеля
n_cells = int(box_size / lat_const) + 1
base_atoms = np.array([[0,0,0], [0.5,0.5,0], [0.5,0,0.5], [0,0.5,0.5]]) * lat_const
atoms = []

for i in range(n_cells):
    for j in range(n_cells):
        for k in range(n_cells):
            offset = np.array([i, j, k]) * lat_const
            atoms.extend(base_atoms + offset)

atoms_array = np.array(atoms)
# Ограничиваем атомы размерами блока
mask = np.all((atoms_array >= 0) & (atoms_array <= box_size), axis=1)
atoms_array = atoms_array[mask]

# 3. Фильтрация атомов (оставляем только те, что внутри радиуса проволоки)
tree = cKDTree(spiral_points)
distances, _ = tree.query(atoms_array)
spring_atoms = atoms_array[distances <= R_wire]

# 4. Запись координат в промежуточный XYZ файл
with open('nickel_spring.xyz', 'w') as f:
    f.write(f"{len(spring_atoms)}\nNickel Nanospring Raw Data\n")
    for a in spring_atoms:
        f.write(f"Ni {a[0]:.6f} {a[1]:.6f} {a[2]:.6f}\n")

print(f"Файл nickel_spring.xyz создан. Атомов: {len(spring_atoms)}")