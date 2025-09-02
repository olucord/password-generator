from random import sample

caracteres = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz012345\
6789+-*/~^&%$#@!?.>,;:<()_}[]{'

tamanho_da_senha = 10

senha = ''

for i in sample(caracteres, tamanho_da_senha): 
    senha += i

print(f'Aqui está uma senha de {tamanho_da_senha} caracteres:')
print(senha)