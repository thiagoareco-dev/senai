# -*- coding: utf-8 -*-
"""
==================================================================================
PROJETO - SISTEMA INTELIGENTE DE PRECIFICAÇÃO DE IMÓVEIS
==================================================================================
Aula: Revisão de Conceitos Aplicados ao Código
Tema: Sistema Inteligente de Precificação de Imóveis utilizando Machine Learning

Este arquivo foi construído para fins DIDÁTICOS. Todo o código está
extensamente comentado, explicando cada trecho como se fosse uma apostila
de estudos, voltado para alunos iniciantes em Machine Learning.

Compatível com Python 3.10 ou superior.

Para executar:
    python precificacao_imoveis.py
==================================================================================
"""

##################################################
# MÓDULO 1
# VERIFICAÇÃO DO AMBIENTE
##################################################
#
# Antes de importarmos qualquer biblioteca externa (que não vem "de fábrica"
# com o Python), precisamos garantir que elas estejam instaladas no
# ambiente de quem for executar este script.
#
# Para isso, usamos três módulos da biblioteca padrão do Python:
#   - importlib -> permite verificar, em tempo de execução, se um módulo
#                  pode ser importado (ou seja, se ele está instalado).
#   - subprocess -> permite executar comandos do sistema operacional a
#                    partir do Python (aqui, usaremos para chamar o "pip").
#   - sys -> nos dá acesso ao interpretador Python atual (sys.executable),
#            garantindo que a instalação ocorra no MESMO Python que está
#            rodando este script (evitando instalar em outra versão/ambiente).

import importlib  # Biblioteca padrão usada para verificar se um módulo existe.
import subprocess  # Biblioteca padrão usada para executar comandos externos (ex.: pip).
import sys  # Biblioteca padrão usada para acessar informações do interpretador Python.


def verificar_e_instalar_bibliotecas():
    """
    Função responsável por verificar se todas as bibliotecas necessárias
    para este projeto estão instaladas no ambiente Python atual.

    Caso alguma biblioteca não esteja instalada, a função utiliza o pip
    (gerenciador de pacotes do Python) para instalá-la automaticamente,
    sem que o usuário precise fazer isso manualmente.

    Isso é extremamente útil em salas de aula, pois cada aluno pode ter
    um ambiente Python diferente, com bibliotecas diferentes instaladas.
    """

    # Criamos um dicionário que relaciona:
    #   chave   -> nome do módulo usado no "import" dentro do Python
    #   valor   -> nome do pacote usado para instalação via pip
    # Isso é necessário porque, em alguns casos, o nome do pacote no pip
    # é diferente do nome usado no import (por exemplo: scikit-learn -> sklearn).
    bibliotecas_necessarias = {
        "numpy": "numpy",
        "pandas": "pandas",
        "matplotlib": "matplotlib",
        "sklearn": "scikit-learn",
    }

    # Percorremos cada par (nome_do_import, nome_do_pacote_pip) do dicionário.
    for nome_import, nome_pacote_pip in bibliotecas_necessarias.items():
        try:
            # importlib.import_module tenta importar o módulo pelo nome.
            # Se a biblioteca estiver instalada, nada de errado acontece
            # e seguimos para a próxima biblioteca da lista.
            importlib.import_module(nome_import)
            print(f"[OK] Biblioteca '{nome_import}' já está instalada.")

        except ImportError:
            # Se o Python não conseguir importar o módulo, uma exceção
            # do tipo ImportError é lançada. Nesse caso, entendemos que
            # a biblioteca não está instalada e partimos para a instalação.
            print(f"[AVISO] Biblioteca '{nome_import}' não encontrada. Instalando...")

            # subprocess.check_call executa um comando no terminal e
            # aguarda ele terminar. Se o comando falhar, uma exceção é lançada.
            #
            # sys.executable garante que estamos chamando o pip do MESMO
            # Python que está executando este script (evita conflitos de
            # ambientes virtuais diferentes).
            #
            # A lista de argumentos monta o comando equivalente a:
            #   python -m pip install nome_do_pacote
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", nome_pacote_pip]
            )

            print(f"[OK] Biblioteca '{nome_import}' instalada com sucesso.")


# Chamamos a função imediatamente para garantir que, assim que o script
# for iniciado, o ambiente já esteja pronto antes de qualquer outro código
# tentar importar essas bibliotecas.
verificar_e_instalar_bibliotecas()


##################################################
# MÓDULO 2
# IMPORTAÇÃO DAS BIBLIOTECAS
##################################################
#
# Agora que garantimos que todas as bibliotecas estão instaladas, podemos
# importá-las com segurança para uso no restante do programa.

import numpy as np
# numpy (Numerical Python) é a biblioteca base para computação numérica em
# Python. Ela trabalha com "arrays" (vetores e matrizes) de forma muito mais
# rápida e eficiente do que listas comuns do Python. Usaremos numpy para
# gerar números aleatórios (dados fictícios) e para operações matemáticas.

import pandas as pd
# pandas é a biblioteca usada para manipulação de dados em formato de
# tabela, chamada de "DataFrame" (parecido com uma planilha do Excel).
# Vamos usá-la para organizar nossa base de dados de imóveis.

import matplotlib.pyplot as plt
# matplotlib é a biblioteca de visualização gráfica mais usada em Python.
# O submódulo "pyplot" nos dá funções simples para criar gráficos
# (dispersão, linhas, histogramas etc.).

from sklearn.preprocessing import PolynomialFeatures
# PolynomialFeatures é uma classe do scikit-learn (sklearn) que transforma
# as variáveis originais em novas variáveis com termos polinomiais
# (por exemplo, x -> x, x², x1*x2 etc.). Isso permite que um modelo
# LINEAR consiga capturar relações NÃO LINEARES entre os dados.

from sklearn.linear_model import LinearRegression
# LinearRegression é o modelo de Regressão Linear do scikit-learn.
# Ele tenta encontrar a melhor reta (ou hiperplano, quando há várias
# variáveis) que se ajusta aos dados, minimizando o erro entre os
# valores previstos e os valores reais.

