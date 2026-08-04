# -*- coding: utf-8 -*-
"""
=======================================================================
  🎯 GERADOR DE PROMPT PARA IA — v2.0 (Backend Python + Frontend HTML)
=======================================================================
  Autor Técnico : Thiago Francisco de Souza Areco (CESOA/CAIXA)
  Local / Data  : Brasília/DF · 15/07/2026
=======================================================================
  NOTAS DA VERSÃO (por que é 100% OFFLINE):
  - Usa APENAS bibliotecas NATIVAS do Python (http.server, json,
    webbrowser, socket, threading, datetime, os, sys).
  - NÃO instala nada via pip — funciona atrás de proxy corporativo
    bloqueado (rede CAIXA).
  - O frontend é uma página HTML embutida neste próprio arquivo,
    servida em http://127.0.0.1:<porta> e aberta automaticamente
    no navegador padrão da estação.
  - Copiar para a área de transferência e salvar .txt são feitos
    pelo próprio navegador (Clipboard API + download Blob), sem
    nenhuma dependência externa.
=======================================================================
  EXECUÇÃO:
      python gerador_prompt_ia.py
  ou, após empacotar com PyInstaller (ver build_windows.bat):
      GeradorPromptIA.exe   (duplo clique — não requer Python)
=======================================================================
  DEPENDÊNCIAS: nenhuma além da biblioteca padrão do Python 3.8+.
=======================================================================
"""

# ---------------------------------------------------------------------
# BLOCO 1 — Verificação silenciosa do ambiente (sem pip install)
# ---------------------------------------------------------------------
import sys


def verificar_ambiente():
    """Confere se os módulos nativos necessários existem. Nunca instala nada."""
    try:
        import http.server  # noqa: F401
        import json         # noqa: F401
        import webbrowser   # noqa: F401
    except ImportError as erro:  # praticamente impossível em CPython padrão
        print("=" * 60)
        print("❌ Módulo nativo ausente:", erro.name)
        print("Este programa usa somente a biblioteca padrão do Python.")
        print("Windows : reinstale o Python em https://python.org (marque 'Add to PATH').")
        print("Linux   : sudo apt install python3")
        print("macOS   : brew install python3")
        print("=" * 60)
        sys.exit(1)


verificar_ambiente()

# ---------------------------------------------------------------------
# BLOCO 2 — Imports (todos nativos)
# ---------------------------------------------------------------------
import json
import os
import socket
import threading
import webbrowser
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

# ---------------------------------------------------------------------
# BLOCO 3 — Constante PERGUNTAS (11 dicionários) + template do prompt
# ---------------------------------------------------------------------
PERGUNTAS = [
    {
        "id": "problema",
        "titulo": "1. Problema / melhoria proposta",
        "tipo": "checkbox",
        "opcoes": [
            "Automação de processo manual",
            "Redução de tempo de atendimento",
            "Análise preditiva / detecção de anomalias",
            "Acessibilidade para usuários com deficiência",
            "Integração entre sistemas legados",
            "Dashboard / observabilidade",
            "Chatbot / atendimento inteligente",
        ],
    },
    {
        "id": "tipo_app",
        "titulo": "2. Tipo de aplicação",
        "tipo": "radio",
        "opcoes": [
            "Web (browser)",
            "Mobile (Android/iOS)",
            "Desktop",
            "API / Microserviço",
            "CLI (linha de comando)",
            "Bot / Agente",
        ],
    },
    {
        "id": "ambiente",
        "titulo": "3. Ambiente de execução",
        "tipo": "radio",
        "opcoes": [
            "On-premise (local/servidor interno)",
            "Cloud (AWS/Azure/GCP)",
            "Híbrido (parte local, parte nuvem)",
            "Edge (dispositivo do cliente, ex.: ATM)",
        ],
    },
    {
        "id": "plataforma",
        "titulo": "4. Plataforma alvo",
        "tipo": "checkbox",
        "opcoes": [
            "Browser (Chrome/Edge/Firefox)",
            "Android",
            "iOS",
            "Windows Desktop",
            "Linux Desktop",
            "Terminal/SSH",
        ],
    },
    {
        "id": "linguagem",
        "titulo": "5. Linguagem / stack",
        "tipo": "radio",
        "opcoes": [
            "Python",
            "Java",
            "C# / .NET",
            "JavaScript / Node.js",
            "Go",
            "Sem preferência (IA decide)",
        ],
    },
    {
        "id": "persistencia",
        "titulo": "6. Persistência de dados",
        "tipo": "radio",
        "opcoes": [
            "JSON (arquivo simples)",
            "SQLite (embutido)",
            "PostgreSQL / MySQL",
            "MongoDB (NoSQL)",
            "OpenSearch / Elasticsearch",
            "Sem persistência",
        ],
    },
    {
        "id": "ia",
        "titulo": "7. Integração com IA",
        "tipo": "radio",
        "opcoes": [
            "Sim — LLM local (Ollama/Qwen/Phi/Llama)",
            "Sim — API cloud (OpenAI/Azure/Groq)",
            "Sim — ML clássico (scikit-learn/TensorFlow)",
            "Não",
        ],
    },
    {
        "id": "publico",
        "titulo": "8. Público-alvo",
        "tipo": "checkbox",
        "opcoes": [
            "Interno (colaboradores)",
            "Externo (clientes finais)",
            "Executivo / gestão",
            "Técnico / desenvolvedores",
            "Usuários com baixo letramento digital",
        ],
    },
    {
        "id": "seguranca",
        "titulo": "9. Segurança / compliance",
        "tipo": "checkbox",
        "opcoes": [
            "Autenticação (login/senha)",
            "MFA (2 fatores)",
            "Criptografia em trânsito (HTTPS)",
            "Criptografia em repouso",
            "Conformidade LGPD",
            "Auditoria / logs",
            "Nenhum requisito específico",
        ],
    },
    {
        "id": "ui",
        "titulo": "10. Nível de UI / UX",
        "tipo": "radio",
        "opcoes": [
            "Simples e funcional (MVP)",
            "Profissional / corporativo",
            "Acessível (NBR / WCAG)",
            "Executivo / dashboard visual",
        ],
    },
    {
        "id": "front",
        "titulo": "11. Frontend gráfico",
        "tipo": "radio",
        "opcoes": [
            "html",
            "tkinter",
            "kivy",
            "html integrado ao main",
        ],
    },
]

