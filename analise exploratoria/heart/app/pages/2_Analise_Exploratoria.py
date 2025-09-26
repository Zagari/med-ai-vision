import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os

st.set_page_config(layout='wide')

@st.cache_data
def carregar_dados():
    # Carrega os dados de doenças cardíacas do arquivo local
    caminho_dados = os.path.join('data', 'heart_2020_cleaned.csv')
    dados = pd.read_csv(caminho_dados)

    return dados

def formatar_numero(valor):
    """Formata números grandes para melhor visualização"""
    if valor >= 1_000_000:
        return f"{valor/1_000_000:.2f}M"
    elif valor >= 1_000:
        return f"{valor/1_000:.1f}K"
    else:
        return f"{valor:,}"

st.title('📊 Análise Exploratória - Doenças Cardíacas')
st.markdown("Análise detalhada do dataset BRFSS 2020 de saúde cardiovascular")

# Carrega os dados
dados = carregar_dados()

# Criar abas
aba1, aba2, aba3, aba4, aba5, aba6 = st.tabs(['📈 Métricas Básicas', '📊 Distribuições', '📈 Análise Univariada - Dados Contínuos', '🥧 Análise Univariada - Dados Categóricos', '📊 Análise Bivariada - Inferências Dados Contínuos', '🔗 Análise Bivariada - Inferências Dados Categóricos'])

with aba1:
    st.header("📊 Métricas Básicas do Dataset")

    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)

    # Calcular métricas
    total_linhas = len(dados)
    total_colunas = len(dados.columns)
    dados_duplicados = dados.duplicated().sum()
    dados_unicos = total_linhas - dados_duplicados

    with col1:
        st.metric("📋 Total de Registros", formatar_numero(total_linhas))

    with col2:
        st.metric("📊 Total de Colunas", total_colunas)

    with col3:
        st.metric("🔄 Registros Duplicados", formatar_numero(dados_duplicados))

    with col4:
        st.metric("✨ Registros Únicos", formatar_numero(dados_unicos))

    # Percentual de duplicados
    if total_linhas > 0:
        percentual_duplicados = (dados_duplicados / total_linhas) * 100
        percentual_unicos = (dados_unicos / total_linhas) * 100

        st.info(f"""
        **Resumo da Qualidade dos Dados:**
        - **{percentual_unicos:.1f}%** dos registros são únicos
        - **{percentual_duplicados:.1f}%** dos registros são duplicados
        """)

    st.markdown("---")

    # Informações sobre as colunas
    st.subheader("📋 Informações Detalhadas das Colunas")

    # Criar dataframe com informações das colunas
    info_colunas = []

    for coluna in dados.columns:
        # Tipo de dados
        tipo_dados = str(dados[coluna].dtype)

        # Valores não nulos
        valores_nao_nulos = dados[coluna].count()

        # Valores nulos
        valores_nulos = dados[coluna].isnull().sum()

        # Percentual de nulos
        percentual_nulos = (valores_nulos / total_linhas) * 100

        # Valores únicos
        valores_unicos = dados[coluna].nunique()

        info_colunas.append({
            'Coluna': coluna,
            'Tipo': tipo_dados,
            'Não Nulos': valores_nao_nulos,
            'Nulos': valores_nulos,
            '% Nulos': f"{percentual_nulos:.1f}%",
            'Valores Únicos': valores_unicos
        })

    df_info = pd.DataFrame(info_colunas)

    # Mostrar tabela
    st.dataframe(df_info, use_container_width=True)

    st.markdown("---")

    # Resumo de valores nulos por coluna
    st.subheader("🚫 Análise de Valores Nulos")

    # Colunas com valores nulos
    colunas_com_nulos = dados.isnull().sum()
    colunas_com_nulos = colunas_com_nulos[colunas_com_nulos > 0].sort_values(ascending=False)

    if len(colunas_com_nulos) > 0:
        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown("**Colunas com valores nulos:**")

            # Criar dataframe para visualização
            df_nulos = pd.DataFrame({
                'Coluna': colunas_com_nulos.index,
                'Valores Nulos': colunas_com_nulos.values,
                '% do Total': [(x/total_linhas)*100 for x in colunas_com_nulos.values]
            })

            # Formatear percentual
            df_nulos['% do Total'] = df_nulos['% do Total'].apply(lambda x: f"{x:.1f}%")

            st.dataframe(df_nulos, use_container_width=True, hide_index=True)

        with col2:
            st.metric("📊 Colunas com Nulos", len(colunas_com_nulos))
            st.metric("📊 Colunas sem Nulos", total_colunas - len(colunas_com_nulos))

            # Maior percentual de nulos
            maior_nulo = (colunas_com_nulos.iloc[0]/total_linhas)*100
            st.metric("🔺 Maior % de Nulos", f"{maior_nulo:.1f}%")

    else:
        st.success("✅ Nenhuma coluna possui valores nulos!")

    st.markdown("---")

    # Resumo dos tipos de dados
    st.subheader("🔢 Distribuição dos Tipos de Dados")

    tipos_dados = dados.dtypes.value_counts()

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("**Contagem por tipo:**")
        for tipo, quantidade in tipos_dados.items():
            st.write(f"- **{tipo}**: {quantidade} colunas")

    with col2:
        # Criar um dataframe para melhor visualização
        df_tipos = pd.DataFrame({
            'Tipo de Dados': tipos_dados.index.astype(str),
            'Quantidade': tipos_dados.values,
            'Percentual': [(x/total_colunas)*100 for x in tipos_dados.values]
        })
        df_tipos['Percentual'] = df_tipos['Percentual'].apply(lambda x: f"{x:.1f}%")

        st.dataframe(df_tipos, hide_index=True, use_container_width=True)