from sklearn.model_selection import train_test_split
# train_test_split é uma função que divide nossa base de dados em duas
# partes: uma para TREINAR o modelo e outra para TESTAR o modelo.
# Isso é essencial para sabermos se o modelo realmente aprendeu de forma
# generalizada, e não apenas "decorou" os dados de treino.

from sklearn.metrics import mean_squared_error, r2_score
# mean_squared_error (MSE) calcula o erro quadrático médio entre os
# valores reais e os valores previstos pelo modelo.
# r2_score calcula o coeficiente de determinação (R²), que indica o
# quanto da variação dos dados é explicada pelo modelo (quanto mais
# próximo de 1, melhor o modelo).


##################################################
# MÓDULO 3
# CONSTRUÇÃO DA BASE DE DADOS
##################################################
#
# Como este é um projeto didático, não usaremos uma base de dados real.
# Vamos GERAR uma base de dados fictícia, mas com valores COERENTES,
# simulando imóveis reais, para que os alunos entendam como cada variável
# influencia no preço final.

def gerar_base_de_dados(quantidade_imoveis: int = 200) -> pd.DataFrame:
    """
    Gera uma base de dados fictícia de imóveis, com características
    (variáveis) que normalmente influenciam o preço de um imóvel real.

    Parâmetros
    ----------
    quantidade_imoveis : int
        Quantidade de imóveis (linhas) que serão gerados na base de dados.

    Retorna
    -------
    pd.DataFrame
        Tabela (DataFrame) contendo todos os imóveis gerados.
    """

    # Definimos uma "semente" (seed) para o gerador de números aleatórios.
    # Isso garante que, toda vez que o código for executado, os mesmos
    # números "aleatórios" sejam gerados. Isso é importante em aulas,
    # pois todos os alunos terão exatamente os mesmos resultados.
    np.random.seed(42)

    # Área construída do imóvel, em metros quadrados.
    # Geramos valores aleatórios entre 40 e 400 m², usando distribuição
    # uniforme (todos os valores dentro do intervalo têm a mesma chance).
    area_construida = np.random.uniform(40, 400, quantidade_imoveis)

    # Área do terreno. Fazemos com que o terreno seja, em média, um pouco
    # maior que a área construída (faz sentido: a casa não ocupa 100% do
    # terreno). Somamos um valor aleatório extra ao terreno.
    area_terreno = area_construida + np.random.uniform(0, 300, quantidade_imoveis)

    # Quantidade de quartos: número inteiro aleatório entre 1 e 5 (incluso).
    quartos = np.random.randint(1, 6, quantidade_imoveis)

    # Quantidade de banheiros: número inteiro aleatório entre 1 e 4.
    banheiros = np.random.randint(1, 5, quantidade_imoveis)

    # Quantidade de vagas de garagem: número inteiro aleatório entre 0 e 4.
    vagas = np.random.randint(0, 5, quantidade_imoveis)

    # Idade do imóvel, em anos: número inteiro aleatório entre 0 e 40 anos.
    idade_imovel = np.random.randint(0, 41, quantidade_imoveis)

    # Tipo do imóvel: sorteamos aleatoriamente entre "Casa" e "Apartamento".
    # np.random.choice sorteia um valor da lista para cada um dos imóveis.
    tipo_imovel = np.random.choice(["Casa", "Apartamento"], quantidade_imoveis)

    # Área de risco: valor entre 1 (baixo risco) e 5 (alto risco),
    # representando, por exemplo, risco de enchente, deslizamento etc.
    area_risco = np.random.randint(1, 6, quantidade_imoveis)

    # Estado de conservação: valor entre 1 (muito ruim) e 5 (excelente).
    estado_conservacao = np.random.randint(1, 6, quantidade_imoveis)

    # Valor do condomínio mensal, em reais. Apartamentos tendem a ter
    # condomínio mais alto que casas, então ajustamos isso mais abaixo.
    valor_condominio = np.random.uniform(0, 1500, quantidade_imoveis)

    # IPTU (Imposto Predial e Territorial Urbano), valor anual em reais.
    # Costuma ter relação com a área e o valor do imóvel; aqui usamos uma
    # base proporcional à área construída, com uma variação aleatória.
    iptu = area_construida * np.random.uniform(8, 20, quantidade_imoveis)

    # ---------------------------------------------------------------
    # Cálculo do PREÇO REAL do imóvel (variável alvo / "y").
    # ---------------------------------------------------------------
    # Vamos montar uma fórmula que combina todas as variáveis acima,
    # simulando como cada uma delas normalmente influenciaria o preço
    # de um imóvel no mundo real. Depois, adicionamos um "ruído"
    # aleatório, pois no mundo real os preços nunca seguem uma fórmula
    # perfeita (há fatores subjetivos, negociação, localização exata etc.).

    preco_base = (
        area_construida * 3500          # cada m² construído agrega valor
        + area_terreno * 500             # terreno também agrega valor, mas menos
        + quartos * 15000                # cada quarto extra agrega valor
        + banheiros * 10000              # cada banheiro extra agrega valor
        + vagas * 12000                  # cada vaga de garagem agrega valor
        - idade_imovel * 2500            # quanto mais velho, menor o valor
        + estado_conservacao * 20000     # bom estado de conservação valoriza
        - area_risco * 15000             # área de risco desvaloriza o imóvel
        - valor_condominio * 10          # condomínio alto pode reduzir atratividade
        + 50000                          # valor base mínimo (fundação do preço)
    )

    # Ajuste conforme o tipo do imóvel: casas tendem a valer um pouco mais
    # que apartamentos com as mesmas características, nesta simulação.
    ajuste_tipo = np.where(tipo_imovel == "Casa", 20000, 0)
    preco_base = preco_base + ajuste_tipo

    # Adicionamos um ruído aleatório (com distribuição normal) para simular
    # a imprevisibilidade do mundo real. O ruído tem média 0 e desvio
    # padrão de 30.000 reais.
    ruido = np.random.normal(0, 30000, quantidade_imoveis)
    preco_real = preco_base + ruido

    # Garantimos que nenhum preço fique negativo ou irreal (valor mínimo
    # de R$ 50.000,00), usando np.clip para "cortar" valores abaixo disso.
    preco_real = np.clip(preco_real, 50000, None)

    # ---------------------------------------------------------------
    # Agora montamos o DataFrame (tabela) final, juntando todas as
    # variáveis (colunas) que criamos acima.
    # ---------------------------------------------------------------
    base_dados = pd.DataFrame({
        "area_construida": area_construida,
        "area_terreno": area_terreno,
        "quartos": quartos,
        "banheiros": banheiros,
        "vagas_garagem": vagas,
        "idade_imovel": idade_imovel,
        "tipo_imovel": tipo_imovel,
        "area_risco": area_risco,
        "estado_conservacao": estado_conservacao,
        "valor_condominio": valor_condominio,
        "iptu": iptu,
        "preco_real": preco_real,
    })

    # Arredondamos algumas colunas para facilitar a leitura pelos alunos.
    base_dados["area_construida"] = base_dados["area_construida"].round(2)
    base_dados["area_terreno"] = base_dados["area_terreno"].round(2)
    base_dados["valor_condominio"] = base_dados["valor_condominio"].round(2)
    base_dados["iptu"] = base_dados["iptu"].round(2)
    base_dados["preco_real"] = base_dados["preco_real"].round(2)

    return base_dados


