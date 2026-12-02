print("""
███    ███ ██   ██                                                                  
████  ████ ██   ██                                                                  
██ ████ ██ ███████                                                                  
██  ██  ██ ██   ██                                                                  
██      ██ ██   ██                                                                  
                                                                                    
███████ ████████ ██████  ███████ ███████ ████████ ██     ██ ███████  █████  ██████  
██         ██    ██   ██ ██      ██         ██    ██     ██ ██      ██   ██ ██   ██ 
███████    ██    ██████  █████   █████      ██    ██  █  ██ █████   ███████ ██████  
     ██    ██    ██   ██ ██      ██         ██    ██ ███ ██ ██      ██   ██ ██   ██ 
███████    ██    ██   ██ ███████ ███████    ██     ███ ███  ███████ ██   ██ ██   ██ 
""")
# Gestão de Stocks – Moda em Rede: aplicação de consola que permite a uma cadeia de lojas de roupa consultar o stock, registar entradas de mercadoria e vendas, transferir artigos entre lojas e ver estatísticas e alertas de stock baixo.
# Os dados estão guardados em duas listas (lojas e artigos) e numa matriz (lista de listas) onde cada linha é uma loja e cada coluna é um artigo.
# Nota: os dados não são guardados em ficheiro, por isso voltam aos valores iniciais sempre que o programa é reiniciado.


# ----------------------------------------------------------------------
# FUNÇÕES DE APRESENTAÇÃO E DE LEITURA DE DADOS
# ----------------------------------------------------------------------

def mostrar_titulo(texto):
    """Mostra um título centrado entre duas linhas de '='."""
    print("\n" + "=" * 52)
    print(texto.center(52))
    print("=" * 52)


def mostrar_menu():
    """Mostra as opções do menu principal."""
    mostrar_titulo("MH STREETWEAR - GESTÃO DE STOCKS")
    print("  1 - Consultar stock")
    print("  2 - Registar entrada de mercadoria")
    print("  3 - Registar venda")
    print("  4 - Transferir stock entre lojas")
    print("  5 - Estatísticas e alertas")
    print("  0 - Terminar")


def pausar():
    """Espera que o utilizador leia o resultado antes de voltar ao menu."""
    input("\nPrime ENTER para continuar...")


def pedir_inteiro(mensagem, minimo, maximo):
    """Pede um número inteiro entre minimo e maximo e repete a pergunta
    até o utilizador escrever um valor válido. Devolve o número (int)."""
    while True:
        texto = input(mensagem).strip()
        # isdecimal() só aceita dígitos de 0 a 9, por isso "-5" ou "abc" são recusados
        if texto.isdecimal() and minimo <= int(texto) <= maximo:
            return int(texto)
        print("  Valor inválido! Escreve um número inteiro entre", minimo, "e", str(maximo) + ".")


def confirmar(mensagem):
    """Pergunta 's' ou 'n' e devolve True se o utilizador confirmar."""
    while True:
        resposta = input(mensagem + " (s/n): ").strip().lower()
        if resposta == "s":
            return True
        elif resposta == "n":
            return False
        print("  Responde apenas com 's' ou 'n'.")


def nome_artigo(artigos, indice):
    """Devolve o texto 'código - designação' de um artigo."""
    return artigos[indice][0] + " - " + artigos[indice][1]


def escolher_loja(lojas, mensagem):
    """Mostra as lojas numeradas e devolve o ÍNDICE da loja escolhida (começa em 0)."""
    print("\nLojas:")
    for i in range(len(lojas)):
        print(f"  {i + 1} - {lojas[i]}")
    numero = pedir_inteiro(mensagem, 1, len(lojas))
    return numero - 1  # o utilizador vê 1, 2, 3... mas a lista começa em 0


def escolher_artigo(artigos, mensagem):
    """Mostra os artigos numerados e devolve o ÍNDICE do artigo escolhido (começa em 0)."""
    print("\nArtigos:")
    for i in range(len(artigos)):
        print(f"  {i + 1} - {nome_artigo(artigos, i)}")
    numero = pedir_inteiro(mensagem, 1, len(artigos))
    return numero - 1


# ----------------------------------------------------------------------
# FUNÇÕES DE CÁLCULO E DE ATUALIZAÇÃO DO STOCK
# ----------------------------------------------------------------------

