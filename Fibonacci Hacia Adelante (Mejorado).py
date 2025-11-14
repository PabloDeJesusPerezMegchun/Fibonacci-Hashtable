"""
Fibonacci hacia adelante (Versión Mejorada)

Alumno: Pablo de Jesús Pérez Megchun
Editado: 13 Nov 2025
"""

def fibAdel(n: int) -> int:
 
    if not isinstance(n, int) or n < 0:
        raise ValueError("La posición de Fibonacci debe ser un entero no negativo.")
    
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    penultimo: int = 0
    ultimo:    int = 1
    
    for _ in range(2, n + 1): 
        penultimo, ultimo = ultimo, penultimo + ultimo
        
    return ultimo

if __name__ == "__main__":
    try:
        n_input = input("¿De qué posición quieres el valor de Fibonacci?: ")
        n = int(n_input)
        print(f"El {n}-ésimo valor de Fibonacci es: {fibAdel(n)}")
    except ValueError as e:
        print(f"Error: {e}")