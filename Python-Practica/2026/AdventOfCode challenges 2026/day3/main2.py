import time
from functools import reduce, lru_cache

startTime = time.perf_counter_ns()
print("Start")

puzzleInput = open("./day3/test.txt")

trees = list()

for y, line in enumerate(puzzleInput.readlines()):
    for x, letter in enumerate(list(line)):
        if letter == "#":
            trees.append((x, y))

xMax = max(list(map(lambda x: x[0], trees)))
yMax = max(list(map(lambda x: x[1], trees)))

@lru_cache(maxsize=1000000)
def hasTree(position):
    return trees.__contains__(position)

print(f"Forest size: {xMax+1}x{yMax+1}")
# Algortimo:
# Por cada arbol:  
# 1. Por cada otro arbol?: -> Ver si se puede simplificar
# 2. Calculo la distancia (Usamos distancia por pitagoras o manhattan?)
# 3. Calculo angulo con eje x
# 4. Calculo ubicacion de recorrer la misma distancia con el mismo angulo desde el eje y
# 5. Compruebo que haya arbol en esa ubicacion
# 6. Calculo la ubicacion de recorrer la distancia de un lado * raiz de 2 en el angulo del primer arbol + 45º
# 7. Compruebo que haya arbol en esa ubicacion
#
# Asi actualmente cuenta 4 veces cada cuadrado. 
# Complejidad n^2

# Posibles simplificaciones
# 1. Contar una vez cada arbol. Solo considerar arboles en cierto espacio que podria crear un cuadrilatero solo una vez.
# 2. Algunas zonas no tiene sentido escanear los arboles, ya que para generar un cuadrilatero necesitarian un arbol fuera del bosque.
#    Ej. (0, 0) debe tener si o si un arbol en la recta x = 0. No se puede girar.
#        (2, 0) se puede girar un poco, pero si se gira mucho, la esquina opuesta sale del bosque.
#        Entre mas cercano al centro, mayor es el area en el que se puede girar. 
# 3. Se podria calcular los angulos y distancias mediante x e y relativos a un punto del cuadrado para permitir memoizar calculos complejos?
# 4. Conviene iniciar con una diagonal (No siempre a 45º), y luego buscar +/- 45º a una distancia de 1/sqrt(2) * distancia de diagonal?
squares = 0

#...


print(f"Total squares: {squares}")

print("Finish")
finishTime = time.perf_counter_ns()
print(f"Total Time ={(finishTime-startTime)/1000000} ms")
