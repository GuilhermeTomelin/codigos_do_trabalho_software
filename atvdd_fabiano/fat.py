tem_lampada = True
tem_fio = True
manual_incluso = True

if tem_lampada and tem_fio and manual_incluso:
    print("FAT: APROVADO (Pode mandar para o cliente)")
else:
    print("FAT: REPROVADO (Falta alguma coisa)")