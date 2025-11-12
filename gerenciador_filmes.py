#1

entrada = input("Digite os títulos dos filmes separados por vírgula: ")

filmes = [titulo.strip() for titulo in entrada.split(",")]

print("\nLista de filmes cadastrados:")
print(filmes)

#2

print(f"\nQuantidade de filmes cadastrados: {len(filmes)}")
print(f"Primeiro filme da lista: {filmes[0]}")
print(f"Último filme da lista: {filmes[-1]}")

#3

novo_filme = input("\nDigite um filme para adicionar ao final da lista: ")
filmes.append(novo_filme)

print("\nLista atualizada:")
print(filmes)

#4

novo_filme = input("\nDigite um filme para adicionar ao início da lista: ")
filmes.insert(0, novo_filme)

print("\nLista atualizada:")
print(filmes)

#5

remover_filme = input("\nDigite um filme para remover da lista: ")
filmes.remove(remover_filme)

print("\nLista atualizada:")
print(filmes)

#6

filmes_alfabeticos = sorted(filmes)

print("\nLista atualizada em ordem alfabética:")
print(filmes_alfabeticos)

#7

filmes_invertidos = list(reversed(filmes))
filmes_alfabeticos_invertidos = list(reversed(filmes_alfabeticos))

print("\nLista atualizada em ordem reversa:")
print(filmes_invertidos)
print("\nLista atualizada em ordem alfabética reversa:")
print(filmes_alfabeticos_invertidos)

#8

copia_lista = filmes.copy()
filmes.clear()

#9
print("\nCópia da lista original:")
print(copia_lista)

print("\nLista original após limpar:")
print(filmes)