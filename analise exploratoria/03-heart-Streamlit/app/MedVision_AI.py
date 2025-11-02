import streamlit as st
import pandas as pd

st.set_page_config(page_title="MedVision AI", page_icon="❤️", layout='wide')

st.title("❤️ MedVision AI")
st.subheader("Análise Inteligente de Dados Médicos - Doenças Cardíacas")

st.markdown("""
# Conjunto de Dados de Doenças Cardíacas - BRFSS 2020 (Versão Limpa)

## Criadores
- **Koushal Kumar**
- **BP Pande (Editor)**

---

## Descrição

Originalmente, o conjunto de dados vem do **CDC** e faz parte do *Behavioral Risk Factor Surveillance System (BRFSS)*, que realiza pesquisas telefônicas anuais para coletar dados sobre o estado de saúde dos residentes dos EUA.

Segundo o CDC:
> "Estabelecido em 1984 com 15 estados, o BRFSS agora coleta dados em todos os 50 estados, bem como no Distrito de Columbia e em três territórios dos EUA. O BRFSS realiza mais de 400.000 entrevistas com adultos todos os anos, tornando-se o maior sistema de pesquisa de saúde continuamente conduzido no mundo."

O conjunto de dados mais recente (em 15 de fevereiro de 2022) inclui dados de **2020**. Ele contém **401.958 linhas e 279 colunas**. A maioria das colunas corresponde a perguntas feitas aos entrevistados sobre sua saúde, como:

- "Você tem grande dificuldade para andar ou subir escadas?"
- "Você já fumou pelo menos 100 cigarros em toda a sua vida? [Nota: 5 maços = 100 cigarros]"

---

## Limpeza e Seleção de Atributos

Para melhorar a eficiência e relevância da análise, foram removidos certos atributos do BRFSS original.

Dos **279 atributos originais**, muitos eram **códigos administrativos, metadados ou variáveis específicas da pesquisa** que não contribuem significativamente para a predição de doenças cardíacas — como IDs de respondentes, carimbos de tempo, identificadores estaduais e perguntas detalhadas sobre estilo de vida não relacionadas à saúde cardiovascular.

O conjunto final foi reduzido para **18 atributos**, diretamente relacionados a fatores médicos, comportamentais e demográficos que influenciam a saúde do coração.

Essa redução:
- diminuiu a complexidade computacional,
- melhorou a interpretabilidade dos modelos,
- e eliminou ruídos e informações irrelevantes.

Os atributos foram agrupados em **4 grandes categorias**:

### 1. Fatores Demográficos
- Sexo
- Categoria de idade (14 níveis)
- Raça
- IMC (*Body Mass Index*)

### 2. Doenças
Histórico do entrevistado em relação a:
- Asma
- Câncer de pele
- Diabetes
- AVC
- Doença renal (exceto pedras nos rins, infecção na bexiga ou incontinência)

### 3. Hábitos Não Saudáveis
- **Tabagismo:** pessoas que fumaram pelo menos 100 cigarros na vida (5 maços).
- **Consumo de álcool:** homens adultos que bebem mais de 14 doses por semana e mulheres adultas que bebem mais de 7 doses por semana.

### 4. Saúde Geral
- **Dificuldade para andar:** se o entrevistado tem grande dificuldade para caminhar ou subir escadas.
- **Atividade física:** se realizou exercícios nos últimos 30 dias fora do trabalho regular.
- **Tempo de sono:** média de horas de sono em 24h.
- **Saúde física:** número de dias do último mês em que esteve fisicamente doente ou ferido (0–30 dias).
- **Saúde mental:** número de dias do último mês em que apresentou má saúde mental (0–30 dias).
- **Saúde geral declarada:** Excelente, Muito boa, Boa, Regular ou Ruim.

---

## Variáveis Selecionadas
""")

