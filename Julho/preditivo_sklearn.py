"""
================================================================================
  🌟 ANÁLISE PREDITIVA DE APROVAÇÃO ESCOLAR
  ================================================================================
  
  📚 O QUE É ANÁLISE PREDITIVA?
  ================================================================================
  É o processo de usar dados históricos para fazer previsões sobre eventos futuros.
  
  EXEMPLO PRÁTICO:
  - Coletamos dados de 300 alunos (horas de estudo, faltas, resultado)
  - O modelo APRENDE padrões nesses dados
  - Depois, podemos prever se um NOVO aluno vai passar ou reprovar
  
  🎯 NOSSO OBJETIVO:
  Prever se um aluno será APROVADO ou REPROVADO baseado em:
  1. Horas de estudo por dia (0 a 10h)
  2. Número de faltas (0 a 40)
  
  📋 REGRA ESPECIAL:
  - Se faltas > 10 (25% de 40) → REPROVA AUTOMATICAMENTE
  - Isso simula uma regra real de muitas escolas!
  
  ================================================================================
  🧠 O QUE É UMA ÁRVORE DE DECISÃO? (EXPLICAÇÃO DETALHADA)
  ================================================================================
  
  A ÁRVORE DE DECISÃO é um modelo de Machine Learning que funciona como um 
  "jogo de perguntas e respostas" para tomar decisões.
  
  ESTRUTURA DA ÁRVORE:
  
                      🌳 RAÍZ (NÓ INICIAL)
                           |
                    ┌──────┴──────┐
                    │  Pergunta   │   ← NÓ DE DECISÃO (pergunta)
                    │ Faltas>10?  │
                    └──────┬──────┘
                           |
              SIM          |          NÃO
              │            |            │
              ▼            |            ▼
           REPROVADO       |    ┌──────────────┐
              │            |    │  Pergunta    │   ← OUTRO NÓ
              │            |    │ Horas > 5?   │
              │            |    └──────┬───────┘
              │            |           |
              │         SIM|           |NÃO
              │            ▼           ▼
              │        APROVADO   ┌──────────┐
              │                   │ Pergunta │
              │                   │ Faltas>3?│
              │                   └────┬─────┘
              │                        |
              │              SIM       |       NÃO
              │              ▼         ▼       ▼
              │           REPROVADO  APROVADO  │
              │                                 │
              └─────────────────────────────────┘
  
  COMO FUNCIONA CADA PARTE DA ÁRVORE:
  
  1. NÓ RAÍZ (Root Node):
     - É o primeiro nó da árvore
     - Contém a pergunta mais importante
     - Divide os dados no primeiro nível
     - Exemplo: "Faltas > 10?" → divide alunos em 2 grupos
  
  2. NÓ DE DECISÃO (Decision Node):
     - Cada nó interno faz uma pergunta
     - Tem 2 ramos: SIM (esquerda) ou NÃO (direita)
     - Exemplo: "Horas de estudo > 5?"
  
  3. RAMOS (Branches):
     - Conectam os nós
     - Representam o fluxo da decisão
     - Esquerda = SIM, Direita = NÃO
  
  4. FOLHA (Leaf Node):
     - É o nó final da árvore
     - Contém a DECISÃO FINAL (APROVADO ou REPROVADO)
     - Não tem mais perguntas
  
  5. PROFUNDIDADE (Depth):
     - Número máximo de perguntas que podem ser feitas
     - Profundidade 5 = até 5 perguntas seguidas
     - Controlamos com max_depth=5
  
  6. PUREZA (Purity):
     - Mede o quão "puro" é um nó
     - Nó puro = só tem APROVADOS ou só tem REPROVADOS
     - Nó impuro = tem uma mistura dos dois
     - O modelo tenta criar nós cada vez mais puros
  
  COMO A ÁRVORE APRENDE (CRESCIMENTO):
  
  PASSO 1: Começa com TODOS os dados na raiz
  PASSO 2: Testa TODAS as perguntas possíveis
  PASSO 3: Escolhe a pergunta que MELHOR divide os dados
  PASSO 4: Cria 2 novos nós (filhos)
  PASSO 5: Repete o processo em cada nó filho
  PASSO 6: Para quando atinge profundidade máxima ou nó puro
  
  CRITÉRIO DE DIVISÃO (GINI):
  
  O GINI mede a "impureza" de um nó:
  
  GINI = 1 - (p_aprovado² + p_reprovado²)
  
  Exemplo:
  - Nó com 10 APROVADOS e 0 REPROVADOS → GINI = 0 (puro!)
  - Nó com 5 APROVADOS e 5 REPROVADOS → GINI = 0.5 (impuro)
  - Nó com 2 APROVADOS e 8 REPROVADOS → GINI = 0.32 (quase puro)
  
  O modelo escolhe a pergunta que DIMINUI MAIS o GINI!
  
  VANTAGENS DA ÁRVORE DE DECISÃO:
  ✅ Fácil de entender e explicar
  ✅ Não precisa de muitos dados
  ✅ Pode ser visualizada (desenhamos ela!)
  ✅ Lida bem com diferentes tipos de dados
  ✅ Mostra quais variáveis são mais importantes
  
  DESVANTAGENS:
  ❌ Pode "decorar" os dados (overfitting)
  ❌ Pequenas mudanças nos dados mudam muito a árvore
  ❌ Não é tão precisa quanto modelos mais complexos
  
  ================================================================================
  🚀 VAMOS CONSTRUIR NOSSA PRÓPRIA ÁRVORE DE DECISÃO!
  ================================================================================
"""

# =============================================================================
# 📦 PASSO 1: INSTALAÇÃO AUTOMÁTICA DAS BIBLIOTECAS
# =============================================================================
# 
# O QUE É UMA BIBLIOTECA?
# =============================================================================
# É um conjunto de códigos prontos que fazem tarefas específicas.
# Pense como uma "caixa de ferramentas" com funções especializadas.
# 
# POR QUE INSTALAR AUTOMATICAMENTE?
# =============================================================================
# • Alunos não precisam instalar nada manualmente
# • O código funciona em qualquer computador
# • Evita erros de "biblioteca não encontrada"

import subprocess
# 📚 BIBLIOTECA: subprocess
# =============================================================================
# FUNÇÃO: Executar comandos no terminal/sistema operacional
# PARA QUE SERVE: Instalar bibliotecas automaticamente via pip
# COMO FUNCIONA: subprocess.check_call() executa comandos como se fossem 
#                digitados no terminal
# EXEMPLO: subprocess.check_call(["pip", "install", "numpy"])
#           → Instala o numpy no computador
# 
# ⚙️ FUNÇÃO USADA: check_call()
#    • Executa um comando e espera terminar
#    • Se der erro, levanta uma exceção
#    • Útil para instalações automáticas

import sys
# 📚 BIBLIOTECA: sys
# =============================================================================
# FUNÇÃO: Acessar configurações do sistema Python
# PARA QUE SERVE: Saber onde está o Python para executar comandos
# COMO FUNCIONA: sys.executable retorna o caminho do Python atual
# EXEMPLO: sys.executable → "C:/Python39/python.exe"
# 
# ⚙️ USAMOS: sys.executable
#    • Retorna o caminho do interpretador Python
#    • Usamos para executar pip no Python correto

import importlib
# 📚 BIBLIOTECA: importlib
# =============================================================================
# FUNÇÃO: Importar módulos programaticamente (dinamicamente)
# PARA QUE SERVE: Verificar se uma biblioteca já está instalada
# COMO FUNCIONA: Tenta importar e captura erro se não encontrar
# EXEMPLO: importlib.import_module("numpy") → Tenta importar numpy
# 
# ⚙️ FUNÇÃO USADA: import_module()
#    • Tenta importar uma biblioteca
#    • Retorna o módulo se existir
#    • Levanta ImportError se não existir

def instalar_biblioteca(nome):
    """
    ============================================================================
    🔧 FUNÇÃO: instalar_biblioteca(nome)
    ============================================================================
    
    📌 O QUE FAZ:
    Verifica se uma biblioteca está instalada.
    Se não estiver, instala automaticamente.
    
    🎯 OBJETIVO:
    Tornar o código "autossuficiente" - não precisa de instalação manual.
    
    🔄 PARÂMETROS:
    nome (str): Nome da biblioteca para verificar/instalar
    
    📤 RETORNO:
    bool: True se conseguiu instalar/verificar, False se falhou
    
    🧠 COMO FUNCIONA (PASSO A PASSO):
    1. Tenta importar a biblioteca com import_module()
    2. Se conseguir → já está instalada → retorna True
    3. Se der erro (ImportError) → não está instalada
    4. Usa subprocess para executar: pip install nome
    5. Espera a instalação terminar
    6. Retorna True se deu certo
    
    💡 EXEMPLO DE USO:
    instalar_biblioteca("pandas") → Verifica e instala pandas
    """
    try:
        # TENTA IMPORTAR A BIBLIOTECA
        # =====================================================================
        # importlib.import_module() tenta "abrir" a biblioteca
        # Se conseguir, significa que já está instalada
        # Se der erro, vai para o except
        importlib.import_module(nome)
        
        # SE CHEGOU AQUI, ESTÁ INSTALADA
        print(f"✅ {nome} já está instalado")
        return True
        
    except ImportError:
        # =====================================================================
        # SE DEU ERRO, A BIBLIOTECA NÃO ESTÁ INSTALADA
        # Vamos instalar automaticamente!
        # =====================================================================
        
        print(f"📦 Instalando {nome}...")
        
        # COMANDO DE INSTALAÇÃO
        # =====================================================================
        # subprocess.check_call() executa um comando no terminal
        # [sys.executable, "-m", "pip", "install", nome]
        # 
        # sys.executable → caminho do Python (ex: "python.exe")
        # "-m" → executa um módulo
        # "pip" → módulo pip (gerenciador de pacotes)
        # "install" → comando de instalação
        # nome → nome da biblioteca a instalar
        # 
        # Exemplo completo: "python -m pip install numpy"
        subprocess.check_call([
            sys.executable,  # Python atual
            "-m",           # Executa módulo
            "pip",          # Usa o pip
            "install",      # Comando de instalação
            nome            # Nome da biblioteca
        ])
        
        print(f"✅ {nome} instalado com sucesso")
        return True

# LISTA DE BIBLIOTECAS QUE VAMOS USAR
# =============================================================================
# Cada biblioteca tem uma função específica no projeto
# Vamos explicar cada uma detalhadamente

bibliotecas = [
    "numpy",        # 📊 OPERAÇÕES NUMÉRICAS
    "pandas",       # 📋 MANIPULAÇÃO DE DADOS (Tabelas)
    "scikit-learn", # 🤖 MACHINE LEARNING (Modelos)
    "matplotlib",   # 📈 GRÁFICOS E VISUALIZAÇÕES
    "joblib"        # 💾 SALVAR/CARREGAR MODELOS
]

print("="*70)
print("🔧 VERIFICANDO E INSTALANDO BIBLIOTECAS...")
print("="*70)

# LAÇO DE REPETIÇÃO: for
# =============================================================================
# ESTRUTURA: for elemento in lista:
# 
# EXPLICAÇÃO: Itera sobre cada elemento da lista
# 
# COMO FUNCIONA:
# 1. Pega o primeiro elemento da lista ("numpy")
# 2. Executa o bloco de código com esse elemento
# 3. Pega o próximo elemento
# 4. Repete até o final da lista
# 
# PARA QUE SERVE:
# • Instalar cada biblioteca da lista
# • Não precisamos repetir o código manualmente
# 
# 💡 DICA: Sempre que precisar fazer a mesma coisa para vários itens,
#          use um loop for!

for lib in bibliotecas:
    # lib assume os valores: "numpy", "pandas", "scikit-learn"...
    # A cada iteração, chama a função para instalar a biblioteca atual
    instalar_biblioteca(lib)

# =============================================================================
# 📦 PASSO 2: IMPORTANDO AS BIBLIOTECAS (ABRINDO AS FERRAMENTAS)
# =============================================================================
# 
# DEPOIS DE INSTALAR, PRECISAMOS "IMPORTAR" PARA USAR
# Importar = carregar as funções na memória para usar no código
# 
# O QUE É CADA BIBLIOTECA?

