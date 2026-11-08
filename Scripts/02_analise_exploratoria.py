# -*- coding: utf-8 -*-
"""
Projeto Aplicado I - Sistema Financeiro de Pagamentos: Pix
Analise exploratoria dos dados (Etapa 2).

Le os conjuntos gravados por 01_preparacao_dados.py, calcula indicadores
descritivos e gera as figuras usadas no documento do projeto.

Saidas:
    Graficos/*.png
    Dados/processados/relatorio_analise_exploratoria.txt
    Dados/processados/indicadores_calculados.csv
"""

from pathlib import Path
import re
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.text as mtext
from matplotlib.ticker import PercentFormatter

# Os textos dos graficos sao escritos em ASCII no codigo para evitar
# problemas de codificacao. Este mapa recompoe a acentuacao antes de salvar.
ACENTOS = {
    "transacoes": "transações", "Transacoes": "Transações",
    "transacao": "transação", "bilhoes": "bilhões",
    "trilhoes": "trilhões", "milhoes": "milhões", "Milhoes": "Milhões",
    "participacao": "participação", "Participacao": "Participação",
    "distribuicao": "distribuição", "Distribuicao": "Distribuição",
    "transferencia": "transferência", "medio": "médio", "media": "média",
    "Usuarios": "Usuários", "usuarios": "usuários", "juridica": "jurídica",
    "fisica": "física", "etaria": "etária", "Instituicoes": "Instituições",
    "Instituicao": "Instituição", "multiplo": "múltiplo", "credito": "crédito",
    "Adocao": "Adoção", "Automatico": "Automático",
    "aproximacao": "aproximação", "Mes": "Mês", "comercio": "comércio",
}
_PADRAO = re.compile(r"\b(" + "|".join(map(re.escape, ACENTOS)) + r")\b")


def acentuar(texto: str) -> str:
    return _PADRAO.sub(lambda m: ACENTOS[m.group(0)], texto)

RAIZ = Path(__file__).resolve().parents[1]
DIR_BRUTOS = RAIZ / "Dados" / "brutos"
DIR_PROC = RAIZ / "Dados" / "processados"
DIR_FIG = RAIZ / "Graficos"
DIR_FIG.mkdir(parents=True, exist_ok=True)

VERDE = "#2A9D8F"
CINZA = "#4D4D4D"
AZUL = "#264653"
AREIA = "#E9C46A"
CORAL = "#E76F51"
PALETA = [VERDE, AZUL, AREIA, CORAL, CINZA]

plt.rcParams.update({
    "figure.figsize": (9, 5),
    "figure.dpi": 130,
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "grid.linestyle": "--",
    "axes.axisbelow": True,
})

_relatorio = []


def log(texto: str = "") -> None:
    print(texto)
    _relatorio.append(texto)


def ler(nome: str) -> pd.DataFrame:
    return pd.read_csv(DIR_BRUTOS / nome)


def salvar_fig(fig, nome: str) -> None:
    fig.canvas.draw()  # materializa os rotulos de eixo antes de reescrever
    for obj in fig.findobj(mtext.Text):
        atual = obj.get_text()
        if atual:
            novo = acentuar(atual)
            if novo != atual:
                obj.set_text(novo)
    caminho = DIR_FIG / nome
    fig.savefig(caminho, bbox_inches="tight")
    plt.close(fig)
    print(f"  figura: {caminho.relative_to(RAIZ)}")


def cagr(inicial: float, final: float, periodos: int) -> float:
    return ((final / inicial) ** (1 / periodos) - 1) * 100


def eixo_anos(ax, anos) -> None:
    """Forca marcas inteiras de ano no eixo x."""
    valores = sorted({int(a) for a in anos})
    ax.set_xticks(valores)
    ax.set_xticklabels([str(v) for v in valores])


