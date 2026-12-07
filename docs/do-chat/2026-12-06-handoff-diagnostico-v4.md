# Handoff — iago-site — 2026-12-06 — Diagnóstico v4 (entregável de consultoria)

Continuação do v3 (2026-12-05). Agora: as **8 melhorias** da pesquisa das grandes consultorias
(McKinsey/BCG/Deloitte/Microsoft/PwC) + **reskin claro** (cara de entregável, não de formulário).

## Estado — MERGEADO E NO AR (2026-12-07)
- **Mergeado na `main` (`d151af5`, merge --no-ff) e pushado. NO AR em iagobald.com.br/diagnostico/.** Deploy CF Pages ok.
- Branch `feat/diagnostico-v4-consultoria` pode ser apagada (já integrada).
- Arquivo único: `diagnostico/index.html` (SPA vanilla). Cálculo e captura de lead **INALTERADOS**.
- Migration aplicada no Supabase iago-bald: função `diagnostico_benchmark()` (arquivo `docs/sql/001-diagnostico-benchmark-rpc.sql`). RPC responde com a chave anon em produção.
- **Verificado AO VIVO** (CDP na URL de produção): fluxo 24 perguntas → captura → resultado, 0 erro de console, todas as seções renderizando. Também testado: desktop + mobile 390px, caminho "alvo" (n<10) e caminho "pares" (simulado n=47), PDF **8 páginas / ~870 KB** nos dois.
- Selo corrigido (`3a9db4b`): home e /links diziam "12 perguntas · 2 min", agora "24 perguntas · cerca de 5 min".
- PDFs de teste em `~/Downloads/mapa-de-ia-TESTE-v4.pdf` e `...-com-pares.pdf` (dados fictícios; 8 páginas revisadas uma a uma).

## As 8 melhorias (todas no web + PDF)
1. **Benchmark honesto** por categoria e geral (você × média × líderes, formato McKinsey). Vem da RPC `diagnostico_benchmark()` (só agregados, sem PII; SECURITY DEFINER porque o anon não tem SELECT). **Base real hoje = 2 diagnósticos** → mostra "você × alvo (5,0)" e DECLARA o n. A média/líderes entram sozinhos quando a base chegar a **10**. Nunca inventa número.
2. **Resumo "Em um minuto"** (5 bullets): nível+nota, mais forte, mais fraca (prioridade), primeiro movimento, o que falta pro próximo nível. Página própria no PDF (2ª, depois da capa).
3. **4 níveis de IA descritos** (nome, faixa 0–5, o que a empresa faz, como subir) + **escada** mostrando onde o dono está e quantos pontos/práticas faltam + duas colunas "estado hoje / oportunidade" (modelo Microsoft Learn).
4. **Roteiro de 90 dias** (0–30 / 30–90 / 90+), 3 ações ligadas à prioridade, cada uma com responsável, tempo estimado, a nota que move, e **custo da inação em HORAS/semana** (nunca em R$).
5. **Quick wins** (3, baixo esforço × alto impacto, ganho em horas). Tiers PwC (Crítico/Alto/Quick win) nas 3 ações do roteiro.
6. **Deep-dive só da prioridade**: as 4 perguntas da categoria, a resposta do dono × a resposta do próximo nível, + "próximo passo". As outras 5 categorias ganham só 1 linha de próximo passo.
7. **Radar corrigido**: travado em 5,0, preenchimento semitransparente navy, anel externo (alvo 5,0) tracejado, média sobreposta em laranja tracejado (quando houver base), eixos na ordem lógica + **barras horizontais** com os valores exatos logo abaixo + tooltip no web.
8. **Fechamento com 1 ação + contato nomeado + reavaliação**: "Esta semana…", "Agende 30 min em /papo", "Refaça em 90 dias (data calculada)". **Refazer virou botão visível** (não rodapé).

## Visual
Tema claro: fundo bege `#F5F5F5`, texto navy `#0C0E23`, laranja `#FF6701` só como sinal (nota herói, prioridade, CTA, barra "você"). Sora/Lato/Space Mono. Logo escuro `/assets/logo-bald.svg`. Sem emoji, sem exclamação, sem hashtag, sem travessão visível (os 4 `—` do arquivo são comentários de código). É a ÚNICA página clara do site hoje (as outras são dark) — intencional, pra ter cara de documento.

## Regras duras respeitadas
- Cálculo intacto (A=0..D=3, média×5/3, prioridade = menor das 5, IA transversal fora, nível por corte 1,5/2,75/3,75).
- Lead: `leads_formulario` tipo `diagnostico`, mesma estrutura (só `versao` virou `v4`). Trigger `leads_formulario_to_funil` e alerta Resend intactos.
- Correções do PDF v3 mantidas (paginação por seção/unidade indivisível, desempate explicado, dicas sem cartão vazio).
- PDF 4–8 páginas: ficou em 8.
- Sem ROI/R$ em lugar nenhum (substituto = horas/semana).

## Pendências / aberto
1. Quando a base passar de **10 diagnósticos completos**, o benchmark vira sozinho "você × média × líderes" (corte em 10 no código, sem mexer em nada). Hoje mostra "você × alvo" e declara o n real.
2. **Não testado em iPhone/Safari físico** — só Chrome headless a 390px. Risco baixo, mas vale um olhar no celular.
3. Atualizar a seção "Diagnóstico v3" do `CLAUDE.md` pra v4 + resolver a doutrina "diagnóstico = linha fina" (hoje marcada "em revisão"; virou porta de entrada de verdade).
4. Rotina de fim de sessão NÃO feita: atualizar linha do tempo/atividades no cockpit (bald-ops) com este marco. (memória `rotina-timeline-cockpit-projetos`)
