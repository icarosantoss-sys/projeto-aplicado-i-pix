# -*- coding: utf-8 -*-
"""
Projeto Aplicado I - Sistema Financeiro de Pagamentos: Pix
Data storytelling (Etapa 3) e diagrama do pipeline (Etapa 4).

Reaproveita os conjuntos de Dados/brutos e redesenha os principais achados
da analise exploratoria no formato de apresentacao: um grafico por mensagem,
cor de destaque apenas no dado que sustenta a mensagem, rotulos diretos no
lugar de legendas e eixos sem elementos desnecessarios.

Saidas:
    Graficos/storytelling/*.png
    Dados/processados/relatorio_storytelling.txt
"""

from pathlib import Path
import re
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.text as mtext

# Mesmo criterio do script 02: textos em ASCII no codigo e acentuacao
# recomposta antes de salvar cada figura.
ACENTOS = {
    "transacoes": "transações", "Transacoes": "Transações",
    "bilhoes": "bilhões", "milhoes": "milhões", "Milhoes": "Milhões",
    "participacao": "participação", "Participacao": "Participação",
    "Instituicoes": "Instituições", "multiplos": "múltiplos",
    "credito": "crédito", "Automatico": "Automático", "lancamento": "lançamento",
    "minimo": "mínimo", "minimos": "mínimos", "salario": "salário",
    "salarios": "salários", "dinamico": "dinâmico", "estatico": "estático",
    "insercao": "inserção", "Insercao": "Inserção", "iniciacao": "iniciação",
    "Exploratoria": "Exploratória", "exploratoria": "exploratória",
    "apresentacao": "apresentação", "Apresentacao": "Apresentação",
    "Ate": "Até", "Usuarios": "Usuários", "usuarios": "usuários",
    "versao": "versão", "Preparacao": "Preparação", "Analise": "Análise",
    "Comunicacao": "Comunicação", "Publicacao": "Publicação", "Relatorio": "Relatório",
    "Gestao": "Gestão", "graficos": "gráficos", "video": "vídeo", "numeros": "números",
    "Evolucao": "Evolução", "automatica": "automática", "transcricao": "transcrição", "transacao": "transação", "mes": "mês",
}
_PADRAO = re.compile(r"\b(" + "|".join(map(re.escape, ACENTOS)) + r")\b")


def acentuar(texto: str) -> str:
    return _PADRAO.sub(lambda m: ACENTOS[m.group(0)], texto)


RAIZ = Path(__file__).resolve().parents[1]
DIR_BRUTOS = RAIZ / "Dados" / "brutos"
DIR_PROC = RAIZ / "Dados" / "processados"
DIR_FIG = RAIZ / "Graficos" / "storytelling"
DIR_FIG.mkdir(parents=True, exist_ok=True)
DIR_PROC.mkdir(parents=True, exist_ok=True)

# Paleta: o verde e reservado para o dado que sustenta a mensagem;
# todo o resto fica em tons de cinza, como contexto.
DESTAQUE = "#2A9D8F"
CONTEXTO = "#B8B8B8"
TEXTO = "#3A3A3A"
TEXTO_SUAVE = "#7A7A7A"

plt.rcParams.update({
    "figure.figsize": (10, 5.4),
    "figure.dpi": 150,
    "font.size": 12,
    "axes.edgecolor": CONTEXTO,
    "axes.labelcolor": TEXTO_SUAVE,
    "xtick.color": TEXTO_SUAVE,
    "ytick.color": TEXTO_SUAVE,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": False,
    "text.color": TEXTO,
})

_relatorio = []


def log(texto: str = "") -> None:
    print(texto)
    _relatorio.append(texto)


def ler(nome: str) -> pd.DataFrame:
    return pd.read_csv(DIR_BRUTOS / nome)


def br(valor: float, casas: int = 1) -> str:
    """Formata numero no padrao brasileiro (virgula decimal)."""
    return f"{valor:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def limpar_eixo_y(ax) -> None:
    ax.spines["left"].set_visible(False)
    ax.set_yticks([])