with aba2:
    st.header("📊 Distribuições das Variáveis")
    st.markdown("Análise da distribuição de valores para as principais variáveis do dataset")

    # Selecionar as principais colunas do dataset de doenças cardíacas
    colunas_analise = [
        'HeartDisease', 'Sex', 'AgeCategory', 'Race', 'Diabetic',
        'Smoking', 'AlcoholDrinking', 'Stroke', 'PhysicalActivity', 'GenHealth',
        'Asthma', 'KidneyDisease', 'SkinCancer', 'DiffWalking', 'BMI',
        'SleepTime', 'PhysicalHealth', 'MentalHealth'
    ]

    # Organizar gráficos em uma grade
    for i in range(0, len(colunas_analise), 2):
        col1, col2 = st.columns(2)

        # Primeiro gráfico da linha
        with col1:
            coluna = colunas_analise[i]
            if coluna in dados.columns:
                st.subheader(f"🔍 {coluna.replace('_', ' ').title()}")

                # Calcular contagem de valores
                contagem = dados[coluna].value_counts().head(20)  # Top 20 valores
                total_valores = len(contagem)

                # Informações básicas
                valores_unicos = dados[coluna].nunique()
                valores_nulos = dados[coluna].isnull().sum()

                st.info(f"""
                **Resumo:**
                - Valores únicos: {valores_unicos:,}
                - Valores nulos: {valores_nulos:,}
                - Top {min(20, total_valores)} valores mostrados
                """)

                if len(contagem) > 0:
                    # Criar gráfico de barras
                    fig = px.bar(
                        x=contagem.index.astype(str),
                        y=contagem.values,
                        title=f'Distribuição: {coluna}',
                        labels={'x': coluna.replace('_', ' ').title(), 'y': 'Frequência'}
                    )

                    fig.update_layout(
                        showlegend=False,
                        height=400,
                        xaxis_tickangle=-45 if len(contagem) > 5 else 0
                    )

                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning(f"Nenhum valor encontrado para {coluna}")

        # Segundo gráfico da linha (se existir)
        if i + 1 < len(colunas_analise):
            with col2:
                coluna = colunas_analise[i + 1]
                if coluna in dados.columns:
                    st.subheader(f"🔍 {coluna.replace('_', ' ').title()}")

                    # Calcular contagem de valores
                    contagem = dados[coluna].value_counts().head(20)  # Top 20 valores
                    total_valores = len(contagem)

                    # Informações básicas
                    valores_unicos = dados[coluna].nunique()
                    valores_nulos = dados[coluna].isnull().sum()

                    st.info(f"""
                    **Resumo:**
                    - Valores únicos: {valores_unicos:,}
                    - Valores nulos: {valores_nulos:,}
                    - Top {min(20, total_valores)} valores mostrados
                    """)

                    if len(contagem) > 0:
                        # Criar gráfico de barras
                        fig = px.bar(
                            x=contagem.index.astype(str),
                            y=contagem.values,
                            title=f'Distribuição: {coluna}',
                            labels={'x': coluna.replace('_', ' ').title(), 'y': 'Frequência'}
                        )

                        fig.update_layout(
                            showlegend=False,
                            height=400,
                            xaxis_tickangle=-45 if len(contagem) > 5 else 0
                        )

                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.warning(f"Nenhum valor encontrado para {coluna}")

        # Adicionar separador entre linhas de gráficos
        if i + 2 < len(colunas_analise):
            st.markdown("---")