def calcular_stock_artigo(stock, indice_artigo):
    """Soma a quantidade de um artigo em todas as lojas (percorre a coluna da matriz)."""
    total = 0  # acumulador
    for loja in range(len(stock)):
        total += stock[loja][indice_artigo]
    return total


def calcular_stock_loja(stock, indice_loja):
    """Soma a quantidade de todos os artigos de uma loja (percorre a linha da matriz)."""
    total = 0  # acumulador
    for artigo in range(len(stock[indice_loja])):
        total += stock[indice_loja][artigo]
    return total


def registar_entrada(stock, loja, artigo, quantidade):
    """Soma a quantidade recebida ao stock da loja."""
    stock[loja][artigo] += quantidade


def registar_venda(stock, loja, artigo, quantidade):
    """Subtrai a quantidade vendida. Devolve True se a venda foi feita
    e False se não existe stock suficiente (neste caso não altera nada)."""
    if quantidade > stock[loja][artigo]:
        return False
    stock[loja][artigo] -= quantidade
    return True


def transferir_stock(stock, origem, destino, artigo, quantidade):
    """Passa unidades da loja de origem para a loja de destino.
    Devolve True se a transferência foi feita e False se for inválida."""
    if origem == destino:
        return False
    if quantidade > stock[origem][artigo]:
        return False
    stock[origem][artigo] -= quantidade
    stock[destino][artigo] += quantidade
    return True


# ----------------------------------------------------------------------
# FUNÇÕES DAS OPÇÕES DO MENU
# ----------------------------------------------------------------------

def mostrar_stock_loja(lojas, artigos, stock, indice_loja):
    """Mostra uma tabela com todos os artigos de uma loja."""
    print(f"\nStock da loja {lojas[indice_loja]}:")
    print(f"  {'Artigo':<24}{'Quantidade':>10}")
    print("  " + "-" * 34)
    for i in range(len(artigos)):
        print(f"  {nome_artigo(artigos, i):<24}{stock[indice_loja][i]:>10}")
    print("  " + "-" * 34)
    print(f"  {'Total da loja':<24}{calcular_stock_loja(stock, indice_loja):>10}")


def mostrar_artigo_em_todas_as_lojas(lojas, artigos, stock, indice_artigo):
    """Mostra a quantidade de um artigo em cada loja e o total da cadeia."""
    print(f"\nArtigo {nome_artigo(artigos, indice_artigo)}:")
    print(f"  {'Loja':<24}{'Quantidade':>10}")
    print("  " + "-" * 34)
    for i in range(len(lojas)):
        print(f"  {lojas[i]:<24}{stock[i][indice_artigo]:>10}")
    print("  " + "-" * 34)
    print(f"  {'Total da cadeia':<24}{calcular_stock_artigo(stock, indice_artigo):>10}")


def mostrar_visao_geral(lojas, artigos, stock):
    """Mostra a matriz completa (artigos nas linhas, lojas nas colunas) com totais."""
    cabecalho = f"{'Artigo':<24}"
    for loja in lojas:
        cabecalho += f"{loja:>10}"
    cabecalho += f"{'Total':>9}"
    print("\n" + cabecalho)
    print("-" * len(cabecalho))
    # ciclos encadeados: o de fora percorre os artigos, o de dentro percorre as lojas
    for a in range(len(artigos)):
        linha = f"{nome_artigo(artigos, a):<24}"
        for l in range(len(lojas)):
            linha += f"{stock[l][a]:>10}"
        linha += f"{calcular_stock_artigo(stock, a):>9}"
        print(linha)


def consultar_stock(lojas, artigos, stock):
    """Submenu de consulta de stock."""
    opcao = ""
    while opcao != "0":
        mostrar_titulo("CONSULTAR STOCK")
        print("  1 - Stock de todos os artigos de uma loja")
        print("  2 - Quantidade de um artigo em todas as lojas")
        print("  3 - Quantidade total de um artigo na cadeia")
        print("  4 - Visão geral (todas as lojas e artigos)")
        print("  0 - Voltar ao menu principal")
        opcao = input("Escolhe uma opção: ").strip()

        if opcao == "1":
            loja = escolher_loja(lojas, "Escolhe a loja: ")
            mostrar_stock_loja(lojas, artigos, stock, loja)
            pausar()
        elif opcao == "2":
            artigo = escolher_artigo(artigos, "Escolhe o artigo: ")
            mostrar_artigo_em_todas_as_lojas(lojas, artigos, stock, artigo)
            pausar()
        elif opcao == "3":
            artigo = escolher_artigo(artigos, "Escolhe o artigo: ")
            total = calcular_stock_artigo(stock, artigo)
            print(f"\nA cadeia tem {total} unidade(s) de {nome_artigo(artigos, artigo)}.")
            pausar()
        elif opcao == "4":
            mostrar_visao_geral(lojas, artigos, stock)
            pausar()
        elif opcao != "0":
            print("  Opção inválida! Escolhe um número entre 0 e 4.")


