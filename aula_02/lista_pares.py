n_pares = []

def preencher_lista(n_pares):
    for i in range(2,21,2):
        n_pares.append(i)
    return n_pares

lista_preenchida = preencher_lista(n_pares)

for i in lista_preenchida:
    print("Valor: ", i)