# ======================================================================
def visao_geral_transacoes():
    df = ler("pix_transacoes_ano.csv")
    df["var_qtd_pct"] = df["quantidade_bi"].pct_change() * 100
    df["var_valor_pct"] = df["valor_rs_bi"].pct_change() * 100
    df["ticket_medio_rs"] = df["valor_rs_bi"] * 1e9 / (df["quantidade_bi"] * 1e9)

    log("1. EVOLUCAO DAS TRANSACOES (2020 a 2025)")
    log("-" * 60)
    log(df.to_string(index=False,
                     formatters={"var_qtd_pct": "{:.1f}".format,
                                 "var_valor_pct": "{:.1f}".format,
                                 "ticket_medio_rs": "{:.2f}".format}))
    g_qtd = cagr(df["quantidade_bi"].iloc[1], df["quantidade_bi"].iloc[-1], 4)
    g_val = cagr(df["valor_rs_bi"].iloc[1], df["valor_rs_bi"].iloc[-1], 4)
    log("")
    log(f"CAGR 2021-2025 da quantidade: {g_qtd:.1f}% ao ano")
    log(f"CAGR 2021-2025 do valor:      {g_val:.1f}% ao ano")
    log(f"Quantidade de transacoes multiplicou-se por "
        f"{df['quantidade_bi'].iloc[-1] / df['quantidade_bi'].iloc[1]:.1f} vezes "
        f"entre 2021 e 2025.")
    log("")

    fig, ax1 = plt.subplots()
    ax2 = ax1.twinx()
    ax1.bar(df["ano"], df["quantidade_bi"], color=VERDE, label="Quantidade (bi)")
    ax2.plot(df["ano"], df["valor_rs_bi"] / 1000, color=AZUL, marker="o",
             linewidth=2, label="Valor (R$ tri)")
    ax1.set_xlabel("Ano")
    ax1.set_ylabel("Quantidade de transacoes (bilhoes)")
    ax2.set_ylabel("Valor movimentado (R$ trilhoes)")
    ax2.grid(False)
    ax1.set_title("Pix: quantidade e valor das transacoes por ano")
    linhas = ax1.get_legend_handles_labels()[0] + ax2.get_legend_handles_labels()[0]
    rotulos = ax1.get_legend_handles_labels()[1] + ax2.get_legend_handles_labels()[1]
    ax1.legend(linhas, rotulos, loc="upper left")
    salvar_fig(fig, "01_evolucao_transacoes.png")
    return df


# ======================================================================
def mudanca_de_perfil():
    qtd = ler("pix_natureza_quantidade.csv")
    val = ler("pix_natureza_valor.csv")

    log("2. MUDANCA NO PERFIL DAS TRANSACOES")
    log("-" * 60)
    log("Participacao na QUANTIDADE por natureza (%):")
    log(qtd.to_string(index=False))
    log("")
    log("Participacao no VALOR por natureza (%):")
    log(val.to_string(index=False))
    delta_p2b = qtd["P2B"].iloc[-1] - qtd["P2B"].iloc[0]
    delta_p2p = qtd["P2P"].iloc[-1] - qtd["P2P"].iloc[0]
    log("")
    log(f"P2B (pessoa para empresa) saiu de {qtd['P2B'].iloc[0]}% para "
        f"{qtd['P2B'].iloc[-1]}% da quantidade (+{delta_p2b} p.p.).")
    log(f"P2P (entre pessoas) recuou de {qtd['P2P'].iloc[0]}% para "
        f"{qtd['P2P'].iloc[-1]}% da quantidade ({delta_p2p} p.p.).")
    log(f"No valor, transacoes entre empresas (B2B) passaram de "
        f"{val['B2B'].iloc[0]}% para {val['B2B'].iloc[-1]}% e superaram o P2P "
        f"desde 2023.")
    log("")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)
    for ax, base, titulo in [(axes[0], qtd, "Quantidade"),
                             (axes[1], val, "Valor")]:
        series = [c for c in ["P2P", "P2B", "B2B", "B2P", "Governo"]
                  if c in base.columns]
        base.set_index("ano")[series].plot.area(ax=ax, color=PALETA, alpha=0.9)
        ax.set_title(f"Distribuicao por natureza - {titulo}")
        ax.set_xlabel("Ano")
        ax.set_ylabel("Participacao (%)")
        ax.set_ylim(0, 100)
        eixo_anos(ax, base["ano"])
        ax.legend(loc="lower center", ncol=3, fontsize=9)
    fig.suptitle("Pix: de transferencia entre pessoas a meio de pagamento do varejo")
    salvar_fig(fig, "02_mudanca_de_perfil.png")


