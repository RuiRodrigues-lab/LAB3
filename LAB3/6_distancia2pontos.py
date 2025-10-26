import math
"""
File: 6_distancia2pontos.py
----------------------
Calcule a distância entre dois pontos no plano cartesiano
"""

def main():
    coordenada_x1 = int(input("Insira o x1 do coordenada do ponto: "))
    coordenada_y1 = int(input("Insira o y1 do coordenada do ponto: "))
    coordenada_x2 = int(input("Insira o x2 do coordenada do ponto: "))
    coordenada_y2 = int(input("Insira o y2 do coordenada do ponto: "))

    distancia_pontos = math.sqrt((coordenada_x2-coordenada_x1)**2+(coordenada_y2-coordenada_y1)**2)

    print("A distancia entre os dois pontos é de: "+str(distancia_pontos)+".")


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
