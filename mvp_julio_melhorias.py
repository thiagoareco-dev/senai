"""
================================================================================
SISTEMA DE ANÁLISE PREDITIVA - REGRESSÃO LINEAR MÚLTIPLA
================================================================================
Script autoexecutável para análise de propensão de clientes a contratar seguros.

CORREÇÃO APLICADA (ModuleNotFoundError: No module named 'seaborn'):
- As importações de bibliotecas de terceiros (numpy, pandas, sklearn, seaborn...)
  eram feitas no topo do arquivo, ANTES de ensure_dependencies() rodar.
  Isso causava o erro quando a lib não estava instalada.
- Solução: as importações de terceiros agora acontecem DENTRO das funções,
  depois que ensure_dependencies() garante a instalação.
- seaborn tornou-se OPCIONAL (o script funciona sem ele).
================================================================================
"""

# ============================================================================
# BLOCO 1: VERIFICAÇÃO E INSTALAÇÃO DE BIBLIOTECAS
# ============================================================================
# Apenas bibliotecas da STANDARD LIBRARY são importadas no topo.
# Bibliotecas de terceiros são importadas depois da instalação.

import subprocess
import sys
import importlib
import logging
from typing import Any, Dict, List, Optional, Tuple

# Configuração de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

REQUIRED_PACKAGES = {
    'pandas': 'pandas',
    'numpy': 'numpy',
    'scikit-learn': 'sklearn',
    'matplotlib': 'matplotlib',
    'seaborn': 'seaborn',
    'joblib': 'joblib'
}


def install_package(package_name: str, import_name: str = None) -> bool:
    """Instala um pacote Python via pip se não estiver disponível."""
    import_name = import_name or package_name
    try:
        importlib.import_module(import_name)
        logger.info(f"✅ Pacote '{package_name}' já está instalado")
        return True
    except ImportError:
        logger.info(f"📦 Instalando pacote '{package_name}'...")
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", package_name, "-q"
            ])
            logger.info(f"✅ Pacote '{package_name}' instalado com sucesso")
            return True
        except subprocess.CalledProcessError as e:
            logger.error(f"❌ Falha ao instalar '{package_name}': {e}")
            return False


def ensure_dependencies() -> bool:
    """Verifica e instala todas as dependências necessárias."""
    logger.info("=" * 60)
    logger.info("🔍 VERIFICANDO DEPENDÊNCIAS...")
    logger.info("=" * 60)

    all_ok = True
    for pkg_name, import_name in REQUIRED_PACKAGES.items():
        # seaborn é opcional: se falhar, não derruba a execução
        ok = install_package(pkg_name, import_name)
        if not ok and import_name != 'seaborn':
            all_ok = False

    if all_ok:
        logger.info("✅ Todas as dependências essenciais estão instaladas!")
    else:
        logger.error("❌ Algumas dependências essenciais não puderam ser instaladas")

    logger.info("=" * 60)
    return all_ok


# ============================================================================
# BLOCO 2: IMPORTAÇÕES DA STANDARD LIBRARY (seguras no topo)
# ============================================================================

import json
import os
import random
from dataclasses import dataclass, field
from datetime import datetime
import warnings

warnings.filterwarnings('ignore', category=DeprecationWarning)
warnings.filterwarnings('ignore', category=UserWarning)

# NOTA: numpy, pandas, matplotlib, sklearn, seaborn, statsmodels e joblib
# são importados dentro das funções, DEPOIS de ensure_dependencies().


# ============================================================================
# BLOCO 3: DEFINIÇÃO DE TIPOS E DATACLASSES
# ============================================================================

