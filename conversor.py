def c_to_f(c):
    return (c * 9/5) + 32

def f_to_c(f):
    return (f - 32) * 5/9

def c_to_k(c):
    return c + 273.15

def k_to_c(k):
    return k - 273.15

def mostrar_menu():
    print("\n=== CONVERSOR DE TEMPERATURAS ===")
    print("1. Celsius → Fahrenheit")
    print("2. Fahrenheit → Celsius")
    print("3. Celsius → Kelvin")
    print("4. Kelvin → Celsius")
    print("5. Salir")

while True:
    mostrar_menu()
    opcion = input("Elige una opción: ")

    if opcion == "1":
        c = float(input("Ingresa °C: "))
        print("Resultado:", c_to_f(c), "°F")

    elif opcion == "2":
        f = float(input("Ingresa °F: "))
        print("Resultado:", f_to_c(f), "°C")

    elif opcion == "3":
        c = float(input("Ingresa °C: "))
        print("Resultado:", c_to_k(c), "K")

    elif opcion == "4":
        k = float(input("Ingresa K: "))
        print("Resultado:", k_to_c(k), "°C")

    elif opcion == "5":
        print("¡Adiós!")
        break

    else:
        print("Opción inválida, intenta otra vez.")
f
