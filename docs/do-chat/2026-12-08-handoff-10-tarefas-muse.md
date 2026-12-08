# Handoff — guia `/recursos/10-tarefas-muse/` alinhado à aula do Bald Lab

**Data:** 2026-12-08 · **Branch:** `main` (pushado) · **Status:** FECHADO, no ar.
**Commits:** `14e59aa` (troca das 10 tarefas) · `b47d747` (seção "O painel de marketing").

## Contexto / por que
A aula do Bald Lab de quinta (10/12) ensina 10 tarefas do Muse. O QR do deck da aula
aponta para `iagobald.com.br/recursos/10-tarefas-muse/`, e o fluxo MUSE do ManyChat
também aponta para essa MESMA URL. A página tinha uma lista antiga e diferente da aula.
Pedido: trocar a lista pela da aula e, depois, acrescentar a seção do painel de marketing.

## O que foi feito (único arquivo: `recursos/10-tarefas-muse/index.html`)
1. **Seção "As 10 tarefas" reescrita** com as 10 tarefas da aula, na ordem. Cada tarefa =
   título + prompt copiável (caixa `.gpromptbox` + botão "copiar") + descrição de 1 linha.
   Ordem: Organizar a semana por voz · Painel com os números do Instagram · Analisar o
   perfil · Achar o viral e sugerir o roteiro · Roteiro, carrossel e legenda prontos ·
   Triar o direct · E-mail em ordem · Organizar a próxima viagem · Resumo das 07:00 ·
   Propostas paradas.
2. **Intro trocada** para "A lista abaixo é o que dá para delegar ao Muse hoje. Cada
   tarefa vem com o prompt pronto para copiar." (antes dizia "testado na minha operação";
   só 3 das 10 foram testadas de verdade, então a afirmação de teste saiu).
3. **Meta description** perdeu o "Testado na operação do Iago Bald." (mesma razão).
4. **Seção nova "O painel de marketing"** inserida ENTRE "As 10 tarefas" e "O que ele não
   faz": intro + 5 passos (rotulados PASSO, não TAREFA): Criar a casca do painel ·
   Conectar o Instagram e preencher o Desempenho · Concorrentes · Anúncios · Conteúdo.
   Mesmo padrão (título + prompt copiável + descrição).

## Decisões (reabrir só se mudar o requisito)
- **URL inalterada** (regra dura: ManyChat + QR do deck dependem dela).
- **Prompts copiados sem aspas literais** — a caixa escura com botão "copiar" já é a
  moldura; o texto limpo cola direto no Muse. Se quiser aspas no texto copiado, mudar os `<pre>`.
- **Bug corrigido de passagem:** esta página NÃO força tema, então roda no tema CLARO
  (`:root` em `recursos/style.css` → `--bege:#15151c`, texto escuro). O `.gpcopy` herdado
  dos outros guias usava `color:var(--bege)` → botão "copiar" escuro sobre caixa preta =
  invisível. Fixei para `color:#f4f4f6` (hardcoded, pois a caixa é sempre escura).
  ⚠️ **Pendência aberta:** os OUTROS guias de `/recursos/` que usam `.gpcopy` e também não
  têm script de tema (ex.: vários criados na leva de 2026-12-07) provavelmente têm o MESMO
  botão invisível no tema claro. Vale uma varredura: `grep -rL "data-theme" recursos/*/index.html`
  cruzado com os que têm `.gpcopy`, e aplicar o mesmo fix de cor.

## Regras de escrita respeitadas (do pedido do Iago)
Sem travessão (—), sem "vendas"/"vender", sem "coisa/coisas", sem "tu/teu/tua" (só você/seu/sua),
sem emoji/exclamação/hashtag, nada de número/caso inventado. Verificado por grep + render.

## Verificação
Render headless (Chrome) da página servida localmente: abre, seção nova no lugar certo
(depois das 10 tarefas, antes de "O que ele não faz"), prompts e botão "copiar" legíveis.
Ordem das seções conferida: lead → Você pede/Muse faz/Você aprova → As 10 tarefas →
O painel de marketing → O que ele não faz → Como começar → CTA.

## Próximos passos (se alguém retomar)
- (Opcional) Varrer o resto de `/recursos/` pelo bug do `.gpcopy` invisível no tema claro.
- Conferir ao vivo em produção depois do deploy do Cloudflare Pages (~1 min após o push).