with aba3:
    st.header("📈 Análise Univariada - Dados Contínuos")
    st.markdown("Análise estatística detalhada das variáveis numéricas do dataset")

    # Identificar colunas numéricas/contínuas
    colunas_numericas = [
        'BMI',                  # Índice de Massa Corporal
        'PhysicalHealth',       # Dias de má saúde física (último mês)
        'MentalHealth',         # Dias de má saúde mental (último mês)
        'SleepTime'             # Horas de sono por dia
    ]

    # Filtrar apenas colunas que existem no dataset
    colunas_numericas = [col for col in colunas_numericas if col in dados.columns]

    # Converter colunas para numéricas (tratar possíveis valores não-numéricos)
    dados_numericos = dados[colunas_numericas].apply(pd.to_numeric, errors='coerce')

    st.info(f"""
    **📊 Variáveis Analisadas:** {len(colunas_numericas)} colunas numéricas
    - **BMI**: Valores contínuos (Índice de Massa Corporal)
    - **PhysicalHealth/MentalHealth**: Valores inteiros (0-30 dias)
    - **SleepTime**: Valores inteiros (horas de sono)
    - Análise focada em medidas de tendência central e dispersão
    """)

    # Criar análise para cada coluna
    for i, coluna in enumerate(colunas_numericas):
        if i % 2 == 0:  # Início de nova linha
            cols = st.columns(2)

        col_idx = i % 2

        with cols[col_idx]:
            st.subheader(f"🔢 {coluna.replace('_', ' ').title()}")

            # Remover valores nulos para cálculos
            serie = dados_numericos[coluna].dropna()

            if len(serie) > 0:
                # Calcular estatísticas descritivas
                stats = {
                    'Contagem': len(serie),
                    'Média': serie.mean(),
                    'Mediana': serie.median(),
                    'Desvio Padrão': serie.std(),
                    'Mínimo': serie.min(),
                    'Máximo': serie.max(),
                    'Q1 (25%)': serie.quantile(0.25),
                    'Q3 (75%)': serie.quantile(0.75),
                    'IQR': serie.quantile(0.75) - serie.quantile(0.25)
                }

                # Exibir métricas principais
                col_stat1, col_stat2 = st.columns(2)

                with col_stat1:
                    st.metric("Média", f"{stats['Média']:.2f}")
                    st.metric("Mediana", f"{stats['Mediana']:.2f}")
                    st.metric("Desvio Padrão", f"{stats['Desvio Padrão']:.2f}")

                with col_stat2:
                    st.metric("Mínimo", f"{stats['Mínimo']:.0f}")
                    st.metric("Máximo", f"{stats['Máximo']:.0f}")
                    st.metric("IQR", f"{stats['IQR']:.2f}")

                # Criar visualizações
                fig_hist = px.histogram(
                    x=serie,
                    nbins=30,
                    title=f'Histograma: {coluna}',
                    labels={'x': coluna.replace('_', ' ').title(), 'y': 'Frequência'}
                )
                fig_hist.update_layout(showlegend=False, height=300)

                fig_box = px.box(
                    y=serie,
                    title=f'Boxplot: {coluna}',
                    labels={'y': coluna.replace('_', ' ').title()}
                )
                fig_box.update_layout(showlegend=False, height=300)

                # Exibir gráficos
                st.plotly_chart(fig_hist, use_container_width=True)
                st.plotly_chart(fig_box, use_container_width=True)

                # Tabela de estatísticas detalhadas
                with st.expander(f"📋 Estatísticas Detalhadas - {coluna}"):
                    stats_df = pd.DataFrame({
                        'Estatística': list(stats.keys()),
                        'Valor': [f"{v:.2f}" if isinstance(v, (int, float)) and not pd.isna(v) else str(v)
                                 for v in stats.values()]
                    })
                    st.dataframe(stats_df, hide_index=True, use_container_width=True)

                # Análise de outliers
                Q1 = stats['Q1 (25%)']
                Q3 = stats['Q3 (75%)']
                IQR = stats['IQR']
                outlier_lower = Q1 - 1.5 * IQR
                outlier_upper = Q3 + 1.5 * IQR
                outliers = serie[(serie < outlier_lower) | (serie > outlier_upper)]

                if len(outliers) > 0:
                    outlier_pct = (len(outliers) / len(serie)) * 100
                    st.warning(f"⚠️ **Outliers detectados:** {len(outliers)} ({outlier_pct:.1f}% dos dados)")
                else:
                    st.success("✅ Nenhum outlier detectado")

            else:
                st.error(f"❌ Não há dados válidos para análise da coluna {coluna}")

        # Adicionar separador a cada duas colunas
        if (i + 1) % 2 == 0 and i + 1 < len(colunas_numericas):
            st.markdown("---")

    # Resumo geral das variáveis numéricas
    st.markdown("---")
    st.subheader("📊 Resumo Estatístico Geral")

    # Criar tabela resumo
    resumo_stats = dados_numericos.describe().round(2)
    resumo_stats = resumo_stats.transpose()

    st.dataframe(resumo_stats, use_container_width=True)