##################################################
# MÓDULO 4
# TRATAMENTO DOS DADOS
##################################################
#
# Modelos de Machine Learning trabalham apenas com NÚMEROS. Como a coluna
# "tipo_imovel" contém texto ("Casa" ou "Apartamento"), precisamos
# converter esse texto para valores numéricos antes de treinar o modelo.
# Esse processo é chamado de "codificação" (encoding).

def tratar_dados(base_dados: pd.DataFrame):
    """
    Realiza o tratamento da base de dados:
      1. Converte a coluna categórica "tipo_imovel" em números.
      2. Separa a base em variáveis independentes (X) e variável
         dependente/alvo (y).

    Parâmetros
    ----------
    base_dados : pd.DataFrame
        Base de dados original, ainda com a coluna "tipo_imovel" em texto.

    Retorna
    -------
    tuple(pd.DataFrame, pd.Series, pd.DataFrame)
        X (variáveis independentes), y (variável alvo) e a base_dados
        já tratada (para referência/exibição).
    """

    # Fazemos uma cópia da base original para não alterar os dados originais
    # por engano (boa prática em ciência de dados).
    base_tratada = base_dados.copy()

    # Convertemos a coluna "tipo_imovel" (texto) para números:
    #   "Casa"        -> 0
    #   "Apartamento" -> 1
    # Usamos o método .map(), que substitui cada valor da coluna conforme
    # o dicionário fornecido.
    base_tratada["tipo_imovel"] = base_tratada["tipo_imovel"].map({
        "Casa": 0,
        "Apartamento": 1,
    })

    print("\n--- Amostra da base de dados após tratamento (5 primeiras linhas) ---")
    print(base_tratada.head())

    # Separação entre X (variáveis independentes, ou "features") e
    # y (variável dependente, ou "target"/"alvo"), que é o que queremos
    # prever: o preço do imóvel.
    #
    # Usamos .drop(columns=["preco_real"]) para pegar TODAS as colunas,
    # MENOS a coluna "preco_real", que é o que queremos prever.
    X = base_tratada.drop(columns=["preco_real"])

    # y é apenas a coluna "preco_real", que é o valor que o modelo
    # deverá aprender a prever.
    y = base_tratada["preco_real"]

    print("\n--- Variáveis independentes (X) - primeiras linhas ---")
    print(X.head())

    print("\n--- Variável alvo (y) - primeiros valores ---")
    print(y.head())

    return X, y, base_tratada


##################################################
# MÓDULO 5
# REGRESSÃO LINEAR MÚLTIPLA
##################################################
#
# A Regressão Linear Múltipla é um modelo estatístico/de Machine Learning
# que tenta encontrar uma relação LINEAR entre várias variáveis
# independentes (X) e uma variável dependente (y), na forma:
#
#   y = b0 + b1*x1 + b2*x2 + ... + bn*xn
#
# Onde:
#   b0 é o "intercepto" (valor de y quando todas as variáveis são 0)
#   b1, b2, ..., bn são os "coeficientes" de cada variável

def treinar_regressao_linear(X_treino, y_treino):
    """
    Treina um modelo de Regressão Linear Múltipla utilizando os dados
    de treino fornecidos.

    Parâmetros
    ----------
    X_treino : DataFrame
        Variáveis independentes usadas para treinar o modelo.
    y_treino : Series
        Variável alvo (preço real) usada para treinar o modelo.

    Retorna
    -------
    LinearRegression
        Modelo de regressão linear já treinado.
    """

    # Criamos uma instância (objeto) do modelo de Regressão Linear.
    # Neste momento, o modelo ainda não "aprendeu" nada.
    modelo_linear = LinearRegression()

    # O método .fit() é o responsável por TREINAR o modelo. Ele analisa
    # os dados de treino (X_treino e y_treino) e calcula os melhores
    # coeficientes (b1, b2, ..., bn) e o intercepto (b0) que minimizam
    # o erro entre os valores previstos e os valores reais.
    modelo_linear.fit(X_treino, y_treino)

    # Após o treinamento, o modelo guarda os coeficientes aprendidos no
    # atributo .coef_ (um coeficiente para cada variável de entrada).
    print("\n--- Coeficientes da Regressão Linear (coef_) ---")
    for nome_coluna, coeficiente in zip(X_treino.columns, modelo_linear.coef_):
        print(f"  {nome_coluna}: {coeficiente:.2f}")

    # O atributo .intercept_ é o valor de "b0", ou seja, o valor previsto
    # de y quando todas as variáveis independentes valem 0.
    print(f"\n--- Intercepto da Regressão Linear (intercept_): {modelo_linear.intercept_:.2f} ---")

    # O método .predict() (usado mais adiante) utiliza os coeficientes e
    # o intercepto aprendidos para calcular previsões em NOVOS dados,
    # aplicando a fórmula: y = b0 + b1*x1 + b2*x2 + ... + bn*xn

    return modelo_linear


