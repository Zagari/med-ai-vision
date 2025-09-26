import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os
from scipy import stats

st.set_page_config(layout='wide')

@st.cache_data
def carregar_dados():
    # Carrega os dados de doenças cardíacas do arquivo local
    caminho_dados = os.path.join('data', 'heart_2020_cleaned.csv')
    dados = pd.read_csv(caminho_dados)
    return dados

def detectar_outliers_iqr(data, column):
    """Detecta outliers usando o método IQR (Interquartile Range)"""
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = data[(data[column] < lower_bound) | (data[column] > upper_bound)]
    outliers_indices = outliers.index.tolist()

    return outliers_indices, lower_bound, upper_bound, Q1, Q3, IQR

def detectar_outliers_zscore(data, column, threshold=3):
    """Detecta outliers usando Z-score"""
    z_scores = np.abs(stats.zscore(data[column]))
    outliers_indices = data[z_scores > threshold].index.tolist()
    return outliers_indices

def detectar_outliers_categoricos(data, column, threshold_percentual=1.0):
    """Detecta categorias muito raras (possíveis outliers categóricos)"""
    contagem = data[column].value_counts()
    percentual = (contagem / len(data)) * 100

    # Categorias com menos de threshold_percentual% são consideradas outliers
    categorias_raras = percentual[percentual < threshold_percentual].index.tolist()

    if categorias_raras:
        outliers_indices = data[data[column].isin(categorias_raras)].index.tolist()
        return outliers_indices, categorias_raras, percentual
    else:
        return [], [], percentual

st.title('⚙️ Pré-Processamento - Doenças Cardíacas')
st.markdown("Preparação e limpeza dos dados para análise e modelagem")

# Carrega os dados
dados = carregar_dados()

# Criar abas
aba1, aba2, aba3, aba4 = st.tabs(['🔍 Outliers', '🧹 Limpeza de Dados', '🔢 One-Hot Encoding', '📏 Normalização'])

