
# Calificaciones de 8 estudiantes
calificaciones = [15, 12, 18, 9, 14, 11, 17, 8]

# 1. Promedio
promedio = sum(calificaciones) / len(calificaciones)

# 2. Nota más alta y más baja
nota_max = max(calificaciones)
nota_min = min(calificaciones)

# 3. Contar aprobados (nota >= 11)
aprobados = len([nota for nota in calificaciones if nota >= 11])

# 4. Incrementar 1 punto sin pasar de 20
calificaciones_mejoradas = [min(nota + 1, 20) for nota in calificaciones]

# Mostrar resultados
print("📊 Estadísticas del curso")
print(f"Calificaciones originales: {calificaciones}")
print(f"Promedio: {promedio:.2f}")
print(f"Nota más alta: {nota_max}")
print(f"Nota más baja: {nota_min}")
print(f"Cantidad de aprobados: {aprobados}")
print(f"Calificaciones mejoradas: {calificaciones_mejoradas}")