@dataclass
class Cliente:
    """Representa um cliente com suas características socioeconômicas."""
    idade: int
    renda_mensal: float
    patrimonio: float
    escolaridade: int  # 0-Ensino Médio, 1-Graduação, 2-Pós-graduação
    tempo_emprego: float  # anos
    dependentes: int
    possui_imovel_proprio: bool
    possui_veiculo: bool
    id: Optional[int] = None

    def __post_init__(self):
        """Valida os dados do cliente no momento da criação."""
        if self.idade < 18 or self.idade > 100:
            raise ValueError(f"Idade inválida: {self.idade}")
        if self.renda_mensal < 0:
            raise ValueError(f"Renda negativa: {self.renda_mensal}")
        if self.patrimonio < 0:
            raise ValueError(f"Patrimônio negativo: {self.patrimonio}")
        if self.escolaridade not in [0, 1, 2]:
            raise ValueError(f"Escolaridade inválida: {self.escolaridade}")
        if self.tempo_emprego < 0:
            raise ValueError(f"Tempo de emprego negativo: {self.tempo_emprego}")
        if self.dependentes < 0:
            raise ValueError(f"Número de dependentes negativo: {self.dependentes}")

    def to_dict(self) -> Dict[str, Any]:
        """Converte cliente para dicionário (útil para serialização)."""
        return {
            'id': self.id,
            'idade': self.idade,
            'renda_mensal': self.renda_mensal,
            'patrimonio': self.patrimonio,
            'escolaridade': self.escolaridade,
            'tempo_emprego': self.tempo_emprego,
            'dependentes': self.dependentes,
            'possui_imovel_proprio': int(self.possui_imovel_proprio),
            'possui_veiculo': int(self.possui_veiculo)
        }


@dataclass
class PredicaoResultado:
    """Resultado da predição para um cliente."""
    score_geral: int
    tendencia_adimplencia: str
    prob_adimplencia_pct: float
    propensoes: Dict[str, float]
    risco_retencao: Dict[str, Any]
    cliente_id: Optional[int] = None
    data_predicao: str = field(default_factory=lambda: datetime.now().isoformat())


# ============================================================================
# BLOCO 4: GERADOR DE DADOS SINTÉTICOS
# ============================================================================

class GeradorDados:
    """Gera dados sintéticos para treinamento e teste do modelo."""

    def __init__(self, seed: int = 42):
        import numpy as np
        np.random.seed(seed)
        random.seed(seed)

    def gerar_cliente_aleatorio(self, id: int) -> Cliente:
        """Gera um cliente com características aleatórias realistas."""
        import numpy as np
        idade = int(np.random.randint(22, 70))
        renda_mensal = float(np.random.uniform(1500, 25000))
        patrimonio = renda_mensal * float(np.random.uniform(6, 120))

        return Cliente(
            id=id,
            idade=idade,
            renda_mensal=round(renda_mensal, 2),
            patrimonio=round(patrimonio, 2),
            escolaridade=int(np.random.choice([0, 1, 2], p=[0.3, 0.5, 0.2])),
            tempo_emprego=round(float(np.random.uniform(0.5, 30)), 1),
            dependentes=int(np.random.randint(0, 4)),
            possui_imovel_proprio=bool(np.random.choice([True, False], p=[0.6, 0.4])),
            possui_veiculo=bool(np.random.choice([True, False], p=[0.7, 0.3]))
        )

    def gerar_base_clientes(self, n: int) -> List[Cliente]:
        """Gera uma lista de n clientes."""
        return [self.gerar_cliente_aleatorio(i) for i in range(n)]

    def calcular_propensoes_reais(self, cliente: Cliente) -> Dict[str, float]:
        """Calcula as propensões reais com base em regras de negócio."""
        import numpy as np
        fatores = {
            'seguro_vida': (
                (cliente.idade / 100) * 0.3 +
                (cliente.dependentes / 3) * 0.3 +
                (cliente.renda_mensal / 30000) * 0.2 +
                (1 if cliente.possui_imovel_proprio else 0) * 0.2
            ),
            'seguro_automovel': (
                (1 if cliente.possui_veiculo else 0) * 0.5 +
                (cliente.renda_mensal / 30000) * 0.3 +
                (cliente.idade / 100) * 0.2
            ),
            'seguro_residencial': (
                (1 if cliente.possui_imovel_proprio else 0) * 0.5 +
                (cliente.patrimonio / 1000000) * 0.3 +
                (cliente.idade / 100) * 0.2
            ),
            'previdencia_privada': (
                (cliente.renda_mensal / 30000) * 0.4 +
                (cliente.escolaridade / 2) * 0.3 +
                (cliente.tempo_emprego / 30) * 0.3
            )
        }
        return {
            k: min(0.95, max(0.05, v + float(np.random.uniform(-0.15, 0.15))))
            for k, v in fatores.items()
        }