import numpy as np
# 📚 BIBLIOTECA: numpy (Numerical Python)
# =============================================================================
# O QUE FAZ: Operações matemáticas e arrays multidimensionais
# 
# PARA QUE SERVE NO PROJETO:
# • Criar arrays de números (ex: horas_estudo = np.array([3,7,5,...]))
# • Gerar números aleatórios (np.random.uniform, np.random.randint)
# • Operações matemáticas em arrays
# 
# PRINCIPAIS FUNÇÕES QUE USAMOS:
# 
# 1. np.random.uniform(inicio, fim, quantidade)
#    ============================================
#    Cria números aleatórios com distribuição uniforme
#    EXEMPLO: np.random.uniform(0, 10, 300)
#    → Cria 300 números aleatórios entre 0 e 10
#    → Usamos para gerar as HORAS DE ESTUDO dos alunos
# 
# 2. np.random.randint(inicio, fim, quantidade)
#    ============================================
#    Cria números inteiros aleatórios
#    EXEMPLO: np.random.randint(0, 41, 300)
#    → Cria 300 números inteiros entre 0 e 40
#    → Usamos para gerar as FALTAS dos alunos
# 
# 3. np.random.random()
#    ===================
#    Gera um número aleatório entre 0 e 1
#    EXEMPLO: np.random.random() → 0.734...
#    → Usamos para decidir se o aluno passa ou não
#    → Se o número for menor que a chance, passa!
# 
# 4. np.zeros(quantidade, dtype=tipo)
#    ==================================
#    Cria um array preenchido com zeros
#    EXEMPLO: np.zeros(300, dtype=int)
#    → Cria 300 zeros (todos REPROVADOS inicialmente)
#    → Depois alteramos alguns para 1 (APROVADOS)
# 
# 5. np.array([[valor1, valor2]])
#    =============================
#    Cria um array a partir de uma lista
#    EXEMPLO: np.array([[7, 3]])
#    → Cria um array com 7 e 3
#    → Usamos para passar dados para o modelo
# 
# 💡 POR QUE USAR numpy?
#    • Muito mais rápido que listas do Python
#    • Tem funções matemáticas poderosas
#    • É a base para pandas e scikit-learn

import pandas as pd
# 📚 BIBLIOTECA: pandas (Panel Data)
# =============================================================================
# O QUE FAZ: Manipulação e análise de dados em tabelas
# 
# PARA QUE SERVE NO PROJETO:
# • Criar tabelas (DataFrames) com dados dos alunos
# • Filtrar dados (ex: alunos com >10 faltas)
# • Calcular estatísticas (média, desvio, correlação)
# • Visualizar dados em formato de tabela
# 
# PRINCIPAIS FUNÇÕES QUE USAMOS:
# 
# 1. pd.DataFrame({colunas: dados})
#    ================================
#    Cria uma tabela (DataFrame) com colunas e linhas
#    EXEMPLO: pd.DataFrame({
#        'horas_estudo': [3, 7, 5],
#        'faltas': [10, 3, 15],
#        'passou': [0, 1, 0]
#    })
#    → Cria uma tabela com 3 colunas e 3 linhas
# 
# 2. dados.head(n)
#    ==============
#    Mostra as primeiras n linhas da tabela
#    EXEMPLO: dados.head(10)
#    → Mostra os 10 primeiros alunos
#    → Útil para ver como os dados estão
# 
# 3. dados.describe()
#    =================
#    Calcula estatísticas descritivas
#    EXEMPLO: dados.describe()
#    → Mostra: média, desvio, mínimo, máximo, quartis
#    → Excelente para entender os dados
# 
# 4. dados['coluna'].mean()
#    =======================
#    Calcula a média de uma coluna
#    EXEMPLO: dados['horas_estudo'].mean()
#    → Calcula a média de horas de estudo
# 
# 5. dados[dados['coluna'] > valor]
#    ================================
#    Filtra linhas que atendem uma condição
#    EXEMPLO: dados[dados['faltas'] > 10]
#    → Retorna apenas alunos com >10 faltas
# 
# 6. dados.to_csv('arquivo.csv')
#    ============================
#    Salva a tabela em um arquivo CSV (Excel)
#    EXEMPLO: dados.to_csv('alunos.csv')
#    → Salva os dados para usar depois
# 
# 💡 POR QUE USAR pandas?
#    • Manipular tabelas é MUITO mais fácil
#    • Tem funções para filtrar, agrupar, calcular
#    • É o padrão para análise de dados em Python

from sklearn.tree import DecisionTreeClassifier
# 📚 BIBLIOTECA: scikit-learn - DecisionTreeClassifier
# =============================================================================
# O QUE FAZ: Cria e treina modelos de Árvore de Decisão
# 
# PARA QUE SERVE NO PROJETO:
# • Criar nosso modelo preditivo
# • Treinar o modelo com dados dos alunos
# • Fazer previsões para novos alunos
# 
# O QUE É UMA CLASSE CLASSIFICADORA?
# =============================================================================
# "Classifier" = Algo que classifica em categorias
# Nosso modelo classifica alunos em 2 categorias:
# • 0 = REPROVADO
# • 1 = APROVADO
# 
# PRINCIPAIS MÉTODOS:
# 
# 1. DecisionTreeClassifier(parametros)
#    ===================================
#    Cria o modelo com configurações
#    PARÂMETROS IMPORTANTES:
#    • max_depth: Profundidade máxima da árvore
#      → Número máximo de perguntas seguidas
#      → max_depth=5 significa até 5 perguntas
#      → Evita overfitting (decorar dados)
#    
#    • min_samples_split: Mínimo de amostras para dividir
#      → Se um nó tem menos que isso, para de perguntar
#      → min_samples_split=5 → precisa de 5 alunos
#    
#    • min_samples_leaf: Mínimo de amostras na folha
#      → Cada decisão final deve ter pelo menos isso
#      → min_samples_leaf=2 → pelo menos 2 alunos
#    
#    • criterion: Critério de divisão
#      → 'gini' (padrão) ou 'entropy'
#      → Gini mede pureza (quanto menor, mais puro)
#    
#    • random_state: Semente aleatória
#      → Garante resultados reproduzíveis
#      → Mesmo número = mesmos resultados sempre
# 
# 2. modelo.fit(X, y)
#    ================
#    TREINA o modelo com os dados
#    • X: Características dos alunos (entrada)
#    • y: Resultados conhecidos (saída)
#    → O modelo APRENDE os padrões
# 
# 3. modelo.predict(X)
#    ==================
#    FAZ PREVISÕES para novos dados
#    • X: Características dos novos alunos
#    → Retorna: 0 ou 1 (REPROVADO ou APROVADO)
# 
# 4. modelo.predict_proba(X)
#    ========================
#    RETORNA PROBABILIDADES
#    • X: Características dos novos alunos
#    → Retorna: [prob_reprovar, prob_passar]
#    → Exemplo: [0.23, 0.77] → 77% de chance de passar
# 
# 5. modelo.feature_importances_
#    ============================
#    RETORNA IMPORTÂNCIA DE CADA VARIÁVEL
#    → Quanto mais alto, mais importante
#    → Soma = 1.0 (100%)
# 
# 💡 POR QUE USAR ÁRVORE DE DECISÃO?
#    • Fácil de entender (cria perguntas)
#    • Podemos visualizar a árvore
#    • Não precisa de muitos dados
#    • É didático (perfeito para ensinar)

from sklearn.model_selection import train_test_split
# 📚 BIBLIOTECA: scikit-learn - train_test_split
# =============================================================================
# O QUE FAZ: Divide dados em TREINO e TESTE
# 
# PARA QUE SERVE NO PROJETO:
# • Separar 70% dos dados para treinar o modelo
# • Separar 30% para testar se o modelo aprendeu bem
# 
# POR QUE DIVIDIR OS DADOS?
# =============================================================================
# Se treinarmos e testarmos com os MESMOS dados:
# • O modelo pode "decorar" as respostas
# • Não saberemos se ele realmente APRENDEU
# • Ele pode ter um desempenho falso
# 
# DIVIDINDO OS DADOS:
# • TREINO (70%): O modelo APRENDE com esses dados
# • TESTE (30%): O modelo é AVALIADO com esses dados
#                (dados que ele NUNCA viu antes)
# 
# PARÂMETROS DA FUNÇÃO:
# train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
# 
# • X: Características (entrada)
# • y: Resultados (saída)
# • test_size=0.3: 30% para teste, 70% para treino
# • random_state=42: Semente para resultados reproduzíveis
# • stratify=y: Mantém proporção de aprovados/reprovados
# 
# RETORNO:
# X_treino, X_teste, y_treino, y_teste
# 
# • X_treino: 70% das características PARA TREINAR
# • X_teste: 30% das características PARA TESTAR
# • y_treino: 70% dos resultados PARA TREINAR
# • y_teste: 30% dos resultados PARA TESTAR
# 
# 💡 POR QUE USAR train_test_split?
#    • É a prática padrão em Machine Learning
#    • Garante que a avaliação seja justa
#    • Mostra se o modelo realmente aprendeu

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
# 📚 BIBLIOTECA: scikit-learn - Métricas de Avaliação
# =============================================================================
# O QUE FAZ: Calcula medidas para avaliar o modelo
# 
# PARA QUE SERVE NO PROJETO:
# • Saber se o modelo é bom ou ruim
# • Entender os tipos de erros que ele comete
# • Comparar diferentes modelos
# 
# 1. accuracy_score(y_verdadeiro, y_previsto)
#    ========================================
#    Calcula a PORCENTAGEM DE ACERTOS
#    
#    FÓRMULA:
#    Acurácia = (Acertos) / (Total de previsões) * 100
#    
#    EXEMPLO:
#    Se acertou 85 de 100 → Acurácia = 85%
#    
#    INTERPRETAÇÃO:
#    • > 90%: Excelente
#    • 80-90%: Muito bom
#    • 70-80%: Bom
#    • < 70%: Precisa melhorar
# 
# 2. confusion_matrix(y_verdadeiro, y_previsto)
#    ===========================================
#    Cria uma MATRIZ DE CONFUSÃO
#    
#    ESTRUTURA:
#                    PREVISÃO DO MODELO
#                  REPROVOU   APROVOU
#    REAL REPROVOU    TN         FP
#         APROVOU     FN         TP
#    
#    ONDE:
#    • TN (True Negative): Acertou que era REPROVADO
#    • TP (True Positive): Acertou que era APROVADO
#    • FP (False Positive): Errou (disse APROVADO, era REPROVADO)
#      → Também chamado de "Erro Tipo I" ou "Falso Positivo"
#      → Exemplo: O modelo disse que o aluno passaria, mas reprovou
#    • FN (False Negative): Errou (disse REPROVADO, era APROVADO)
#      → Também chamado de "Erro Tipo II" ou "Falso Negativo"
#      → Exemplo: O modelo disse que o aluno reprovaria, mas passou
#    
#    POR QUE CHAMA "MATRIZ DE CONFUSÃO"?
#    • Mostra onde o modelo se "confundiu"
#    • FPs e FNs são os "erros" do modelo
# 
# 3. classification_report(y_verdadeiro, y_previsto)
#    ================================================
#    Relatório detalhado de métricas
#    
#    MÉTRICAS CALCULADAS:
#    
#    a) PRECISION (Precisão)
#       ====================
#       Das vezes que o modelo disse APROVADO, quantas ACERTOU?
#       Fórmula: TP / (TP + FP)
#       Exemplo: Se disse que 10 passarariam, e 8 passaram → Precision = 80%
#       Quanto maior, melhor (significa menos Falsos Positivos)
#    
#    b) RECALL (Sensibilidade)
#       ======================
#       Dos alunos que APROVARAM, quantos o modelo identificou?
#       Fórmula: TP / (TP + FN)
#       Exemplo: Se 10 alunos passaram, e o modelo identificou 8 → Recall = 80%
#       Quanto maior, melhor (significa menos Falsos Negativos)
#    
#    c) F1-SCORE
#       =========
#       Média harmônica entre PRECISION e RECALL
#       Fórmula: 2 * (Precision * Recall) / (Precision + Recall)
#       É um bom equilíbrio entre as duas métricas
#       Quanto maior, melhor (mais próximo de 1.0)
#    
#    d) SUPPORT
#       ========
#       Número de exemplos em cada categoria
#       Exemplo: Support de APROVADO = 45 alunos
# 
# 💡 POR QUE USAR MÚLTIPLAS MÉTRICAS?
#    • Acurácia pode enganar se os dados são desbalanceados
#    • Exemplo: Se 90% são aprovados, acertar tudo dá 90% de acurácia
#    • Mas o modelo pode ser inútil para identificar reprovados!
#    • Precision e Recall mostram a qualidade por categoria

