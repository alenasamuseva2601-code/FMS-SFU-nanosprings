import numpy as np

# 1. Чтение данных из XYZ файла
atoms = []
with open('nickel_spring.xyz', 'r') as f:
    n_atoms = int(f.readline())
    f.readline()  # Пропуск комментария
    for line in f:
        p = line.split()
        atoms.append([float(p[1]), float(p[2]), float(p[3])])
atoms = np.array(atoms)

# 2. Определение границ расчетной ячейки с запасом (margin)
margin = 10.0
x_lo, x_hi = atoms[:, 0].min() - margin, atoms[:, 0].max() + margin
y_lo, y_hi = atoms[:, 1].min() - margin, atoms[:, 1].max() + margin
z_lo, z_hi = atoms[:, 2].min() - margin, atoms[:, 2].max() + margin

# 3. Создание файла nickel_spring.data
with open('nickel_spring.data', 'w') as f:
    f.write("LAMMPS Data File - Nickel Nanospring\n\n")
    f.write(f"{len(atoms)} atoms\n")
    f.write("1 atom types\n\n")

    f.write(f"{x_lo:.6f} {x_hi:.6f} xlo xhi\n")
    f.write(f"{y_lo:.6f} {y_hi:.6f} ylo yhi\n")
    f.write(f"{z_lo:.6f} {z_hi:.6f} zlo zhi\n\n")

    f.write("Masses\n\n1 58.6934\n\n")  # Атомная масса никеля

    f.write("Atoms\n\n")
    for i, a in enumerate(atoms, 1):
        f.write(f"{i} 1 {a[0]:.6f} {a[1]:.6f} {a[2]:.6f}\n")

print("Файл nickel_spring.data успешно сформирован.")