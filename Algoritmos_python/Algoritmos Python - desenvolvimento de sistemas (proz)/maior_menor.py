#este programa compara tres numeros e ira mostrar
#qual e o maior, e o menor e a media desses numeros 

num1 = int (input("digite o primeiro numero: "))
num2 = int (input("digite o segundo numero: "))
num3 = int (input("digite o terceiro numero: "))

#verifica o maior numero
if (num1 > num2) and (num1 > num3):
         maior=num1

elif (num2 > num1) and (num2 > num3):
         maior=num2

else:
         maior=num3

#verifica o menor numero

if (num1 < num2) and (num1 < num3):
         menor=num1

elif (num2 < num1) and (num2 < num3):
         menor=num2

else:
         menor=num3

#calculo da media dos numeros

media = (num1 + num2 + num3) / 3 #aqui ele chama a função media

#exibe os resultaados

print ("\n--------------RESULTADO------------------") #\n e os traços e so para ter uma quebra de linha 
print (f"O MAIOR NUMERO É:{maior}")
print (f"O MENOR NUMERO É:{menor}")
print (f"A MÉDIA DOS NUMEROS É:{media:6.1f}")
#print e para exibir para o usuario a resposta do codigo, chamando as variaveis no final
#e o {6.1f}, isso e para puxar uma formatação no numero para ter uma casa so depois da virgula 

print ("\n---------------------------------")



