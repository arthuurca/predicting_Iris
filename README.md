# 🌸 Predicting Iris Dataset

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green.svg)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Data%20Visualization-lightblue.svg)

##  Sobre o Projeto
Este é um projeto completo de Machine Learning (Aprendizado de Máquina) focado na classificação do clássico **Iris Dataset**. O objetivo principal do projeto é analisar os dados das flores Iris, visualizar suas características, comparar múltiplos algoritmos de classificação e, por fim, criar um modelo capaz de prever a classe da flor com base em suas dimensões (comprimento e largura das sépalas e pétalas).

A arquitetura do projeto foi pensada de forma modular, separando responsabilidades para manter o código limpo, organizado e fácil de manter.

---

##  Como Funciona?
O fluxo de trabalho do projeto segue as melhores práticas de Ciência de Dados:

1. **Coleta e Limpeza:** Carregamento do dataset diretamente de um repositório online.
2. **Análise Exploratória (EDA):** Verificação de dimensões, estatísticas descritivas e distribuição das classes.
3. **Visualização:** Geração de gráficos para entender as relações entre as variáveis.
4. **Avaliação de Modelos:** Treinamento e comparação de 6 algoritmos diferentes utilizando validação cruzada.
5. **Predição:** Escolha do melhor modelo para prever novos dados e análise de suas métricas de erro e acerto.

---

##  Módulos do Projeto

O código foi dividido em 5 arquivos principais, cada um com uma responsabilidade única:

### 1. `utils.py` 

Atua como o **núcleo de dependências** do projeto. Em vez de poluir os outros arquivos com dezenas de importações, todas as bibliotecas (`pandas`, `matplotlib`, módulos do `sklearn`) são importadas aqui. Os outros scripts apenas importam tudo de `utils`, deixando o código incrivelmente limpo.

---

### 2. `summarizeDataset.py` 

Responsável pela **Análise Exploratória Inicial**.

- Carrega os dados via CSV.
- Imprime o formato do dataset (shape).
- Exibe as primeiras 20 linhas.
- Gera um resumo estatístico (`describe()`).
- Agrupa e conta a quantidade de amostras para cada classe de flor Iris.

---

### 3. `dataVisualization.py` 

Focado em **entender os dados visualmente**. Ele gera três tipos de gráficos essenciais:

- **Boxplots:** Para visualizar a distribuição e identificar *outliers* em cada atributo.
- **Histogramas:** Para entender a distribuição de frequência de cada variável.
- **Scatter Matrix (Matriz de Dispersão):** Para analisar a correlação entre os diferentes pares de atributos.

---

### 4. `evaluateAlgorithms.py` 

O coração analítico do projeto. Aqui ocorre a **batalha dos algoritmos**:

- Separa os dados de entrada (`X`) e as classes (`Y`).
- Divide o dataset separando 20% para validação.
- Testa **6 algoritmos diferentes**:

  - Regressão Logística (LR)
  - Análise Discriminante Linear (LDA)
  - K-Nearest Neighbors (KNN)
  - Árvore de Decisão (CART)
  - Naive Bayes (NB)
  - Support Vector Machine (SVM)

- Utiliza Validação Cruzada Estratificada para garantir resultados consistentes.
- Exibe um **Boxplot** comparando a acurácia de todos os modelos.

---

### 5. `makePredictions.py` 

O módulo de **conclusão e predição**. Com base na avaliação anterior, o **SVM (Support Vector Classifier)** foi escolhido.

Este script:

- Treina o modelo SVC com 80% dos dados.
- Faz predições usando os 20% de dados de validação.
- Imprime as métricas finais:

  - **Acurácia**
  - **Matriz de Confusão**
  - **Relatório de Classificação** (Precision, Recall e F1-Score)

---

##  Implementações e Técnicas Utilizadas

- **Separação de Dados (Train-Test Split):** Foi implementada uma divisão onde 80% dos dados são usados para treinar o modelo e 20% (`test_size=0.20`) são estritamente reservados para testes cegos. Fixei o `random_state=1` para garantir a reprodutibilidade.

- **Validação Cruzada Estratificada (StratifiedKFold):** Configurei 10 divisões (`n_splits=10`) para treinar cada modelo 9 vezes e testar 1 vez em diferentes subconjuntos, garantindo que a avaliação não seja enviesada por uma divisão de sorte.

- **Métricas Avançadas:** Além da acurácia simples, implementei o `confusion_matrix` para visualizar os falsos positivos/negativos e o `classification_report` para obter uma visão detalhada do recall e F1-score de cada classe isoladamente.

- **Arquitetura Modular:** O isolamento das importações (`utils.py`) e das responsabilidades por script torna o código facilmente escalável para datasets maiores no futuro.

---

## Como Rodar o Projeto

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/predicting-iris.git
cd predicting-iris
```

2. Instale as dependências necessárias:

```bash
pip install pandas matplotlib scikit-learn
```

3. Execute os módulos na ordem que preferir. Para ver os resultados finais das predições:

```bash
python makePredictions.py
```

## Referência

Este projeto foi desenvolvido com base no tutorial:

- https://machinelearningmastery.com/machine-learning-in-python-step-by-step/

O objetivo principal foi estudar conceitos fundamentais de Machine Learning utilizando Python e Scikit-Learn.