##################################################
# MÓDULO 6
# REGRESSÃO POLINOMIAL
##################################################
#
# Nem sempre a relação entre as variáveis e o preço é perfeitamente
# linear. A Regressão Polinomial permite capturar relações mais
# complexas, criando novas variáveis a partir de combinações e potências
# das variáveis originais (por exemplo: x², x1*x2, etc.), e depois
# aplicando uma regressão linear sobre essas novas variáveis.

def treinar_regressao_polinomial(X_treino, y_treino, X_teste, grau: int = 2):
    """
    Aplica a transformação polinomial nas variáveis e treina um novo
    modelo de regressão linear sobre essas variáveis transformadas.

    Parâmetros
    ----------
    X_treino : DataFrame
        Variáveis independentes de treino (ainda na forma original).
    y_treino : Series
        Variável alvo de treino.
    X_teste : DataFrame
        Variáveis independentes de teste (ainda na forma original).
    grau : int
        Grau do polinômio a ser utilizado (neste projeto, usamos 2).

    Retorna
    -------
    tuple(LinearRegression, PolynomialFeatures, array, array)
        O modelo treinado, o transformador polinomial, e os conjuntos
        de X de treino e teste já transformados.
    """

    # Criamos o transformador PolynomialFeatures, definindo o grau do
    # polinômio. Com grau=2, cada variável original x passa a gerar
    # termos como x² e também combinações entre pares de variáveis
    # (por exemplo: area_construida * quartos).
    transformador_polinomial = PolynomialFeatures(degree=grau)

    # O método .fit_transform() faz DUAS coisas de uma vez:
    #   1. "fit"       -> aprende quais transformações precisam ser feitas
    #                      com base nas colunas de X_treino.
    #   2. "transform" -> aplica de fato essas transformações, retornando
    #                      um novo conjunto de dados com as colunas extras.
    # Usamos fit_transform APENAS no conjunto de TREINO.
    X_treino_polinomial = transformador_polinomial.fit_transform(X_treino)

    # No conjunto de TESTE, usamos apenas .transform() (sem o "fit"),
    # pois o transformador já "aprendeu" quais transformações aplicar
    # a partir do conjunto de treino. Isso evita "vazamento de dados"
    # (data leakage) entre treino e teste.
    X_teste_polinomial = transformador_polinomial.transform(X_teste)

    # Criamos um novo modelo de Regressão Linear, que será treinado
    # sobre as variáveis JÁ TRANSFORMADAS (polinomiais).
    modelo_polinomial = LinearRegression()

    # Treinamos o modelo normalmente, mas agora com as variáveis
    # polinomiais no lugar das variáveis originais.
    modelo_polinomial.fit(X_treino_polinomial, y_treino)

    print(f"\n--- Regressão Polinomial (grau={grau}) treinada com sucesso ---")
    print(f"Quantidade de variáveis originais: {X_treino.shape[1]}")
    print(f"Quantidade de variáveis após transformação polinomial: {X_treino_polinomial.shape[1]}")

    return modelo_polinomial, transformador_polinomial, X_treino_polinomial, X_teste_polinomial


##################################################
# MÓDULO 7
# AVALIAÇÃO
##################################################
#
# Depois de treinar um modelo, é fundamental AVALIAR o quão bem ele está
# performando. Para isso, usamos métricas estatísticas que comparam os
# valores previstos pelo modelo com os valores reais (que o modelo NÃO
# viu durante o treinamento, ou seja, os dados de teste).

def avaliar_modelo(nome_modelo: str, y_real, y_previsto):
    """
    Calcula e exibe as principais métricas de avaliação de um modelo de
    regressão: R², MSE e RMSE.

    Parâmetros
    ----------
    nome_modelo : str
        Nome do modelo (usado apenas para exibição no relatório).
    y_real : array-like
        Valores reais (verdadeiros) do preço dos imóveis.
    y_previsto : array-like
        Valores previstos pelo modelo.

    Retorna
    -------
    dict
        Dicionário contendo as métricas calculadas (r2, mse, rmse).
    """

    # R² (coeficiente de determinação): mede o quanto da variação dos
    # dados reais é "explicada" pelo modelo. Varia, em geral, de 0 a 1
    # (podendo ser negativo em modelos muito ruins). Quanto mais próximo
    # de 1, melhor o modelo está explicando os dados.
    r2 = r2_score(y_real, y_previsto)

    # MSE (Erro Quadrático Médio - Mean Squared Error): calcula a média
    # das diferenças ao quadrado entre valores reais e previstos.
    # Elevamos ao quadrado para que erros positivos e negativos não se
    # cancelem, e também para penalizar mais fortemente erros grandes.
    mse = mean_squared_error(y_real, y_previsto)

    # RMSE (Raiz do Erro Quadrático Médio - Root Mean Squared Error):
    # é simplesmente a raiz quadrada do MSE. A vantagem do RMSE é que
    # ele volta para a mesma "unidade" da variável original (reais, no
    # nosso caso), facilitando a interpretação do erro.
    rmse = np.sqrt(mse)

    print(f"\n--- Avaliação do modelo: {nome_modelo} ---")
    print(f"R²   (quanto mais próximo de 1, melhor): {r2:.4f}")
    print(f"MSE  (erro quadrático médio):            {mse:,.2f}")
    print(f"RMSE (raiz do erro quadrático médio):    R$ {rmse:,.2f}")

    return {"r2": r2, "mse": mse, "rmse": rmse}


