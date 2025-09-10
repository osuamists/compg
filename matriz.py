import numpy as np

class Matrix:
    def __init__(self):
        pass
    
    # 1. Matriz 1D (vetor) de 5 elementos inteiros aleatórios
    def matrix_d1(self):
        output = np.random.randint(0, 10, 5)
        return output

    # 2. Matriz 2D (3x3) com valores inteiros de 1 a 9
    def matrix_2d(self):
        output = np.arange(1, 10).reshape((3, 3))
        return output

    # 3. Transposta de uma matriz 3x2
    def transposed(self):
        matrix = np.array([[1, 2], [3, 4], [5, 6]])
        output = matrix.T
        return output

    # 4. Soma de duas matrizes 2x2
    def sum_2d(self):
        a = np.array([[1, 2], [3, 4]])
        b = np.array([[4, 3], [2, 1]])
        output = a + b
        return output

    # 5. Broadcasting: soma de matriz 3x3 com vetor 1D de 3 elementos
    def broadcasting(self):
        m = np.ones((3, 3), dtype=int)
        v = np.array([10, 20, 30])
        output = m + v  # Broadcasting horizontal
        return output

def main():
    matriz = Matrix()
    
    result = matriz.matrix_d1()
    print(f"Exemplo 1 - Vetor 1D com 5 elementos: \n{result}\n")
    
    result = matriz.matrix_2d()
    print(f"Exemplo 2 - Matriz 2D 3x3 (1 a 9): \n{result}\n")
    
    result = matriz.transposed()
    print(f"Exemplo 3 - Transposta de uma matriz 3x2: \n{result}\n")
    
    result = matriz.sum_2d()
    print(f"Exemplo 4 - Soma de duas matrizes 2x2: \n{result}\n")
    
    result = matriz.broadcasting()
    print(f"Exemplo 5 - Broadcasting (soma matriz 3x3 e vetor): \n{result}\n")

if __name__ == "__main__":
    main()
