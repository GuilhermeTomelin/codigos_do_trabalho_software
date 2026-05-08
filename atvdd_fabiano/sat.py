tomada_cliente_voltagem = 220 # O ambiente do cliente
def instalar_no_cliente(voltagem):
    if voltagem == 220:
        return "SAT: FUNCIONANDO (Instalado com sucesso no cliente)"
    else:
        return "SAT: FALHOU (A tomada do cliente é diferente)"

print(instalar_no_cliente(tomada_cliente_voltagem))