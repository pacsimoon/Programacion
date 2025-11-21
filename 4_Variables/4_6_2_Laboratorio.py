"""
2. Ejercicios para el tipo de dato float (decimal)
Empresa: "AquaPure" — Purificadora de agua
Situación:
El laboratorio debe registrar la cantidad de litros purificados en distintos tanques.
Ejercicio:
Pide al usuario:
Litros purificados en el tanque A
 
 
Litros purificados en el tanque B
 
 
Objetivo:
Calcular la producción total con decimales.
"""
Tanque_A=input("Ingrese los Litros purificados en el Tanque A:")
Tanque_A=float(Tanque_A)
Tanque_B=input("Ingrese los litros purificados en el Tanque B:")
Tanque_B=float(Tanque_B)
total_produccion=Tanque_A + Tanque_B
print("Total de producción total", total_produccion)
