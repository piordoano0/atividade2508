
def eh_bissexto(ano):
    if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
        return True
    else:
        return False

def contar_bissextos(ano_inicial, ano_final):
   
    if ano_inicial < 2000 or ano_final > 4000:
        print("Erro: Os anos devem estar entre 2000 e 4000.")
        return

    if ano_inicial > ano_final:
        print("Erro: O ano inicial não pode ser maior que o ano final.")
        return

    contador = 0
    for ano in range(ano_inicial, ano_final + 1):
        if eh_bissexto(ano):
            contador += 1

    print("Quantidade de anos bissextos entre", ano_inicial, "e", ano_final, "é:", contador)

print("=== Contador de Anos Bissextos ===")
inicio = int(input("Digite o ano inicial (a partir de 2000): "))
fim = int(input("Digite o ano final (até 4000): "))

contar_bissextos(inicio, fim)