# Handoff — sessão premium light (14/12)

Sessão que deixou **bald-site e iago-site irmãos**: claro premium (Apple), sem cara de IA, fontes same-origin, prova social real. Tudo **no ar e verificado**.

## Estado final (ambos no ar, git limpo, zero branch solta)
| | bald-site (`bald.iagobald.com.br`) | iago-site (`iagobald.com.br`) |
|---|---|---|
| Claro default + toggle dark | ✅ | ✅ (home ganhou modo light que não existia) |
| Esteira infinita de logos | ✅ | ✅ (substituiu a parede de credenciais) |
| Depoimentos reais (Google+LinkedIn) | ✅ `#depoimentos` | ✅ `#depoimentos` |
| Carrossel/slider auto-passa (2s) | ✅ | ✅ (slider de projetos) |
| "Acende" no hover dos cards | ✅ | ✅ |
| Anti-slop (sem eyebrow/kicker) | ✅ | ✅ (home + 7 sub-páginas) |
| Fontes same-origin (zero CDN) | ✅ | ✅ (site INTEIRO: home + site.css + recursos/style.css + 7 inline) |
| Zero travessão | ✅ | ✅ |
| Analytics Cloudflare | ✅ ativo | (já tinha, "Automatic setup") |
| OG claro próprio | ✅ (dark como reserva) | — |

## Onde está o quê (iago-site)
- **Home** (`index.html`): bespoke + GSAP; `:root` claro + `[data-theme=dark]`; toggle via `localStorage['tema']`; esteira em `#trajTrack` (JS injeta logos de `/assets/logos/`); slider `#projetos` (`go(n)` + auto-passa 2s); depoimentos `#depoimentos`.
- **Fontes:** `/assets/fonts/` (copiadas do bald). `@font-face` em: home inline, `assets/site.css`, `recursos/style.css`, e nas 7 páginas inline (legais/links/diagnostico).
- **Spec completo:** `docs/2026-12-14-premium-light-redesign.md`.

## Pendências desta frente = ZERO bloqueante
- **Diagnóstico** (`/diagnostico`): intocado de propósito — eyebrow "DIAGNÓSTICO GRATUITO" + tema navy no resultado/PDF (produto à parte). Se um dia quiser alinhar ao anti-slop, é só avisar.
- Logos de **clientes reais** no bald (`#clientes` comentado) — Iago fornece quando tiver.

## Deploy
- Ambos: push na `main` → Cloudflare Pages auto. iago-site: comando `publica`. bald-site: idem.