def salvar_fig(fig, nome: str) -> None:
    fig.canvas.draw()
    for obj in fig.findobj(mtext.Text):
        atual = obj.get_text()
        if atual:
            novo = acentuar(atual)
            if novo != atual:
                obj.set_text(novo)
    caminho = DIR_FIG / nome
    fig.savefig(caminho, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  figura: {caminho.relative_to(RAIZ)}")


# ======================================================================
def antes_e_depois():
    """Mesma informacao em duas versoes: exploratoria e para apresentacao."""
    df = ler("pix_natureza_quantidade.csv")
    anos = df["ano"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    # Versao exploratoria: todas as categorias, legenda e grade
    cores = ["#2A9D8F", "#264653", "#E9C46A", "#E76F51", "#4D4D4D"]
    ax1.stackplot(anos, df["P2P"], df["P2B"], df["B2P"], df["B2B"],
                  df["Governo"], labels=["P2P", "P2B", "B2P", "B2B", "Governo"],
                  colors=cores, alpha=0.9)
    ax1.set_title("Antes: versao exploratoria", loc="left", fontsize=13,
                  color=TEXTO, fontweight="bold")
    ax1.set_ylabel("Participacao (%)")
    ax1.set_xlabel("Ano")
    ax1.grid(True, alpha=0.3, linestyle="--")
    ax1.legend(loc="lower left", fontsize=9, ncol=3, frameon=True)
    ax1.set_xticks(list(anos))
    ax1.set_ylim(0, 100)
    ax1.spines["top"].set_visible(True)
    ax1.spines["right"].set_visible(True)

    # Versao de apresentacao: so as duas series da mensagem
    for col in ["B2P", "B2B", "Governo"]:
        ax2.plot(anos, df[col], color="#E3E3E3", lw=1.5)
    ax2.plot(anos, df["P2P"], color=CONTEXTO, lw=3)
    ax2.plot(anos, df["P2B"], color=DESTAQUE, lw=3.5)
    ax2.text(2025.15, df["P2P"].iloc[-1] + 2, f"Entre pessoas {df['P2P'].iloc[-1]}%",
             color=TEXTO_SUAVE, va="center", fontsize=11)
    ax2.text(2025.15, df["P2B"].iloc[-1] - 2, f"Pessoas para empresas {df['P2B'].iloc[-1]}%",
             color=DESTAQUE, va="center", fontsize=11, fontweight="bold")
    ax2.text(2019.85, df["P2P"].iloc[0], f"{df['P2P'].iloc[0]}%", ha="right",
             va="center", color=TEXTO_SUAVE, fontsize=11)
    ax2.text(2019.85, df["P2B"].iloc[0], f"{df['P2B'].iloc[0]}%", ha="right",
             va="center", color=DESTAQUE, fontsize=11, fontweight="bold")
    ax2.set_title("Depois: versao para apresentacao", loc="left", fontsize=13,
                  color=TEXTO, fontweight="bold")
    ax2.set_xticks(list(anos))
    ax2.set_xlim(2019.5, 2025.1)
    ax2.set_ylim(0, 92)
    limpar_eixo_y(ax2)
    fig.tight_layout(w_pad=4)
    salvar_fig(fig, "s00_antes_e_depois.png")


def crescimento():
    df = ler("pix_transacoes_ano.csv")
    df["var"] = df["quantidade_bi"].pct_change() * 100
    taxa = ((df["quantidade_bi"].iloc[-1] / df["quantidade_bi"].iloc[1]) ** (1 / 4) - 1) * 100
    mult = df["quantidade_bi"].iloc[-1] / df["quantidade_bi"].iloc[1]

    log("1. CRESCIMENTO")
    log(f"   Quantidade 2025: {br(df['quantidade_bi'].iloc[-1])} bilhoes")
    log(f"   Valor 2025: R$ {br(df['valor_rs_bi'].iloc[-1] / 1000)} trilhoes")
    log(f"   Multiplicador 2021-2025: {br(mult)} vezes")
    log(f"   Taxa composta anual 2021-2025: {br(taxa)}%")
    for _, r in df.iloc[2:].iterrows():
        log(f"   Variacao {int(r['ano'])}: {br(r['var'], 0)}%")
    log()

    fig, ax = plt.subplots()
    cores = [CONTEXTO] * (len(df) - 1) + [DESTAQUE]
    ax.bar(df["ano"], df["quantidade_bi"], color=cores, width=0.62)
    for _, r in df.iterrows():
        cor = DESTAQUE if r["ano"] == 2025 else TEXTO
        ax.text(r["ano"], r["quantidade_bi"] + 1.5, br(r["quantidade_bi"]),
                ha="center", fontsize=13, color=cor, fontweight="bold")
    for _, r in df.iterrows():
        ax.text(r["ano"], -4.5, str(int(r["ano"])), ha="center", fontsize=12,
                color=TEXTO)
    for _, r in df.iloc[2:].iterrows():
        ax.text(r["ano"], -10.5, f"+{br(r['var'], 0)}%", ha="center",
                fontsize=11, color=TEXTO_SUAVE)
    ax.text(2020, -10.5, "lancamento", ha="center", fontsize=10, color=TEXTO_SUAVE)
    ax.text(2019.5, -10.5, "Crescimento sobre\no ano anterior", ha="right",
            va="center", fontsize=9, color=TEXTO_SUAVE)
    ax.set_xticks([])
    ax.set_ylim(-14, 90)
    ax.spines["bottom"].set_position(("data", 0))
    limpar_eixo_y(ax)
    ax.set_title("Transacoes Pix por ano (bilhoes)", loc="left", fontsize=12,
                 color=TEXTO_SUAVE)
    salvar_fig(fig, "s01_crescimento.png")


def perfil_de_uso():
    df = ler("pix_natureza_quantidade.csv")
    log("2. PERFIL DE USO (participacao na quantidade)")
    log(f"   P2P: {df['P2P'].iloc[0]}% -> {df['P2P'].iloc[-1]}%")
    log(f"   P2B: {df['P2B'].iloc[0]}% -> {df['P2B'].iloc[-1]}% "
        f"(+{df['P2B'].iloc[-1] - df['P2B'].iloc[0]} p.p.)")
    log()

    fig, ax = plt.subplots()
    anos = df["ano"]
    ax.plot(anos, df["P2P"], color=CONTEXTO, lw=3, marker="o", ms=6)
    ax.plot(anos, df["P2B"], color=DESTAQUE, lw=4, marker="o", ms=7)
    for col, cor, peso in [("P2P", TEXTO_SUAVE, "normal"), ("P2B", DESTAQUE, "bold")]:
        ax.text(2019.8, df[col].iloc[0], f"{df[col].iloc[0]}%", ha="right",
                va="center", color=cor, fontsize=13, fontweight=peso)
    ax.text(2025.2, df["P2P"].iloc[-1] + 3, f"{df['P2P'].iloc[-1]}%  entre pessoas",
            va="center", color=TEXTO_SUAVE, fontsize=13)
    ax.text(2025.2, df["P2B"].iloc[-1] - 3,
            f"{df['P2B'].iloc[-1]}%  pessoas para empresas",
            va="center", color=DESTAQUE, fontsize=13, fontweight="bold")
    ax.set_xticks(list(anos))
    ax.set_xlim(2019.4, 2025.1)
    ax.set_ylim(0, 92)
    ax.tick_params(axis="x", length=0)
    limpar_eixo_y(ax)
    ax.set_title("Participacao na quantidade de transacoes (%)", loc="left",
                 fontsize=12, color=TEXTO_SUAVE)
    salvar_fig(fig, "s02_perfil_de_uso.png")


def baixo_valor():
    df = ler("pix_histograma_faixa_valor_2025.csv")
    tk = ler("pix_ticket.csv").set_index("ano").loc[2025]
    ate_60 = df["p2p_pct"].iloc[:3].sum()
    acima_200 = df["p2p_pct"].iloc[-1]
    log("3. VALOR TIPICO (2025)")
    log(f"   Mediana P2P: R$ {tk['p2p_mediana']} | media P2P: R$ {tk['p2p_media']}")
    log(f"   Mediana P2B: R$ {tk['p2b_mediana']}")
    log(f"   P2P ate R$ 59,99: {ate_60}% | P2P de R$ 200 ou mais: {acima_200}%")
    log()

    rotulos = ["0-20", "20-40", "40-60", "60-80", "80-100", "100-120",
               "120-140", "140-160", "160-180", "180-200", "200+"]
    fig, ax = plt.subplots()
    cores = [DESTAQUE] * 3 + [CONTEXTO] * (len(df) - 3)
    x = range(len(df))
    ax.bar(x, df["p2p_pct"], color=cores, width=0.75)
    for i, v in enumerate(df["p2p_pct"]):
        ax.text(i, v + 0.6, f"{v}%", ha="center", fontsize=11,
                color=DESTAQUE if i < 3 else TEXTO_SUAVE)
    ax.annotate(f"{ate_60}% das transacoes\nentre pessoas ficam\nabaixo de R$ 60",
                xy=(1, 19), xytext=(3.6, 25), fontsize=13, color=DESTAQUE,
                fontweight="bold", va="center",
                arrowprops=dict(arrowstyle="-", color=DESTAQUE, lw=1))
    ax.set_xticks(list(x))
    ax.set_xticklabels(rotulos, fontsize=10)
    ax.set_xlabel("Faixa de valor da transacao (R$)")
    ax.tick_params(axis="x", length=0)
    ax.set_ylim(0, 34)
    limpar_eixo_y(ax)
    ax.set_title("Transacoes entre pessoas por faixa de valor, 2025 (%)",
                 loc="left", fontsize=12, color=TEXTO_SUAVE)
    salvar_fig(fig, "s03_baixo_valor.png")


def forma_de_iniciacao():
    df = ler("pix_forma_de_iniciacao.csv")
    log("4. FORMA DE INICIACAO")
    log(f"   QR Code dinamico: {df['qr_dinamico'].iloc[0]}% -> {df['qr_dinamico'].iloc[-1]}%")
    log(f"   Chave Pix: {df['chave_pix'].iloc[0]}% -> {df['chave_pix'].iloc[-1]}%")
    log()

    fig, ax = plt.subplots()
    anos = df["ano"]
    for col in ["insercao_manual", "qr_estatico"]:
        ax.plot(anos, df[col], color="#E3E3E3", lw=2)
    ax.plot(anos, df["chave_pix"], color=CONTEXTO, lw=3, marker="o", ms=6)
    ax.plot(anos, df["qr_dinamico"], color=DESTAQUE, lw=4, marker="o", ms=7)
    ax.text(2020.8, df["chave_pix"].iloc[0], f"{df['chave_pix'].iloc[0]}%",
            ha="right", va="center", color=TEXTO_SUAVE, fontsize=13)
    ax.text(2020.8, df["qr_dinamico"].iloc[0], f"{df['qr_dinamico'].iloc[0]}%",
            ha="right", va="center", color=DESTAQUE, fontsize=13, fontweight="bold")
    ax.text(2025.15, 44, "Chave Pix 40%", va="center", color=TEXTO_SUAVE, fontsize=13)
    ax.text(2025.15, 36, "QR Code dinamico 40%", va="center", color=DESTAQUE,
            fontsize=13, fontweight="bold")
    ax.text(2025.15, df["insercao_manual"].iloc[-1], "Insercao manual",
            va="center", color=CONTEXTO, fontsize=10)
    ax.text(2025.15, df["qr_estatico"].iloc[-1] - 1, "QR Code estatico",
            va="center", color=CONTEXTO, fontsize=10)
    ax.set_xticks(list(anos))
    ax.set_xlim(2020.5, 2025.1)
    ax.set_ylim(0, 85)
    ax.tick_params(axis="x", length=0)
    limpar_eixo_y(ax)
    ax.set_title("Forma de iniciacao, participacao na quantidade (%)", loc="left",
                 fontsize=12, color=TEXTO_SUAVE)
    salvar_fig(fig, "s04_qr_code.png")


def _afastar(valores: dict, distancia: float) -> dict:
    """Ajusta a altura dos rotulos para que nao se sobreponham."""
    ordem = sorted(valores, key=valores.get)
    pos = {}
    anterior = None
    for chave in ordem:
        y = valores[chave]
        if anterior is not None and y - anterior < distancia:
            y = anterior + distancia
        pos[chave] = y
        anterior = y
    return pos


def _inclinacao(ax, df, col_ini, col_fim, destaque, nomes, titulo):
    """Grafico de inclinacao: valor inicial e final de cada categoria."""
    y_ini = _afastar(df[col_ini].to_dict(), 5.5)
    y_fim = _afastar(df[col_fim].to_dict(), 5.5)
    for idx, r in df.iterrows():
        e_dest = idx == destaque
        cor = DESTAQUE if e_dest else CONTEXTO
        ax.plot([0, 1], [r[col_ini], r[col_fim]], color=cor,
                lw=4 if e_dest else 2, marker="o", ms=7 if e_dest else 5,
                zorder=3 if e_dest else 2)
        peso = "bold" if e_dest else "normal"
        tc = DESTAQUE if e_dest else TEXTO_SUAVE
        ax.text(-0.05, y_ini[idx], f"{nomes[idx]}  {int(r[col_ini])}%", ha="right",
                va="center", fontsize=11, color=tc, fontweight=peso)
        ax.text(1.05, y_fim[idx], f"{nomes[idx]}  {int(r[col_fim])}%", ha="left",
                va="center", fontsize=11, color=tc, fontweight=peso)
    ax.set_xlim(-0.8, 1.8)
    ax.set_ylim(-5, 112)
    ax.set_xticks([0, 1])
    ax.set_xticklabels([col_ini, col_fim], fontsize=12)
    ax.tick_params(axis="x", length=0)
    ax.spines["bottom"].set_visible(False)
    limpar_eixo_y(ax)
    ax.set_title(titulo, loc="left", fontsize=12, color=TEXTO_SUAVE)


def inclusao():
    renda = ler("pix_uso_por_faixa_renda.csv").set_index("ano")
    idade = ler("pix_uso_por_faixa_etaria.csv").set_index("ano")
    usu = ler("pix_usuarios.csv").set_index("ano")
    log("5. INCLUSAO")
    log(f"   Usuarios PF: {br(usu.loc[2020, 'usuarios_pf_mi'], 0)} mi -> "
        f"{br(usu.loc[2025, 'usuarios_pf_mi'], 0)} mi")
    for c in renda.columns:
        log(f"   Renda {c}: {renda.loc[2021, c]}% -> {renda.loc[2025, c]}% "
            f"(+{renda.loc[2025, c] - renda.loc[2021, c]} p.p.)")
    log(f"   Mais de 60 anos: {idade.loc[2020, 'mais_de_60']}% -> "
        f"{idade.loc[2025, 'mais_de_60']}%")
    log()

    r = pd.DataFrame({"2021": renda.loc[2021], "2025": renda.loc[2025]})
    nomes_r = {"ate_1_sm": "Ate 1 SM", "de_1_a_2_sm": "1 a 2 SM",
               "de_2_a_5_sm": "2 a 5 SM", "de_5_a_10_sm": "5 a 10 SM",
               "acima_10_sm": "Acima de 10 SM"}
    cols_i = ["de_20_a_29", "de_30_a_39", "de_40_a_49", "de_50_a_59", "mais_de_60"]
    i = pd.DataFrame({"2020": idade.loc[2020, cols_i], "2025": idade.loc[2025, cols_i]})
    nomes_i = {"de_20_a_29": "20 a 29", "de_30_a_39": "30 a 39",
               "de_40_a_49": "40 a 49", "de_50_a_59": "50 a 59",
               "mais_de_60": "60 ou mais"}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5.4))
    _inclinacao(ax1, r, "2021", "2025", "ate_1_sm", nomes_r,
                "Uso por faixa de renda (%)")
    _inclinacao(ax2, i, "2020", "2025", "mais_de_60", nomes_i,
                "Uso por faixa de idade (%)")
    fig.tight_layout(w_pad=3)
    salvar_fig(fig, "s05_inclusao.png")


