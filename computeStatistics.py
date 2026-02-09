import sys, time, math

start = time.time()

if len(sys.argv) != 2:
    print("Uso: python3 computeStatistics.py archivo.txt")
    sys.exit()

archivo = sys.argv[1]
numeros = []

with open(archivo) as f:
    for linea in f:
        for valor in linea.split():
            try:
                numeros.append(float(valor))
            except:
                print("Dato inválido:", valor)

if len(numeros) == 0:
    print("No hay datos válidos")
    sys.exit()

# Media
media = sum(numeros) / len(numeros)

# Mediana
numeros.sort()
n = len(numeros)
if n % 2 == 0:
    mediana = (numeros[n//2 - 1] + numeros[n//2]) / 2
else:
    mediana = numeros[n//2]

# Moda
conteo = {}
for num in numeros:
    conteo[num] = conteo.get(num, 0) + 1
moda = max(conteo, key=conteo.get)

# Varianza
varianza = sum((x - media) ** 2 for x in numeros) / len(numeros)

# Desviación estándar
desv = math.sqrt(varianza)

fin = time.time()
tiempo = fin - start

resultado = f"""
Media: {media}
Mediana: {mediana}
Moda: {moda}
Varianza: {varianza}
Desviacion Std: {desv}
Tiempo: {tiempo}
"""

print(resultado)

with open("StatisticsResults.txt", "w") as f:
    f.write(resultado)