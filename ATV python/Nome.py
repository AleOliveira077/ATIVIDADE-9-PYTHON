# Solicita o nome completo do usuário
nome = input("Digite seu nome completo: ")

# Calcula a quantidade de caracteres (incluindo espaços)
quantidade = len(nome)

# Acessa a primeira e a última letra
primeira_letra = nome[0]
ultima_letra = nome[-1]

# Converte o nome para maiúsculas
nome_maiusculo = nome.upper()

# Exibe os resultados
print(f"Quantidade de caracteres: {quantidade}")
print(f"Primeira letra: {primeira_letra}")
print(f"Última letra: {ultima_letra}")
print(f"Nome em maiúsculas: {nome_maiusculo}")