# Handoff — iago-site — 2026-12-05 — Diagnóstico v3 (o MAPA)

Continuação do handoff de 2026-12-04 (recursos + 3 guias Muse). Agora: o **diagnóstico v3**, no ar.

## Estado
- Branch: `main`, sincronizada, limpa. Último deploy: `82ef6d3`.
- Tudo abaixo está **NO AR** em `iagobald.com.br`.
- Branch de trabalho `feat/diagnostico-v3-mapa` já mergeada (merge --no-ff).

## O que subiu (diagnóstico v3)
Arquivo único: `diagnostico/index.html` (SPA vanilla, dark, Supabase iago-bald). Evolução da v2 (reaproveitou SPA/estados/progresso/captura/radar).

- **24 perguntas**, 6 categorias × 4: Financeiro, Dados, Processos, Conteúdo, Gestão, IA e automação. Texto exato da spec v3. Valor = índice (A=0, B=1, C=2, D=3).
- **Abertura:** gancho "Qual é o nível de IA da sua empresa?" + as 6 categorias numeradas + selos "24 perguntas · cerca de 5 minutos · resultado na hora". Cada pergunta: "Pergunta X de 24 · Categoria" + barra.
- **Cálculo:** nota por categoria = média das 4 (0–3) × 5/3 → escala 0–5, 1 casa. **Auditado** (6 cenários, inclui empate e extremos).
- **Prioridade:** menor nota entre as 5 primeiras; **IA e automação (índice 5) fica FORA** da prioridade (é transversal, molda só as ferramentas). Empate → primeira na ordem. Auditado.
- **Nível de IA exibido:** derivado da nota de IA e automação (cortes <1,5 / <2,75 / <3,75), textos do `NIVEIS` da v2.
- **Página de resultado (o mapa):** nível + radar 6 eixos (0–5, laranja) + 6 notas + prioridade COMPLETA (dor/como funciona/o que a IA tira/sinal/primeiro passo, conteúdo verbatim; Processos mostra Agenda + Respostas) + resumo das outras 5 + dicas + ferramentas (só lista aprovada) + passo a passo (6) + botão PDF + "Falar comigo" (/papo) + "o mapa não é guia de ferramenta".
- **PDF:** botão "Exportar meu mapa em PDF". html2canvas + jsPDF carregados **sob demanda** (CDN). Documento A4 navy #0C0E23 (sem borda branca: pinta a página antes do `addImage`), logo oficial, radar + todo o conteúdo + rodapé "iagobald.com.br/papo · @iagobald.ai". Paginação apara o canvas + encolhe p/ não gerar página final vazia. **Validado headless (CDP): 3 páginas.**
- **Lead:** `salvar()` insere em `leads_formulario` (tipo `diagnostico`, `pontuacao`, `respostas{versao:'v3', categorias(0–5), prioridade, nivel, respostas_idx}`). Mesma estrutura da v2 (coluna shape inalterada). Trigger `leads_formulario_to_funil` cria card no CRM. **Quem completa = lead no cockpit.**
- **Porta de entrada no `/recursos`:** banner "Comece por aqui" (classe `.diagbanner`) logo após o hero + categoria "Gestão" (método, não ferramenta) com o diagnóstico como 1º item. Abas por ferramenta intactas.
- **0 travessão.**

### Decisões / notas técnicas
- CANCELADO: a página `/recursos/mapa-5-sistemas/` — o mapa vive DENTRO do resultado do diagnóstico.
- Ferramentas no resultado: só da lista aprovada (Claude, Lovable, ChatGPT, Gemini, Muse, ManyChat, Google Agenda/Planilhas/Docs/Drive). Nunca inventar.
- Travessões do conteúdo da spec trocados por vírgula/dois-pontos (regra do site).
- Verificação headless via CDP (node 24 tem WebSocket nativo): hooks temporários `window.__gen`/`window.__t`, sempre revertidos. Útil pra re-testar cálculo/PDF sem clicar.

## 🔴 PENDÊNCIAS (abertas, dependem do Iago) — ver também CLAUDE.md § Pendências
1. **Copy desatualizada AO VIVO:** home (`index.html` ~545 e ~629) e `/links` (`links.html` ~197) dizem **"12 perguntas · 2 min"** → agora ERRADO (é 24 · ~5 min). Corrigir o selo em todo lugar que descreve o diagnóstico. **É o único que é info incorreta no ar — prioridade.**
2. **Onde mais destacar o diagnóstico (ponto 3 da P5, proposta não aplicada):** recomendado home (banner, hoje linha fina) + topo do `/links`; nav opcional. Iago escolhe.
3. **Doutrina:** "Hierarquia de ofertas" no CLAUDE.md dizia "diagnóstico = linha fina" — já flaguei como EM REVISÃO; atualizar de vez quando o ponto 2 for decidido.
4. Opcional (não é bug): a TELA de resultado não tem link do Instagram no rodapé (só o PDF tem). Spec pedia só "Falar comigo". Adicionar se quiser consistência com as outras páginas.

## PRÓXIMA MISSÃO (outro repo)
Iago vai passar missão no **cockpit (bald-ops)** sobre **motor de edição de Reels**. Isso é outro projeto/stack (`40-produtos/cockpit`, React+Supabase) — NÃO é aqui no iago-site. Contexto do motor de vídeo: memória `motor-video-legenda` e `motor-legenda-edicao-video` (comprar API tipo Groq Whisper/ZapCap, não rebuildar; CF Pages não renderiza vídeo).
