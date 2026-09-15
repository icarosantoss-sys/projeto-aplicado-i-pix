# Dicionario de dados

Fonte primaria de todas as series: Banco Central do Brasil. *Relatorio de Gestao
do Pix 2023-2025*. Brasilia: BCB, 2026. As mesmas informacoes constam do portal
de Dados Abertos (<https://dadosabertos.bcb.gov.br/dataset/pix>) e da pagina
"Pix em numeros".

Observacao: os valores foram transcritos de graficos do relatorio, portanto
algumas casas decimais sao aproximadas. Isso nao afeta a analise de tendencias.
Referencia temporal: series anuais usam dezembro do ano indicado quando a
medida e pontual (chaves, usuarios, participantes).

Convencao de unidades: `_bi` = bilhoes, `_mi` = milhoes, `_mil` = milhares,
`_rs` = reais, `pct` ou `%` = participacao percentual, `s.m.` = salario minimo.

---

## Dados/brutos

### pix_transacoes_ano.csv  (Graficos 2.1.1 e 2.1.2)
| campo | tipo | unidade | descricao |
|---|---|---|---|
| ano | inteiro | ano | ano de referencia (2020 a 2025) |
| quantidade_bi | decimal | bilhoes de transacoes | total de transacoes liquidadas no ano |
| valor_rs_bi | decimal | R$ bilhoes | valor financeiro total das transacoes no ano |

### pix_natureza_quantidade.csv  (Grafico 2.1.3)
Participacao de cada natureza na QUANTIDADE de transacoes, em %.
| campo | tipo | descricao |
|---|---|---|
| ano | inteiro | 2020 a 2025 |
| B2B | decimal | empresa para empresa |
| B2P | decimal | empresa para pessoa fisica |
| P2B | decimal | pessoa fisica para empresa |
| P2P | decimal | entre pessoas fisicas |
| Governo | decimal | envolvendo entes publicos (residual, abaixo de 1%) |

### pix_natureza_valor.csv  (Grafico 2.1.4)
Participacao de cada natureza no VALOR das transacoes, em %.
Colunas: ano, B2B, B2P, Governo, P2P, P2B_residual (fecha a soma em 100).

### pix_ticket.csv  (Graficos 2.1.8, 2.1.9 e 2.1.10)
Valor por transacao, em R$, referencia dezembro de cada ano.
| campo | descricao |
|---|---|
| ano | 2020 a 2025 |
| p2p_mediana, p2p_media | mediana e media das transacoes entre pessoas |
| p2b_mediana, p2b_media | mediana e media das transacoes pessoa para empresa |
| total_mediana, total_media | mediana e media do conjunto de transacoes |

### pix_histograma_faixa_valor_2025.csv  (Graficos 2.1.5 e 2.1.6)
| campo | tipo | descricao |
|---|---|---|
| faixa_valor_rs | texto | faixa de valor da transacao (intervalos de R$ 20,00) |
| p2p_pct | decimal | % das transacoes P2P na faixa, em 2025 |
| p2b_pct | decimal | % das transacoes P2B na faixa, em 2025 |

### pix_chaves.csv  (Grafico 2.2.1)
| campo | unidade | descricao |
|---|---|---|
| ano | ano | 2020 a 2025 |
| chaves_pf_mi | milhoes | chaves de pessoas fisicas |
| chaves_pj_mi | milhoes | chaves de pessoas juridicas |
| chaves_total_mi | milhoes | soma das duas anteriores (campo calculado) |

### pix_chaves_por_tipo.csv  (Grafico 2.2.2)
Participacao de cada tipo de chave no total, em %. Colunas: ano, aleatoria,
celular, cpf, email, cnpj.

### pix_usuarios.csv  (Graficos 2.3.1 e 2.3.7)
| campo | unidade | descricao |
|---|---|---|
| ano | ano | 2020 a 2025 |
| usuarios_pf_mi | milhoes | pessoas fisicas que enviaram ou receberam ao menos um Pix em dezembro |
| usuarios_pj_mi | milhoes | pessoas juridicas na mesma condicao |

### pix_uso_por_faixa_etaria.csv  (Grafico 2.3.3)
Percentual da populacao de cada faixa etaria do pagador que usou o Pix, em %.
Colunas: ano, ate_19, de_20_a_29, de_30_a_39, de_40_a_49, de_50_a_59, mais_de_60.

### pix_uso_por_faixa_renda.csv  (Grafico 2.3.4)
Percentual de uso do Pix por faixa de renda do pagador, em %, de 2021 a 2025.
Colunas: ano, ate_1_sm, de_1_a_2_sm, de_2_a_5_sm, de_5_a_10_sm, acima_10_sm.

### pix_distribuicao_por_genero.csv  (Graficos 2.3.5 e 2.3.6)
| campo | descricao |
|---|---|
| ano | 2020 a 2025 |
| qtd_homens, qtd_mulheres | % da quantidade de transacoes por genero do pagador |
| valor_homens, valor_mulheres | % do valor das transacoes por genero do pagador |

### pix_participantes.csv  (Grafico 2.4.1)
| campo | descricao |
|---|---|
| ano | 2020 a 2025 |
| participantes_ativos | numero de instituicoes participantes ativas ao final do ano |

### pix_participacao_por_segmento.csv  (secao 2.4 e Grafico 2.4.4)
Participacao por segmento de instituicao na otica do pagador, em %.
| campo | descricao |
|---|---|
| segmento | instituicao de pagamento, banco multiplo e CEF, cooperativa de credito |
| quantidade_2020, quantidade_2025 | % da quantidade de transacoes |
| valor_2020, valor_2025 | % do valor das transacoes |

### pix_forma_de_iniciacao.csv  (Grafico 2.1.13)
Participacao de cada forma de iniciacao na quantidade, em %, de 2021 a 2025.
Colunas: ano, chave_pix, insercao_manual, qr_dinamico, qr_estatico, outros
(iniciador, Pix Automatico e Pix por aproximacao somados).

### pix_transacoes_governo.csv  (Graficos 2.1.11 e 2.1.12)
| campo | unidade | descricao |
|---|---|---|
| ano | ano | 2020 a 2025 |
| entes_publicos_qtd_mi | milhoes | transacoes envolvendo entes publicos |
| entes_publicos_valor_rs_bi | R$ bilhoes | valor dessas transacoes |
| p2g_qtd_mi | milhoes | transacoes de pessoa fisica para governo |
| p2g_valor_rs_bi | R$ bilhoes | valor das transacoes P2G |

### pix_produtos_derivados_ano.csv  (Graficos 2.1.14, 2.1.18, 2.1.19, 2.1.20)
| campo | unidade | descricao |
|---|---|---|
| ano | ano | 2021 a 2025 |
| agendado_qtd_mi | milhoes | transacoes de Pix Agendado |
| agendado_valor_rs_bi | R$ bilhoes | valor do Pix Agendado |
| saque_qtd_mi | milhoes | transacoes de Pix Saque |
| saque_valor_rs_mi | R$ milhoes | valor do Pix Saque |
| troco_qtd_mil | milhares | transacoes de Pix Troco |
| troco_valor_rs_mi | R$ milhoes | valor do Pix Troco |
| iniciacao_pagto_qtd_mi | milhoes | transacoes iniciadas por prestador de servico de iniciacao (Open Finance) |
| iniciacao_pagto_valor_rs_bi | R$ bilhoes | valor dessas transacoes |

### pix_produtos_recentes_2025_mensal.csv  (Graficos 2.1.15, 2.1.16, 2.1.17)
| campo | unidade | descricao |
|---|---|---|
| mes | AAAA-MM | mes de referencia (jun a dez de 2025) |
| automatico_qtd_mil | milhares | transacoes de Pix Automatico |
| automatico_valor_rs_mi | R$ milhoes | valor do Pix Automatico |
| automatico_recebedores | inteiro | usuarios recebedores que ofereciam Pix Automatico |
| aproximacao_qtd_mi | milhoes | transacoes de Pix por aproximacao |
| aproximacao_valor_rs_mi | R$ milhoes | valor do Pix por aproximacao |

### pix_indicadores_destaque.csv  (Infografico 11 e boxes "Voce sabia?")
| campo | descricao |
|---|---|
| indicador | nome do indicador de destaque |
| valor | valor numerico correspondente |

---

## Dados/processados  (gerados pelos scripts)

### base_indicadores_anuais.csv
Base consolidada por ano, unindo transacoes, chaves, usuarios, participantes,
participacao de P2P e P2B na quantidade, media e mediana totais, valor em R$
trilhoes e variacoes anuais em %.

### indicadores_calculados.csv
Saida de `02_analise_exploratoria.py` com quantidade, valor, variacoes anuais e
ticket medio implicito (valor total dividido pela quantidade).

### checagem_consistencia.txt
Resultado dos testes de soma das participacoes percentuais e comparacao das
variacoes calculadas com as informadas no relatorio.

### relatorio_analise_exploratoria.txt
Relatorio textual completo da analise exploratoria, com todas as tabelas e
comentarios impressos pelo script, incluindo o teste de correlacao da
secao 9 (chave aleatoria x transacoes comerciais).

---

## Graficos/11_chave_aleatoria_comercio.png
Grafico de dispersao com a participacao da chave aleatoria (eixo x) e a
soma das participacoes B2B e P2B na quantidade de transacoes (eixo y),
por ano. Gerado a partir de pix_chaves_por_tipo.csv e
pix_natureza_quantidade.csv. O calculo da correlacao de Pearson (em
nivel e das variacoes anuais) usa a biblioteca scipy e esta registrado
em relatorio_analise_exploratoria.txt.