# ======================================================================
def ticket_medio_mediana():
    df = ler("pix_ticket.csv")
    log("3. TICKET: MEDIA E MEDIANA (R$, referencia dezembro)")
    log("-" * 60)
    log(df.to_string(index=False))
    log("")
    log(f"Em 2025 a mediana P2P foi de R$ {df['p2p_mediana'].iloc[-1]:.0f} e a "
        f"media R$ {df['p2p_media'].iloc[-1]:.0f}; em P2B a mediana foi de "
        f"R$ {df['p2b_mediana'].iloc[-1]:.0f}.")
    log("A distancia entre media e mediana mostra distribuicao assimetrica: "
        "muitas transacoes de baixo valor e poucas de valor alto.")
    log("")

    fig, ax = plt.subplots()
    ax.plot(df["ano"], df["p2p_media"], marker="o", color=VERDE, label="P2P media")
    ax.plot(df["ano"], df["p2p_mediana"], marker="o", linestyle="--", color=VERDE,
            label="P2P mediana")
    ax.plot(df["ano"], df["p2b_media"], marker="s", color=CORAL, label="P2B media")
    ax.plot(df["ano"], df["p2b_mediana"], marker="s", linestyle="--", color=CORAL,
            label="P2B mediana")
    ax.set_title("Pix: valor medio e mediano das transacoes")
    ax.set_xlabel("Ano")
    ax.set_ylabel("R$")
    eixo_anos(ax, df["ano"])
    ax.legend()
    salvar_fig(fig, "03_ticket_medio_mediana.png")

    hist = ler("pix_histograma_faixa_valor_2025.csv")
    log("Histograma 2025 por faixa de valor (%):")
    log(hist.to_string(index=False))
    log("")
    fig, ax = plt.subplots(figsize=(11, 5))
    x = range(len(hist))
    largura = 0.4
    ax.bar([i - largura / 2 for i in x], hist["p2p_pct"], largura, color=VERDE,
           label="P2P")
    ax.bar([i + largura / 2 for i in x], hist["p2b_pct"], largura, color=CORAL,
           label="P2B")
    ax.set_xticks(list(x))
    ax.set_xticklabels(hist["faixa_valor_rs"], rotation=45, ha="right", fontsize=9)
    ax.yaxis.set_major_formatter(PercentFormatter())
    ax.set_title("Distribuicao das transacoes por faixa de valor em 2025")
    ax.set_ylabel("Participacao")
    ax.legend()
    salvar_fig(fig, "04_histograma_faixa_valor_2025.png")