def fazer_entrada(lojas, artigos, stock):
    """Pede os dados de uma entrada de mercadoria e atualiza o stock."""
    mostrar_titulo("ENTRADA DE MERCADORIA")
    loja = escolher_loja(lojas, "Loja que recebeu a mercadoria: ")
    artigo = escolher_artigo(artigos, "Artigo recebido: ")
    # a quantidade tem de ser um inteiro positivo (mínimo 1)
    quantidade = pedir_inteiro("Quantidade recebida: ", 1, 100000)

    antes = stock[loja][artigo]
    registar_entrada(stock, loja, artigo, quantidade)
    print(f"\nEntrada registada! {nome_artigo(artigos, artigo)} em {lojas[loja]}: {antes} -> {stock[loja][artigo]} unidades.")
    pausar()


def fazer_venda(lojas, artigos, stock, limite):
    """Pede os dados de uma venda, valida o stock e atualiza a matriz."""
    mostrar_titulo("REGISTO DE VENDA")
    loja = escolher_loja(lojas, "Loja onde foi feita a venda: ")
    artigo = escolher_artigo(artigos, "Artigo vendido: ")
    print(f"\nStock disponível em {lojas[loja]}: {stock[loja][artigo]} unidade(s).")
    quantidade = pedir_inteiro("Quantidade vendida: ", 1, 100000)

    antes = stock[loja][artigo]
    if registar_venda(stock, loja, artigo, quantidade):
        print(f"\nVenda registada! {nome_artigo(artigos, artigo)} em {lojas[loja]}: {antes} -> {stock[loja][artigo]} unidades.")
        # alerta se o stock total do artigo ficar abaixo do limite mínimo
        total = calcular_stock_artigo(stock, artigo)
        if total < limite:
            print(f"  ATENÇÃO: stock baixo! A cadeia só tem {total} unidade(s) de {nome_artigo(artigos, artigo)}.")
    else:
        print(f"\nStock insuficiente! {lojas[loja]} só tem {antes} unidade(s) de {nome_artigo(artigos, artigo)}.")
        print("  A venda não foi registada.")
    pausar()


def fazer_transferencia(lojas, artigos, stock):
    """Pede os dados de uma transferência entre lojas, valida e atualiza a matriz."""
    mostrar_titulo("TRANSFERÊNCIA ENTRE LOJAS")
    origem = escolher_loja(lojas, "Loja de ORIGEM: ")
    destino = escolher_loja(lojas, "Loja de DESTINO: ")

    # não faz sentido transferir de uma loja para ela própria
    if origem == destino:
        print("\nA loja de origem e a de destino têm de ser diferentes! Transferência cancelada.")
        pausar()
        return  # sai da função sem fazer mais nada

    artigo = escolher_artigo(artigos, "Artigo a transferir: ")
    print(f"\nStock disponível em {lojas[origem]}: {stock[origem][artigo]} unidade(s).")
    quantidade = pedir_inteiro("Quantidade a transferir: ", 1, 100000)

    if quantidade > stock[origem][artigo]:
        print(f"\nStock insuficiente! {lojas[origem]} só tem {stock[origem][artigo]} unidade(s). Transferência cancelada.")
    elif confirmar(f"\nTransferir {quantidade} x {nome_artigo(artigos, artigo)} de {lojas[origem]} para {lojas[destino]}?"):
        transferir_stock(stock, origem, destino, artigo, quantidade)
        print("\nTransferência concluída!")
        print(f"  {lojas[origem]}: {stock[origem][artigo]} unidade(s)")
        print(f"  {lojas[destino]}: {stock[destino][artigo]} unidade(s)")
    else:
        print("\nTransferência cancelada.")
    pausar()