with aba1:
    st.header("🔍 Análise de Outliers")
    st.markdown("Identificação e análise de valores atípicos nas variáveis do dataset")

    # Separar variáveis contínuas e categóricas
    variaveis_continuas = ['BMI', 'PhysicalHealth', 'MentalHealth', 'SleepTime']
    variaveis_categoricas = [
        'HeartDisease', 'Sex', 'AgeCategory', 'Race', 'Diabetic',
        'Smoking', 'AlcoholDrinking', 'Stroke', 'PhysicalActivity',
        'GenHealth', 'Asthma', 'KidneyDisease', 'SkinCancer', 'DiffWalking'
    ]

    # Filtrar apenas colunas que existem no dataset
    variaveis_continuas = [col for col in variaveis_continuas if col in dados.columns]
    variaveis_categoricas = [col for col in variaveis_categoricas if col in dados.columns]

    st.info(f"""
    **📊 Variáveis Analisadas:**
    - **{len(variaveis_continuas)}** variáveis contínuas: {', '.join(variaveis_continuas)}
    - **{len(variaveis_categoricas)}** variáveis categóricas: {', '.join(variaveis_categoricas)}
    - **Métodos:** IQR, Z-score (contínuas) | Frequência relativa (categóricas)
    """)

    # ========== ANÁLISE DE OUTLIERS EM VARIÁVEIS CONTÍNUAS ==========
    st.markdown("---")
    st.subheader("📈 Outliers em Variáveis Contínuas")
    st.markdown("Análise usando métodos IQR (Interquartile Range) e Z-score")

    # Resumo geral de outliers contínuas
    resumo_outliers_continuas = []

    for coluna in variaveis_continuas:
        if coluna in dados.columns:
            # Remover valores nulos para análise
            dados_limpos = dados[coluna].dropna()

            if len(dados_limpos) > 0:
                # Método IQR
                outliers_iqr, lower_bound, upper_bound, q1, q3, iqr = detectar_outliers_iqr(dados, coluna)

                # Método Z-score
                outliers_zscore = detectar_outliers_zscore(dados, coluna, threshold=3)

                resumo_outliers_continuas.append({
                    'Variável': coluna,
                    'Total de Valores': len(dados_limpos),
                    'Outliers IQR': len(outliers_iqr),
                    '% Outliers IQR': f"{(len(outliers_iqr)/len(dados_limpos))*100:.2f}%",
                    'Outliers Z-score': len(outliers_zscore),
                    '% Outliers Z-score': f"{(len(outliers_zscore)/len(dados_limpos))*100:.2f}%",
                    'Limite Inferior': f"{lower_bound:.2f}",
                    'Limite Superior': f"{upper_bound:.2f}"
                })

    if resumo_outliers_continuas:
        st.markdown("**📋 Resumo de Outliers - Variáveis Contínuas**")
        df_resumo_continuas = pd.DataFrame(resumo_outliers_continuas)
        st.dataframe(df_resumo_continuas, use_container_width=True, hide_index=True)

    # Análise detalhada por variável contínua
    st.markdown("---")
    st.subheader("📊 Análise Detalhada - Variáveis Contínuas")

    for i, coluna in enumerate(variaveis_continuas):
        if coluna in dados.columns:
            st.markdown(f"### 🔍 {coluna.replace('_', ' ').title()}")

            # Remover valores nulos
            dados_limpos = dados[coluna].dropna()

            if len(dados_limpos) > 0:
                # Detectar outliers
                outliers_iqr, lower_bound, upper_bound, q1, q3, iqr = detectar_outliers_iqr(dados, coluna)
                outliers_zscore = detectar_outliers_zscore(dados, coluna, threshold=3)

                # Layout com 2 colunas
                col1, col2 = st.columns([1, 1])

                with col1:
                    # Estatísticas descritivas
                    st.markdown("**📊 Estatísticas Descritivas**")
                    stats_desc = dados_limpos.describe()

                    # Formatação das estatísticas
                    stats_formatadas = {
                        'Contagem': f"{stats_desc['count']:.0f}",
                        'Média': f"{stats_desc['mean']:.2f}",
                        'Desvio Padrão': f"{stats_desc['std']:.2f}",
                        'Mínimo': f"{stats_desc['min']:.2f}",
                        'Q1 (25%)': f"{stats_desc['25%']:.2f}",
                        'Mediana (50%)': f"{stats_desc['50%']:.2f}",
                        'Q3 (75%)': f"{stats_desc['75%']:.2f}",
                        'Máximo': f"{stats_desc['max']:.2f}"
                    }

                    for stat, valor in stats_formatadas.items():
                        st.write(f"- **{stat}:** {valor}")

                    # Informações sobre outliers
                    st.markdown("**🎯 Detecção de Outliers**")
                    st.write(f"- **Método IQR:** {len(outliers_iqr)} outliers ({(len(outliers_iqr)/len(dados_limpos))*100:.2f}%)")
                    st.write(f"- **Método Z-score:** {len(outliers_zscore)} outliers ({(len(outliers_zscore)/len(dados_limpos))*100:.2f}%)")
                    st.write(f"- **Limite Inferior (IQR):** {lower_bound:.2f}")
                    st.write(f"- **Limite Superior (IQR):** {upper_bound:.2f}")

                with col2:
                    # Boxplot
                    fig_box = px.box(
                        y=dados_limpos,
                        title=f'Boxplot - {coluna.replace("_", " ").title()}',
                        labels={'y': coluna.replace('_', ' ').title()}
                    )
                    fig_box.update_layout(height=400, showlegend=False)
                    st.plotly_chart(fig_box, use_container_width=True)

                # Histograma com marcação de outliers
                fig_hist = go.Figure()

                # Histograma principal
                fig_hist.add_trace(go.Histogram(
                    x=dados_limpos,
                    name='Distribuição Normal',
                    opacity=0.7,
                    nbinsx=30
                ))

                # Marcar outliers IQR se existirem
                if outliers_iqr:
                    outliers_valores = dados.loc[outliers_iqr, coluna]
                    fig_hist.add_trace(go.Scatter(
                        x=outliers_valores,
                        y=[0] * len(outliers_valores),
                        mode='markers',
                        marker=dict(color='red', size=10, symbol='x'),
                        name='Outliers (IQR)',
                        showlegend=True
                    ))

                fig_hist.update_layout(
                    title=f'Distribuição com Outliers - {coluna.replace("_", " ").title()}',
                    xaxis_title=coluna.replace('_', ' ').title(),
                    yaxis_title='Frequência',
                    height=400
                )
                st.plotly_chart(fig_hist, use_container_width=True)

                # Mostrar alguns exemplos de outliers se existirem
                if outliers_iqr:
                    st.markdown("**🚨 Exemplos de Outliers (Método IQR)**")
                    outliers_sample = dados.loc[outliers_iqr[:10], [coluna]].copy()  # Mostrar até 10 outliers
                    outliers_sample['Índice'] = outliers_sample.index
                    st.dataframe(outliers_sample[['Índice', coluna]], use_container_width=True, hide_index=True)

                # Interpretação
                if len(outliers_iqr) > 0:
                    percentual_outliers = (len(outliers_iqr)/len(dados_limpos))*100
                    if percentual_outliers > 5:
                        st.warning(f"⚠️ **Alto percentual de outliers ({percentual_outliers:.1f}%)** - Pode indicar problemas na qualidade dos dados ou distribuição não-normal")
                    elif percentual_outliers > 2:
                        st.info(f"ℹ️ **Percentual moderado de outliers ({percentual_outliers:.1f}%)** - Valores atípicos dentro do esperado")
                    else:
                        st.success(f"✅ **Baixo percentual de outliers ({percentual_outliers:.1f}%)** - Distribuição bem comportada")
                else:
                    st.success("✅ **Nenhum outlier detectado** - Distribuição bem comportada")

            else:
                st.warning(f"⚠️ Não há dados suficientes para analisar {coluna}")

            # Separador entre variáveis
            if i < len(variaveis_continuas) - 1:
                st.markdown("---")

    # ========== ANÁLISE DE OUTLIERS EM VARIÁVEIS CATEGÓRICAS ==========
    st.markdown("---")
    st.subheader("📊 Outliers em Variáveis Categóricas")
    st.markdown("Análise de categorias raras (frequência relativa < 1%)")

    # Resumo geral de outliers categóricas
    resumo_outliers_categoricas = []

    for coluna in variaveis_categoricas:
        if coluna in dados.columns:
            outliers_cat, categorias_raras, percentuais = detectar_outliers_categoricos(dados, coluna, threshold_percentual=1.0)

            total_categorias = dados[coluna].nunique()

            resumo_outliers_categoricas.append({
                'Variável': coluna,
                'Total Categorias': total_categorias,
                'Categorias Raras': len(categorias_raras),
                'Registros Afetados': len(outliers_cat),
                '% Registros Afetados': f"{(len(outliers_cat)/len(dados))*100:.2f}%" if len(dados) > 0 else "0.00%",
                'Categorias Raras (Lista)': ', '.join(categorias_raras) if categorias_raras else 'Nenhuma'
            })

    if resumo_outliers_categoricas:
        st.markdown("**📋 Resumo de Outliers - Variáveis Categóricas**")
        df_resumo_categoricas = pd.DataFrame(resumo_outliers_categoricas)
        st.dataframe(df_resumo_categoricas, use_container_width=True, hide_index=True)

    # Análise detalhada por variável categórica
    st.markdown("---")
    st.subheader("📈 Análise Detalhada - Variáveis Categóricas")

    # Organizar gráficos em grade 2x2
    for i in range(0, len(variaveis_categoricas), 4):
        # Criar linha com até 4 gráficos
        cols = st.columns(2)

        for j in range(4):
            if i + j < len(variaveis_categoricas):
                coluna = variaveis_categoricas[i + j]
                col_idx = j // 2  # 0 ou 1 (primeira ou segunda coluna)

                with cols[col_idx]:
                    if coluna in dados.columns:
                        st.markdown(f"**🔍 {coluna.replace('_', ' ').title()}**")

                        # Contar valores
                        contagem = dados[coluna].value_counts()
                        percentual = (contagem / len(dados)) * 100

                        # Detectar categorias raras
                        outliers_cat, categorias_raras, _ = detectar_outliers_categoricos(dados, coluna, threshold_percentual=1.0)

                        # Criar countplot
                        fig_count = px.bar(
                            x=contagem.index,
                            y=contagem.values,
                            title=f'{coluna.replace("_", " ").title()}',
                            labels={'x': coluna.replace('_', ' ').title(), 'y': 'Frequência'},
                            color=contagem.values,
                            color_continuous_scale='viridis'
                        )

                        # Destacar categorias raras em vermelho
                        if categorias_raras:
                            cores = ['red' if cat in categorias_raras else 'blue' for cat in contagem.index]
                            fig_count.update_traces(marker_color=cores)

                        fig_count.update_layout(
                            height=350,
                            showlegend=False,
                            xaxis_tickangle=-45 if len(contagem) > 3 else 0
                        )
                        st.plotly_chart(fig_count, use_container_width=True)

                        # Informações sobre a variável
                        st.write(f"**Total de categorias:** {len(contagem)}")
                        if categorias_raras:
                            st.write(f"**Categorias raras:** {len(categorias_raras)}")
                            st.write(f"**Registros afetados:** {len(outliers_cat)} ({(len(outliers_cat)/len(dados))*100:.2f}%)")

                            # Mostrar as categorias raras
                            for cat in categorias_raras:
                                freq = contagem[cat]
                                perc = percentual[cat]
                                st.write(f"- {cat}: {freq} ({perc:.2f}%)")
                        else:
                            st.success("✅ Nenhuma categoria rara")

                        st.markdown("---")

    # Resumo final
    st.markdown("---")
    st.header("📋 Resumo Geral de Outliers")

    # Métricas gerais
    col1, col2, col3, col4 = st.columns(4)

    total_outliers_continuas = sum([len(detectar_outliers_iqr(dados, col)[0]) for col in variaveis_continuas if col in dados.columns])
    total_outliers_categoricas = sum([len(detectar_outliers_categoricos(dados, col)[0]) for col in variaveis_categoricas if col in dados.columns])

    with col1:
        st.metric("📊 Total de Registros", f"{len(dados):,}")

    with col2:
        st.metric("📈 Outliers Contínuas", f"{total_outliers_continuas:,}")

    with col3:
        st.metric("📊 Outliers Categóricas", f"{total_outliers_categoricas:,}")

    with col4:
        total_outliers = total_outliers_continuas + total_outliers_categoricas
        st.metric("🎯 Total de Outliers", f"{total_outliers:,}")

    # Informações metodológicas
    st.markdown("---")
    st.markdown("""
    **📚 Metodologia de Detecção de Outliers:**

    **📈 Variáveis Contínuas:**
    - **Método IQR (Interquartile Range):** Valores abaixo de Q1-1.5*IQR ou acima de Q3+1.5*IQR
    - **Método Z-score:** Valores com |Z| > 3 (mais de 3 desvios padrão da média)
    - **Visualização:** Boxplots e histogramas com marcação de outliers

    **📊 Variáveis Categóricas:**
    - **Categorias Raras:** Categorias com frequência relativa < 1% do total
    - **Impacto:** Podem causar problemas em modelos de ML por baixa representatividade
    - **Visualização:** Countplots com destaque para categorias raras
    """)

    # Recomendações
    st.info("""
    **💡 Recomendações de Tratamento:**

    **Para Variáveis Contínuas:**
    - **< 2% outliers:** Manter os dados (variação natural)
    - **2-5% outliers:** Investigar e considerar transformações (log, sqrt)
    - **> 5% outliers:** Verificar qualidade dos dados, considerar winsorização ou remoção

    **Para Variáveis Categóricas:**
    - **Categorias raras:** Agrupar em categoria "Outros" ou remover se irrelevantes
    - **Manter se:** Têm relevância clínica ou representam grupos importantes
    - **Considerar:** Impacto na divisão treino/teste e generalização do modelo
    """)