# ======================================================================
def chaves():
    df = ler("pix_chaves.csv")
    tipo = ler("pix_chaves_por_tipo.csv")
    df["var_total_pct"] = df["chaves_total_mi"].pct_change() * 100
    df["chaves_por_usuario_pf"] = df["chaves_pf_mi"] / ler("pix_usuarios.csv")["usuarios_pf_mi"]

    log("4. CHAVES PIX")
    log("-" * 60)
    log(df.to_string(index=False,
                     formatters={"var_total_pct": "{:.1f}".format,
                                 "chaves_por_usuario_pf": "{:.2f}".format}))
    log("")
    log(f"Ao final de 2025 havia {df['chaves_total_mi'].iloc[-1]:.1f} milhoes de "
        f"chaves, sendo {df['chaves_pf_mi'].iloc[-1] / df['chaves_total_mi'].iloc[-1] * 100:.0f}% "
        f"de pessoas fisicas.")
    log(f"A chave aleatoria passou de {tipo['aleatoria'].iloc[0]}% para "
        f"{tipo['aleatoria'].iloc[-1]}% do total, enquanto o CPF caiu de "
        f"{tipo['cpf'].iloc[0]}% para {tipo['cpf'].iloc[-1]}%.")
    log("")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].bar(df["ano"], df["chaves_pf_mi"], color=VERDE, label="Pessoa fisica")
    axes[0].bar(df["ano"], df["chaves_pj_mi"], bottom=df["chaves_pf_mi"],
                color=AZUL, label="Pessoa juridica")
    axes[0].set_title("Quantidade de chaves Pix (milhoes)")
    axes[0].set_xlabel("Ano")
    axes[0].set_ylabel("Milhoes de chaves")
    eixo_anos(axes[0], df["ano"])
    axes[0].legend()

    cols = ["aleatoria", "celular", "cpf", "email", "cnpj"]
    tipo.set_index("ano")[cols].plot.area(ax=axes[1], color=PALETA, alpha=0.9)
    axes[1].set_title("Distribuicao por tipo de chave (%)")
    axes[1].set_xlabel("Ano")
    axes[1].set_ylabel("Participacao (%)")
    axes[1].set_ylim(0, 100)
    eixo_anos(axes[1], tipo["ano"])
    axes[1].legend(loc="lower center", ncol=3, fontsize=9)
    salvar_fig(fig, "05_chaves.png")


# ======================================================================
def usuarios_e_inclusao():
    usu = ler("pix_usuarios.csv")
    usu["var_pf_pct"] = usu["usuarios_pf_mi"].pct_change() * 100
    usu["var_pj_pct"] = usu["usuarios_pj_mi"].pct_change() * 100

    log("5. USUARIOS E INCLUSAO FINANCEIRA")
    log("-" * 60)
    log(usu.to_string(index=False,
                      formatters={"var_pf_pct": "{:.1f}".format,
                                  "var_pj_pct": "{:.1f}".format}))
    log("")
    log(f"Usuarios pessoa fisica passaram de {usu['usuarios_pf_mi'].iloc[0]:.1f} mi "
        f"para {usu['usuarios_pf_mi'].iloc[-1]:.1f} mi (cerca de 86% da populacao "
        f"adulta em 2025).")
    log(f"Usuarios pessoa juridica chegaram a {usu['usuarios_pj_mi'].iloc[-1]:.1f} mi "
        f"(cerca de 51% das empresas ativas).")

    etaria = ler("pix_uso_por_faixa_etaria.csv")
    renda = ler("pix_uso_por_faixa_renda.csv")
    log("")
    log("Uso do Pix por faixa etaria do pagador (%):")
    log(etaria.to_string(index=False))
    log("")
    log("Uso do Pix por faixa de renda do pagador (%):")
    log(renda.to_string(index=False))
    log("")
    log(f"Entre 2021 e 2025 o uso na faixa de ate 1 salario minimo subiu de "
        f"{renda['ate_1_sm'].iloc[0]}% para {renda['ate_1_sm'].iloc[-1]}%, "
        f"a maior variacao entre as faixas de renda.")
    log(f"Na populacao com mais de 60 anos o uso passou de "
        f"{etaria['mais_de_60'].iloc[0]}% para {etaria['mais_de_60'].iloc[-1]}%.")
    log("")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].bar(usu["ano"] - 0.2, usu["usuarios_pf_mi"], 0.4, color=VERDE,
                label="Pessoa fisica")
    axes[0].bar(usu["ano"] + 0.2, usu["usuarios_pj_mi"], 0.4, color=AZUL,
                label="Pessoa juridica")
    axes[0].set_title("Usuarios que usaram o Pix em dezembro (milhoes)")
    axes[0].set_xlabel("Ano")
    axes[0].set_ylabel("Milhoes de usuarios")
    eixo_anos(axes[0], usu["ano"])
    axes[0].legend()

    for col in renda.columns[1:]:
        axes[1].plot(renda["ano"], renda[col], marker="o", label=col.replace("_", " "))
    axes[1].yaxis.set_major_formatter(PercentFormatter())
    axes[1].set_title("Uso do Pix por faixa de renda do pagador")
    axes[1].set_xlabel("Ano")
    axes[1].set_ylabel("Percentual de uso")
    eixo_anos(axes[1], renda["ano"])
    axes[1].legend(fontsize=8)
    salvar_fig(fig, "06_usuarios_e_inclusao.png")

    fig, ax = plt.subplots()
    for col in etaria.columns[1:]:
        ax.plot(etaria["ano"], etaria[col], marker="o", label=col.replace("_", " "))
    ax.yaxis.set_major_formatter(PercentFormatter())
    ax.set_title("Uso do Pix por faixa etaria do pagador")
    ax.set_xlabel("Ano")
    ax.set_ylabel("Percentual de uso")
    eixo_anos(ax, etaria["ano"])
    ax.legend(fontsize=9)
    salvar_fig(fig, "07_uso_por_faixa_etaria.png")


