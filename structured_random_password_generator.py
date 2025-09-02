from random import sample

letras_maiusculas = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
letras_minusculas = 'abcdefghijklmnopqrstuvwxyz'
numeros = '0123456789'
simbolos = '+-*/~^&%$#@!?.>,;:<()_}[]{'

tamanho_da_senha = 10

conjunto_vazio = set()

def adicionar_caracteres(grupo, porcentagem):
    try:    
        for i in sample(grupo, round(porcentagem*tamanho_da_senha)):
            conjunto_vazio.add(i) 
    except:
        pass        

adicionar_caracteres(letras_maiusculas, 0.2)
adicionar_caracteres(letras_minusculas, 0.2)
adicionar_caracteres(numeros, 0.2)
adicionar_caracteres(simbolos, 0.4)

senha = ''

for i in conjunto_vazio:
    senha += i

print(f'Aqui está uma senha de {tamanho_da_senha} caracteres:')
print(senha)