from sklearn import tree
# 📚 BIBLIOTECA: scikit-learn - tree
# =============================================================================
# O QUE FAZ: Funções para visualizar árvores de decisão
# 
# PARA QUE SERVE NO PROJETO:
# • Desenhar a árvore de decisão criada
# • Ver como o modelo toma decisões
# • Entender as regras que ele criou
# 
# PRINCIPAL FUNÇÃO:
# 
# tree.plot_tree(modelo, feature_names, class_names, filled, rounded)
# ===================================================================
# Desenha a árvore de decisão
# 
# PARÂMETROS:
# • modelo: O modelo treinado
# • feature_names: Nomes das variáveis (ex: ['Horas Estudo', 'Faltas'])
# • class_names: Nomes das classes (ex: ['Reprovou', 'Passou'])
# • filled=True: Pinta os nós com cores
# • rounded=True: Arredonda as bordas dos nós
# • fontsize: Tamanho da fonte
# • proportion=True: Mostra proporção de amostras
# 
# INTERPRETANDO A ÁRVORE VISUAL:
# • NÓS: Caixas com perguntas
# • CORES: Verde = mais APROVADOS, Vermelho = mais REPROVADOS
# • QUANTO MAIS ESCURO, mais pura a decisão
# • Seta esquerda = SIM, seta direita = NÃO
# 
# 💡 POR QUE VISUALIZAR A ÁRVORE?
#    • É DIDÁTICO (mostra como o modelo pensa)
#    • Ajuda a confiar no modelo (entendemos as decisões)
#    • Permite identificar problemas (ex: regras estranhas)

import matplotlib.pyplot as plt
# 📚 BIBLIOTECA: matplotlib.pyplot
# =============================================================================
# O QUE FAZ: Cria gráficos e visualizações
# 
# PARA QUE SERVE NO PROJETO:
# • Criar gráficos de dispersão (alunos x faltas)
# • Visualizar a árvore de decisão
# • Mostrar importância das variáveis
# 
# PRINCIPAIS FUNÇÕES:
# 
# 1. plt.figure(figsize=(largura, altura))
#    =====================================
#    Cria uma área para o gráfico
#    EXEMPLO: plt.figure(figsize=(12, 8))
#    → Cria gráfico com 12 polegadas de largura, 8 de altura
# 
# 2. plt.scatter(x, y, color, alpha, label, s)
#    =========================================
#    Cria um gráfico de DISPERSÃO (pontos)
#    • x: Valores no eixo X (ex: horas_estudo)
#    • y: Valores no eixo Y (ex: faltas)
#    • color: Cor dos pontos
#    • alpha: Transparência (0-1)
#    • label: Nome para a legenda
#    • s: Tamanho dos pontos
# 
# 3. plt.axhline(y, color, linestyle, linewidth, label)
#    ===================================================
#    Desenha uma LINHA HORIZONTAL
#    • y: Posição da linha (ex: 10)
#    • color: Cor da linha
#    • linestyle: Estilo (ex: '--' para tracejado)
#    • linewidth: Espessura
# 
# 4. plt.bar(x, height, color, alpha)
#    =================================
#    Cria um gráfico de BARRAS
#    • x: Posição das barras
#    • height: Altura das barras
#    • color: Cor das barras
# 
# 5. plt.text(x, y, texto, fontsize, color)
#    =======================================
#    Adiciona TEXTO no gráfico
#    • x, y: Posição do texto
#    • texto: O que escrever
#    • fontsize: Tamanho da fonte
# 
# 6. plt.xlabel(), plt.ylabel(), plt.title()
#    ========================================
#    Adiciona RÓTULOS e TÍTULO
#    • Deixam o gráfico mais informativo
# 
# 7. plt.legend()
#    ============
#    Adiciona LEGENDA (explicação das cores)
# 
# 8. plt.grid()
#    ==========
#    Adiciona GRADE (linhas de referência)
# 
# 9. plt.savefig('nome.png')
#    =======================
#    SALVA o gráfico como imagem
# 
# 10. plt.show()
#     ==========
#     MOSTRA o gráfico na tela
# 
# 💡 POR QUE USAR matplotlib?
#     • Gráficos ajudam a VER padrões nos dados
#     • Visualizar a árvore é didático
#     • Comunicar resultados é mais fácil com gráficos

import warnings
warnings.filterwarnings('ignore')
# 📚 BIBLIOTECA: warnings
# =============================================================================
# O QUE FAZ: Gerencia avisos do Python
# 
# PARA QUE SERVE NO PROJETO:
# • Ignorar avisos desnecessários
# • Deixar a saída mais limpa
# 
# warnings.filterwarnings('ignore')
# → Ignora todos os avisos
# → Útil para não poluir a saída do programa
# 
# 💡 POR QUE IGNORAR AVISOS?
#     • A maioria dos avisos não afeta o resultado
#     • Deixa o programa mais "limpo" para os alunos
#     • Evita distrações com mensagens técnicas

# =============================================================================
# 📊 PASSO 3: CRIANDO OS DADOS (A BASE DE CONHECIMENTO)
# =============================================================================
# 
# ANTES DE TREINAR O MODELO, PRECISAMOS DE DADOS!
# =============================================================================
# • Dados são exemplos de alunos com seus resultados
# • O modelo APRENDE com esses exemplos
# • Mais dados = melhor aprendizado

print("\n📊 CRIANDO A BASE DE DADOS DOS ALUNOS...")
print("⚠️  REGRA: Mais de 10 faltas (25%) = REPROVAÇÃO AUTOMÁTICA")

# =============================================================================
# CONFIGURAÇÃO DA SEMENTE ALEATÓRIA
# =============================================================================
# 
# np.random.seed(42)
# =============================================================================
# FUNÇÃO: np.random.seed(numero)
# O QUE FAZ: Define a "semente" para números aleatórios
# POR QUE USAR: Para que os números aleatórios sejam SEMPRE os mesmos
# 
# EXPLICAÇÃO DETALHADA:
# =============================================================================
# Computadores NÃO geram números verdadeiramente aleatórios.
# Eles usam ALGORITMOS que geram números que PARECEM aleatórios.
# A "semente" é o ponto de partida desse algoritmo.
# 
# Se todos usarem a mesma semente (42), todos terão os MESMOS números!
# ISSO É IMPORTANTE PARA:
# • Reprodutibilidade (outras pessoas podem reproduzir os resultados)
# • Ensino (todos os alunos veem os mesmos dados)
# • Debug (facilita encontrar erros)
# 
# POR QUE 42?
# =============================================================================
# 42 é uma referência ao livro "O Guia do Mochileiro das Galáxias"
# É o número da "resposta para a vida, o universo e tudo mais"
# Mas você pode usar QUALQUER número: 0, 1, 123, 999, etc.
# 
# O QUE ACONTECE SE NÃO USAR SEED?
# =============================================================================
# Cada vez que rodar o programa, os dados serão DIFERENTES
# Isso pode ser bom para simulações, mas ruim para ensino
# Pode gerar resultados diferentes cada vez que roda

np.random.seed(42)

# =============================================================================
# DEFININDO O NÚMERO DE ALUNOS
# =============================================================================
# 
# n_alunos = 300
# =============================================================================
# QUANTOS ALUNOS VAMOS CRIAR?
# • Usamos 300 para ter dados suficientes
# • Com poucos dados (ex: 10), o modelo não aprende bem
# • Com muitos dados (ex: 10000), demora mais para treinar
# 
# QUAL O NÚMERO IDEAL?
# =============================================================================
# • Para 4GB RAM: 300-1000 é ideal
# • Para aprender conceitos: 300 é suficiente
# • Quanto mais dados, melhor (mas mais lento)
# 
# 💡 PARA TESTAR:
#    Mude para 1000 e veja se a acurácia melhora!
#    Mude para 50 e veja a acurácia piorar!

n_alunos = 300

# =============================================================================
# CRIANDO AS HORAS DE ESTUDO
# =============================================================================
# 
# horas_estudo = np.random.uniform(0, 10, n_alunos)
# =============================================================================
# FUNÇÃO: np.random.uniform(inicio, fim, quantidade)
# 
# EXPLICAÇÃO:
# =============================================================================
# • Cria números decimais aleatórios
# • Distribuição UNIFORME = mesma chance para qualquer número
# • Os números ficam ENTRE o início e o fim
# 
# PARÂMETROS:
# =============================================================================
# • inicio=0: O menor valor possível (0 horas)
# • fim=10: O maior valor possível (10 horas)
# • quantidade=n_alunos: Quantos números gerar (300)
# 
# O QUE ESSES NÚMEROS REPRESENTAM?
# =============================================================================
# • 0 horas: Aluno que NÃO ESTUDA nada
# • 5 horas: Aluno com estudo MÉDIO
# • 10 horas: Aluno que estuda MUITO
# 
# POR QUE USAR NÚMEROS DECIMAIS?
# =============================================================================
# • Um aluno pode estudar 3.5 horas (3h30)
# • É mais realista que números inteiros
# 
# EXEMPLO DE SAÍDA:
# =============================================================================
# [3.74, 9.50, 7.31, 1.20, 5.88, ...]
# ↑      ↑      ↑      ↑      ↑
# Aluno1 Aluno2 Aluno3 Aluno4 Aluno5...
# 
# 💡 PARA TESTAR:
#    Mude para np.random.randint(0, 11, n_alunos)
#    → Agora são números inteiros de 0 a 10

horas_estudo = np.random.uniform(0, 10, n_alunos)

# =============================================================================
# CRIANDO AS FALTAS
# =============================================================================
# 
# faltas = np.random.randint(0, 41, n_alunos)
# =============================================================================
# FUNÇÃO: np.random.randint(inicio, fim, quantidade)
# 
# EXPLICAÇÃO:
# =============================================================================
# • Cria números INTEIROS aleatórios
# • O fim é EXCLUSIVO (não inclui o último número)
# • Por isso usamos 41 (vai de 0 a 40)
# 
# PARÂMETROS:
# =============================================================================
# • inicio=0: Menor valor possível
# • fim=41: Vai até 40 (exclusivo)
# • quantidade=n_alunos: 300 números
# 
# POR QUE 40 FALTAS?
# =============================================================================
# • 40 é um número comum de aulas em um bimestre
# • 10 faltas = 25% de 40 = limite de reprovação
# • Regra: mais de 10 faltas (25%) = REPROVADO
# 
# EXEMPLO DE SAÍDA:
# =============================================================================
# [13, 25, 10, 5, 38, 2, 15, 30, ...]
#  ↑   ↑   ↑   ↑   ↑   ↑   ↑   ↑
# Aluno1 tem 13 faltas, Aluno2 tem 25, etc.
# 
# 💡 PARA TESTAR:
#    Mude para np.random.randint(0, 31, n_alunos)
#    → Agora o máximo é 30 faltas (limite de aprovação?)

faltas = np.random.randint(0, 41, n_alunos)

# =============================================================================
# CRIANDO O RESULTADO (ALVO)
# =============================================================================
# 
# passou = np.zeros(n_alunos, dtype=int)
# =============================================================================
# FUNÇÃO: np.zeros(quantidade, dtype=tipo)
# 
# EXPLICAÇÃO:
# =============================================================================
# • Cria um array preenchido com ZEROS
# • dtype=int significa números inteiros
# 
# O QUE REPRESENTA:
# =============================================================================
# • 0 = REPROVADO (inicialmente todos são reprovados)
# • 1 = APROVADO (vamos definir para alguns alunos)
# 
# POR QUE COMEÇAR COM ZEROS?
# =============================================================================
# • É mais fácil começar todos como REPROVADOS
# • Depois mudamos para 1 (APROVADO) quando a regra permite
# 
# EXEMPLO:
# =============================================================================
# passou = [0, 0, 0, 0, 0, ...]  # 300 zeros

passou = np.zeros(n_alunos, dtype=int)

