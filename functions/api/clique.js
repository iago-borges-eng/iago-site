// Pages Function — grava um clique de botão do site (ex.: /links) na tabela site_cliques.
// Sem cookie e sem dado pessoal: guarda só página, botão, destino e UTMs.
// Não lê IP, user-agent nem cabeçalho nenhum do visitante. Sempre responde 204.
// Consulta: ver docs/sql/2026-12-20-site-cliques.sql e o README da seção "Cliques".

const SUPABASE_URL = 'https://rgunvvbtqeugzzxfnvhi.supabase.co';
const SUPABASE_KEY = 'sb_publishable_-NZo96CyCR32RBLum8mEag_Z9yJ0SKX'; // publicável (RLS só INSERT); não é segredo

// Páginas e botões aceitos (o resto é descartado, para ninguém encher a tabela de lixo).
const PAGINAS = new Set(['/links']);
const SLUG = /^[a-z0-9][a-z0-9-]{0,39}$/;

function txt(v, max) {
  if (typeof v !== 'string') return null;
  const s = v.trim().slice(0, max);
  return s || null;
}

export async function onRequestPost({ request, waitUntil }) {
  const vazio = new Response(null, { status: 204 });
  let ev;
  try {
    if (Number(request.headers.get('content-length') || 0) > 2048) return vazio;
    ev = await request.json();
  } catch {
    return vazio;
  }
  const pagina = txt(ev.pagina, 60);
  const botao = txt(ev.botao, 40);
  if (!pagina || !PAGINAS.has(pagina) || !botao || !SLUG.test(botao)) return vazio;

  const linha = {
    pagina,
    botao,
    destino: txt(ev.destino, 120),
    utm_source: txt(ev.utm_source, 80),
    utm_medium: txt(ev.utm_medium, 80),
    utm_campaign: txt(ev.utm_campaign, 80),
    utm_content: txt(ev.utm_content, 80),
  };

  const grava = fetch(`${SUPABASE_URL}/rest/v1/site_cliques`, {
    method: 'POST',
    headers: {
      apikey: SUPABASE_KEY,
      Authorization: `Bearer ${SUPABASE_KEY}`,
      'Content-Type': 'application/json',
      Prefer: 'return=minimal',
    },
    body: JSON.stringify(linha),
  }).catch(() => {});
  if (waitUntil) waitUntil(grava); else await grava;
  return vazio;
}
