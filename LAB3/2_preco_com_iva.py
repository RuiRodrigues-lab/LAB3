"""
File: 2_preco_com_iva.py
----------------------
Calcula o preço final tendo em conta o preço base e o IVA
"""

def main():
    preço_base = float(input('Qual é o preço base? '))
    iva = float(input('Qual é o IVA (%)? '))
    preço_final= preço_base*(iva/100)+preço_base
    print("O preço final é ",str(preço_final))


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
