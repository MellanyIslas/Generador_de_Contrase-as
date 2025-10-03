# generador_contraseñas.py

import random
import string

def generar_contraseña(longitud):
    """
    Genera una contraseña segura combinando letras, números y símbolos.
    """
    if longitud < 8:
        print("Advertencia: Se recomienda una longitud de al menos 8 caracteres para una contraseña segura.")

    caracteres = string.ascii_letters + string.digits + string.punctuation
    contraseña = ''.join(random.choice(caracteres) for i in range(longitud))
    return contraseña

if __name__ == "__main__":
    try:
        longitud_deseada = int(input("Ingresa la longitud deseada para tu nueva contraseña: "))
        if longitud_deseada <= 0:
            print("Por favor, ingresa una longitud mayor a cero.")
        else:
            nueva_contraseña = generar_contraseña(longitud_deseada)
            print(f"\nTu nueva contraseña segura es: {nueva_contraseña}")
    except ValueError:
        print("\nError: Ingresa un número válido para la longitud.")