def concorrencia():
    df = ler("pix_participacao_por_segmento.csv").set_index("segmento")
    part = ler("pix_participantes.csv").set_index("ano")
    log("6. CONCORRENCIA (participacao na quantidade, otica do pagador)")
    for seg, rr in df.dropna().iterrows():
        log(f"   {seg}: {br(rr['quantidade_2020'])}% -> {br(rr['quantidade_2025'])}%")
    log(f"   Participantes ativos: {part.loc[2020].iloc[0]} -> {part.loc[2025].iloc[0]}")
    log()

    fig, ax = plt.subplots(figsize=(10, 5.4))
    ip = df.loc["Instituicao de pagamento"]
    bc = df.loc["Banco multiplo e CEF"]
    ax.plot([0, 1], [bc["quantidade_2020"], bc["quantidade_2025"]], color=CONTEXTO,
            lw=3, marker="o", ms=7)
    ax.plot([0, 1], [ip["quantidade_2020"], ip["quantidade_2025"]], color=DESTAQUE,
            lw=4.5, marker="o", ms=8)
    ax.text(-0.04, bc["quantidade_2020"], f"Bancos multiplos e CEF  {br(bc['quantidade_2020'])}%",
            ha="right", va="center", fontsize=12, color=TEXTO_SUAVE)
    ax.text(-0.04, ip["quantidade_2020"], f"Instituicoes de pagamento  {br(ip['quantidade_2020'])}%",
            ha="right", va="center", fontsize=12, color=DESTAQUE, fontweight="bold")
    ax.text(1.04, bc["quantidade_2025"] - 1.2, f"{br(bc['quantidade_2025'])}%",
            va="center", fontsize=12, color=TEXTO_SUAVE)
    ax.text(1.04, ip["quantidade_2025"] + 1.2, f"{br(ip['quantidade_2025'])}%",
            va="center", fontsize=12, color=DESTAQUE, fontweight="bold")
    ax.set_xlim(-1.05, 1.2)
    ax.set_ylim(15, 65)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["2020", "2025"], fontsize=12)
    ax.tick_params(axis="x", length=0)
    ax.spines["bottom"].set_visible(False)
    limpar_eixo_y(ax)
    ax.set_title("Participacao na quantidade de transacoes, por segmento (%)",
                 loc="left", fontsize=12, color=TEXTO_SUAVE)
    salvar_fig(fig, "s06_concorrencia.png")


