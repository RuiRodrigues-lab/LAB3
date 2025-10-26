"""
File: 3_imc.py
----------------------
indique o que faz este programa
"""

def main():
    peso = float(input('Qual é a sua peso? '))
    altura = float(input('Qual é o seu altura? '))
    imc = peso / (altura**2)
    print("O seu IMC é de "+str(imc)+".")


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
