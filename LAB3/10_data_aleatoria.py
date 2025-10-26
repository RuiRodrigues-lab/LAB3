import random
"""
File: 10_data_aleatoria.py
----------------------
Calcule uma data aleatória para um evento futuro
"""

def main():
    ano = random.randint(2026, 2050)
    mes = random.randint(1, 12)
    dia = random.randint(1, 30)

    if mes == 2:
        dia = random.randint(1, 28)

    print(str(dia)+"/"+str(mes)+"/"+str(ano))


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
