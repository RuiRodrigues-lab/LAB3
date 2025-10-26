import math
"""
File: 8_raiz_quadrada.py
----------------------
Calcule a raiz quadrada de um número usando a função math.sqrt()
"""

def main():
    numero = float(input("Qual é o numero? "))
    raiz_quadrada = math.sqrt(numero)
    print("A raiz quadrada é "+str(raiz_quadrada)+".")


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