# ======================================================================
def formas_de_iniciacao():
    df = ler("pix_forma_de_iniciacao.csv")
    log("6. FORMAS DE INICIACAO DA TRANSACAO")
    log("-" * 60)
    log(df.to_string(index=False))
    log("")
    log(f"O QR Code dinamico saltou de {df['qr_dinamico'].iloc[0]}% em 2021 para "
        f"{df['qr_dinamico'].iloc[-1]}% em 2025, no mesmo patamar da chave Pix, "
        f"que recuou de {df['chave_pix'].iloc[0]}% para {df['chave_pix'].iloc[-1]}%.")
    log("O avanco do QR dinamico acompanha o uso do Pix pelo comercio.")
    log("")

    cols = ["chave_pix", "qr_dinamico", "insercao_manual", "qr_estatico", "outros"]
    fig, ax = plt.subplots()
    df.set_index("ano")[cols].plot.area(ax=ax, color=PALETA, alpha=0.9)
    ax.set_title("Distribuicao da quantidade por forma de iniciacao")
    ax.set_xlabel("Ano")
    ax.set_ylabel("Participacao (%)")
    ax.set_ylim(0, 100)
    eixo_anos(ax, df["ano"])
    ax.legend(loc="lower center", ncol=3, fontsize=9)
    salvar_fig(fig, "08_formas_de_iniciacao.png")


# ======================================================================
def concorrencia():
    part = ler("pix_participantes.csv")
    seg = ler("pix_participacao_por_segmento.csv")
    log("7. PARTICIPANTES E CONCORRENCIA")
    log("-" * 60)
    log(part.to_string(index=False))
    log("")
    log("Participacao por segmento (otica do pagador, %):")
    log(seg.to_string(index=False))
    log("")
    log("Entre 2020 e 2025 as instituicoes de pagamento passaram de 25,5% para "
        "cerca de 50% da quantidade de transacoes, enquanto os bancos multiplos "
        "recuaram de 55,8% para cerca de 44%. O IHH permaneceu abaixo de 10%, "
        "faixa de baixa concentracao.")
    log("")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].plot(part["ano"], part["participantes_ativos"], marker="o", color=VERDE)
    axes[0].set_title("Participantes ativos no arranjo Pix")
    axes[0].set_xlabel("Ano")
    axes[0].set_ylabel("Instituicoes")
    eixo_anos(axes[0], part["ano"])

    idx = range(len(seg))
    largura = 0.35
    axes[1].bar([i - largura / 2 for i in idx], seg["quantidade_2020"], largura,
                color=AZUL, label="2020")
    axes[1].bar([i + largura / 2 for i in idx], seg["quantidade_2025"], largura,
                color=VERDE, label="2025")
    axes[1].set_xticks(list(idx))
    axes[1].set_xticklabels([acentuar(s) for s in seg["segmento"]],
                            rotation=20, ha="right", fontsize=9)
    axes[1].set_title("Participacao na quantidade de transacoes por segmento")
    axes[1].set_ylabel("Participacao (%)")
    axes[1].legend()
    salvar_fig(fig, "09_concorrencia.png")


