
def pedir_numero(mensaje, tipo=float):
    while True:
        try:
            valor = tipo(input(mensaje))
            if valor < 0:
                print("El valor no puede ser negativo.")
                continue
            return valor
        except ValueError:
            print("Debes ingresar un número válido.")

def calcular_salario(horas,valorhora):          
    if horas > 40:
        horasextra = horas - 40
        salario = (horas*valorhora) + (horasextra + valorhora*1.5)
    
    else:
        salario = horas * valorhora
        
    return salario

def main():
    print("Bienvenido al modulo de salarios")
    horas = pedir_numero("Ingrese las horas trabajadas: ", int)
    valorhora = pedir_numero("Ingrese el valor por hora: ", float)
    resultado = calcular_salario(horas,valorhora)
    print(f"Su salario es {resultado}")



if __name__ == "__main__":
    main()