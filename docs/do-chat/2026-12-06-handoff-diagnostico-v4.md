# Handoff — iago-site — 2026-12-06 — Diagnóstico v4 (entregável de consultoria)

Continuação do v3 (2026-12-05). Agora: as **8 melhorias** da pesquisa das grandes consultorias
(McKinsey/BCG/Deloitte/Microsoft/PwC) + **reskin claro** (cara de entregável, não de formulário).

## Estado
- Branch: `feat/diagnostico-v4-consultoria` (criada da `main`). **NÃO mergeada, NÃO pushada** (aguarda OK do Iago).
- Arquivo único: `diagnostico/index.html` (SPA vanilla). Cálculo e captura de lead **INALTERADOS**.
- Migration aplicada no Supabase iago-bald: função `diagnostico_benchmark()` (arquivo `docs/sql/001-diagnostico-benchmark-rpc.sql`).
- Verificado headless (CDP, node 24 + Chrome): fluxo ponta a ponta, 0 erro de console, PDF **8 páginas / ~870 KB**.
- PDF de teste: `~/Downloads/mapa-de-ia-TESTE-v4.pdf` (gerado com dados fictícios; as 8 páginas foram revisadas uma a uma).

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

## Pendências / decisões pro Iago
1. **Revisar o PDF de teste** em `~/Downloads/mapa-de-ia-TESTE-v4.pdf` e aprovar o reskin claro antes do merge.
2. **Push/merge** só com teu OK (`git checkout main && git merge --no-ff feat/diagnostico-v4-consultoria` e `publica`).
3. **Copy "12 perguntas · 2 min"** ainda errada na home e /links (pendência que veio do v3, continua aberta).
4. Quando a base passar de 10 diagnósticos, o benchmark vira automaticamente "você × média × líderes" (sem mexer em código).
5. Atualizar a seção "Diagnóstico v3" do `CLAUDE.md` pra v4 depois do merge.