# ======================================================================
def produtos_recentes():
    ano = ler("pix_produtos_derivados_ano.csv")
    mensal = ler("pix_produtos_recentes_2025_mensal.csv")
    gov = ler("pix_transacoes_governo.csv")

    log("8. PRODUTOS DERIVADOS E FUNCIONALIDADES RECENTES")
    log("-" * 60)
    log("Series anuais (Pix Agendado, Saque, Troco, Iniciacao de pagamento):")
    log(ano.to_string(index=False))
    log("")
    log("Series mensais de 2025 (Pix Automatico e Pix por aproximacao):")
    log(mensal.to_string(index=False))
    log("")
    var_agendado = (ano["agendado_qtd_mi"].iloc[-1] / ano["agendado_qtd_mi"].iloc[-2] - 1) * 100
    log(f"O Pix Agendado alcancou {ano['agendado_qtd_mi'].iloc[-1]:.0f} milhoes de "
        f"transacoes em 2025 (+{var_agendado:.0f}% frente a 2024).")
    log(f"A iniciacao de pagamento via Open Finance saltou de "
        f"{ano['iniciacao_pagto_qtd_mi'].iloc[-2]:.2f} mi para "
        f"{ano['iniciacao_pagto_qtd_mi'].iloc[-1]:.2f} mi de transacoes em 2025.")
    log(f"O Pix Automatico saiu de {mensal['automatico_qtd_mil'].iloc[0]:.1f} mil "
        f"para {mensal['automatico_qtd_mil'].iloc[-1]:.0f} mil transacoes entre "
        f"junho e dezembro de 2025.")
    log(f"Transacoes com entes publicos somaram "
        f"{gov['entes_publicos_qtd_mi'].iloc[-1]:.0f} milhoes em 2025 "
        f"(+44% frente a 2024).")
    log("")

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    axes[0].bar(ano["ano"], ano["agendado_qtd_mi"], color=VERDE)
    axes[0].set_title("Pix Agendado: transacoes por ano (milhoes)")
    axes[0].set_xlabel("Ano")
    axes[0].set_ylabel("Milhoes de transacoes")
    eixo_anos(axes[0], ano["ano"])

    axes[1].plot(mensal["mes"], mensal["automatico_qtd_mil"], marker="o",
                 color=VERDE, label="Pix Automatico (mil)")
    axes[1].plot(mensal["mes"], mensal["aproximacao_qtd_mi"] * 1000, marker="s",
                 color=CORAL, label="Pix por aproximacao (mil)")
    axes[1].set_title("Adocao mensal em 2025")
    axes[1].set_xlabel("Mes")
    axes[1].set_ylabel("Milhares de transacoes")
    axes[1].tick_params(axis="x", rotation=45)
    axes[1].legend()
    salvar_fig(fig, "10_produtos_recentes.png")