def novos_produtos():
    df = ler("pix_produtos_recentes_2025_mensal.csv")
    der = ler("pix_produtos_derivados_ano.csv").set_index("ano")
    log("7. NOVOS PRODUTOS")
    log(f"   Pix Automatico: {br(df['automatico_qtd_mil'].iloc[0])} mil (jun) -> "
        f"{br(df['automatico_qtd_mil'].iloc[-1])} mil (dez) transacoes/mes")
    log(f"   Iniciacao de pagamento: {br(der.loc[2024, 'iniciacao_pagto_qtd_mi'])} mi -> "
        f"{br(der.loc[2025, 'iniciacao_pagto_qtd_mi'])} mi")
    log(f"   Pix Agendado 2025: {der.loc[2025, 'agendado_qtd_mi']} mi "
        f"(+{br((der.loc[2025, 'agendado_qtd_mi'] / der.loc[2024, 'agendado_qtd_mi'] - 1) * 100, 0)}%)")
    log()

    meses = ["jun", "jul", "ago", "set", "out", "nov", "dez"]
    fig, ax = plt.subplots()
    x = range(len(df))
    ax.plot(x, df["automatico_qtd_mil"], color=DESTAQUE, lw=4, marker="o", ms=7)
    ax.fill_between(x, df["automatico_qtd_mil"], color=DESTAQUE, alpha=0.08)
    ax.text(0, df["automatico_qtd_mil"].iloc[0] + 30, "0,2 mil", ha="center",
            fontsize=12, color=TEXTO_SUAVE)
    ax.text(6, df["automatico_qtd_mil"].iloc[-1] + 30,
            f"{br(df['automatico_qtd_mil'].iloc[-1], 0)} mil", ha="center",
            fontsize=14, color=DESTAQUE, fontweight="bold")
    ax.text(4.75, df["automatico_qtd_mil"].iloc[5] + 25,
            f"{br(df['automatico_qtd_mil'].iloc[5], 0)} mil", ha="right",
            fontsize=11, color=TEXTO_SUAVE)
    ax.set_xticks(list(x))
    ax.set_xticklabels(meses)
    ax.tick_params(axis="x", length=0)
    ax.set_ylim(0, 700)
    limpar_eixo_y(ax)
    ax.set_title("Pix Automatico: transacoes por mes em 2025 (milhares)", loc="left",
                 fontsize=12, color=TEXTO_SUAVE)
    salvar_fig(fig, "s07_pix_automatico.png")


