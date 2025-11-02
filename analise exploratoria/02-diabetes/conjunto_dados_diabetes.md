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

| Nome da Variável          | Papel     | Tipo        | Demográfico | Descrição                                                                 | Unidades | Valores Ausentes |
|----------------------------|-----------|-------------|-------------|---------------------------------------------------------------------------|----------|------------------|
| `encounter_id`             | ID        | —           | —           | Identificador único do encontro                                            | —        | Não              |
| `patient_nbr`              | ID        | —           | —           | Identificador único do paciente                                            | —        | Não              |
| `race`                     | Atributo  | Categórico  | Raça        | Valores: Caucasiano, Asiático, Afro-americano, Hispânico, Outros          | —        | Sim              |
| `gender`                   | Atributo  | Categórico  | Gênero      | Valores: masculino, feminino, desconhecido/inválido                        | —        | Não              |
| `age`                      | Atributo  | Categórico  | Idade       | Intervalos de 10 anos: [0,10), [10,20), ..., [90,100)                     | —        | Não              |
| `weight`                   | Atributo  | Categórico  | —           | Peso em libras                                                             | —        | Sim              |
| `admission_type_id`        | Atributo  | Categórico  | —           | Identificador inteiro (9 valores: emergência, urgência, eletiva, etc.)     | —        | Não              |
| `discharge_disposition_id` | Atributo  | Categórico  | —           | Identificador inteiro (29 valores: alta para casa, óbito, não disponível) | —        | Não              |
| `admission_source_id`      | Atributo  | Categórico  | —           | Identificador inteiro (21 valores: encaminhamento médico, emergência etc.) | —        | Não              |
| `time_in_hospital`         | Atributo  | Inteiro     | —           | Número de dias entre admissão e alta                                       | Dias     | Não              |

---

## Informações Variáveis Detalhadas

A descrição completa de todos os atributos está disponível na Tabela 1 do artigo:  

Beata Strack, Jonathan P. DeShazo, Chris Gennings, Juan L. Olmo, Sebastian Ventura, Krzysztof J. Cios e John N. Clore,  
“Impacto da Medição de HbA1c nas Taxas de Readmissão Hospitalar: Análise de 70.000 Registros de Pacientes de Banco de Dados Clínico,”  
*BioMed Research International*, vol. 2014, Article ID 781670, 11 páginas, 2014.  

🔗 [Link para o artigo](http://www.hindawi.com/journals/bmri/2014/781670/)  

---

## Arquivos do Conjunto de Dados

| Arquivo             | Tamanho |
|---------------------|---------|
| `diabetic_data.csv` | 18.3 MB |
| `IDS_mapping.csv`   | 2.5 KB  |
