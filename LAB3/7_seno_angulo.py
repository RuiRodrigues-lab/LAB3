import math
"""
File: 7_seno_angulo.py
----------------------
Calcula o seno de um ângulo em radianos usando a função math.sin()
"""

def main():
    angulo_radianos = float(input("Qual é o ângulo em radianos? "))
    seno = math.sin(angulo_radianos)
    print("O seno é de "+str(seno)+".")


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