def diagrama_pipeline():
    """Desenha as cinco etapas do pipeline de dados (Etapa 4)."""
    from matplotlib.patches import FancyBboxPatch
    etapas = [
        ("1. Coleta", "Relatorio de Gestao\ndo Pix (BCB)", "valores oficiais"),
        ("2. Preparacao", "Script 01", "18 CSV, base anual\ne checagem"),
        ("3. Analise", "Script 02", "indicadores e\n11 graficos"),
        ("4. Comunicacao", "Script 03", "graficos e numeros\nda apresentacao"),
        ("5. Publicacao", "Git e GitHub", "documento, scripts\ne video"),
    ]
    fig, ax = plt.subplots(figsize=(13, 3.6))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 3.6)
    ax.axis("off")
    larg, gap = 2.2, 0.45
    for i, (titulo, ferramenta, saida) in enumerate(etapas):
        x = 0.1 + i * (larg + gap)
        cor = CONTEXTO if i == 0 else DESTAQUE
        ax.add_patch(FancyBboxPatch((x, 1.25), larg, 1.9, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    facecolor="white", edgecolor=cor, linewidth=2))
        ax.add_patch(FancyBboxPatch((x, 2.55), larg, 0.6, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    facecolor=cor, edgecolor=cor, linewidth=2))
        ax.text(x + larg / 2, 2.85, titulo, ha="center", va="center", fontsize=12,
                fontweight="bold", color="white")
        ax.text(x + larg / 2, 2.15, ferramenta, ha="center", va="center", fontsize=11,
                color=TEXTO, fontweight="bold")
        ax.text(x + larg / 2, 1.6, saida, ha="center", va="center", fontsize=10,
                color=TEXTO_SUAVE)
        if i < len(etapas) - 1:
            ax.annotate("", xy=(x + larg + gap - 0.05, 2.2), xytext=(x + larg + 0.05, 2.2),
                        arrowprops=dict(arrowstyle="-|>", color=DESTAQUE, lw=2))
    x_ini = 0.1 + larg / 2
    x_fim = 0.1 + 4 * (larg + gap) + larg / 2
    ax.plot([x_fim, x_fim, x_ini], [1.2, 0.75, 0.75], color=CONTEXTO, lw=1.5, ls="--")
    ax.annotate("", xy=(x_ini, 1.22), xytext=(x_ini, 0.75),
                arrowprops=dict(arrowstyle="-|>", color=CONTEXTO, lw=1.5, ls="--"))
    ax.text(6.5, 0.3, "Evolucao proposta: leitura automatica da API de dados abertos do Pix, "
            "substituindo a transcricao manual da etapa 1",
            ha="center", va="center", fontsize=10, color=TEXTO_SUAVE, style="italic")
    salvar_fig(fig, "s08_pipeline.png")


def main():
    log("RELATORIO DE APOIO AO DATA STORYTELLING - ETAPA 3")
    log("Numeros usados nos titulos e destaques da apresentacao.")
    log("=" * 60)
    log()
    antes_e_depois()
    crescimento()
    perfil_de_uso()
    baixo_valor()
    forma_de_iniciacao()
    inclusao()
    concorrencia()
    novos_produtos()
    diagrama_pipeline()
    destino = DIR_PROC / "relatorio_storytelling.txt"
    destino.write_text("\n".join(_relatorio) + "\n", encoding="utf-8")
    print(f"  relatorio: {destino.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
