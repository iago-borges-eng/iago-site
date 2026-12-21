# iago-site — Portfólio + Linktree + Tutoriais (Iago Bald)

@~/Code/00-marca/CLAUDE.md

Site estático publicado no **Cloudflare Pages** em **iagobald.com.br** (repo GitHub: `iago-borges-eng/iago-site`). Marca, tom e restrições vêm do import acima.

## 🎨 Repaginação premium light (14/12) — LER
Site repaginado pra ficar **premium (pegada Apple), claro, sem cara de IA** e **irmão do bald-site**. Spec: `docs/2026-12-14-premium-light-redesign.md`.
- **CLARO é o default** em TODO o site (home tinha dark bespoke sem light → agora tem modo light default + toggle dark via `localStorage['tema']`). As sub-páginas já eram light.
- **Fontes same-origin** no site INTEIRO: `@font-face` (`/assets/fonts/`) na home inline, no `assets/site.css` e no `recursos/style.css`; **zero CDN Google Fonts** em qualquer rota (fim do FOUT).
- **Anti-slop:** removidos TODOS os eyebrows/kickers (home numerados + sub-páginas "— CONSULTORIA" etc.); título lidera; `text-wrap:balance` nos títulos; zero travessão.
- **Home premium:** esteira infinita de logos de trajetória (`#trajTrack`, logos em `/assets/logos/`), slider de projetos com **auto-passa 2s**, nova seção de **depoimentos reais** (`#depoimentos`, Google + LinkedIn misturados, badge 5,0 Google), overlays das fotos fundem no claro, band com texto branco+laranja sobre foto escura, cards "acendem" no hover.
- Componentes espelham o **bald-site** (prioridade: estética do bald, que ficou mais premium). **Não duplicar** info (ex.: substituí a parede de credenciais pela esteira, não somei).
- ⏳ Único resquício conhecido: o **diagnóstico** segue com eyebrow "DIAGNÓSTICO GRATUITO" (não mexido) e tema próprio (navy no resultado/PDF) — de propósito, é produto à parte.

## Deploy
`publica` = `git add -A` + commit + push. O Cloudflare Pages faz o deploy automático (~1 min) e atualiza tanto `iagobald.com.br` quanto `iago-site.pages.dev`.
IMPORTANTE: rodar git só aqui no Claude Code (nativo). Não deixar outra ferramenta rodar git nesta pasta pela "ponte" do desktop — cria `.git/index.lock` que a ponte não consegue apagar e trava o commit.

## Estrutura
- `index.html`            → iagobald.com.br            (portfólio, one-page)
- `links.html`            → iagobald.com.br/links       (linktree)
- `recursos/`  (antes `tutoriais/`; `_redirects` tem o 301)
  - `index.html`          → /recursos                   (hub — lista os cards de tutorial)
  - `style.css`           design system compartilhado dos tutoriais (largura máx. 760px)
  - `site-linktree-do-zero/index.html`   Tutorial 1: "Site + Linktree com o Claude"
  - `sistema-no-lovable/index.html`      Tutorial 2: "Sistema no Lovable"
  - `assets/logos/*.svg`   logos de marcas (lovable = coração gradiente, supabase, replit, vercel, bolt, bubble, claude, cloudflare…)
  - `assets/shots/*.jpg`   screenshots otimizadas usadas nos tutoriais (PNGs originais grandes são ignorados pelo git)

## Design system
- **Fontes**: Sora (títulos), Lato (corpo), Space Mono (labels/código).
- **Cores**: laranja `#FF6701` (hover `#ff8a3d`), fundo `#08090f`, bege `#F4F4F6`, navy `#0C0E23`; nos tutoriais também verde `#3ddc97` (dica) e âmbar `#ffb547` (aviso).
- **Marca**: logo = 3 barrinhas laranja (equalizer) + "Iago Bald". Frase-chave: "Traduzir o complexo em simples."
- **Componentes de tutorial** (`style.css`): `.outcome`, `.step` (nº laranja + hover de cor), `.callout` note/tip/warn (com ícone `.cic`), `.promptbox` (modelo/exemplo), `.alts` (prós/contras com logos), `.gloss` (glossário), `.diagram` (fluxo de 3 caixas), `.shot` (figura de imagem com legenda; `.shot.ph` = placeholder), `.hic` (ícone monoline no título).