# Criando a tabela de variáveis usando st.dataframe para melhor visualização
variaveis_heart = pd.DataFrame({
    'Nº': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18],
    'Variável Original': [
        'CVDINFR4', '_BMI5CAT', '_SMOKER3', '_RFDRHV7', 'CVDSTRK3',
        'PHYSHLTH', 'MENTHLTH', 'DIFFWALK', 'SEXVAR', '_AGE_G',
        '_IMPRACE', 'DIABETE4', 'EXERANY2', 'GENHLTH', 'SLEPTIM1',
        'CHASTHMA', 'CHCKDNY2', 'CHCSCNCR'
    ],
    'Variável Codificada': [
        'HeartDisease', 'BMI', 'Smoking', 'AlcoholDrinking', 'Stroke',
        'PhysicalHealth', 'MentalHealth', 'DiffWalking', 'Sex', 'AgeCategory',
        'Race', 'Diabetic', 'PhysicalActivity', 'GenHealth', 'SleepTime',
        'Asthma', 'KidneyDisease', 'SkinCancer'
    ],
    'Interpretação': [
        'Pessoas que já tiveram CHD ou infarto do miocárdio',
        'Índice de Massa Corporal',
        'Já fumou mais de 100 cigarros na vida (Sim/Não)',
        'Homens >14 doses/semana, Mulheres >7 doses/semana',
        'Já foi informado de que teve um AVC?',
        'Doença ou lesão física nos últimos 30 dias',
        'Dias com má saúde mental nos últimos 30 dias',
        'Dificuldade para caminhar ou subir escadas',
        'Sexo (Masculino/Feminino)',
        'Grupo etário (14 categorias)',
        'Raça/etnia imputada',
        'Já foi informado de que tinha diabetes?',
        'Realizou atividade física nos últimos 30 dias',
        'Autoavaliação da saúde geral',
        'Média de horas de sono em 24h',
        'Já foi informado de que tinha asma?',
        'Já foi informado de que tinha doença renal (exceto pedras, infecção ou incontinência)?',
        'Já foi informado de que tinha câncer de pele?'
    ]
})

st.dataframe(variaveis_heart, use_container_width=True)

st.markdown("""
---

## Características do Conjunto de Dados

- **Tipo:** Multivariado
- **Área:** Saúde e Medicina
- **Tarefas Associadas:** Classificação, Predição de Doenças Cardíacas
- **Tipos de Atributos:** Categóricos, Numéricos

- **Número de Instâncias:** 319.795 (após limpeza)
- **Número de Atributos:** 18 (após seleção)
- **Dataset Original:** 401.958 instâncias e 279 atributos

---

## Arquivos do Conjunto de Dados
""")

# Criando a tabela de arquivos
arquivos_dados = pd.DataFrame({
    'Arquivo': ['heart_2020_cleaned.csv'],
    'Tamanho': ['22.0 MB']
})

st.markdown("""
---

### 📁 Localização dos Dados

Os dados estão disponíveis no diretório `app/data/` desta aplicação:
- `heart_2020_cleaned.csv` - Dataset principal com os dados de saúde cardiovascular do BRFSS 2020

---

### 🚀 Navegação

Use o menu lateral para explorar as diferentes análises disponíveis:

#### **📋 Dados Brutos**
Interface interativa para exploração dos dados originais:
- **Filtros avançados** por demografia, saúde, hábitos e condições médicas
- **Seleção de colunas** personalizável
- **Estatísticas em tempo real** dos dados filtrados
- **Download em CSV** dos dados filtrados
- **Resumo dos filtros** aplicados

#### **📊 Análise Exploratória**
Página principal de análises com 6 abas especializadas:
- **📈 Métricas Básicas** - Visão geral do dataset (linhas, colunas, duplicados, tipos de dados, valores nulos)
- **📊 Distribuições** - Gráficos de barras das principais variáveis do dataset
- **📈 Análise Univariada - Dados Contínuos** - Estatísticas descritivas, histogramas e boxplots para variáveis numéricas
- **🥧 Análise Univariada - Dados Categóricos** - Gráficos de pizza e análise de diversidade para variáveis categóricas
- **📊 Análise Bivariada - Dados Contínuos** - Inferências e correlações entre variáveis numéricas
- **🔗 Análise Bivariada - Dados Categóricos** - Testes qui-quadrado e associações entre variáveis categóricas

#### **⚙️ Pré-Processamento**
Pipeline completo de preparação dos dados para Machine Learning com 4 etapas:
- **🔍 Outliers** - Detecção de valores atípicos usando métodos IQR e Z-score para variáveis contínuas, e análise de categorias raras para variáveis categóricas
- **🧹 Limpeza de Dados** - Remoção sistemática de duplicados e outliers com relatório detalhado do processo de limpeza
- **🔢 One-Hot Encoding** - Transformação de variáveis categóricas em variáveis binárias com análise comparativa antes/depois
- **📏 Normalização** - Padronização de variáveis contínuas com múltiplos métodos (StandardScaler, MinMaxScaler, RobustScaler) gerando dataset final pronto para ML

---

### 📊 Fonte dos Dados

Este dataset é uma versão limpa e processada dos dados do **BRFSS 2020** (Behavioral Risk Factor Surveillance System) do **CDC** (Centers for Disease Control and Prevention), focado especificamente em fatores de risco para doenças cardíacas.
""")