##################################################
# MÓDULO 8
# ENTRADA DE DADOS
##################################################
#
# Neste módulo, coletamos os dados de um imóvel diretamente do usuário,
# via terminal, para que o modelo treinado possa gerar uma previsão de
# preço para esse imóvel específico.

def solicitar_numero(mensagem: str, tipo=float, minimo=None, maximo=None):
    """
    Função auxiliar que solicita um número ao usuário via terminal,
    validando a entrada até que um valor correto seja informado.

    Parâmetros
    ----------
    mensagem : str
        Texto exibido ao usuário solicitando o valor.
    tipo : type
        Tipo esperado do valor (float ou int).
    minimo : float ou int, opcional
        Valor mínimo aceito (inclusive).
    maximo : float ou int, opcional
        Valor máximo aceito (inclusive).

    Retorna
    -------
    float ou int
        Valor validado informado pelo usuário.
    """

    # Usamos um laço "while True" para repetir a pergunta até que o
    # usuário informe um valor válido.
    while True:
        entrada_usuario = input(mensagem).strip()  # .strip() remove espaços extras

        try:
            # Tentamos converter a entrada do usuário para o tipo desejado
            # (int ou float). Se a conversão falhar, cai no "except".
            valor_convertido = tipo(entrada_usuario)

            # Verificamos se o valor está dentro do intervalo permitido
            # (quando um mínimo e/ou máximo forem informados).
            if minimo is not None and valor_convertido < minimo:
                print(f"  [ERRO] O valor deve ser maior ou igual a {minimo}. Tente novamente.")
                continue

            if maximo is not None and valor_convertido > maximo:
                print(f"  [ERRO] O valor deve ser menor ou igual a {maximo}. Tente novamente.")
                continue

            # Se passou por todas as validações, retornamos o valor.
            return valor_convertido

        except ValueError:
            # ValueError ocorre quando, por exemplo, o usuário digita
            # "abc" ao invés de um número.
            print("  [ERRO] Valor inválido. Digite um número válido.")


def solicitar_tipo_imovel() -> int:
    """
    Solicita ao usuário o tipo do imóvel (Casa ou Apartamento) e retorna
    o valor já convertido para número, seguindo o mesmo padrão usado no
    treinamento do modelo (Casa=0, Apartamento=1).

    Retorna
    -------
    int
        0 para Casa, 1 para Apartamento.
    """

    while True:
        entrada_usuario = input("Tipo do imóvel (Casa/Apartamento): ").strip().lower()

        if entrada_usuario == "casa":
            return 0
        elif entrada_usuario == "apartamento":
            return 1
        else:
            print("  [ERRO] Digite 'Casa' ou 'Apartamento'.")


def coletar_dados_do_usuario() -> dict:
    """
    Coleta, via terminal, todas as características do imóvel que o
    usuário deseja precificar, validando cada entrada.

    Retorna
    -------
    dict
        Dicionário contendo todos os dados do imóvel informados pelo
        usuário, já tratados e prontos para uso no modelo.
    """

    print("\n============================================================")
    print(" ENTRADA DE DADOS DO IMÓVEL A SER AVALIADO")
    print("============================================================")

    # Solicitamos cada uma das variáveis, uma por uma, aplicando faixas
    # de valores coerentes com o mundo real (evitando valores absurdos).
    area_construida = solicitar_numero(
        "Área construída (em m²): ", tipo=float, minimo=10, maximo=2000
    )
    area_terreno = solicitar_numero(
        "Área do terreno (em m²): ", tipo=float, minimo=10, maximo=5000
    )
    quartos = solicitar_numero(
        "Quantidade de quartos: ", tipo=int, minimo=0, maximo=20
    )
    banheiros = solicitar_numero(
        "Quantidade de banheiros: ", tipo=int, minimo=0, maximo=20
    )
    vagas_garagem = solicitar_numero(
        "Quantidade de vagas de garagem: ", tipo=int, minimo=0, maximo=20
    )
    idade_imovel = solicitar_numero(
        "Idade do imóvel (em anos): ", tipo=int, minimo=0, maximo=200
    )
    tipo_imovel = solicitar_tipo_imovel()
    area_risco = solicitar_numero(
        "Área de risco (1=baixo risco a 5=alto risco): ", tipo=int, minimo=1, maximo=5
    )
    estado_conservacao = solicitar_numero(
        "Estado de conservação (1=péssimo a 5=excelente): ", tipo=int, minimo=1, maximo=5
    )
    valor_condominio = solicitar_numero(
        "Valor do condomínio mensal (R$): ", tipo=float, minimo=0, maximo=20000
    )
    iptu = solicitar_numero(
        "Valor do IPTU anual (R$): ", tipo=float, minimo=0, maximo=200000
    )

    # Retornamos um dicionário com todos os dados coletados, usando as
    # MESMAS chaves (nomes de colunas) que usamos no treinamento do
    # modelo. Isso é fundamental para que a previsão funcione corretamente.
    dados_imovel = {
        "area_construida": area_construida,
        "area_terreno": area_terreno,
        "quartos": quartos,
        "banheiros": banheiros,
        "vagas_garagem": vagas_garagem,
        "idade_imovel": idade_imovel,
        "tipo_imovel": tipo_imovel,
        "area_risco": area_risco,
        "estado_conservacao": estado_conservacao,
        "valor_condominio": valor_condominio,
        "iptu": iptu,
    }

    return dados_imovel


##################################################
# MÓDULO 9
# PREDIÇÃO
##################################################
#
# Com os dados do imóvel já coletados e validados, utilizamos o modelo
# treinado (neste projeto, o modelo POLINOMIAL, por geralmente apresentar
# melhor desempenho) para calcular o preço previsto do imóvel.

