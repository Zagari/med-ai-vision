# 🩺 MedVision AI

Sistema inteligente de suporte ao diagnóstico médico utilizando Machine Learning para análise automática de dados cardiovasculares e diabéticos.

**Tech Challenge IADT - Fase 1**
Desenvolvido por: **Diego, Drika, Raiche, Renan e Zagari**

---

## 📋 Sobre o Projeto

O **MedVision AI** é um projeto acadêmico que implementa modelos de Machine Learning para auxiliar na análise de dados médicos, focando em:
- Predição de doenças cardiovasculares
- Análise de fatores de risco para diabetes
- Identificação de padrões em dados clínicos

Este projeto demonstra a aplicação prática de técnicas de Ciência de Dados e Inteligência Artificial no contexto da saúde, com objetivo educacional e de pesquisa.

---

## 🗂️ Estrutura do Repositório

```
medvision-ai/
│
├── analise exploratoria/         # Análises exploratórias dos conjuntos de dados
│   ├── 01-heart_303/             # Primeira Tentativa: Dataset cardiovascular (303 registros)
│   ├── 02-diabetes/              # Segunda Tentativa: Dataset de diabetes (app Streamlit)
│   ├── 03-heart-Streamlit/       # Terceira Tentativa: Visualização interativa de dados cardiovasculares
│   └── 04-heart-JupyterNotebook/ # Mesma base com Notebook: Análise exploratória em Jupyter Notebook
│
├── data/                          # Conjuntos de dados processados
│   ├── data_processed.csv         # Dados processados
│   └── heart_2020_cleaned.csv     # Dados cardiovasculares limpos
│
├── notebooks_modelos/             # Notebooks de treinamento e validação
│   ├── tech_challenge_modelos.ipynb  # Notebook principal de modelagem
│   └── modelos_salvos/            # Modelos treinados salvos
│       ├── modelo_knn_final.joblib
│       ├── modelo_logreg_final.joblib
│       └── modelo_svm_final.joblib
│
├── relatorio_final/               # Documentação do projeto
│   └── relatorio_tech_challenge.pdf
│
└── enunciado_desafio/            # Especificações do desafio
```

---

## 📊 Conjuntos de Dados

### 1. Heart Disease Dataset
- **Fonte**: UCI Machine Learning Repository
- **Registros**: 303 observações
- **Variáveis**: 14 atributos clínicos
- **Objetivo**: Predição de doenças cardiovasculares

### 2. Heart Disease 2020 Dataset
- **Fonte**: CDC - Behavioral Risk Factor Surveillance System
- **Registros**: 319,795+ observações
- **Objetivo**: Análise de fatores de risco cardiovascular

### 3. Diabetes Dataset
- **Fonte**: UCI Machine Learning Repository
- **Registros**: Dataset de hospitais dos EUA (1999-2008)
- **Objetivo**: Análise de fatores relacionados ao diabetes

---

## 🔬 Análises Exploratórias Disponíveis

1. **Análise Cardiovascular Básica** (`01-heart_303/`)
   - Exploração inicial do dataset heart
   - Análise de correlações
   - Visualizações estatísticas

2. **Análise de Diabetes** (`02-diabetes/`)
   - Aplicação Streamlit interativa
   - Visualização de dados brutos
   - Dashboard de análise exploratória

3. **Dashboard Cardiovascular** (`03-heart-Streamlit/`)
   - Interface interativa para exploração de dados
   - Visualizações dinâmicas
   - Análise de múltiplas variáveis

4. **Análise Completa em Notebook** (`04-heart-JupyterNotebook/`)
   - Análise exploratória detalhada
   - Preparação de dados
   - Visualizações avançadas

---

## 🤖 Modelos Implementados

Três modelos de Machine Learning foram treinados e validados:

### 1. **K-Nearest Neighbors (KNN)**
- Algoritmo de classificação baseado em proximidade
- Modelo salvo: `modelo_knn_final.joblib` (43 MB)

