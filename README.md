# Projeto Aplicado I - Sistema Financeiro de Pagamentos: Pix

Análise da evolução do Pix entre 2020 e 2025 a partir dos dados públicos do
Banco Central do Brasil.

- **Curso:** Tecnologia em Banco de Dados (EaD Mackenzie)
- **Componente:** Projeto I
- **Tema:** Sistema Financeiro de Pagamentos - Pix
- **Organização analisada:** Banco Central do Brasil (regulador e operador do arranjo Pix)
- **Repositório:** https://github.com/icarosantoss-sys/projeto-aplicado-i-pix
- **Integrantes:** Icaro R. N. Santos, Erika Duarte Araujo, Catherine G. Ferreira, Cristian Gama Bueno
- **Professor(a):** Fábio Lopes e Ismar Silveira

## Objetivo

Descrever, com dados oficiais, como evoluíram o volume, o perfil de uso e a
distribuição das transações Pix entre participantes, e o que isso indica sobre
inclusão financeira e concorrência no mercado de pagamentos de varejo.

## Fonte dos dados

Fonte primária: Banco Central do Brasil. Relatório de Gestão do Pix 2023-2025.
Brasília: BCB, 2026.

As mesmas séries estão disponíveis em formato aberto em:

- Pix em números: https://www.bcb.gov.br/estabilidadefinanceira/pix-em-numeros-estatisticas
- Dados abertos (conjunto pix): https://dadosabertos.bcb.gov.br/dataset/pix

Os valores em `Dados/brutos/` foram transcritos dos gráficos e quadros do
relatório. O gráfico de origem de cada série está indicado em comentário dentro
de `Scripts/01_preparacao_dados.py`. Detalhes de cada campo em
`Dados/DICIONARIO_DE_DADOS.md`.

## Estrutura do repositório

- `README.md` - esta apresentação
- `requirements.txt` - dependências e versões
- `Dados/brutos/` - séries transcritas da fonte oficial (CSV)
- `Dados/processados/` - bases consolidadas e relatórios gerados
- `Dados/DICIONARIO_DE_DADOS.md` - metadados completos
- `Scripts/01_preparacao_dados.py` - organiza as séries e checa a consistência
- `Scripts/02_analise_exploratoria.py` - calcula indicadores e gera as figuras
- `Scripts/03_data_storytelling.py` - gera os gráficos da apresentação (Etapa 3) e o diagrama do pipeline (Etapa 4)
- `Graficos/` - gráficos da análise exploratória (PNG)
- `Graficos/storytelling/` - gráficos redesenhados para a apresentação
- `Projeto I - Final/` - documento final do projeto e slides da apresentação, em PDF

## Como executar a análise

