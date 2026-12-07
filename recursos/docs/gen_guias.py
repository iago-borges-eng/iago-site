#!/usr/bin/env python3
# Gera as 25 paginas de guia, o SQL do catalogo e o trecho do sitemap
# a partir do arquivo de revisao aprovado (fonte unica).
# Uso: python3 gen_guias.py
import re, os, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent   # .../recursos
MD = ROOT / "docs" / "biblioteca-guias-unificada.md"
SITE = "https://iagobald.com.br"

CANON_TOOLS = ["Muse", "Claude", "Lovable", "ChatGPT", "Gemini"]
CANON_PROF = ["Advogados", "Médicos e clínicas", "Engenheiros",
              "Empresários e donos de PME", "Contadores e financeiro",
              "Prestadores de serviço"]
CANON_FUNC = ["Marketing & Conteúdo", "Comercial & Atendimento",
              "Financeiro & Gestão", "Operações & Produtividade"]
FUNC_SHORT = {"Marketing & Conteúdo": "Marketing",
              "Comercial & Atendimento": "Comercial",
              "Financeiro & Gestão": "Financeiro",
              "Operações & Produtividade": "Operações"}
LOGO = {"Muse": "muse.png", "Claude": "claude-mark.svg", "Lovable": "lovable.svg",
        "ChatGPT": "chatgpt.svg", "Gemini": "gemini.svg"}

def taglist(raw):
    raw = raw.strip()
    if raw.lower() in ("todas", "[todas]"):
        return []
    return [t.strip() for t in raw.split(",") if t.strip()]

def validate(name, vals, canon):
    for v in vals:
        if v not in canon:
            raise SystemExit(f"ETIQUETA INVÁLIDA em {name}: {v!r} não está em {canon}")

def parse():
    text = MD.read_text(encoding="utf-8")
    part3 = text.split("# PARTE 3:", 1)[1]
    # corta no fim dos guias
    part3 = part3.split("## Fim dos 25 guias", 1)[0]
    blocks = re.split(r"\n## Guia \d+:", part3)
    # primeiro bloco e' o intro da parte 3
    guides = []
    for raw in blocks[1:]:
        lines = raw.split("\n")
        titulo = lines[0].strip()
        g = {"titulo": titulo, "prompts": []}
        # metadados
        def meta(key):
            m = re.search(r"- \*\*%s:?\*\* (.+)" % re.escape(key), raw)
            return m.group(1).strip() if m else None
        g["slug"] = re.search(r"- \*\*slug:\*\* `([^`]+)`", raw).group(1)
        et = re.search(r"- \*\*Etiquetas:\*\* (.+)", raw).group(1)
        parts = {p.split(":",1)[0].strip(): p.split(":",1)[1].strip()
                 for p in et.split(" · ")}
        g["ferramentas"] = taglist(parts.get("Ferramentas", ""))
        g["profissoes"] = taglist(parts.get("Profissões", ""))
        g["funcoes"] = taglist(parts.get("Funções", ""))
        validate(g["slug"]+" ferramentas", g["ferramentas"], CANON_TOOLS)
        validate(g["slug"]+" profissoes", g["profissoes"], CANON_PROF)
        validate(g["slug"]+" funcoes", g["funcoes"], CANON_FUNC)
        pil = meta("Pílulas")
        pm = dict(re.findall(r"(Nível|Tempo|Custo): ([^·]+)", pil))
        g["nivel"] = pm.get("Nível", "para começar").strip()
        g["tempo"] = pm.get("Tempo", "~15 min").strip()
        g["custo"] = pm.get("Custo", "R$ 0").strip()
        g["n_prompts"] = int(re.search(r"- \*\*n_prompts:\*\* (\d+)", raw).group(1))
        g["descricao"] = re.search(r"- \*\*descricao \(card\):\*\* (.+)", raw).group(1).strip()
        g["gancho"] = re.search(r"- \*\*gancho:\*\* (.+)", raw).group(1).strip()
        g["palavra_chave"] = re.search(r"- \*\*palavra_chave:\*\* (.+)", raw).group(1).strip()
        # abertura
        ab = re.search(r"### Abertura\n(.+?)\n### ", raw, re.S)
        g["abertura"] = ab.group(1).strip()
        # prompts
        for pm2 in re.finditer(r"### (Prompt \d+: .+?)\n(.*?)```\n(.*?)\n```", raw, re.S):
            head = pm2.group(1).strip()
            intro = pm2.group(2).strip()
            code = pm2.group(3)
            name = head.split(":", 1)[1].strip()
            num = head.split(":", 1)[0].strip()
            intro_ps = [l.strip() for l in intro.split("\n") if l.strip()]
            g["prompts"].append({"num": num, "name": name,
                                 "intro": intro_ps, "code": code})
        guides.append(g)
    return guides

