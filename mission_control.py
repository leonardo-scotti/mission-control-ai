
# Equipe: Grupo Orion

# Integrantes:
#   Leonardo Scotti Tobias   — RM: 573305
#   Henrique de Souza Aragão — RM: 570529
#   Natan Silva da Costa     — RM: 573100

# Disciplina: Pensamento Computacional e Automação com Python

NOME_MISSAO = "Artemis Deep Scan"
NOME_EQUIPE = "Grupo Orion"

dados_missao = [
    [22, 95, 91, 98, 93],   # Ciclo 1 — início da missão
    [26, 82, 76, 95, 87],   # Ciclo 2 — estabilização dos sistemas
    [32, 67, 61, 90, 71],   # Ciclo 3 — queda parcial de comunicação
    [37, 44, 35, 85, 52],   # Ciclo 4 — alerta de energia
    [41, 25, 17, 76, 33],   # Ciclo 5 — risco operacional crítico
    [35, 58, 29, 81, 48],   # Ciclo 6 — tentativa de recuperação
]

areas_monitoradas = [
    "Temperatura interna",
    "Comunicação com a base",
    "Sistema de energia",
    "Suporte de oxigênio",
    "Estabilidade operacional"
]

def analisar_temperatura(valor):
    if valor < 18:
        return "ATENÇÃO", 1, "Temperatura abaixo do mínimo operacional"
    elif valor <= 30:
        return "NORMAL", 0, "Temperatura estável"
    elif valor <= 35:
        return "ATENÇÃO", 1, "Temperatura elevada"
    else:
        return "CRÍTICO", 2, "Risco de superaquecimento"


def analisar_comunicacao(valor):
    if valor < 30:
        return "CRÍTICO", 2, "Comunicação com a base em nível crítico"
    elif valor < 60:
        return "ATENÇÃO", 1, "Comunicação instável"
    else:
        return "NORMAL", 0, "Comunicação estável"


def analisar_bateria(valor):
    if valor < 20:
        return "CRÍTICO", 2, "Bateria em nível crítico"
    elif valor < 50:
        return "ATENÇÃO", 1, "Bateria abaixo do recomendado"
    else:
        return "NORMAL", 0, "Energia estável"


def analisar_oxigenio(valor):
    if valor < 80:
        return "CRÍTICO", 2, "Oxigênio em nível crítico"
    elif valor < 90:
        return "ATENÇÃO", 1, "Oxigênio abaixo do ideal"
    else:
        return "NORMAL", 0, "Oxigênio adequado"


def analisar_estabilidade(valor):
    if valor < 40:
        return "CRÍTICO", 2, "Estabilidade operacional crítica"
    elif valor < 70:
        return "ATENÇÃO", 1, "Estabilidade operacional reduzida"
    else:
        return "NORMAL", 0, "Estabilidade operacional adequada"


def classificar_ciclo(pontuacao):
    if pontuacao <= 2:
        return "MISSÃO ESTÁVEL"
    elif pontuacao <= 5:
        return "MISSÃO EM ATENÇÃO"
    else:
        return "MISSÃO CRÍTICA"


def gerar_recomendacao(resultados):
    criticos = []
    atencoes = []

    nomes = [
        "Temperatura",
        "Comunicação",
        "Bateria",
        "Oxigênio",
        "Estabilidade"
    ]

    recomendacoes_critico = {
        "Temperatura":   "verificar controle térmico da missão",
        "Comunicação":   "tentar restabelecer contato com a base",
        "Bateria":       "ativar modo de economia de energia",
        "Oxigênio":      "acionar protocolo de suporte à vida",
        "Estabilidade":  "reduzir operações não essenciais"
    }

    for i, (classif, _, _) in enumerate(resultados):
        if classif == "CRÍTICO":
            criticos.append(nomes[i])
        elif classif == "ATENÇÃO":
            atencoes.append(nomes[i])

    if len(criticos) >= 3:
        return "EMERGÊNCIA: Ativar modo de segurança total e priorizar suporte à vida, energia e comunicação."
    elif criticos:
        acoes = "; ".join([recomendacoes_critico[n] for n in criticos])
        return f"Atenção crítica: {acoes}."
    elif atencoes:
        return f"Monitorar sistemas em atenção ({', '.join(atencoes)}) e preparar plano de contingência."
    else:
        return "Manter operação normal e continuar monitoramento."


def analisar_tendencia(riscos_por_ciclo):
    risco_inicial = riscos_por_ciclo[0]
    risco_final = riscos_por_ciclo[-1]

    if risco_final > risco_inicial:
        return "A missão apresentou tendência de PIORA."
    elif risco_final < risco_inicial:
        return "A missão apresentou tendência de MELHORA."
    else:
        return "A missão permaneceu ESTÁVEL em relação ao início."


def identificar_area_mais_afetada(pontos_por_area):
    max_pontos = max(pontos_por_area)
    indice = pontos_por_area.index(max_pontos)
    return indice, areas_monitoradas[indice], max_pontos


