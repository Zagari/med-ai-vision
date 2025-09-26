# ❤️ MedVision AI

**Análise Inteligente de Dados Médicos - Doenças Cardíacas**

Uma aplicação web interativa desenvolvida com Streamlit para análise exploratória de dados de saúde cardiovascular. O projeto utiliza um dataset do BRFSS 2020 (Behavioral Risk Factor Surveillance System) com 319.795 registros de saúde coletados pelo CDC, focado em fatores de risco para doenças cardíacas.

---

## 📋 Índice

- [Sobre o Projeto](#sobre-o-projeto)
- [Funcionalidades](#funcionalidades)
- [Pré-requisitos](#pré-requisitos)
- [Instalação](#instalação)
- [Configuração do Ambiente](#configuração-do-ambiente)
- [Como Executar](#como-executar)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Uso da Aplicação](#uso-da-aplicação)
- [Dados](#dados)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Contribuindo](#contribuindo)

---

## 📖 Sobre o Projeto

O **MedVision AI** é uma ferramenta de análise de dados médicos focada em fatores de risco para doenças cardíacas. O objetivo principal é analisar padrões de saúde cardiovascular e fornecer insights sobre:

- Fatores demográficos que influenciam doenças cardíacas
- Distribuições de condições médicas e hábitos de saúde
- Padrões comportamentais e estilo de vida
- Relações entre diferentes variáveis de saúde

### 🎯 Objetivo de Pesquisa
Analisar **fatores de risco para doenças cardíacas** baseado nos dados do BRFSS 2020, incluindo:

- Demografia (idade, sexo, raça, IMC)
- Condições médicas preexistentes (diabetes, AVC, asma, etc.)
- Hábitos de vida (tabagismo, consumo de álcool, atividade física)
- Indicadores de saúde geral (sono, saúde física e mental)

### 📊 Dataset BRFSS 2020
O Behavioral Risk Factor Surveillance System é o maior sistema de pesquisa de saúde conduzido continuamente no mundo, coletando dados em todos os 50 estados americanos, Distrito de Columbia e territórios dos EUA.

---

## ✨ Funcionalidades

### 🏠 **Página Principal (MedVision AI)**
- Documentação completa do dataset BRFSS 2020
- Características e informações detalhadas
- Tabela de variáveis com interpretações
- Guia de navegação

### 📋 **Dados Brutos**
- **Filtros avançados** organizados por:
  - Demografia (sexo, idade, raça, IMC)
  - Condições médicas (diabetes, AVC, asma, doença renal, etc.)
  - Hábitos de saúde (tabagismo, álcool, atividade física)
  - Saúde geral (sono, saúde física/mental)
- **Seleção personalizada** de colunas
- **Estatísticas em tempo real**
- **Download em CSV** dos dados filtrados
- **Resumo automático** dos filtros aplicados

### 📊 **Análise Exploratória** (6 abas especializadas)

#### 📈 **Métricas Básicas**
- Total de registros e colunas
- Identificação de dados duplicados e únicos
- Análise de tipos de dados
- Mapeamento completo de valores nulos

#### 📊 **Distribuições**
- Gráficos de barras para as principais variáveis
- Contagem de valores únicos e nulos
- Análise de frequências por variável

#### 📈 **Análise Univariada - Dados Contínuos**
- Estatísticas descritivas (média, mediana, desvio padrão, quartis)
- Histogramas e boxplots interativos
- Detecção automática de outliers
- Análise de 4 variáveis numéricas: BMI, PhysicalHealth, MentalHealth, SleepTime

#### 🥧 **Análise Univariada - Dados Categóricos**
- Gráficos de pizza interativos
- Tabelas de frequência detalhadas
- Índice de diversidade (entropia normalizada)
- Análise de concentração por categoria

#### 📊 **Análise Bivariada - Dados Contínuos**
- Matriz de correlação com heatmap
- Gráficos de dispersão interativos
- Análise de correlações com a variável alvo (HeartDisease)
- Testes estatísticos de significância

#### 🔗 **Análise Bivariada - Dados Categóricos**
- Testes qui-quadrado de independência
- Coeficiente V de Cramér para força de associação
- Tabelas de contingência
- Análise de associações com doenças cardíacas

### ⚙️ **Pré-Processamento** (4 abas especializadas)

#### 🔍 **Outliers**
- **Variáveis Contínuas:** Detecção usando métodos IQR e Z-score
- **Variáveis Categóricas:** Identificação de categorias raras (<1%)
- Visualizações com boxplots e countplots
- Estatísticas detalhadas e recomendações de tratamento

#### 🧹 **Limpeza de Dados**
- Remoção sistemática de registros duplicados
- Eliminação de outliers em variáveis contínuas (método IQR)
- Remoção de categorias raras em variáveis categóricas
- Relatório detalhado do processo com métricas antes/depois

#### 🔢 **One-Hot Encoding**
- Transformação de variáveis categóricas em variáveis binárias
- Análise detalhada por variável transformada
- Comparação antes/depois da codificação
- Estrutura final do dataset encoded

#### 📏 **Normalização**
- **Métodos disponíveis:** StandardScaler, MinMaxScaler, RobustScaler
- Aplicação apenas em variáveis contínuas (preserva variáveis binárias)
- Comparação visual antes/depois da normalização
- Dataset final pronto para Machine Learning

---

## 🔧 Pré-requisitos

Antes de começar, certifique-se de ter instalado:

- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **pip** (geralmente instalado com Python)
- **Git** (opcional, para clonar o repositório) - [Download Git](https://git-scm.com/)

### Verificação de Instalação
```bash
# Verificar versão do Python
python --version

# Verificar se o pip está instalado
pip --version
```

---

## 🚀 Instalação

### Método 1: Clone do Repositório (Recomendado)
```bash
# Clone o repositório
git clone <URL_DO_REPOSITORIO>
cd heart

# Ou se você já tem os arquivos localmente
cd caminho/para/o/projeto/heart
```

### Método 2: Download Manual
1. Baixe todos os arquivos do projeto
2. Extraia para uma pasta de sua escolha
3. Navegue até a pasta no terminal

---

## ⚙️ Configuração do Ambiente

### Opção 1: Ambiente Virtual com venv (Recomendado)

```bash
# Criar ambiente virtual
python -m venv medvision_env

# Ativar ambiente virtual
# Windows:
medvision_env\Scripts\activate

# macOS/Linux:
source medvision_env/bin/activate

# Instalar dependências
pip install -r app/requirements.txt
```

### Opção 2: Instalação Global
```bash
# Instalar dependências diretamente
pip install -r app/requirements.txt
```

### Dependências Principais
As seguintes bibliotecas serão instaladas:

- **streamlit** - Framework web para aplicações de dados
- **pandas** - Manipulação e análise de dados
- **plotly** - Visualizações interativas
- **numpy** - Computação numérica
- **scipy** - Funções estatísticas avançadas

---

## ▶️ Como Executar

### 1. Navegue até o diretório da aplicação
```bash
cd app
```

### 2. Execute a aplicação Streamlit
```bash
streamlit run MedVision_AI.py
```

### 3. Acesse a aplicação
A aplicação será aberta automaticamente no seu navegador em:
```
http://localhost:8501
```

Se não abrir automaticamente, copie e cole o URL no seu navegador.

### Para Parar a Aplicação
Pressione `Ctrl + C` no terminal onde a aplicação está rodando.

---

## 📁 Estrutura do Projeto

```
heart/
├── README.md                          # Este arquivo
├── conjunto_dados_heart.md            # Documentação do dataset
├── codebook20_llcp-v2-508.pdf        # Codebook oficial BRFSS 2020
├── app/                               # Aplicação Streamlit
│   ├── MedVision_AI.py               # Página principal
│   ├── requirements.txt               # Dependências Python
│   ├── data/                         # Dados do projeto
│   │   └── heart_2020_cleaned.csv    # Dataset principal (319.795 registros)
│   ├── pages/                        # Páginas da aplicação
│   │   ├── 1_Dados_Brutos.py         # Interface de dados brutos
│   │   ├── 2_Analise_Exploratoria.py # Análises estatísticas (6 abas)
│   │   └── 3_Pré_Processamento.py    # Pipeline de pré-processamento (4 abas)
│   ├── .streamlit/                   # Configurações do Streamlit
│   └── venv/                         # Ambiente virtual (se criado)
```

### Descrição dos Arquivos Principais

#### **📄 Arquivos de Configuração**
- `requirements.txt` - Lista de dependências Python necessárias
- `.streamlit/config.toml` - Configurações personalizadas do Streamlit

#### **📊 Páginas da Aplicação**
- `MedVision_AI.py` - Página inicial com documentação do dataset BRFSS 2020
- `1_Dados_Brutos.py` - Interface interativa para exploração de dados
- `2_Analise_Exploratoria.py` - Página principal de análises com 6 abas
- `3_Pré_Processamento.py` - Pipeline completo de pré-processamento com 4 abas

#### **📂 Dados**
- `heart_2020_cleaned.csv` - Dataset principal (22.0 MB, 319.795 registros, 18 variáveis)

---

## 📱 Uso da Aplicação

### 🏠 **Navegação Básica**
1. **Página Principal** - Informações sobre o dataset BRFSS 2020
2. **Menu Lateral** - Navegação entre diferentes análises
3. **Abas** - Organização de conteúdo dentro de cada página

### 📋 **Dados Brutos**

#### **Aplicando Filtros**
1. Use o **menu lateral** para acessar filtros organizados por categoria
2. Selecione múltiplos valores em cada filtro
3. Observe as **estatísticas em tempo real** sendo atualizadas

#### **Selecionando Colunas**
1. Use o **expansor "Colunas"** no topo da página
2. Selecione apenas as variáveis de interesse
3. A tabela será atualizada automaticamente

#### **Exportando Dados**
1. Configure seus filtros desejados
2. Nomeie o arquivo na seção de download
3. Clique em **"⬇️ Baixar CSV"**
4. O arquivo será baixado com os dados filtrados

### 📊 **Análise Exploratória**

#### **Métricas Básicas**
- Visualize estatísticas gerais do dataset
- Identifique problemas de qualidade dos dados
- Entenda a distribuição de tipos de dados

#### **Distribuições**
- Explore a frequência de valores para cada variável
- Identifique categorias dominantes
- Analise padrões de distribuição

#### **Dados Contínuos**
- Examine estatísticas descritivas detalhadas
- Visualize histogramas para entender distribuições
- Use boxplots para identificar outliers

#### **Dados Categóricos**
- Analise proporções com gráficos de pizza
- Calcule índices de diversidade
- Compare concentrações entre variáveis

#### **Análise Bivariada**
- Explore correlações entre variáveis contínuas
- Teste associações entre variáveis categóricas
- Analise relações com a presença de doenças cardíacas

### ⚙️ **Pré-Processamento**

#### **Pipeline Completo para ML**
1. **Detecção de Outliers** - Identifique valores atípicos
2. **Limpeza de Dados** - Remova duplicados e outliers
3. **One-Hot Encoding** - Transforme variáveis categóricas
4. **Normalização** - Padronize variáveis contínuas

#### **Fluxo Recomendado**
1. Execute as abas sequencialmente (1→2→3→4)
2. Cada aba utiliza os dados processados da anterior
3. Baixe o dataset final da última aba
4. Use o dataset para treinamento de modelos ML

---

## 📊 Dados

### **Fonte Original**
- **Sistema:** BRFSS 2020 (Behavioral Risk Factor Surveillance System)
- **Órgão:** CDC (Centers for Disease Control and Prevention)
- **Período:** 2020
- **Registros:** 319.795 (após limpeza inicial)
- **Variáveis:** 18 (selecionadas de 279 originais)

### **Critérios de Seleção**
As 18 variáveis foram selecionadas por sua relevância direta para doenças cardíacas:

1. **Demografia:** Sex, AgeCategory, Race, BMI
2. **Condições Médicas:** Diabetic, Stroke, Asthma, KidneyDisease, SkinCancer
3. **Hábitos:** Smoking, AlcoholDrinking, PhysicalActivity
4. **Saúde Geral:** GenHealth, PhysicalHealth, MentalHealth, SleepTime, DiffWalking
5. **Variável Alvo:** HeartDisease

### **Agrupamento das Variáveis**

#### **📈 Variáveis Contínuas (4)**
- **BMI** - Índice de Massa Corporal
- **PhysicalHealth** - Dias com problemas físicos (0-30)
- **MentalHealth** - Dias com problemas mentais (0-30)
- **SleepTime** - Horas de sono por dia

#### **📊 Variáveis Categóricas (14)**
- **HeartDisease** - Presença de doença cardíaca (Yes/No)
- **Sex** - Sexo (Male/Female)
- **AgeCategory** - 14 faixas etárias
- **Race** - Grupos étnicos
- **Diabetic** - Status de diabetes
- **Smoking** - Histórico de tabagismo
- **AlcoholDrinking** - Consumo excessivo de álcool
- **Stroke** - Histórico de AVC
- **PhysicalActivity** - Atividade física recente
- **GenHealth** - Autoavaliação da saúde
- **Asthma** - Histórico de asma
- **KidneyDisease** - Doença renal
- **SkinCancer** - Câncer de pele
- **DiffWalking** - Dificuldade para caminhar

### **Considerações sobre Dados**
- **Valores ausentes:** Tratados na versão "cleaned" do dataset
- **Dados sensíveis:** Informações de saúde anonimizadas
- **Representatividade:** Dados de todos os 50 estados americanos
- **Qualidade:** Dataset passa por rigoroso controle de qualidade do CDC

---

## 🛠️ Tecnologias Utilizadas

### **Backend & Processamento**
- **Python 3.8+** - Linguagem de programação principal
- **Pandas** - Manipulação e análise de dados
- **NumPy** - Computação numérica
- **SciPy** - Funções estatísticas avançadas
- **Plotly** - Visualizações interativas

### **Frontend & Interface**
- **Streamlit** - Framework web para aplicações de dados
- **HTML/CSS** (através do Streamlit) - Interface de usuário
- **JavaScript** (Plotly) - Interatividade dos gráficos

### **Análise Estatística**
- **Estatística Descritiva** - Média, mediana, quartis, desvio padrão
- **Testes de Hipótese** - Qui-quadrado, testes de correlação
- **Teoria da Informação** - Cálculo de entropia para diversidade
- **Detecção de Outliers** - Métodos IQR e Z-score
- **Pré-processamento ML** - Normalização, encoding, limpeza

### **Machine Learning Preparation**
- **One-Hot Encoding** - Transformação de variáveis categóricas
- **Normalização** - StandardScaler, MinMaxScaler, RobustScaler
- **Feature Engineering** - Preparação de dados para ML
- **Data Cleaning** - Remoção de outliers e duplicados

---

## 🔧 Solução de Problemas

### **Problemas Comuns**

#### ❌ **Erro: "streamlit: command not found"**
```bash
# Solução: Instalar streamlit
pip install streamlit

# Ou reativar ambiente virtual
source medvision_env/bin/activate  # macOS/Linux
medvision_env\Scripts\activate     # Windows
```

#### ❌ **Erro: "No module named 'pandas'"**
```bash
# Solução: Instalar dependências
pip install -r app/requirements.txt
```

#### ❌ **Erro: "FileNotFoundError: heart_2020_cleaned.csv"**
```bash
# Solução: Executar do diretório correto
cd app
streamlit run MedVision_AI.py
```

#### ❌ **Aplicação não carrega/muito lenta**
- Verifique se tem pelo menos **4GB de RAM** disponível
- O dataset tem 22MB e pode exigir recursos consideráveis
- Feche outras aplicações se necessário

#### ❌ **Gráficos não aparecem**
```bash
# Solução: Atualizar Plotly
pip install --upgrade plotly
```

#### ❌ **Erro: "No module named 'scipy'"**
```bash
# Solução: Instalar SciPy
pip install scipy
```

### **Verificação de Saúde da Instalação**
```bash
# Testar importações
python -c "import streamlit, pandas, plotly, numpy, scipy; print('✅ Todas as dependências OK!')"

# Verificar arquivos de dados
ls -la app/data/

# Testar Streamlit
streamlit hello
```

---

## 🤝 Contribuindo

Este projeto é educacional e parte de um curso de pós-graduação. Contribuições são bem-vindas!

### **Como Contribuir**
1. Fork o repositório
2. Crie uma branch para sua feature (`git checkout -b feature/nova-analise`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova análise de correlação'`)
4. Push para a branch (`git push origin feature/nova-analise`)
5. Abra um Pull Request

### **Ideias para Contribuições**
- 🤖 Modelos de machine learning para predição de doenças cardíacas
- 📊 Análises multivariadas avançadas
- 📈 Dashboards interativos adicionais
- 🔍 Análises específicas por grupos demográficos
- 📝 Melhorias na documentação
- ⚙️ Otimizações de performance
- 🧪 Testes automatizados

---

## 📞 Suporte

Se você encontrar problemas ou tiver dúvidas:

1. **Verifique a seção** [Solução de Problemas](#solução-de-problemas)
2. **Confirme os pré-requisitos** listados acima
3. **Verifique os logs** no terminal onde o Streamlit está rodando
4. **Teste em um ambiente limpo** (novo ambiente virtual)

---

## 📄 Licença

Este projeto é desenvolvido para fins educacionais como parte do curso de Pós-Graduação FIAP.

### **Dataset**
O dataset BRFSS 2020 é de domínio público, disponibilizado pelo CDC. O uso é permitido para fins de pesquisa e educação.

### **Código**
O código desenvolvido está disponível para uso educacional e de pesquisa.

---

## 🙏 Agradecimentos

- **FIAP** - Instituição de ensino
- **CDC** - Centers for Disease Control and Prevention pelo dataset BRFSS 2020
- **Comunidade Streamlit** - Framework excepcional para aplicações de dados
- **Comunidade Python** - Bibliotecas de análise de dados e machine learning
- **Kaggle** - Plataforma para disponibilização do dataset processado

---

**❤️ MedVision AI - Transformando dados de saúde cardiovascular em insights valiosos**

*Desenvolvido com ❤️ para análise de dados de saúde pública*