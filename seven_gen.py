strains = [-0.15, -0.10, -0.05, 0.0, 0.05, 0.10, 0.15]

# 1. Читаем исходный файл (конструкция with сама закроет файл)
with open("nickel_spring_relaxed_base.data", "r") as f:
    lines = f.readlines()

box_lines = []
atoms_lines = []
is_atom = False

# Ищем коробку и забираем координаты
for line in lines:
    if "xlo" in line or "ylo" in line or "zlo" in line:
        box_lines.append(line.split())

    if "Atoms" in line:
        is_atom = True
        continue

    if "Velocities" in line or "Masses" in line:
        is_atom = False

    if is_atom:
        words = line.split()
        if len(words) >= 5:
            atoms_lines.append([int(words[0]), float(words[2]), float(words[3]), float(words[4])])

# 2. Сортируем атомы по оси Z (используем быструю функцию lambda)
atoms_lines.sort(key=lambda atom: atom[3])

z_minimum = atoms_lines[0][3]
total_atoms = len(atoms_lines)

# 3. Делаем новую большую коробку (используем удобные f-строки)
new_box_x = f"{float(box_lines[0][0]) - 20} {float(box_lines[0][1]) + 20} xlo xhi\n"
new_box_y = f"{float(box_lines[1][0]) - 20} {float(box_lines[1][1]) + 20} ylo yhi\n"
new_box_z = f"{float(box_lines[2][0]) - 60} {float(box_lines[2][1]) + 60} zlo zhi\n"

# 4. Главный цикл для каждого сжатия
for s in strains:
    filename = f"struct_{s}.data"
    with open(filename, "w") as f_out:

        # Пишем шапку
        f_out.write(f"LAMMPS data file. Strain: {s}\n\n")
        f_out.write(f"{total_atoms} atoms\n")
        f_out.write("3 atom types\n\n")
        f_out.write(new_box_x + new_box_y + new_box_z)
        f_out.write("\nAtoms\n\n")

        # Перебираем атомы. enumerate автоматически создает счетчик 'i'
        for i, atom in enumerate(atoms_lines):
            a_id, x, y, z = atom  # Распаковываем список

            # Формула сжатия
            noviy_z = z_minimum + (z - z_minimum) * (1.0 + s)

            # Распределяем типы (зажимы)
            if i < 150:
                tip = 2
            elif i >= (total_atoms - 150):
                tip = 3
            else:
                tip = 1

            # Записываем атом (f-строка сама округляет до 6 знаков)
            f_out.write(f"{a_id} {tip} {x:.6f} {y:.6f} {noviy_z:.6f}\n")

print("Семь файлов успешно сгенерированы.")