HEAD = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="canonical" href="{site}/recursos/{slug}/" />
<title>{title_esc} · Iago Bald</title>
<meta name="description" content="{desc_esc}" />
<meta property="og:title" content="{title_esc}" />
<meta property="og:description" content="{desc_esc}" />
<meta property="og:type" content="article" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700;800&family=Lato:wght@400;700&family=Space+Mono&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="../style.css" />
<script>document.documentElement.setAttribute('data-theme',(localStorage.getItem('tema')||'light'))</script>
</head>
<body>
<div class="grain"></div><div class="glow"></div>
<header id="hdr">
  <nav>
    <a class="brand" href="/"><span class="bars"><i></i><i></i><i></i></span>Iago&nbsp;Bald</a>
    <div class="nav-links" id="navLinks"><a href="/recursos">&larr; Recursos</a><a href="/">Portfólio</a></div>
  </nav>
</header>
<main>
  <section class="wrap hero">
    <div class="eyebrow">Guia · {eyebrow}</div>
    <h1 class="title">{title_esc}</h1>
    <p class="lead">{desc_esc}</p>
    <div class="meta">
      <span class="pill"><b>Nível</b> {nivel}</span>
      <span class="pill"><b>Tempo</b> {tempo}</span>
      <span class="pill"><b>Custo</b> {custo}</span>
      <span class="pill"><b>Prompts</b> {nprompts}</span>
    </div>
    <div class="tools"><span class="tl">{tools_label}</span> {tools_html}</div>
  </section>
  <article class="wrap">
    <p class="lead-in">{abertura}</p>
"""

PROMPT_TPL = """
    <section class="gp">
      <h2 class="gp-h"><span class="gp-n">{num}</span> {name}</h2>
{intros}      <div class="gpromptbox"><button class="gpcopy" type="button" aria-label="Copiar o prompt">copiar</button><pre>{code}</pre></div>
    </section>
