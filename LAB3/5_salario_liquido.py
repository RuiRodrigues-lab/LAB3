"""
File: 5_salario_liquido.py
----------------------
Calcula o salário líquido de um trabalhador subtraindo as deduções do salário bruto
"""

def main():
    subsidio_alimentacao = 220
    salario_bruto = float(input("Qual é o salario bruto? "))
    deduções = float(input("Quais são as deduções feitas ao salario bruto? "))
    salario_liquido = salario_bruto - deduções + subsidio_alimentacao
    print("O salario liquido é de "+str(salario_liquido)+".")


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