with aba2:
    st.header("🧹 Limpeza de Dados")
    st.markdown("Remoção de duplicados e outliers para preparar o dataset para modelagem")

    # Separar variáveis contínuas e categóricas (mesmas da aba anterior)
    variaveis_continuas = ['BMI', 'PhysicalHealth', 'MentalHealth', 'SleepTime']
    variaveis_categoricas = [
        'HeartDisease', 'Sex', 'AgeCategory', 'Race', 'Diabetic',
        'Smoking', 'AlcoholDrinking', 'Stroke', 'PhysicalActivity',
        'GenHealth', 'Asthma', 'KidneyDisease', 'SkinCancer', 'DiffWalking'
    ]

    # Filtrar apenas colunas que existem no dataset
    variaveis_continuas = [col for col in variaveis_continuas if col in dados.columns]
    variaveis_categoricas = [col for col in variaveis_categoricas if col in dados.columns]

    # Informações iniciais do dataset
    st.info(f"""
    **📊 Dataset Original:**
    - **Registros:** {len(dados):,}
    - **Variáveis:** {len(dados.columns)}
    - **Variáveis Contínuas:** {len(variaveis_continuas)}
    - **Variáveis Categóricas:** {len(variaveis_categoricas)}
    """)

    # ========== PROCESSO DE LIMPEZA ==========
    st.markdown("---")
    st.subheader("🔄 Processo de Limpeza de Dados")
    st.markdown("Aplicação sequencial de filtros para preparar o dataset")

    # Criar cópia do dataset para limpeza
    dados_limpos = dados.copy()
    relatorio_limpeza = []

    # ========== ETAPA 1: REMOÇÃO DE DUPLICADOS ==========
    st.markdown("### 📋 Etapa 1: Remoção de Registros Duplicados")

    # Verificar duplicados
    duplicados_antes = dados_limpos.duplicated().sum()
    registros_antes_duplicados = len(dados_limpos)

    if duplicados_antes > 0:
        # Remover duplicados
        dados_limpos = dados_limpos.drop_duplicates()
        registros_depois_duplicados = len(dados_limpos)
        removidos_duplicados = registros_antes_duplicados - registros_depois_duplicados

        st.success(f"✅ **{removidos_duplicados:,} registros duplicados removidos**")

        relatorio_limpeza.append({
            'Etapa': 'Remoção de Duplicados',
            'Registros Antes': f"{registros_antes_duplicados:,}",
            'Registros Removidos': f"{removidos_duplicados:,}",
            'Registros Depois': f"{registros_depois_duplicados:,}",
            'Percentual Removido': f"{(removidos_duplicados/registros_antes_duplicados)*100:.2f}%"
        })
    else:
        st.success("✅ **Nenhum registro duplicado encontrado**")

        relatorio_limpeza.append({
            'Etapa': 'Remoção de Duplicados',
            'Registros Antes': f"{registros_antes_duplicados:,}",
            'Registros Removidos': '0',
            'Registros Depois': f"{registros_antes_duplicados:,}",
            'Percentual Removido': '0.00%'
        })

    # ========== ETAPA 2: REMOÇÃO DE OUTLIERS CONTÍNUAS ==========
    st.markdown("### 📈 Etapa 2: Remoção de Outliers em Variáveis Contínuas")
    st.markdown("Usando método IQR (Interquartile Range)")

    registros_antes_outliers_cont = len(dados_limpos)
    outliers_removidos_por_variavel = {}

    for coluna in variaveis_continuas:
        if coluna in dados_limpos.columns:
            # Detectar outliers usando IQR
            outliers_indices, lower_bound, upper_bound, q1, q3, iqr = detectar_outliers_iqr(dados_limpos, coluna)

            if outliers_indices:
                # Remover outliers
                dados_limpos = dados_limpos.drop(outliers_indices)
                outliers_removidos_por_variavel[coluna] = len(outliers_indices)

                st.write(f"- **{coluna}:** {len(outliers_indices):,} outliers removidos (limites: {lower_bound:.2f} - {upper_bound:.2f})")
            else:
                outliers_removidos_por_variavel[coluna] = 0
                st.write(f"- **{coluna}:** Nenhum outlier encontrado")

    registros_depois_outliers_cont = len(dados_limpos)
    total_removidos_cont = registros_antes_outliers_cont - registros_depois_outliers_cont

    if total_removidos_cont > 0:
        st.success(f"✅ **Total: {total_removidos_cont:,} registros com outliers contínuas removidos**")
    else:
        st.success("✅ **Nenhum outlier contínuo encontrado**")

    relatorio_limpeza.append({
        'Etapa': 'Outliers Contínuas (IQR)',
        'Registros Antes': f"{registros_antes_outliers_cont:,}",
        'Registros Removidos': f"{total_removidos_cont:,}",
        'Registros Depois': f"{registros_depois_outliers_cont:,}",
        'Percentual Removido': f"{(total_removidos_cont/registros_antes_outliers_cont)*100:.2f}%"
    })

    # ========== ETAPA 3: REMOÇÃO DE OUTLIERS CATEGÓRICAS ==========
    st.markdown("### 📊 Etapa 3: Remoção de Outliers em Variáveis Categóricas")
    st.markdown("Removendo categorias raras (frequência < 1%)")

    registros_antes_outliers_cat = len(dados_limpos)
    categorias_removidas_por_variavel = {}

    for coluna in variaveis_categoricas:
        if coluna in dados_limpos.columns:
            # Detectar categorias raras
            outliers_indices, categorias_raras, percentuais = detectar_outliers_categoricos(dados_limpos, coluna, threshold_percentual=1.0)

            if outliers_indices:
                # Remover outliers categóricos
                dados_limpos = dados_limpos.drop(outliers_indices)
                categorias_removidas_por_variavel[coluna] = {
                    'quantidade': len(outliers_indices),
                    'categorias': categorias_raras
                }

                st.write(f"- **{coluna}:** {len(outliers_indices):,} registros removidos ({len(categorias_raras)} categorias raras)")
                st.write(f"  - Categorias: {', '.join(categorias_raras)}")
            else:
                categorias_removidas_por_variavel[coluna] = {'quantidade': 0, 'categorias': []}
                st.write(f"- **{coluna}:** Nenhuma categoria rara encontrada")

    registros_depois_outliers_cat = len(dados_limpos)
    total_removidos_cat = registros_antes_outliers_cat - registros_depois_outliers_cat

    if total_removidos_cat > 0:
        st.success(f"✅ **Total: {total_removidos_cat:,} registros com categorias raras removidos**")
    else:
        st.success("✅ **Nenhuma categoria rara encontrada**")

    relatorio_limpeza.append({
        'Etapa': 'Outliers Categóricas (<1%)',
        'Registros Antes': f"{registros_antes_outliers_cat:,}",
        'Registros Removidos': f"{total_removidos_cat:,}",
        'Registros Depois': f"{registros_depois_outliers_cat:,}",
        'Percentual Removido': f"{(total_removidos_cat/registros_antes_outliers_cat)*100:.2f}%"
    })

    # ========== RELATÓRIO FINAL DE LIMPEZA ==========
    st.markdown("---")
    st.subheader("📋 Relatório de Limpeza de Dados")

    # Criar dataframe do relatório
    df_relatorio = pd.DataFrame(relatorio_limpeza)
    st.dataframe(df_relatorio, use_container_width=True, hide_index=True)

    # Resumo final
    total_original = len(dados)
    total_final = len(dados_limpos)
    total_removido = total_original - total_final
    percentual_mantido = (total_final / total_original) * 100

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📊 Registros Originais", f"{total_original:,}")

    with col2:
        st.metric("🧹 Registros Removidos", f"{total_removido:,}")

    with col3:
        st.metric("✅ Registros Finais", f"{total_final:,}")

    with col4:
        st.metric("📈 Taxa de Retenção", f"{percentual_mantido:.1f}%")

    # ========== COMPARAÇÃO ANTES/DEPOIS ==========
    st.markdown("---")
    st.subheader("🔄 Comparação Antes/Depois da Limpeza")

    # Análise por variável contínua
    st.markdown("### 📈 Variáveis Contínuas - Estatísticas Comparativas")

    for coluna in variaveis_continuas:
        if coluna in dados.columns and coluna in dados_limpos.columns:
            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"**📊 {coluna} - ANTES da Limpeza**")
                stats_antes = dados[coluna].describe()
                st.write(f"- **Contagem:** {stats_antes['count']:.0f}")
                st.write(f"- **Média:** {stats_antes['mean']:.2f}")
                st.write(f"- **Desvio Padrão:** {stats_antes['std']:.2f}")
                st.write(f"- **Mínimo:** {stats_antes['min']:.2f}")
                st.write(f"- **Máximo:** {stats_antes['max']:.2f}")

            with col2:
                st.markdown(f"**✅ {coluna} - DEPOIS da Limpeza**")
                stats_depois = dados_limpos[coluna].describe()
                st.write(f"- **Contagem:** {stats_depois['count']:.0f}")
                st.write(f"- **Média:** {stats_depois['mean']:.2f}")
                st.write(f"- **Desvio Padrão:** {stats_depois['std']:.2f}")
                st.write(f"- **Mínimo:** {stats_depois['min']:.2f}")
                st.write(f"- **Máximo:** {stats_depois['max']:.2f}")

            # Gráfico comparativo
            fig_comparacao = go.Figure()

            fig_comparacao.add_trace(go.Box(
                y=dados[coluna],
                name='Antes da Limpeza',
                boxpoints='outliers'
            ))

            fig_comparacao.add_trace(go.Box(
                y=dados_limpos[coluna],
                name='Depois da Limpeza',
                boxpoints='outliers'
            ))

            fig_comparacao.update_layout(
                title=f'Comparação: {coluna.replace("_", " ").title()}',
                yaxis_title=coluna.replace('_', ' ').title(),
                height=400
            )

            st.plotly_chart(fig_comparacao, use_container_width=True)
            st.markdown("---")

    # ========== DATASET FINAL ==========
    st.markdown("---")
    st.subheader("💾 Dataset Final Preparado")

    st.success(f"""
    **✅ Dataset Limpo - Pronto para One-Hot Encoding:**
    - **Registros:** {len(dados_limpos):,}
    - **Variáveis:** {len(dados_limpos.columns)}
    - **Taxa de Retenção:** {percentual_mantido:.1f}%
    - **Sem Duplicados:** ✅
    - **Sem Outliers:** ✅
    - **Sem Categorias Raras:** ✅
    """)

    # Mostrar preview do dataset limpo
    st.markdown("### 👀 Preview do Dataset Limpo")
    st.dataframe(dados_limpos.head(10), use_container_width=True)

    # Informações sobre as variáveis do dataset final
    st.markdown("### 📋 Estrutura do Dataset Final")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**📈 Variáveis Contínuas:**")
        for var in variaveis_continuas:
            if var in dados_limpos.columns:
                st.write(f"- {var}")

    with col2:
        st.markdown("**📊 Variáveis Categóricas:**")
        for var in variaveis_categoricas:
            if var in dados_limpos.columns:
                unique_vals = dados_limpos[var].nunique()
                st.write(f"- {var} ({unique_vals} categorias)")

    # Opção de download do dataset limpo
    st.markdown("---")
    st.markdown("### 💾 Download do Dataset Limpo")

    @st.cache_data
    def converter_para_csv(df):
        return df.to_csv(index=False).encode('utf-8')

    csv_limpo = converter_para_csv(dados_limpos)

    col1, col2 = st.columns([3, 1])

    with col1:
        nome_arquivo_limpo = st.text_input(
            'Nome do arquivo limpo',
            value='heart_2020_cleaned_processed',
            placeholder="Digite o nome do arquivo"
        )
        nome_arquivo_final = f"{nome_arquivo_limpo}.csv"

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.download_button(
            label='⬇️ Baixar Dataset Limpo',
            data=csv_limpo,
            file_name=nome_arquivo_final,
            mime='text/csv',
            use_container_width=True
        )

    # Próximos passos
    st.info("""
    **🚀 Próximos Passos Sugeridos:**
    1. **One-Hot Encoding** das variáveis categóricas
    2. **Normalização/Padronização** das variáveis contínuas
    3. **Divisão em treino/validação/teste**
    4. **Aplicação de algoritmos de Machine Learning**

    O dataset atual está pronto para essas transformações!
    """)

    # Documentação do processo
    st.markdown("---")
    st.markdown("""
    **📚 Documentação do Processo de Limpeza:**

    **🔍 Critérios Aplicados:**
    1. **Duplicados:** Registros idênticos em todas as colunas
    2. **Outliers Contínuas:** Método IQR (Q1-1.5×IQR ou Q3+1.5×IQR)
    3. **Outliers Categóricas:** Categorias com frequência relativa < 1%

    **⚠️ Considerações:**
    - A remoção de outliers pode reduzir a variabilidade natural dos dados
    - Categorias raras podem ter relevância clínica específica
    - O dataset resultante pode ter melhor performance em modelos, mas menor representatividade
    - Sempre validar os resultados com conhecimento do domínio médico
    """)

    # Store cleaned data in session state for potential use in other tabs
    if 'dados_limpos' not in st.session_state:
        st.session_state.dados_limpos = dados_limpos