# ============================================================================
# BLOCO 5: MODELO PREDITIVO
# ============================================================================

class ModeloPreditivo:
    """Modelo de regressão linear múltipla para predição de propensão."""

    def __init__(self):
        from sklearn.preprocessing import StandardScaler
        self.modelo = None
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_names = [
            'idade', 'renda_mensal', 'patrimonio', 'escolaridade',
            'tempo_emprego', 'dependentes', 'possui_imovel_proprio',
            'possui_veiculo'
        ]
        self.target_names = [
            'seguro_vida_prob', 'seguro_auto_prob',
            'seguro_res_prob', 'prev_priv_prob'
        ]
        self.metricas = {}

    def preparar_dados(self, clientes: List[Cliente]):
        """Converte lista de clientes em DataFrame com features e targets."""
        import pandas as pd
        if not clientes:
            raise ValueError("Lista de clientes vazia")

        dados = []
        gerador = GeradorDados()

        for cliente in clientes:
            try:
                row = cliente.to_dict()
                propensoes = gerador.calcular_propensoes_reais(cliente)
                row.update({
                    'seguro_vida_prob': propensoes['seguro_vida'],
                    'seguro_auto_prob': propensoes['seguro_automovel'],
                    'seguro_res_prob': propensoes['seguro_residencial'],
                    'prev_priv_prob': propensoes['previdencia_privada']
                })
                dados.append(row)
            except Exception as e:
                logger.warning(f"Erro ao processar cliente {cliente.id}: {e}")
                continue

        df = pd.DataFrame(dados)

        missing_features = set(self.feature_names) - set(df.columns)
        if missing_features:
            raise ValueError(f"Features faltando: {missing_features}")

        X = df[self.feature_names]
        y = df[self.target_names]
        return X, y

    def treinar(self, clientes: List[Cliente]) -> Dict[str, Any]:
        """Treina o modelo de regressão linear múltipla."""
        from sklearn.linear_model import LinearRegression
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import mean_squared_error, r2_score

        logger.info("🚀 Iniciando treinamento do modelo...")

        X, y = self.preparar_dados(clientes)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)

        self.modelo = {}
        metricas = {}

        for i, target in enumerate(self.target_names):
            logger.info(f"📊 Treinando modelo para {target}...")

            modelo = LinearRegression()
            modelo.fit(X_train_scaled, y_train.iloc[:, i])

            y_pred = modelo.predict(X_test_scaled)
            r2 = r2_score(y_test.iloc[:, i], y_pred)
            mse = mean_squared_error(y_test.iloc[:, i], y_pred)

            self.modelo[target] = modelo
            metricas[target] = {
                'r2_score': round(r2, 4),
                'mse': round(mse, 4),
                'coeficientes': dict(zip(self.feature_names, modelo.coef_)),
                'intercept': round(float(modelo.intercept_), 4)
            }

            logger.info(f"   ✅ R²: {r2:.4f}, MSE: {mse:.4f}")

        self.is_trained = True
        self.metricas = metricas
        self._salvar_modelo()

        logger.info("✅ Modelo treinado com sucesso!")
        return metricas

    def _salvar_modelo(self):
        """Salva o modelo treinado em disco."""
        try:
            import joblib
            os.makedirs('models', exist_ok=True)
            joblib.dump(self.modelo, 'models/modelo_preditor.pkl')
            joblib.dump(self.scaler, 'models/scaler.pkl')
            logger.info("💾 Modelo salvo em 'models/'")
        except Exception as e:
            logger.warning(f"⚠️ Não foi possível salvar o modelo: {e}")

    def _carregar_modelo(self):
        """Carrega modelo salvo em disco."""
        try:
            import joblib
            self.modelo = joblib.load('models/modelo_preditor.pkl')
            self.scaler = joblib.load('models/scaler.pkl')
            self.is_trained = True
            logger.info("📂 Modelo carregado com sucesso!")
            return True
        except Exception:
            return False

    def predizer(self, cliente: Cliente) -> PredicaoResultado:
        """Gera predições para um cliente individual."""
        import numpy as np
        import pandas as pd

        if not self.is_trained:
            if not self._carregar_modelo():
                raise ValueError("Modelo não treinado e nenhum modelo salvo encontrado")

        try:
            cliente_dict = cliente.to_dict()

            X_cliente = pd.DataFrame([{
                'idade': cliente_dict.get('idade', 30),
                'renda_mensal': cliente_dict.get('renda_mensal', 5000),
                'patrimonio': cliente_dict.get('patrimonio', 50000),
                'escolaridade': cliente_dict.get('escolaridade', 1),
                'tempo_emprego': cliente_dict.get('tempo_emprego', 5),
                'dependentes': cliente_dict.get('dependentes', 0),
                'possui_imovel_proprio': cliente_dict.get('possui_imovel_proprio', 0),
                'possui_veiculo': cliente_dict.get('possui_veiculo', 0)
            }])

            X_scaled = self.scaler.transform(X_cliente)

            predicoes = {}
            for target, modelo in self.modelo.items():
                valor = modelo.predict(X_scaled)[0]
                predicoes[target] = max(0, min(100, valor * 100))

            score_geral = int(np.mean([predicoes[t] for t in self.target_names]) * 10)
            prob_adimplencia = float(np.mean([predicoes[t] for t in self.target_names]))
            tendencia = "Alta" if prob_adimplencia >= 60 else "Média" if prob_adimplencia >= 40 else "Baixa"

            prob_churn = max(0, min(100, 100 - (prob_adimplencia * 0.7)))
            tempo_meses = int(prob_adimplencia * 2.4)

            faixas_tempo = {0: "Curto Prazo", 24: "Médio Prazo", 60: "Longo Prazo"}
            if tempo_meses < 24:
                faixa_tempo = faixas_tempo[0]
            elif tempo_meses < 60:
                faixa_tempo = faixas_tempo[24]
            else:
                faixa_tempo = faixas_tempo[60]

            return PredicaoResultado(
                score_geral=score_geral,
                tendencia_adimplencia=tendencia,
                prob_adimplencia_pct=round(prob_adimplencia, 1),
                propensoes={
                    'seguro_vida': round(predicoes['seguro_vida_prob'], 1),
                    'seguro_automovel': round(predicoes['seguro_auto_prob'], 1),
                    'seguro_residencial': round(predicoes['seguro_res_prob'], 1),
                    'previdencia_privada': round(predicoes['prev_priv_prob'], 1)
                },
                risco_retencao={
                    'prob_churn': round(prob_churn, 1),
                    'faixa_tempo': faixa_tempo,
                    'tempo_estimado_meses': tempo_meses
                },
                cliente_id=cliente.id
            )

        except Exception as e:
            logger.error(f"❌ Erro na predição: {e}")
            return PredicaoResultado(
                score_geral=500,
                tendencia_adimplencia="Indefinida",
                prob_adimplencia_pct=50.0,
                propensoes={
                    'seguro_vida': 0.0,
                    'seguro_automovel': 0.0,
                    'seguro_residencial': 0.0,
                    'previdencia_privada': 0.0
                },
                risco_retencao={
                    'prob_churn': 50.0,
                    'faixa_tempo': "Indefinida",
                    'tempo_estimado_meses': 0
                },
                cliente_id=cliente.id
            )


