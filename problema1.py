# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Leidy Jimena Ferrucho Daza
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes


def clasificar_compromiso(duracion, clics):
  """Calcula la clasificación de compromiso de una sesión

  a partir de su duración (en segundos) y número de clics.
  """
  if duracion > 180 and clics > 8:
    return "Alto"
  elif duracion < 60 or clics < 3:
    return "Bajo"
  else:
    return "Medio"


def generar_informe(matriz_sesiones):
  """Recorre la matriz de sesiones y muestra el informe

  con el ID del cliente y su clasificación final.
  """
  print("=" * 48)
  print("   INFORME DE COMPROMISO DE SESIONES")
  print("=" * 48)
  print(f"{'ID Cliente':<15} | {'Duración':<10} | {'Clics':<7} | {'Compromiso'}")
  print("-" * 48)

  for sesion in matriz_sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    # Llamado a la función de clasificación
    nivel = clasificar_compromiso(duracion, clics)

    print(f"{id_cliente:<15} | {duracion:<8} s | {clics:<7} | {nivel}")

  print("=" * 48)


# Programa principal
if __name__ == "__main__":
  # Matriz inicial: [ID del Cliente, Duración (segundos), Número de clics]
  # Incluye casos de prueba para Alto, Bajo y Medio
  sesiones = [
      ["CLI-101", 240, 12],  # Cumple duración > 180 y clics > 8 -> Alto
      ["CLI-102", 45, 5],  # Cumple duración < 60 -> Bajo
      ["CLI-103", 120, 6],  # Caso intermedio -> Medio
      ["CLI-104", 300, 2],  # Cumple clics < 3 -> Bajo
      ["CLI-105", 195, 9],  # Cumple duración > 180 y clics > 8 -> Alto
      ["CLI-106", 180, 8],  # Valores límite exactos -> Medio
  ]

  generar_informe(sesiones) 
  