TEMPLATE_PROMPT = """Você é um engenheiro de software sênior. Preciso que você projete e
implemente uma aplicação seguindo RIGOROSAMENTE os requisitos abaixo.

═══════════════════════════════════════════════════════════════
📋 REQUISITOS DA APLICAÇÃO
═══════════════════════════════════════════════════════════════

🎯 PROBLEMA / MELHORIA PROPOSTA:
{problema}

🖥️ TIPO DE APLICAÇÃO:
{tipo_app}

☁️ AMBIENTE DE EXECUÇÃO:
{ambiente}

📱 PLATAFORMA ALVO:
{plataforma}

💻 LINGUAGEM / STACK:
{linguagem}

🗄️ PERSISTÊNCIA DE DADOS:
{persistencia}

🤖 INTEGRAÇÃO COM IA:
{ia}

👥 PÚBLICO-ALVO:
{publico}

🔒 SEGURANÇA / COMPLIANCE:
{seguranca}

🎨 NÍVEL DE UI / UX:
{ui}

🎨 FRONTEND GRÁFICO:
{front}

📝 CONTEXTO ADICIONAL:
{extra}

═══════════════════════════════════════════════════════════════
✅ ENTREGÁVEIS ESPERADOS
═══════════════════════════════════════════════════════════════
1. Código-fonte completo, comentado didaticamente.
2. Verificação e instalação automática de dependências (quando houver rede).
3. Instruções claras de execução (README).
4. Exemplos de uso e testes.
5. Arquitetura explicada (diagrama textual ou mermaid).
6. Boas práticas de segurança aplicadas.
7. Interface visual coerente com o público-alvo indicado.

Gere o código PRONTO para execução, em um único arquivo quando possível."""


# ---------------------------------------------------------------------
# BLOCO 4 — Backend: geração do prompt + servidor HTTP local
# ---------------------------------------------------------------------
def montar_prompt(respostas: dict) -> str:
    """Recebe o dicionário de respostas do frontend e devolve o prompt final.

    Regras:
      - Pergunta sem resposta  → "(não especificado)"
      - Campo livre vazio      → "(nenhuma)"
      - Checkbox com N itens   → itens em linhas iniciadas por "- "
    """
    valores = {}
    for p in PERGUNTAS:
        bruto = respostas.get(p["id"])
        if p["tipo"] == "checkbox":
            itens = [i.strip() for i in (bruto or []) if str(i).strip()]
            valores[p["id"]] = "\n".join(f"- {i}" for i in itens) if itens else "(não especificado)"
        else:
            valores[p["id"]] = (bruto or "").strip() or "(não especificado)"

    extra = (respostas.get("extra") or "").strip()
    valores["extra"] = extra if extra else "(nenhuma)"
    return TEMPLATE_PROMPT.format(**valores)