def prever_preco_imovel(
    dados_imovel: dict,
    colunas_x: list,
    transformador_polinomial: PolynomialFeatures,
    modelo_polinomial: LinearRegression,
) -> float:
    """
    Realiza a predição do preço de um imóvel com base nos dados
    informados pelo usuário, utilizando o modelo de regressão polinomial.

    Parâmetros
    ----------
    dados_imovel : dict
        Dicionário com as características do imóvel informadas pelo usuário.
    colunas_x : list
        Lista com o nome (e ordem) das colunas usadas no treinamento,
        garantindo que a ordem das variáveis seja respeitada na predição.
    transformador_polinomial : PolynomialFeatures
        Transformador polinomial já treinado (fit) na etapa de treino.
    modelo_polinomial : LinearRegression
        Modelo de regressão polinomial já treinado.

    Retorna
    -------
    float
        Valor previsto do imóvel, em reais.
    """

    # Criamos um DataFrame com uma única linha, contendo os dados do
    # imóvel informado pelo usuário. Usamos "colunas_x" para garantir que
    # a ORDEM das colunas seja exatamente a mesma usada no treinamento
    # (isso é crucial, pois o modelo espera as variáveis sempre na mesma
    # ordem em que foi treinado).
    novo_imovel_df = pd.DataFrame([dados_imovel])[colunas_x]

    # Aplicamos a MESMA transformação polinomial usada no treinamento.
    # Aqui usamos apenas .transform() (sem "fit"), pois o transformador
    # já foi "ensinado" durante o treinamento do modelo.
    novo_imovel_polinomial = transformador_polinomial.transform(novo_imovel_df)

    # Usamos o modelo já treinado para prever o preço, chamando .predict().
    # O resultado é um array (mesmo contendo um único valor), por isso
    # acessamos a posição [0] para obter apenas o número.
    preco_previsto = modelo_polinomial.predict(novo_imovel_polinomial)[0]

    # Garantimos que o preço previsto não seja negativo (o que não faria
    # sentido no mundo real).
    preco_previsto = max(preco_previsto, 0)

    return preco_previsto


def formatar_valor_em_reais(valor: float) -> str:
    """
    Formata um valor numérico no padrão monetário brasileiro
    (R$ 1.234.567,89).

    Parâmetros
    ----------
    valor : float
        Valor numérico a ser formatado.

    Retorna
    -------
    str
        Texto formatado no padrão monetário brasileiro.
    """

    # O formato padrão do Python usa vírgula para milhar e ponto para
    # decimal (ex.: 1,234,567.89). Para o padrão brasileiro, precisamos
    # INVERTER isso: ponto para milhar e vírgula para decimal.
    #
    # Passo 1: formatamos o número no padrão americano.
    valor_formatado_americano = f"{valor:,.2f}"

    # Passo 2: trocamos temporariamente a vírgula por um marcador único.
    valor_formatado = valor_formatado_americano.replace(",", "X")
    # Passo 3: trocamos o ponto decimal por vírgula.
    valor_formatado = valor_formatado.replace(".", ",")
    # Passo 4: trocamos o marcador único (antigo separador de milhar) por ponto.
    valor_formatado = valor_formatado.replace("X", ".")

    return f"R$ {valor_formatado}"


##################################################
# MÓDULO 10
# CLASSIFICAÇÃO
##################################################
#
# Depois de prever o preço do imóvel através da regressão, aplicamos uma
# REGRA DE NEGÓCIO simples para classificar o imóvel em uma categoria de
# mercado. É importante destacar aos alunos que esta classificação NÃO
# faz parte do modelo de Machine Learning em si: é apenas uma regra
# (if/elif/else) aplicada MANUALMENTE sobre o resultado da previsão.

def classificar_imovel(preco_previsto: float) -> str:
    """
    Classifica o imóvel em uma categoria de mercado, com base no preço
    previsto pelo modelo de regressão.

    IMPORTANTE (para fins didáticos): esta função NÃO utiliza nenhum
    algoritmo de Machine Learning. Trata-se de uma simples REGRA DE
    NEGÓCIO (uma cadeia de condicionais if/elif/else), aplicada de forma
    determinística sobre o valor numérico já previsto pela regressão.
    Ou seja, a classificação é apenas uma etapa de PÓS-PROCESSAMENTO.

    Parâmetros
    ----------
    preco_previsto : float
        Valor previsto do imóvel, em reais.

    Retorna
    -------
    str
        Categoria de mercado do imóvel.
    """

    if preco_previsto <= 300_000:
        return "Econômico"
    elif preco_previsto <= 600_000:
        return "Intermediário"
    elif preco_previsto <= 1_000_000:
        return "Alto Padrão"
    else:
        return "Luxo"


##################################################
# MÓDULO 11
# VISUALIZAÇÃO
##################################################
#
# Gráficos são fundamentais em Machine Learning para entendermos, de
# forma visual, o quão bem o nosso modelo está performando. Aqui vamos
# gerar um gráfico de dispersão comparando os valores REAIS com os
# valores PREVISTOS pelo modelo, além de uma linha de tendência ideal
# (onde previsto = real).

