with open ("input.txt", "r") as f:
    numeros = []

    for linea in f:
        numeros.extend(map(int, linea.split()))

frecuencias = {}

for numero in numeros:
    if numero in frecuencias:
        frecuencias[numero] += 1

    else:
        frecuencias[numero] = 1

top3 = sorted(frecuencias.items(), key=lambda x: x[1], reverse=True)[:3]
low3 = sorted(frecuencias.items(), key=lambda x: x[1], reverse=False)[:3]

altos = 1
bajos = 1

for numero, veces in top3:
    altos *= numero

for numero, veces in low3:
    bajos *= numero

print("Top 3:", top3)
print("Low 3:" , low3)
print("Multiplicación de los altos:", altos)
print("Multiplicación de los bajos:", bajos)