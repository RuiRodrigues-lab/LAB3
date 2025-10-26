"""
File: 1_media3notas.py
----------------------
Recebe 3 notas e calcula a media
"""

def main():
    nota1 = float(input('Digite a sua primeira nota: '))
    nota2 = float(input('Digite a sua segunda nota: '))
    nota3 = float(input('Digite a sua terceira nota: '))
    media = (nota1 + nota2 + nota3) / 3
    print("A media é "+str(media)+".")


# Esta linha fornecida é necessária no final de um ficheiro Python
# para chamar a função main().
if __name__ == '__main__':
    main()