with aba4:
    st.header("🥧 Análise Univariada - Dados Categóricos")
    st.markdown("Análise das distribuições de variáveis categóricas usando gráficos de pizza")

    # Identificar colunas categóricas principais
    colunas_categoricas = [
        'HeartDisease',           # Presença de doença cardíaca
        'Sex',                    # Sexo
        'AgeCategory',            # Faixa etária
        'Race',                   # Raça/Etnia
        'Diabetic',               # Status diabético
        'Smoking',                # Tabagismo
        'AlcoholDrinking',        # Consumo de álcool
        'Stroke',                 # AVC
        'PhysicalActivity',       # Atividade física
        'GenHealth',              # Saúde geral
        'Asthma',                 # Asma
        'KidneyDisease',          # Doença renal
        'SkinCancer',             # Câncer de pele
        'DiffWalking'             # Dificuldade para andar
    ]

    # Filtrar apenas colunas que existem no dataset
    colunas_categoricas = [col for col in colunas_categoricas if col in dados.columns]

    st.info(f"""
    **🥧 Variáveis Analisadas:** {len(colunas_categoricas)} colunas categóricas
    - Análise focada em distribuições de frequência
    - Gráficos de pizza para visualização das proporções
    - Estatísticas de diversidade e concentração
    """)

    # Criar análise para cada coluna categórica
    for i, coluna in enumerate(colunas_categoricas):
        if i % 2 == 0:  # Início de nova linha
            cols = st.columns(2)

        col_idx = i % 2

        with cols[col_idx]:
            st.subheader(f"🏷️ {coluna.replace('_', ' ').title()}")

            # Calcular contagem de valores (remover NaN)
            serie = dados[coluna].dropna()

            if len(serie) > 0:
                contagem = serie.value_counts()
                total_valores = len(serie)
                valores_unicos = len(contagem)
                valores_nulos = dados[coluna].isnull().sum()

                # Métricas principais
                col_stat1, col_stat2 = st.columns(2)

                with col_stat1:
                    st.metric("Total de Registros", f"{total_valores:,}")
                    st.metric("Categorias Únicas", valores_unicos)

                with col_stat2:
                    st.metric("Valores Nulos", f"{valores_nulos:,}")
                    if total_valores > 0:
                        pct_nulos = (valores_nulos / (total_valores + valores_nulos)) * 100
                        st.metric("% Nulos", f"{pct_nulos:.1f}%")

                # Preparar dados para o gráfico de pizza
                # Limitar a 10 categorias principais para melhor visualização
                if len(contagem) > 10:
                    top_10 = contagem.head(10)
                    outros = contagem.iloc[10:].sum()
                    if outros > 0:
                        # Adicionar categoria "Outros"
                        pizza_data = top_10.copy()
                        pizza_data['Outros'] = outros
                    else:
                        pizza_data = top_10
                else:
                    pizza_data = contagem

                # Criar gráfico de pizza
                fig_pie = px.pie(
                    values=pizza_data.values,
                    names=pizza_data.index,
                    title=f'Distribuição: {coluna.replace("_", " ").title()}'
                )

                fig_pie.update_traces(
                    textposition='inside',
                    textinfo='percent+label',
                    hovertemplate='<b>%{label}</b><br>' +
                                  'Quantidade: %{value}<br>' +
                                  'Percentual: %{percent}<br>' +
                                  '<extra></extra>'
                )

                fig_pie.update_layout(
                    height=400,
                    showlegend=True,
                    legend=dict(
                        orientation="v",
                        yanchor="middle",
                        y=0.5,
                        xanchor="left",
                        x=1.05
                    )
                )

                st.plotly_chart(fig_pie, use_container_width=True)

                # Tabela de frequências detalhada
                with st.expander(f"📊 Tabela de Frequências - {coluna}"):
                    freq_df = pd.DataFrame({
                        'Categoria': contagem.index,
                        'Frequência': contagem.values,
                        'Percentual': [(v/total_valores)*100 for v in contagem.values],
                        'Freq. Acumulada': contagem.cumsum().values,
                        '% Acumulado': [(v/total_valores)*100 for v in contagem.cumsum().values]
                    })

                    # Formatear percentuais
                    freq_df['Percentual'] = freq_df['Percentual'].apply(lambda x: f"{x:.2f}%")
                    freq_df['% Acumulado'] = freq_df['% Acumulado'].apply(lambda x: f"{x:.2f}%")

                    st.dataframe(freq_df, hide_index=True, use_container_width=True)

                # Análise de concentração
                # Calcular índice de concentração (categoria mais frequente)
                categoria_dominante = contagem.index[0]
                freq_dominante = contagem.iloc[0]
                pct_dominante = (freq_dominante / total_valores) * 100

                # Calcular diversidade (entropia normalizada)
                proporcoes = contagem / total_valores
                entropia = -sum(p * np.log2(p) for p in proporcoes if p > 0)
                entropia_max = np.log2(len(contagem))
                diversidade = entropia / entropia_max if entropia_max > 0 else 0

                # Métricas de concentração
                col_conc1, col_conc2 = st.columns(2)

                with col_conc1:
                    st.info(f"""
                    **Categoria Dominante:**
                    - **{categoria_dominante}**
                    - {freq_dominante:,} ocorrências ({pct_dominante:.1f}%)
                    """)

                with col_conc2:
                    if diversidade >= 0.8:
                        diversidade_status = "Alta 📈"
                        diversidade_color = "normal"
                    elif diversidade >= 0.5:
                        diversidade_status = "Média 📊"
                        diversidade_color = "normal"
                    else:
                        diversidade_status = "Baixa 📉"
                        diversidade_color = "normal"

                    st.info(f"""
                    **Índice de Diversidade:**
                    - **{diversidade:.3f}** ({diversidade_status})
                    - Entropia normalizada (0-1)
                    """)

            else:
                st.error(f"❌ Não há dados válidos para análise da coluna {coluna}")

        # Adicionar separador a cada duas colunas
        if (i + 1) % 2 == 0 and i + 1 < len(colunas_categoricas):
            st.markdown("---")

    # Resumo geral das variáveis categóricas
    st.markdown("---")
    st.subheader("📋 Resumo das Variáveis Categóricas")

    # Criar tabela resumo
    resumo_categoricas = []
    for coluna in colunas_categoricas:
        serie = dados[coluna].dropna()
        if len(serie) > 0:
            contagem = serie.value_counts()
            resumo_categoricas.append({
                'Variável': coluna.replace('_', ' ').title(),
                'Total Registros': len(serie),
                'Categorias Únicas': len(contagem),
                'Valores Nulos': dados[coluna].isnull().sum(),
                'Categoria Mais Frequente': contagem.index[0],
                'Freq. Máxima': contagem.iloc[0],
                '% Máximo': f"{(contagem.iloc[0]/len(serie))*100:.1f}%"
            })

    if resumo_categoricas:
        df_resumo_cat = pd.DataFrame(resumo_categoricas)
        st.dataframe(df_resumo_cat, hide_index=True, use_container_width=True)

