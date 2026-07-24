import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report

# X = uso mensal, suporte acionado, tempo de contrato, atraso
X = np.array([[10,0,24,0],[3,2,4,1],[8,1,18,0],
              [1,5,2,2],[7,0,20,0],[2,3,5,1]])
y = np.array([0,1,0,1,0,1])  # 1 = cancelou

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.33, random_state=42)

# Pipeline organiza escala + modelo em um único fluxo
pipeline = Pipeline([("scaler", StandardScaler()), ("model", LogisticRegression())])
pipeline.fit(X_train, y_train)
y_pred = pipeline.predict(X_test)

print(classification_report(y_test, y_pred))


# ============================================================
# OBJETIVO DO PROGRAMA
# ============================================================
# Este programa cria um modelo de Machine Learning capaz de
# prever se um cliente irá cancelar (churn) ou permanecer
# utilizando um serviço.
#
# O problema é de classificação binária:
# 0 = Cliente não cancelou.
# 1 = Cliente cancelou.
#
# Fluxo do processo:
# Dados → Treino/Teste → Padronização → Modelo →
# Previsão → Avaliação.
# ============================================================


# Importa o NumPy, biblioteca utilizada para criar e manipular
# vetores e matrizes que armazenam os dados.


# Importa a função que divide os dados em conjuntos de treino
# e teste. O conjunto de treino ensina o modelo, enquanto o
# conjunto de teste verifica se ele realmente aprendeu.


# Importa o Pipeline, que organiza todas as etapas do Machine
# Learning em um único fluxo, facilitando o treinamento e as
# previsões.


# Importa o StandardScaler, responsável por padronizar os
# valores das variáveis.
#
# Como cada característica pode possuir escalas diferentes,
# a padronização evita que variáveis com números maiores
# tenham influência excessiva sobre o modelo.


# Importa o algoritmo Regressão Logística.
#
# Apesar do nome, é um algoritmo utilizado para problemas de
# classificação, estimando a probabilidade de um cliente
# pertencer à classe "cancelou" ou "não cancelou".


# Importa a função que gera um relatório contendo métricas de
# desempenho do modelo.


# ============================================================
# CONJUNTO DE DADOS
# ============================================================
# Cada linha representa um cliente.
#
# Cada coluna representa uma característica:
#
# Coluna 0 → Uso mensal
# Coluna 1 → Quantidade de vezes que acionou o suporte
# Coluna 2 → Tempo de contrato
# Coluna 3 → Quantidade de atrasos
#
# Essas características serão utilizadas pelo algoritmo para
# identificar padrões relacionados ao cancelamento.


# Vetor de saída (rótulos).
#
# Cada posição corresponde ao cliente da mesma linha em X.
#
# 0 = Cliente permaneceu.
# 1 = Cliente cancelou.


# ============================================================
# DIVISÃO ENTRE TREINO E TESTE
# ============================================================
# Os dados são separados em dois conjuntos:
#
# X_train e y_train:
# Utilizados para ensinar o algoritmo.
#
# X_test e y_test:
# Utilizados para avaliar se o modelo consegue fazer boas
# previsões em dados que nunca viu.
#
# test_size = 0.33
# Aproximadamente 33% dos registros serão utilizados para
# teste.
#
# random_state = 42
# Garante que a divisão dos dados seja sempre a mesma, tornando
# os resultados reproduzíveis.


# ============================================================
# PIPELINE
# ============================================================
# O Pipeline reúne várias etapas em um único processo.
#
# Fluxo executado:
#
# Dados
#   ↓
# Padronização (StandardScaler)
#   ↓
# Regressão Logística
#
# Assim, sempre que o modelo for treinado ou realizar uma
# previsão, todas essas etapas serão executadas
# automaticamente.


# ============================================================
# TREINAMENTO DO MODELO
# ============================================================
# O método fit() representa a etapa de aprendizado.
#
# O algoritmo analisa os exemplos presentes no conjunto de
# treinamento e identifica padrões que relacionam as
# características dos clientes com o cancelamento.
#
# Por exemplo:
# - Pouco tempo de contrato;
# - Muitos chamados ao suporte;
# - Muitos atrasos.
#
# Esses padrões ajudam o modelo a estimar a probabilidade de
# novos clientes cancelarem o serviço.


# ============================================================
# PREVISÃO
# ============================================================
# Após o treinamento, o modelo utiliza o método predict()
# para prever a classe dos clientes presentes no conjunto de
# teste.
#
# O resultado será um vetor contendo:
#
# 0 = Cliente não cancelará.
# 1 = Cliente cancelará.


# ============================================================
# AVALIAÇÃO DO MODELO
# ============================================================
# O classification_report compara os valores reais (y_test)
# com as previsões realizadas pelo modelo (y_pred).
#
# As principais métricas apresentadas são:
#
# Precision (Precisão):
# Entre todos os clientes que o modelo classificou como
# cancelamento, quantos realmente cancelaram.
#
# Recall (Sensibilidade):
# Entre todos os clientes que realmente cancelaram, quantos
# foram identificados corretamente pelo modelo.
#
# F1-score:
# Média harmônica entre Precision e Recall, indicando o
# equilíbrio entre essas duas métricas.
#
# Support:
# Quantidade de exemplos existentes de cada classe no conjunto
# de teste.
#
# Accuracy (Acurácia):
# Percentual total de previsões corretas realizadas pelo
# modelo.
#
# Neste exemplo a acurácia foi de 100%, porém isso ocorre
# porque o conjunto de dados é muito pequeno (apenas seis
# registros). Em aplicações reais, utiliza-se uma quantidade
# muito maior de dados para obter uma avaliação mais
# confiável.
# ============================================================