# =============================================================================
# LAÇO DE REPETIÇÃO: for
# =============================================================================
# 
# for i in range(n_alunos):
# =============================================================================
# ESTRUTURA: for i in range(quantidade):
# 
# EXPLICAÇÃO DETALHADA:
# =============================================================================
# 
# range(n_alunos) = range(300)
# ==============================
# Cria uma sequência de números: 0, 1, 2, 3, ..., 299
# 
# for i in range(300):
# ====================
# • i assume os valores: 0, 1, 2, 3, ..., 299
# • A cada iteração, i é um número diferente
# • Executa o código para CADA aluno
# 
# O QUE ACONTECE EM CADA ITERAÇÃO:
# =============================================================================
# Iteração 1: i = 0 (analisa o aluno 0)
# Iteração 2: i = 1 (analisa o aluno 1)
# Iteração 3: i = 2 (analisa o aluno 2)
# ...
# Iteração 300: i = 299 (analisa o último aluno)
# 
# COMO LER: "Para cada índice i na lista de 0 a 299"
# 
# POR QUE USAR FOR?
# =============================================================================
# • Precisamos analisar CADA aluno individualmente
# • Sem o for, teríamos que repetir o código 300 vezes!
# • O loop automatiza essa repetição
# 
# 💡 DICA: i é uma variável que muda a cada iteração
#          Podia ser qualquer nome: aluno, indice, x, etc.

for i in range(n_alunos):
    
    # =========================================================================
    # REGRA 1: VERIFICAÇÃO DE FALTAS (SE > 10 → REPROVADO)
    # =========================================================================
    # 
    # if faltas[i] > 10:
    # =========================================================================
    # ESTRUTURA: if condicao:
    # 
    # EXPLICAÇÃO:
    # =========================================================================
    # • Verifica se as faltas do aluno são MAIORES que 10
    # • faltas[i] = número de faltas do aluno atual
    # 
    # O QUE ACONTECE SE FOR VERDADE?
    # =========================================================================
    # • O aluno tem MAIS de 10 faltas
    # • Entra no bloco do if
    # • passou[i] = 0 (REPROVADO)
    # 
    # O QUE ACONTECE SE FOR FALSO?
    # =========================================================================
    # • O aluno tem 10 faltas ou MENOS
    # • Pula o bloco do if
    # • Vai para o else (avalia horas de estudo)
    # 
    # POR QUE ESSA REGRA?
    # =========================================================================
    # • Simula regras reais de escolas
    # • 25% de faltas = reprovação automática
    # • Ensina que regras podem sobrepor o modelo
    
    if faltas[i] > 10:
        # REPROVA AUTOMATICAMENTE
        passou[i] = 0  # 0 = REPROVADO
    
    # =========================================================================
    # REGRA 2: AVALIAÇÃO POR HORAS DE ESTUDO (SE FALTAS ≤ 10)
    # =========================================================================
    # 
    # else:
    # =========================================================================
    # O QUE FAZ: Executa se a condição do if foi FALSA
    # Neste caso: faltas ≤ 10
    # 
    # O QUE FAZEMOS AQUI?
    # =========================================================================
    # • Calculamos a chance de passar baseado nas horas de estudo
    # • Usamos uma fórmula: chance = 0.1 + (horas/10) * 0.85
    # • A chance vai de 10% (0h) a 95% (10h)
    # • Sortemos se o aluno passa baseado na chance
    
    else:
        
        # =====================================================================
        # CÁLCULO DA CHANCE DE PASSAR
        # =====================================================================
        # 
        # chance = 0.1 + (horas_estudo[i] / 10) * 0.85
        # =====================================================================
        # 
        # EXPLICAÇÃO DA FÓRMULA:
        # =====================================================================
        # 
        # PARTE 1: 0.1
        # ============
        # • Chance MÍNIMA de passar: 10% (0.1)
        # • Mesmo que o aluno não estude, tem 10% de chance
        # • Isso simula "sorte" ou "talento natural"
        # 
        # PARTE 2: horas_estudo[i] / 10
        # ==============================
        # • Converte horas de estudo para uma PROPORÇÃO
        # • Se estuda 5h → 5/10 = 0.5 (50%)
        # • Se estuda 10h → 10/10 = 1.0 (100%)
        # • Se estuda 0h → 0/10 = 0.0 (0%)
        # 
        # PARTE 3: * 0.85
        # ==============
        # • Amplitude máxima de aumento: 85%
        # • 0.85 é o quanto a chance PODE aumentar
        # • Com 10h, aumenta 85% (de 10% para 95%)
        # 
        # PARTE 4: 0.1 + (... * 0.85)
        # ============================
        # • Soma a chance mínima (10%) com o aumento
        # 
        # EXEMPLOS:
        # =====================================================================
        # • 0h de estudo: 0.1 + (0/10)*0.85 = 0.1 + 0 = 10%
        # • 5h de estudo: 0.1 + (5/10)*0.85 = 0.1 + 0.425 = 52.5%
        # • 10h de estudo: 0.1 + (10/10)*0.85 = 0.1 + 0.85 = 95%
        
        chance = 0.1 + (horas_estudo[i] / 10) * 0.85
        
        # =====================================================================
        # DECISÃO BASEADA NA CHANCE
        # =====================================================================
        # 
        # if np.random.random() < chance:
        # =====================================================================
        # 
        # np.random.random()
        # ==================
        # • Gera um número aleatório ENTRE 0 e 1
        # • É como jogar um dado com infinitas faces
        # • Exemplo: 0.734, 0.123, 0.987
        # 
        # COMPARAÇÃO COM A CHANCE:
        # ========================
        # • Se o número aleatório é MENOR que a chance → PASSA
        # • Se o número aleatório é MAIOR que a chance → REPROVA
        # 
        # EXEMPLOS:
        # =====================================================================
        # chance = 52.5%
        # np.random.random() = 0.387 → 0.387 < 0.525 → PASSA! (38.7% < 52.5%)
        # np.random.random() = 0.876 → 0.876 < 0.525 → REPROVA! (87.6% > 52.5%)
        # 
        # POR QUE USAR ALEATORIEDADE?
        # =====================================================================
        # • A vida real tem elementos aleatórios
        # • Nem tudo é 100% previsível
        # • Mesmo com 80% de chance, pode reprovar (20% de chance)
        # • Torna os dados mais REALISTAS
        
        if np.random.random() < chance:
            # O aluno PASSA
            passou[i] = 1  # 1 = APROVADO
        else:
            # O aluno REPROVA
            passou[i] = 0  # 0 = REPROVADO

# =============================================================================
# CRIANDO A TABELA (DATAFRAME)
# =============================================================================
# 
# dados = pd.DataFrame({...})
# =============================================================================
# FUNÇÃO: pd.DataFrame({colunas: dados})
# 
# EXPLICAÇÃO:
# =============================================================================
# Cria uma TABELA (DataFrame) com colunas e linhas
# 
# ESTRUTURA:
# =============================================================================
# {
#     'nome_da_coluna': dados_da_coluna,
#     'outra_coluna': dados_da_outra_coluna,
# }
# 
# NOSSO DATAFRAME:
# =============================================================================
# • Coluna 'horas_estudo': Array com as horas de estudo
# • Coluna 'faltas': Array com as faltas
# • Coluna 'passou': Array com os resultados
# 
# CADA LINHA = UM ALUNO:
# =============================================================================
# Linha 0: horas_estudo[0], faltas[0], passou[0] → Aluno 0
# Linha 1: horas_estudo[1], faltas[1], passou[1] → Aluno 1
# ...
# 
# POR QUE USAR DATAFRAME?
# =============================================================================
# • É mais fácil de manipular que arrays separados
# • Podemos filtrar: dados[dados['faltas'] > 10]
# • Podemos calcular: dados['horas_estudo'].mean()
# • É o padrão em análise de dados

dados = pd.DataFrame({
    'horas_estudo': horas_estudo,
    'faltas': faltas,
    'passou': passou
})

# =============================================================================
# ANÁLISE INICIAL DOS DADOS
# =============================================================================

print(f"✅ Dados criados: {len(dados)} alunos")

# =============================================================================
# FILTRANDO DADOS COM PANDAS
# =============================================================================
# 
# dados['faltas'] > 10
# =====================
# • Cria uma condição: verdadeiro se faltas > 10, falso se ≤ 10
# 
# dados[dados['faltas'] > 10]
# =============================
# • Filtra a tabela: retorna APENAS as linhas onde a condição é verdadeira
# • Ou seja: retorna apenas alunos com > 10 faltas
# 
# EXEMPLO:
# =============================================================================
# alunos_com_muitas_faltas = dados[dados['faltas'] > 10]
# → Retorna uma tabela com todos os alunos que têm mais de 10 faltas

faltas_altas = dados[dados['faltas'] > 10]
faltas_baixas = dados[dados['faltas'] <= 10]

print(f"\n📊 DISTRIBUIÇÃO DE FALTAS:")
print(f"   Alunos com >10 faltas (REPROVADOS automáticos): {len(faltas_altas)} ({len(faltas_altas)/len(dados)*100:.1f}%)")
print(f"   Alunos com ≤10 faltas: {len(faltas_baixas)} ({len(faltas_baixas)/len(dados)*100:.1f}%)")

# =============================================================================
# EXIBINDO DADOS COM PANDAS
# =============================================================================
# 
# dados.head(15)
# =============================================================================
# FUNÇÃO: .head(n)
# O QUE FAZ: Mostra as PRIMEIRAS n linhas da tabela
# POR QUE USAR: Para VER como os dados estão estruturados
# 
# .to_string()
# =============================================================================
# FUNÇÃO: .to_string()
# O QUE FAZ: Converte o DataFrame para texto (string)
# POR QUE USAR: Mostra no console de forma legível
# 
# .describe()
# =============================================================================
# FUNÇÃO: .describe()
# O QUE FAZ: Calcula ESTATÍSTICAS DESCRITIVAS
# QUAIS ESTATÍSTICAS:
# • count: Número de valores
# • mean: Média (valor médio)
# • std: Desvio padrão (variabilidade)
# • min: Valor mínimo
# • 25%: Primeiro quartil
# • 50%: Mediana (valor do meio)
# • 75%: Terceiro quartil
# • max: Valor máximo

print("\n📋 Primeiros 15 alunos (exemplo da tabela):")
print(dados.head(15).to_string())

print("\n📊 ESTATÍSTICAS DESCRITIVAS:")
print(dados.describe())

# =============================================================================
# PASSO 4: ANÁLISE EXPLORATÓRIA DOS DADOS (EDA)
# =============================================================================
# 
# O QUE É ANÁLISE EXPLORATÓRIA?
# =============================================================================
# É o processo de "CONHECER" os dados antes de construir o modelo
# Fazemos perguntas como:
# 1. Como os dados estão distribuídos?
# 2. Existe relação entre as variáveis?
# 3. Como os alunos que passam se diferenciam dos que reprovam?
# 
# POR QUE FAZER EDA?
# =============================================================================
# • Entender melhor os dados
# • Identificar padrões
# • Encontrar problemas (ex: outliers)
# • Guiar a construção do modelo

print("\n" + "="*70)
print("📈 ANÁLISE EXPLORATÓRIA DOS DADOS")
print("="*70)

# =============================================================================
# SEPARANDO POR GRUPOS
# =============================================================================
# 
# dados[dados['passou'] == 1]
# =============================================================================
# FILTRO: Seleciona alunos que passaram
# dados[dados['passou'] == 0]
# FILTRO: Seleciona alunos que reprovaram
# 
# POR QUE SEPARAR?
# =============================================================================
# • Ver diferenças entre os grupos
# • Calcular médias separadas
# • Entender o que caracteriza cada grupo

aprovados = dados[dados['passou'] == 1]
reprovados = dados[dados['passou'] == 0]

print("\n📊 COMPARAÇÃO ENTRE APROVADOS E REPROVADOS:")
print("-" * 70)

# =============================================================================
# CALCULANDO MÉDIAS
# =============================================================================
# 
# .mean() = Calcula a MÉDIA dos valores
# =============================================================================
# FÓRMULA DA MÉDIA:
# =============================================================================
# (soma de todos os valores) / (quantidade de valores)
# 
# EXEMPLO: [3, 7, 5] → (3+7+5)/3 = 15/3 = 5
# 
# O QUE A MÉDIA NOS DIZ?
# =============================================================================
# • Quanto, em média, o grupo estuda
# • Média maior = grupo mais estudioso
# • A diferença entre grupos mostra impacto da variável
# 
# EXEMPLO DE ANÁLISE:
# =============================================================================
# Se aprovados estudam em média 6.5h e reprovados 3.2h
# → Grande diferença! Horas de estudo importam muito!

print(f"\n📚 MÉDIA DE HORAS DE ESTUDO:")
print(f"   Aprovados:   {aprovados['horas_estudo'].mean():.2f} horas/dia")
print(f"   Reprovados:  {reprovados['horas_estudo'].mean():.2f} horas/dia")

print(f"\n📅 MÉDIA DE FALTAS:")
print(f"   Aprovados:   {aprovados['faltas'].mean():.2f} faltas")
print(f"   Reprovados:  {reprovados['faltas'].mean():.2f} faltas")