class ManipuladorHTTP(BaseHTTPRequestHandler):
    """Rotas do mini-servidor local (somente 127.0.0.1)."""

    # ---- utilitários -------------------------------------------------
    def _responder(self, corpo: bytes, tipo: str = "application/json", status: int = 200):
        """Envia uma resposta HTTP completa com cabeçalhos padrão."""
        self.send_response(status)
        self.send_header("Content-Type", f"{tipo}; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *args):
        """Silencia o log padrão no console (útil no modo --noconsole)."""

    # ---- rotas GET ---------------------------------------------------
    def do_GET(self):
        """GET / → entrega a página HTML do formulário."""
        if self.path in ("/", "/index.html"):
            self._responder(PAGINA_HTML.encode("utf-8"), "text/html")
        else:
            self._responder(b'{"erro":"rota inexistente"}', status=404)

    # ---- rotas POST --------------------------------------------------
    def do_POST(self):
        """POST /api/gerar → gera o prompt · POST /api/sair → encerra o app."""
        tamanho = int(self.headers.get("Content-Length", 0))
        dados = self.rfile.read(tamanho) if tamanho else b"{}"

        if self.path == "/api/gerar":
            try:
                respostas = json.loads(dados.decode("utf-8"))
                prompt = montar_prompt(respostas)
                corpo = json.dumps({"prompt": prompt}, ensure_ascii=False).encode("utf-8")
                self._responder(corpo)
            except Exception as erro:
                corpo = json.dumps({"erro": str(erro)}, ensure_ascii=False).encode("utf-8")
                self._responder(corpo, status=400)

        elif self.path == "/api/sair":
            self._responder(b'{"ok":true}')
            # shutdown() precisa rodar em outra thread para não travar o handler
            threading.Thread(target=self.server.shutdown, daemon=True).start()

        else:
            self._responder(b'{"erro":"rota inexistente"}', status=404)


def porta_livre() -> int:
    """Pede ao sistema operacional uma porta TCP livre em 127.0.0.1."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


# ---------------------------------------------------------------------
# BLOCO 5 — Frontend HTML embutido (paleta CAIXA) 
# ---------------------------------------------------------------------
# Observação: as perguntas são injetadas via JSON gerado pelo Python,
# garantindo uma única fonte de verdade (a constante PERGUNTAS acima).
PAGINA_HTML = r"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>🎯 Gerador de Prompt para IA</title>
<style>
  :root{
    --azul-caixa:#0a3d62;   /* fundo institucional      */
    --cinza-claro:#f5f6fa;  /* área de perguntas        */
    --laranja:#f79f1f;      /* botão gerar              */
    --laranja-hover:#e67e22;
    --verde:#27ae60;        /* botão copiar             */
    --verde-hover:#2ecc71;
    --azul-botao:#2980b9;   /* botão salvar             */
    --cinza-botao:#7f8c8d;  /* botão limpar / fechar    */
    --texto-titulo:#0a3d62;
    --texto-opcao:#2c3e50;
    --dark-bg:#1e272e;      /* painel do prompt gerado  */
    --dark-fg:#f5f6fa;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  body{
    font-family:"Segoe UI",system-ui,sans-serif;
    background:var(--cinza-claro);
    color:var(--texto-opcao);
    min-height:100vh;
    display:flex;flex-direction:column;
  }
  /* ---------- cabeçalho ---------- */
  header{
    background:var(--azul-caixa);
    color:#fff;
    padding:22px 28px;
    position:sticky;top:0;z-index:10;
    box-shadow:0 2px 8px rgba(0,0,0,.25);
  }
  header h1{font-size:20px;font-weight:700;letter-spacing:.3px}
  header p{font-size:12px;opacity:.85;margin-top:4px}
  /* ---------- área rolável de cards ---------- */
  main{flex:1;max-width:960px;width:100%;margin:0 auto;padding:24px 20px 140px}
  .card{
    background:#fff;
    border:1px solid #d8dde3;
    border-radius:6px;
    padding:15px 18px;
    margin-bottom:16px;
  }
  .card h2{
    font-size:13px;font-weight:700;color:var(--texto-titulo);
    margin-bottom:10px;text-transform:none;
  }
  .opcoes{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:4px}
  label.opcao{
    display:flex;align-items:center;gap:8px;
    font-size:12.5px;color:var(--texto-opcao);
    padding:5px 8px;border-radius:4px;cursor:pointer;
  }
  label.opcao:hover{background:#ecf0f1}
  input[type=radio],input[type=checkbox]{accent-color:var(--azul-caixa);width:15px;height:15px}
  textarea{
    width:100%;min-height:110px;resize:vertical;
    font-family:Consolas,Menlo,monospace;font-size:12.5px;
    border:1px solid #c9d1d9;border-radius:4px;padding:10px;
    color:var(--texto-opcao);background:#fdfdfd;
  }
  textarea:focus{outline:2px solid var(--azul-caixa);outline-offset:1px}
  /* ---------- rodapé fixo com botões ---------- */
  footer{
    position:fixed;bottom:0;left:0;right:0;
    background:var(--azul-caixa);
    padding:14px 20px;
    display:flex;gap:10px;flex-wrap:wrap;justify-content:center;
    box-shadow:0 -2px 8px rgba(0,0,0,.25);
  }
  button{
    border:0;border-radius:5px;cursor:pointer;
    font:600 13px "Segoe UI",sans-serif;color:#fff;
    padding:11px 20px;transition:background .15s;
  }
  .btn-gerar{background:var(--laranja)}      .btn-gerar:hover{background:var(--laranja-hover)}
  .btn-limpar{background:var(--cinza-botao)} .btn-limpar:hover{background:#95a5a6}
  .btn-copiar{background:var(--verde)}       .btn-copiar:hover{background:var(--verde-hover)}
  .btn-salvar{background:var(--azul-botao)}  .btn-salvar:hover{background:#3498db}
  .btn-sair{background:transparent;border:1px solid rgba(255,255,255,.4)}
  .btn-sair:hover{background:rgba(255,255,255,.12)}
  /* ---------- modal do prompt gerado (tema dark) ---------- */
  dialog{
    border:0;border-radius:8px;padding:0;
    width:min(900px,94vw);
    background:var(--azul-caixa);
    box-shadow:0 12px 40px rgba(0,0,0,.5);
  }
  dialog::backdrop{background:rgba(10,20,30,.65)}
  .modal-topo{color:#fff;font:700 15px "Segoe UI";padding:16px 20px}
  .modal-corpo{padding:0 20px}
  pre#saida{
    background:var(--dark-bg);color:var(--dark-fg);
    font:12.5px/1.55 Consolas,Menlo,monospace;
    padding:16px;border-radius:6px;
    height:min(420px,58vh);overflow:auto;
    white-space:pre-wrap;word-break:break-word;
  }
  .modal-botoes{display:flex;gap:10px;justify-content:flex-end;padding:16px 20px}
  /* ---------- aviso flutuante (toast) ---------- */
  #toast{
    position:fixed;bottom:90px;left:50%;transform:translateX(-50%);
    background:#2c3e50;color:#fff;font-size:12.5px;
    padding:10px 18px;border-radius:20px;opacity:0;
    pointer-events:none;transition:opacity .25s;z-index:99;
  }
  #toast.show{opacity:1}
</style>
</head>
<body>

<header>
  <h1>🎯 Gerador de Prompt para IA</h1>
  <p>Responda as 11 perguntas para gerar um prompt otimizado (100% offline · rede CAIXA)</p>
</header>

<main id="formulario"><!-- cards renderizados via JS --></main>

<footer>
  <button class="btn-gerar"  onclick="gerar()">✨ Gerar Prompt</button>
  <button class="btn-limpar" onclick="limpar()">🔄 Limpar</button>
  <button class="btn-copiar" onclick="copiar(ultimoPrompt)">📋 Copiar Prompt</button>
  <button class="btn-salvar" onclick="salvar()">💾 Salvar em .txt</button>
  <button class="btn-sair"   onclick="sair()">⏻ Encerrar</button>
</footer>

<dialog id="modal">
  <div class="modal-topo">✨ Seu prompt otimizado está pronto!</div>
  <div class="modal-corpo"><pre id="saida"></pre></div>
  <div class="modal-botoes">
    <button class="btn-copiar" onclick="copiar(ultimoPrompt)">📋 Copiar</button>
    <button class="btn-salvar" onclick="salvar()">💾 Salvar</button>
    <button class="btn-limpar" onclick="document.getElementById('modal').close()">✖ Fechar</button>
  </div>
</dialog>

<div id="toast"></div>

<script>
/* Perguntas injetadas pelo backend Python (única fonte de verdade) */
const PERGUNTAS = __PERGUNTAS_JSON__;
let ultimoPrompt = "";

/* ---------- renderização dos cards ---------- */
function render(){
  const raiz = document.getElementById("formulario");
  let html = "";
  for(const p of PERGUNTAS){
    html += `<section class="card"><h2>${p.titulo}</h2><div class="opcoes">`;
    for(const op of p.opcoes){
      const tipo = p.tipo === "radio" ? "radio" : "checkbox";
      html += `<label class="opcao"><input type="${tipo}" name="${p.id}" value="${op}">${op}</label>`;
    }
    html += `</div></section>`;
  }
  html += `<section class="card">
    <h2>📝 12. Informações específicas / contexto adicional
        (regras de negócio, restrições, exemplos, etc.)</h2>
    <textarea id="extra" placeholder="Descreva aqui detalhes que a IA precisa saber…"></textarea>
  </section>`;
  raiz.innerHTML = html;
}

/* ---------- coleta das respostas ---------- */
function coletar(){
  const r = {};
  for(const p of PERGUNTAS){
    const marcados = [...document.querySelectorAll(`input[name="${p.id}"]:checked`)]
                      .map(el => el.value);
    r[p.id] = (p.tipo === "checkbox") ? marcados : (marcados[0] || "");
  }
  r.extra = document.getElementById("extra").value;
  return r;
}

/* ---------- ações principais ---------- */
async function gerar(){
  const resp = await fetch("/api/gerar", {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body:JSON.stringify(coletar())
  });
  const dados = await resp.json();
  if(dados.erro){ toast("❌ " + dados.erro); return; }
  ultimoPrompt = dados.prompt;
  document.getElementById("saida").textContent = ultimoPrompt;
  document.getElementById("modal").showModal();
}

async function copiar(texto){
  if(!texto){ toast("⚠️ Gere o prompt primeiro."); return; }
  try{
    await navigator.clipboard.writeText(texto);          // via localhost = contexto seguro
  }catch(e){
    const ta = document.createElement("textarea");       // fallback p/ navegadores antigos
    ta.value = texto; document.body.appendChild(ta);
    ta.select(); document.execCommand("copy"); ta.remove();
  }
  toast("📋 Prompt copiado para a área de transferência!");
}

function salvar(){
  if(!ultimoPrompt){ toast("⚠️ Gere o prompt primeiro."); return; }
  const agora = new Date();
  const ts = agora.getFullYear().toString()
    + String(agora.getMonth()+1).padStart(2,"0")
    + String(agora.getDate()).padStart(2,"0") + "_"
    + String(agora.getHours()).padStart(2,"0")
    + String(agora.getMinutes()).padStart(2,"0")
    + String(agora.getSeconds()).padStart(2,"0");
  const blob = new Blob([ultimoPrompt], {type:"text/plain;charset=utf-8"});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = `prompt_ia_${ts}.txt`;
  a.click();
  URL.revokeObjectURL(a.href);
  toast("💾 Arquivo .txt gerado (pasta Downloads).");
}

function limpar(){
  document.querySelectorAll("input:checked").forEach(el => el.checked = false);
  document.getElementById("extra").value = "";
  ultimoPrompt = "";
  toast("🔄 Formulário limpo.");
}

async function sair(){
  if(!confirm("Encerrar o Gerador de Prompt?")) return;
  try{ await fetch("/api/sair", {method:"POST"}); }catch(e){}
  document.body.innerHTML =
    '<div style="display:grid;place-items:center;height:100vh;font:600 15px Segoe UI;color:#0a3d62">'
    + '✅ Aplicação encerrada. Pode fechar esta aba.</div>';
}

/* ---------- toast ---------- */
let toastTimer;
function toast(msg){
  const t = document.getElementById("toast");
  t.textContent = msg; t.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(()=> t.classList.remove("show"), 2600);
}

render();
</script>
</body>
</html>"""

# Injeta a lista de perguntas (Python → JS) mantendo fonte única de verdade
PAGINA_HTML = PAGINA_HTML.replace(
    "__PERGUNTAS_JSON__", json.dumps(PERGUNTAS, ensure_ascii=False)
)


# ---------------------------------------------------------------------
# BLOCO 6 — Execução (if __name__ == "__main__")
# ---------------------------------------------------------------------
def principal():
    """Sobe o servidor local, abre o navegador e aguarda até o encerramento."""
    porta = porta_livre()
    endereco = f"http://127.0.0.1:{porta}"

    servidor = ThreadingHTTPServer(("127.0.0.1", porta), ManipuladorHTTP)

    print("=" * 60)
    print("🎯 Gerador de Prompt para IA — v2.0 (Python + HTML)")
    print(f"🌐 Interface disponível em: {endereco}")
    print("⏻  Para encerrar: botão 'Encerrar' na página ou Ctrl+C aqui.")
    print("=" * 60)

    # Abre o navegador padrão meio segundo após o servidor subir
    threading.Timer(0.5, lambda: webbrowser.open(endereco)).start()

    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        servidor.server_close()
        print("✅ Servidor encerrado. Até logo!")


if __name__ == "__main__":
    principal()
