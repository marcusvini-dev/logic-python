#  Projeto: Sistema de Aprovação de Emprestimo | Autor: Marcus Vinícius
#Aprovação de empréstimo
idade = int(input("Qual a sua idade: "))
if idade < 18 or idade > 75:
    print("Dados Invalidos")
    exit()
renda =  float(input("Qual a sua renda: "))
if renda <= 0:
    print("Dados Invalidos")
    exit()
emprestimo = float(input("Qual o valor do emprestimo: "))
if emprestimo <= 0:
    print("Dados Invalidos")
    exit()
parcelas = int(input("Qual o numeros de parcelas: "))
if parcelas <= 0:
    print("Dados Invalidos")
    exit()

if idade >= 60 and parcelas > 24:
   print("Emprestimo Negado")
   exit()

valor_parcela = emprestimo / parcelas
limite = renda * 0.30
if valor_parcela > limite:
    print("Emprestimo Negado")
    exit()

negativado = input("Seu nome está negativado: Sim ou Não: ").lower()
if negativado == "sim":
    print("Negado")
    exit()
else:
    print("Aprovado")