# =============================================================================
# CORRELAÇÃO
# =============================================================================
# 
# dados[['horas_estudo', 'faltas', 'passou']].corr()
# =============================================================================
# FUNÇÃO: .corr()
# O QUE FAZ: Calcula a CORRELAÇÃO entre as variáveis
# 
# O QUE É CORRELAÇÃO?
# =============================================================================
# Mede o quanto duas variáveis estão RELACIONADAS
# Varia de -1 a 1:
# 
# • +1.0: CORRELAÇÃO POSITIVA PERFEITA
#         → Uma aumenta, a outra AUMENTA
#         → Ex: Horas de estudo e aprovação (mais estudo = mais aprovação)
# 
# • 0.0: SEM CORRELAÇÃO
#       → Não há relação entre as variáveis
#       → Ex: Altura do aluno e aprovação (não importa)
# 
# • -1.0: CORRELAÇÃO NEGATIVA PERFEITA
#         → Uma aumenta, a outra DIMINUI
#         → Ex: Faltas e aprovação (mais faltas = menos aprovação)
# 
# INTERPRETANDO CORRELAÇÃO:
# =============================================================================
# • 0.9 a 1.0: Correlação MUITO forte
# • 0.7 a 0.9: Correlação forte
# • 0.5 a 0.7: Correlação moderada
# • 0.3 a 0.5: Correlação fraca
# • 0.0 a 0.3: Correlação muito fraca

print("\n📊 CORRELAÇÃO ENTRE AS VARIÁVEIS:")
print("   (Mede o quanto as variáveis estão relacionadas)")

correlacao = dados[['horas_estudo', 'faltas', 'passou']].corr()
print(correlacao)

print("\n🔍 INTERPRETANDO A CORRELAÇÃO:")
print("   • horas_estudo x passou: {:.2f}".format(correlacao.loc['horas_estudo', 'passou']))
print("     → Se for positivo: mais horas = mais chance de passar")
print("   • faltas x passou: {:.2f}".format(correlacao.loc['faltas', 'passou']))
print("     → Se for negativo: mais faltas = menos chance de passar")

# =============================================================================
# PASSO 5: VISUALIZAÇÃO DOS DADOS (GRÁFICOS)
# =============================================================================
# 
# POR QUE FAZER GRÁFICOS?
# =============================================================================
# 1. Visualizar padrões que não vemos em números
# 2. Comunicar resultados de forma mais fácil
# 3. Identificar problemas (outliers, dados estranhos)
# 4. Tornar a análise mais interessante

print("\n" + "="*70)
print("📈 CRIANDO GRÁFICOS PARA VISUALIZAR OS DADOS")
print("="*70)

# =============================================================================
# GRÁFICO DE DISPERSÃO (Scatter Plot)
# =============================================================================
# 
# plt.figure(figsize=(14, 8))
# =============================================================================
# FUNÇÃO: plt.figure()
# O QUE FAZ: Cria uma nova área para o gráfico
# 
# PARÂMETROS:
# =============================================================================
# • figsize=(largura, altura): Tamanho em polegadas
#   → 14 polegadas de largura, 8 de altura
# 
# POR QUE DEFINIR TAMANHO?
# =============================================================================
# • Gráficos muito pequenos são difíceis de ler
# • Gráficos muito grandes ocupam muita tela
# • 14x8 é um bom tamanho para este gráfico

plt.figure(figsize=(14, 8))

# =============================================================================
# plt.scatter()
# =============================================================================
# FUNÇÃO: Cria um gráfico de DISPERSÃO (pontos)
# 
# PARÂMETROS EXPLICADOS:
# =============================================================================
# • x: Valores no eixo horizontal (horas de estudo)
# • y: Valores no eixo vertical (faltas)
# • color: Cor dos pontos (green = verde)
# • alpha: Transparência (0.7 = 70% opaco, 30% transparente)
#   → Pontos transparentes permitem ver sobreposições
# • label: Nome para a legenda
# • s: Tamanho dos pontos (80 = médio)
# • edgecolors: Cor da borda dos pontos
# • linewidth: Espessura da borda
# 
# POR QUE USAR DISPERSÃO?
# =============================================================================
# • Cada ponto é um ALUNO
# • Posição mostra: quanto estuda (X) e quantas faltas (Y)
# • Cor mostra: passou (verde) ou reprovou (vermelho)
# • Facilita ver PADRÕES!

# 1. Plota os alunos APROVADOS (verde)
aprovados = dados[dados['passou'] == 1]
plt.scatter(aprovados['horas_estudo'], aprovados['faltas'], 
           color='green', alpha=0.7, label='✅ APROVADO', 
           s=80, edgecolors='darkgreen', linewidth=1.5)

# 2. Plota os alunos REPROVADOS (vermelho)
reprovados = dados[dados['passou'] == 0]
plt.scatter(reprovados['horas_estudo'], reprovados['faltas'], 
           color='red', alpha=0.7, label='❌ REPROVADO', 
           s=80, edgecolors='darkred', linewidth=1.5)

# =============================================================================
# plt.axhline()
# =============================================================================
# FUNÇÃO: Desenha uma LINHA HORIZONTAL
# 
# PARÂMETROS:
# =============================================================================
# • y=10: Posição da linha (10 faltas)
# • color='blue': Cor azul
# • linestyle='--': Tracejado
#   → '-' sólida, '--' tracejada, ':' pontilhada
# • linewidth=2.5: Espessura da linha
# • label: Texto da legenda
# 
# POR QUE DESENHAR ESTA LINHA?
# =============================================================================
# • Mostra o LIMITE de 10 faltas
# • Alunos ACIMA da linha → REPROVADOS automáticos
# • Alunos ABAIXO da linha → Avaliados por estudo

plt.axhline(y=10, color='blue', linestyle='--', linewidth=2.5, 
           label='🔴 LIMITE: 10 faltas (25%)')

# =============================================================================
# plt.text()
# =============================================================================
# FUNÇÃO: Adiciona TEXTO no gráfico
# 
# PARÂMETROS:
# =============================================================================
# • x, y: Posição do texto
# • texto: O que escrever
# • fontsize: Tamanho da fonte
# • color: Cor do texto
# • ha: Alinhamento horizontal (left, center, right)
# • style: Estilo (italic = itálico)
# • fontweight: Peso da fonte (bold = negrito)

plt.text(9.2, 11.5, 'REPROVA AUTOMÁTICA', fontsize=11, 
         color='red', ha='right', style='italic', fontweight='bold')
plt.text(9.2, 9.5, 'ÁREA DE AVALIAÇÃO', fontsize=11, 
         color='green', ha='right', style='italic', fontweight='bold')

# =============================================================================
# CONFIGURAÇÕES DO GRÁFICO
# =============================================================================

plt.xlabel('⭐ Horas de Estudo por Dia', fontsize=14, fontweight='bold')
plt.ylabel('📅 Número de Faltas', fontsize=14, fontweight='bold')
plt.title('🎯 RELAÇÃO: Estudo x Faltas x Resultado\n(Com regra de 25% de faltas)', 
          fontsize=16, fontweight='bold')
plt.legend(loc='upper left', fontsize=12, framealpha=0.9)

# =============================================================================
# plt.grid()
# =============================================================================
# FUNÇÃO: Adiciona GRADE (linhas de referência)
# 
# PARÂMETROS:
# =============================================================================
# • True: Ativa a grade
# • alpha=0.3: Transparência da grade
# • linestyle='--': Grade tracejada

plt.grid(True, alpha=0.3, linestyle='--')

# =============================================================================
# plt.xlim() e plt.ylim()
# =============================================================================
# FUNÇÃO: Define os LIMITES dos eixos
# 
# POR QUE USAR?
# =============================================================================
# • Garante que todos os pontos sejam visíveis
# • Deixa um pouco de margem ao redor dos dados
# • Eixos com margem ficam mais bonitos

plt.xlim(0, 11)
plt.ylim(-1, 42)

# =============================================================================
# plt.tight_layout()
# =============================================================================
# FUNÇÃO: Ajusta automaticamente o layout
# 
# O QUE FAZ?
# =============================================================================
# • Evita que elementos se sobreponham
# • Ajusta margens automaticamente
# • Deixa o gráfico mais bonito

plt.tight_layout()

# =============================================================================
# plt.savefig()
# =============================================================================
# FUNÇÃO: SALVA o gráfico como imagem
# 
# PARÂMETROS:
# =============================================================================
# • 'nome.png': Nome do arquivo
# • dpi=150: Qualidade da imagem (pontos por polegada)
#   → 150 é bom para visualização
# • bbox_inches='tight': Ajusta a caixa ao redor do gráfico

plt.savefig('analise_alunos_com_regra.png', dpi=150, bbox_inches='tight')
print("✅ Gráfico 1 salvo: 'analise_alunos_com_regra.png'")

# =============================================================================
# plt.show()
# =============================================================================
# FUNÇÃO: MOSTRA o gráfico na tela
# 
# COMO FUNCIONA?
# =============================================================================
# • Abre uma janela com o gráfico
# • Permite visualizar antes de continuar
# • Útil para análise interativa

plt.show()

# =============================================================================
# GRÁFICO DE BARRAS (Taxa de Aprovação por Faixa de Faltas)
# =============================================================================

plt.figure(figsize=(12, 6))

# =============================================================================
# CRIANDO FAIXAS DE FALTAS
# =============================================================================
# 
# faixas = [0, 3, 6, 10, 15, 20, 30, 40]
# =============================================================================
# Define os LIMITES de cada faixa
# 
# EXEMPLO:
# =============================================================================
# Faixa 1: 0-3 faltas
# Faixa 2: 4-6 faltas
# Faixa 3: 7-10 faltas
# Faixa 4: 11-15 faltas
# ...
# 
# POR QUE ESSAS FAIXAS?
# =============================================================================
# • Começa com faixas menores (3, 6, 10) para mostrar impacto inicial
# • Depois faixas maiores (15, 20, 30, 40) para mostrar queda
# • O limite de 10 fica no MEIO das faixas

faixas = [0, 3, 6, 10, 15, 20, 30, 40]
labels = ['0-3', '4-6', '7-10', '11-15', '16-20', '21-30', '31-40']
taxas = []

# =============================================================================
# LAÇO FOR PARA CALCULAR TAXAS POR FAIXA
# =============================================================================
# 
# for i in range(len(faixas)-1):
# =============================================================================
# • len(faixas) = 8 (0, 3, 6, 10, 15, 20, 30, 40)
# • len(faixas)-1 = 7
# • i vai de 0 a 6 (7 iterações, uma para cada faixa)
# 
# O QUE FAZ EM CADA ITERAÇÃO?
# =============================================================================
# 1. Pega os limites da faixa: faixas[i] e faixas[i+1]
# 2. Filtra alunos nessa faixa
# 3. Calcula a taxa de aprovação
# 4. Adiciona na lista de taxas

for i in range(len(faixas)-1):
    # FILTRA ALUNOS NA FAIXA
    # =========================================================================
    # (dados['faltas'] >= faixas[i]) & (dados['faltas'] <= faixas[i+1])
    # 
    # • & significa "E" (AND)
    # • Duas condições: faltas ≥ mínimo E faltas ≤ máximo
    # • Retorna alunos que estão DENTRO da faixa
    grupo = dados[(dados['faltas'] >= faixas[i]) & (dados['faltas'] <= faixas[i+1])]
    
    if len(grupo) > 0:
        # CALCULA TAXA DE APROVAÇÃO
        # =========================================================================
        # grupo['passou'].sum() / len(grupo)
        # 
        # • .sum() soma os valores (quantos passaram)
        # • len(grupo) total de alunos na faixa
        # • Divide para obter PROPORÇÃO
        # • * 100 para converter para PORCENTAGEM
        taxa = (grupo['passou'].sum() / len(grupo)) * 100
    else:
        taxa = 0
    
    taxas.append(taxa)

# =============================================================================
# CORES DAS BARRAS
# =============================================================================
# 
# ['green' if i < 3 else 'red' for i in range(len(taxas))]
# =============================================================================
# LIST COMPREHENSION (compreensão de lista)
# 
# EXPLICAÇÃO:
# =============================================================================
# • Cria uma lista de cores
# • if i < 3 → cores[0], cores[1], cores[2] = verde
# • else → cores[3], cores[4], cores[5], cores[6] = vermelho
# 
# POR QUE 3? Porque as primeiras 3 faixas são até 10 faltas
# (0-3, 4-6, 7-10) → VERDE (ainda podem passar)
# As outras faixas são > 10 faltas → VERMELHO (reprovados)

