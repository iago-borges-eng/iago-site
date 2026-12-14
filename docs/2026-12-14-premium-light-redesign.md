# iago-site — repaginação premium light (plano/spec)

**Data:** 2026-12-14 · **Status:** aguardando OK do Iago pra implementar · **Modo:** tudo de uma vez.
**Norte:** deixar o iago-site **premium premium**, **light como default**, coerente com o **bald-site** (que ficou mais premium → a estética do bald manda nos componentes compartilhados). **Anti-slop** (sem cara de IA). **Sem duplicar informação.**

## Estado atual (varredura 14/12)
- **Home (`index.html`)** = design **bespoke DARK hardcoded** (inline `:root{--bg:#08090f}`), **sem modo light, sem toggle**, com **GSAP** (ScrollTrigger/SplitText) revelando tudo no scroll, **fontes via CDN** (Google Fonts) e **kickers NUMERADOS** (`01 · Sistemas construídos`, `02 · Atuação`…) = tell duplo de IA.
- **Sub-páginas** (consultoria, mentoria, recursos, papo, links…) usam `assets/site.css` **compartilhado, já light-default + toggle dark**.
- ⇒ Incoerência hoje: home dark → sub-página light. "Light default" = **construir o light da home** + unificar.
- Home já tem: `#projetos` (grid das 7 telas reais), tira de `logos-inst` (BV/Elo/SENAI/DFKI/DNA), seções atuacao/ajuda/stack/sobre/contato.
- `iagobald.com.br` já tem **Cloudflare Web Analytics** ("Automatic setup" — visto no painel). Analytics da home: verificar, provavelmente já coberto.

## Princípios (do bald-site, confirmados)
- **Light premium:** off-white `#F7F7F9`, navy `#0C0E23` no texto, laranja `#FF6701` **só como acento** (palavra no título, botão, estrela). Dark continua no toggle.
- **Anti-slop:** sem eyebrow/kicker em toda seção (ainda menos numerado); título grande lidera; `text-wrap:balance` nos títulos, `pretty` no corpo; motion **contido** (não "aparece tudo no scroll").
- **Sem duplicar:** substituir os elementos parecidos que já existem pelos componentes premium do bald (não ter os dois).
- **Prova social real:** depoimentos (Google + LinkedIn, misturados, logo da fonte por card) + esteira de trajetória — reaproveitando os componentes do bald.

## Escopo (tudo de uma vez, em blocos)

### Bloco A — Home premium light (o grosso)
1. **Tema light na home:** criar o light como `:root` padrão + mover o dark atual pra `[data-theme="dark"]`; adicionar o **toggle** (igual bald/sub-páginas; default light, grava escolha).
2. **Retune de todas as seções** da home pro light (cards, bordas, a arte de linhas decorativas e a foto B&W foram feitas pro dark → ajustar pro light sem perder a pegada).
3. **Remover os kickers numerados** (`.kicker data-n`); título conduz. `text-wrap:balance`.
4. **Motion contido:** manter GSAP, mas revelar com elegância (sem opacity:0 em tudo até rolar); respeitar `prefers-reduced-motion`.
5. **`#projetos` 7 telas → CARROSSEL** premium do bald (auto-passa 2s, setas/dots, entrada 3D). Substitui o grid (não duplica).

### Bloco B — Prova social (sem duplicar)
6. **Esteira de trajetória** (BV, Elo, SENAI CIMATEC, dfki·ai, DNA) **substitui** a tira `logos-inst` atual (não ter as duas).
7. **Depoimentos reais** (Google + LinkedIn misturados, badge 5,0★ Google) — **novo** na home, componente do bald.

### Bloco C — Unificar + fontes + anti-slop nas páginas-chave
8. **Fontes same-origin** (`@font-face`, arquivos que já temos) no lugar do CDN Google Fonts — home + onde houver CDN.
9. **Alinhar tokens light** do `assets/site.css` compartilhado ao off-white/navy do bald (as sub-páginas herdam o premium).
10. **Passada anti-slop leve** em consultoria, mentoria, papo, `/links`, `recursos/index`: tirar eyebrow/tells, `text-wrap:balance`. (Sem reescrever os 25 guias nem o diagnóstico.)

### Fora de escopo (agora)
- Reescrever os 25 guias do `/recursos` (passada global só) e o **diagnóstico** (fica navy — é produto à parte, com PDF).
- Mudar copy/estratégia (só visual/premium/coerência).

## Riscos / cuidados
- Flip da home pro light = retunar muito estilo pensado pro dark (a arte de linha laranja + foto B&W precisam de tratamento no claro).
- Não quebrar: captura de lead (forms), iframe do `/papo`, guias do `/recursos`, GSAP.
- "Tudo de uma vez" = diff grande → verificar ao vivo (localhost) **seção por seção** antes de deploy; mostrar pro Iago; **nada no ar sem OK**.
- Deploy do iago-site = `publica` (git push → Cloudflare Pages). Trabalhar em **branch**.

## Entregável e verificação
- Branch `feat/premium-light`. Render ao vivo (localhost) da home + sub-páginas-chave, desktop + mobile (sem rolagem horizontal), grep de voz (travessão/vendas), lighthouse-olho (sem FOUT com fontes locais).
- Mostrar ao vivo → OK do Iago → merge + `publica` → verificar `iagobald.com.br` no ar.
