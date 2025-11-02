import streamlit as st
import pandas as pd
import time
import os

@st.cache_data
def converte_csv(df):
    return df.to_csv(index = False).encode('utf-8')

@st.cache_data
def carregar_dados():
    # Carrega os dados de doenças cardíacas do arquivo local
    caminho_dados = os.path.join('data', 'heart_2020_cleaned.csv')
    dados = pd.read_csv(caminho_dados)

    return dados

def mensagem_sucesso():
    sucesso = st.success('Arquivo baixado com sucesso!', icon = "✅")
    time.sleep(5)
    sucesso.empty()

st.title('📋 DADOS BRUTOS - DOENÇAS CARDÍACAS')
st.markdown("Dataset BRFSS 2020 com dados de saúde cardiovascular dos EUA")

# Carrega os dados
dados = carregar_dados()

with st.expander('Colunas'):
    colunas = st.multiselect('Selecione as colunas', list(dados.columns), list(dados.columns))

# Informações sobre o dataset
st.info(f"""
**Informações do Dataset:**
- **Total de registros:** {dados.shape[0]:,}
- **Total de colunas:** {dados.shape[1]}
- **Ano:** 2020
- **Fonte:** BRFSS (CDC)
""")

st.sidebar.title('🔍 Filtros')

# Filtros para os dados de doenças cardíacas
with st.sidebar.expander('👥 Demografia'):
    racas = dados['Race'].dropna().unique()
    raca_selecionada = st.multiselect('Raça', sorted(racas), sorted(racas))

    generos = dados['Sex'].dropna().unique()
    genero_selecionado = st.multiselect('Sexo', sorted(generos), sorted(generos))

    idades = dados['AgeCategory'].dropna().unique()
    idade_selecionada = st.multiselect('Faixa Etária', sorted(idades), sorted(idades))

    # Filtro de IMC
    bmi_min = float(dados['BMI'].min())
    bmi_max = float(dados['BMI'].max())
    bmi_range = st.slider('IMC (Índice de Massa Corporal)', bmi_min, bmi_max, (bmi_min, bmi_max), step=0.1)

with st.sidebar.expander('❤️ Condições Cardíacas'):
    doenca_cardiaca = dados['HeartDisease'].dropna().unique()
    doenca_cardiaca_selecionada = st.multiselect('Doença Cardíaca', sorted(doenca_cardiaca), sorted(doenca_cardiaca))

    avc = dados['Stroke'].dropna().unique()
    avc_selecionado = st.multiselect('AVC (Derrame)', sorted(avc), sorted(avc))

with st.sidebar.expander('🏥 Outras Doenças'):
    diabetes = dados['Diabetic'].dropna().unique()
    diabetes_selecionado = st.multiselect('Diabetes', sorted(diabetes), sorted(diabetes))

    asma = dados['Asthma'].dropna().unique()
    asma_selecionada = st.multiselect('Asma', sorted(asma), sorted(asma))

    doenca_renal = dados['KidneyDisease'].dropna().unique()
    doenca_renal_selecionada = st.multiselect('Doença Renal', sorted(doenca_renal), sorted(doenca_renal))

    cancer_pele = dados['SkinCancer'].dropna().unique()
    cancer_pele_selecionado = st.multiselect('Câncer de Pele', sorted(cancer_pele), sorted(cancer_pele))

with st.sidebar.expander('🚬 Hábitos e Comportamentos'):
    fumantes = dados['Smoking'].dropna().unique()
    fumante_selecionado = st.multiselect('Tabagismo', sorted(fumantes), sorted(fumantes))

    alcool = dados['AlcoholDrinking'].dropna().unique()
    alcool_selecionado = st.multiselect('Consumo de Álcool', sorted(alcool), sorted(alcool))

    atividade_fisica = dados['PhysicalActivity'].dropna().unique()
    atividade_fisica_selecionada = st.multiselect('Atividade Física', sorted(atividade_fisica), sorted(atividade_fisica))

with st.sidebar.expander('😴 Saúde Geral'):
    saude_geral = dados['GenHealth'].dropna().unique()
    saude_geral_selecionada = st.multiselect('Saúde Geral', sorted(saude_geral), sorted(saude_geral))

    dificuldade_andar = dados['DiffWalking'].dropna().unique()
    dificuldade_andar_selecionada = st.multiselect('Dificuldade para Andar', sorted(dificuldade_andar), sorted(dificuldade_andar))

    # Filtros numéricos para saúde
    sleep_min = int(dados['SleepTime'].min())
    sleep_max = int(dados['SleepTime'].max())
    sleep_range = st.slider('Horas de Sono', sleep_min, sleep_max, (sleep_min, sleep_max))

    physical_health_min = int(dados['PhysicalHealth'].min())
    physical_health_max = int(dados['PhysicalHealth'].max())
    physical_health_range = st.slider('Dias de Má Saúde Física (último mês)', physical_health_min, physical_health_max, (physical_health_min, physical_health_max))

    mental_health_min = int(dados['MentalHealth'].min())
    mental_health_max = int(dados['MentalHealth'].max())
    mental_health_range = st.slider('Dias de Má Saúde Mental (último mês)', mental_health_min, mental_health_max, (mental_health_min, mental_health_max))

