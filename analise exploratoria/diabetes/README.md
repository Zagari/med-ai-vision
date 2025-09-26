# 🏥 MedVision AI

**Análise Inteligente de Dados Médicos - Diabetes**

Uma aplicação web interativa desenvolvida com Streamlit para análise exploratória de dados hospitalares de pacientes com diabetes. O projeto utiliza um dataset de 101.766 registros hospitalares coletados ao longo de 10 anos (1999-2008) em 130 hospitais dos EUA.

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

O **MedVision AI** é uma ferramenta de análise de dados médicos focada em pacientes diabéticos hospitalizados. O objetivo principal é analisar padrões de readmissão hospitalar e fornecer insights sobre:

- Qualidade do cuidado hospitalar para diabéticos
- Fatores que influenciam a readmissão precoce (≤30 dias)
- Distribuições demográficas e clínicas
- Padrões de medicação e tratamento

### 🎯 Objetivo de Pesquisa
Determinar a **readmissão precoce do paciente em até 30 dias após a alta**, baseado no artigo científico:

> *"Impacto da Medição de HbA1c nas Taxas de Readmissão Hospitalar: Análise de 70.000 Registros de Pacientes de Banco de Dados Clínico"*
> **Autores:** Beata Strack, Jonathan DeShazo, Chris Gennings, Juan Olmo, Sebastian Ventura, Krzysztof Cios, John Clore
> **Publicado em:** BioMed Research International, 2014

---

## ✨ Funcionalidades

### 🏠 **Página Principal (MedVision AI)**
- Documentação completa do dataset
- Características e informações detalhadas
- Tabela de variáveis com exemplos
- Guia de navegação

### 📊 **Análise Exploratória** (4 abas especializadas)

#### 📈 **Métricas Básicas**
- Total de registros e colunas
- Identificação de dados duplicados e únicos
- Análise de tipos de dados
- Mapeamento completo de valores nulos

#### 📊 **Distribuições**
- Gráficos de barras para as 20 principais variáveis
- Contagem de valores únicos e nulos
- Top 20 valores mais frequentes por variável

#### 📈 **Análise Univariada - Dados Contínuos**
- Estatísticas descritivas (média, mediana, desvio padrão, quartis)
- Histogramas e boxplots interativos
- Detecção automática de outliers
- Análise de 8 variáveis numéricas principais

#### 🥧 **Análise Univariada - Dados Categóricos**
- Gráficos de pizza interativos
- Tabelas de frequência detalhadas
- Índice de diversidade (entropia normalizada)
- Análise de concentração por categoria

### 📋 **Dados Brutos**
- **Filtros avançados** organizados por:
  - Demografia (raça, gênero, idade)
  - Internação (tempo, especialidade)
  - Exames e medicamentos
  - Status de readmissão
- **Seleção personalizada** de colunas
- **Estatísticas em tempo real**
- **Download em CSV** dos dados filtrados
- **Resumo automático** dos filtros aplicados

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
cd diabetes

# Ou se você já tem os arquivos localmente
cd caminho/para/o/projeto/diabetes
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