def chave_aleatoria_e_comercio():
    tipo = ler("pix_chaves_por_tipo.csv")
    nat = ler("pix_natureza_quantidade.csv")
    nat["b2b_p2b"] = nat["B2B"] + nat["P2B"]

    aleatoria = tipo["aleatoria"].to_numpy(dtype=float)
    b2b_p2b = nat["b2b_p2b"].to_numpy(dtype=float)

    r_nivel, p_nivel = stats.pearsonr(aleatoria, b2b_p2b)
    r_delta, p_delta = stats.pearsonr(np.diff(aleatoria), np.diff(b2b_p2b))

    log("9. CHAVE ALEATORIA E EXPANSAO DO PIX COMERCIAL")
    log("-" * 60)
    log("Participacao da chave aleatoria e da soma B2B+P2B na quantidade, por ano:")
    tabela = pd.DataFrame({"ano": nat["ano"], "aleatoria_pct": aleatoria,
                           "b2b_mais_p2b_pct": b2b_p2b})
    log(tabela.to_string(index=False))
    log("")
    log(f"Correlacao de Pearson entre os niveis das duas series: "
        f"r = {r_nivel:.2f} (p = {p_nivel:.3f}).")
    log(f"Correlacao de Pearson entre as variacoes anuais das duas series: "
        f"r = {r_delta:.2f} (p = {p_delta:.3f}).")
    log("A correlacao em nivel e forte, mas cai e deixa de ser significativa "
        "quando se analisam as variacoes ano a ano, o que sugere que o "
        "resultado em nivel reflete sobretudo a tendencia de crescimento "
        "conjunta das duas series, e nao necessariamente uma relacao direta "
        "entre elas.")
    log("")

    fig, ax = plt.subplots()
    ax.scatter(aleatoria, b2b_p2b, color=VERDE, s=60, zorder=3)
    for x, y, ano in zip(aleatoria, b2b_p2b, nat["ano"]):
        ax.annotate(str(ano), (x, y), textcoords="offset points",
                    xytext=(6, 4), fontsize=9)
    ax.set_xlabel("Participacao da chave aleatoria (%)")
    ax.set_ylabel("Participacao B2B + P2B na quantidade (%)")
    ax.set_title("Pix: chave aleatoria e transacoes com empresas")
    salvar_fig(fig, "11_chave_aleatoria_comercio.png")

    return r_nivel, p_nivel, r_delta, p_delta


# ======================================================================
def main():
    log("=" * 60)
    log("RELATORIO DE ANALISE EXPLORATORIA - PIX")
    log("Fonte primaria: Banco Central do Brasil, Relatorio de Gestao do Pix")
    log("2023-2025, e portal de Dados Abertos do Pix.")
    log("=" * 60)
    log("")

    df_trans = visao_geral_transacoes()
    mudanca_de_perfil()
    ticket_medio_mediana()
    chaves()
    usuarios_e_inclusao()
    formas_de_iniciacao()
    concorrencia()
    produtos_recentes()
    chave_aleatoria_e_comercio()

    log("10. SINTESE DOS ACHADOS")
    log("-" * 60)
    log("a) O Pix cresce em ritmo elevado em quantidade e valor, com "
        "desaceleracao relativa esperada a medida que se aproxima da "
        "universalizacao entre adultos.")
    log("b) O uso migrou de transferencias entre pessoas para pagamentos ao "
        "varejo: P2B ja responde por 43% da quantidade em 2025.")
    log("c) As transacoes sao majoritariamente de baixo valor; a diferenca "
        "entre media e mediana confirma forte assimetria.")
    log("d) A adocao e ampla entre faixas de renda, idade e genero, "
        "o que sustenta a leitura do Pix como vetor de inclusao financeira.")
    log("e) O mercado se desconcentrou: instituicoes de pagamento assumiram "
        "metade da quantidade de transacoes, com IHH em faixa baixa.")
    log("f) Novos produtos (Pix Automatico, por aproximacao, iniciacao via "
        "Open Finance) ainda tem escala pequena, mas curva de adocao "
        "acelerada em 2025.")
    log("")

    # Indicadores consolidados
    indic = df_trans.copy()
    indic.to_csv(DIR_PROC / "indicadores_calculados.csv", index=False,
                 encoding="utf-8")
    (DIR_PROC / "relatorio_analise_exploratoria.txt").write_text(
        "\n".join(_relatorio) + "\n", encoding="utf-8")
    print(f"\n  relatorio: {(DIR_PROC / 'relatorio_analise_exploratoria.txt').relative_to(RAIZ)}")
    print("Analise exploratoria concluida.")


if __name__ == "__main__":
    main()
