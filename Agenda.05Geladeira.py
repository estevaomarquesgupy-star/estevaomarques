nome = input ("Digite o aparelho que deseja pesquisar: ")
Potência = input ("Digite a potência do aparelho em Watts: ")
Tempo = input ("Digite o tempo de uso do aparelho em horas: ")

#entrada de dados
nota1 = float(Potência) * float(Tempo)

#Saída de Dados

print(f"A consumo de energia do {nome} é de {nota1} kWh.")