import math
"""
File: 4_area_circulo.py
----------------------
Calcula a area de um circulo
"""

def main():
    raio = float(input("Qual é o raio do circulo? "))
    pi = math.pi
    area_circulo = pi*(pi**2)
    print("A area do circulo é "+str(area_circulo)+"m^2")


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
