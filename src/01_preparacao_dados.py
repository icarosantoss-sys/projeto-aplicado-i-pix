# -*- coding: utf-8 -*-
"""
Projeto Aplicado I - Sistema Financeiro de Pagamentos: Pix
Etapa de preparacao dos dados.

Este script reune as series historicas do Pix divulgadas pelo Banco Central
do Brasil no "Relatorio de Gestao do Pix 2023-2025" e no portal de Dados
Abertos (https://dadosabertos.bcb.gov.br/dataset/pix). Cada bloco de dados
tem o grafico ou a tabela de origem indicado em comentario.

Saidas:
    dados/brutos/*.csv          series transcritas da fonte oficial
    dados/processados/base_indicadores_anuais.csv
    dados/processados/checagem_consistencia.txt
"""

from pathlib import Path
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
DIR_BRUTOS = RAIZ / "dados" / "brutos"
DIR_PROC = RAIZ / "dados" / "processados"
DIR_BRUTOS.mkdir(parents=True, exist_ok=True)
DIR_PROC.mkdir(parents=True, exist_ok=True)


def salvar(df: pd.DataFrame, nome: str) -> None:
    caminho = DIR_BRUTOS / nome
    df.to_csv(caminho, index=False, encoding="utf-8")
    print(f"  gravado: {caminho.relative_to(RAIZ)}  ({len(df)} linhas)")


