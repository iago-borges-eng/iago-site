// Endereço único: quem chega por www.iagobald.com.br vai para iagobald.com.br (301), mesmo caminho e busca.
// (29/12/2026: o www dava erro 522 porque não estava ligado ao projeto; agora ele é ligado e redireciona.)
export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  if (url.hostname === 'www.iagobald.com.br') {
    url.hostname = 'iagobald.com.br';
    return Response.redirect(url.toString(), 301);
  }
  return next();
}