# ============================================================================
# BLOCO 6: VISUALIZAÇÃO E RELATÓRIOS
# ============================================================================

class Visualizador:
    """Responsável por gerar visualizações e relatórios."""

    @staticmethod
    def gerar_relatorio_individual(predicao: PredicaoResultado) -> str:
        """Gera um relatório formatado para um cliente."""
        linhas = []
        linhas.append("=" * 70)
        linhas.append("📊 RELATÓRIO DE ANÁLISE PREDITIVA - CLIENTE")
        linhas.append("=" * 70)
        linhas.append(f"🆔 Cliente ID: {predicao.cliente_id if predicao.cliente_id is not None else 'N/A'}")
        linhas.append(f"📅 Data: {predicao.data_predicao}")
        linhas.append("")
        linhas.append("🏆 SCORE GERAL:")
        linhas.append(f"   {predicao.score_geral} / 1000")
        linhas.append("")
        linhas.append(f"📈 TENDÊNCIA DE ADIMPLÊNCIA: {predicao.tendencia_adimplencia}")
        linhas.append(f"   Probabilidade: {predicao.prob_adimplencia_pct}%")
        linhas.append("")
        linhas.append("🎯 PROPENSÃO POR PRODUTO:")
        for produto, valor in predicao.propensoes.items():
            nome_produto = produto.replace('_', ' ').title()
            barra = "█" * int(valor / 5) + "░" * int(20 - valor / 5)
            linhas.append(f"   {nome_produto:20} {barra} {valor:5.1f}%")
        linhas.append("")
        linhas.append("⚠️ RISCO DE RETENÇÃO:")
        linhas.append(f"   Probabilidade de Churn: {predicao.risco_retencao['prob_churn']}%")
        linhas.append(f"   Tempo estimado: {predicao.risco_retencao['faixa_tempo']}")
        linhas.append(f"   (~{predicao.risco_retencao['tempo_estimado_meses']} meses)")
        linhas.append("")
        linhas.append("💡 PRODUTO RECOMENDADO:")

        melhor_produto = max(predicao.propensoes.items(), key=lambda x: x[1])
        nome_melhor = melhor_produto[0].replace('_', ' ').title()
        linhas.append(f"   ⭐ {nome_melhor}: {melhor_produto[1]}%")
        linhas.append("=" * 70)

        return "\n".join(linhas)

    @staticmethod
    def plotar_predicoes(predicoes: List[PredicaoResultado], save_path: str = None):
        """Gera gráficos comparativos das predições."""
        import numpy as np
        import pandas as pd
        import matplotlib
        matplotlib.use('Agg')  # backend sem display, evita erros em terminal
        import matplotlib.pyplot as plt

        # seaborn é opcional
        try:
            import seaborn as sns  # noqa: F401
            sns.set_style("whitegrid")
        except ImportError:
            logger.warning("⚠️ seaborn não disponível; seguindo sem ele.")

        if not predicoes:
            return

        data = []
        for p in predicoes:
            for produto, valor in p.propensoes.items():
                data.append({
                    'Cliente': f"Cliente {p.cliente_id if p.cliente_id is not None else 'N/A'}",
                    'Produto': produto.replace('_', ' ').title(),
                    'Propensão': valor,
                    'Score': p.score_geral
                })

        df = pd.DataFrame(data)

        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Análise de Propensão por Produto', fontsize=16)
        cores = ['#10b981', '#3b82f6', '#f59e0b', '#8b5cf6']

        ax = axes[0, 0]
        produtos = df.groupby('Produto')['Propensão'].mean().sort_values(ascending=False)
        produtos.plot(kind='bar', ax=ax, color=cores)
        ax.set_title('Propensão Média por Produto')
        ax.set_ylabel('Propensão (%)')
        ax.set_xlabel('')

        ax = axes[0, 1]
        pivot = df.pivot(index='Cliente', columns='Produto', values='Propensão')
        pivot.plot(kind='bar', ax=ax, color=cores)
        ax.set_title('Propensão por Cliente')
        ax.set_ylabel('Propensão (%)')
        ax.set_xlabel('')
        ax.legend(loc='upper right')

        ax = axes[1, 0]
        scores = [p.score_geral for p in predicoes]
        ax.hist(scores, bins=15, color='#6366f1', edgecolor='white')
        ax.axvline(np.mean(scores), color='red', linestyle='--', label=f'Média: {np.mean(scores):.0f}')
        ax.set_title('Distribuição dos Scores')
        ax.set_xlabel('Score')
        ax.set_ylabel('Frequência')
        ax.legend()

        ax = axes[1, 1]
        churn = [p.risco_retencao['prob_churn'] for p in predicoes]
        ax.scatter(scores, churn, alpha=0.6, color='#ef4444')
        ax.set_title('Relação Score vs Risco de Churn')
        ax.set_xlabel('Score')
        ax.set_ylabel('Risco de Churn (%)')

        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches='tight')
            logger.info(f"📊 Gráfico salvo em: {save_path}")

        plt.close(fig)