with aba3:
    st.header("🔢 One-Hot Encoding")
    st.markdown("Transformação de variáveis categóricas em variáveis numéricas binárias")

    # Verificar se dados limpos estão disponíveis
    if 'dados_limpos' in st.session_state and st.session_state.dados_limpos is not None:
        dados_limpos = st.session_state.dados_limpos
        st.success("✅ **Dados limpos carregados da aba anterior**")
    else:
        st.warning("⚠️ **Dados limpos não encontrados. Execute a aba 'Limpeza de Dados' primeiro.**")
        # Como fallback, usar dados originais
        dados_limpos = dados.copy()
        st.info("📋 **Usando dataset original como alternativa**")

    # Separar variáveis contínuas e categóricas
    variaveis_continuas = ['BMI', 'PhysicalHealth', 'MentalHealth', 'SleepTime']
    variaveis_categoricas = [
        'HeartDisease', 'Sex', 'AgeCategory', 'Race', 'Diabetic',
        'Smoking', 'AlcoholDrinking', 'Stroke', 'PhysicalActivity',
        'GenHealth', 'Asthma', 'KidneyDisease', 'SkinCancer', 'DiffWalking'
    ]

    # Filtrar apenas colunas que existem no dataset
    variaveis_continuas = [col for col in variaveis_continuas if col in dados_limpos.columns]
    variaveis_categoricas = [col for col in variaveis_categoricas if col in dados_limpos.columns]

    # Informações do dataset antes da codificação
    st.info(f"""
    **📊 Dataset de Entrada:**
    - **Registros:** {len(dados_limpos):,}
    - **Variáveis Totais:** {len(dados_limpos.columns)}
    - **Variáveis Contínuas:** {len(variaveis_continuas)}
    - **Variáveis Categóricas:** {len(variaveis_categoricas)}
    """)

    # ========== ANÁLISE DAS VARIÁVEIS CATEGÓRICAS ==========
    st.markdown("---")
    st.subheader("📊 Análise das Variáveis Categóricas")
    st.markdown("Visualizando as categorias que serão transformadas")

    # Criar resumo das variáveis categóricas
    resumo_categoricas = []
    total_novas_colunas = 0

    for coluna in variaveis_categoricas:
        if coluna in dados_limpos.columns:
            categorias_unicas = dados_limpos[coluna].nunique()
            categorias_lista = list(dados_limpos[coluna].unique())

            # Para one-hot encoding, geramos n-1 colunas (drop_first=True) ou n colunas
            # Vamos usar n colunas para maior clareza
            novas_colunas = categorias_unicas
            total_novas_colunas += novas_colunas

            resumo_categoricas.append({
                'Variável Original': coluna,
                'Categorias Únicas': categorias_unicas,
                'Novas Colunas': novas_colunas,
                'Categorias': ', '.join(str(cat) for cat in sorted(categorias_lista))
            })

    if resumo_categoricas:
        st.markdown("**📋 Resumo das Transformações**")
        df_resumo_cat = pd.DataFrame(resumo_categoricas)
        st.dataframe(df_resumo_cat, use_container_width=True, hide_index=True)

        st.info(f"""
        **🔢 Impacto da Transformação:**
        - **Colunas categóricas originais:** {len(variaveis_categoricas)}
        - **Novas colunas binárias:** {total_novas_colunas}
        - **Colunas contínuas mantidas:** {len(variaveis_continuas)}
        - **Total de colunas no dataset final:** {len(variaveis_continuas) + total_novas_colunas}
        """)

    # ========== PROCESSO DE ONE-HOT ENCODING ==========
    st.markdown("---")
    st.subheader("🔄 Processo de One-Hot Encoding")
    st.markdown("Aplicando transformação às variáveis categóricas")

    try:
        # Separar variáveis contínuas e categóricas
        dados_continuas = dados_limpos[variaveis_continuas].copy()
        dados_categoricas = dados_limpos[variaveis_categoricas].copy()

        # Aplicar One-Hot Encoding
        dados_encoded = pd.get_dummies(dados_categoricas, prefix_sep='_', dtype=int)

        # Combinar dados contínuos com dados encoded
        dados_final = pd.concat([dados_continuas, dados_encoded], axis=1)

        st.success("✅ **One-Hot Encoding aplicado com sucesso!**")

        # Relatório da transformação
        colunas_originais = len(dados_limpos.columns)
        colunas_finais = len(dados_final.columns)
        colunas_adicionadas = colunas_finais - len(variaveis_continuas)

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("📊 Colunas Originais", f"{colunas_originais}")

        with col2:
            st.metric("🔢 Colunas Encoded", f"{colunas_adicionadas}")

        with col3:
            st.metric("✅ Colunas Finais", f"{colunas_finais}")

        with col4:
            expansao = ((colunas_finais - colunas_originais) / colunas_originais) * 100
            st.metric("📈 Expansão", f"{expansao:+.1f}%")

    except Exception as e:
        st.error(f"❌ **Erro durante o One-Hot Encoding:** {str(e)}")
        dados_final = dados_limpos.copy()

    # ========== ANÁLISE DETALHADA POR VARIÁVEL ==========
    st.markdown("---")
    st.subheader("🔍 Análise Detalhada por Variável")
    st.markdown("Visualizando as transformações aplicadas")

    for coluna in variaveis_categoricas:
        if coluna in dados_limpos.columns:
            st.markdown(f"### 📊 {coluna.replace('_', ' ').title()}")

            # Informações da variável original
            categorias_originais = dados_limpos[coluna].value_counts()

            # Encontrar colunas geradas para esta variável
            colunas_geradas = [col for col in dados_final.columns if col.startswith(f"{coluna}_")]

            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"**📋 Variável Original: {coluna}**")
                st.write(f"- **Categorias únicas:** {len(categorias_originais)}")
                st.write(f"- **Registros:** {dados_limpos[coluna].count()}")

                # Mostrar distribuição original
                st.markdown("**Distribuição Original:**")
                for categoria, count in categorias_originais.items():
                    percentual = (count / len(dados_limpos)) * 100
                    st.write(f"- {categoria}: {count:,} ({percentual:.1f}%)")

            with col2:
                st.markdown(f"**🔢 Colunas One-Hot Geradas:**")
                st.write(f"- **Número de colunas:** {len(colunas_geradas)}")

                if colunas_geradas:
                    st.markdown("**Colunas Criadas:**")
                    for col_gerada in sorted(colunas_geradas):
                        # Contar 1s na coluna binária
                        count_ones = dados_final[col_gerada].sum()
                        percentual = (count_ones / len(dados_final)) * 100
                        st.write(f"- {col_gerada}: {count_ones:,} ({percentual:.1f}%)")

            # Gráfico de barras da distribuição original
            fig_original = px.bar(
                x=categorias_originais.index,
                y=categorias_originais.values,
                title=f'Distribuição Original - {coluna}',
                labels={'x': coluna, 'y': 'Frequência'}
            )
            fig_original.update_layout(height=350, xaxis_tickangle=-45)
            st.plotly_chart(fig_original, use_container_width=True)

            st.markdown("---")

    # ========== COMPARAÇÃO ANTES/DEPOIS ==========
    st.markdown("---")
    st.subheader("🔄 Comparação Antes/Depois do Encoding")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**📊 ANTES do One-Hot Encoding**")
        st.markdown("*Dataset com variáveis categóricas originais*")
        st.dataframe(dados_limpos.head(5), use_container_width=True)
        st.write(f"**Dimensões:** {dados_limpos.shape[0]:,} linhas × {dados_limpos.shape[1]} colunas")

    with col2:
        st.markdown("**🔢 DEPOIS do One-Hot Encoding**")
        st.markdown("*Dataset com variáveis binárias*")
        st.dataframe(dados_final.head(5), use_container_width=True)
        st.write(f"**Dimensões:** {dados_final.shape[0]:,} linhas × {dados_final.shape[1]} colunas")

    # ========== ESTRUTURA DO DATASET FINAL ==========
    st.markdown("---")
    st.subheader("📋 Estrutura do Dataset Final")

    # Agrupar colunas por tipo
    colunas_continuas_final = [col for col in dados_final.columns if col in variaveis_continuas]
    colunas_binarias_final = [col for col in dados_final.columns if col not in variaveis_continuas]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"**📈 Variáveis Contínuas ({len(colunas_continuas_final)}):**")
        for var in colunas_continuas_final:
            range_vals = f"{dados_final[var].min():.1f} - {dados_final[var].max():.1f}"
            st.write(f"- {var} (range: {range_vals})")

    with col2:
        st.markdown(f"**🔢 Variáveis Binárias ({len(colunas_binarias_final)}):**")

        # Agrupar por variável original
        grupos_binarias = {}
        for col in colunas_binarias_final:
            if '_' in col:
                base = col.split('_')[0]
                if base not in grupos_binarias:
                    grupos_binarias[base] = []
                grupos_binarias[base].append(col)
            else:
                grupos_binarias[col] = [col]

        for grupo, colunas in grupos_binarias.items():
            st.write(f"- **{grupo}:** {len(colunas)} colunas")

    # ========== DATASET FINAL PARA DOWNLOAD ==========
    st.markdown("---")
    st.subheader("💾 Dataset Final com One-Hot Encoding")

    st.success(f"""
    **✅ Dataset Pronto para Machine Learning:**
    - **Registros:** {len(dados_final):,}
    - **Variáveis:** {len(dados_final.columns)}
    - **Variáveis Contínuas:** {len(colunas_continuas_final)}
    - **Variáveis Binárias:** {len(colunas_binarias_final)}
    - **Pronto para:** Normalização e Modelagem
    """)

    # Preview expandido do dataset final
    st.markdown("### 👀 Preview Completo do Dataset Final")

    # Opção de visualizar mais linhas
    num_linhas = st.slider("Número de linhas para visualizar", 5, 50, 10)
    st.dataframe(dados_final.head(num_linhas), use_container_width=True)

    # Informações estatísticas básicas
    st.markdown("### 📊 Estatísticas Básicas do Dataset Final")

    # Para variáveis contínuas
    if colunas_continuas_final:
        st.markdown("**📈 Variáveis Contínuas:**")
        stats_continuas = dados_final[colunas_continuas_final].describe()
        st.dataframe(stats_continuas, use_container_width=True)

    # Para variáveis binárias - mostrar frequência de 1s
    if colunas_binarias_final:
        st.markdown("**🔢 Variáveis Binárias (Frequência de 1s):**")
        stats_binarias = []
        for col in colunas_binarias_final[:20]:  # Mostrar apenas as primeiras 20
            freq_ones = dados_final[col].sum()
            perc_ones = (freq_ones / len(dados_final)) * 100
            stats_binarias.append({
                'Variável': col,
                'Frequência de 1s': freq_ones,
                'Percentual': f"{perc_ones:.1f}%"
            })

        df_stats_binarias = pd.DataFrame(stats_binarias)
        st.dataframe(df_stats_binarias, use_container_width=True, hide_index=True)

        if len(colunas_binarias_final) > 20:
            st.info(f"📋 Mostrando apenas as primeiras 20 de {len(colunas_binarias_final)} variáveis binárias")

    # ========== DOWNLOAD DO DATASET ENCODED ==========
    st.markdown("---")
    st.markdown("### 💾 Download do Dataset com One-Hot Encoding")

    @st.cache_data
    def converter_para_csv(df):
        return df.to_csv(index=False).encode('utf-8')

    csv_encoded = converter_para_csv(dados_final)

    col1, col2 = st.columns([3, 1])

    with col1:
        nome_arquivo_encoded = st.text_input(
            'Nome do arquivo encoded',
            value='heart_2020_one_hot_encoded',
            placeholder="Digite o nome do arquivo"
        )
        nome_arquivo_final = f"{nome_arquivo_encoded}.csv"

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.download_button(
            label='⬇️ Baixar Dataset Encoded',
            data=csv_encoded,
            file_name=nome_arquivo_final,
            mime='text/csv',
            use_container_width=True
        )

    # ========== PRÓXIMOS PASSOS E CONSIDERAÇÕES ==========
    st.markdown("---")
    st.info("""
    **🚀 Próximos Passos Recomendados:**
    1. **Normalização/Padronização** das variáveis contínuas (StandardScaler, MinMaxScaler)
    2. **Divisão do dataset** em treino, validação e teste
    3. **Seleção de features** se necessário (alta dimensionalidade)
    4. **Aplicação de algoritmos** de Machine Learning
    5. **Validação cruzada** para avaliar performance

    **✅ O dataset está pronto para estes próximos passos!**
    """)

    # Documentação técnica
    st.markdown("""
    **📚 Documentação Técnica:**

    **🔢 One-Hot Encoding aplicado:**
    - **Método:** `pd.get_dummies()` com `dtype=int`
    - **Separador:** underscore (_)
    - **Tratamento de NaN:** Valores nulos são ignorados
    - **Drop First:** Não aplicado (mantém todas as colunas para clareza)

    **⚠️ Considerações Importantes:**
    - **Maldição da dimensionalidade:** Dataset expandiu significativamente
    - **Esparsidade:** Muitas colunas binárias podem ter poucos 1s
    - **Correlação:** Variáveis dummy de uma mesma categoria são mutuamente exclusivas
    - **Memória:** Dataset encoded ocupa mais memória que o original
    """)

    # Armazenar dataset encoded para uso futuro
    if 'dados_encoded' not in st.session_state:
        st.session_state.dados_encoded = dados_final