with aba5:
    st.header("📊 Análise Bivariada - Inferências Dados Contínuos")
    st.markdown("Análise das relações entre variáveis contínuas e presença de doença cardíaca")

    # Identificar colunas numéricas/contínuas (mesmas da aba 3)
    colunas_numericas = [
        'BMI',                  # Índice de Massa Corporal
        'PhysicalHealth',       # Dias de má saúde física (último mês)
        'MentalHealth',         # Dias de má saúde mental (último mês)
        'SleepTime'             # Horas de sono por dia
    ]

    # Filtrar apenas colunas que existem no dataset
    colunas_numericas = [col for col in colunas_numericas if col in dados.columns]

    # Verificar se a coluna de doença cardíaca existe
    if 'HeartDisease' not in dados.columns:
        st.error("❌ Coluna 'HeartDisease' não encontrada no dataset")
    else:
        # Converter colunas para numéricas
        dados_numericos = dados[colunas_numericas].apply(pd.to_numeric, errors='coerce')

        # Preparar dados de doença cardíaca
        dados_heart_disease = dados['HeartDisease'].copy()

        # Mapear valores para categorias mais claras
        mapeamento_heart_disease = {
            'No': 'Sem Doença Cardíaca',
            'Yes': 'Com Doença Cardíaca'
        }
        dados_heart_disease = dados_heart_disease.map(mapeamento_heart_disease).fillna('Não informado')

        st.info(f"""
        **🎯 Análise de Inferências Bivariadas**
        - **Variáveis Numéricas:** {len(colunas_numericas)} colunas analisadas
        - **Variável Alvo:** Doença Cardíaca (Sim/Não)
        - **Objetivo:** Identificar diferenças nas distribuições entre grupos
        """)

        # Análise para cada variável numérica
        for i, coluna in enumerate(colunas_numericas):
            st.markdown("---")
            st.subheader(f"🔬 {coluna.replace('_', ' ').title()} vs Doença Cardíaca")

            # Remover valores nulos
            serie_numerica = dados_numericos[coluna].dropna()
            mascara_valida = dados_numericos[coluna].notna()
            heart_disease_valida = dados_heart_disease[mascara_valida]

            if len(serie_numerica) > 0:
                # Criar duas colunas para os gráficos lado a lado
                col1, col2 = st.columns(2)

                with col1:
                    st.markdown(f"**📊 Distribuição Geral - {coluna.replace('_', ' ').title()}**")

                    # Gráfico de distribuição geral (histograma)
                    fig_hist = px.histogram(
                        x=serie_numerica,
                        nbins=30,
                        title=f'Distribuição: {coluna.replace("_", " ").title()}',
                        labels={'x': coluna.replace('_', ' ').title(), 'y': 'Frequência'}
                    )
                    fig_hist.update_layout(showlegend=False, height=400)
                    st.plotly_chart(fig_hist, use_container_width=True)

                    # Estatísticas descritivas gerais
                    stats_geral = {
                        'Média': serie_numerica.mean(),
                        'Mediana': serie_numerica.median(),
                        'Desvio Padrão': serie_numerica.std(),
                        'Mínimo': serie_numerica.min(),
                        'Máximo': serie_numerica.max()
                    }

                    st.markdown("**📈 Estatísticas Gerais:**")
                    for stat, value in stats_geral.items():
                        st.write(f"- **{stat}:** {value:.2f}")

                with col2:
                    st.markdown(f"**🔍 Comparação por Presença de Doença Cardíaca**")

                    # Preparar dados para comparação
                    df_comparacao = pd.DataFrame({
                        coluna: serie_numerica,
                        'HeartDisease': heart_disease_valida
                    })

                    # Gráfico boxplot comparativo
                    fig_box = px.box(
                        df_comparacao,
                        x='HeartDisease',
                        y=coluna,
                        title=f'{coluna.replace("_", " ").title()} por Presença de Doença Cardíaca',
                        labels={'HeartDisease': 'Doença Cardíaca', coluna: coluna.replace('_', ' ').title()}
                    )
                    fig_box.update_layout(height=400)
                    st.plotly_chart(fig_box, use_container_width=True)

                    # Estatísticas por grupo
                    stats_por_grupo = df_comparacao.groupby('HeartDisease')[coluna].agg([
                        'count', 'mean', 'median', 'std', 'min', 'max'
                    ]).round(2)

                    st.markdown("**📊 Estatísticas por Grupo:**")
                    st.dataframe(stats_por_grupo, use_container_width=True)

                # Terceira seção: Histogramas sobrepostos
                st.markdown(f"**📈 Distribuições Sobrepostas por Presença de Doença Cardíaca**")

                # Criar histograma com sobreposição para melhor comparação
                fig_overlay = go.Figure()

                # Adicionar histograma para cada categoria de doença cardíaca
                cores = ['blue', 'red', 'green', 'orange']
                for idx, status in enumerate(df_comparacao['HeartDisease'].unique()):
                    dados_grupo = df_comparacao[df_comparacao['HeartDisease'] == status][coluna]
                    if len(dados_grupo) > 0:
                        fig_overlay.add_trace(go.Histogram(
                            x=dados_grupo,
                            name=status,
                            opacity=0.7,
                            nbinsx=25,
                            marker_color=cores[idx % len(cores)]
                        ))

                fig_overlay.update_layout(
                    title=f'Distribuições Comparativas: {coluna.replace("_", " ").title()}',
                    xaxis_title=coluna.replace('_', ' ').title(),
                    yaxis_title='Frequência',
                    barmode='overlay',
                    height=400
                )

                st.plotly_chart(fig_overlay, use_container_width=True)

                # Análise estatística inferencial
                st.markdown(f"**🧮 Análise Estatística Inferencial**")

                # Separar dados por grupo para comparações
                grupos = {}
                for status in df_comparacao['HeartDisease'].unique():
                    grupos[status] = df_comparacao[df_comparacao['HeartDisease'] == status][coluna].dropna()

                # Análise de variância entre grupos (se há mais de um grupo)
                if len(grupos) > 1:
                    col_stat1, col_stat2, col_stat3 = st.columns(3)

                    with col_stat1:
                        # Média de cada grupo
                        st.markdown("**📊 Médias por Grupo:**")
                        for status, dados_grupo in grupos.items():
                            if len(dados_grupo) > 0:
                                st.write(f"- **{status}:** {dados_grupo.mean():.2f}")

                    with col_stat2:
                        # Desvio padrão de cada grupo
                        st.markdown("**📈 Desvio Padrão:**")
                        for status, dados_grupo in grupos.items():
                            if len(dados_grupo) > 0:
                                st.write(f"- **{status}:** {dados_grupo.std():.2f}")

                    with col_stat3:
                        # Tamanho da amostra
                        st.markdown("**👥 Tamanho Amostral:**")
                        for status, dados_grupo in grupos.items():
                            st.write(f"- **{status}:** {len(dados_grupo):,}")

                # Teste ANOVA (se aplicável)
                if len(grupos) >= 2:
                    try:
                        # Importar scipy apenas quando necessário
                        from scipy import stats

                        grupos_valores = [dados for dados in grupos.values() if len(dados) > 1]
                        if len(grupos_valores) >= 2:
                            f_stat, p_value = stats.f_oneway(*grupos_valores)

                            st.markdown("**🔬 Teste ANOVA (Análise de Variância)**")

                            col_anova1, col_anova2 = st.columns(2)
                            with col_anova1:
                                st.metric("Estatística F", f"{f_stat:.4f}")
                            with col_anova2:
                                st.metric("P-valor", f"{p_value:.6f}")

                            # Interpretação do p-valor
                            alpha = 0.05
                            if p_value < alpha:
                                st.success(f"✅ **Resultado Significativo** (p < {alpha}): Há diferenças estatisticamente significativas entre os grupos")
                            else:
                                st.info(f"ℹ️ **Resultado Não Significativo** (p ≥ {alpha}): Não há evidências de diferenças significativas entre os grupos")

                    except ImportError:
                        st.warning("⚠️ **Biblioteca scipy não disponível.** Instale com: `pip install scipy` para habilitar testes estatísticos")
                    except Exception as e:
                        st.warning("⚠️ Não foi possível realizar o teste ANOVA devido a limitações dos dados")

                # Insights e interpretações
                st.markdown(f"**💡 Insights Principais:**")

                # Calcular diferenças entre médias (se há grupos suficientes)
                if 'Sem Doença Cardíaca' in grupos and 'Com Doença Cardíaca' in grupos:
                    if len(grupos['Sem Doença Cardíaca']) > 0 and len(grupos['Com Doença Cardíaca']) > 0:
                        media_sem = grupos['Sem Doença Cardíaca'].mean()
                        media_com = grupos['Com Doença Cardíaca'].mean()
                        diferenca = abs(media_com - media_sem)
                        percentual_diff = (diferenca / media_sem) * 100 if media_sem != 0 else 0

                        if media_com > media_sem:
                            direcao = "maior"
                        else:
                            direcao = "menor"

                        st.write(f"- Pessoas com doença cardíaca têm **{direcao}** {coluna.replace('_', ' ')} em média")
                        st.write(f"- Diferença absoluta: **{diferenca:.2f}** unidades ({percentual_diff:.1f}%)")

                # Análise de outliers por grupo
                outliers_info = []
                for status, dados_grupo in grupos.items():
                    if len(dados_grupo) > 0:
                        Q1 = dados_grupo.quantile(0.25)
                        Q3 = dados_grupo.quantile(0.75)
                        IQR = Q3 - Q1
                        outliers = dados_grupo[(dados_grupo < Q1 - 1.5*IQR) | (dados_grupo > Q3 + 1.5*IQR)]
                        outliers_info.append(f"- **{status}:** {len(outliers)} outliers ({(len(outliers)/len(dados_grupo)*100):.1f}%)")

                if outliers_info:
                    st.markdown("**🔍 Outliers por Grupo:**")
                    for info in outliers_info:
                        st.write(info)

            else:
                st.error(f"❌ Não há dados válidos para análise da coluna {coluna}")

        # Resumo final da análise bivariada
        st.markdown("---")
        st.subheader("📋 Resumo da Análise Bivariada")

        st.markdown("""
        **🎯 Metodologia Aplicada:**

        1. **Análise Descritiva**: Comparação de estatísticas descritivas entre grupos
        2. **Visualizações Comparativas**: Boxplots e histogramas sobrepostos
        3. **Testes Inferenciais**: ANOVA para detectar diferenças significativas
        4. **Análise de Outliers**: Identificação de valores atípicos por grupo

        **📊 Interpretação dos Resultados:**
        - **P-valor < 0.05**: Diferença estatisticamente significativa entre grupos
        - **P-valor ≥ 0.05**: Não há evidência de diferença significativa
        - **Boxplots**: Mostram mediana, quartis e outliers por grupo
        - **Histogramas Sobrepostos**: Permitem comparar as distribuições completas
        """)

        # Adicionar informações sobre limitações
        st.info("""
        **⚠️ Limitações e Considerações:**
        - Esta análise assume independência entre observações
        - Testes paramétricos requerem normalidade dos dados
        - Resultados devem ser interpretados considerando o contexto clínico
        - Correlação não implica causalidade
        """)