def main() -> None:
    print("Preparando conjuntos de dados do Pix ...")

    # ------------------------------------------------------------------
    # 1. Transacoes por ano - Graficos 2.1.1 e 2.1.2
    #    Quantidade em bilhoes de transacoes; valor em R$ bilhoes.
    # ------------------------------------------------------------------
    transacoes_ano = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "quantidade_bi": [0.2, 9.4, 24.0, 41.7, 63.4, 79.8],
            "valor_rs_bi": [151, 5204, 10891, 17117, 26407, 35328],
        }
    )
    salvar(transacoes_ano, "pix_transacoes_ano.csv")

    # ------------------------------------------------------------------
    # 2. Distribuicao da QUANTIDADE por natureza - Grafico 2.1.3 (%)
    #    Governo fica abaixo de 1% em todo o periodo (arredonda para 0).
    # ------------------------------------------------------------------
    natureza_qtd = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "B2B": [2, 3, 3, 3, 3, 4],
            "B2P": [6, 9, 7, 7, 9, 9],
            "P2B": [6, 14, 21, 32, 39, 43],
            "P2P": [85, 74, 69, 58, 49, 44],
        }
    )
    natureza_qtd["Governo"] = (
        100 - natureza_qtd[["B2B", "B2P", "P2B", "P2P"]].sum(axis=1)
    ).clip(lower=0)
    salvar(natureza_qtd, "pix_natureza_quantidade.csv")

    # ------------------------------------------------------------------
    # 3. Distribuicao do VALOR por natureza - Grafico 2.1.4 (%)
    #    Series B2B, B2P, Governo e P2P (P2B tem participacao residual
    #    no valor por concentrar transacoes de baixo ticket).
    # ------------------------------------------------------------------
    natureza_valor = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "B2B": [37, 35, 37, 39, 43, 47],
            "B2P": [11, 12, 13, 13, 13, 12],
            "Governo": [6, 10, 10, 11, 12, 12],
            "P2P": [46, 42, 39, 35, 31, 28],
        }
    )
    natureza_valor["P2B_residual"] = (
        100 - natureza_valor[["B2B", "B2P", "Governo", "P2P"]].sum(axis=1)
    ).clip(lower=0)
    salvar(natureza_valor, "pix_natureza_valor.csv")

    # ------------------------------------------------------------------
    # 4. Ticket - mediana e media em R$ - Graficos 2.1.8, 2.1.9 e 2.1.10
    #    Referencia: dezembro de cada ano.
    # ------------------------------------------------------------------
    ticket = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "p2p_mediana": [138, 57, 50, 47, 46, 50],
            "p2p_media": [458, 288, 257, 243, 258, 273],
            "p2b_mediana": [160, 51, 40, 25, 27, 25],
            "p2b_media": [794, 313, 195, 125, 121, 115],
            "total_mediana": [150, 60, 50, 40, 39, 36],
            "total_media": [858, 508, 432, 380, 408, 443],
        }
    )
    salvar(ticket, "pix_ticket.csv")

    # ------------------------------------------------------------------
    # 5. Histograma de transacoes de 2025 por faixa de valor
    #    Graficos 2.1.5 (P2P) e 2.1.6 (P2B), faixas de R$ 20,00 (%).
    # ------------------------------------------------------------------
    faixas = [
        "0 a 19,99", "20 a 39,99", "40 a 59,99", "60 a 79,99", "80 a 99,99",
        "100 a 119,99", "120 a 139,99", "140 a 159,99", "160 a 179,99",
        "180 a 199,99", "200 ou mais",
    ]
    histograma_2025 = pd.DataFrame(
        {
            "faixa_valor_rs": faixas,
            "p2p_pct": [30, 18, 11, 5, 3, 6, 2, 3, 1, 1, 21],
            "p2b_pct": [40, 24, 12, 4, 3, 5, 2, 1, 1, 1, 8],
        }
    )
    salvar(histograma_2025, "pix_histograma_faixa_valor_2025.csv")

    # ------------------------------------------------------------------
    # 6. Chaves Pix por tipo de usuario - Grafico 2.2.1 (milhoes)
    #    Referencia: dezembro de cada ano.
    # ------------------------------------------------------------------
    chaves = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "chaves_pf_mi": [128.1, 365.7, 525.6, 664.6, 777.2, 875.4],
            "chaves_pj_mi": [5.8, 15.5, 25.2, 34.0, 39.5, 44.7],
        }
    )
    chaves["chaves_total_mi"] = chaves["chaves_pf_mi"] + chaves["chaves_pj_mi"]
    salvar(chaves, "pix_chaves.csv")

    # ------------------------------------------------------------------
    # 7. Distribuicao por tipo de chave - Grafico 2.2.2 (%)
    # ------------------------------------------------------------------
    chaves_tipo = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "aleatoria": [26, 36, 42, 46, 48, 50],
            "celular": [22, 22, 20, 19, 18, 17],
            "cpf": [34, 26, 21, 19, 17, 16],
            "email": [15, 15, 15, 15, 15, 15],
            "cnpj": [2, 2, 2, 2, 2, 2],
        }
    )
    salvar(chaves_tipo, "pix_chaves_por_tipo.csv")

    # ------------------------------------------------------------------
    # 8. Usuarios que enviaram ou receberam ao menos um Pix em dezembro
    #    Graficos 2.3.1 (PF) e 2.3.7 (PJ), em milhoes de usuarios unicos.
    # ------------------------------------------------------------------
    usuarios = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "usuarios_pf_mi": [34.13, 90.35, 113.51, 128.65, 140.70, 148.13],
            "usuarios_pj_mi": [2.57, 6.70, 8.37, 9.71, 11.03, 12.77],
        }
    )
    salvar(usuarios, "pix_usuarios.csv")

    # ------------------------------------------------------------------
    # 9. Percentual de uso do Pix por faixa etaria do pagador
    #    Grafico 2.3.3 (%), referencia dezembro de cada ano.
    # ------------------------------------------------------------------
    faixa_etaria = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "ate_19": [0, 0, 3, 7, 14, 21],
            "de_20_a_29": [12, 49, 71, 83, 91, 94],
            "de_30_a_39": [26, 69, 83, 90, 94, 96],
            "de_40_a_49": [22, 64, 79, 86, 90, 91],
            "de_50_a_59": [15, 46, 62, 71, 77, 80],
            "mais_de_60": [9, 30, 41, 48, 53, 56],
        }
    )
    salvar(faixa_etaria, "pix_uso_por_faixa_etaria.csv")

    # ------------------------------------------------------------------
    # 10. Percentual de uso do Pix por faixa de renda do pagador
    #     Grafico 2.3.4 (%), dezembro de 2021 a 2025. s.m. = salario minimo.
    # ------------------------------------------------------------------
    faixa_renda = pd.DataFrame(
        {
            "ano": [2021, 2022, 2023, 2024, 2025],
            "ate_1_sm": [37, 52, 59, 65, 71],
            "de_1_a_2_sm": [53, 68, 76, 81, 81],
            "de_2_a_5_sm": [65, 74, 80, 85, 87],
            "de_5_a_10_sm": [73, 82, 87, 90, 89],
            "acima_10_sm": [74, 83, 88, 91, 86],
        }
    )
    salvar(faixa_renda, "pix_uso_por_faixa_renda.csv")

    # ------------------------------------------------------------------
    # 11. Distribuicao das transacoes por genero do pagador
    #     Graficos 2.3.5 (quantidade) e 2.3.6 (valor), em %.
    # ------------------------------------------------------------------
    genero = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "qtd_homens": [55, 52, 52, 51, 51, 51],
            "qtd_mulheres": [45, 48, 48, 49, 49, 49],
            "valor_homens": [63, 61, 60, 59, 59, 59],
            "valor_mulheres": [37, 39, 40, 41, 41, 41],
        }
    )
    salvar(genero, "pix_distribuicao_por_genero.csv")

    # ------------------------------------------------------------------
    # 12. Participantes ativos no arranjo - Grafico 2.4.1
    # ------------------------------------------------------------------
    participantes = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "participantes_ativos": [742, 769, 795, 806, 877, 926],
        }
    )
    salvar(participantes, "pix_participantes.csv")

    # ------------------------------------------------------------------
    # 13. Participacao por segmento na otica do pagador - texto da secao
    #     2.4 e Grafico 2.4.4 (dezembro de 2025). Valores em %.
    # ------------------------------------------------------------------
    segmento = pd.DataFrame(
        {
            "segmento": ["Instituicao de pagamento", "Banco multiplo e CEF",
                         "Cooperativa de credito"],
            "quantidade_2020": [25.5, 55.8, None],
            "quantidade_2025": [49.83, 44.34, 3.21],
            "valor_2020": [9.7, 74.5, None],
            "valor_2025": [21.33, 66.47, 7.34],
        }
    )
    salvar(segmento, "pix_participacao_por_segmento.csv")

    # ------------------------------------------------------------------
    # 14. Distribuicao da quantidade por forma de iniciacao
    #     Grafico 2.1.13 (%), 2021 a 2025.
    # ------------------------------------------------------------------
    iniciacao = pd.DataFrame(
        {
            "ano": [2021, 2022, 2023, 2024, 2025],
            "chave_pix": [76, 68, 55, 45, 40],
            "insercao_manual": [16, 15, 13, 12, 12],
            "qr_dinamico": [5, 12, 24, 35, 40],
            "qr_estatico": [3, 5, 8, 8, 8],
        }
    )
    iniciacao["outros"] = (
        100 - iniciacao[["chave_pix", "insercao_manual", "qr_dinamico",
                         "qr_estatico"]].sum(axis=1)
    ).clip(lower=0)
    salvar(iniciacao, "pix_forma_de_iniciacao.csv")

    # ------------------------------------------------------------------
    # 15. Transacoes de entes publicos e P2G - Graficos 2.1.11 e 2.1.12
    #     Quantidade em milhoes; valor em R$ bilhoes.
    # ------------------------------------------------------------------
    governo = pd.DataFrame(
        {
            "ano": [2020, 2021, 2022, 2023, 2024, 2025],
            "entes_publicos_qtd_mi": [0.3, 9.9, 49.3, 100.4, 195.9, 282.7],
            "entes_publicos_valor_rs_bi": [0.3, 13.1, 55.5, 123.6, 253.8, 407.9],
            "p2g_qtd_mi": [None, 7.2, 32.6, 67.8, 117.1, 172.2],
            "p2g_valor_rs_bi": [None, 1.6, 8.1, 18.6, 36.8, 64.9],
        }
    )
    salvar(governo, "pix_transacoes_governo.csv")

    # ------------------------------------------------------------------
    # 16. Produtos derivados - series anuais
    #     Pix Agendado (Grafico 2.1.18): quantidade em milhoes, valor R$ bi.
    #     Pix Saque (Grafico 2.1.19): quantidade em milhoes, valor R$ milhoes.
    #     Pix Troco (Grafico 2.1.20): quantidade em milhares, valor R$ milhoes.
    #     Iniciacao de pagamento / Open Finance (Grafico 2.1.14):
    #         quantidade em milhoes, valor R$ bilhoes.
    # ------------------------------------------------------------------
    produtos_ano = pd.DataFrame(
        {
            "ano": [2021, 2022, 2023, 2024, 2025],
            "agendado_qtd_mi": [8, 40, 84, 130, 204],
            "agendado_valor_rs_bi": [33, 149, 364, 664, 1001],
            "saque_qtd_mi": [None, 3.2, 10.0, 16.2, 19.5],
            "saque_valor_rs_mi": [None, 435.1, 1949.1, 4014.2, 5481.0],
            "troco_qtd_mil": [0.3, 38.8, 91.4, 116.0, 102.3],
            "troco_valor_rs_mi": [None, 4.7, 13.1, 18.5, 19.4],
            "iniciacao_pagto_qtd_mi": [None, 0.64, 2.39, 7.39, 64.53],
            "iniciacao_pagto_valor_rs_bi": [None, 0.13, 0.76, 3.17, 15.30],
        }
    )
    salvar(produtos_ano, "pix_produtos_derivados_ano.csv")

    # ------------------------------------------------------------------
    # 17. Produtos recentes - serie mensal de 2025
    #     Pix Automatico (Graficos 2.1.16 e 2.1.17)
    #     Pix por aproximacao (Grafico 2.1.15)
    # ------------------------------------------------------------------
    produtos_2025_mensal = pd.DataFrame(
        {
            "mes": ["2025-06", "2025-07", "2025-08", "2025-09",
                    "2025-10", "2025-11", "2025-12"],
            "automatico_qtd_mil": [0.2, 1.7, 28.6, 92.3, 185.1, 282.3, 599.1],
            "automatico_valor_rs_mi": [0.1, 1.1, 3.6, 7.3, 24.2, 26.6, 133.2],
            "automatico_recebedores": [44, 162, 275, 392, 864, 1073, 1050],
            "aproximacao_qtd_mi": [0.04, 0.59, 0.61, 0.56, 0.96, 1.22, 1.30],
            "aproximacao_valor_rs_mi": [0.09, 1.78, 28.38, 28.23, 25.85, 47.70, 57.60],
        }
    )
    salvar(produtos_2025_mensal, "pix_produtos_recentes_2025_mensal.csv")

    # ------------------------------------------------------------------
    # 18. Indicadores de destaque - Infografico 11 e boxes "Voce sabia?"
    # ------------------------------------------------------------------
    destaques = pd.DataFrame(
        {
            "indicador": [
                "Valor movimentado em dez/2025 (R$ trilhoes)",
                "Transacoes em dez/2025 (bilhoes)",
                "Chaves Pix registradas ao final de 2025 (milhoes)",
                "Usuarios PF com Pix em dez/2025 (milhoes)",
                "Usuarios PJ com Pix em dez/2025 (milhoes)",
                "Recorde de transacoes em um dia (05/12/2025)",
                "Recorde de valor em um dia em 19/12/2025 (R$)",
                "Portabilidades de chave concluidas ate 2025 (milhoes)",
                "Reivindicacoes de chave concluidas ate 2025 (milhoes)",
                "IHH do pagador por quantidade em 2025 (%)",
                "IHH do recebedor por quantidade em 2025 (%)",
            ],
            "valor": [
                3.7, 7.8, 920.1, 148.0, 12.0, 313339328, 193473609406.39,
                105.8, 7.3, 9.0, 5.3,
            ],
        }
    )
    destaques.to_csv(DIR_BRUTOS / "pix_indicadores_destaque.csv",
                     index=False, encoding="utf-8")
    print(f"  gravado: {(DIR_BRUTOS / 'pix_indicadores_destaque.csv').relative_to(RAIZ)}"
          f"  ({len(destaques)} linhas)")

    # ==================================================================
    # Base consolidada de indicadores anuais
    # ==================================================================
    base = (
        transacoes_ano
        .merge(chaves[["ano", "chaves_total_mi"]], on="ano", how="left")
        .merge(usuarios, on="ano", how="left")
        .merge(participantes, on="ano", how="left")
        .merge(natureza_qtd[["ano", "P2P", "P2B"]]
               .rename(columns={"P2P": "qtd_p2p_pct", "P2B": "qtd_p2b_pct"}),
               on="ano", how="left")
        .merge(ticket[["ano", "total_media", "total_mediana"]], on="ano", how="left")
    )
    base["valor_rs_tri"] = (base["valor_rs_bi"] / 1000).round(2)
    base["variacao_qtd_pct"] = (base["quantidade_bi"].pct_change() * 100).round(1)
    base["variacao_valor_pct"] = (base["valor_rs_bi"].pct_change() * 100).round(1)
    base.to_csv(DIR_PROC / "base_indicadores_anuais.csv",
                index=False, encoding="utf-8")
    print(f"\n  base consolidada: {(DIR_PROC / 'base_indicadores_anuais.csv').relative_to(RAIZ)}")

    # ==================================================================
    # Checagem de consistencia
    # ==================================================================
    linhas = []
    linhas.append("CHECAGEM DE CONSISTENCIA DOS DADOS")
    linhas.append("=" * 40)

    checagens = [
        ("natureza_qtd", natureza_qtd, ["B2B", "B2P", "P2B", "P2P", "Governo"]),
        ("chaves_tipo", chaves_tipo,
         ["aleatoria", "celular", "cpf", "email", "cnpj"]),
        ("iniciacao", iniciacao,
         ["chave_pix", "insercao_manual", "qr_dinamico", "qr_estatico", "outros"]),
        ("genero_qtd", genero, ["qtd_homens", "qtd_mulheres"]),
        ("genero_valor", genero, ["valor_homens", "valor_mulheres"]),
    ]
    for nome, df, colunas in checagens:
        somas = df[colunas].sum(axis=1)
        ok = somas.between(98, 102).all()
        linhas.append(f"{nome:16s} soma das participacoes entre 98 e 102%: {ok} "
                      f"(min {somas.min()}, max {somas.max()})")

    var_2025_qtd = base.loc[base["ano"] == 2025, "variacao_qtd_pct"].iloc[0]
    var_2025_valor = base.loc[base["ano"] == 2025, "variacao_valor_pct"].iloc[0]
    linhas.append("")
    linhas.append(f"Variacao 2025 da quantidade calculada: {var_2025_qtd}%  "
                  f"(relatorio: 25,7%)")
    linhas.append(f"Variacao 2025 do valor calculada:      {var_2025_valor}%  "
                  f"(relatorio: 33,8%)")
    linhas.append(f"Total de chaves em 2025 calculado:     "
                  f"{chaves.loc[chaves['ano'] == 2025, 'chaves_total_mi'].iloc[0]:.1f} mi  "
                  f"(relatorio: mais de 920 mi)")

    texto = "\n".join(linhas)
    (DIR_PROC / "checagem_consistencia.txt").write_text(texto + "\n", encoding="utf-8")
    print("\n" + texto)
    print("\nPreparacao concluida.")


if __name__ == "__main__":
    main()
