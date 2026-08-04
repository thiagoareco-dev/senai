# Prompt para Google Stitch — Agente Conversacional FIESC

Copie o texto abaixo e cole no Google Stitch.

---

Crie o front-end de um **agente de atendimento conversacional da FIESC**, funcionando em **dois modos de interação — texto e voz** — dentro de uma única interface coesa, seguindo o padrão visual de template institucional abaixo.

## 1. Identidade visual (baseada no template FIESC)
- Fundo geral escuro (preto/verde-escuro esfumaçado, gradiente sutil, textura discreta tipo "fumaça" ao fundo).
- Card principal em **branco, cantos bem arredondados (raio grande)**, com sombra leve, ocupando a área central de conteúdo.
- Cor de destaque: **verde FIESC** (usado em títulos, ícones, bullets, botão de ação principal, estado ativo do microfone).
- Título em caixa alta, peso bold, verde, alinhado à esquerda no topo do card (ex.: "ATENDIMENTO FIESC").
- Tipografia sem serifa, limpa, alto contraste (texto preto/cinza-escuro sobre branco).
- Numeração de página/etapa discreta no canto inferior, estilo do template original.
- Manter bastante espaço em branco — layout arejado, nunca poluído.

## 2. Estrutura da tela (modo texto)
- Cabeçalho fixo: logo FIESC + nome do agente + indicador de status (online/digitando).
- Área de conversa em bolhas: mensagens do agente à esquerda (fundo cinza-claro), mensagens do usuário à direita (fundo verde-claro).
- Campo de digitação grande, com placeholder em linguagem simples ("Digite sua dúvida aqui...").
- Botão de enviar e botão de alternar para voz sempre visíveis, com ícones + rótulo em texto (nunca só ícone).
- Sugestões de resposta rápida em chips/botões abaixo da última mensagem do agente (reduz necessidade de digitar).
- Indicador visual e textual de "digitando..." antes de cada resposta.

## 3. Estrutura da tela (modo voz)
- Botão de microfone grande, centralizado, com estado visual claro: ocioso / ouvindo (animação de onda em verde) / processando / falando.
- Transcrição em tempo real da fala do usuário e da resposta do agente sempre exibida em texto (nunca só áudio), para acessibilidade.
- Botão "repetir áudio" e botão "parar" sempre visíveis durante a fala do agente.
- Alternância simples entre voz e texto sem perder o histórico da conversa.

## 4. Acessibilidade (PcD visual e baixa visão)
- Contraste mínimo AA (preferencialmente AAA) em todos os textos e ícones.
- Todos os elementos interativos com `aria-label` descritivo e ordem de foco lógica (navegação por teclado e leitor de tela).
- Tamanho de fonte ajustável pelo usuário (botão A- / A+ visível no cabeçalho).
- Nunca comunicar informação só por cor (usar ícone + texto + cor).
- Área de toque mínima de 44x44px em todos os botões.
- Compatibilidade total com leitores de tela (NVDA, VoiceOver, TalkBack) — estrutura semântica correta (headings, landmarks, live regions para novas mensagens).
- Suporte a alto contraste / modo escuro alternativo.
- Ícone de acessibilidade (ex.: ativar VLibras/libras) visível e persistente.

## 5. UX Writing (linguagem simples e baixo letramento digital)
- Frases curtas, diretas, sem jargão técnico ou institucional.
- Um comando/pergunta por vez — nunca múltiplas instruções na mesma mensagem.
- Confirmações explícitas antes de ações importantes ("Você quer agendar uma visita técnica? Sim / Não").
- Mensagens de erro humanas e orientativas (nunca "erro 404" — usar "Não entendi, pode repetir de outro jeito?").
- Uso de exemplos concretos nas perguntas do agente (ex.: "Você quer falar sobre cursos, indústria ou eventos?").
- Saudação inicial explicando em 1–2 frases o que o agente pode fazer.
- Evitar siglas sem explicação (sempre expandir na primeira menção: "FIESC — Federação das Indústrias de Santa Catarina").
- Tom institucional, mas acolhedor e humano.

## 6. Componentes a gerar no Stitch
1. Tela de boas-vindas (com opção de escolher texto ou voz logo de início).
2. Tela de conversa em modo texto.
3. Tela de conversa em modo voz.
4. Estado de erro / não entendi.
5. Menu de acessibilidade (tamanho de fonte, contraste, ativar leitura em voz alta).

Gere as variações em **desktop e mobile**, mantendo consistência do padrão visual FIESC descrito acima.
