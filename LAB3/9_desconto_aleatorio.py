import random
"""
File: 9_desconto_aleatorio.py
----------------------
Calcule uma percentagem aleatória de desconto para um produto entre x% e y% usando a
função random.uniform()
"""

def main():
    limite_x = float(input("Digite o limite inferior em percentagem (%): "))
    limite_y = float(input("Digite o limite superior em percentagem (%): "))
    desconto_aleatorio = random.uniform(limite_x, limite_y)
    print("O desconto gerado é de: "+str(desconto_aleatorio)+"%.")


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
