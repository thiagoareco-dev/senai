# -*- coding: utf-8 -*-
"""
====================================================================================
   SISTEMA INTELIGENTE DE PRECIFICAÇÃO DE IMÓVEIS  —  PADRÃO VISUAL SENAI / FIESC
====================================================================================

   Aula.....: Machine Learning aplicado à precificação de imóveis
   Interface: Tkinter (biblioteca padrão do Python — sem dependências extras de GUI)
   Modelos..: Regressão Linear Múltipla + Regressão Polinomial (grau 2)

   Este arquivo é DIDÁTICO. Todo o código está extensamente comentado, de forma
   que o aluno consiga acompanhar linha a linha, como se fosse uma apostila.

   Compatível com Python 3.10 ou superior.

   Execução:
       python precificacao_imoveis_senai.py

====================================================================================
"""


# ==================================================================================
# MÓDULO 1 — VERIFICAÇÃO E INSTALAÇÃO AUTOMÁTICA DE DEPENDÊNCIAS
# ==================================================================================
#
# Antes de importarmos as bibliotecas externas, garantimos que elas estejam
# instaladas no ambiente Python atual. Se não estiverem, o próprio script se
# encarrega de instalá-las via pip, evitando que o aluno precise fazer isso
# manualmente. As bibliotecas verificadas são:
#
#   - numpy         → cálculo numérico eficiente
#   - pandas        → manipulação de tabelas (DataFrame)
#   - matplotlib    → geração de gráficos (usado embutido no Tkinter)
#   - scikit-learn  → modelos de Machine Learning
#
# O Tkinter (biblioteca de interface gráfica) já vem instalado com o Python
# na maioria dos sistemas operacionais, portanto não precisa ser verificado.

import importlib   # Verifica, em tempo de execução, se um módulo pode ser importado.
import subprocess  # Executa comandos externos (ex.: pip install).
import sys         # Fornece acesso ao interpretador Python atual.


def verificar_e_instalar_bibliotecas() -> None:
    """
    Percorre um dicionário de bibliotecas necessárias e instala, via pip,
    somente aquelas que ainda não estejam disponíveis no ambiente Python.
    """

    # Dicionário: chave = nome usado no import; valor = nome do pacote no pip.
    # (Note que o nome do pacote pip pode diferir do nome do import — por
    #  exemplo, o pacote "scikit-learn" é importado como "sklearn".)
    bibliotecas_necessarias = {
        "numpy": "numpy",
        "pandas": "pandas",
        "matplotlib": "matplotlib",
        "sklearn": "scikit-learn",
    }

    for nome_import, nome_pacote_pip in bibliotecas_necessarias.items():
        try:
            importlib.import_module(nome_import)
            print(f"[OK]    Biblioteca '{nome_import}' já está instalada.")
        except ImportError:
            print(f"[AVISO] Biblioteca '{nome_import}' não encontrada. Instalando...")
            subprocess.check_call(
                [sys.executable, "-m", "pip", "install", nome_pacote_pip]
            )
            print(f"[OK]    Biblioteca '{nome_import}' instalada com sucesso.")


# Chamamos a função imediatamente, antes de qualquer import externo.
verificar_e_instalar_bibliotecas()


# ==================================================================================
# MÓDULO 2 — IMPORTAÇÃO DAS BIBLIOTECAS
# ==================================================================================
#
# Uma vez garantida a existência das dependências, importamos tudo o que
# será usado no restante do programa.

import tkinter as tk                      # Biblioteca padrão de interface gráfica.
from tkinter import ttk                   # Widgets "temáticos" (mais modernos).
from tkinter import messagebox            # Caixas de diálogo (info, warning, error).
from tkinter import font as tkfont        # Manipulação de fontes tipográficas.

import numpy as np                        # Cálculo numérico e geração aleatória.
import pandas as pd                       # Manipulação de tabelas (DataFrames).

import matplotlib                         # Motor de gráficos.
matplotlib.use("TkAgg")                   # Backend do matplotlib para Tkinter.
import matplotlib.pyplot as plt           # Interface de plotagem.
from matplotlib.figure import Figure      # Classe Figure (para uso embutido).
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,                    # Canvas do matplotlib dentro do Tkinter.
    NavigationToolbar2Tk,                 # Barra de ferramentas do matplotlib.
)

from sklearn.preprocessing import PolynomialFeatures   # Transformador polinomial.
from sklearn.linear_model import LinearRegression      # Modelo de regressão linear.
from sklearn.model_selection import train_test_split   # Divisão treino/teste.
from sklearn.metrics import mean_squared_error, r2_score  # Métricas de avaliação.


# ==================================================================================
# MÓDULO 3 — IDENTIDADE VISUAL SENAI / FIESC
# ==================================================================================
#
# Aqui centralizamos toda a paleta de cores e a tipografia padrão da
# instituição SENAI/FIESC, seguindo a mesma referência usada nos documentos
# oficiais (Plano de Ensino, Portfólio DICORP etc.). Manter esses valores
# centralizados torna a manutenção da interface muito mais simples.

# ------------------ PALETA DE CORES INSTITUCIONAL ------------------
COR_AZUL_ESCURO   = "#1F4E79"   # Cabeçalho institucional (azul FIESC).
COR_AZUL_MEDIO    = "#2E75B6"   # Barras de seção e destaques.
COR_AZUL_CLARO    = "#D6E4F0"   # Fundo de células/labels.
COR_AZUL_MUITO_CLARO = "#EBF3FB"  # Linhas alternadas em tabelas.
COR_AZUL_LINK     = "#0070C0"   # Botões primários / links.
COR_BRANCO        = "#FFFFFF"   # Textos sobre fundo escuro.
COR_CINZA_FUNDO   = "#F5F7FA"   # Fundo geral da aplicação (neutro claro).
COR_CINZA_BORDA   = "#CED4DA"   # Bordas suaves.
COR_TEXTO_ESCURO  = "#212529"   # Cor padrão do texto sobre fundo claro.
COR_TEXTO_SUAVE   = "#495057"   # Texto secundário (subtítulos, hint).
COR_VERDE_OK      = "#10B981"   # Indicadores positivos (bom R², sucesso).
COR_LARANJA_ALERTA = "#F59E0B"  # Indicadores de atenção.
COR_VERMELHO_ERRO = "#DC3545"   # Indicadores de erro.

# ------------------ TIPOGRAFIA INSTITUCIONAL ------------------
# Escolhemos "Segoe UI" (Windows) como fonte principal por ser próxima da
# identidade tipográfica dos documentos SENAI/FIESC. Caso o sistema não
# possua Segoe UI (Linux/macOS), o Tkinter cai automaticamente para uma
# fonte substituta compatível (sans-serif do sistema).
NOME_FONTE_PRINCIPAL = "Segoe UI"
NOME_FONTE_MONO      = "Consolas"

FONTE_TITULO_PRINCIPAL = (NOME_FONTE_PRINCIPAL, 18, "bold")
FONTE_SUBTITULO        = (NOME_FONTE_PRINCIPAL, 11)
FONTE_SECAO            = (NOME_FONTE_PRINCIPAL, 13, "bold")
FONTE_ROTULO           = (NOME_FONTE_PRINCIPAL, 10)
FONTE_ROTULO_BOLD      = (NOME_FONTE_PRINCIPAL, 10, "bold")
FONTE_CORPO            = (NOME_FONTE_PRINCIPAL, 10)
FONTE_CORPO_PEQUENA    = (NOME_FONTE_PRINCIPAL, 9)
FONTE_BOTAO            = (NOME_FONTE_PRINCIPAL, 10, "bold")
FONTE_DADOS_MONO       = (NOME_FONTE_MONO, 10)
FONTE_RESULTADO_GRANDE = (NOME_FONTE_PRINCIPAL, 28, "bold")


# ==================================================================================
# MÓDULO 4 — CAMADA DE MACHINE LEARNING (BACKEND)
# ==================================================================================
#
# Toda a lógica de ciência de dados fica isolada neste módulo. A interface
# gráfica (Tkinter) apenas CONSUMIRÁ essas funções, sem se preocupar com
# a matemática por trás delas. Essa separação (backend x frontend) é uma
# boa prática de engenharia de software.