- **streamlit==1.50.0** - Framework web para aplicações de dados
- **pandas==2.3.2** - Manipulação e análise de dados
- **plotly==6.3.0** - Visualizações interativas
- **requests==2.32.5** - Requisições HTTP
- **numpy** (dependência indireta) - Computação numérica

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
diabetes/
├── README.md                          # Este arquivo
├── conjunto_dados_diabetes.md         # Documentação do dataset
├── app/                               # Aplicação Streamlit
│   ├── MedVision_AI.py               # Página principal
│   ├── requirements.txt               # Dependências Python
│   ├── data/                         # Dados do projeto
│   │   ├── diabetic_data.csv         # Dataset principal (101.766 registros)
│   │   └── IDS_mapping.csv           # Mapeamento de IDs
│   ├── pages/                        # Páginas da aplicação
│   │   ├── 1_Analise_Exploratoria.py # Análises estatísticas
│   │   └── Dados brutos.py           # Interface de dados brutos
│   ├── .streamlit/                   # Configurações do Streamlit
│   └── venv/                         # Ambiente virtual (se criado)
└── diabetes+130-us+hospitals+for+years+1999-2008.zip  # Dataset original
```

### Descrição dos Arquivos Principais

#### **📄 Arquivos de Configuração**
- `requirements.txt` - Lista de dependências Python necessárias
- `.streamlit/config.toml` - Configurações personalizadas do Streamlit

#### **📊 Páginas da Aplicação**
- `MedVision_AI.py` - Página inicial com documentação do dataset
- `1_Analise_Exploratoria.py` - Página principal de análises com 4 abas
- `Dados brutos.py` - Interface interativa para exploração de dados

#### **📂 Dados**
- `diabetic_data.csv` - Dataset principal (18.3 MB, 101.766 registros)
- `IDS_mapping.csv` - Arquivo de mapeamento de identificadores (2.5 KB)

---

## 📱 Uso da Aplicação

### 🏠 **Navegação Básica**
1. **Página Principal** - Informações sobre o dataset
2. **Menu Lateral** - Navegação entre diferentes análises
3. **Abas** - Organização de conteúdo dentro de cada página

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

---

## 📊 Dados

### **Fonte Original**
- **Período:** 1999-2008 (10 anos)
- **Hospitais:** 130 hospitais e redes de saúde dos EUA
- **Registros:** 101.766 encontros hospitalares
- **Variáveis:** 50 atributos

### **Critérios de Inclusão**
1. Internação hospitalar
2. Diagnóstico de diabetes
3. Tempo de internação: 1-14 dias
4. Realização de exames laboratoriais
5. Administração de medicamentos

### **Variáveis Principais**
- **Demografia:** raça, gênero, idade
- **Internação:** tipo de admissão, especialidade, tempo de permanência
- **Clínicas:** exames laboratoriais, medicamentos, diagnósticos
- **Desfecho:** readmissão (NO, <30 dias, >30 dias)

### **Considerações sobre Dados**
- **Valores ausentes:** Presentes em várias colunas (marcados como '?' ou vazios)
- **Dados sensíveis:** Inclui informações demográficas dos pacientes
- **Privacidade:** IDs são anonimizados

---

## 🛠️ Tecnologias Utilizadas

### **Backend & Processamento**
- **Python 3.8+** - Linguagem de programação principal
- **Pandas** - Manipulação e análise de dados
- **NumPy** - Computação numérica
- **Plotly** - Visualizações interativas

### **Frontend & Interface**
- **Streamlit** - Framework web para aplicações de dados
- **HTML/CSS** (através do Streamlit) - Interface de usuário
- **JavaScript** (Plotly) - Interatividade dos gráficos

### **Análise Estatística**
- **Estatística Descritiva** - Média, mediana, quartis, desvio padrão
- **Teoria da Informação** - Cálculo de entropia para diversidade
- **Detecção de Outliers** - Método IQR (Interquartile Range)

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

#### ❌ **Erro: "FileNotFoundError: diabetic_data.csv"**
```bash
# Solução: Executar do diretório correto
cd app
streamlit run MedVision_AI.py
```

#### ❌ **Aplicação não carrega/muito lenta**
- Verifique se tem pelo menos **4GB de RAM** disponível
- O dataset tem 18MB e pode exigir recursos consideráveis
- Feche outras aplicações se necessário

#### ❌ **Gráficos não aparecem**
```bash
# Solução: Atualizar Plotly
pip install --upgrade plotly
```

### **Verificação de Saúde da Instalação**
```bash
# Testar importações
python -c "import streamlit, pandas, plotly; print('✅ Todas as dependências OK!')"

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
3. Commit suas mudanças (`git commit -am 'Adiciona nova análise bivariada'`)
4. Push para a branch (`git push origin feature/nova-analise`)
5. Abra um Pull Request

### **Ideias para Contribuições**
- 📊 Análises bivariadas e multivariadas
- 🤖 Modelos de machine learning para predição
- 📈 Dashboards interativos adicionais
- 🔍 Análises específicas por especialidade médica
- 📝 Melhorias na documentação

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
O dataset é de domínio público e foi originalmente publicado no artigo científico mencionado. O uso é permitido para fins de pesquisa e educação.

### **Código**
O código desenvolvido está disponível para uso educacional e de pesquisa.

---

## 🙏 Agradecimentos

- **FIAP** - Instituição de ensino
- **Autores do dataset original** - Beata Strack et al.
- **Comunidade Streamlit** - Framework excepcional para aplicações de dados
- **Comunidade Python** - Bibliotecas de análise de dados

---

**🏥 MedVision AI - Transformando dados médicos em insights valiosos**

*Desenvolvido com ❤️ para análise de dados médicos*