"""

FOOT = """
    <div class="cta">
      <h3>Quer isso funcionando no seu negócio?</h3>
      <p>Eu instalo organização e IA sob medida, do jeito que faz sentido pra sua operação. Você para de perder tempo e passa a decidir com o sistema.</p>
      <div class="cta-actions">
        <a class="btn" href="/papo">Falar comigo</a>
        <a class="btn ghost" href="/recursos">&larr; Ver todos os guias</a>
      </div>
      <div class="cta-social">
        <a href="https://www.instagram.com/iagobald.ai/" target="_blank" rel="noopener" title="Instagram @iagobald.ai"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.2c3.2 0 3.6 0 4.9.07 1.2.06 1.8.25 2.2.42.56.22.96.48 1.38.9.42.42.68.82.9 1.38.17.4.36 1 .42 2.2.07 1.3.07 1.7.07 4.9s0 3.6-.07 4.9c-.06 1.2-.25 1.8-.42 2.2a3.7 3.7 0 0 1-.9 1.38c-.42.42-.82.68-1.38.9-.4.17-1 .36-2.2.42-1.3.07-1.7.07-4.9.07s-3.6 0-4.9-.07c-1.2-.06-1.8-.25-2.2-.42a3.7 3.7 0 0 1-1.38-.9 3.7 3.7 0 0 1-.9-1.38c-.17-.4-.36-1-.42-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.07-4.9c.06-1.2.25-1.8.42-2.2.22-.56.48-.96.9-1.38.42-.42.82-.68 1.38-.9.4-.17 1-.36 2.2-.42C8.4 2.2 8.8 2.2 12 2.2m0 1.98c-3.15 0-3.52.01-4.76.07-.9.04-1.39.2-1.72.32-.43.17-.74.37-1.06.69-.32.32-.52.63-.69 1.06-.12.33-.28.82-.32 1.72-.06 1.24-.07 1.6-.07 4.76s.01 3.52.07 4.76c.04.9.2 1.39.32 1.72.17.43.37.74.69 1.06.32.32.63.52 1.06.69.33.12.82.28 1.72.32 1.24.06 1.6.07 4.76.07s3.52-.01 4.76-.07c.9-.04 1.39-.2 1.72-.32.43-.17.74-.37 1.06-.69.32-.32.52-.63.69-1.06.12-.33.28-.82.32-1.72.06-1.24.07-1.6.07-4.76s-.01-3.52-.07-4.76c-.04-.9-.2-1.39-.32-1.72a2.85 2.85 0 0 0-.69-1.06 2.85 2.85 0 0 0-1.06-.69c-.33-.12-.82-.28-1.72-.32-1.24-.06-1.6-.07-4.76-.07m0 3.37a4.45 4.45 0 1 1 0 8.9 4.45 4.45 0 0 1 0-8.9m0 7.34a2.89 2.89 0 1 0 0-5.78 2.89 2.89 0 0 0 0 5.78m5.66-7.53a1.04 1.04 0 1 1-2.08 0 1.04 1.04 0 0 1 2.08 0"/></svg></a>
        <a href="https://www.linkedin.com/in/iagobald/" target="_blank" rel="noopener" title="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg></a>
        <a href="https://www.youtube.com/@iago_bald" target="_blank" rel="noopener" title="YouTube @iago_bald"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M23.5 6.19a3.02 3.02 0 0 0-2.12-2.14C19.5 3.55 12 3.55 12 3.55s-7.5 0-9.38.5A3.02 3.02 0 0 0 .5 6.2C0 8.07 0 12 0 12s0 3.93.5 5.81a3.02 3.02 0 0 0 2.12 2.14c1.88.5 9.38.5 9.38.5s7.5 0 9.38-.5a3.02 3.02 0 0 0 2.12-2.14C24 15.93 24 12 24 12s0-3.93-.5-5.81zM9.55 15.57V8.43L15.82 12l-6.27 3.57z"/></svg></a>
      </div>
    </div>
  </article>
</main>
<footer>
  <div class="foot">
    <span>© 2026 Iago Bald · Recursos</span>
    <span><a href="/recursos">Recursos</a> · <a href="/">Portfólio</a></span>
  </div>
