# Importamos el archivo Operaciones.py que acabamos de crear
# Al hacer esto, podemos usar sus funciones escribiendo Operaciones.nombre_funcion
import Operaciones

def main():
    print("--- CALCULADORA MODULAR ---")
    
    # Solicitamos los números al usuario
    # Usamos float() para permitir decimales
    try:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
    except ValueError:
        print("❌ Error: Por favor ingrese solo números válidos.")
        return # Termina el programa si hay error

    # Solicitamos la operación
    print("\nSeleccione la operación:")
    print("1. Sumar (+)")
    print("2. Restar (-)")
    print("3. Multiplicar (*)")
    print("4. Dividir (/)")
    
    opcion = input("Su elección: ")
    
    resultado = None

    # Lógica para llamar a las funciones del módulo
    if opcion == '1' or opcion == '+':
        resultado = Operaciones.sumar(num1, num2)
        simbolo = "+"
        
    elif opcion == '2' or opcion == '-':
        resultado = Operaciones.restar(num1, num2)
        simbolo = "-"
        
    elif opcion == '3' or opcion == '*':
        resultado = Operaciones.multiplicar(num1, num2)
        simbolo = "*"
        
    elif opcion == '4' or opcion == '/':
        # La validación del cero ya está dentro de la función dividir del módulo
        resultado = Operaciones.dividir(num1, num2)
        simbolo = "/"
        
    else:
        print("\n❌ Opción no válida.")
        return

    # Mostramos el resultado
    print("-------------------------------")
    if resultado == "Error: No se puede dividir por cero.":
        print(resultado)
    else:
        print(f"El resultado de {num1} {simbolo} {num2} es: {resultado}")
    print("-------------------------------")

if __name__ == "__main__":
    main()