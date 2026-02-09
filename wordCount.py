import sys, time

start = time.time()

if len(sys.argv) != 2:
    print("Uso: python3 wordCount.py archivo.txt")
    sys.exit()

archivo = sys.argv[1]
conteo = {}

with open(archivo) as f:
    for linea in f:
        for palabra in linea.split():
            palabra = palabra.lower()
            conteo[palabra] = conteo.get(palabra, 0) + 1

resultado = ""
for palabra in sorted(conteo):
    resultado += f"{palabra}: {conteo[palabra]}\n"

fin = time.time()
resultado += f"\nTiempo: {fin-start}"

print(resultado)

with open("WordCountResults.txt", "w") as f:
    f.write(resultado)