"""
Fundamentos de Programación (213022_643) - Fase 5 Evaluación Final POA
Problema 1: Evaluación del nivel de compromiso de sesiones.
Autor: Adolfo Valdivieso Vidal.
"""

import random
import copy

def crear_sesiones(num_sesiones):
  """funcion que crea datos de sesiones de usuarios no reproducibles."""
  matriz = []

  for i in range(num_sesiones):
    duracion_sesion = random.randint(1,250)
    numero_de_clics = random.randint(1,16)
    id_cliente = random.randint(1, 100)
    sesion = [id_cliente, duracion_sesion, numero_de_clics]
    matriz.append(sesion)

  return matriz

def crear_sesiones_fijas():
  """Funcion que crea datos de sesiones de usuarios fijos para pruebas."""
  sesiones = [
    [1, 200, 10],   #alto
    [2, 120, 5],    #medio
    [3, 45, 12],    #bajo
    [4, 150, 2],    #bajo
    [5, 180, 8],    #medio
    [6, 181, 9],    #alto
    [7, 60, 3],     #medio
  ]
  return sesiones

def clasificar_compromiso(duracion, clics):
  """Funcion para clasificar el nivel de compromiso de una sesion de usuario."""
  if duracion > 180 and clics > 8:
    return "Alto"
  elif duracion < 60 or clics < 3:
    return "Bajo"
  else:
    return "Medio"

def agregar_clasificacion(sesiones):
  """Funcion que recorre todas las sesiones y les agrega el valor de la clasificación."""
  sesiones_copia = copy.deepcopy(sesiones)
  for sesion in sesiones_copia:
    _, duracion_sesion, numero_de_clics = sesion
    clasificacion = clasificar_compromiso(duracion_sesion, numero_de_clics)
    sesion.append(clasificacion)

  return sesiones_copia

def imprimir_informe(sesiones):
  """Funcion que imprime el reporte de la clasificacion de sesiones."""
  for sesion in sesiones:
    id_cliente, duracion_sesion, numero_de_clics, clasificacion = sesion
    print(f"ID de cliente {id_cliente},"
          f" duración de sesión: {duracion_sesion}s," 
          f" clics: {numero_de_clics},"
          f" tiene clasificación de compromiso: {clasificacion}.")

if __name__ == "__main__":
  sesiones = crear_sesiones_fijas() #sesiones fijas para pruebas
  # sesiones = crear_sesiones(5)

  sesiones_clasificadas = agregar_clasificacion(sesiones)

  print("Informe de clasificacion de sesiones.\n")
  imprimir_informe(sesiones_clasificadas)