with aba6:
    st.header("🔗 Análise Bivariada - Inferências Dados Categóricos")
    st.markdown("Análise das relações entre variáveis categóricas e presença de doença cardíaca")

    # Identificar colunas categóricas (exceto HeartDisease que é nossa variável alvo)
    colunas_categoricas = [
        'Sex',                    # Sexo
        'AgeCategory',            # Faixa etária
        'Race',                   # Raça/Etnia
        'Diabetic',               # Status diabético
        'Smoking',                # Tabagismo
        'AlcoholDrinking',        # Consumo de álcool
        'Stroke',                 # AVC
        'PhysicalActivity',       # Atividade física
        'GenHealth',              # Saúde geral
        'Asthma',                 # Asma
        'KidneyDisease',          # Doença renal
        'SkinCancer',             # Câncer de pele
        'DiffWalking'             # Dificuldade para andar
    ]

    # Filtrar apenas colunas que existem no dataset
    colunas_categoricas = [col for col in colunas_categoricas if col in dados.columns]

    # Verificar se a coluna de doença cardíaca existe
    if 'HeartDisease' not in dados.columns:
        st.error("❌ Coluna 'HeartDisease' não encontrada no dataset")
    else:
        st.info(f"""
        **🎯 Análise de Associações Categóricas**
        - **Variáveis Categóricas:** {len(colunas_categoricas)} colunas analisadas
        - **Variável Alvo:** Doença Cardíaca (Sim/Não)
        - **Objetivo:** Identificar associações significativas entre variáveis categóricas
        - **Testes:** Qui-quadrado, Cramér's V, Tabelas de Contingência
        """)

        # Análise para cada variável categórica
        for i, coluna in enumerate(colunas_categoricas):
            st.markdown(f"### 📊 {coluna.replace('_', ' ').title()}")

            # Remover valores nulos
            dados_limpos = dados[[coluna, 'HeartDisease']].dropna()

            if len(dados_limpos) > 0:
                # Criar tabela de contingência
                tabela_contingencia = pd.crosstab(dados_limpos[coluna], dados_limpos['HeartDisease'])

                # Layout com 2 colunas
                col1, col2 = st.columns([1, 1])

                with col1:
                    st.markdown("**📋 Tabela de Contingência (Frequências Absolutas)**")
                    st.dataframe(tabela_contingencia, use_container_width=True)

                    # Tabela com percentuais
                    tabela_percentual = pd.crosstab(dados_limpos[coluna], dados_limpos['HeartDisease'], normalize='index') * 100
                    st.markdown("**📊 Distribuição Percentual por Linha (%)**")
                    st.dataframe(tabela_percentual.round(1), use_container_width=True)

                with col2:
                    # Gráfico de barras empilhadas
                    fig_stacked = px.bar(
                        x=tabela_contingencia.index,
                        y=[tabela_contingencia['No'], tabela_contingencia['Yes']],
                        title=f'Distribuição de Doença Cardíaca por {coluna}',
                        labels={'x': coluna.replace('_', ' ').title(), 'y': 'Frequência'},
                        color_discrete_sequence=['lightblue', 'red']
                    )
                    fig_stacked.update_layout(
                        height=400,
                        showlegend=True,
                        legend=dict(title="Doença Cardíaca")
                    )
                    # Renomear as legendas
                    fig_stacked.data[0].name = 'Sem Doença'
                    fig_stacked.data[1].name = 'Com Doença'
                    st.plotly_chart(fig_stacked, use_container_width=True)

                # Teste Qui-quadrado
                try:
                    from scipy.stats import chi2_contingency

                    chi2, p_valor, dof, expected = chi2_contingency(tabela_contingencia)

                    # Cramér's V (medida de associação)
                    n = tabela_contingencia.sum().sum()
                    cramers_v = np.sqrt(chi2 / (n * (min(tabela_contingencia.shape) - 1)))

                    # Layout com métricas
                    col1, col2, col3, col4 = st.columns(4)

                    with col1:
                        st.metric("🔢 Qui-quadrado", f"{chi2:.3f}")

                    with col2:
                        st.metric("📊 P-valor", f"{p_valor:.6f}")

                    with col3:
                        if p_valor < 0.05:
                            st.metric("✅ Significativo", "Sim", delta="p < 0.05")
                        else:
                            st.metric("❌ Significativo", "Não", delta="p ≥ 0.05")

                    with col4:
                        st.metric("🎯 Cramér's V", f"{cramers_v:.3f}")

                    # Interpretação dos resultados
                    if p_valor < 0.05:
                        significancia = "**estatisticamente significativa**"
                        cor_alert = "success"
                    else:
                        significancia = "**não é estatisticamente significativa**"
                        cor_alert = "warning"

                    # Interpretar Cramér's V
                    if cramers_v < 0.1:
                        forca_associacao = "muito fraca"
                    elif cramers_v < 0.3:
                        forca_associacao = "fraca"
                    elif cramers_v < 0.5:
                        forca_associacao = "moderada"
                    else:
                        forca_associacao = "forte"

                    if cor_alert == "success":
                        st.success(f"""
                        **📈 Interpretação:**
                        - A associação entre {coluna} e Doença Cardíaca é {significancia}
                        - Força da associação: **{forca_associacao}** (Cramér's V = {cramers_v:.3f})
                        - Há evidência de que {coluna} está relacionada com a presença de doença cardíaca
                        """)
                    else:
                        st.warning(f"""
                        **📈 Interpretação:**
                        - A associação entre {coluna} e Doença Cardíaca {significancia}
                        - Força da associação: **{forca_associacao}** (Cramér's V = {cramers_v:.3f})
                        - Não há evidência suficiente de associação entre {coluna} e doença cardíaca
                        """)

                    # Gráfico de calor dos resíduos padronizados
                    residuos = (tabela_contingencia - expected) / np.sqrt(expected)

                    fig_heatmap = px.imshow(
                        residuos.T,
                        x=residuos.index,
                        y=residuos.columns,
                        color_continuous_scale='RdBu_r',
                        title=f'Resíduos Padronizados - {coluna}',
                        labels={'x': coluna.replace('_', ' ').title(), 'y': 'Doença Cardíaca', 'color': 'Resíduo'}
                    )
                    fig_heatmap.update_layout(height=300)
                    st.plotly_chart(fig_heatmap, use_container_width=True)

                    st.markdown("""
                    **💡 Como interpretar os resíduos:**
                    - **Azul escuro (> 2)**: Frequência muito maior que esperada
                    - **Azul claro (1-2)**: Frequência maior que esperada
                    - **Branco (±1)**: Frequência próxima ao esperado
                    - **Vermelho claro (-1 a -2)**: Frequência menor que esperada
                    - **Vermelho escuro (< -2)**: Frequência muito menor que esperada
                    """)

                except ImportError:
                    st.error("❌ scipy não está disponível para realizar testes estatísticos")
                except Exception as e:
                    st.error(f"❌ Erro ao realizar teste qui-quadrado: {str(e)}")

            else:
                st.warning(f"⚠️ Não há dados suficientes para analisar {coluna}")

            # Separador entre variáveis
            if i < len(colunas_categoricas) - 1:
                st.markdown("---")

        # Resumo final
        st.markdown("---")
        st.header("📋 Resumo da Análise Bivariada Categórica")

        # Criar tabela resumo dos p-valores
        resumo_testes = []

        for coluna in colunas_categoricas:
            dados_limpos = dados[[coluna, 'HeartDisease']].dropna()

            if len(dados_limpos) > 0:
                try:
                    from scipy.stats import chi2_contingency
                    tabela_contingencia = pd.crosstab(dados_limpos[coluna], dados_limpos['HeartDisease'])
                    chi2, p_valor, dof, expected = chi2_contingency(tabela_contingencia)

                    n = tabela_contingencia.sum().sum()
                    cramers_v = np.sqrt(chi2 / (n * (min(tabela_contingencia.shape) - 1)))

                    resumo_testes.append({
                        'Variável': coluna,
                        'Qui-quadrado': round(chi2, 3),
                        'P-valor': f"{p_valor:.6f}",
                        "Cramér's V": round(cramers_v, 3),
                        'Significativo': '✅ Sim' if p_valor < 0.05 else '❌ Não'
                    })
                except:
                    resumo_testes.append({
                        'Variável': coluna,
                        'Qui-quadrado': 'Erro',
                        'P-valor': 'Erro',
                        "Cramér's V": 'Erro',
                        'Significativo': '❌ Erro'
                    })

        if resumo_testes:
            df_resumo = pd.DataFrame(resumo_testes)
            st.dataframe(df_resumo, use_container_width=True, hide_index=True)

            # Contar variáveis significativas
            significativas = len([t for t in resumo_testes if '✅' in t['Significativo']])
            total = len(resumo_testes)

            st.info(f"""
            **📊 Resumo dos Resultados:**
            - **{significativas} de {total}** variáveis categóricas mostraram associação significativa com Doença Cardíaca
            - **{total - significativas}** variáveis não mostraram associação estatisticamente significativa
            - Use os valores de Cramér's V para avaliar a força das associações significativas
            """)

        # Informações metodológicas
        st.markdown("---")
        st.markdown("""
        **📚 Metodologia e Interpretação:**

        **🔬 Teste Qui-quadrado de Pearson:**
        - Testa se há associação entre duas variáveis categóricas
        - H0: As variáveis são independentes
        - H1: As variáveis são dependentes (há associação)
        - P-valor < 0.05 indica associação significativa

        **📏 Cramér's V:**
        - Medida de associação entre variáveis categóricas (0 a 1)
        - 0.0-0.1: Associação muito fraca
        - 0.1-0.3: Associação fraca
        - 0.3-0.5: Associação moderada
        - 0.5-1.0: Associação forte

        **🎨 Resíduos Padronizados:**
        - Mostram quais combinações de categorias são mais/menos frequentes que o esperado
        - Valores > |2| indicam desvios importantes do modelo de independência
        """)

        # Limitações
        st.info("""
        **⚠️ Limitações e Considerações:**
        - O teste qui-quadrado assume que menos de 20% das células têm frequência esperada < 5
        - Amostras grandes podem gerar significância estatística sem relevância prática
        - Associação não implica causalidade
        - Considere o contexto clínico na interpretação dos resultados
        """)
