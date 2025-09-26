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

| Nº | Variável Original | Variável Codificada | Interpretação |
|----|------------------|---------------------|---------------|
| 1  | CVDINFR4   | HeartDisease      | Pessoas que já tiveram CHD ou infarto do miocárdio |
| 2  | _BMI5CAT   | BMI               | Índice de Massa Corporal |
| 3  | _SMOKER3   | Smoking           | Já fumou mais de 100 cigarros na vida (Sim/Não) |
| 4  | _RFDRHV7   | AlcoholDrinking   | Homens >14 doses/semana, Mulheres >7 doses/semana |
| 5  | CVDSTRK3   | Stroke            | Já foi informado de que teve um AVC? |
| 6  | PHYSHLTH   | PhysicalHealth    | Doença ou lesão física nos últimos 30 dias |
| 7  | MENTHLTH   | MentalHealth      | Dias com má saúde mental nos últimos 30 dias |
| 8  | DIFFWALK   | DiffWalking       | Dificuldade para caminhar ou subir escadas |
| 9  | SEXVAR     | Sex               | Sexo (Masculino/Feminino) |
| 10 | _AGE_G     | AgeCategory       | Grupo etário (14 categorias) |
| 11 | _IMPRACE   | Race              | Raça/etnia imputada |
| 12 | DIABETE4   | Diabetic          | Já foi informado de que tinha diabetes? |
| 13 | EXERANY2   | PhysicalActivity  | Realizou atividade física nos últimos 30 dias |
| 14 | GENHLTH    | GenHealth         | Autoavaliação da saúde geral |
| 15 | SLEPTIM1   | SleepTime         | Média de horas de sono em 24h |
| 16 | CHASTHMA   | Asthma            | Já foi informado de que tinha asma? |
| 17 | CHCKDNY2   | KidneyDisease     | Já foi informado de que tinha doença renal (exceto pedras, infecção ou incontinência)? |
| 18 | CHCSCNCR   | SkinCancer        | Já foi informado de que tinha câncer de pele? |

---
