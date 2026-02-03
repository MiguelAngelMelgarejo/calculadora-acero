# Diccionario con pesos nominales (kg/m) según el diámetro en pulgadas
pesos_especificos = {
    "3/8": 0.56,
    "1/2": 0.99,
    "5/8": 1.55,
    "3/4": 2.24,
    "1": 3.97
}

print("--- CALCULADORA DE PESO DE ACERO ---")

# Pedimos los datos al usuario
diametro = input("Ingresa el diámetro (ejemplo: 1/2, 5/8, 3/4): ")
longitud = float(input("¿Cuántos metros de varilla son?: "))

# Lógica del cálculo
if diametro in pesos_especificos:
    peso_por_metro = pesos_especificos[diametro]
    peso_total = longitud * peso_por_metro
    print(f"El peso total para {longitud}m de acero de {diametro}'' es: {peso_total:.2f} kg")
else:
    print("Lo siento, ese diámetro no está en mi base de datos.")
    