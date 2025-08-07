# main.py

# Função para ler uma matriz de um arquivo .txt
def ler_matriz(arquivo):
    matriz = []
    with open(arquivo, 'r') as f:
        for linha in f:
            numeros = list(map(int, linha.strip().split()))
            matriz.append(numeros)
    return matriz

# Função para verificar se a matriz é quadrada
def matriz_quadrada(matriz):
    linhas = len(matriz)
    return all(len(linha) == linhas for linha in matriz)

# Função para somar dois números
def soma(a, b):
    return a + b

# Função para multiplicar dois números
def multiplica(a, b):
    return a * b

# Função para multiplicar duas matrizes usando soma e multiplica
def multiplicar_matrizes(A, B):
    n = len(A)
    resultado = [[0]*n for _ in range(n)]
    print("\nPasso a passo da multiplicação:\n")
    for i in range(n):
        for j in range(n):
            soma_total = 0
            passo = []
            for k in range(n):
                mult = multiplica(A[i][k], B[k][j])
                passo.append(f"{A[i][k]}*{B[k][j]}={mult}")
                soma_total = soma(soma_total, mult)
            resultado[i][j] = soma_total
            print(f"C[{i}][{j}] = {' + '.join(passo)} = {soma_total}")
    return resultado

# Função para exibir uma matriz
def exibir_matriz(nome, matriz):
    print(f"\nMatriz {nome}:")
    for linha in matriz:
        print(" ".join(map(str, linha)))

# Leitura das matrizes dos arquivos
matrizA = ler_matriz("matrizA.txt")
matrizB = ler_matriz("matrizB.txt")

# Verificação se são quadradas
if not matriz_quadrada(matrizA) or not matriz_quadrada(matrizB):
    print("Erro: Uma das matrizes não é quadrada!")
    exit()

# Exibindo as matrizes
exibir_matriz("A", matrizA)
exibir_matriz("B", matrizB)

# Multiplicando e exibindo resultado
resultado = multiplicar_matrizes(matrizA, matrizB)
exibir_matriz("Resultado", resultado)