def apresentar_estatisticas(lojas, artigos, stock, limite):
    """Calcula e mostra o stock total por artigo, máximos, mínimos e alertas."""
    mostrar_titulo("ESTATÍSTICAS E ALERTAS")

    # 1) Stock total de cada artigo (guardado numa lista para usar nos cálculos seguintes)
    totais = []
    for a in range(len(artigos)):
        totais.append(calcular_stock_artigo(stock, a))

    print("\nStock total de cada artigo:")
    for a in range(len(artigos)):
        print(f"  {nome_artigo(artigos, a):<24}{totais[a]:>6}")

    # 2) Artigo com mais e com menos stock (guardamos primeiro o valor máximo e mínimo)
    maior = totais[0]
    menor = totais[0]
    for a in range(len(totais)):
        if totais[a] > maior:
            maior = totais[a]
        if totais[a] < menor:
            menor = totais[a]

    print(f"\nArtigo(s) com MAIS stock ({maior} unidades):")
    for a in range(len(totais)):
        if totais[a] == maior:  # se houver empate, mostra todos os artigos empatados
            print("  -", nome_artigo(artigos, a))
    print(f"Artigo(s) com MENOS stock ({menor} unidades):")
    for a in range(len(totais)):
        if totais[a] == menor:
            print("  -", nome_artigo(artigos, a))

    # 3) Artigos abaixo do limite mínimo (contador)
    print(f"\nArtigos abaixo do limite mínimo de {limite} unidades:")
    contador = 0
    for a in range(len(totais)):
        if totais[a] < limite:
            print(f"  - {nome_artigo(artigos, a)} ({totais[a]} unidades)")
            contador += 1
    if contador == 0:
        print("  Nenhum. Todos os artigos têm stock suficiente.")
    print(f"Total de artigos abaixo do limite: {contador}")

    # 4) Loja com mais e com menos artigos em stock
    totais_lojas = []
    for l in range(len(lojas)):
        totais_lojas.append(calcular_stock_loja(stock, l))

    maior_loja = totais_lojas[0]
    menor_loja = totais_lojas[0]
    for l in range(len(totais_lojas)):
        if totais_lojas[l] > maior_loja:
            maior_loja = totais_lojas[l]
        if totais_lojas[l] < menor_loja:
            menor_loja = totais_lojas[l]

    print("\nStock total de cada loja:")
    for l in range(len(lojas)):
        print(f"  {lojas[l]:<24}{totais_lojas[l]:>6}")
    print(f"\nLoja(s) com MAIS artigos em stock ({maior_loja} unidades):")
    for l in range(len(totais_lojas)):
        if totais_lojas[l] == maior_loja:
            print("  -", lojas[l])
    print(f"Loja(s) com MENOS artigos em stock ({menor_loja} unidades):")
    for l in range(len(totais_lojas)):
        if totais_lojas[l] == menor_loja:
            print("  -", lojas[l])
    pausar()


# ----------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ----------------------------------------------------------------------

# Lista com os nomes das lojas (a posição na lista = linha da matriz)
lojas = ["Lisboa", "Paris", "Londres"]

# Lista de artigos: cada artigo é [código, designação] (posição = coluna da matriz)
artigos = [
    ["C001", "Camisola"],
    ["C002", "Calças"],
    ["C003", "Casaco"],
    ["C004", "Bolsa"],
    ["C005", "Boné"],
]
# Matriz de quantidades: stock[loja][artigo]
stock = [
    [9, 17, 10, 12, 21],   # Lisboa
    [16, 12, 3, 9, 15],    # Paris
    [4, 9, 8, 18, 20],     # Londres
]
limite_minimo = 10  # abaixo deste stock total, o artigo gera um alerta
opcao = ""
while opcao != "0":
    mostrar_menu()
    opcao = input("Escolhe uma opção: ").strip()
    if opcao == "1":
        consultar_stock(lojas, artigos, stock)
    elif opcao == "2":
        fazer_entrada(lojas, artigos, stock)
    elif opcao == "3":
        fazer_venda(lojas, artigos, stock, limite_minimo)
    elif opcao == "4":
        fazer_transferencia(lojas, artigos, stock)
    elif opcao == "5":
        apresentar_estatisticas(lojas, artigos, stock, limite_minimo)
    elif opcao == "0":
        print("\nAté à próxima! Programa terminado.")
    else:
        print("  Opção inválida! Escolhe um número entre 0 e 5.")