def gerar_graficos_comparativos(y_real, y_previsto_linear, y_previsto_polinomial):
    """
    Gera gráficos de dispersão comparando os valores reais dos imóveis
    (conjunto de teste) com os valores previstos pelos modelos de
    regressão linear e polinomial.

    Parâmetros
    ----------
    y_real : array-like
        Valores reais (verdadeiros) do preço dos imóveis no conjunto de teste.
    y_previsto_linear : array-like
        Valores previstos pelo modelo de regressão linear.
    y_previsto_polinomial : array-like
        Valores previstos pelo modelo de regressão polinomial.
    """

    # Criamos uma figura com dois subgráficos (1 linha, 2 colunas), para
    # exibir a Regressão Linear e a Regressão Polinomial lado a lado.
    figura, eixos = plt.subplots(1, 2, figsize=(14, 6))

    # --------------------------------------------------------------
    # Gráfico 1: Regressão Linear -> Real x Previsto
    # --------------------------------------------------------------
    eixos[0].scatter(y_real, y_previsto_linear, alpha=0.6, color="steelblue", label="Imóveis (teste)")

    # Linha de tendência ideal: representa o cenário perfeito, onde o
    # valor previsto é EXATAMENTE igual ao valor real (previsto = real).
    valor_minimo = min(y_real.min(), y_previsto_linear.min())
    valor_maximo = max(y_real.max(), y_previsto_linear.max())
    eixos[0].plot(
        [valor_minimo, valor_maximo],
        [valor_minimo, valor_maximo],
        color="red",
        linestyle="--",
        label="Linha ideal (previsto = real)",
    )

    eixos[0].set_title("Regressão Linear Múltipla")
    eixos[0].set_xlabel("Preço Real (R$)")
    eixos[0].set_ylabel("Preço Previsto (R$)")
    eixos[0].legend()
    eixos[0].grid(True, linestyle=":", alpha=0.5)

    # --------------------------------------------------------------
    # Gráfico 2: Regressão Polinomial -> Real x Previsto
    # --------------------------------------------------------------
    eixos[1].scatter(y_real, y_previsto_polinomial, alpha=0.6, color="seagreen", label="Imóveis (teste)")

    valor_minimo_poly = min(y_real.min(), y_previsto_polinomial.min())
    valor_maximo_poly = max(y_real.max(), y_previsto_polinomial.max())
    eixos[1].plot(
        [valor_minimo_poly, valor_maximo_poly],
        [valor_minimo_poly, valor_maximo_poly],
        color="red",
        linestyle="--",
        label="Linha ideal (previsto = real)",
    )

    eixos[1].set_title("Regressão Polinomial (grau 2)")
    eixos[1].set_xlabel("Preço Real (R$)")
    eixos[1].set_ylabel("Preço Previsto (R$)")
    eixos[1].legend()
    eixos[1].grid(True, linestyle=":", alpha=0.5)

    # Ajusta automaticamente os espaçamentos entre os subgráficos, para
    # que os títulos e rótulos não fiquem sobrepostos.
    plt.tight_layout()

    # plt.show() abre uma janela exibindo o(s) gráfico(s) gerado(s).
    # Em ambientes sem interface gráfica (ex.: alguns servidores), essa
    # linha pode não exibir nada visualmente, mas não gera erro.
    print("\n[INFO] Exibindo gráficos comparativos (Real x Previsto)...")
    plt.show()


##################################################
# MÓDULO 12
# CONCLUSÃO
##################################################
#
# Por fim, exibimos um RELATÓRIO FINAL completo, reunindo todas as
# informações do processo: os dados informados pelo usuário, o valor
# previsto, a categoria do imóvel e os principais indicadores do modelo.

def exibir_relatorio_final(
    dados_imovel: dict,
    preco_previsto: float,
    categoria: str,
    metricas_linear: dict,
    metricas_polinomial: dict,
):
    """
    Exibe, de forma organizada, um relatório final com todas as
    informações relevantes do processo de precificação.

    Parâmetros
    ----------
    dados_imovel : dict
        Dados do imóvel informados pelo usuário.
    preco_previsto : float
        Valor previsto do imóvel, em reais.
    categoria : str
        Categoria de mercado do imóvel (Econômico, Intermediário, etc.).
    metricas_linear : dict
        Métricas de avaliação do modelo de Regressão Linear.
    metricas_polinomial : dict
        Métricas de avaliação do modelo de Regressão Polinomial.
    """

    # Dicionário auxiliar apenas para exibir o tipo do imóvel de forma
    # legível (0 -> "Casa", 1 -> "Apartamento"), já que internamente ele
    # está representado como número.
    tipo_legivel = "Casa" if dados_imovel["tipo_imovel"] == 0 else "Apartamento"

    print("\n============================================================")
    print(" RELATÓRIO FINAL - SISTEMA INTELIGENTE DE PRECIFICAÇÃO")
    print("============================================================")

    print("\n>> DADOS INFORMADOS PELO USUÁRIO")
    print(f"   Área construída........: {dados_imovel['area_construida']} m²")
    print(f"   Área do terreno.........: {dados_imovel['area_terreno']} m²")
    print(f"   Quartos.................: {dados_imovel['quartos']}")
    print(f"   Banheiros...............: {dados_imovel['banheiros']}")
    print(f"   Vagas de garagem........: {dados_imovel['vagas_garagem']}")
    print(f"   Idade do imóvel.........: {dados_imovel['idade_imovel']} anos")
    print(f"   Tipo do imóvel..........: {tipo_legivel}")
    print(f"   Área de risco (1-5).....: {dados_imovel['area_risco']}")
    print(f"   Estado de conservação...: {dados_imovel['estado_conservacao']}")
    print(f"   Condomínio (mensal).....: {formatar_valor_em_reais(dados_imovel['valor_condominio'])}")
    print(f"   IPTU (anual)............: {formatar_valor_em_reais(dados_imovel['iptu'])}")

    print("\n>> RESULTADO DA PREVISÃO")
    print(f"   Valor previsto do imóvel: {formatar_valor_em_reais(preco_previsto)}")
    print(f"   Categoria de mercado....: {categoria}")

    print("\n>> INDICADORES DO MODELO - REGRESSÃO LINEAR")
    print(f"   R²....: {metricas_linear['r2']:.4f}")
    print(f"   MSE...: {metricas_linear['mse']:,.2f}")
    print(f"   RMSE..: {formatar_valor_em_reais(metricas_linear['rmse'])}")

    print("\n>> INDICADORES DO MODELO - REGRESSÃO POLINOMIAL (grau 2)")
    print(f"   R²....: {metricas_polinomial['r2']:.4f}")
    print(f"   MSE...: {metricas_polinomial['mse']:,.2f}")
    print(f"   RMSE..: {formatar_valor_em_reais(metricas_polinomial['rmse'])}")

    print("\n============================================================")
    print(" FIM DO RELATÓRIO")
    print("============================================================\n")


##################################################
# FUNÇÃO PRINCIPAL (ORQUESTRAÇÃO DE TODOS OS MÓDULOS)
##################################################
#
# A função main() é responsável por CHAMAR, na ordem correta, todas as
# funções criadas nos módulos anteriores, formando o fluxo completo do
# programa: da geração dos dados até a exibição do relatório final.

