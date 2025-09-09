def calcular_descuento(cantidad_licencias):  # cantidad_licencias = parámetro
    precio_base = 50
    if cantidad_licencias >= 5:
        descuento = 0.30
    elif cantidad_licencias >= 3:
        descuento = 0.20
    else:
        descuento = 0
    precio_final = cantidad_licencias * precio_base * (1 - descuento)
    return precio_final

# Se llama a la función con un argumento
resultado = calcular_descuento(8)  # 8 = argumento
print(f"Total a pagar: ${resultado:.2f} CLP")