cores = ['green' if i < 3 else 'red' for i in range(len(taxas))]

# =============================================================================
# plt.bar()
# =============================================================================
# FUNÇÃO: Cria gráfico de BARRAS
# 
# PARÂMETROS:
# =============================================================================
# • labels: Nomes das barras (categorias)
# • taxas: Altura das barras (valores)
# • color: Cores das barras
# • alpha: Transparência (0.7)
# • edgecolor: Cor da borda
# • linewidth: Espessura da borda

plt.bar(labels, taxas, color=cores, alpha=0.7, edgecolor='black', linewidth=1.5)

plt.xlabel('📅 Número de Faltas', fontsize=14, fontweight='bold')
plt.ylabel('📊 Taxa de Aprovação (%)', fontsize=14, fontweight='bold')
plt.title('📈 TAXA DE APROVAÇÃO POR FAIXA DE FALTAS', fontsize=16, fontweight='bold')
plt.axhline(y=50, color='orange', linestyle='--', linewidth=2, label='50% de aprovação')
plt.legend()
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('taxa_aprovacao_faltas.png', dpi=150)
print("✅ Gráfico 2 salvo: 'taxa_aprovacao_faltas.png'")
plt.show()

print("\n🔍 OBSERVE NO GRÁFICO:")
print("   • Alunos com até 10 faltas: ainda têm chance de aprovação")
print("   • Alunos com mais de 10 faltas: taxa de aprovação ZERO")
print("   • Isso mostra a regra de 25% funcionando!")

# =============================================================================
# PASSO 6: CONSTRUINDO O MODELO (ÁRVORE DE DECISÃO)
# =============================================================================
# 
# EXPLICAÇÃO COMPLETA DA ÁRVORE DE DECISÃO
# =============================================================================
# 
# O QUE É UMA ÁRVORE DE DECISÃO?
# =============================================================================
# É um modelo de Machine Learning que usa uma estrutura de árvore
# para tomar decisões. Cada nó é uma PERGUNTA, cada ramo é uma RESPOSTA,
# e cada folha é uma DECISÃO FINAL.
# 
# ANALOGIA: JOGO DE 20 PERGUNTAS
# =============================================================================
# Pense em uma Árvore de Decisão como o jogo "20 Perguntas":
# 1. Você pensa em algo (um aluno)
# 2. O modelo faz perguntas (nós)
# 3. Você responde SIM ou NÃO (ramos)
# 4. O modelo chega a uma conclusão (folha)
# 
# EXEMPLO PRÁTICO COM NOSSOS ALUNOS:
# =============================================================================
# 
# PERGUNTA 1: "O aluno tem mais de 10 faltas?"
# ├── SIM → "REPROVADO" (decisão final)
# └── NÃO → PERGUNTA 2: "O aluno estuda mais de 5 horas?"
#     ├── SIM → PERGUNTA 3: "O aluno tem mais de 3 faltas?"
#     │   ├── SIM → "REPROVADO"
#     │   └── NÃO → "APROVADO"
#     └── NÃO → PERGUNTA 4: "O aluno estuda mais de 3 horas?"
#         ├── SIM → PERGUNTA 5: "O aluno tem mais de 5 faltas?"
#         │   ├── SIM → "REPROVADO"
#         │   └── NÃO → "APROVADO"
#         └── NÃO → "REPROVADO"
# 
# COMO A ÁRVORE É CONSTRUÍDA?
# =============================================================================
# 
# PASSO 1: COMEÇA COM TODOS OS DADOS NA RAÍZ
# =============================================================================
# • 300 alunos na raiz
# • Mistura de APROVADOS e REPROVADOS
# 
# PASSO 2: TESTA TODAS AS PERGUNTAS POSSÍVEIS
# =============================================================================
# Para cada pergunta possível, calcula:
# 1. Quão puro fica cada grupo após a divisão
# 2. Escolhe a pergunta que MELHOR divide os dados
# 
# PERGUNTAS POSSÍVEIS:
# • "Faltas > 0?", "Faltas > 1?", ..., "Faltas > 40?"
# • "Horas > 0?", "Horas > 0.5?", ..., "Horas > 10?"
# 
# PASSO 3: ESCOLHE A MELHOR PERGUNTA (REDUZ MAIS O GINI)
# =============================================================================
# GINI = Medida de impureza
# 
# CÁLCULO DO GINI:
# =============================================================================
# GINI = 1 - (P_aprovado² + P_reprovado²)
# 
# EXEMPLOS:
# =============================================================================
# • Nó com 10 APROVADOS, 0 REPROVADOS → GINI = 0 (PURO!)
# • Nó com 5 APROVADOS, 5 REPROVADOS → GINI = 0.5 (IMPURURO)
# • Nó com 8 APROVADOS, 2 REPROVADOS → GINI = 1-(0.64+0.04)=0.32
# 
# REDUÇÃO DO GINI = GINI_antes - GINI_depois
# Quanto MAIOR a redução, melhor a pergunta!
# 
# PASSO 4: DIVIDE OS DADOS EM 2 GRUPOS
# =============================================================================
# • Grupo SIM: Respondeu SIM à pergunta
# • Grupo NÃO: Respondeu NÃO à pergunta
# 
# PASSO 5: REPETE O PROCESSO EM CADA GRUPO
# =============================================================================
# • Em cada grupo, encontra a MELHOR pergunta
# • Cria novos nós filhos
# • Continua até atingir profundidade máxima
# 
# PASSO 6: CRIA FOLHAS (DECISÕES FINAIS)
# =============================================================================
# • Quando não pode mais dividir, cria folhas
# • A folha contém a DECISÃO FINAL
# • A decisão é a classe MAJORITÁRIA na folha
# 
# PARÂMETROS QUE CONTROLAM A ÁRVORE:
# =============================================================================
# 
# 1. max_depth = 5
#    ==============
#    • Número MÁXIMO de perguntas seguidas
#    • Profundidade 5 = até 5 perguntas
#    • Evita que a árvore cresça demais
#    • Profundidade maior = mais complexa (pode decorar)
#    • Profundidade menor = mais simples (pode errar)
# 
# 2. min_samples_split = 5
#    ======================
#    • Mínimo de AMOSTRAS para dividir um nó
#    • Se tem menos de 5 alunos, NÃO divide
#    • Evita decisões baseadas em poucos alunos
# 
# 3. min_samples_leaf = 2
#    =====================
#    • Mínimo de AMOSTRAS em uma folha
#    • Cada folha deve ter pelo menos 2 alunos
#    • Evita decisões muito específicas
# 
# 4. criterion = 'gini'
#    ===================
#    • Critério para escolher a melhor pergunta
#    • 'gini' = Impureza de Gini
#    • 'entropy' = Ganho de Informação
#    • Gini é mais comum e mais rápido

print("\n" + "="*70)
print("🌳 CONSTRUINDO O MODELO PREDITIVO (ÁRVORE DE DECISÃO)")
print("="*70)

# =============================================================================
# SEPARANDO VARIÁVEIS PREDITORAS (X) E ALVO (y)
# =============================================================================
# 
# X = dados[['horas_estudo', 'faltas']]
# =============================================================================
# • X (maiúsculo) = Características (entrada)
# • Selecionamos as colunas que VÃO PREVER o resultado
# • X é uma MATRIZ: cada linha = aluno, cada coluna = característica
# 
# FORMATO: X.shape = (300, 2)
# • 300 linhas (alunos)
# • 2 colunas (horas_estudo, faltas)
# 
# POR QUE X MAIÚSCULO?
# =============================================================================
# Convenção: X = MATRIZ (várias características)
#            y = VETOR (uma variável alvo)

X = dados[['horas_estudo', 'faltas']]

# =============================================================================
# y = dados['passou']
# =============================================================================
# • y (minúsculo) = Variável ALVO (saída)
# • O que QUEREMOS PREVER
# • y é um VETOR: cada posição = resultado de um aluno
# 
# FORMATO: y.shape = (300,)
# • 300 valores (um para cada aluno)
# 
# POR QUE y MINÚSCULO?
# =============================================================================
# Convenção: y = VETOR (uma variável alvo)

y = dados['passou']

print("\n📊 FORMATO DOS DADOS:")
print(f"   X: {X.shape}  → {X.shape[0]} alunos, {X.shape[1]} características")
print(f"   y: {y.shape}  → {y.shape[0]} resultados")

# =============================================================================
# DIVIDINDO EM TREINO E TESTE
# =============================================================================
# 
# train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
# =============================================================================
# FUNÇÃO: Divide os dados em duas partes
# 
# EXPLICAÇÃO DOS PARÂMETROS:
# =============================================================================
# 
# 1. X e y: Dados a serem divididos
# 
# 2. test_size=0.3
#    =============
#    • 30% dos dados vão para TESTE
#    • 70% vão para TREINO
#    • Poderia ser 0.2 (20% teste, 80% treino)
#    • 30% é um bom padrão
# 
# 3. random_state=42
#    ================
#    • Semente aleatória
#    • Garante que a divisão seja SEMPRE a mesma
#    • Reproduzível!
# 
# 4. stratify=y
#    ===========
#    • Mantém a PROPORÇÃO de aprovados/reprovados
#    • Se 60% dos alunos passam, 60% do treino passa
#    • E 60% do teste também passa
#    • Evita que um conjunto fique desbalanceado
# 
# RETORNO:
# =============================================================================
# X_treino: Características para TREINO (70%)
# X_teste: Características para TESTE (30%)
# y_treino: Resultados para TREINO (70%)
# y_teste: Resultados para TESTE (30%)
# 
# POR QUE DIVIDIR OS DADOS?
# =============================================================================
# • Treinar e testar com os MESMOS dados engana!
# • O modelo pode DECORAR as respostas
# • Queremos saber se ele REALMENTE APRENDEU
# • Teste com dados NUNCA VISTOS é mais justo

X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, 
    test_size=0.3,
    random_state=42,
    stratify=y
)

print(f"\n📚 DIVISÃO DOS DADOS:")
print(f"   Dados de TREINO:  {len(X_treino)} alunos ({len(X_treino)/len(dados)*100:.1f}%)")
print(f"   Dados de TESTE:   {len(X_teste)} alunos ({len(X_teste)/len(dados)*100:.1f}%)")

# =============================================================================
# CRIANDO O MODELO
# =============================================================================
# 
# DecisionTreeClassifier(max_depth=5, min_samples_split=5, min_samples_leaf=2, random_state=42)
# =============================================================================
# FUNÇÃO: Cria uma Árvore de Decisão com parâmetros específicos
# 
# EXPLICAÇÃO DETALHADA DE CADA PARÂMETRO:
# =============================================================================
# 
# 1. max_depth=5
#    ===========
#    • Profundidade MÁXIMA da árvore
#    • Quantos níveis de perguntas
#    • max_depth=5 → até 5 perguntas seguidas
#    • Por que 5? Bom equilíbrio entre complexidade e simplicidade
#    • Se muito alto (ex: 20) → pode decorar os dados (overfitting)
#    • Se muito baixo (ex: 2) → pode ser muito simples (underfitting)
# 
# 2. min_samples_split=5
#    ===================
#    • Mínimo de AMOSTRAS para DIVIDIR um nó
#    • Se nó tem < 5 alunos, NÃO divide
#    • Evita divisões baseadas em poucos dados
#    • Quanto maior, mais simples a árvore
# 
# 3. min_samples_leaf=2
#    ==================
#    • Mínimo de AMOSTRAS em uma FOLHA
#    • Cada decisão final deve ter ≥ 2 alunos
#    • Evita folhas com apenas 1 aluno
#    • Deixa as decisões mais robustas
# 
# 4. random_state=42
#    ===============
#    • Semente aleatória para reprodução
#    • Mesmo resultado toda vez que rodar
#    • Útil para ensino e debug
# 
# 5. criterion='gini'
#    ================
#    • Critério para escolher a MELHOR pergunta
#    • 'gini': Impureza de Gini (padrão)
#    • 'entropy': Ganho de Informação (mais lento)
#    • Gini é suficiente para este problema
# 
# COMO ESCOLHER OS PARÂMETROS?
# =============================================================================
# • Tente diferentes valores e veja a acurácia
# • Comece com valores padrão e ajuste
# • max_depth=5 é um bom começo
# • Ajuste baseado nos resultados

