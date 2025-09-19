import numpy as np
import time

num_alumnos = 1000
num_materias = 100

datos = np.random.randint(5, 11, (num_alumnos, num_materias))
alumnos = ['Alumno_' + str(i+1) for i in range(num_alumnos)]
materias = ['Materia_' + str(i+1) for i in range(num_materias)]

print("Primeras 5 filas:")
for i in range(5):
    print(alumnos[i], datos[i])

al, mat = 320, 4
print("\nCalificación de", alumnos[al], "en", materias[mat], ":", datos[al, mat])

start = time.time()
for i in range(num_alumnos):
    print(alumnos[i], datos[i])
end = time.time()

print("\nTiempo en imprimir toda la tabla: {:.2f} segundos".format(end - start))