with aba4:
    st.header("📏 Normalização")
    st.markdown("Padronização e normalização das variáveis contínuas para Machine Learning")

    # Verificar se dados encoded estão disponíveis
    if 'dados_encoded' in st.session_state and st.session_state.dados_encoded is not None:
        dados_encoded = st.session_state.dados_encoded
        st.success("✅ **Dataset com One-Hot Encoding carregado da aba anterior**")
    else:
        st.warning("⚠️ **Dataset encoded não encontrado. Execute a aba 'One-Hot Encoding' primeiro.**")
        # Como fallback, tentar usar dados limpos
        if 'dados_limpos' in st.session_state and st.session_state.dados_limpos is not None:
            dados_encoded = st.session_state.dados_limpos
            st.info("📋 **Usando dataset limpo como alternativa**")
        else:
            dados_encoded = dados.copy()
            st.info("📋 **Usando dataset original como alternativa**")

    # Identificar variáveis contínuas e binárias
    variaveis_continuas_originais = ['BMI', 'PhysicalHealth', 'MentalHealth', 'SleepTime']
    variaveis_continuas = [col for col in variaveis_continuas_originais if col in dados_encoded.columns]
    variaveis_binarias = [col for col in dados_encoded.columns if col not in variaveis_continuas]

    # Informações do dataset
    st.info(f"""
    **📊 Dataset de Entrada:**
    - **Registros:** {len(dados_encoded):,}
    - **Variáveis Totais:** {len(dados_encoded.columns)}
    - **Variáveis Contínuas:** {len(variaveis_continuas)} (serão normalizadas)
    - **Variáveis Binárias:** {len(variaveis_binarias)} (mantidas como estão)
    """)

    # ========== ANÁLISE DAS VARIÁVEIS CONTÍNUAS ==========
    st.markdown("---")
    st.subheader("📊 Análise das Variáveis Contínuas")
    st.markdown("Avaliando a necessidade de normalização")

    if variaveis_continuas:
        # Criar análise estatística das variáveis contínuas
        stats_continuas = []

        for coluna in variaveis_continuas:
            if coluna in dados_encoded.columns:
                serie = dados_encoded[coluna]
                stats_continuas.append({
                    'Variável': coluna,
                    'Mínimo': f"{serie.min():.2f}",
                    'Máximo': f"{serie.max():.2f}",
                    'Média': f"{serie.mean():.2f}",
                    'Desvio Padrão': f"{serie.std():.2f}",
                    'Amplitude': f"{serie.max() - serie.min():.2f}",
                    'Coef. Variação': f"{(serie.std()/serie.mean())*100:.1f}%" if serie.mean() != 0 else "N/A"
                })

        if stats_continuas:
            st.markdown("**📋 Estatísticas das Variáveis Contínuas**")
            df_stats_continuas = pd.DataFrame(stats_continuas)
            st.dataframe(df_stats_continuas, use_container_width=True, hide_index=True)

            # Análise de necessidade de normalização
            st.markdown("### 🔍 Análise de Necessidade de Normalização")

            amplitude_max = max([dados_encoded[col].max() - dados_encoded[col].min() for col in variaveis_continuas])
            amplitude_min = min([dados_encoded[col].max() - dados_encoded[col].min() for col in variaveis_continuas])
            razao_amplitude = amplitude_max / amplitude_min if amplitude_min != 0 else float('inf')

            if razao_amplitude > 10:
                st.warning(f"⚠️ **Normalização RECOMENDADA:** Grande diferença nas amplitudes (razão: {razao_amplitude:.1f})")
                recomendacao = "Altamente recomendada"
            elif razao_amplitude > 3:
                st.info(f"ℹ️ **Normalização SUGERIDA:** Diferença moderada nas amplitudes (razão: {razao_amplitude:.1f})")
                recomendacao = "Sugerida"
            else:
                st.success(f"✅ **Normalização OPCIONAL:** Amplitudes similares (razão: {razao_amplitude:.1f})")
                recomendacao = "Opcional"

            st.write(f"**Recomendação:** {recomendacao}")
    else:
        st.warning("⚠️ **Nenhuma variável contínua encontrada no dataset**")

    # ========== OPÇÕES DE NORMALIZAÇÃO ==========
    st.markdown("---")
    st.subheader("⚙️ Opções de Normalização")

    # Interface para seleção do método
    col1, col2 = st.columns([1, 1])

    with col1:
        metodo_normalizacao = st.selectbox(
            "Escolha o método de normalização:",
            options=[
                "Nenhuma normalização",
                "StandardScaler (Z-score)",
                "MinMaxScaler (0-1)",
                "RobustScaler (mediana e quartis)"
            ],
            index=1,  # StandardScaler como padrão
            help="StandardScaler é recomendado para a maioria dos algoritmos ML"
        )

    with col2:
        aplicar_apenas_continuas = st.checkbox(
            "Normalizar apenas variáveis contínuas",
            value=True,
            help="Recomendado: variáveis binárias não devem ser normalizadas"
        )

    # Descrição dos métodos
    st.markdown("### 📚 Descrição dos Métodos de Normalização")

    metodos_descricao = {
        "Nenhuma normalização": {
            "emoji": "❌",
            "formula": "X (original)",
            "descricao": "Mantém os valores originais sem transformação",
            "quando_usar": "Quando as variáveis têm escalas similares ou o algoritmo é invariante à escala"
        },
        "StandardScaler (Z-score)": {
            "emoji": "📊",
            "formula": "(X - μ) / σ",
            "descricao": "Padronização com média=0 e desvio padrão=1",
            "quando_usar": "Recomendado para SVM, Regressão Linear, Neural Networks, PCA"
        },
        "MinMaxScaler (0-1)": {
            "emoji": "📏",
            "formula": "(X - min) / (max - min)",
            "descricao": "Normalização linear para intervalo [0,1]",
            "quando_usar": "Recomendado para Neural Networks, KNN, quando você quer valores entre 0 e 1"
        },
        "RobustScaler (mediana e quartis)": {
            "emoji": "🛡️",
            "formula": "(X - mediana) / IQR",
            "descricao": "Padronização robusta usando mediana e IQR, menos sensível a outliers",
            "quando_usar": "Quando há outliers que não foram removidos na limpeza"
        }
    }

    for metodo, info in metodos_descricao.items():
        if metodo == metodo_normalizacao:
            st.info(f"""
            {info['emoji']} **{metodo}**
            - **Fórmula:** {info['formula']}
            - **Descrição:** {info['descricao']}
            - **Quando usar:** {info['quando_usar']}
            """)

    # ========== APLICAÇÃO DA NORMALIZAÇÃO ==========
    st.markdown("---")
    st.subheader("🔄 Aplicação da Normalização")

    if metodo_normalizacao != "Nenhuma normalização" and variaveis_continuas:
        try:
            # Criar cópia dos dados
            dados_normalizados = dados_encoded.copy()

            # Aplicar normalização baseada no método selecionado
            if metodo_normalizacao == "StandardScaler (Z-score)":
                # Implementação manual do StandardScaler
                for coluna in variaveis_continuas:
                    media = dados_normalizados[coluna].mean()
                    desvio = dados_normalizados[coluna].std()
                    if desvio != 0:
                        dados_normalizados[coluna] = (dados_normalizados[coluna] - media) / desvio
                    else:
                        st.warning(f"⚠️ Variável {coluna} tem desvio padrão zero - mantida original")

            elif metodo_normalizacao == "MinMaxScaler (0-1)":
                # Implementação manual do MinMaxScaler
                for coluna in variaveis_continuas:
                    min_val = dados_normalizados[coluna].min()
                    max_val = dados_normalizados[coluna].max()
                    if max_val != min_val:
                        dados_normalizados[coluna] = (dados_normalizados[coluna] - min_val) / (max_val - min_val)
                    else:
                        st.warning(f"⚠️ Variável {coluna} tem valores constantes - mantida original")

            elif metodo_normalizacao == "RobustScaler (mediana e quartis)":
                # Implementação manual do RobustScaler
                for coluna in variaveis_continuas:
                    mediana = dados_normalizados[coluna].median()
                    q1 = dados_normalizados[coluna].quantile(0.25)
                    q3 = dados_normalizados[coluna].quantile(0.75)
                    iqr = q3 - q1
                    if iqr != 0:
                        dados_normalizados[coluna] = (dados_normalizados[coluna] - mediana) / iqr
                    else:
                        st.warning(f"⚠️ Variável {coluna} tem IQR zero - mantida original")

            st.success(f"✅ **{metodo_normalizacao} aplicado com sucesso às variáveis contínuas!**")

            # Métricas da transformação
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric("📊 Registros", f"{len(dados_normalizados):,}")

            with col2:
                st.metric("📏 Variáveis Normalizadas", f"{len(variaveis_continuas)}")

            with col3:
                st.metric("🔢 Variáveis Mantidas", f"{len(variaveis_binarias)}")

            with col4:
                st.metric("✅ Total de Colunas", f"{len(dados_normalizados.columns)}")

        except Exception as e:
            st.error(f"❌ **Erro durante a normalização:** {str(e)}")
            dados_normalizados = dados_encoded.copy()

    else:
        dados_normalizados = dados_encoded.copy()
        if metodo_normalizacao == "Nenhuma normalização":
            st.info("📋 **Nenhuma normalização aplicada - dados mantidos originais**")
        else:
            st.warning("⚠️ **Nenhuma variável contínua para normalizar**")

    # ========== COMPARAÇÃO ANTES/DEPOIS ==========
    if metodo_normalizacao != "Nenhuma normalização" and variaveis_continuas:
        st.markdown("---")
        st.subheader("🔄 Comparação Antes/Depois da Normalização")

        for coluna in variaveis_continuas:
            if coluna in dados_encoded.columns and coluna in dados_normalizados.columns:
                st.markdown(f"### 📊 {coluna.replace('_', ' ').title()}")

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown(f"**📊 ANTES - {coluna}**")
                    antes_stats = dados_encoded[coluna].describe()
                    st.write(f"- **Mínimo:** {antes_stats['min']:.3f}")
                    st.write(f"- **Máximo:** {antes_stats['max']:.3f}")
                    st.write(f"- **Média:** {antes_stats['mean']:.3f}")
                    st.write(f"- **Desvio Padrão:** {antes_stats['std']:.3f}")

                with col2:
                    st.markdown(f"**📏 DEPOIS - {coluna}**")
                    depois_stats = dados_normalizados[coluna].describe()
                    st.write(f"- **Mínimo:** {depois_stats['min']:.3f}")
                    st.write(f"- **Máximo:** {depois_stats['max']:.3f}")
                    st.write(f"- **Média:** {depois_stats['mean']:.3f}")
                    st.write(f"- **Desvio Padrão:** {depois_stats['std']:.3f}")

                # Gráfico comparativo
                fig_comparacao = go.Figure()

                fig_comparacao.add_trace(go.Histogram(
                    x=dados_encoded[coluna],
                    name='Antes da Normalização',
                    opacity=0.7,
                    nbinsx=30
                ))

                fig_comparacao.add_trace(go.Histogram(
                    x=dados_normalizados[coluna],
                    name='Depois da Normalização',
                    opacity=0.7,
                    nbinsx=30
                ))

                fig_comparacao.update_layout(
                    title=f'Distribuição: {coluna.replace("_", " ").title()}',
                    xaxis_title='Valor',
                    yaxis_title='Frequência',
                    height=400,
                    barmode='overlay'
                )

                st.plotly_chart(fig_comparacao, use_container_width=True)
                st.markdown("---")

    # ========== DATASET FINAL PARA ML ==========
    st.markdown("---")
    st.subheader("🎯 Dataset Final para Machine Learning")

    st.success(f"""
    **✅ Dataset Pronto para Machine Learning:**
    - **Registros:** {len(dados_normalizados):,}
    - **Variáveis:** {len(dados_normalizados.columns)}
    - **Variáveis Contínuas:** {len(variaveis_continuas)} (normalizadas)
    - **Variáveis Binárias:** {len(variaveis_binarias)} (0 ou 1)
    - **Método de Normalização:** {metodo_normalizacao}
    - **Status:** Pronto para treinamento de modelos!
    """)

    # Preview do dataset final
    st.markdown("### 👀 Preview do Dataset Final Normalizado")

    # Slider para número de linhas
    num_linhas_preview = st.slider("Número de linhas para visualizar", 5, 50, 10, key="norm_preview")
    st.dataframe(dados_normalizados.head(num_linhas_preview), use_container_width=True)

    # Estatísticas finais
    st.markdown("### 📊 Estatísticas Finais")

    if variaveis_continuas:
        st.markdown("**📏 Variáveis Contínuas (Normalizadas):**")
        stats_finais = dados_normalizados[variaveis_continuas].describe()
        st.dataframe(stats_finais, use_container_width=True)

    # Resumo das variáveis binárias
    if variaveis_binarias:
        st.markdown("**🔢 Resumo das Variáveis Binárias:**")

        # Agrupar variáveis binárias por origem
        grupos_binarias = {}
        for col in variaveis_binarias:
            if '_' in col:
                base = col.split('_')[0]
                if base not in grupos_binarias:
                    grupos_binarias[base] = 0
                grupos_binarias[base] += 1
            else:
                grupos_binarias[col] = 1

        col1, col2 = st.columns(2)

        with col1:
            for i, (grupo, count) in enumerate(list(grupos_binarias.items())[:len(grupos_binarias)//2]):
                st.write(f"- **{grupo}:** {count} variáveis")

        with col2:
            for grupo, count in list(grupos_binarias.items())[len(grupos_binarias)//2:]:
                st.write(f"- **{grupo}:** {count} variáveis")

    # ========== DOWNLOAD DO DATASET FINAL ==========
    st.markdown("---")
    st.markdown("### 💾 Download do Dataset Final para ML")

    @st.cache_data
    def converter_para_csv(df):
        return df.to_csv(index=False).encode('utf-8')

    csv_final = converter_para_csv(dados_normalizados)

    col1, col2 = st.columns([3, 1])

    with col1:
        nome_arquivo_final = st.text_input(
            'Nome do arquivo final',
            value='heart_2020_ml_ready',
            placeholder="Digite o nome do arquivo"
        )
        nome_arquivo_completo = f"{nome_arquivo_final}.csv"

    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.download_button(
            label='⬇️ Baixar Dataset Final',
            data=csv_final,
            file_name=nome_arquivo_completo,
            mime='text/csv',
            use_container_width=True
        )

    # ========== RECOMENDAÇÕES FINAIS ==========
    st.markdown("---")
    st.info("""
    **🚀 Próximos Passos para Machine Learning:**

    **1. Divisão dos Dados:**
    - Treino (70%), Validação (15%), Teste (15%)
    - Usar estratificação para balancear a variável alvo (HeartDisease)

    **2. Algoritmos Recomendados:**
    - **Logistic Regression:** Boa baseline, interpretável
    - **Random Forest:** Robusto, handle features importantes
    - **XGBoost/LightGBM:** Alta performance
    - **SVM:** Eficaz com dados normalizados
    - **Neural Networks:** Para dados complexos

    **3. Validação:**
    - Cross-validation com k=5 ou k=10
    - Métricas: Accuracy, Precision, Recall, F1-score, AUC-ROC
    - Matriz de confusão para análise detalhada

    **✅ Seu dataset está otimizado para estes algoritmos!**
    """)

    # Documentação técnica final
    st.markdown("""
    **📚 Documentação Técnica Final:**

    **📏 Normalização Aplicada:**
    - **Método:** {metodo_normalizacao}
    - **Variáveis afetadas:** Apenas contínuas (BMI, PhysicalHealth, MentalHealth, SleepTime)
    - **Variáveis preservadas:** Binárias (0/1) mantidas intactas

    **⚠️ Considerações Importantes:**
    - **Dados de teste:** Aplicar MESMA normalização com parâmetros do treino
    - **Interpretabilidade:** Variáveis normalizadas perdem interpretação original
    - **Modelos baseados em árvore:** Menos sensíveis à normalização
    - **Backup:** Sempre manter versão original dos dados
    """.format(metodo_normalizacao=metodo_normalizacao))

    # Armazenar dataset final
    if 'dados_finais_ml' not in st.session_state:
        st.session_state.dados_finais_ml = dados_normalizados