### 2. **Regressão Logística**
- Modelo linear para classificação binária
- Modelo salvo: `modelo_logreg_final.joblib` (4.7 KB)

### 3. **Support Vector Machine (SVM)**
- Classificador de margem máxima
- Modelo salvo: `modelo_svm_final.joblib` (11 MB)

**Notebook de Treinamento**: `notebooks_modelos/tech_challenge_modelos.ipynb`

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.11**
- **Pandas** - Manipulação de dados
- **NumPy** - Computação numérica
- **Scikit-learn** - Machine Learning
- **Matplotlib/Seaborn** - Visualização de dados
- **Plotly** - Gráficos interativos
- **Streamlit** - Aplicações web interativas
- **Jupyter Notebook** - Análise exploratória

---

## 🚀 Como Usar

### Pré-requisitos
```bash
python >= 3.11
```

### Instalação

1. Clone o repositório:
```bash
git clone https://github.com/zagari/medvision-ai.git
cd medvision-ai
```

2. Instale as dependências:
```bash
pip install -r notebooks_modelos/requirements.txt
```

### Executar Análises Exploratórias

#### Streamlit - Análise de Diabetes
```bash
cd "analise exploratoria/02-diabetes/app"
streamlit run MedVision_AI.py
```

#### Streamlit - Análise Cardiovascular
```bash
cd "analise exploratoria/03-heart-Streamlit/app"
streamlit run Home.py
```

#### Jupyter Notebooks
```bash
jupyter notebook
# Navegue até a pasta desejada e abra os notebooks .ipynb
```

### Treinar/Validar Modelos
```bash
jupyter notebook "notebooks_modelos/tech_challenge_modelos.ipynb"
```

---

## 📚 Disponibilização do Código

Todo o código desenvolvido neste projeto está disponível publicamente em:

**GitHub**: [https://github.com/zagari/medvision-ai](https://github.com/zagari/medvision-ai)

### Conteúdo Disponível:
- ✅ Conjuntos de dados de análise
- ✅ Análise exploratória de cada conjunto de dados
- ✅ Notebooks de treino e validação dos 3 modelos
- ✅ Modelos treinados e salvos
- ✅ Aplicações Streamlit para visualização interativa
- ✅ Relatório técnico completo em PDF

### Licença
**MIT License** - Código aberto para fins educacionais e de pesquisa

### Documentação
- README completo com instruções de uso
- Relatório técnico detalhado: `relatorio_final/relatorio_tech_challenge.pdf`
- Notebooks comentados e documentados

### Vídeo Demonstrativo
🎥 **[LINK DO VÍDEO]** [https://www.youtube.com/watch?v=m_EQbtASt_U](https://www.youtube.com/watch?v=m_EQbtASt_U)

---

## ⚠️ Aviso Importante

Este projeto é de caráter **experimental e acadêmico**.
**NÃO deve ser utilizado para diagnóstico médico real.**

Os modelos desenvolvidos servem apenas para fins educacionais e de demonstração de técnicas de Machine Learning aplicadas a dados de saúde.

---

## 👥 Equipe

- **Adriana Martins de Souza - RM 368050**
- **Diego Oliveira da Silva RM 367964**
- **Eduardo Nicola F. Zagari - RM 368021**
- **Rodrigo Raiche - RM 367254**
- **Renan de Assis Torres - RM 3685131**

**Instituição**: FIAP - Pós-Graduação em Inteligência Artificial para Devs

**Disciplina**: Tech Challenge IADT - Fase 1

---

## 📄 Licença

Este projeto está licenciado sob a **MIT License** - veja o arquivo [LICENSE](LICENSE) para detalhes.

---

## 📞 Contato

Para dúvidas ou sugestões sobre este projeto:
- **Repositório**: [https://github.com/zagari/medvision-ai/issues](https://github.com/zagari/medvision-ai/issues)

---

**Desenvolvido com** ❤️ **para o Tech Challenge IADT - Fase 1**