def main():
    """
    Função principal do programa. Orquestra a execução de todos os
    módulos, na ordem correta, do início ao fim do processo.
    """

    print("============================================================")
    print(" SISTEMA INTELIGENTE DE PRECIFICAÇÃO DE IMÓVEIS COM ML")
    print("============================================================")

    # ---------------------------------------------------------------
    # MÓDULO 3: Construção da base de dados
    # ---------------------------------------------------------------
    print("\n[ETAPA 1] Gerando base de dados fictícia de imóveis...")
    base_dados = gerar_base_de_dados(quantidade_imoveis=200)
    print(f"Base de dados gerada com {len(base_dados)} imóveis.")
    print(base_dados.head())

    # ---------------------------------------------------------------
    # MÓDULO 4: Tratamento dos dados
    # ---------------------------------------------------------------
    print("\n[ETAPA 2] Tratando os dados (conversão de variáveis categóricas)...")
    X, y, base_tratada = tratar_dados(base_dados)

    # Dividimos os dados em treino (80%) e teste (20%). O parâmetro
    # random_state garante que a divisão seja sempre a mesma a cada
    # execução (reprodutibilidade), assim como fizemos com np.random.seed.
    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print(f"\nTotal de imóveis para treino: {len(X_treino)}")
    print(f"Total de imóveis para teste : {len(X_teste)}")

    # ---------------------------------------------------------------
    # MÓDULO 5: Regressão Linear Múltipla
    # ---------------------------------------------------------------
    print("\n[ETAPA 3] Treinando modelo de Regressão Linear Múltipla...")
    modelo_linear = treinar_regressao_linear(X_treino, y_treino)

    # Geramos as previsões do modelo linear sobre o conjunto de TESTE
    # (dados que o modelo nunca viu durante o treinamento).
    y_previsto_linear = modelo_linear.predict(X_teste)

    # ---------------------------------------------------------------
    # MÓDULO 6: Regressão Polinomial
    # ---------------------------------------------------------------
    print("\n[ETAPA 4] Treinando modelo de Regressão Polinomial (grau=2)...")
    (
        modelo_polinomial,
        transformador_polinomial,
        X_treino_polinomial,
        X_teste_polinomial,
    ) = treinar_regressao_polinomial(X_treino, y_treino, X_teste, grau=2)

    # Geramos as previsões do modelo polinomial sobre o conjunto de teste
    # (já transformado com PolynomialFeatures).
    y_previsto_polinomial = modelo_polinomial.predict(X_teste_polinomial)

    # ---------------------------------------------------------------
    # MÓDULO 7: Avaliação dos modelos
    # ---------------------------------------------------------------
    print("\n[ETAPA 5] Avaliando o desempenho dos modelos...")
    metricas_linear = avaliar_modelo("Regressão Linear Múltipla", y_teste, y_previsto_linear)
    metricas_polinomial = avaliar_modelo("Regressão Polinomial (grau 2)", y_teste, y_previsto_polinomial)

    # Comparação simples entre os dois modelos, com base no R².
    print("\n--- Comparação entre os modelos (com base no R²) ---")
    if metricas_polinomial["r2"] > metricas_linear["r2"]:
        print("A Regressão Polinomial apresentou desempenho SUPERIOR à Regressão Linear.")
    elif metricas_polinomial["r2"] < metricas_linear["r2"]:
        print("A Regressão Linear apresentou desempenho SUPERIOR à Regressão Polinomial.")
    else:
        print("Os dois modelos apresentaram desempenho EQUIVALENTE.")

    # ---------------------------------------------------------------
    # MÓDULO 8: Entrada de dados do usuário
    # ---------------------------------------------------------------
    print("\n[ETAPA 6] Coletando dados do imóvel que você deseja avaliar...")
    dados_imovel = coletar_dados_do_usuario()

    # ---------------------------------------------------------------
    # MÓDULO 9: Predição
    # ---------------------------------------------------------------
    print("\n[ETAPA 7] Calculando o preço previsto do imóvel...")
    # Usamos o modelo POLINOMIAL para a predição final, pois, em geral,
    # ele consegue capturar relações mais complexas entre as variáveis.
    preco_previsto = prever_preco_imovel(
        dados_imovel=dados_imovel,
        colunas_x=list(X.columns),
        transformador_polinomial=transformador_polinomial,
        modelo_polinomial=modelo_polinomial,
    )
    print(f"Valor previsto: {formatar_valor_em_reais(preco_previsto)}")

    # ---------------------------------------------------------------
    # MÓDULO 10: Classificação
    # ---------------------------------------------------------------
    print("\n[ETAPA 8] Classificando o imóvel conforme regra de negócio...")
    categoria = classificar_imovel(preco_previsto)
    print(f"Categoria de mercado: {categoria}")

    # ---------------------------------------------------------------
    # MÓDULO 11: Visualização
    # ---------------------------------------------------------------
    print("\n[ETAPA 9] Gerando gráficos comparativos (Real x Previsto)...")
    gerar_graficos_comparativos(y_teste, y_previsto_linear, y_previsto_polinomial)

    # ---------------------------------------------------------------
    # MÓDULO 12: Conclusão
    # ---------------------------------------------------------------
    exibir_relatorio_final(
        dados_imovel=dados_imovel,
        preco_previsto=preco_previsto,
        categoria=categoria,
        metricas_linear=metricas_linear,
        metricas_polinomial=metricas_polinomial,
    )


# ---------------------------------------------------------------------
# PONTO DE ENTRADA DO PROGRAMA
# ---------------------------------------------------------------------
# A verificação "if __name__ == '__main__':" é uma boa prática em Python.
# Ela garante que a função main() só será executada quando este arquivo
# for rodado DIRETAMENTE (ex.: "python precificacao_imoveis.py"), e NÃO
# quando este arquivo for apenas importado como módulo dentro de outro
# script. Isso torna o código reutilizável e mais organizado.
if __name__ == "__main__":
    main()
