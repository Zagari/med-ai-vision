import streamlit as st
import pandas as pd

st.set_page_config(page_title="MedVision AI", page_icon="🏥", layout='wide')

st.title("🏥 MedVision AI")
st.subheader("Análise Inteligente de Dados Médicos - Diabetes")

st.markdown("""
# Conjunto de Dados de Pacientes com Diabetes

O conjunto de dados representa **dez anos (1999–2008)** de cuidados clínicos em **130 hospitais e redes integradas de saúde dos EUA**.

Cada linha corresponde aos registros hospitalares de pacientes diagnosticados com **diabetes**, que passaram por exames laboratoriais, receberam medicações e permaneceram internados por até **14 dias**.

O objetivo é determinar a **readmissão precoce do paciente em até 30 dias após a alta**.

Esse problema é relevante pelos seguintes motivos:

- Apesar das evidências de alta qualidade mostrando melhores desfechos clínicos em pacientes diabéticos que recebem diversas intervenções preventivas e terapêuticas, muitos não as recebem.
- Isso pode ser parcialmente atribuído ao **manejo arbitrário do diabetes em ambientes hospitalares**, que falha no controle glicêmico.
- A falta de cuidados adequados não só **aumenta os custos hospitalares** (devido às readmissões), mas também impacta a **morbidade e mortalidade dos pacientes**, que podem enfrentar complicações associadas ao diabetes.

---

## Características do Conjunto de Dados

- **Tipo:** Multivariado
- **Área:** Saúde e Medicina
- **Tarefas Associadas:** Classificação, Agrupamento
- **Tipos de Atributos:** Categóricos, Inteiros

- **Número de Instâncias:** 101.766
- **Número de Atributos:** 47

---

## Informações do Conjunto de Dados

**O que representam as instâncias?**
Registros hospitalares de pacientes diagnosticados com diabetes.

**Existem recomendações de divisão dos dados?**
Não há recomendação específica. Pode-se usar a divisão padrão treino-teste ou uma divisão em três partes (treino–validação–teste) para seleção de modelos.

**O conjunto de dados contém informações sensíveis?**
Sim. Inclui informações sobre **idade, gênero e raça** dos pacientes.

---

## Informações Adicionais

O conjunto de dados inclui mais de **50 atributos** representando informações sobre pacientes e resultados hospitalares. Os dados foram extraídos de encontros que atenderam aos seguintes critérios:

1. Internação hospitalar.
2. Diagnóstico de diabetes em qualquer forma.
3. Tempo de internação de **1 a 14 dias**.
4. Realização de **exames laboratoriais**.
5. Administração de **medicações**.

Os atributos incluem, por exemplo: número do paciente, raça, gênero, idade, tipo de admissão, tempo no hospital, especialidade médica, número de exames laboratoriais, resultado do teste HbA1c, diagnósticos, quantidade de medicamentos, medicamentos para diabetes, além de número de visitas ambulatoriais, emergenciais e de internação no ano anterior.

**Valores Ausentes:** Sim

---

## Artigo Introdutório

**Título:** Impacto da Medição de HbA1c nas Taxas de Readmissão Hospitalar: Análise de 70.000 Registros de Pacientes de Banco de Dados Clínico
**Autores:** Beata Strack, Jonathan DeShazo, Chris Gennings, Juan Olmo, Sebastian Ventura, Krzysztof Cios, John Clore
**Ano:** 2014
**Publicado em:** *BioMed Research International*, vol. 2014

---

## Tabela de Variáveis (Exemplo)
""")

# Criando a tabela de variáveis usando st.dataframe para melhor visualização
variaveis_exemplo = pd.DataFrame({
    'Nome da Variável': [
        'encounter_id', 'patient_nbr', 'race', 'gender', 'age',
        'weight', 'admission_type_id', 'discharge_disposition_id',
        'admission_source_id', 'time_in_hospital'
    ],
    'Papel': [
        'ID', 'ID', 'Atributo', 'Atributo', 'Atributo',
        'Atributo', 'Atributo', 'Atributo', 'Atributo', 'Atributo'
    ],
    'Tipo': [
        '—', '—', 'Categórico', 'Categórico', 'Categórico',
        'Categórico', 'Categórico', 'Categórico', 'Categórico', 'Inteiro'
    ],
    'Demográfico': [
        '—', '—', 'Raça', 'Gênero', 'Idade',
        '—', '—', '—', '—', '—'
    ],
    'Descrição': [
        'Identificador único do encontro',
        'Identificador único do paciente',
        'Valores: Caucasiano, Asiático, Afro-americano, Hispânico, Outros',
        'Valores: masculino, feminino, desconhecido/inválido',
        'Intervalos de 10 anos: [0,10), [10,20), ..., [90,100)',
        'Peso em libras',
        'Identificador inteiro (9 valores: emergência, urgência, eletiva, etc.)',
        'Identificador inteiro (29 valores: alta para casa, óbito, não disponível)',
        'Identificador inteiro (21 valores: encaminhamento médico, emergência etc.)',
        'Número de dias entre admissão e alta'
    ],
    'Valores Ausentes': [
        'Não', 'Não', 'Sim', 'Não', 'Não',
        'Sim', 'Não', 'Não', 'Não', 'Não'
    ]
})

st.dataframe(variaveis_exemplo, use_container_width=True)

st.markdown("""
---

## Informações Variáveis Detalhadas

A descrição completa de todos os atributos está disponível na Tabela 1 do artigo:

Beata Strack, Jonathan P. DeShazo, Chris Gennings, Juan L. Olmo, Sebastian Ventura, Krzysztof J. Cios e John N. Clore,
"Impacto da Medição de HbA1c nas Taxas de Readmissão Hospitalar: Análise de 70.000 Registros de Pacientes de Banco de Dados Clínico,"
*BioMed Research International*, vol. 2014, Article ID 781670, 11 páginas, 2014.

🔗 [Link para o artigo](http://www.hindawi.com/journals/bmri/2014/781670/)

---

## Arquivos do Conjunto de Dados
""")

# Criando a tabela de arquivos
arquivos_dados = pd.DataFrame({
    'Arquivo': ['diabetic_data.csv', 'IDS_mapping.csv'],
    'Tamanho': ['18.3 MB', '2.5 KB']
})

st.dataframe(arquivos_dados, use_container_width=True)

st.markdown("""
---

### 📁 Localização dos Dados

Os dados estão disponíveis no diretório `app/data/` desta aplicação:
- `diabetic_data.csv` - Dataset principal com os registros hospitalares
- `IDS_mapping.csv` - Arquivo de mapeamento de identificadores

---

### 🚀 Navegação

Use o menu lateral para explorar as diferentes análises disponíveis:

#### **📊 Análise Exploratória**
Página principal de análises com 4 abas especializadas:
- **📈 Métricas Básicas** - Visão geral do dataset (linhas, colunas, duplicados, tipos de dados, valores nulos)
- **📊 Distribuições** - Gráficos de barras das 20 principais variáveis do dataset
- **📈 Análise Univariada - Dados Contínuos** - Estatísticas descritivas, histogramas e boxplots para variáveis numéricas
- **🥧 Análise Univariada - Dados Categóricos** - Gráficos de pizza e análise de diversidade para variáveis categóricas

#### **📋 Dados Brutos**
Interface interativa para exploração dos dados originais:
- **Filtros avançados** por demografia, internação, exames, medicamentos e readmissão
- **Seleção de colunas** personalizável
- **Estatísticas em tempo real** dos dados filtrados
- **Download em CSV** dos dados filtrados
- **Resumo dos filtros** aplicados
""")