Pré-requisito: Python 3.11 ou superior.

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python Scripts\01_preparacao_dados.py
python Scripts\02_analise_exploratoria.py
python Scripts\03_data_storytelling.py
```

## Principais achados

1. O Pix passou de 0,2 bilhão de transações em 2020 para cerca de 79,8 bilhões
   em 2025; o valor movimentado foi de R$ 151 bilhões para cerca de R$ 35,3
   trilhões. A variação anual, porém, vem caindo.
2. As transações de pessoas para empresas subiram de 6% para 43% da quantidade
   entre 2020 e 2025; as transações entre pessoas caíram de 85% para 44%.
3. As transações são majoritariamente de baixo valor. Em 2025 a mediana P2P foi
   de R$ 50 e a média de R$ 273.
4. O uso é amplo entre faixas de renda, idade e gênero. Na faixa de até um
   salário mínimo, subiu de 37% (2021) para 71% (2025).
5. As instituições de pagamento passaram de 25,5% para cerca de 50% da
   quantidade de transações; o IHH permaneceu abaixo de 10%.

## Apresentação em vídeo

A gravação da apresentação final (cerca de 6 minutos e meio) está disponível
no YouTube: **https://youtu.be/OXhWA5neavk**

| Tempo | Parte | Apresenta |
|---|---|---|
| 0:00 | Abertura e visão geral | Icaro |
| 1:57 | Dados, pipeline e primeiros resultados | Erika |
| 4:07 | Resultados, síntese e conclusão | Catherine |
| 6:07 | Encerramento | Icaro |

Os slides usados na gravação estão em
`Projeto I - Final/Apresentacao_Final_Etapa4.pdf`, e uma cópia do vídeo em
`Projeto I - Final/Apresentacao_Projeto_Aplicado_Pix.mp4`.

## Etapa 4 - Proposta de pipeline de dados

O fluxo do projeto está organizado em cinco etapas, descritas na seção 8 do
documento final:

1. **Coleta** - valores oficiais do Relatório de Gestão do Pix (BCB).
2. **Preparação** - `01_preparacao_dados.py`: grava os 18 CSV, monta a base
   anual e executa a checagem de consistência.
3. **Análise** - `02_analise_exploratoria.py`: indicadores e gráficos.
4. **Comunicação** - `03_data_storytelling.py`: gráficos da apresentação e
   relatório com os números citados.
5. **Publicação** - Git e GitHub: documento, scripts e vídeo.

Evolução proposta: substituir a transcrição manual pela leitura automática da
API OData de dados abertos do Pix
(https://olinda.bcb.gov.br/olinda/servico/Pix_DadosAbertos/versao/v1/odata/),
mantendo as etapas seguintes inalteradas.

## Etapa 3 - Data storytelling

Os achados da análise exploratória foram reorganizados em uma apresentação
com narrativa própria. Os slides fazem parte do documento final, na seção 7
de `Projeto I - Final/Projeto_Aplicado_I_PIX.pdf` (seção 7.5, Figuras 13 a 23),
junto com o planejamento da comunicação e o roteiro da apresentação.

- **Ideia central:** em cinco anos, o Pix deixou de ser uma ferramenta de
  transferência entre pessoas e se tornou a infraestrutura de pagamentos do
  varejo brasileiro, inclusiva e competitiva; a próxima fase depende do
  comércio e dos novos produtos.
- **Estrutura:** cenário, pergunta, cinco revelações (uso no comércio, QR Code
  dinâmico, baixo valor, inclusão e concorrência), síntese e próximos passos.
- **Gráficos:** um gráfico por mensagem, cor de destaque apenas no dado que
  sustenta a conclusão, rótulos diretos e títulos afirmativos.
- **Rastreabilidade:** todos os números citados nos slides estão em
  `Dados/processados/relatorio_storytelling.txt`, gerado pelo script 03.

## Fontes e referências

Fontes dos dados (todas as séries do projeto):

- BANCO CENTRAL DO BRASIL. Relatório de Gestão do Pix: 2023-2025. Brasília, DF:
  BCB, 2026. https://www.bcb.gov.br/estabilidadefinanceira/pix
- BANCO CENTRAL DO BRASIL. Pix em números: estatísticas.
  https://www.bcb.gov.br/estabilidadefinanceira/pix-em-numeros-estatisticas
- BANCO CENTRAL DO BRASIL. Pix: dados abertos - API OData.
  https://olinda.bcb.gov.br/olinda/servico/Pix_DadosAbertos/versao/v1/odata/
- BANCO CENTRAL DO BRASIL. Dados abertos: conjunto de dados do Pix.
  https://dadosabertos.bcb.gov.br/dataset/pix

A correspondência entre cada arquivo de `Dados/brutos/` e o gráfico de origem
no relatório está nos comentários de `Scripts/01_preparacao_dados.py` e nas
legendas das figuras do documento.

Referências usadas na Etapa 3 (data storytelling):

- DYKES, B. Data storytelling: the essential data science skill everyone
  needs. Forbes, 31 mar. 2016.
  https://www.forbes.com/sites/brentdykes/2016/03/31/data-storytelling-the-essential-data-science-skill-everyone-needs/
- DYKES, B. Effective data storytelling: how to drive change with data,
  narrative and visuals. Hoboken: Wiley, 2019.
- KNAFLIC, C. N. Storytelling com dados: um guia sobre visualização de dados
  para profissionais de negócios. Rio de Janeiro: Alta Books, 2019.
- TUFTE, E. R. The visual display of quantitative information. 2. ed.
  Cheshire: Graphics Press, 2001.

A lista completa de referências do projeto está ao final do documento em
`Projeto I - Final/Projeto_Aplicado_I_PIX.pdf`.

## Licença

Trabalho acadêmico. Dados de domínio público do Banco Central do Brasil,
reproduzidos com citação da fonte.