modelo = DecisionTreeClassifier(
    max_depth=5,
    min_samples_split=5,
    min_samples_leaf=2,
    random_state=42,
    criterion='gini'
)

print("\n🌳 CRIANDO A ÁRVORE DE DECISÃO...")
print(f"   Modelo: DecisionTreeClassifier")
print(f"   Profundidade máxima: 5")
print(f"   Mínimo por divisão: 5 alunos")
print(f"   Mínimo por folha: 2 alunos")

# =============================================================================
# TREINANDO O MODELO
# =============================================================================
# 
# modelo.fit(X_treino, y_treino)
# =============================================================================
# FUNÇÃO: .fit(X, y) = TREINA o modelo
# 
# O QUE ACONTECE DURANTE O TREINO?
# =============================================================================
# 1. O modelo recebe os dados de TREINO
# 2. Analisa TODOS os alunos (X_treino, y_treino)
# 3. Encontra padrões: "Alunos com X características tendem a y"
# 4. Constrói a árvore de decisão
# 5. Cria regras (perguntas) para classificar alunos
# 
# EXEMPLO DE APRENDIZADO:
# =============================================================================
# O modelo percebe:
# • Alunos com >10 faltas → todos REPROVADOS
# • Alunos com ≤10 faltas e >5h de estudo → maioria APROVADOS
# • Alunos com ≤10 faltas e <5h de estudo → variado
# 
# ELE APRENDE ESSAS REGRAS SOZINHO!
# =============================================================================

print("\n🤖 TREINANDO O MODELO...")
modelo.fit(X_treino, y_treino)
print("✅ Modelo treinado com sucesso!")

# =============================================================================
# PASSO 7: AVALIANDO O MODELO
# =============================================================================
# 
# POR QUE AVALIAR?
# =============================================================================
# • Saber se o modelo APRENDEU bem
# • Entender os ERROS que ele comete
# • Saber se podemos CONFIAR nas previsões
# • Comparar diferentes modelos

print("\n" + "="*70)
print("📊 AVALIANDO O MODELO (TESTANDO O APRENDIZADO)")
print("="*70)

# =============================================================================
# FAZENDO PREVISÕES
# =============================================================================
# 
# modelo.predict(X_teste)
# =============================================================================
# FUNÇÃO: .predict(X) = FAZ PREVISÕES
# 
# O QUE FAZ?
# =============================================================================
# • Recebe os dados de TESTE (que o modelo NUNCA viu)
# • Aplica as regras que aprendeu durante o treino
# • Retorna 0 (REPROVADO) ou 1 (APROVADO) para cada aluno
# 
# COMO ELE FAZ A PREVISÃO?
# =============================================================================
# Para cada aluno no X_teste:
# 1. Começa na raiz da árvore
# 2. Responde às perguntas (nós)
# 3. Segue os ramos (SIM ou NÃO)
# 4. Chega em uma folha
# 5. Retorna a decisão da folha

y_previsto = modelo.predict(X_teste)

print("\n🔮 PREVISÕES FEITAS PARA OS ALUNOS DE TESTE:")
print(f"   {len(y_previsto)} alunos previstos")

# =============================================================================
# COMPARANDO PREVISÕES COM REALIDADE
# =============================================================================
# 
# Cria uma tabela de comparação
# =============================================================================
# • Real: O resultado VERDADEIRO (y_teste)
# • Previsto: O que o modelo PREVIU (y_previsto)
# • Acertou?: Compara os dois

comparacao = pd.DataFrame({
    'Real': y_teste.values,
    'Previsto': y_previsto,
    'Acertou?': y_teste.values == y_previsto
})
print("\n📋 Primeiras 10 comparações (Real x Previsto):")
print(comparacao.head(10).to_string())

# =============================================================================
# ACURÁCIA
# =============================================================================
# 
# accuracy_score(y_teste, y_previsto)
# =============================================================================
# FUNÇÃO: Calcula a PORCENTAGEM DE ACERTOS
# 
# FÓRMULA:
# =============================================================================
# Acurácia = (Número de Acertos) / (Total de Previsões)
# 
# EXEMPLO:
# =============================================================================
# • 90 alunos testados
# • 81 previsões corretas
# • Acurácia = 81/90 = 0.90 = 90%
# 
# INTERPRETAÇÃO:
# =============================================================================
# • 90%+ = Excelente (modelo muito bom)
# • 80-90% = Muito bom
# • 70-80% = Bom
# • 60-70% = Razoável (pode melhorar)
# • Abaixo de 60% = Ruim (algo está errado)

acuracia = accuracy_score(y_teste, y_previsto)
print(f"\n🎯 ACURÁCIA DO MODELO: {acuracia:.2%}")
print(f"   → O modelo acertou {acuracia*100:.1f}% das previsões")

# =============================================================================
# MATRIZ DE CONFUSÃO
# =============================================================================
# 
# confusion_matrix(y_teste, y_previsto)
# =============================================================================
# FUNÇÃO: Cria uma MATRIZ DE CONFUSÃO
# 
# O QUE É A MATRIZ DE CONFUSÃO?
# =============================================================================
# É uma TABELA que mostra detalhadamente os ACERTOS e ERROS
# 
# ESTRUTURA:
# =============================================================================
#                      PREVISÃO DO MODELO
#                    REPROVOU   APROVOU
# REAL   REPROVOU      TN         FP
#        APROVOU       FN         TP
# 
# ONDE:
# =============================================================================
# • TN: True Negative → Acertou que era REPROVADO
# • TP: True Positive → Acertou que era APROVADO
# • FP: False Positive → Errou (disse APROVADO, era REPROVADO)
#   → Também chamado de "Erro Tipo I" ou "Falso Alarm"
# • FN: False Negative → Errou (disse REPROVADO, era APROVADO)
#   → Também chamado de "Erro Tipo II" ou "Falso Negativo"

matriz = confusion_matrix(y_teste, y_previsto)

print("\n📊 MATRIZ DE CONFUSÃO:")
print("="*50)
print("                    PREVISÃO DO MODELO")
print("                 REPROVOU    APROVOU")
print(f"   REAL  REPROVOU    {matriz[0][0]:3d}       {matriz[0][1]:3d}")
print(f"         APROVOU     {matriz[1][0]:3d}       {matriz[1][1]:3d}")
print("="*50)

# =============================================================================
# CLASSIFICATION REPORT
# =============================================================================
# 
# classification_report(y_teste, y_previsto, target_names=[...])
# =============================================================================
# FUNÇÃO: Gera relatório detalhado de métricas
# 
# MÉTRICAS CALCULADAS:
# =============================================================================
# 
# 1. PRECISION (Precisão)
#    ====================
#    • Das vezes que o modelo disse APROVADO, quantas ACERTOU?
#    • Fórmula: TP / (TP + FP)
#    • Exemplo: Se disse que 10 passariam e 8 passaram → 80%
#    • Quanto maior, melhor (menos Falsos Positivos)
# 
# 2. RECALL (Sensibilidade)
#    ======================
#    • Dos alunos que APROVARAM, quantos o modelo identificou?
#    • Fórmula: TP / (TP + FN)
#    • Exemplo: Se 10 passaram e o modelo identificou 8 → 80%
#    • Quanto maior, melhor (menos Falsos Negativos)
# 
# 3. F1-SCORE
#    =========
#    • Média harmônica entre PRECISION e RECALL
#    • Fórmula: 2 * (P * R) / (P + R)
#    • Equilibra as duas métricas
#    • Quanto maior, melhor (mais próximo de 1.0)

print("\n📊 RELATÓRIO DE CLASSIFICAÇÃO DETALHADO:")
print("-" * 70)
print(classification_report(y_teste, y_previsto, 
                          target_names=['❌ REPROVOU', '✅ APROVOU']))

# =============================================================================
# PASSO 8: VISUALIZANDO A ÁRVORE DE DECISÃO
# =============================================================================

print("\n" + "="*70)
print("🌳 VISUALIZANDO A ÁRVORE DE DECISÃO (COMO O MODELO PENSA)")
print("="*70)

plt.figure(figsize=(24, 14))

# =============================================================================
# tree.plot_tree()
# =============================================================================
# FUNÇÃO: Desenha a ÁRVORE DE DECISÃO
# 
# PARÂMETROS EXPLICADOS:
# =============================================================================
# • modelo: O modelo treinado
# • feature_names: Nomes das variáveis (para os nós)
# • class_names: Nomes das classes (para as folhas)
# • filled=True: Pinta os nós com cores
#   - Verde: Mais APROVADOS
#   - Vermelho: Mais REPROVADOS
#   - Quanto mais escuro, mais PURO
# • rounded=True: Borda arredondada
# • fontsize=10: Tamanho da fonte
# • proportion=True: Mostra proporção de amostras
# • impurity=False: Não mostra valor de Gini

tree.plot_tree(
    modelo,
    feature_names=['⭐ Horas Estudo', '📅 Faltas'],
    class_names=['❌ REPROVOU', '✅ APROVOU'],
    filled=True,
    rounded=True,
    fontsize=10,
    proportion=True,
    impurity=False
)

