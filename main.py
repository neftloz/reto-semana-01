import sys

def limpiar_valor(valor):
    valor_sin_espacios = valor.strip()
    caracteres_validos = "0123456789.-"
    resultado = ""
    
    for letra in valor_sin_espacios:
        if letra in caracteres_validos:
            resultado += letra
            
    return resultado

def procesar_linea(linea):
    linea = linea.strip() 
    
    if not linea:
        return 0
        
    valores = linea.split(',') 
    suma = 0
    
    for val in valores:
        val_limpio = limpiar_valor(val)
        
        if not val_limpio:
            continue 
            
        try:
            numero = int(float(val_limpio))
            suma += numero
        except ValueError:
            pass
            
    return suma

def main():
    for linea in sys.stdin:
        resultado = procesar_linea(linea)
        print(resultado)

if __name__ == "__main__":
    main()
    # Fin del script