## Convenções ao editar tutoriais
- Novo tutorial: criar `tutoriais/<slug>/index.html` + adicionar card em `tutoriais/index.html`. Reusar `style.css` e as classes acima.
- Imagens: colocar em `tutoriais/assets/shots/`, **otimizadas** (~1600px, JPEG q88 — os prints originais vêm com ~4 MB). Referenciar por caminho relativo (`../assets/shots/x.jpg`).
- Prévia renderizada: tutorial multi-arquivo não abre estilizado sozinho (CSS/imagens relativos). Pra revisar num visualizador, gerar versão self-contained com CSS inline + imagens em base64.

## Captura de lead (peça crítica)
- A captura fica embutida em **consultoria**, **mentoria** e na página **/formulario** (a home tem duas portas: **/papo** e **/formulario** — ver seção Agendamento). Faz `POST` direto pra **`leads_formulario`** no Supabase do **iago-bald** (mesma base do CRM), com a **chave publishable** (anon) e honeypot anti-bot. `respostas.origem` varia (`formulario`/`landing-consultoria`/`landing-mentoria`); um gatilho (`leads_formulario_to_funil`) cria o card no funil (col-lead). A **Newsletter** usa outra tabela (`newsletter_assinantes`). *(Corrigido 2026-10-26; antes dizia `leads_site`, que está dormente.)*
- **Segurança:** RLS OK. O `anon` só tem policy de **INSERT** em `leads_formulario` (`with check true`); **não há SELECT** pro anon, então a chave pública no HTML NÃO lê a lista de leads. Não afrouxar.
- **`nome` é OPCIONAL (coluna nullable) — NÃO re-adicionar `NOT NULL` em `leads_formulario.nome`.** O campo "Como te chamo?" é opcional (só telefone+email são obrigatórios) e o trigger `leads_formulario_to_funil` é null-safe (cai pra telefone/'Lead'). *Bug corrigido 2026-11-10: `nome` tinha virado NOT NULL (regressão) e derrubava TODO envio com nome em branco, em todos os forms (consultoria/mentoria/formulario) — erro `23502` → "Ops, não consegui enviar". Fix: `ALTER COLUMN nome DROP NOT NULL`.*
- Limitação: se o POST falhar, o lead se perde (só `alert`). Melhoria futura: fallback (e-mail/Formspree) ou retry.

## Agendamento — /papo (duas portas) — feito 2026-11-19
Fluxo único de "falar comigo", com **duas portas de mesmo peso** espalhadas pelo site:
- **Agendar um papo** → **`/papo`** = página de marca minimalista (mobile-first: só hero curto + iframe). Embute o **agendador do Google Appointment** (1 compromisso, **1 hora**, nome/sobrenome/email/telefone obrigatórios, Google Meet + convite automático pros dois). O Google **é o formulário** — não construir form próprio aqui.
  - URL do agendador no iframe: `calendar.google.com/calendar/appointments/schedules/AcZssZ2...?gv=true` (trocar aqui se mudar a página do Google). `/agenda` e `/agendar` fazem 301 → `/papo`.
  - A página fica **limpa** (sem passo-a-passo, sem fallback dentro). Se mexer: `header` é `position:fixed` → `main` precisa `padding-top:~102px` senão some sob o menu.
- **Enviar uma mensagem** → **`/formulario`** = quem não quer marcar hora, deixa contato (cai no mesmo `leads_formulario`).
- Os **dois botões iguais** (ícone laranja, mesmo estilo) aparecem na **home** (hero). Cross-link em `/formulario` → `/papo`. *(No `/links` v3 de 20/12 o "Agendar um papo" virou um botão da lista e o "Enviar uma mensagem" saiu; ver seção /links.)*
- **WhatsApp saiu do fluxo** mas está **comentado (não deletado)** em `links.html`, `diagnostico/`, e nos 3 tutoriais de `recursos/` — reusar no futuro. Mantidos: suporte do curso, grupo da Comunidade, follow-up pós-form, webhook do `/pagar`.
- **CRM:** o agendamento do Google **não** preenche o CRM pelo iframe (cross-origin). O caminho é o **evento no Google Calendar** → bald-ops já lê via `calendar-feed`. Fase 2 (no bald-ops): virar card no CRM + foco no dashboard. Não feito ainda.