# ------------------------ 4.1  GERAÇÃO DA BASE DE DADOS ------------------------
def gerar_base_de_dados(quantidade_imoveis: int = 200) -> pd.DataFrame:
    """
    Gera uma base fictícia — porém coerente — de imóveis, contendo variáveis
    que normalmente influenciam o preço no mundo real (área, quartos, idade,
    tipo, condição, condomínio, IPTU etc.).

    A "semente" (seed) fixa garante que todos os alunos vejam exatamente os
    mesmos dados a cada execução — essencial para uma aula reprodutível.
    """
    np.random.seed(42)

    # Variáveis contínuas (números reais).
    area_construida = np.random.uniform(40, 400, quantidade_imoveis)
    area_terreno    = area_construida + np.random.uniform(0, 300, quantidade_imoveis)
    valor_condominio = np.random.uniform(0, 1500, quantidade_imoveis)
    iptu = area_construida * np.random.uniform(8, 20, quantidade_imoveis)

    # Variáveis discretas (números inteiros).
    quartos            = np.random.randint(1, 6, quantidade_imoveis)
    banheiros          = np.random.randint(1, 5, quantidade_imoveis)
    vagas              = np.random.randint(0, 5, quantidade_imoveis)
    idade_imovel       = np.random.randint(0, 41, quantidade_imoveis)
    area_risco         = np.random.randint(1, 6, quantidade_imoveis)
    estado_conservacao = np.random.randint(1, 6, quantidade_imoveis)

    # Variável categórica: Casa ou Apartamento.
    tipo_imovel = np.random.choice(["Casa", "Apartamento"], quantidade_imoveis)

    # ---------- Cálculo do preço "real" (variável alvo) ----------
    # Fórmula sintética que combina as variáveis + ruído aleatório para
    # simular a imprevisibilidade do mercado real.
    preco_base = (
        area_construida * 3500       # cada m² construído agrega valor
        + area_terreno * 500          # terreno agrega, mas em menor escala
        + quartos * 15000             # cada quarto extra agrega valor
        + banheiros * 10000           # cada banheiro extra agrega valor
        + vagas * 12000               # cada vaga de garagem agrega valor
        - idade_imovel * 2500         # imóveis mais velhos desvalorizam
        + estado_conservacao * 20000  # bom estado valoriza fortemente
        - area_risco * 15000          # áreas de risco reduzem o valor
        - valor_condominio * 10       # condomínio alto reduz atratividade
        + 50000                       # valor mínimo estrutural
    )

    # Casas valem, em média, um pouco mais que apartamentos nesta simulação.
    ajuste_tipo = np.where(tipo_imovel == "Casa", 20000, 0)
    preco_base = preco_base + ajuste_tipo

    # Ruído gaussiano (média 0, desvio padrão R$ 30.000) — simula a
    # imprevisibilidade natural do mercado.
    ruido = np.random.normal(0, 30000, quantidade_imoveis)
    preco_real = np.clip(preco_base + ruido, 50000, None)

    base = pd.DataFrame({
        "area_construida":    area_construida.round(2),
        "area_terreno":       area_terreno.round(2),
        "quartos":            quartos,
        "banheiros":          banheiros,
        "vagas_garagem":      vagas,
        "idade_imovel":       idade_imovel,
        "tipo_imovel":        tipo_imovel,
        "area_risco":         area_risco,
        "estado_conservacao": estado_conservacao,
        "valor_condominio":   valor_condominio.round(2),
        "iptu":               iptu.round(2),
        "preco_real":         preco_real.round(2),
    })
    return base


# ------------------------ 4.2  TRATAMENTO DOS DADOS ------------------------
def tratar_dados(base_dados: pd.DataFrame):
    """
    Converte variáveis categóricas em numéricas e separa X (features) de
    y (alvo). Modelos de ML só compreendem números — daí a necessidade do
    encoding.
    """
    base_tratada = base_dados.copy()
    base_tratada["tipo_imovel"] = base_tratada["tipo_imovel"].map({
        "Casa": 0,
        "Apartamento": 1,
    })
    X = base_tratada.drop(columns=["preco_real"])
    y = base_tratada["preco_real"]
    return X, y, base_tratada


# ------------------------ 4.3  REGRESSÃO LINEAR MÚLTIPLA ------------------------
def treinar_regressao_linear(X_treino, y_treino) -> LinearRegression:
    """
    Ajusta um modelo de Regressão Linear Múltipla:
        y = b0 + b1*x1 + b2*x2 + ... + bn*xn
    """
    modelo = LinearRegression()
    modelo.fit(X_treino, y_treino)
    return modelo


# ------------------------ 4.4  REGRESSÃO POLINOMIAL ------------------------
def treinar_regressao_polinomial(X_treino, y_treino, X_teste, grau: int = 2):
    """
    Aplica transformação polinomial (grau 2 por padrão) e treina uma
    regressão linear sobre as novas variáveis. Isso permite capturar
    relações NÃO LINEARES entre as features e o alvo.
    """
    transformador = PolynomialFeatures(degree=grau)
    X_treino_poly = transformador.fit_transform(X_treino)
    X_teste_poly  = transformador.transform(X_teste)
    modelo = LinearRegression()
    modelo.fit(X_treino_poly, y_treino)
    return modelo, transformador, X_treino_poly, X_teste_poly


# ------------------------ 4.5  AVALIAÇÃO DO MODELO ------------------------
def avaliar_modelo(y_real, y_previsto) -> dict:
    """
    Calcula as três métricas mais usadas em regressão:
        R²   — quanto da variabilidade dos dados o modelo explica.
        MSE  — erro quadrático médio.
        RMSE — raiz do MSE, na mesma unidade do alvo (facilita interpretação).
    """
    r2 = r2_score(y_real, y_previsto)
    mse = mean_squared_error(y_real, y_previsto)
    rmse = float(np.sqrt(mse))
    return {"r2": float(r2), "mse": float(mse), "rmse": rmse}


# ------------------------ 4.6  PREDIÇÃO DE UM NOVO IMÓVEL ------------------------
def prever_preco_imovel(
    dados_imovel: dict,
    colunas_x: list,
    transformador_polinomial: PolynomialFeatures,
    modelo_polinomial: LinearRegression,
) -> float:
    """
    Recebe um dicionário com as características do imóvel, aplica a mesma
    transformação polinomial usada no treino e retorna o preço estimado.
    """
    novo = pd.DataFrame([dados_imovel])[colunas_x]  # respeita a ORDEM das colunas
    novo_poly = transformador_polinomial.transform(novo)
    preco = float(modelo_polinomial.predict(novo_poly)[0])
    return max(preco, 0.0)   # não permite preço negativo


# ------------------------ 4.7  CLASSIFICAÇÃO POR FAIXA DE MERCADO ------------------------
def classificar_imovel(preco_previsto: float) -> str:
    """
    IMPORTANTE (didático): esta função NÃO é Machine Learning. É apenas uma
    REGRA DE NEGÓCIO em cascata (if/elif/else), aplicada como pós-processamento
    sobre o preço já estimado pelo modelo.
    """
    if preco_previsto <= 300_000:
        return "Econômico"
    elif preco_previsto <= 600_000:
        return "Intermediário"
    elif preco_previsto <= 1_000_000:
        return "Alto Padrão"
    else:
        return "Luxo"


# ==================================================================================
# MÓDULO 5 — FORMATAÇÃO E UTILITÁRIOS
# ==================================================================================

def formatar_valor_em_reais(valor: float) -> str:
    """
    Converte um número em uma string formatada no padrão monetário
    brasileiro (R$ 1.234.567,89).
    """
    americano = f"{valor:,.2f}"
    trocado = americano.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {trocado}"


def cor_para_r2(r2: float) -> str:
    """
    Retorna uma cor para o texto do R² conforme sua qualidade:
        ≥ 0,85  → verde  (excelente)
        ≥ 0,70  → laranja (aceitável)
         < 0,70 → vermelho (ruim)
    """
    if r2 >= 0.85:
        return COR_VERDE_OK
    if r2 >= 0.70:
        return COR_LARANJA_ALERTA
    return COR_VERMELHO_ERRO


# ==================================================================================
# MÓDULO 6 — APLICAÇÃO GRÁFICA (TKINTER)
# ==================================================================================
#
# A partir daqui construímos toda a interface. A classe principal é a
# AplicacaoPrecificacao, que herda de tk.Tk (janela raiz do Tkinter).
# Dentro dela organizamos:
#
#   - Cabeçalho institucional (barra azul escura FIESC + título + subtítulo)
#   - Notebook (abas) com 4 seções principais:
#         Aba 1: Base de Dados & Treino dos Modelos
#         Aba 2: Precificar um novo Imóvel (formulário)
#         Aba 3: Gráficos (matplotlib embutido)
#         Aba 4: Relatório Final consolidado
#   - Rodapé institucional
# ==================================================================================


