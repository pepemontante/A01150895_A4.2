import sys, time

start = time.time()

if len(sys.argv) != 2:
    print("Uso: python3 convertNumbers.py archivo.txt")
    sys.exit()

archivo = sys.argv[1]

def binario(n):
    return bin(n)[2:]

def hexa(n):
    return hex(n)[2:]

resultado = ""

with open(archivo) as f:
    for linea in f:
        for valor in linea.split():
            try:
                n = int(valor)
                resultado += f"{n} -> Binario: {binario(n)} Hex: {hexa(n)}\n"
            except:
                print("Dato inválido:", valor)

fin = time.time()
resultado += f"\nTiempo: {fin-start}"

print(resultado)

with open("ConvertionResults.txt", "w") as f:
    f.write(resultado)