def gerar_relatorio_final(riscos_por_ciclo, pontos_por_area, classificacoes):
    n_ciclos = len(dados_missao)

    medias = []
    for col in range(5):
        media = sum(dados_missao[linha][col] for linha in range(n_ciclos)) / n_ciclos
        medias.append(media)

    ciclo_mais_critico = riscos_por_ciclo.index(max(riscos_por_ciclo)) + 1
    risco_medio = sum(riscos_por_ciclo) / n_ciclos
    qtd_criticos = sum(1 for c in classificacoes if c == "MISSÃO CRÍTICA")
    tendencia = analisar_tendencia(riscos_por_ciclo)
    _, area_afetada, _ = identificar_area_mais_afetada(pontos_por_area)

    classif_final = classificar_ciclo(round(risco_medio))

    print("=" * 60)
    print("RELATÓRIO FINAL DA MISSÃO")
    print("=" * 60)
    print(f"Missão: {NOME_MISSAO}")
    print(f"Equipe: {NOME_EQUIPE}")
    print(f"Quantidade de ciclos analisados: {n_ciclos}")
    print()
    print(f"Média de temperatura:   {medias[0]:.2f} °C")
    print(f"Média de comunicação:   {medias[1]:.2f}%")
    print(f"Média de bateria:       {medias[2]:.2f}%")
    print(f"Média de oxigênio:      {medias[3]:.2f}%")
    print(f"Média de estabilidade:  {medias[4]:.2f}%")
    print()
    print(f"Ciclo mais crítico:          Ciclo {ciclo_mais_critico}")
    print(f"Maior pontuação de risco:    {max(riscos_por_ciclo)}")
    print(f"Risco médio da missão:       {risco_medio:.2f}")
    print(f"Quantidade de ciclos críticos: {qtd_criticos}")
    print()
    print(f"Tendência da missão:")
    print(f"  {tendencia}")
    print()
    print("Pontuação acumulada por área:")
    for i, area in enumerate(areas_monitoradas):
        print(f"  {area}: {pontos_por_area[i]} pontos")
    print()
    print(f"Área mais afetada:")
    print(f"  {area_afetada}")
    print()
    print(f"Classificação final da missão:")
    print(f"  {classif_final}")
    print()
    print("Conclusão:")

    if classif_final == "MISSÃO CRÍTICA":
        print("  A missão enfrentou condições críticas severas durante a operação.")
        print("  É necessária intervenção imediata e ativação de protocolos de emergência.")
    elif classif_final == "MISSÃO EM ATENÇÃO":
        print("  A missão apresentou instabilidade relevante durante a operação.")
        print("  Apesar da tentativa de recuperação, sistemas em atenção persistem.")
        print("  A equipe deve manter o plano de contingência ativo.")
    else:
        print("  A missão transcorreu dentro dos parâmetros operacionais normais.")
        print("  Todos os sistemas mantiveram estabilidade satisfatória.")

    print("=" * 60)


def executar_sistema():

    riscos_por_ciclo = []
    pontos_por_area = [0, 0, 0, 0, 0]
    classificacoes = []

    print("=" * 60)
    print("MISSION CONTROL AI")
    print("=" * 60)
    print(f"Missão: {NOME_MISSAO}")
    print(f"Equipe: {NOME_EQUIPE}")
    print(f"Quantidade de ciclos analisados: {len(dados_missao)}")
    print("=" * 60)

    for i, ciclo in enumerate(dados_missao):
        temperatura, comunicacao, bateria, oxigenio, estabilidade = ciclo

        print(f"\nCICLO {i + 1}")
        print("-" * 60)

        r_temp  = analisar_temperatura(temperatura)
        r_com   = analisar_comunicacao(comunicacao)
        r_bat   = analisar_bateria(bateria)
        r_oxi   = analisar_oxigenio(oxigenio)
        r_est   = analisar_estabilidade(estabilidade)

        resultados = [r_temp, r_com, r_bat, r_oxi, r_est]

        print(f"Temperatura:  {temperatura} °C  | {r_temp[0]:<8} | {r_temp[2]}")
        print(f"Comunicação:  {comunicacao}%    | {r_com[0]:<8} | {r_com[2]}")
        print(f"Bateria:      {bateria}%    | {r_bat[0]:<8} | {r_bat[2]}")
        print(f"Oxigênio:     {oxigenio}%    | {r_oxi[0]:<8} | {r_oxi[2]}")
        print(f"Estabilidade: {estabilidade}%    | {r_est[0]:<8} | {r_est[2]}")

        pontuacao_ciclo = 0
        for j, (_, pontos, _) in enumerate(resultados):
            pontuacao_ciclo += pontos
            pontos_por_area[j] += pontos

        classif = classificar_ciclo(pontuacao_ciclo)
        recomendacao = gerar_recomendacao(resultados)

        print()
        print(f"Pontuação de risco do ciclo: {pontuacao_ciclo}")
        print(f"Classificação do ciclo: {classif}")
        print(f"Recomendação: {recomendacao}")

        riscos_por_ciclo.append(pontuacao_ciclo)
        classificacoes.append(classif)

    print()
    gerar_relatorio_final(riscos_por_ciclo, pontos_por_area, classificacoes)


if __name__ == "__main__":
    executar_sistema()