# Aplicar filtros
dados_filtrados = dados.copy()

# Filtros demográficos
if raca_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['Race'].isin(raca_selecionada)]

if genero_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['Sex'].isin(genero_selecionado)]

if idade_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['AgeCategory'].isin(idade_selecionada)]

# Filtro de IMC
dados_filtrados = dados_filtrados[
    (dados_filtrados['BMI'] >= bmi_range[0]) &
    (dados_filtrados['BMI'] <= bmi_range[1])
]

# Filtros de condições cardíacas
if doenca_cardiaca_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['HeartDisease'].isin(doenca_cardiaca_selecionada)]

if avc_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['Stroke'].isin(avc_selecionado)]

# Filtros de outras doenças
if diabetes_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['Diabetic'].isin(diabetes_selecionado)]

if asma_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['Asthma'].isin(asma_selecionada)]

if doenca_renal_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['KidneyDisease'].isin(doenca_renal_selecionada)]

if cancer_pele_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['SkinCancer'].isin(cancer_pele_selecionado)]

# Filtros de hábitos e comportamentos
if fumante_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['Smoking'].isin(fumante_selecionado)]

if alcool_selecionado:
    dados_filtrados = dados_filtrados[dados_filtrados['AlcoholDrinking'].isin(alcool_selecionado)]

if atividade_fisica_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['PhysicalActivity'].isin(atividade_fisica_selecionada)]

# Filtros de saúde geral
if saude_geral_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['GenHealth'].isin(saude_geral_selecionada)]

if dificuldade_andar_selecionada:
    dados_filtrados = dados_filtrados[dados_filtrados['DiffWalking'].isin(dificuldade_andar_selecionada)]

# Filtros numéricos de saúde
dados_filtrados = dados_filtrados[
    (dados_filtrados['SleepTime'] >= sleep_range[0]) &
    (dados_filtrados['SleepTime'] <= sleep_range[1])
]

dados_filtrados = dados_filtrados[
    (dados_filtrados['PhysicalHealth'] >= physical_health_range[0]) &
    (dados_filtrados['PhysicalHealth'] <= physical_health_range[1])
]

dados_filtrados = dados_filtrados[
    (dados_filtrados['MentalHealth'] >= mental_health_range[0]) &
    (dados_filtrados['MentalHealth'] <= mental_health_range[1])
]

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
    nome_arquivo = st.text_input('Nome do arquivo', value='dados_heart_filtrados', placeholder="Digite o nome do arquivo")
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

        # Filtros demográficos
        if raca_selecionada and len(raca_selecionada) < len(dados['Race'].dropna().unique()):
            filtros_ativos.append(f"- Raça: {', '.join(raca_selecionada)}")

        if genero_selecionado and len(genero_selecionado) < len(dados['Sex'].dropna().unique()):
            filtros_ativos.append(f"- Sexo: {', '.join(genero_selecionado)}")

        if idade_selecionada and len(idade_selecionada) < len(dados['AgeCategory'].dropna().unique()):
            filtros_ativos.append(f"- Idade: {len(idade_selecionada)} faixas selecionadas")

        # Filtro de IMC
        if bmi_range != (bmi_min, bmi_max):
            filtros_ativos.append(f"- IMC: {bmi_range[0]:.1f} a {bmi_range[1]:.1f}")

        # Filtros de condições
        if doenca_cardiaca_selecionada and len(doenca_cardiaca_selecionada) < len(dados['HeartDisease'].dropna().unique()):
            filtros_ativos.append(f"- Doença Cardíaca: {', '.join(doenca_cardiaca_selecionada)}")

        if avc_selecionado and len(avc_selecionado) < len(dados['Stroke'].dropna().unique()):
            filtros_ativos.append(f"- AVC: {', '.join(avc_selecionado)}")

        # Filtros de hábitos
        if fumante_selecionado and len(fumante_selecionado) < len(dados['Smoking'].dropna().unique()):
            filtros_ativos.append(f"- Tabagismo: {', '.join(fumante_selecionado)}")

        if alcool_selecionado and len(alcool_selecionado) < len(dados['AlcoholDrinking'].dropna().unique()):
            filtros_ativos.append(f"- Álcool: {', '.join(alcool_selecionado)}")

        # Filtros numéricos
        if sleep_range != (sleep_min, sleep_max):
            filtros_ativos.append(f"- Horas de Sono: {sleep_range[0]} a {sleep_range[1]}h")

        if physical_health_range != (physical_health_min, physical_health_max):
            filtros_ativos.append(f"- Saúde Física: {physical_health_range[0]} a {physical_health_range[1]} dias")

        if mental_health_range != (mental_health_min, mental_health_max):
            filtros_ativos.append(f"- Saúde Mental: {mental_health_range[0]} a {mental_health_range[1]} dias")

        if filtros_ativos:
            st.write("\n".join(filtros_ativos))
        else:
            st.write("Somente filtros de colunas aplicados")