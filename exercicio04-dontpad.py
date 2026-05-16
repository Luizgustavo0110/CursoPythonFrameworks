from os import system as limp
limp("cls")

nome = input("Nome: ")
dia = input("Dia de nascimento: ")
mes = int(input("Mês de nascimento: "))
ano = int(input("Ano de nascimento: "))

meses = [
    "Janeiro", "Fevereiro", "Março", "Abril",
    "Maio", "Junho", "Julho", "Agosto",
    "Setembro", "Outubro", "Novembro", "Dezembro"
]

mes_texto = meses[mes - 1]

ano_atual = 2026
idade = ano_atual - ano

print(f"\nBem vindo {nome} ao SENAI!!!")
print(f"Sua data de nascimento é {dia}/{mes_texto}/{ano}.")
print(f"Você tem {idade} anos.")