# ============================================================================
# BLOCO 7: EXECUÇÃO PRINCIPAL
# ============================================================================

def main():
    """Função principal que executa todo o pipeline."""
    print("\n" + "=" * 70)
    print("🚀 SISTEMA DE ANÁLISE PREDITIVA - REGRESSÃO LINEAR MÚLTIPLA")
    print("=" * 70)

    # 1. Verificar dependências ANTES de qualquer import de terceiros
    if not ensure_dependencies():
        print("❌ Falha ao instalar dependências essenciais. Abortando...")
        return

    # Imports de terceiros só agora (garantidamente instalados)
    import numpy as np

    print("\n" + "=" * 70)
    print("📊 INICIANDO ANÁLISE PREDITIVA")
    print("=" * 70)

    logger.info("🔄 Gerando base de dados sintética...")
    gerador = GeradorDados(seed=42)

    n_clientes_treino = 1000
    n_clientes_teste = 5

    clientes_treino = gerador.gerar_base_clientes(n_clientes_treino)
    clientes_teste = gerador.gerar_base_clientes(n_clientes_teste)

    logger.info(f"✅ Gerados {len(clientes_treino)} clientes para treino e {len(clientes_teste)} para teste")

    logger.info("\n" + "-" * 70)
    modelo = ModeloPreditivo()
    metricas = modelo.treinar(clientes_treino)

    logger.info("\n📊 MÉTRICAS DO MODELO:")
    for target, metrica in metricas.items():
        logger.info(f"   {target}:")
        logger.info(f"      R²: {metrica['r2_score']}")
        logger.info(f"      MSE: {metrica['mse']}")

    logger.info("\n" + "-" * 70)
    logger.info("🎯 REALIZANDO PREDIÇÕES...")

    visualizador = Visualizador()
    predicoes = []

    for cliente in clientes_teste:
        try:
            predicao = modelo.predizer(cliente)
            predicoes.append(predicao)
            print("\n" + visualizador.gerar_relatorio_individual(predicao))
        except Exception as e:
            logger.error(f"❌ Erro ao predizer cliente {cliente.id}: {e}")

    logger.info("\n" + "-" * 70)
    logger.info("📈 GERANDO VISUALIZAÇÕES...")

    try:
        visualizador.plotar_predicoes(predicoes, save_path='predicoes_grafico.png')
    except Exception as e:
        logger.error(f"❌ Erro ao gerar gráficos: {e}")

    print("\n" + "=" * 70)
    print("✅ ANÁLISE CONCLUÍDA COM SUCESSO!")
    print("=" * 70)

    print("\n📊 RESUMO FINAL:")
    print(f"   • Modelo treinado com {n_clientes_treino} clientes")
    print(f"   • {len(predicoes)} predições realizadas")
    if predicoes:
        print(f"   • Score médio: {np.mean([p.score_geral for p in predicoes]):.0f}")

    try:
        resultados = []
        for p in predicoes:
            row = p.__dict__.copy()
            row['propensoes'] = json.dumps(row['propensoes'])
            row['risco_retencao'] = json.dumps(row['risco_retencao'])
            resultados.append(row)

        import pandas as pd
        df_resultados = pd.DataFrame(resultados)
        df_resultados.to_csv('resultados_predicoes.csv', index=False)
        logger.info("💾 Resultados salvos em 'resultados_predicoes.csv'")
    except Exception as e:
        logger.warning(f"⚠️ Não foi possível exportar resultados: {e}")

    print("\n📁 Arquivos gerados:")
    print("   • models/modelo_preditor.pkl - Modelo treinado")
    print("   • models/scaler.pkl - Scaler para padronização")
    print("   • predicoes_grafico.png - Gráficos de análise")
    print("   • resultados_predicoes.csv - Resultados exportados")
    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