plt.title('🌳 ÁRVORE DE DECISÃO - COMO O MODELO TOMA DECISÕES?', 
          fontsize=18, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig('arvore_decisao_com_regra.png', dpi=150, bbox_inches='tight')
print("✅ Árvore salva como 'arvore_decisao_com_regra.png'")
plt.show()

# =============================================================================
# PASSO 9: FUNÇÃO PARA PREVER NOVOS ALUNOS
# =============================================================================
# 
# def prever_aluno(horas_estudo, faltas):
# =============================================================================
# FUNÇÃO: Previne se um NOVO aluno vai passar ou reprovar
# 
# DEFINIÇÃO DE FUNÇÃO:
# =============================================================================
# def nome_funcao(parametros):
#     # Bloco de código
#     return valor
# 
# EXPLICAÇÃO:
# =============================================================================
# • def: Palavra-chave para definir função
# • prever_aluno: Nome da função (escolhemos)
# • (horas_estudo, faltas): Parâmetros (entrada)
# • return: O que a função RETORNA (saída)
# 
# POR QUE CRIAR FUNÇÕES?
# =============================================================================
# • Reutilizar código (não repetir)
# • Organizar melhor o código
# • Fácil de testar e modificar
# • Fácil de entender (dividir problemas grandes)

def prever_aluno(horas_estudo, faltas):
    """
    🔮 FUNÇÃO: prever_aluno(horas_estudo, faltas)
    
    O QUE FAZ: Prevê se um aluno será APROVADO ou REPROVADO
    
    PARÂMETROS:
    ============================================================================
    horas_estudo: float (0-10) - Horas de estudo por dia
    faltas: int (0-40) - Número de faltas
    
    RETORNO:
    ============================================================================
    resultado: str - "✅ APROVADO" ou "❌ REPROVADO"
    probabilidade: float (0-1) - Chance de passar
    motivo: str - Explicação da decisão
    
    COMO FUNCIONA:
    ============================================================================
    1. PRIMEIRO: Verifica a regra de 25% de faltas
       → Se faltas > 10 → REPROVADO (regra automática)
    
    2. SEGUNDO: Se faltas ≤ 10, usa o modelo preditivo
       → O modelo analisa horas de estudo e faltas
       → Retorna a previsão e probabilidade
    """
    
    # =========================================================================
    # PASSO 1: REGRA DE FALTAS (25%)
    # =========================================================================
    # Esta é uma regra FIXA que o modelo sempre respeita
    # É aplicada ANTES do modelo preditivo
    if faltas > 10:
        # REPROVA AUTOMATICAMENTE
        # Não usa o modelo, pois a regra é clara
        return "❌ REPROVADO", 0.0, "🔴 Regra: Mais de 10 faltas (25%)"
    
    # =========================================================================
    # PASSO 2: PREVISÃO COM O MODELO
    # =========================================================================
    # Cria um array com os dados do novo aluno
    # np.array([[horas_estudo, faltas]]) → forma 2D como o modelo espera
    novo_aluno = np.array([[horas_estudo, faltas]])
    
    # =========================================================================
    # .predict() - PREVISÃO (0 ou 1)
    # =========================================================================
    # Retorna 0 (REPROVADO) ou 1 (APROVADO)
    previsao = modelo.predict(novo_aluno)[0]
    
    # =========================================================================
    # .predict_proba() - PROBABILIDADE
    # =========================================================================
    # Retorna [prob_reprovar, prob_passar]
    # Exemplo: [0.23, 0.77] → 77% de chance de passar
    probabilidade = modelo.predict_proba(novo_aluno)[0][1]
    
    # Converte o número em texto
    if previsao == 1:
        resultado = "✅ APROVADO"
        motivo = "⭐ Avaliação por horas de estudo"
    else:
        resultado = "❌ REPROVADO"
        motivo = "⭐ Avaliação por horas de estudo"
    
    return resultado, probabilidade, motivo

# =============================================================================
# TESTANDO DIFERENTES CENÁRIOS
# =============================================================================
# 
# LOOP FOR PARA TESTAR VÁRIOS ALUNOS
# =============================================================================
# 
# for horas, faltas, descricao in testes:
# =============================================================================
# • testes é uma LISTA de tuplas
# • Cada tupla tem 3 elementos: (horas, faltas, descricao)
# • O loop DESEMPACOTA cada tupla nas variáveis
# 
# O QUE É DESEMPACOTAR?
# =============================================================================
# (8, 2, "Aluno estudioso")
# horas = 8, faltas = 2, descricao = "Aluno estudioso"

testes = [
    (8, 2, "📚 Aluno estudioso com poucas faltas"),
    (2, 15, "😢 Aluno com muitas faltas (mesmo estudando pouco)"),
    (9, 11, "⚠️ Aluno com 11 faltas (1 acima do limite)"),
    (5, 5, "📖 Aluno com estudo médio e faltas OK"),
    (10, 0, "🌟 Aluno perfeito (muito estudo, 0 faltas)"),
    (1, 35, "🚫 Aluno com muitas faltas e pouco estudo"),
    (6, 10, "✅ Aluno exatamente no limite (10 faltas)"),
    (3, 10, "📊 Aluno no limite mas com pouco estudo"),
    (0, 0, "🤔 Aluno que não estuda mas não falta"),
]

# =============================================================================
# INTERPOLAÇÃO DE STRINGS (f-strings)
# =============================================================================
# 
# f"Texto {variavel}"
# =============================================================================
# Coloca o VALOR da variável dentro do texto
# 
# EXEMPLOS:
# =============================================================================
# horas = 8
# f"{horas}h" → "8h"
# f"Chance: {prob:.1%}" → "Chance: 87.5%"

for horas, faltas, descricao in testes:
    resultado, prob, motivo = prever_aluno(horas, faltas)
    
    print(f"\n{descricao}")
    print(f"   ⭐ Horas de estudo: {horas}h | 📅 Faltas: {faltas}")
    print(f"   📌 Resultado: {resultado}")
    print(f"   📊 Chance de passar: {prob:.1%}")
    print(f"   💡 Motivo: {motivo}")

# =============================================================================
# PASSO 10: ANÁLISE DA IMPORTÂNCIA DAS VARIÁVEIS
# =============================================================================
# 
# .feature_importances_
# =============================================================================
# ATRIBUTO: Quanto cada variável influenciou as decisões
# 
# O QUE RETORNA?
# =============================================================================
# • Array com a IMPORTÂNCIA de cada variável
# • Soma = 1.0 (100%)
# • Quanto maior, mais IMPORTANTE
# 
# COMO É CALCULADO?
# =============================================================================
# • O modelo mede quanto CADA VARIÁVEL reduz o GINI
# • Variáveis que reduzem mais o GINI são mais importantes
# • Somatória de todas as reduções = 1.0
# 
# INTERPRETAÇÃO:
# =============================================================================
# • Importância alta = variável é CRUCIAL para a decisão
# • Importância baixa = variável tem POUCO impacto
# • Se uma variável tem 0, NÃO é usada

print("\n" + "="*70)
print("📊 ANÁLISE DA IMPORTÂNCIA DAS VARIÁVEIS")
print("="*70)

importancia = modelo.feature_importances_

print("\n📊 IMPORTÂNCIA DE CADA FATOR NA DECISÃO:")
print("-" * 50)
print(f"   ⭐ Horas de estudo: {importancia[0]*100:.1f}%")
print(f"   📅 Faltas:          {importancia[1]*100:.1f}%")
print("-" * 50)
print(f"   Soma:              {(importancia[0] + importancia[1])*100:.1f}%")

# =============================================================================
# GRÁFICO DE IMPORTÂNCIA
# =============================================================================

plt.figure(figsize=(10, 6))

plt.bar(['⭐ Horas de Estudo', '📅 Faltas'], importancia, 
        color=['blue', 'red'], alpha=0.7, edgecolor='black', linewidth=2)

for i, v in enumerate(importancia):
    plt.text(i, v + 0.02, f'{v*100:.1f}%', ha='center', fontsize=14, fontweight='bold')

plt.ylabel('📊 Importância', fontsize=14, fontweight='bold')
plt.title('📊 IMPORTÂNCIA DE CADA FATOR NA DECISÃO DO MODELO', 
          fontsize=16, fontweight='bold')
plt.ylim(0, max(importancia) * 1.2)
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('importancia_variaveis.png', dpi=150)
print("✅ Gráfico salvo: 'importancia_variaveis.png'")
plt.show()

# =============================================================================
# PASSO 11: ANÁLISE DO IMPACTO DA REGRA DE FALTAS
# =============================================================================

print("\n" + "="*70)
print("🔍 ANÁLISE DO IMPACTO DA REGRA DE 25% DE FALTAS")
print("="*70)

# =============================================================================
# ANÁLISE POR FAIXA DE FALTAS
# =============================================================================

print("\n📊 TAXA DE APROVAÇÃO POR FAIXA DE FALTAS:")
print("-" * 70)

faixas_analise = [
    (0, 3, "0-3 faltas"),
    (4, 6, "4-6 faltas"),
    (7, 10, "7-10 faltas"),
    (11, 15, "11-15 faltas"),
    (16, 20, "16-20 faltas"),
    (21, 100, "21+ faltas"),
]

for min_f, max_f, label in faixas_analise:
    # FILTRA ALUNOS NA FAIXA
    grupo = dados[(dados['faltas'] >= min_f) & (dados['faltas'] <= max_f)]
    
    if len(grupo) > 0:
        aprovados = grupo[grupo['passou'] == 1]
        taxa = len(aprovados) / len(grupo) * 100
        
        if taxa == 0:
            status = "🔴 NENHUM APROVADO"
        elif taxa < 30:
            status = "🔴 BAIXA aprovação"
        elif taxa < 60:
            status = "🟡 MÉDIA aprovação"
        elif taxa < 80:
            status = "🟢 BOA aprovação"
        else:
            status = "🌟 ALTA aprovação"
        
        print(f"   {label}: {len(grupo):3d} alunos → {taxa:5.1f}% aprovados  ({status})")
    else:
        print(f"   {label}: 0 alunos")

# =============================================================================
# PASSO 12: SALVANDO O MODELO
# =============================================================================

print("\n" + "="*70)
print("💾 SALVANDO O MODELO E OS DADOS")
print("="*70)

# =============================================================================
# joblib.dump()
# =============================================================================
# FUNÇÃO: SALVA um objeto Python em um arquivo
# 
# PARÂMETROS:
# =============================================================================
# • modelo: Objeto a ser salvo
# • 'modelo.pkl': Nome do arquivo (.pkl = pickle)
# 
# COMO FUNCIONA?
# =============================================================================
# • Serializa o objeto (converte para bytes)
# • Salva no disco (arquivo)
# • Pode ser carregado depois com joblib.load()
# 
# POR QUE USAR JOBLIB?
# =============================================================================
# • Mais rápido que pickle padrão para arrays numpy
# • Compressão automática
# • Ideal para modelos de Machine Learning

import joblib
joblib.dump(modelo, 'modelo_previsor_com_regra.pkl')
print("✅ Modelo salvo: 'modelo_previsor_com_regra.pkl'")

# =============================================================================
# .to_csv()
# =============================================================================
# FUNÇÃO: Salva DataFrame em arquivo CSV
# 
# PARÂMETROS:
# =============================================================================
# • 'dados.csv': Nome do arquivo
# • index=False: Não salva o índice (número das linhas)
# 
# O QUE É CSV?
# =============================================================================
# • Comma Separated Values
# • Formato de tabela em texto
# • Pode ser aberto no Excel
# • Fácil de compartilhar

dados.to_csv('dados_alunos_com_regra.csv', index=False)
print("✅ Dados salvos: 'dados_alunos_com_regra.csv'")

# =============================================================================
# PASSO 13: TESTE INTERATIVO
# =============================================================================

print("\n" + "="*70)
print("🎮 TESTE INTERATIVO - PREVEJA UM ALUNO")
print("="*70)

# =============================================================================
# TRY/EXCEPT - TRATAMENTO DE ERROS
# =============================================================================
# 
# try:
#     # Código que PODE dar erro
# except:
#     # O que fazer se der erro
# 
# POR QUE USAR?
# =============================================================================
# • Evita que o programa pare completamente
# • Permite dar mensagens amigáveis de erro
# • Trata entradas inválidas (ex: letras em vez de números)

try:
    print("\n📝 Digite os dados de um aluno para prever:")
    print("-" * 50)
    
    # =========================================================================
    # input() - LENDO DADOS DO USUÁRIO
    # =========================================================================
    # FUNÇÃO: input("mensagem")
    # O QUE FAZ: Espera o usuário digitar algo e pressionar Enter
    # RETORNA: O texto digitado (como string)
    # 
    # float() - CONVERTE TEXTO PARA NÚMERO DECIMAL
    # =========================================================================
    # FUNÇÃO: float(texto)
    # O QUE FAZ: Converte "7.5" para 7.5
    # 
    # int() - CONVERTE TEXTO PARA NÚMERO INTEIRO
    # =========================================================================
    # FUNÇÃO: int(texto)
    # O QUE FAZ: Converte "10" para 10
    
    horas = float(input("   ⭐ Horas de estudo por dia (0-10): "))
    faltas = float(input("   📅 Número de faltas (0-40): "))
    
    # =========================================================================
    # VALIDAÇÃO DOS DADOS
    # =========================================================================
    # Verifica se os valores estão dentro dos limites
    # Se não estiverem, ajusta automaticamente
    
    if horas < 0 or horas > 10:
        print("⚠️ Horas devem estar entre 0 e 10!")
        horas = max(0, min(10, horas))
        print(f"   Ajustado para: {horas}h")
    
    if faltas < 0 or faltas > 40:
        print("⚠️ Faltas devem estar entre 0 e 40!")
        faltas = max(0, min(40, faltas))
        print(f"   Ajustado para: {faltas} faltas")
    
    # FAZ A PREVISÃO
    resultado, prob, motivo = prever_aluno(horas, faltas)
    
    print("\n" + "="*50)
    print("📊 RESULTADO DA PREVISÃO")
    print("="*50)
    print(f"\n   {resultado}")
    print(f"   📊 Chance de passar: {prob:.1%}")
    print(f"   💡 {motivo}")
    
except Exception as e:
    print("\n⚠️ Ops! Algo deu errado.")
    print("   Certifique-se de digitar números válidos.")
    print("   Execute novamente e tente com números como: 7, 3")

# =============================================================================
# PASSO 14: RELATÓRIO FINAL
# =============================================================================

print("\n" + "="*70)
print("📝 RELATÓRIO FINAL - RESUMO DO PROJETO")
print("="*70)

print(f"""
✅ MODELO TREINADO E AVALIADO COM SUCESSO!

📊 RESULTADOS DO MODELO:
   • Acurácia: {acuracia:.2%} ({acuracia*100:.1f}% de acertos)
   • Matriz de Confusão:
     - Acertou REPROVADOS: {matriz[0][0]} alunos
     - Acertou APROVADOS:  {matriz[1][1]} alunos
     - Erros totais:       {matriz[0][1] + matriz[1][0]} alunos
   • Importância:
     - Faltas:          {importancia[1]*100:.1f}%
     - Horas de estudo: {importancia[0]*100:.1f}%

📋 REGRA DE 25% DE FALTAS:
   • Limite: 10 faltas (25% de 40)
   • Acima do limite: REPROVAÇÃO AUTOMÁTICA
   • Abaixo do limite: Avaliação por horas de estudo

🎯 O QUE APRENDEMOS:
   1. ANÁLISE PREDITIVA: Usar dados passados para prever o futuro
   2. ÁRVORE DE DECISÃO: Modelo que cria perguntas para tomar decisões
   3. AVALIAÇÃO: Acurácia, Matriz de Confusão, Importância
   4. REGRAS: Podemos combinar regras fixas com modelos
""")

print("="*70)
print("🌟 PROJETO CONCLUÍDO! PARABÉNS! 🌟")
print("="*70)
