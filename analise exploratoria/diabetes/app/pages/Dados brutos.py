import streamlit as st
import pandas as pd
import time
import os

@st.cache_data
def converte_csv(df):
    return df.to_csv(index = False).encode('utf-8')

@st.cache_data
def carregar_dados():
    # Carrega os dados de diabetes do arquivo local
    caminho_dados = os.path.join('data', 'diabetic_data.csv')
    dados = pd.read_csv(caminho_dados)

    # Substitui valores '?' por NaN para melhor tratamento
    dados = dados.replace('?', pd.NA)

    return dados

def mensagem_sucesso():
    sucesso = st.success('Arquivo baixado com sucesso!', icon = "✅")
    time.sleep(5)
    sucesso.empty()

st.title('📋 DADOS BRUTOS - DIABETES')
st.markdown("Dataset com registros hospitalares de pacientes com diabetes (1999-2008)")

# Carrega os dados
dados = carregar_dados()

with st.expander('Colunas'):
    colunas = st.multiselect('Selecione as colunas', list(dados.columns), list(dados.columns))

# Informações sobre o dataset
st.info(f"""
**Informações do Dataset:**
- **Total de registros:** {dados.shape[0]:,}
- **Total de colunas:** {dados.shape[1]}
- **Período:** 1999-2008
- **Hospitais:** 130 nos EUA
""")

st.sidebar.title('🔍 Filtros')

# Filtros para os dados de diabetes
with st.sidebar.expander('👥 Demografia'):
    racas = dados['race'].dropna().unique()
    raca_selecionada = st.multiselect('Raça', racas, racas)

    generos = dados['gender'].dropna().unique()
    genero_selecionado = st.multiselect('Gênero', generos, generos)

    idades = dados['age'].dropna().unique()
    idade_selecionada = st.multiselect('Faixa Etária', sorted(idades), sorted(idades))

with st.sidebar.expander('🏥 Internação'):
    tempo_min = int(dados['time_in_hospital'].min())
    tempo_max = int(dados['time_in_hospital'].max())
    tempo_hospital = st.slider('Tempo no Hospital (dias)', tempo_min, tempo_max, (tempo_min, tempo_max))

    especialidades = dados['medical_specialty'].dropna().unique()
    especialidade_selecionada = st.multiselect('Especialidade Médica', sorted(especialidades), sorted(especialidades))

with st.sidebar.expander('🧪 Exames e Medicamentos'):
    num_lab_min = int(dados['num_lab_procedures'].min())
    num_lab_max = int(dados['num_lab_procedures'].max())
    num_lab = st.slider('Número de Exames Laboratoriais', num_lab_min, num_lab_max, (num_lab_min, num_lab_max))

    num_med_min = int(dados['num_medications'].min())
    num_med_max = int(dados['num_medications'].max())
    num_medications = st.slider('Número de Medicamentos', num_med_min, num_med_max, (num_med_min, num_med_max))

    # Filtros para resultados de A1C e glicose
    a1c_resultados = dados['A1Cresult'].dropna().unique()
    a1c_selecionado = st.multiselect('Resultado A1C', a1c_resultados, a1c_resultados)

    glicose_resultados = dados['max_glu_serum'].dropna().unique()
    glicose_selecionado = st.multiselect('Glicose Sérica Máxima', glicose_resultados, glicose_resultados)

with st.sidebar.expander('💊 Medicamentos para Diabetes'):
    diabetes_med = dados['diabetesMed'].dropna().unique()
    diabetes_med_selecionado = st.multiselect('Medicamento para Diabetes', diabetes_med, diabetes_med)

    mudanca = dados['change'].dropna().unique()
    mudanca_selecionada = st.multiselect('Mudança na Medicação', mudanca, mudanca)

with st.sidebar.expander('📊 Readmissão'):
    readmitidos = dados['readmitted'].dropna().unique()
    readmissao_selecionada = st.multiselect('Status de Readmissão', readmitidos, readmitidos)

# Aplicar filtros
dados_filtrados = dados.copy()

