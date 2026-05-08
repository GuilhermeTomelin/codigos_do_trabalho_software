def sistema_iluminacao(interruptor, lampada):
    if interruptor == "ON" and lampada == "OK":
        return "Luz Acesa"
    return "Luz Apagada"

# O teste de integração
resultado = sistema_iluminacao("ON", "OK")
print(f"Teste de Integração: {resultado}")