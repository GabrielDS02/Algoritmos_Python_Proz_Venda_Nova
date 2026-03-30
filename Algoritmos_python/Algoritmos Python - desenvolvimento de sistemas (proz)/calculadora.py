#Este programa realiza operações basicas de dois numeros 
#forneciddos pelo usuário


#declaração de variaveis, declarou so duas como float
num1 = float (input("digite o primeiro numero: "))
num2 = float (input("digite o segundo numero: "))


#aqui sao as contas para aparecer para o usuario
soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2 


#aqui e as condições de if e else, se e entao
if num2 != 0:                 
    divisao = num1 / num2

else:
    divisao = "o numero dividido por 0, nao e permitido, e um numero indefinido."


#esse sria para o calculo da media das duas varivaeis declaradas
media = (num1 + num2) / 2

#aqui são os prints de resposta para o usuario 
print ("\n--------------------RESULTADOS---------------------------")
print (f"O RESULTADO DA SUA SOMA: {soma}")
print (f"O RESULTADO DA SUA SUBTRAÇÃO: {subtracao}")
print (f"O RRESULTADO DA SUA MULTIPLICAÇÃO: {multiplicacao}")
print (f"O RESULTADO DA SUA DIVISÃO: {divisao}")
print (f"O RESULTADO DA SUA MÉDIA É: {media}")

print ("--------------------------FIM---------------------------------")




