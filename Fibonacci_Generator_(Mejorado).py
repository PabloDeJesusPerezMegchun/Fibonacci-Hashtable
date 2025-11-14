"""
Fibonacci con función Generator (Versión Mejorada)

Alumno: Pablo de Jesus Perez Megchun
Editado: 13 Nov  2025
"""
from typing import Generator

def fibGen(n: int) -> Generator[int, None, None]:
    
    if not isinstance(n, int) or n < 0:
        raise ValueError("La posición de Fibonacci debe ser un entero no negativo.")
    
    if n >= 0:
        yield 0 
    
    if n >= 1:
        yield 1 
    
    penultimo: int = 0
    ultimo:    int = 1
    
    for _ in range(2, n + 1): 
        penultimo, ultimo = ultimo, penultimo + ultimo
        yield ultimo

if __name__ == "__main__":
    try:
        n_input = input("¿Fibonacci hasta la posición?: ")
        n = int(n_input)
        
        print(f"Secuencia de Fibonacci hasta la posición {n}:")
        for i in fibGen(n):    
            print(i)
            
    except ValueError as e:
        print(f"Error: {e}")