class AplicacaoPrecificacao(tk.Tk):
    """
    Janela principal da aplicação. Toda a experiência do usuário acontece
    dentro desta classe.
    """

    # ------------------------------------------------------------------
    # CONSTRUTOR
    # ------------------------------------------------------------------
    def __init__(self):
        super().__init__()

        # ---- Estado interno (modelo, dados, métricas etc.) ----
        # Guardamos como atributos de instância para que qualquer método
        # da classe possa acessá-los.
        self.base_dados: pd.DataFrame | None = None
        self.X: pd.DataFrame | None = None
        self.y: pd.Series | None = None
        self.X_treino = None
        self.X_teste = None
        self.y_treino = None
        self.y_teste = None
        self.modelo_linear: LinearRegression | None = None
        self.modelo_polinomial: LinearRegression | None = None
        self.transformador_polinomial: PolynomialFeatures | None = None
        self.y_previsto_linear = None
        self.y_previsto_polinomial = None
        self.metricas_linear: dict | None = None
        self.metricas_polinomial: dict | None = None
        self.ultimo_dados_imovel: dict | None = None
        self.ultimo_preco_previsto: float | None = None
        self.ultima_categoria: str | None = None

        # ---- Configuração da janela ----
        self.title("SENAI/FIESC — Sistema Inteligente de Precificação de Imóveis")
        self.geometry("1320x860")   # tamanho inicial confortável em Full HD
        self.minsize(1000, 640)     # mínimo razoável para telas menores
        self.configure(bg=COR_CINZA_FUNDO)

        # ---- Estilo global (ttk) ----
        self._configurar_estilos()

        # ---- Construção da interface ----
        self._construir_cabecalho()
        self._construir_notebook()
        self._construir_rodape()

        # ---- Estado inicial: usuário ainda não treinou o modelo ----
        self._atualizar_status(
            "Pronto. Clique em «Gerar Base de Dados & Treinar Modelos» para iniciar."
        )

    # ==================================================================
    # ESTILIZAÇÃO GLOBAL
    # ==================================================================
    def _configurar_estilos(self) -> None:
        """
        Configura o estilo (ttk.Style) de todos os widgets temáticos,
        aplicando a identidade visual SENAI/FIESC (paleta azul + Segoe UI).
        """
        estilo = ttk.Style(self)
        # O tema "clam" permite maior liberdade de customização de cores.
        estilo.theme_use("clam")

        # -------- Notebook (abas) --------
        estilo.configure(
            "SENAI.TNotebook",
            background=COR_CINZA_FUNDO,
            borderwidth=0,
        )
        estilo.configure(
            "SENAI.TNotebook.Tab",
            background=COR_AZUL_CLARO,
            foreground=COR_TEXTO_ESCURO,
            padding=(20, 10),
            font=FONTE_ROTULO_BOLD,
            borderwidth=0,
        )
        estilo.map(
            "SENAI.TNotebook.Tab",
            background=[("selected", COR_AZUL_ESCURO)],
            foreground=[("selected", COR_BRANCO)],
        )

        # -------- Frames --------
        estilo.configure("SENAI.TFrame", background=COR_CINZA_FUNDO)
        estilo.configure("SENAICard.TFrame", background=COR_BRANCO,
                         relief="flat", borderwidth=1)

        # -------- Labels --------
        estilo.configure(
            "SENAISecao.TLabel",
            background=COR_AZUL_MEDIO, foreground=COR_BRANCO,
            font=FONTE_SECAO, padding=(12, 8),
        )
        estilo.configure(
            "SENAIRotulo.TLabel",
            background=COR_BRANCO, foreground=COR_TEXTO_ESCURO,
            font=FONTE_ROTULO_BOLD,
        )
        estilo.configure(
            "SENAIRotuloClaro.TLabel",
            background=COR_CINZA_FUNDO, foreground=COR_TEXTO_ESCURO,
            font=FONTE_ROTULO_BOLD,
        )
        estilo.configure(
            "SENAICorpo.TLabel",
            background=COR_BRANCO, foreground=COR_TEXTO_ESCURO,
            font=FONTE_CORPO,
        )
        estilo.configure(
            "SENAIHint.TLabel",
            background=COR_BRANCO, foreground=COR_TEXTO_SUAVE,
            font=FONTE_CORPO_PEQUENA,
        )

        # -------- Entradas (Entry / Combobox / Spinbox) --------
        estilo.configure(
            "SENAI.TEntry",
            fieldbackground=COR_BRANCO,
            foreground=COR_TEXTO_ESCURO,
            bordercolor=COR_CINZA_BORDA,
            lightcolor=COR_CINZA_BORDA,
            darkcolor=COR_CINZA_BORDA,
            padding=6,
        )
        estilo.configure(
            "SENAI.TCombobox",
            fieldbackground=COR_BRANCO,
            background=COR_BRANCO,
            foreground=COR_TEXTO_ESCURO,
            padding=4,
        )
        estilo.configure(
            "SENAI.TSpinbox",
            fieldbackground=COR_BRANCO,
            foreground=COR_TEXTO_ESCURO,
            padding=4,
        )

        # -------- Botões --------
        estilo.configure(
            "SENAIPrimario.TButton",
            background=COR_AZUL_ESCURO,
            foreground=COR_BRANCO,
            font=FONTE_BOTAO,
            padding=(18, 10),
            borderwidth=0,
        )
        estilo.map(
            "SENAIPrimario.TButton",
            background=[("active", COR_AZUL_LINK),
                        ("disabled", COR_CINZA_BORDA)],
            foreground=[("disabled", COR_TEXTO_SUAVE)],
        )
        estilo.configure(
            "SENAISecundario.TButton",
            background=COR_AZUL_MEDIO,
            foreground=COR_BRANCO,
            font=FONTE_BOTAO,
            padding=(16, 8),
            borderwidth=0,
        )
        estilo.map(
            "SENAISecundario.TButton",
            background=[("active", COR_AZUL_LINK),
                        ("disabled", COR_CINZA_BORDA)],
        )

        # -------- Treeview (tabela de dados) --------
        estilo.configure(
            "SENAI.Treeview",
            background=COR_BRANCO,
            fieldbackground=COR_BRANCO,
            foreground=COR_TEXTO_ESCURO,
            rowheight=24,
            font=FONTE_CORPO_PEQUENA,
            borderwidth=0,
        )
        estilo.configure(
            "SENAI.Treeview.Heading",
            background=COR_AZUL_ESCURO,
            foreground=COR_BRANCO,
            font=FONTE_ROTULO_BOLD,
            padding=(6, 6),
            relief="flat",
        )
        estilo.map(
            "SENAI.Treeview.Heading",
            background=[("active", COR_AZUL_LINK)],
        )
        estilo.map(
            "SENAI.Treeview",
            background=[("selected", COR_AZUL_MEDIO)],
            foreground=[("selected", COR_BRANCO)],
        )

        # -------- Progressbar (usada durante o treino) --------
        estilo.configure(
            "SENAI.Horizontal.TProgressbar",
            background=COR_AZUL_MEDIO,
            troughcolor=COR_AZUL_CLARO,
            bordercolor=COR_AZUL_CLARO,
            lightcolor=COR_AZUL_MEDIO,
            darkcolor=COR_AZUL_MEDIO,
        )

    # ==================================================================
    # HELPER — CRIAÇÃO DE ÁREA COM SCROLL VERTICAL
    # ==================================================================
    #
    # Muitas abas podem crescer mais que a altura da janela (formulários
    # longos, listas etc.). Para garantir que TODOS os campos e botões
    # continuem acessíveis, criamos aqui um utilitário que devolve um
    # Frame "interno" já embutido em um Canvas com scrollbar vertical.
    # A roda do mouse também é habilitada dentro da área.
    def _criar_frame_scrollavel(self, pai: tk.Widget,
                                bg: str = COR_BRANCO) -> tuple:
        """
        Cria um Canvas com scrollbar vertical dentro de `pai` e devolve
        uma tupla (container, frame_interno):

            container      → Frame externo (posicione com .pack/.grid)
            frame_interno  → Frame onde você adiciona os widgets reais

        A largura do frame interno acompanha automaticamente a largura
        disponível, e a roda do mouse funciona quando o cursor está
        sobre a área rolável.
        """
        # Container externo agrupa canvas + scrollbar
        container = tk.Frame(pai, bg=bg, highlightthickness=0)

        canvas = tk.Canvas(container, bg=bg, highlightthickness=0,
                           borderwidth=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical",
                                  command=canvas.yview)
        canvas.configure(yscrollcommand=scrollbar.set)

        # Frame interno: aqui é onde o conteúdo REAL vai
        frame_interno = tk.Frame(canvas, bg=bg)

        # Cria o "janela" que exibe o frame interno dentro do canvas
        janela_id = canvas.create_window((0, 0), window=frame_interno,
                                         anchor="nw")

        # Sempre que o frame interno mudar de tamanho, atualiza a área
        # de rolagem para caber todo o conteúdo.
        def _ao_configurar_frame(_evento=None):
            canvas.configure(scrollregion=canvas.bbox("all"))
        frame_interno.bind("<Configure>", _ao_configurar_frame)

        # Sempre que o canvas mudar de tamanho, garante que o frame
        # interno preencha a largura disponível.
        def _ao_configurar_canvas(evento):
            canvas.itemconfig(janela_id, width=evento.width)
        canvas.bind("<Configure>", _ao_configurar_canvas)

        # ---- Suporte à roda do mouse ----
        # Windows/macOS entregam o evento em <MouseWheel> (com event.delta);
        # Linux usa <Button-4> / <Button-5>. Tratamos os três casos.
        def _scroll_com_roda(evento):
            # Normaliza a direção do scroll conforme o SO.
            if getattr(evento, "num", None) == 4:
                canvas.yview_scroll(-1, "units")
            elif getattr(evento, "num", None) == 5:
                canvas.yview_scroll(1, "units")
            else:
                # Windows/Mac: delta é múltiplo de 120 (Win) ou 1 (Mac)
                passos = -1 if evento.delta > 0 else 1
                canvas.yview_scroll(passos, "units")

        # Só ativamos os bindings globais enquanto o cursor está sobre
        # a área — evita que a roda do mouse dispare scroll indevido
        # em outras abas.
        def _ao_entrar(_e):
            canvas.bind_all("<MouseWheel>", _scroll_com_roda)
            canvas.bind_all("<Button-4>", _scroll_com_roda)
            canvas.bind_all("<Button-5>", _scroll_com_roda)

        def _ao_sair(_e):
            canvas.unbind_all("<MouseWheel>")
            canvas.unbind_all("<Button-4>")
            canvas.unbind_all("<Button-5>")

        canvas.bind("<Enter>", _ao_entrar)
        canvas.bind("<Leave>", _ao_sair)

        # Posiciona canvas + scrollbar dentro do container
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        return container, frame_interno

    # ==================================================================
    # CABEÇALHO INSTITUCIONAL
    # ==================================================================
    def _construir_cabecalho(self) -> None:
        """
        Cria a barra superior com identidade SENAI/FIESC: um bloco azul
        escuro com um "selo" à esquerda, o título ao centro-esquerda e
        um subtítulo institucional logo abaixo.
        """
        cabecalho = tk.Frame(self, bg=COR_AZUL_ESCURO, height=90)
        cabecalho.pack(side="top", fill="x")
        cabecalho.pack_propagate(False)  # mantém a altura fixa

        # Selo/logo institucional simulado (quadrado azul-médio com "SENAI")
        selo = tk.Frame(cabecalho, bg=COR_AZUL_MEDIO, width=90, height=90)
        selo.pack(side="left")
        selo.pack_propagate(False)
        tk.Label(
            selo, text="SENAI",
            bg=COR_AZUL_MEDIO, fg=COR_BRANCO,
            font=(NOME_FONTE_PRINCIPAL, 16, "bold"),
        ).pack(expand=True)

        # Bloco central com título + subtítulo
        bloco_texto = tk.Frame(cabecalho, bg=COR_AZUL_ESCURO)
        bloco_texto.pack(side="left", fill="both", expand=True, padx=(20, 10),
                         pady=10)

        tk.Label(
            bloco_texto,
            text="Sistema Inteligente de Precificação de Imóveis",
            bg=COR_AZUL_ESCURO, fg=COR_BRANCO,
            font=FONTE_TITULO_PRINCIPAL, anchor="w",
        ).pack(anchor="w")

        tk.Label(
            bloco_texto,
            text="Machine Learning aplicado ao setor imobiliário  •  "
                 "Regressão Linear e Regressão Polinomial",
            bg=COR_AZUL_ESCURO, fg=COR_AZUL_CLARO,
            font=FONTE_SUBTITULO, anchor="w",
        ).pack(anchor="w")

        # Bloco direito com marca DICORP/FIESC
        bloco_direito = tk.Frame(cabecalho, bg=COR_AZUL_ESCURO)
        bloco_direito.pack(side="right", padx=20)

        tk.Label(
            bloco_direito, text="FIESC  |  DICORP",
            bg=COR_AZUL_ESCURO, fg=COR_BRANCO,
            font=(NOME_FONTE_PRINCIPAL, 12, "bold"),
        ).pack(anchor="e")
        tk.Label(
            bloco_direito, text="Educação Profissional",
            bg=COR_AZUL_ESCURO, fg=COR_AZUL_CLARO,
            font=FONTE_CORPO_PEQUENA,
        ).pack(anchor="e")

        # Linha de acento (barra azul-médio de 4px logo abaixo do cabeçalho)
        tk.Frame(self, bg=COR_AZUL_MEDIO, height=4).pack(side="top", fill="x")

    # ==================================================================
    # RODAPÉ INSTITUCIONAL
    # ==================================================================
    def _construir_rodape(self) -> None:
        """
        Cria o rodapé com uma barra de status (à esquerda) e uma marca
        institucional (à direita).
        """
        # Linha de acento superior do rodapé
        tk.Frame(self, bg=COR_AZUL_MEDIO, height=2).pack(side="bottom", fill="x")

        rodape = tk.Frame(self, bg=COR_AZUL_ESCURO, height=32)
        rodape.pack(side="bottom", fill="x")
        rodape.pack_propagate(False)

        # Label de status (esquerda)
        self.rotulo_status = tk.Label(
            rodape, text="",
            bg=COR_AZUL_ESCURO, fg=COR_BRANCO,
            font=FONTE_CORPO_PEQUENA, anchor="w",
        )
        self.rotulo_status.pack(side="left", padx=15)

        # Marca institucional (direita)
        tk.Label(
            rodape, text="© SENAI / FIESC — Uso didático",
            bg=COR_AZUL_ESCURO, fg=COR_AZUL_CLARO,
            font=FONTE_CORPO_PEQUENA, anchor="e",
        ).pack(side="right", padx=15)

    def _atualizar_status(self, mensagem: str) -> None:
        """Atualiza o texto da barra de status inferior."""
        self.rotulo_status.config(text=mensagem)

    # ==================================================================
    # NOTEBOOK (SISTEMA DE ABAS)
    # ==================================================================
    def _construir_notebook(self) -> None:
        """Cria o notebook e delega a construção de cada aba."""
        container = ttk.Frame(self, style="SENAI.TFrame")
        container.pack(side="top", fill="both", expand=True, padx=16, pady=16)

        self.notebook = ttk.Notebook(container, style="SENAI.TNotebook")
        self.notebook.pack(fill="both", expand=True)

        # ------ Aba 1: Base de Dados e Treinamento ------
        self.aba_base = ttk.Frame(self.notebook, style="SENAI.TFrame")
        self.notebook.add(self.aba_base, text="  1. Base de Dados & Modelos  ")
        self._construir_aba_base(self.aba_base)

        # ------ Aba 2: Precificar Imóvel ------
        self.aba_prever = ttk.Frame(self.notebook, style="SENAI.TFrame")
        self.notebook.add(self.aba_prever, text="  2. Precificar Imóvel  ")
        self._construir_aba_prever(self.aba_prever)

        # ------ Aba 3: Gráficos ------
        self.aba_graficos = ttk.Frame(self.notebook, style="SENAI.TFrame")
        self.notebook.add(self.aba_graficos, text="  3. Gráficos Comparativos  ")
        self._construir_aba_graficos(self.aba_graficos)

        # ------ Aba 4: Relatório ------
        self.aba_relatorio = ttk.Frame(self.notebook, style="SENAI.TFrame")
        self.notebook.add(self.aba_relatorio, text="  4. Relatório Final  ")
        self._construir_aba_relatorio(self.aba_relatorio)

    # ==================================================================
    # ABA 1 — BASE DE DADOS E TREINAMENTO
    # ==================================================================
    def _construir_aba_base(self, pai: ttk.Frame) -> None:
        """
        Aba 1: exibe a base de dados em um Treeview (tabela) e apresenta
        as métricas dos dois modelos após o treinamento.
        """
        # ---------- Painel de controle (topo) ----------
        painel = ttk.Frame(pai, style="SENAICard.TFrame")
        painel.pack(fill="x", padx=8, pady=(8, 12))

        ttk.Label(
            painel, style="SENAISecao.TLabel",
            text="  ETAPA 1 — Base de Dados e Treinamento dos Modelos",
        ).pack(fill="x")

        interno = tk.Frame(painel, bg=COR_BRANCO, padx=16, pady=14)
        interno.pack(fill="x")

        ttk.Label(
            interno, style="SENAICorpo.TLabel",
            text=(
                "Gere uma base fictícia de imóveis, treine automaticamente os "
                "modelos de Regressão Linear e Polinomial (grau 2) e visualize "
                "as métricas de desempenho lado a lado."
            ),
            wraplength=900, justify="left",
        ).pack(anchor="w", pady=(0, 12))

        # -------- Linha com controle da quantidade de imóveis + botão --------
        linha_controle = tk.Frame(interno, bg=COR_BRANCO)
        linha_controle.pack(fill="x")

        ttk.Label(
            linha_controle, style="SENAIRotulo.TLabel",
            text="Quantidade de imóveis:",
        ).pack(side="left", padx=(0, 8))

        self.variavel_qtd_imoveis = tk.IntVar(value=200)
        spin_qtd = ttk.Spinbox(
            linha_controle, from_=50, to=2000, increment=50,
            textvariable=self.variavel_qtd_imoveis, width=8,
            style="SENAI.TSpinbox", font=FONTE_CORPO,
        )
        spin_qtd.pack(side="left", padx=(0, 20))

        self.botao_treinar = ttk.Button(
            linha_controle,
            text="⚙  GERAR BASE & TREINAR MODELOS",
            style="SENAIPrimario.TButton",
            command=self._acao_treinar_modelos,
        )
        self.botao_treinar.pack(side="left")

        # Barra de progresso (visualmente feedback de treinamento)
        self.progresso = ttk.Progressbar(
            interno, style="SENAI.Horizontal.TProgressbar",
            mode="indeterminate", length=300,
        )
        self.progresso.pack(fill="x", pady=(14, 0))

        # ---------- Cards com métricas dos dois modelos ----------
        painel_metricas = tk.Frame(pai, bg=COR_CINZA_FUNDO)
        painel_metricas.pack(fill="x", padx=8, pady=(0, 12))

        self.card_linear = self._criar_card_metricas(
            painel_metricas, "REGRESSÃO LINEAR MÚLTIPLA"
        )
        self.card_linear.pack(side="left", fill="both", expand=True, padx=(0, 8))

        self.card_polinomial = self._criar_card_metricas(
            painel_metricas, "REGRESSÃO POLINOMIAL (grau 2)"
        )
        self.card_polinomial.pack(side="left", fill="both", expand=True, padx=(8, 0))

        # ---------- Preview da base de dados (Treeview) ----------
        painel_tabela = ttk.Frame(pai, style="SENAICard.TFrame")
        painel_tabela.pack(fill="both", expand=True, padx=8, pady=(0, 8))

        ttk.Label(
            painel_tabela, style="SENAISecao.TLabel",
            text="  Pré-visualização da Base de Dados",
        ).pack(fill="x")

        wrapper_tree = tk.Frame(painel_tabela, bg=COR_BRANCO)
        wrapper_tree.pack(fill="both", expand=True, padx=1, pady=(0, 1))

        colunas = (
            "area_construida", "area_terreno", "quartos", "banheiros",
            "vagas_garagem", "idade_imovel", "tipo_imovel", "area_risco",
            "estado_conservacao", "valor_condominio", "iptu", "preco_real",
        )
        self.tree_base = ttk.Treeview(
            wrapper_tree, columns=colunas, show="headings",
            style="SENAI.Treeview", height=8,
        )
        # Nomes "amigáveis" para exibição no cabeçalho da tabela.
        nomes_exibicao = {
            "area_construida": "Área Constr.",
            "area_terreno": "Área Terreno",
            "quartos": "Quartos",
            "banheiros": "Banheiros",
            "vagas_garagem": "Vagas",
            "idade_imovel": "Idade",
            "tipo_imovel": "Tipo",
            "area_risco": "Risco",
            "estado_conservacao": "Cons.",
            "valor_condominio": "Condomínio",
            "iptu": "IPTU",
            "preco_real": "Preço Real",
        }
        for coluna in colunas:
            self.tree_base.heading(coluna, text=nomes_exibicao[coluna])
            self.tree_base.column(coluna, width=100, anchor="center")

        # Configura tag para linhas alternadas (zebra)
        self.tree_base.tag_configure("par",   background=COR_BRANCO)
        self.tree_base.tag_configure("impar", background=COR_AZUL_MUITO_CLARO)

        # Scrollbar vertical
        scroll_y = ttk.Scrollbar(
            wrapper_tree, orient="vertical", command=self.tree_base.yview,
        )
        self.tree_base.configure(yscrollcommand=scroll_y.set)

        self.tree_base.pack(side="left", fill="both", expand=True)
        scroll_y.pack(side="right", fill="y")

    def _criar_card_metricas(self, pai: tk.Widget, titulo: str) -> tk.Frame:
        """
        Cria um "card" branco com título institucional e três linhas para
        R², MSE e RMSE. Os labels de valor ficam guardados em atributos
        para atualização posterior.
        """
        card = tk.Frame(pai, bg=COR_BRANCO, highlightthickness=1,
                        highlightbackground=COR_CINZA_BORDA)

        ttk.Label(
            card, style="SENAISecao.TLabel", text=f"  {titulo}",
        ).pack(fill="x")

        interno = tk.Frame(card, bg=COR_BRANCO, padx=18, pady=14)
        interno.pack(fill="both", expand=True)

        # ---- R² (destaque) ----
        tk.Label(
            interno, text="R²  (coeficiente de determinação)",
            bg=COR_BRANCO, fg=COR_TEXTO_SUAVE, font=FONTE_CORPO_PEQUENA,
        ).pack(anchor="w")
        label_r2 = tk.Label(
            interno, text="—",
            bg=COR_BRANCO, fg=COR_AZUL_ESCURO,
            font=(NOME_FONTE_PRINCIPAL, 24, "bold"),
        )
        label_r2.pack(anchor="w", pady=(0, 12))

        # ---- MSE ----
        tk.Label(
            interno, text="MSE  (erro quadrático médio)",
            bg=COR_BRANCO, fg=COR_TEXTO_SUAVE, font=FONTE_CORPO_PEQUENA,
        ).pack(anchor="w")
        label_mse = tk.Label(
            interno, text="—",
            bg=COR_BRANCO, fg=COR_TEXTO_ESCURO, font=FONTE_ROTULO_BOLD,
        )
        label_mse.pack(anchor="w", pady=(0, 8))

        # ---- RMSE ----
        tk.Label(
            interno, text="RMSE  (raiz do erro quadrático médio)",
            bg=COR_BRANCO, fg=COR_TEXTO_SUAVE, font=FONTE_CORPO_PEQUENA,
        ).pack(anchor="w")
        label_rmse = tk.Label(
            interno, text="—",
            bg=COR_BRANCO, fg=COR_TEXTO_ESCURO, font=FONTE_ROTULO_BOLD,
        )
        label_rmse.pack(anchor="w")

        # Guardamos os labels no próprio Frame para acesso posterior.
        card.label_r2 = label_r2
        card.label_mse = label_mse
        card.label_rmse = label_rmse
        return card

    # ==================================================================
    # ABA 2 — PRECIFICAR IMÓVEL (FORMULÁRIO)
    # ==================================================================
    def _construir_aba_prever(self, pai: ttk.Frame) -> None:
        """
        Aba 2: formulário para o usuário digitar/selecionar as características
        do imóvel e obter uma previsão de preço.

        Layout:
          ┌─── ETAPA 2 (barra azul fixa) ─────────────────────────────┐
          │                                                            │
          │   ┌── Formulário (com SCROLL) ──┐   ┌── Resultado (fixo) ┐ │
          │   │  campo 1                    │   │  Preço estimado    │ │
          │   │  campo 2                    │   │  Categoria         │ │
          │   │  ...                        │   │  Modelo            │ │
          │   │  botões (linha 1)           │   │  Observação        │ │
          │   │  botões (linha 2)           │   └────────────────────┘ │
          │   └─────────────────────────────┘                           │
          └────────────────────────────────────────────────────────────┘

        A coluna esquerda usa o helper _criar_frame_scrollavel para
        garantir que TODOS os campos e botões estejam sempre acessíveis,
        mesmo em janelas menores.
        """
        painel = ttk.Frame(pai, style="SENAICard.TFrame")
        painel.pack(fill="both", expand=True, padx=8, pady=8)

        # Header azul-médio FIXO (não rola com o formulário)
        ttk.Label(
            painel, style="SENAISecao.TLabel",
            text="  ETAPA 2 — Precificação de um Novo Imóvel",
        ).pack(fill="x")

        # ---------- CORPO em duas colunas ----------
        corpo = tk.Frame(painel, bg=COR_BRANCO)
        corpo.pack(fill="both", expand=True)

        corpo.columnconfigure(0, weight=3, minsize=380)   # coluna do formulário
        corpo.columnconfigure(1, weight=2, minsize=340)   # coluna do resultado
        corpo.rowconfigure(0, weight=1)

        # ==============================================================
        # COLUNA ESQUERDA — FORMULÁRIO COM SCROLL
        # ==============================================================
        # Container com scroll: garante que TODOS os campos e botões
        # apareçam mesmo em janelas menores.
        container_form, form_scroll = self._criar_frame_scrollavel(
            corpo, bg=COR_BRANCO,
        )
        container_form.grid(row=0, column=0, sticky="nsew",
                            padx=(20, 8), pady=(18, 18))

        # Padding interno do formulário (respiro em torno dos widgets)
        form = tk.Frame(form_scroll, bg=COR_BRANCO, padx=4, pady=4)
        form.pack(fill="both", expand=True)

        # Configura a coluna 1 (widgets) para expandir horizontalmente
        form.columnconfigure(0, weight=0)
        form.columnconfigure(1, weight=1)

        ttk.Label(
            form, style="SENAIRotulo.TLabel",
            text="Informe as características do imóvel:",
        ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 14))

        # ---- Variáveis Tkinter (uma para cada campo) ----
        self.variaveis_form = {
            "area_construida":    tk.DoubleVar(value=120.0),
            "area_terreno":       tk.DoubleVar(value=200.0),
            "quartos":            tk.IntVar(value=3),
            "banheiros":          tk.IntVar(value=2),
            "vagas_garagem":      tk.IntVar(value=2),
            "idade_imovel":       tk.IntVar(value=10),
            "tipo_imovel":        tk.StringVar(value="Casa"),
            "area_risco":         tk.IntVar(value=2),
            "estado_conservacao": tk.IntVar(value=4),
            "valor_condominio":   tk.DoubleVar(value=350.0),
            "iptu":               tk.DoubleVar(value=1800.0),
        }

        # ---- Definição dos campos: (chave, rótulo, tipo, kwargs) ----
        campos = [
            ("area_construida",    "Área construída (m²)",             "spin_float",  {"from_": 10, "to": 2000, "increment": 5}),
            ("area_terreno",       "Área do terreno (m²)",             "spin_float",  {"from_": 10, "to": 5000, "increment": 5}),
            ("quartos",            "Quantidade de quartos",            "spin_int",    {"from_": 0, "to": 20}),
            ("banheiros",          "Quantidade de banheiros",          "spin_int",    {"from_": 0, "to": 20}),
            ("vagas_garagem",      "Vagas de garagem",                 "spin_int",    {"from_": 0, "to": 20}),
            ("idade_imovel",       "Idade do imóvel (anos)",           "spin_int",    {"from_": 0, "to": 200}),
            ("tipo_imovel",        "Tipo do imóvel",                   "combo",       {"values": ["Casa", "Apartamento"]}),
            ("area_risco",         "Área de risco (1=baixo, 5=alto)",  "spin_int",    {"from_": 1, "to": 5}),
            ("estado_conservacao", "Estado de conservação (1 a 5)",    "spin_int",    {"from_": 1, "to": 5}),
            ("valor_condominio",   "Condomínio mensal (R$)",           "entry_float", {}),
            ("iptu",               "IPTU anual (R$)",                  "entry_float", {}),
        ]

        # ---- Renderização dos campos em grade (2 colunas) ----
        for indice, (chave, rotulo, tipo_widget, kwargs) in enumerate(campos):
            linha = indice + 1  # linha 0 já ocupada pelo título

            ttk.Label(
                form, style="SENAIRotulo.TLabel", text=rotulo,
            ).grid(row=linha, column=0, sticky="w", pady=5, padx=(0, 14))

            if tipo_widget == "spin_int":
                widget = ttk.Spinbox(
                    form, textvariable=self.variaveis_form[chave],
                    width=16, style="SENAI.TSpinbox", font=FONTE_CORPO,
                    **kwargs,
                )
            elif tipo_widget == "spin_float":
                widget = ttk.Spinbox(
                    form, textvariable=self.variaveis_form[chave],
                    width=16, style="SENAI.TSpinbox", font=FONTE_CORPO,
                    format="%.2f", **kwargs,
                )
            elif tipo_widget == "combo":
                widget = ttk.Combobox(
                    form, textvariable=self.variaveis_form[chave],
                    state="readonly", width=15, style="SENAI.TCombobox",
                    font=FONTE_CORPO, **kwargs,
                )
            else:  # entry_float
                widget = ttk.Entry(
                    form, textvariable=self.variaveis_form[chave],
                    width=18, style="SENAI.TEntry", font=FONTE_CORPO,
                )

            widget.grid(row=linha, column=1, sticky="w", pady=5)

        # ---- Separador visual antes dos botões ----
        linha_botoes = len(campos) + 1
        tk.Frame(form, bg=COR_AZUL_CLARO, height=1).grid(
            row=linha_botoes, column=0, columnspan=2,
            sticky="ew", pady=(18, 12),
        )

        # ---- Botão PRINCIPAL (em linha própria, largo e destacado) ----
        ttk.Button(
            form, text="💰  CALCULAR PREÇO DO IMÓVEL",
            style="SENAIPrimario.TButton",
            command=self._acao_prever_preco,
        ).grid(row=linha_botoes + 1, column=0, columnspan=2,
               sticky="ew", pady=(0, 10))

        # ---- Botões SECUNDÁRIOS (em uma segunda linha) ----
        botoes_sec = tk.Frame(form, bg=COR_BRANCO)
        botoes_sec.grid(row=linha_botoes + 2, column=0, columnspan=2,
                        sticky="ew")
        botoes_sec.columnconfigure(0, weight=1)
        botoes_sec.columnconfigure(1, weight=1)

        ttk.Button(
            botoes_sec, text="📋  Preencher exemplo",
            style="SENAISecundario.TButton",
            command=self._acao_preencher_exemplo,
        ).grid(row=0, column=0, sticky="ew", padx=(0, 5))

        ttk.Button(
            botoes_sec, text="🧹  Limpar campos",
            style="SENAISecundario.TButton",
            command=self._acao_limpar_formulario,
        ).grid(row=0, column=1, sticky="ew", padx=(5, 0))

        # Espaço final para respiro no fim do scroll
        tk.Frame(form, bg=COR_BRANCO, height=10).grid(
            row=linha_botoes + 3, column=0, columnspan=2,
        )

        # ==============================================================
        # COLUNA DIREITA — PAINEL DE RESULTADO (fixo, sem scroll)
        # ==============================================================
        painel_resultado = tk.Frame(
            corpo, bg=COR_AZUL_MUITO_CLARO,
            highlightthickness=1, highlightbackground=COR_AZUL_CLARO,
        )
        painel_resultado.grid(row=0, column=1, sticky="nsew",
                              padx=(8, 20), pady=(18, 18))

        # Cabeçalho do painel de resultado
        tk.Label(
            painel_resultado,
            text="  RESULTADO DA PRECIFICAÇÃO",
            bg=COR_AZUL_MEDIO, fg=COR_BRANCO,
            font=FONTE_SECAO, anchor="w", padx=12, pady=8,
        ).pack(fill="x")

        interno_res = tk.Frame(painel_resultado, bg=COR_AZUL_MUITO_CLARO,
                               padx=22, pady=22)
        interno_res.pack(fill="both", expand=True)

        # ---- Preço previsto (destaque grande) ----
        tk.Label(
            interno_res, text="Preço estimado do imóvel:",
            bg=COR_AZUL_MUITO_CLARO, fg=COR_TEXTO_SUAVE,
            font=FONTE_CORPO,
        ).pack(anchor="w")

        self.label_preco_previsto = tk.Label(
            interno_res, text="R$ —,--",
            bg=COR_AZUL_MUITO_CLARO, fg=COR_AZUL_ESCURO,
            font=FONTE_RESULTADO_GRANDE, anchor="w",
        )
        self.label_preco_previsto.pack(anchor="w", pady=(4, 22))

        # ---- Categoria de mercado (chip colorido) ----
        tk.Label(
            interno_res, text="Categoria de mercado:",
            bg=COR_AZUL_MUITO_CLARO, fg=COR_TEXTO_SUAVE,
            font=FONTE_CORPO,
        ).pack(anchor="w")

        self.label_categoria = tk.Label(
            interno_res, text="—",
            bg=COR_AZUL_CLARO, fg=COR_AZUL_ESCURO,
            font=FONTE_ROTULO_BOLD, padx=14, pady=6,
        )
        self.label_categoria.pack(anchor="w", pady=(6, 22))

        # ---- Modelo utilizado ----
        tk.Label(
            interno_res, text="Modelo utilizado na predição:",
            bg=COR_AZUL_MUITO_CLARO, fg=COR_TEXTO_SUAVE,
            font=FONTE_CORPO,
        ).pack(anchor="w")
        tk.Label(
            interno_res, text="Regressão Polinomial (grau 2)",
            bg=COR_AZUL_MUITO_CLARO, fg=COR_TEXTO_ESCURO,
            font=FONTE_ROTULO_BOLD,
        ).pack(anchor="w", pady=(2, 22))

        # ---- Observação didática ----
        tk.Label(
            interno_res,
            text=("Observação: a categoria de mercado é aplicada por regra "
                  "de negócio (if/elif/else) após a previsão numérica gerada "
                  "pelo modelo de Machine Learning."),
            bg=COR_AZUL_MUITO_CLARO, fg=COR_TEXTO_SUAVE,
            font=FONTE_CORPO_PEQUENA, wraplength=300, justify="left",
        ).pack(anchor="w")

    # ==================================================================
    # ABA 3 — GRÁFICOS COMPARATIVOS
    # ==================================================================
    def _construir_aba_graficos(self, pai: ttk.Frame) -> None:
        """
        Aba 3: mostra dois gráficos de dispersão (Real x Previsto) — um
        para a Regressão Linear e outro para a Polinomial — usando o
        matplotlib embutido no Tkinter.
        """
        painel = ttk.Frame(pai, style="SENAICard.TFrame")
        painel.pack(fill="both", expand=True, padx=8, pady=8)

        ttk.Label(
            painel, style="SENAISecao.TLabel",
            text="  ETAPA 3 — Comparação Visual: Valores Reais x Previstos",
        ).pack(fill="x")

        # Área onde o canvas do matplotlib será colocado.
        self.container_graficos = tk.Frame(painel, bg=COR_BRANCO)
        self.container_graficos.pack(fill="both", expand=True, padx=8, pady=8)

        # Placeholder inicial (antes de o modelo ser treinado)
        self.label_placeholder_grafico = tk.Label(
            self.container_graficos,
            text="Os gráficos serão exibidos aqui após o treinamento dos modelos.\n"
                 "Vá para a aba «1. Base de Dados & Modelos» e clique em "
                 "«Gerar Base & Treinar Modelos».",
            bg=COR_BRANCO, fg=COR_TEXTO_SUAVE,
            font=FONTE_CORPO, justify="center",
        )
        self.label_placeholder_grafico.pack(expand=True)

        self.canvas_grafico = None    # será preenchido após o treino
        self.toolbar_grafico = None

    # ==================================================================
    # ABA 4 — RELATÓRIO FINAL
    # ==================================================================
    def _construir_aba_relatorio(self, pai: ttk.Frame) -> None:
        """
        Aba 4: apresenta um relatório textual consolidado, com o mesmo
        conteúdo do relatório final impresso na versão em console.
        """
        painel = ttk.Frame(pai, style="SENAICard.TFrame")
        painel.pack(fill="both", expand=True, padx=8, pady=8)

        ttk.Label(
            painel, style="SENAISecao.TLabel",
            text="  ETAPA 4 — Relatório Final Consolidado",
        ).pack(fill="x")

        wrapper = tk.Frame(painel, bg=COR_BRANCO, padx=1, pady=1)
        wrapper.pack(fill="both", expand=True)

        # Widget de texto rolável para exibir o relatório completo.
        self.texto_relatorio = tk.Text(
            wrapper,
            bg=COR_BRANCO, fg=COR_TEXTO_ESCURO,
            font=FONTE_DADOS_MONO, wrap="word",
            padx=18, pady=18, relief="flat", borderwidth=0,
        )
        scroll_rel = ttk.Scrollbar(
            wrapper, orient="vertical", command=self.texto_relatorio.yview,
        )
        self.texto_relatorio.configure(yscrollcommand=scroll_rel.set)

        self.texto_relatorio.pack(side="left", fill="both", expand=True)
        scroll_rel.pack(side="right", fill="y")

        # Configurações visuais para destaques dentro do texto.
        self.texto_relatorio.tag_configure(
            "titulo", font=(NOME_FONTE_PRINCIPAL, 14, "bold"),
            foreground=COR_AZUL_ESCURO, spacing3=10,
        )
        self.texto_relatorio.tag_configure(
            "secao", font=(NOME_FONTE_PRINCIPAL, 11, "bold"),
            foreground=COR_AZUL_MEDIO, spacing1=10, spacing3=6,
        )
        self.texto_relatorio.tag_configure(
            "destaque", font=(NOME_FONTE_PRINCIPAL, 11, "bold"),
            foreground=COR_VERDE_OK,
        )

        # Conteúdo inicial (antes de qualquer predição).
        self.texto_relatorio.insert(
            "end",
            "Relatório indisponível.\n\n"
            "Treine os modelos na Aba 1 e realize uma predição na Aba 2 "
            "para gerar o relatório consolidado.",
        )
        self.texto_relatorio.config(state="disabled")  # somente leitura

    # ==================================================================
    # AÇÕES / EVENTOS
    # ==================================================================

    def _acao_treinar_modelos(self) -> None:
        """
        Handler do botão «Gerar Base & Treinar Modelos». Executa o pipeline
        completo de dados + treinamento e atualiza a interface.
        """
        # Desabilita o botão durante o treino para evitar cliques duplos
        # e inicia a animação da barra de progresso.
        self.botao_treinar.config(state="disabled")
        self.progresso.start(10)
        self._atualizar_status("Gerando base de dados e treinando modelos...")
        self.update_idletasks()

        try:
            # -------- 1) Gerar base de dados --------
            qtd = int(self.variavel_qtd_imoveis.get())
            self.base_dados = gerar_base_de_dados(qtd)

            # -------- 2) Tratar / dividir --------
            self.X, self.y, base_tratada = tratar_dados(self.base_dados)
            (self.X_treino, self.X_teste,
             self.y_treino, self.y_teste) = train_test_split(
                self.X, self.y, test_size=0.2, random_state=42,
            )

            # -------- 3) Treinar Regressão Linear --------
            self.modelo_linear = treinar_regressao_linear(
                self.X_treino, self.y_treino,
            )
            self.y_previsto_linear = self.modelo_linear.predict(self.X_teste)
            self.metricas_linear = avaliar_modelo(
                self.y_teste, self.y_previsto_linear,
            )

            # -------- 4) Treinar Regressão Polinomial --------
            (self.modelo_polinomial, self.transformador_polinomial,
             _, X_teste_poly) = treinar_regressao_polinomial(
                self.X_treino, self.y_treino, self.X_teste, grau=2,
            )
            self.y_previsto_polinomial = self.modelo_polinomial.predict(X_teste_poly)
            self.metricas_polinomial = avaliar_modelo(
                self.y_teste, self.y_previsto_polinomial,
            )

            # -------- 5) Atualizar interface --------
            self._atualizar_cards_metricas()
            self._preencher_tabela_base()
            self._atualizar_graficos()

            # Mensagem de sucesso
            self._atualizar_status(
                f"Modelos treinados com sucesso! "
                f"Base: {qtd} imóveis  |  "
                f"R² Linear: {self.metricas_linear['r2']:.3f}  |  "
                f"R² Polinomial: {self.metricas_polinomial['r2']:.3f}"
            )
            messagebox.showinfo(
                "Treinamento concluído",
                "Os modelos de Regressão Linear e Polinomial foram treinados "
                "com sucesso.\n\nAgora você pode:\n"
                "  •  Precificar um imóvel (aba 2)\n"
                "  •  Visualizar os gráficos comparativos (aba 3)\n"
                "  •  Gerar o relatório final (aba 4)",
            )
        except Exception as erro:
            messagebox.showerror(
                "Erro no treinamento",
                f"Ocorreu um erro durante o processamento:\n\n{erro}",
            )
            self._atualizar_status("Erro no treinamento. Tente novamente.")
        finally:
            self.progresso.stop()
            self.botao_treinar.config(state="normal")

    def _atualizar_cards_metricas(self) -> None:
        """Popula os dois cards de métricas com os valores dos modelos."""
        # Card da Regressão Linear
        r2_lin = self.metricas_linear["r2"]
        self.card_linear.label_r2.config(
            text=f"{r2_lin:.4f}", fg=cor_para_r2(r2_lin),
        )
        self.card_linear.label_mse.config(
            text=f"{self.metricas_linear['mse']:,.2f}",
        )
        self.card_linear.label_rmse.config(
            text=formatar_valor_em_reais(self.metricas_linear["rmse"]),
        )

        # Card da Regressão Polinomial
        r2_poly = self.metricas_polinomial["r2"]
        self.card_polinomial.label_r2.config(
            text=f"{r2_poly:.4f}", fg=cor_para_r2(r2_poly),
        )
        self.card_polinomial.label_mse.config(
            text=f"{self.metricas_polinomial['mse']:,.2f}",
        )
        self.card_polinomial.label_rmse.config(
            text=formatar_valor_em_reais(self.metricas_polinomial["rmse"]),
        )

    def _preencher_tabela_base(self) -> None:
        """Preenche o Treeview da Aba 1 com uma amostra da base de dados."""
        # Limpa qualquer linha anterior.
        for item in self.tree_base.get_children():
            self.tree_base.delete(item)

        # Insere até 100 linhas (para não sobrecarregar a UI).
        amostra = self.base_dados.head(100)
        for i, (_, linha) in enumerate(amostra.iterrows()):
            tag = "par" if i % 2 == 0 else "impar"
            valores = (
                f"{linha['area_construida']:.1f}",
                f"{linha['area_terreno']:.1f}",
                int(linha["quartos"]),
                int(linha["banheiros"]),
                int(linha["vagas_garagem"]),
                int(linha["idade_imovel"]),
                linha["tipo_imovel"],
                int(linha["area_risco"]),
                int(linha["estado_conservacao"]),
                f"{linha['valor_condominio']:.2f}",
                f"{linha['iptu']:.2f}",
                formatar_valor_em_reais(linha["preco_real"]),
            )
            self.tree_base.insert("", "end", values=valores, tags=(tag,))

    def _atualizar_graficos(self) -> None:
        """
        Cria (ou recria) o canvas do matplotlib com os dois gráficos de
        dispersão e o incorpora ao container da Aba 3.
        """
        # Se já houver um canvas anterior, remova-o.
        if self.label_placeholder_grafico is not None:
            self.label_placeholder_grafico.destroy()
            self.label_placeholder_grafico = None
        if self.canvas_grafico is not None:
            self.canvas_grafico.get_tk_widget().destroy()
            self.canvas_grafico = None
        if self.toolbar_grafico is not None:
            self.toolbar_grafico.destroy()
            self.toolbar_grafico = None

        # Cria uma nova Figure (matplotlib) com dois subplots lado a lado.
        figura = Figure(figsize=(11, 5), dpi=100, facecolor=COR_BRANCO)
        eixo1 = figura.add_subplot(1, 2, 1)
        eixo2 = figura.add_subplot(1, 2, 2)

        # -------- Gráfico 1: Regressão Linear --------
        eixo1.scatter(
            self.y_teste, self.y_previsto_linear,
            alpha=0.65, color=COR_AZUL_MEDIO, edgecolors="white",
            label="Imóveis (teste)",
        )
        v_min = float(min(self.y_teste.min(), self.y_previsto_linear.min()))
        v_max = float(max(self.y_teste.max(), self.y_previsto_linear.max()))
        eixo1.plot([v_min, v_max], [v_min, v_max],
                   color=COR_VERMELHO_ERRO, linestyle="--",
                   label="Linha ideal (previsto = real)")
        eixo1.set_title("Regressão Linear Múltipla",
                        fontsize=12, fontweight="bold", color=COR_AZUL_ESCURO)
        eixo1.set_xlabel("Preço Real (R$)")
        eixo1.set_ylabel("Preço Previsto (R$)")
        eixo1.grid(True, linestyle=":", alpha=0.5)
        eixo1.legend(fontsize=9)

        # -------- Gráfico 2: Regressão Polinomial --------
        eixo2.scatter(
            self.y_teste, self.y_previsto_polinomial,
            alpha=0.65, color=COR_VERDE_OK, edgecolors="white",
            label="Imóveis (teste)",
        )
        v_min2 = float(min(self.y_teste.min(), self.y_previsto_polinomial.min()))
        v_max2 = float(max(self.y_teste.max(), self.y_previsto_polinomial.max()))
        eixo2.plot([v_min2, v_max2], [v_min2, v_max2],
                   color=COR_VERMELHO_ERRO, linestyle="--",
                   label="Linha ideal (previsto = real)")
        eixo2.set_title("Regressão Polinomial (grau 2)",
                        fontsize=12, fontweight="bold", color=COR_AZUL_ESCURO)
        eixo2.set_xlabel("Preço Real (R$)")
        eixo2.set_ylabel("Preço Previsto (R$)")
        eixo2.grid(True, linestyle=":", alpha=0.5)
        eixo2.legend(fontsize=9)

        figura.tight_layout()

        # Embute a figura no Tkinter.
        self.canvas_grafico = FigureCanvasTkAgg(
            figura, master=self.container_graficos,
        )
        self.canvas_grafico.draw()
        self.canvas_grafico.get_tk_widget().pack(fill="both", expand=True)

        # Barra de navegação do matplotlib (zoom, pan, salvar como imagem).
        self.toolbar_grafico = NavigationToolbar2Tk(
            self.canvas_grafico, self.container_graficos,
        )
        self.toolbar_grafico.update()
        self.toolbar_grafico.configure(bg=COR_BRANCO)

    def _acao_prever_preco(self) -> None:
        """Handler do botão «Calcular Preço» na Aba 2."""
        # Verificação: o modelo já foi treinado?
        if self.modelo_polinomial is None:
            messagebox.showwarning(
                "Modelo não treinado",
                "Você precisa gerar a base e treinar os modelos primeiro.\n"
                "Vá para a aba «1. Base de Dados & Modelos» e clique no "
                "botão de treinamento.",
            )
            self.notebook.select(self.aba_base)
            return

        # ---- Leitura e validação dos campos do formulário ----
        try:
            dados = {
                "area_construida":    float(self.variaveis_form["area_construida"].get()),
                "area_terreno":       float(self.variaveis_form["area_terreno"].get()),
                "quartos":            int(self.variaveis_form["quartos"].get()),
                "banheiros":          int(self.variaveis_form["banheiros"].get()),
                "vagas_garagem":      int(self.variaveis_form["vagas_garagem"].get()),
                "idade_imovel":       int(self.variaveis_form["idade_imovel"].get()),
                "tipo_imovel":        0 if self.variaveis_form["tipo_imovel"].get() == "Casa" else 1,
                "area_risco":         int(self.variaveis_form["area_risco"].get()),
                "estado_conservacao": int(self.variaveis_form["estado_conservacao"].get()),
                "valor_condominio":   float(self.variaveis_form["valor_condominio"].get()),
                "iptu":               float(self.variaveis_form["iptu"].get()),
            }
        except (tk.TclError, ValueError) as erro:
            messagebox.showerror(
                "Valores inválidos",
                f"Verifique os campos preenchidos. Todos devem ser numéricos.\n\n"
                f"Detalhe: {erro}",
            )
            return

        # ---- Cálculo da previsão ----
        try:
            preco = prever_preco_imovel(
                dados_imovel=dados,
                colunas_x=list(self.X.columns),
                transformador_polinomial=self.transformador_polinomial,
                modelo_polinomial=self.modelo_polinomial,
            )
        except Exception as erro:
            messagebox.showerror(
                "Erro na predição",
                f"Ocorreu um erro ao calcular o preço:\n\n{erro}",
            )
            return

        categoria = classificar_imovel(preco)

        # ---- Guarda para o relatório ----
        self.ultimo_dados_imovel = dados
        self.ultimo_preco_previsto = preco
        self.ultima_categoria = categoria

        # ---- Atualização visual do painel de resultado ----
        self.label_preco_previsto.config(text=formatar_valor_em_reais(preco))

        # Cores da tag da categoria
        cores_categoria = {
            "Econômico":     COR_AZUL_CLARO,
            "Intermediário": COR_AZUL_MEDIO,
            "Alto Padrão":   COR_AZUL_ESCURO,
            "Luxo":          COR_VERDE_OK,
        }
        cor_texto_categoria = {
            "Econômico":     COR_TEXTO_ESCURO,
            "Intermediário": COR_BRANCO,
            "Alto Padrão":   COR_BRANCO,
            "Luxo":          COR_BRANCO,
        }
        self.label_categoria.config(
            text=f"  {categoria}  ",
            bg=cores_categoria[categoria],
            fg=cor_texto_categoria[categoria],
        )

        # ---- Atualiza o relatório final ----
        self._atualizar_relatorio_final()

        self._atualizar_status(
            f"Preço estimado: {formatar_valor_em_reais(preco)}  |  "
            f"Categoria: {categoria}"
        )

    def _acao_preencher_exemplo(self) -> None:
        """Preenche o formulário com um exemplo de imóvel intermediário."""
        exemplo = {
            "area_construida":    180.0,
            "area_terreno":       300.0,
            "quartos":            3,
            "banheiros":          3,
            "vagas_garagem":      2,
            "idade_imovel":       8,
            "tipo_imovel":        "Casa",
            "area_risco":         2,
            "estado_conservacao": 4,
            "valor_condominio":   250.0,
            "iptu":               2200.0,
        }
        for chave, valor in exemplo.items():
            self.variaveis_form[chave].set(valor)
        self._atualizar_status("Formulário preenchido com dados de exemplo.")

    def _acao_limpar_formulario(self) -> None:
        """Restaura os valores padrão do formulário."""
        padroes = {
            "area_construida": 120.0, "area_terreno": 200.0, "quartos": 3,
            "banheiros": 2, "vagas_garagem": 2, "idade_imovel": 10,
            "tipo_imovel": "Casa", "area_risco": 2, "estado_conservacao": 4,
            "valor_condominio": 350.0, "iptu": 1800.0,
        }
        for chave, valor in padroes.items():
            self.variaveis_form[chave].set(valor)

        # Reseta o painel de resultado.
        self.label_preco_previsto.config(text="R$ —,--")
        self.label_categoria.config(
            text="—", bg=COR_AZUL_CLARO, fg=COR_AZUL_ESCURO,
        )
        self._atualizar_status("Formulário restaurado aos valores padrão.")

    # ==================================================================
    # RELATÓRIO FINAL (TEXTO)
    # ==================================================================
    def _atualizar_relatorio_final(self) -> None:
        """Monta e renderiza o relatório completo na Aba 4."""
        self.texto_relatorio.config(state="normal")
        self.texto_relatorio.delete("1.0", "end")

        dados = self.ultimo_dados_imovel
        preco = self.ultimo_preco_previsto
        categoria = self.ultima_categoria
        m_lin = self.metricas_linear
        m_poly = self.metricas_polinomial

        tipo_legivel = "Casa" if dados["tipo_imovel"] == 0 else "Apartamento"

        # ---- Título ----
        self.texto_relatorio.insert(
            "end",
            "RELATÓRIO FINAL — SISTEMA INTELIGENTE DE PRECIFICAÇÃO\n",
            "titulo",
        )
        self.texto_relatorio.insert(
            "end",
            "Documento gerado automaticamente pelo módulo educacional SENAI/FIESC.\n\n",
        )

        # ---- Dados informados ----
        self.texto_relatorio.insert("end", "DADOS INFORMADOS DO IMÓVEL\n", "secao")
        linhas_dados = [
            ("Área construída",     f"{dados['area_construida']:.2f} m²"),
            ("Área do terreno",     f"{dados['area_terreno']:.2f} m²"),
            ("Quartos",             str(dados['quartos'])),
            ("Banheiros",           str(dados['banheiros'])),
            ("Vagas de garagem",    str(dados['vagas_garagem'])),
            ("Idade do imóvel",     f"{dados['idade_imovel']} anos"),
            ("Tipo do imóvel",      tipo_legivel),
            ("Área de risco (1-5)", str(dados['area_risco'])),
            ("Estado de conservação (1-5)", str(dados['estado_conservacao'])),
            ("Condomínio mensal",   formatar_valor_em_reais(dados['valor_condominio'])),
            ("IPTU anual",          formatar_valor_em_reais(dados['iptu'])),
        ]
        for rot, val in linhas_dados:
            self.texto_relatorio.insert("end", f"  {rot:.<35} {val}\n")

        # ---- Resultado da previsão ----
        self.texto_relatorio.insert("end", "\nRESULTADO DA PREVISÃO\n", "secao")
        self.texto_relatorio.insert(
            "end",
            f"  Valor previsto do imóvel: {formatar_valor_em_reais(preco)}\n",
            "destaque",
        )
        self.texto_relatorio.insert(
            "end",
            f"  Categoria de mercado....: {categoria}\n",
        )
        self.texto_relatorio.insert(
            "end",
            "  Modelo utilizado.........: Regressão Polinomial (grau 2)\n",
        )

        # ---- Indicadores dos modelos ----
        self.texto_relatorio.insert(
            "end", "\nINDICADORES DO MODELO — REGRESSÃO LINEAR MÚLTIPLA\n", "secao",
        )
        self.texto_relatorio.insert("end", f"  R² ..... {m_lin['r2']:.4f}\n")
        self.texto_relatorio.insert("end", f"  MSE .... {m_lin['mse']:,.2f}\n")
        self.texto_relatorio.insert(
            "end", f"  RMSE ... {formatar_valor_em_reais(m_lin['rmse'])}\n",
        )

        self.texto_relatorio.insert(
            "end", "\nINDICADORES DO MODELO — REGRESSÃO POLINOMIAL (grau 2)\n", "secao",
        )
        self.texto_relatorio.insert("end", f"  R² ..... {m_poly['r2']:.4f}\n")
        self.texto_relatorio.insert("end", f"  MSE .... {m_poly['mse']:,.2f}\n")
        self.texto_relatorio.insert(
            "end", f"  RMSE ... {formatar_valor_em_reais(m_poly['rmse'])}\n",
        )

        # ---- Comparação entre os modelos ----
        self.texto_relatorio.insert("end", "\nCOMPARAÇÃO ENTRE OS MODELOS\n", "secao")
        if m_poly["r2"] > m_lin["r2"]:
            veredito = ("A Regressão Polinomial apresentou desempenho SUPERIOR "
                        "à Regressão Linear.")
        elif m_poly["r2"] < m_lin["r2"]:
            veredito = ("A Regressão Linear apresentou desempenho SUPERIOR "
                        "à Regressão Polinomial.")
        else:
            veredito = "Os dois modelos apresentaram desempenho EQUIVALENTE."
        self.texto_relatorio.insert("end", f"  {veredito}\n")

        # ---- Observação final ----
        self.texto_relatorio.insert("end", "\nOBSERVAÇÃO DIDÁTICA\n", "secao")
        self.texto_relatorio.insert(
            "end",
            "  A categoria de mercado (Econômico / Intermediário / Alto Padrão\n"
            "  / Luxo) é atribuída por uma regra de negócio simples (if/elif/\n"
            "  else) sobre o valor previsto pelo modelo, e portanto NÃO faz\n"
            "  parte do algoritmo de Machine Learning em si — trata-se apenas\n"
            "  de uma etapa de pós-processamento.\n",
        )

        self.texto_relatorio.config(state="disabled")


# ==================================================================================
# MÓDULO 7 — PONTO DE ENTRADA
# ==================================================================================
#
# A verificação `if __name__ == "__main__":` garante que a aplicação só
# será iniciada quando o arquivo for executado diretamente, e não quando
# for importado como módulo por outro script.

def main() -> None:
    """Cria a janela principal e inicia o loop de eventos do Tkinter."""
    app = AplicacaoPrecificacao()
    # mainloop() coloca a aplicação em execução até que o usuário a feche.
    app.mainloop()


if __name__ == "__main__":
    main()