## Hierarquia de ofertas + CTAs (modelo intermediário — feito 2026-11-19)
Remodelado pra clareza/foco (audit interno 7.5 → ~9.3). **Regras canônicas, NÃO reverter sem motivo:**
- **Par primário = Consultoria + Mentoria 1:1**, MESMO peso (done-for-you vs done-with-you) — as 2 coisas que vendem. Home: 2 cards grandes laranja (`.ladder.pair`). *(O /links v3 tem ordem própria, aprovada pelo Iago em 20/12; ver seção /links.)*
- **Consultoria falada por RESULTADO, não por "sistema":** "resolvo a dor nº1 com a ferramenta certa (automação, IA, Claude configurado ou sistema sob medida)". Construção de sistema é UM entregável, não o rótulo (contexto Accelera 360 — memória `accelera-360-virada-modelo`).
- **Secundário (peso baixo):** Bald Lab (grátis), Workshops/palestras (pagos, "sob demanda", NÃO card grande — no /links é `.lk`), e o **Diagnóstico/quiz vira LINHA FINA**, nunca hero. Diagnóstico fica em **1–2 lugares só** (/links "comece por aqui" + linha no contato), NÃO em todo nav/página. **⚠️ EM REVISÃO (2026-12-05):** com o diagnóstico v3 (o MAPA), a decisão do Iago é deixá-lo VISÍVEL (já virou porta de entrada no /recursos). Esta regra de "linha fina" está sendo revertida — ver Pendências § Diagnóstico v3. Não aplicar "linha fina" sem checar.
- **2 portas de contato, mesmo peso:** "Agendar um papo" (`/papo`) + "Enviar uma mensagem" (`/formulario`) — juntas no hero e no contato da home e no topo do /links.
- **Sistema de CTA:** nav "Falar comigo" → **`/papo`** em TODAS as páginas (era patchwork: consultoria ia pro form, cursos/recursos/newsletter pro /formulario). Mentoria = **1:1** por ora (formato ainda não decidido).
- **Fora de escopo até o Accelera definir o nicho:** página de produto, repricing, landing por nicho. Não bater nisso antes da Fase 1 do Accelera.

## SEO (feito 2026-09-23)
- `robots.txt` + `sitemap.xml` na raiz; JSON-LD (Person + ProfessionalService) no `index.html`; `canonical` em index, consultoria, mentoria e tutoriais.
- Ao criar página nova: adicionar a URL no `sitemap.xml` e um `<link rel="canonical">` no head.

## /links (v3, no ar 20/12/2026) + cliques
Detalhe completo da sessão: `docs/2026-12-21-links-bio.md`. Métricas no cockpit: Marketing › Painel › aba "Site e links".
- Página clara (navy sobre bege), 1 link só na bio. Ordem aprovada pelo Iago: Raio-x (dominante, laranja com texto navy) · Bald Lab (WhatsApp oficial `B5DXQwLRgPA5oL4am5lWES?s=cl&p=i&iam=2`) · Agendar um papo · Mentoria e consultoria (→ Raio-x) · Guias · Newsletter · Quem é. Ícones IG/LinkedIn/site sob a promessa. Rodapé SEM CNPJ. Não citar "IA para Negócios na Prática", Hubla nem Vitrine.
- UTM por botão (`utm_source=instagram&utm_medium=bio&utm_campaign=links&utm_content=<botão>`); `?utm_source=` na URL do /links sobrescreve (ex.: WhatsApp).
- **Cliques:** sendBeacon → Pages Function `functions/api/clique.js` → tabela `site_cliques` (cockpit, só INSERT pro anon, sem dado pessoal; aceita só `pagina='/links'`). Consultas prontas: `docs/sql/2026-12-20-site-cliques.sql`. Testar local: `npx wrangler pages dev . --port 8789` (python http.server não roda Functions).
- **Raio-x grava a UTM no lead** (`leads_formulario.respostas.utm`), dá pra cruzar botão × lead.
- **Bio do Instagram aponta pro /links desde 21/12/2026** (trocada pelo Iago). Cliques de lá chegam com utm_source=instagram.
- **`/cartao` = QR Code do cartão de visitas impresso (21/12/2026). PERMANENTE, nunca apagar.** Hoje é um 302 no `_redirects` → `/links?utm_source=cartao&utm_medium=offline&utm_campaign=cartao_visitas`. Pra trocar o destino, edite só essa linha (302 de propósito: sem cache no celular). O QR nunca aponta direto pra home nem pro /links.

