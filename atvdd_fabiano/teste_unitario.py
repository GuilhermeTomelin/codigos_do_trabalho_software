def acionar_interruptor(acao):
    if acao == "LIGAR":
        return "LIGADO"
    else:
        return "DESLIGADO"

comando = "LIGAR"
resultado = acionar_interruptor(comando)

if resultado == "LIGADO":
    print(f"✅ Teste Unitário: PASSOU (O sistema respondeu corretamente ao comando: {comando})")
else:
    print(f"❌ Teste Unitário: FALHOU (Esperava LIGADO, mas recebeu {resultado})")