# Filtros demográficos
if raca_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['race'].isin(raca_selecionada)]

if genero_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['gender'].isin(genero_selecionado)]

if idade_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['age'].isin(idade_selecionada)]

# Filtros de internação
dados_filtrados = dados_filtrados[
    (dados_filtrados['time_in_hospital'] >= tempo_hospital[0]) &
    (dados_filtrados['time_in_hospital'] <= tempo_hospital[1])
]

if especialidade_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['medical_specialty'].isin(especialidade_selecionada)]

# Filtros de exames e medicamentos
dados_filtrados = dados_filtrados[
    (dados_filtrados['num_lab_procedures'] >= num_lab[0]) &
    (dados_filtrados['num_lab_procedures'] <= num_lab[1])
]

dados_filtrados = dados_filtrados[
    (dados_filtrados['num_medications'] >= num_medications[0]) &
    (dados_filtrados['num_medications'] <= num_medications[1])
]

if a1c_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['A1Cresult'].isin(a1c_selecionado)]

if glicose_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['max_glu_serum'].isin(glicose_selecionado)]

# Filtros de medicamentos para diabetes
if diabetes_med_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['diabetesMed'].isin(diabetes_med_selecionado)]

if mudanca_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['change'].isin(mudanca_selecionada)]

# Filtros de readmissão
if readmissao_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['readmitted'].isin(readmissao_selecionada)]

# Selecionar colunas
dados_filtrados = dados_filtrados[colunas]

# Exibir tabela
st.dataframe(dados_filtrados, use_container_width=True)

# Estatísticas dos dados filtrados
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("📊 Total de Registros", f"{dados_filtrados.shape[0]:,}")
with col2:
    st.metric("📋 Colunas Selecionadas", dados_filtrados.shape[1])
with col3:
    if dados_filtrados.shape[0] > 0:
        percentual = (dados_filtrados.shape[0] / dados.shape[0]) * 100
        st.metric("🔍 % do Dataset Original", f"{percentual:.1f}%")
    else:
        st.metric("🔍 % do Dataset Original", "0.0%")

# Download dos dados
st.markdown("---")
st.markdown("### 💾 Download dos Dados Filtrados")
col1, col2 = st.columns([3, 1])
with col1:
    nome_arquivo = st.text_input('Nome do arquivo', value='dados_diabetes_filtrados', placeholder="Digite o nome do arquivo")
    nome_arquivo_final = f"{nome_arquivo}.csv"
with col2:
    st.markdown("<br>", unsafe_allow_html=True)  # Espaçamento
    if dados_filtrados.shape[0] > 0:
        st.download_button(
            '⬇️ Baixar CSV',
            data=converte_csv(dados_filtrados),
            file_name=nome_arquivo_final,
            mime='text/csv',
            on_click=mensagem_sucesso,
            use_container_width=True
        )
    else:
        st.button('⬇️ Baixar CSV', disabled=True, help="Nenhum dado para download")

# Resumo dos filtros aplicados
if dados_filtrados.shape[0] != dados.shape[0]:
    with st.expander("📋 Resumo dos Filtros Aplicados"):
        st.write("**Filtros ativos:**")
        filtros_ativos = []

        if raca_selecionada and len(raca_selecionada) < len(dados['race'].dropna().unique()):
            filtros_ativos.append(f"- Raça: {', '.join(raca_selecionada)}")

        if genero_selecionado and len(genero_selecionado) < len(dados['gender'].dropna().unique()):
            filtros_ativos.append(f"- Gênero: {', '.join(genero_selecionado)}")

        if idade_selecionada and len(idade_selecionada) < len(dados['age'].dropna().unique()):
            filtros_ativos.append(f"- Idade: {len(idade_selecionada)} faixas selecionadas")

        if tempo_hospital != (tempo_min, tempo_max):
            filtros_ativos.append(f"- Tempo no hospital: {tempo_hospital[0]} a {tempo_hospital[1]} dias")

        if filtros_ativos:
            st.write("\n".join(filtros_ativos))
        else:
            st.write("Somente filtros de colunas aplicados")