## Pendências
- **Analytics de página (depende do Iago):** só o /links mede cliques (acima). Visitas do site seguem sem medição; opção: Cloudflare Web Analytics (grátis, sem cookie).
- **Prova social:** sem depoimentos/logos/resultados; maior lacuna de conversão (depende de coletar material).
- Levar os ícones/transições novos (já no Tutorial 2 do Lovable) para o Tutorial 1 (site-linktree), pra ficarem iguais.
- Tutorial 2: faltam (opcionais) prints do botão **Publish** e do **sistema pronto** aparecendo.
- **Varredura FINA de travessões (—) no site inteiro.** Regra do Iago (caps, 2026-12-04): NUNCA travessão em nada público. Já limpos: `/recursos`, guia `primeira-semana-muse`, home, links, consultoria, mentoria, comunidade, newsletter, papo, diagnostico, sistema. **Falta (limpeza fina):** os 3 guias longos (`recursos/sistema-no-lovable` ~33, `recursos/site-linktree-do-zero` ~22, `recursos/sistema-no-claude` ~17), páginas legais (`privacidade*`, `termos`, `exclusao-de-dados`) e o conteúdo das **dicas no banco** (`recursos` no Supabase iago-bald). Método: trocar por vírgula/ponto/dois-pontos/"·" com critério (sem alterar sentido), `grep -n "—"` por arquivo ignorando comentários, e um re-grep global no fim. Comentários de código (CSS/JS/HTML) não renderizam, podem ficar.

### Diagnóstico v3 (o MAPA) — no ar 2026-12-05, 3 pendências abertas
Diagnóstico v3 publicado (`/diagnostico/`): 24 perguntas em 6 categorias, radar 0–5, prioridade (menor das 5, IA e automação fora), página de resultado = o mapa, PDF exportável (html2canvas+jsPDF). Já captura lead no `leads_formulario`.

**PDF do mapa reescrito (2026-12-06) — paginação por SEÇÃO.** Era uma captura única fatiada cegamente em A4 (cortava cartões no meio). Agora `buildUnits`→`buildPdfPages`→`gerarPDF`: cada bloco é uma UNIDADE indivisível, mede-se a altura (medidor fora da tela), empacota-se em páginas A4 com unidades inteiras, e **cada `.pdfpage` é UMA captura** html2canvas → impossível cortar cartão. Cabeçalho (logo + "Mapa de IA") e rodapé numerado ("n / N") repetidos por página. Constantes no topo do bloco PDF: `PDF_W/H/PADX/PADT/PADB` (página A4 em px) e `PDF_SCALE=1.5, PDF_JPEG=0.9` (nitidez × peso). Resultado-tipo: **4 páginas, ~740 KB** (JPEG; era ~920 KB PNG). Também nesta leva: Conteúdo mostra 2 frases no resumo (`dorN`, cat 3); dicas gerais viram linhas compactas (`.dica-mini`, sem cartão vazio); empate na menor nota é explicado (`empateHTML`, regra real = 1ª na ordem); radar maior no PDF (`radarSVG(nt,620)`); passo 2 = "Faça o primeiro passo". A **tela** do resultado ficou intacta, exceto os 2 ajustes de texto compartilhados (Conteúdo 2 frases + passo 2). Testado de ponta a ponta (Muse aprovou).
  - **Decisões (reabrir só se mudar o requisito):** (a) **4 páginas, não 2-3** — com "nunca cortar cartão" + conteúdo longo, 4 é o mínimo real; pra reduzir, encurtar texto (ex.: bloco da prioridade), não a paginação. (b) **Mantido imagem, não `window.print`** — tema navy imprime FUNDO BRANCO por padrão no print do navegador (precisa o usuário ligar "gráficos de fundo") e perde o nome do arquivo; por isso segue imagem (sem texto selecionável), só mais leve.
  - **Verificar/regerar o PDF sem baixar:** há como instrumentar via query de teste (ver git do commit `fix(diagnostico): PDF paginado por seção`); método usado nesta sessão = servir a pasta, Chrome headless renderiza as `.pdfpage` e/ou gera o data-URI do PDF p/ inspeção.

Pendências que ficaram (NÃO quebram nada, mas valem antes de divulgar forte):
1. 🔴 **Copy desatualizada AO VIVO:** home (`index.html` linhas ~545 e ~629) ainda diz **"12 perguntas · 2 min"** (o `/links` já foi corrigido em 20/12) → agora é informação ERRADA (é 24 · ~5 min). Corrigir o selo em todos os lugares que descrevem o diagnóstico.
2. **Ponto 3 da P5 (proposta, não aplicada):** deixar o diagnóstico mais visível. Recomendei home (virar banner como o do /recursos, hoje é linha fina) + topo do `/links` (✅ feito no /links v3, 20/12); nav opcional. Iago escolhe os lugares.
3. ⚠️ **Doutrina conflitante:** a seção "Hierarquia de ofertas" abaixo diz "diagnóstico = LINHA FINA, nunca hero" — a decisão de 2026-12 é o OPOSTO (deixar visível). Atualizar quando o ponto 2 for decidido.

## Preferência do Iago
Ser pensador crítico, não validador: apontar premissa errada antes de responder, propor caminho melhor sem ser pedido, discordar com argumento, sinalizar riscos e pontos cegos.
