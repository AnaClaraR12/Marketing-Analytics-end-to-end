# Marketing Analytics — Segmentação e Inferência Causal

<p align="center">
  <img src="dashboard/assets/logo.png" alt="Mercado Conecta" width="320"/>
</p>

Projeto de ciência de dados aplicado a marketing: segmentação de clientes por comportamento de compra e estimativa causal do efeito da última campanha sobre o gasto total. A análise está documentada em notebooks Jupyter e os principais resultados são apresentados em um dashboard Streamlit interativo.

---

## Sumário

- [Problema de Negócio](#problema-de-negócio)
- [Dados Utilizados](#dados-utilizados)
- [Abordagem](#abordagem)
- [Resultados](#resultados)
  - [Segmentação de clientes](#segmentação-de-clientes)
  - [Inferência causal](#inferência-causal)
  - [Como os resultados aparecem no dashboard](#como-os-resultados-aparecem-no-dashboard)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Como Executar](#como-executar)
  - [Pré-requisitos](#pré-requisitos)
  - [Instalação](#instalação)
  - [Executar os notebooks](#executar-os-notebooks)
  - [Executar o dashboard](#executar-o-dashboard)

---

## Problema de Negócio

Uma empresa de varejo deseja tomar decisões de marketing mais assertivas com base no perfil dos clientes e na efetividade real das campanhas promocionais. O projeto responde a duas perguntas centrais:

1. **Quais perfis de clientes existem** considerando características demográficas, comportamento de compra e preferência por canais?
2. **A aceitação da última campanha aumentou o gasto total dos clientes?** Ou seja, existe efeito causal mensurável da campanha sobre o valor gasto, e não apenas correlação?

Sem segmentação, campanhas genéricas tendem a ser menos eficientes. Sem inferência causal, a diferença de gasto entre quem aceita e quem recusa a campanha pode ser confundida por renda, recência, histórico de campanhas e outros fatores — levando a conclusões enganosas sobre o retorno das ações de marketing.

---

## Dados Utilizados

| Item | Descrição |
|------|-----------|
| **Fonte original** | `data/marketing_campaign.csv` — dataset público de campanhas de marketing (2.240 clientes, 29 variáveis) |
| **Base tratada** | `data/marketing_tratado.csv` — dados renomeados para português e com tratamentos de qualidade |
| **Base analítica** | `data/df_abt.csv`, `df_abt_standard.csv`, `df_abt_robust.csv` — variáveis derivadas e escaladas |
| **Saídas finais** | `data/df_cluster.csv`, `data/df_match.csv`, `data/balanceamento.csv` |

### Variáveis principais

**Perfil do cliente:** idade, escolaridade, estado civil, renda, filhos, recência, dias como cliente.

**Comportamento de compra:** gastos por categoria (vinhos, carnes, frutas, peixes, doces, ouro), total de compras, ticket médio, compras por site, catálogo e loja.

**Campanhas:** aceitação das campanhas 1 a 5 e da última campanha (`Response` → `aceitou_ultima_campanha`).

### Tratamentos aplicados (notebook `01_eda.ipynb`)

- Renomeação de colunas para padronização em português.
- Remoção de **1 outlier de renda** (R$ 666.666 com gastos incompatíveis com o perfil).
- Tratamento de **24 valores ausentes de renda** e demais ajustes de qualidade.
- Base final para modelagem: **2.212 clientes**.

---

## Abordagem

O pipeline segue quatro etapas sequenciais:

```
01_eda.ipynb  →  02_feature_eng.ipynb  →  03_clusterizacao.ipynb  →  04_inferencia_causal.ipynb
     │                    │                        │                           │
  Exploração         Engenharia de           K-Means +              Regressão ajustada
  e limpeza          features + ABT          interpretação          + PSM (caliper)
                                                          │
                                                   dashboard/ (Streamlit)
```

### 1. Análise Exploratória (`01_eda.ipynb`)

Distribuições, correlações, mapas de calor e identificação de padrões (ex.: clientes que aceitam campanhas tendem a ter maior renda, maior gasto em vinhos/carnes e mais compras por catálogo).

### 2. Engenharia de Features (`02_feature_eng.ipynb`)

Criação de variáveis analíticas:

- `idade`, `dias_cliente`, `gasto_total`, `ticket_medio`, `total_filhos`, `total_compras`, `total_campanhas_aceitas`
- One-hot encoding de `escolaridade` e `estado_civil`
- Escalonamento com **StandardScaler** e **RobustScaler** para clusterização

### 3. Clusterização (`03_clusterizacao.ipynb`)

- Algoritmo: **K-Means** com `random_state=42`
- Avaliação de k = 4 e k = 5 com **silhouette score** e tamanho dos clusters
- Escolha: **StandardScaler + k = 4** (silhouette = 0,2104; clusters equilibrados)
- Nomes interpretativos atribuídos a cada segmento

### 4. Inferência Causal (`04_inferencia_causal.ipynb`)

**Tratamento:** aceitação da última campanha (`aceitou_ultima_campanha`, n = 333 tratados / 1.879 controles).

**Desfecho:** `gasto_total` (soma dos gastos por categoria nos últimos 2 anos).

**Métodos:**

| Método | Descrição |
|--------|-----------|
| **Regressão ajustada (OLS/HC3)** | Modelo linear com covariáveis demográficas, comportamentais e de campanha; erros robustos HC3 |
| **PSM com caliper** | Propensity Score Matching 1:1 (Nearest Neighbors) com caliper = 0,2 × desvio-padrão do score (0,0422) |

**Covariáveis no PSM:** renda, idade, filhos, dias como cliente, recência, visitas ao site, campanhas aceitas, escolaridade e estado civil.

---

## Resultados

### Segmentação de clientes

Foram identificados **4 segmentos** entre 2.212 clientes:

| Segmento | Clientes | Renda média | Gasto médio | Ticket médio | Recência média | Perfil resumido |
|----------|----------|-------------|-------------|--------------|----------------|-----------------|
| **Clientes Premium** | 582 | R$ 77.096 | R$ 1.365 | R$ 73,88 | 49,6 dias | Maior renda, gasto e ticket; forte uso de catálogo e loja |
| **Clientes Consolidados** | 569 | R$ 57.502 | R$ 754 | R$ 41,92 | 48,4 dias | Perfil intermediário-alto; bom volume de compras e uso de site |
| **Clientes Sensíveis a Campanhas** | 570 | R$ 33.359 | R$ 108 | R$ 14,69 | 25,9 dias | Menor renda e gasto, porém compras mais recentes e maior sensibilidade relativa a campanhas |
| **Clientes de Baixo Engajamento** | 491 | R$ 37.332 | R$ 119 | R$ 15,51 | 75,9 dias | Baixo gasto, alta recência e baixa resposta geral às campanhas |

**Implicação de negócio:** campanhas premium e cross-sell de alto valor devem priorizar *Premium* e *Consolidados*; ações de reativação e ofertas direcionadas fazem mais sentido para *Sensíveis a Campanhas*; *Baixo Engajamento* exige estratégias de reconquista antes de investimento pesado em promoções.

### Inferência causal

#### Antes do pareamento (diferença bruta)

| Grupo | Gasto médio |
|-------|-------------|
| Aceitou a campanha (333) | R$ 985,66 |
| Não aceitou (1.879) | R$ 540,21 |

A diferença bruta sugere que aceitantes gastam mais, mas esses grupos **não são comparáveis**: tratados têm, em média, maior renda, menor recência e diferente histórico de campanhas.

#### Balanceamento (PSM)

O pareamento com caliper melhorou substancialmente o equilíbrio das covariáveis:

- Das **15 covariáveis** avaliadas, **apenas 2** permaneceram com SMD > 0,10 após o matching (`estado_civil_Widow` = 0,120 e `estado_civil_Together` = 0,112), ambas de subgrupos pequenos.
- Principais melhorias: `total_campanhas_aceitas` (0,94 → 0,04), `recencia` (0,58 → 0,06), `dias_cliente` (0,56 → 0,01), `total_filhos` (0,48 → 0,04), `renda` (0,44 → 0,06).
- **333 de 333** tratados permaneceram dentro do caliper — nenhuma perda de amostra pareada.

#### Depois do pareamento

| Grupo | Gasto médio |
|-------|-------------|
| Aceitou a campanha | R$ 1.048,77 |
| Controle pareado | R$ 1.182,00 |

#### Estimativas de efeito causal

| Método | Efeito estimado | P-valor | Significativo (α = 5%)? |
|--------|-----------------|---------|-------------------------|
| Regressão ajustada (OLS/HC3) | **+R$ 46,53** | 0,036 | Sim |
| PSM com caliper (ATT) | **−R$ 63,11** | 0,192 | Não |

**Conclusão:** não há evidência causal **robusta e consistente** de que a aceitação da última campanha tenha aumentado o gasto total. Os métodos divergem inclusive em sinal:

- A **regressão ajustada** estima efeito positivo significativo, usando toda a amostra (2.212 clientes) e extrapolando linearmente para regiões com baixo suporte comum.
- O **PSM** não encontra efeito estatisticamente significativo ao comparar apenas pares realmente semelhantes (333 tratados × 333 controles).

**Limitação importante:** o tratamento (aceitação da campanha) e o desfecho (gasto acumulado em 2 anos) **não possuem ordenação temporal garantida** no dataset. Os resultados devem ser interpretados como associativos/causais condicionais à estrutura dos dados, e não como prova definitiva de incremento pós-campanha.

---

### Como os resultados aparecem no dashboard

O dashboard Streamlit (`dashboard/`) consolida os achados em quatro páginas:

#### Página inicial (`app.py`)

Visão geral do projeto: segmentação + análise causal.

#### 1. Visão Geral (`pages/1_Visao_Geral.py`)

- **KPIs:** total de clientes, renda média, gasto médio e ticket médio.
- **Gráficos:** distribuições de renda e idade, produtos mais comprados (soma total por categoria) e aceitação das campanhas 1–5 e última campanha.
- **Fonte de dados:** `data/df_cluster.csv`.

#### 2. Segmentação (`pages/2_Segmentacao.py`)

- **Gráficos:** quantidade de clientes por cluster, projeção PCA (2 componentes) e comparação normalizada entre clusters (renda, idade, filhos).
- **Descrição textual** dos quatro segmentos com principais características.
- **Variância explicada pelo PCA** exibida em rodapé.

#### 3. Perfil dos Clusters (`pages/3_Perfil_Clusters.py`)

- **Seletor interativo** de segmento.
- **Métricas:** renda, gasto e ticket médios; idade e filhos por cliente.
- **Gráficos:** canais de compra (site, catálogo, loja) e gasto médio por categoria de produto.
- Permite explorar cada cluster individualmente para apoiar decisões de campanha por segmento.

#### 4. Inferência Causal (`pages/4_Inferencia_Causal.py`)

Organizada em quatro blocos sequenciais:

1. **Antes do Matching** — tabela com gasto médio por grupo (tratado vs. controle na amostra completa).
2. **Balanceamento das Covariáveis** — **Love Plot** (SMD absoluto antes e depois do matching; linha de referência em 0,10).
3. **Depois do Matching** — tabela com gasto médio na amostra pareada (`data/df_match.csv`).
4. **Resultado da Inferência** — métricas de **ATT (−R$ 63,11)** e **p-valor (0,192)**, com mensagem automática de conclusão (significativo ou não).
5. **Comparação entre Métodos** — tabela OLS vs. PSM com efeito e p-valor, mais interpretação da divergência entre abordagens.

---

## Estrutura do Projeto

```
PROJETO_MARKETING/
├── 01_eda.ipynb                 # Análise exploratória e limpeza
├── 02_feature_eng.ipynb         # Feature engineering e ABT
├── 03_clusterizacao.ipynb       # K-Means e perfis de cluster
├── 04_inferencia_causal.ipynb   # OLS e PSM
├── data/
│   ├── marketing_campaign.csv   # Dataset original
│   ├── marketing_tratado.csv    # Dados tratados
│   ├── df_cluster.csv           # Clusters + variáveis para dashboard
│   ├── df_match.csv             # Amostra pareada (PSM)
│   └── balanceamento.csv        # SMD antes/depois do matching
├── dashboard/
│   ├── app.py                   # Entrada do Streamlit
│   ├── pages/                   # Páginas do dashboard
│   ├── utils/                   # Carregamento de dados e gráficos
│   └── assets/                  # Logo e recursos visuais
├── Graficos/                    # Gráficos exportados dos notebooks
├── requirements.txt
└── README.md
```

---

## Como Executar

### Pré-requisitos

- Python 3.10 ou superior
- `pip` para instalação de dependências

### Instalação

Na raiz do projeto:

```bash
pip install -r requirements.txt
```

Recomenda-se usar um ambiente virtual:

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
```

### Executar os notebooks

Os notebooks devem ser executados **na ordem numérica**. Cada etapa gera arquivos em `data/` consumidos pela etapa seguinte e pelo dashboard.

```bash
jupyter notebook
```

Ordem de execução:

1. `01_eda.ipynb` — gera `data/marketing_tratado.csv`
2. `02_feature_eng.ipynb` — gera `data/df_abt.csv`, `df_abt_standard.csv`, `df_abt_robust.csv`
3. `03_clusterizacao.ipynb` — gera `data/df_cluster.csv`
4. `04_inferencia_causal.ipynb` — gera `data/df_match.csv` e `data/balanceamento.csv`

> **Nota:** os CSVs finais já estão incluídos no repositório. Para apenas visualizar resultados no dashboard, não é necessário reexecutar os notebooks.

### Executar o dashboard

Na pasta `dashboard/`:

```bash
cd dashboard
streamlit run app.py
```

O Streamlit abrirá no navegador (geralmente `http://localhost:8501`). Use o menu lateral para navegar entre as páginas: Visão Geral, Segmentação, Perfil dos Clusters e Inferência Causal.

---