</footer>
<style>
  .lead-in{font-size:1.1rem;color:var(--prose-soft);margin:22px 0 10px}
  .tools .tool-name{font-family:'Sora';font-weight:600;color:var(--bege);font-size:1rem}
  .gp{border-top:1px solid var(--line);padding:26px 0 2px}
  .gp-h{font-family:'Sora';font-weight:700;font-size:1.25rem;color:var(--bege);margin:0 0 6px;display:flex;flex-wrap:wrap;gap:10px;align-items:baseline}
  .gp-n{font-family:'Space Mono',monospace;font-size:12px;color:var(--orange);letter-spacing:.08em;text-transform:uppercase}
  .gp-intro{color:var(--muted);margin:0 0 12px}
  .gpromptbox{position:relative;background:#05060c;border:1px solid var(--line);border-radius:10px;padding:16px 18px;margin:0 0 6px}
  .gpromptbox pre{font-family:'Space Mono',monospace;font-size:12.5px;line-height:1.7;color:#e8e9f0;white-space:pre-wrap;margin:0;overflow-wrap:break-word;background:none;border:0;padding:0}
  .gpcopy{position:absolute;top:10px;right:10px;font-family:'Space Mono',monospace;font-size:10px;letter-spacing:.06em;text-transform:uppercase;background:rgba(255,255,255,.08);color:var(--bege);border:none;border-radius:6px;padding:6px 10px;cursor:pointer;transition:background .2s,color .2s}
  .gpcopy:hover{background:var(--orange);color:#160a02}
</style>
<script src="/assets/site.js"></script>
<script>
  document.querySelectorAll('.gpcopy').forEach(function(b){
    b.addEventListener('click', function(){
      var pre = b.parentElement.querySelector('pre');
      if (navigator.clipboard) navigator.clipboard.writeText(pre.innerText).then(function(){
        b.textContent = 'copiado'; setTimeout(function(){ b.textContent = 'copiar'; }, 1500);
      });
    });
  });
</script>
</body>
</html>
"""

def esc(s):
    return html.escape(s, quote=True)

def render_guide(g):
    eyebrow = FUNC_SHORT.get(g["funcoes"][0], g["funcoes"][0]) if g["funcoes"] else "Fundamentos"
    if g["ferramentas"]:
        tools_label = "FERRAMENTA:" if len(g["ferramentas"]) == 1 else "FERRAMENTAS:"
        tools_html = "".join(
            '<span class="t-chip">%s%s</span>' % (
                ('<img src="../assets/logos/%s" alt="" loading="lazy">' % LOGO[t]) if t in LOGO else "",
                esc(t))
            for t in g["ferramentas"])
    else:
        tools_label = "FERRAMENTA:"
        tools_html = '<span class="t-any">Qualquer ferramenta</span>'
    out = HEAD.format(site=SITE, slug=g["slug"], title_esc=esc(g["titulo"]),
                      desc_esc=esc(g["descricao"]), eyebrow=esc(eyebrow),
                      nivel=esc(g["nivel"]), tempo=esc(g["tempo"]), custo=esc(g["custo"]),
                      nprompts=g["n_prompts"], tools_html=tools_html, tools_label=tools_label,
                      abertura=esc(g["abertura"]))
    for p in g["prompts"]:
        intros = "".join('      <p class="gp-intro">%s</p>\n' % esc(i) for i in p["intro"])
        out += PROMPT_TPL.format(num=esc(p["num"]), name=esc(p["name"]),
                                 intros=intros, code=esc(p["code"]))
    out += FOOT
    return out

def pg_array(vals):
    if not vals:
        return "'{}'"
    inner = ",".join('"%s"' % v.replace('"', '\\"') for v in vals)
    return "ARRAY['%s']::text[]" % "','".join(v.replace("'", "''") for v in vals) if False else "'{%s}'" % inner

def sql_str(s):
    return "'" + s.replace("'", "''") + "'"

def sql_arr(vals):
    if not vals:
        return "'{}'::text[]"
    return "ARRAY[" + ",".join(sql_str(v) for v in vals) + "]::text[]"

# 6 tutoriais que ja existem (catalogo, sem pagina)
TUTORIAIS = [
    ("primeira-semana-muse", "Sua primeira semana com o Muse",
     "Um passo por dia durante 7 dias, do contexto do negócio à primeira rotina rodando com o Muse.",
     ["Muse"], [], ["Operações & Produtividade"]),
    ("10-tarefas-muse", "10 tarefas para delegar ao Muse hoje",
     "Dez tarefas que o Muse já executa no seu negócio, com o pedido exato para cada uma.",
     ["Muse"], [], ["Operações & Produtividade"]),
    ("muse-para-criadores", "Muse para quem vive de Instagram",
     "O fluxo de quem cria conteúdo todo dia, com um agente de IA na operação, sem virar refém de ferramenta.",
     ["Muse"], ["Empresários e donos de PME", "Prestadores de serviço"], ["Marketing & Conteúdo"]),
    ("sistema-no-claude", "Sistema da sua empresa com o Claude",
     "Do zero a um sistema de verdade, com banco de dados, descrevendo o que precisa para o Claude.",
     ["Claude"], [], ["Operações & Produtividade"]),
    ("site-linktree-do-zero", "Site e Linktree com o Claude",
     "Monte seu site e sua página de links do zero, conversando em português com o Claude.",
     ["Claude"], [], ["Marketing & Conteúdo", "Operações & Produtividade"]),
    ("sistema-no-lovable", "Sistema no Lovable",
     "Monte um sistema no navegador, com telas, banco e login, descrevendo o que precisa para a IA.",
     ["Lovable"], [], ["Operações & Produtividade"]),
]

def main():
    guides = parse()
    assert len(guides) == 25, f"esperava 25 guias, achei {len(guides)}"
    # paginas. ATENCAO: os guias foram ENRIQUECIDOS a mao (outcome/callout/molduras/
    # notas/fecho) depois de gerados. Nao sobrescrever um guia ja enriquecido: o
    # gerador so cria o esqueleto base, usar apenas para guia NOVO.
    skipped = 0
    for g in guides:
        d = ROOT / g["slug"]
        d.mkdir(exist_ok=True)
        f = d / "index.html"
        if f.exists() and 'class="outcome"' in f.read_text(encoding="utf-8"):
            skipped += 1
            continue
        f.write_text(render_guide(g), encoding="utf-8")
    # SQL do catalogo
    sql = ["-- Catalogo de guias (status rascunho ate o cutover). Gerado por gen_guias.py",
           "-- Ordem: os 6 guias ja existentes (mais bem feitos) no topo (1-6), os 25 novos em seguida (7-31).",
           "begin;"]
    so = 7
    for g in guides:
        sql.append(
            "insert into public.recursos (id, titulo, descricao, link_url, ferramentas, profissoes, funcoes, n_prompts, palavra_chave, gancho, status, sort_order) values "
            "(gen_random_uuid()::text, %s, %s, %s, %s, %s, %s, %d, %s, %s, 'rascunho', %d);" % (
                sql_str(g["titulo"]), sql_str(g["descricao"]), sql_str("/recursos/%s/" % g["slug"]),
                sql_arr(g["ferramentas"]), sql_arr(g["profissoes"]), sql_arr(g["funcoes"]),
                g["n_prompts"], sql_str(g["palavra_chave"]), sql_str(g["gancho"]), so))
        so += 1
    so = 1
    for slug, titulo, desc, fe, pr, fu in TUTORIAIS:
        sql.append(
            "insert into public.recursos (id, titulo, descricao, link_url, ferramentas, profissoes, funcoes, n_prompts, palavra_chave, status, sort_order) values "
            "(gen_random_uuid()::text, %s, %s, %s, %s, %s, %s, null, %s, 'rascunho', %d);" % (
                sql_str(titulo), sql_str(desc), sql_str("/recursos/%s/" % slug),
                sql_arr(fe), sql_arr(pr), sql_arr(fu), sql_str(slug.upper().replace("-", "")[:20]), so))
        so += 1
    sql.append("commit;")
    (ROOT / "docs" / "catalogo.sql").write_text("\n".join(sql) + "\n", encoding="utf-8")
    # sitemap: o sitemap.xml e' mantido a mao; aqui so imprime as URLs pra conferencia.
    print("OK: catalogo.sql (%d linhas). %d guias NAO sobrescritos (ja enriquecidos a mao); %d esqueletos gerados. URLs dos guias:" % (
        len(guides) + len(TUTORIAIS), skipped, len(guides) - skipped))
    for g in guides:
        print("  %s/recursos/%s/" % (SITE, g["slug"]))
    for g in guides:
        print("  /recursos/%s/  (%d prompts)  F=%s P=%s Fn=%s" % (
            g["slug"], g["n_prompts"], g["ferramentas"] or "todas",
            g["profissoes"] or "todas", g["funcoes"] or "todas"))

if __name__ == "__main__":
    main()
