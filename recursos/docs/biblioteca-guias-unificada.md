# Biblioteca unificada de guias em /recursos/ (arquivo de revisão)

> Este arquivo é o PORTÃO. Nada vai pro banco nem pro HTML antes de o Iago ler e aprovar.
> Data: 2026-12-07. Branch: `feat/recursos-biblioteca-unificada`.
> Status: RASCUNHO PARA REVISÃO.

## Como ler este arquivo

1. **Parte 1: arquitetura e modelo de dados.** O que muda na página e no banco. Leitura rápida.
2. **Parte 2: mapa de fusão.** A tabela que mostra quais dos 60 prompts viraram quais guias. É aqui que você confere se nada importante se perdeu.
3. **Parte 3: os guias.** O conteúdo completo de cada guia, no padrão profundo. É o grosso. Cada guia aqui vira uma página `/recursos/<slug>/` depois da sua aprovação.

Se aprovar, eu aplico: catálogo no banco, páginas dos guias, reescrita da index.html, sitemap. Se algo estiver errado, me diga o guia e o ponto que eu corrijo antes de qualquer coisa ir ao ar.

## Observações de revisão (decisões que quero que você confira)

- **Sobre a palavra "vender".** A regra proíbe o substantivo "vendas" (a categoria), e ele não aparece em nenhum lugar: a função se chama Comercial & Atendimento. Mantive o verbo em 2 títulos ("Foto de produto que vende", "que fecham mais pedidos" já troquei pra não usar nem o verbo). Se você quiser zero ocorrência de qualquer forma de "vender", eu troco os títulos. As URLs (slugs) já estão limpas, sem "vend", porque slug é caro de mudar depois.
- **Temas sensíveis (advogado, médico, contador).** Todo prompt desses guias diz explicitamente que a IA organiza e redige, não substitui o julgamento do profissional, e que dado sigiloso de cliente ou paciente é anonimizado antes de colar. Nos guias de clínica há aviso de LGPD e a regra de nunca transmitir resultado clínico por mensagem.
- **Nada de número ou caso inventado.** Onde um exemplo ajuda, está marcado com "ex:". Onde depende de prazo legal ou norma, há marcador entre colchetes pro profissional preencher.

---

# PARTE 1: Arquitetura e modelo de dados

## O que a página vira

Hoje a `/recursos/` tem três blocos que não conversam: abas de guias por ferramenta (6 páginas boas), a seção "Gestão" (um card só, que repete o banner do diagnóstico) e a lista de prompts rasos. Tudo isso vira **uma biblioteca só**: filtros em cima, grade de guias embaixo, todos no mesmo nível.

Mantidos como estão: o hero "Aprenda fazendo" e o banner do diagnóstico no topo (porta de entrada). Removidos: as abas, a seção "Gestão" duplicada e os cards de prompt solto de uma linha.

## A tabela `recursos` vira um catálogo de guias

Cada linha passa a ser **um guia** (não mais um prompt solto). Colunas:

| coluna | tipo | o que guarda |
|---|---|---|
| `titulo` | text | o que o guia resolve, direto |
| `descricao` | text | o problema que ele resolve, 1 a 2 linhas (vai no card) |
| `url` | text | a página própria do guia (`/recursos/<slug>/`) |
| `ferramentas` | text[] | lista. Ex.: `{Claude,ChatGPT}`. Vazio = serve a qualquer ferramenta |
| `profissoes` | text[] | lista. Ex.: `{Advogados}`. Vazio = serve a todas as profissões |
| `funcoes` | text[] | lista. Ex.: `{Comercial & Atendimento}`. Vazio = serve a todas as funções |
| `n_prompts` | int | quantos prompts o guia tem dentro (vai no card: "4 prompts dentro") |
| `palavra_chave` | text | âncora de deep-link e "COMENTA XXX" do Instagram. Preservada |
| `gancho` | text | o gancho do Instagram. Preservado |
| `status` | text | `ativo` ou `inativo`. A página só lê `ativo` |

As colunas antigas que não servem mais ao card (`prompt`, `pra_quem`, `resolve`, `categoria`, `nicho`, `ferramenta_url`, `ferramenta`, `sort_order`) ficam no banco por segurança (não apago dado), mas a página deixa de usá-las. Posso limpá-las depois, com seu OK, numa segunda leva.

**Convenção da lista vazia = "serve a todos".** Um guia com `profissoes = {}` aparece pra qualquer profissão filtrada. Um guia com `ferramentas = {}` aparece pra qualquer ferramenta. Isso é o que faz um guia universal (ex.: "Comece certo com a IA") nunca sumir num filtro.

## A lógica do filtro: E entre grupos, OU dentro do grupo

Três grupos de chips multi-seleção em cima da grade: **Ferramenta** (Muse, Claude, Lovable, ChatGPT, Gemini), **Profissão** (Advogados, Médicos e clínicas, Engenheiros, Empresários e donos de PME, Contadores e financeiro, Prestadores de serviço), **Função** (Marketing & Conteúdo, Comercial & Atendimento, Financeiro & Gestão, Operações & Produtividade).

A regra, por guia:
- Para cada grupo onde o usuário marcou algo, o guia passa se a lista dele **cruza** com o que foi marcado (OU dentro do grupo), OU se a lista do guia está vazia (universal).
- O guia só aparece se passar em **todos** os grupos marcados (E entre grupos).
- Grupo sem nada marcado não restringe nada.

Exemplo: marcar Muse + Advogado + Financeiro mostra só os guias que têm Muse (ou são agnósticos de ferramenta) E Advogado (ou servem a todas as profissões) E Financeiro (ou servem a todas as funções).

A página mostra a contagem ("12 guias") e um botão "Limpar filtros". Tudo roda no navegador: a página carrega as ~31 linhas `ativo` de uma vez e filtra em memória (é o que ela já faz hoje; com ~31 linhas não precisa de query de array no banco).

## As páginas dos guias

Cada guia é uma página estática `/recursos/<slug>/index.html`, no mesmo padrão das 6 que já existem (mesmo `style.css`, hero + pílulas de nível/tempo/custo + logo da ferramenta + conteúdo). Os prompts dentro de cada página ficam em caixas de copiar, cada prompt no padrão profundo. Boa pro Google achar e pra você compartilhar o link.

**As 6 páginas que já existem não mudam de URL.** Elas entram no catálogo apontando pras URLs atuais, com etiquetas. O conteúdo delas não é reescrito.

## SEO e ManyChat

- Cada guia novo entra no `sitemap.xml` com `<link rel="canonical">` próprio.
- Nenhuma URL existente muda (ManyChat depende de `/recursos/10-tarefas-muse/` e `/diagnostico/`).

---

# PARTE 2: Mapa de fusão

**Resumo:** 60 prompts ativos viram **25 guias fundidos**. Mais os **6 guias que já existem** (entram no catálogo com etiquetas, sem reescrever) = **31 linhas no catálogo**. Os 5 inativos (Veo, HeyGen, CapCut, ElevenLabs) continuam fora.

Fiquei em 25 fundidos, dentro da sua faixa (20 a 30). Nada foi descartado: cada um dos 60 prompts entrou em um guia. O que mudou é que prompts do mesmo tema viraram um guia só, mais rico, e os temas que faltavam por profissão (Advogados, Engenheiros, Contadores, parte de Médicos) ganharam guias novos.

## Tabela: qual prompt virou qual guia

Legenda das etiquetas: **F** = ferramentas, **P** = profissões, **Fn** = funções. `[todas]` = lista vazia (universal).

### Marketing & Conteúdo

| # | slug | título | prompts que entraram | F | P | Fn |
|---|---|---|---|---|---|---|
| 1 | `foto-de-produto-sem-estudio` | Foto de produto que vende, sem estúdio | PRATO, FUNDO, CENARIO, FOTO, CATALOGO, VITRINE, IFOOD, BANANA | Gemini | PME, Prestadores | Marketing |
| 2 | `imagem-para-redes-e-encarte` | Anúncio e encarte prontos pra postar | ANUNCIO, ENCARTE, ANTESDEPOIS | Gemini | PME, Prestadores | Marketing |
| 3 | `conteudo-para-instagram` | Conteúdo pro Instagram sem travar | LEGENDAS, PAUTA, GANCHO, RESPOSTA | ChatGPT, Muse | [todas] | Marketing |
| 4 | `cardapio-e-delivery` | Cardápio e delivery que fecham mais pedidos | DELIVERY, CARDAPIO | ChatGPT | PME | Marketing, Comercial |

### Comercial & Atendimento

| # | slug | título | prompts que entraram | F | P | Fn |
|---|---|---|---|---|---|---|
| 5 | `pos-atendimento-follow-up-e-retorno` | Follow-up, retorno e satisfação do cliente | FOLLOWUP, POSVENDA, FIDELIDADE, NPS, FEEDBACK | ChatGPT, Gemini | PME, Prestadores, Médicos | Comercial |
| 6 | `quebrar-objecao-e-defender-preco` | Quebrar objeção e defender o preço | OBJECAO, RESPOSTAS | ChatGPT, Claude | PME, Prestadores, Engenheiros | Comercial |
| 7 | `atender-e-qualificar-no-whatsapp` | Atender e qualificar o cliente no WhatsApp | LEAD, BANT | Claude, ChatGPT | PME, Prestadores | Comercial |
| 8 | `proposta-comercial-que-fecha` | Proposta comercial que fecha | PROPOSTA | ChatGPT, Gemini | PME, Prestadores | Comercial |
| 9 | `confirmacao-e-lembrete-contra-falta` | Confirmação e lembrete que derruba a falta | AGENDA, FALTA | Claude, Muse | Médicos, Prestadores, PME | Comercial, Operações |
| 10 | `funil-e-crm-do-seu-jeito` | Funil e CRM do seu jeito | FUNIL, CRM | Claude, Lovable | PME, Prestadores | Comercial |
| 11 | `robo-de-atendimento-no-whatsapp` | Robô de atendimento no WhatsApp, grátis da Meta | METAIA, ROBO | [todas] | PME, Prestadores, Médicos | Comercial, Operações |

### Financeiro & Gestão

| # | slug | título | prompts que entraram | F | P | Fn |
|---|---|---|---|---|---|---|
| 12 | `fluxo-de-caixa-e-decisao` | Fluxo de caixa e decisão de dinheiro | PROJECAO, DECISAO | ChatGPT, Claude | PME, Contadores | Financeiro |
| 13 | `preco-e-margem-certos` | Preço e margem certos | PRECO, MARGEM, ABC | ChatGPT, Claude | PME, Contadores | Financeiro |
| 14 | `estoque-e-previsao-de-demanda` | Estoque e previsão de demanda | ESTOQUE, DEMANDA | Claude, ChatGPT | PME | Financeiro, Operações |
| 15 | `regua-de-cobranca` | Régua de cobrança sem constranger | COBRANCA | ChatGPT | PME, Prestadores, Contadores, Advogados | Financeiro, Comercial |

### Operações & Produtividade

| # | slug | título | prompts que entraram | F | P | Fn |
|---|---|---|---|---|---|---|
| 16 | `audio-e-reuniao-viram-tarefa` | Áudio e reunião viram tarefa | TRANSCREVE, ATA, DIARIO | Claude, ChatGPT | [todas] | Operações |
| 17 | `organize-documentos-e-processos` | Organize documentos e processos da empresa | CEREBRO, EMAIL, POP | Claude, Gemini, Muse | [todas] | Operações |
| 18 | `ler-planilha-e-achar-o-numero` | Ler planilha e achar o número que importa | PLANILHA, FORMULA | ChatGPT, Gemini | PME, Contadores | Operações, Financeiro |
| 19 | `revisar-contrato-rapido` | Revisar contrato rápido e achar a pegadinha | CONTRATO | Claude | PME, Advogados, Engenheiros, Prestadores | Operações |
| 20 | `sistema-e-app-sob-medida` | Sistema e app sob medida, sem código | APP, FORM, PAINEL | Lovable | PME, Prestadores | Operações, Financeiro |

### Fundamentos (universal)

| # | slug | título | prompts que entraram | F | P | Fn |
|---|---|---|---|---|---|---|
| 21 | `comece-certo-com-a-ia` | Comece certo: qual IA usar e como dar contexto | TAREFA, CONTEXTO, PROJETO, CELULAR, PROMPT | [todas] | [todas] | [todas] |

### Guias por profissão (novos)

| # | slug | título | origem | F | P | Fn |
|---|---|---|---|---|---|---|
| 22 | `advogado-cliente-e-prazo` | Advogado: comunicação com o cliente e controle de prazo | novo | Claude, ChatGPT | Advogados | Comercial, Operações |
| 23 | `engenheiro-orcamento-obra-e-laudo` | Engenheiro: orçamento, relatório de obra e laudo | novo | Claude, ChatGPT | Engenheiros | Comercial, Operações |
| 24 | `contador-cliente-e-fechamento` | Contador: comunicação com o cliente e fechamento | novo | Claude, ChatGPT | Contadores | Financeiro, Comercial, Operações |
| 25 | `clinica-paciente-e-retorno` | Clínica: ficha, retorno e comunicação com o paciente | FICHA, RESUMO + novos | Claude, Gemini | Médicos | Comercial, Operações |

### As 6 páginas que já existem (catálogo, sem reescrever)

| slug (URL atual, NÃO muda) | título | F | P | Fn |
|---|---|---|---|---|
| `primeira-semana-muse` | Sua primeira semana com o Muse | Muse | [todas] | Operações |
| `10-tarefas-muse` | 10 tarefas para delegar ao Muse hoje | Muse | [todas] | Operações |
| `muse-para-criadores` | Muse para quem vive de Instagram | Muse | PME, Prestadores | Marketing |
| `site-linktree-do-zero` | Site + Linktree com o Claude | Claude | [todas] | Marketing, Operações |
| `sistema-no-claude` | Sistema da sua empresa com o Claude | Claude | [todas] | Operações |
| `sistema-no-lovable` | Sistema no Lovable | Lovable | [todas] | Operações |

## Notas de fusão

- **Nenhum dos 60 prompts foi descartado.** Todos entraram em um guia. Os 16 de imagem viraram 2 guias (1 e 2). Os de nicho restaurante/varejo/beleza foram pra PME e Prestadores (profissões reais), não pra categorias de nicho.
- **Guias com 1 prompt de origem** (8 proposta, 15 cobrança, 19 contrato) não ficam rasos: cada um ganhou 2 ou 3 prompts no mesmo tema (ex.: cobrança tem a régua completa, a resposta pra quem promete e não paga, e o aviso antes do vencimento).
- **Guias novos por profissão** (22 a 25) cobrem os temas que você listou e que não existiam: andamento de processo e prazo pro advogado; proposta técnica, relatório de obra e laudo pro engenheiro; prazo fiscal, cobrança de documento e resumo pro dono pro contador; paciente que sumiu e aviso de resultado de exame pra clínica.
- **Combinações de filtro:** o guia 21 (Fundamentos) é universal nos três grupos, então qualquer combinação retorna pelo menos ele. Muse + Advogado + Financeiro, por exemplo, retorna o guia 21 (é o resultado correto: fundamento de IA serve a qualquer um). Combinações muito específicas podem retornar poucos guias, e isso é o comportamento certo, com a contagem mostrando quantos.

---

# PARTE 3: Os guias

> Cada guia vira uma página `/recursos/<slug>/`. O conteúdo segue o padrão profundo: ensina o conceito, depois entrega os prompts em caixa de copiar. Cada prompt tem Papel, Contexto, Tarefa, Variáveis entre colchetes, Regras do resultado e Como usar.

---

## Guia 1: Foto de produto que vende, sem estúdio

- **slug:** `foto-de-produto-sem-estudio`
- **Etiquetas:** Ferramentas: Gemini · Profissões: Empresários e donos de PME, Prestadores de serviço · Funções: Marketing & Conteúdo
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 5
- **descricao (card):** Transforma fotos comuns de celular em imagens prontas para marketplace, delivery e redes sociais, sem contratar fotógrafo.
- **gancho:** Tiro foto do produto com o celular e ainda assim fica com cara de estúdio. Vou te mostrar como · COMENTA IMAGEM
- **palavra_chave:** IMAGEM

### Abertura
Foto ruim não é só feia: ela comunica descuido e faz o cliente preferir o concorrente antes mesmo de ver o preço. A boa notícia é que hoje você não precisa de estúdio nem de câmera cara. O Gemini, assistente de IA do Google, consegue editar a imagem que você já tem no celular: troca o fundo, ajusta a iluminação, coloca o produto em cenários diferentes. O único cuidado é dar a instrução certa, especificando que produto, rótulo e cores devem ficar idênticos ao original. Se você não disser isso, a IA pode alterar detalhes do produto. Os cinco prompts abaixo cobrem os casos mais comuns do dia a dia.

### Prompt 1: fundo branco para marketplace
Use quando precisar de imagem limpa para Shopee, Mercado Livre ou catálogo digital.

```
Papel: você é um editor de imagens profissional especializado em e-commerce.
Contexto: tenho uma foto do produto [DESCREVA O PRODUTO, ex: pote de mel artesanal 500 g, rótulo verde com texto branco] tirada com celular, em fundo bagunçado.
Tarefa: remova o fundo e substitua por fundo branco liso de estúdio. O produto, o rótulo e as cores devem ficar absolutamente idênticos à foto original. Sem sombras coloridas. Enquadramento centralizado. Imagem quadrada, proporção 1:1, pronta para marketplace.
Variáveis: [DESCREVA O PRODUTO].
Regras do resultado: o produto ocupa 70 a 80% da área útil. Fundo branco puro. Nada de texto, borda ou marca d'água adicionados.
Como usar: abra o Gemini, anexe a foto do produto, cole o prompt com a variável preenchida e envie. Se o rótulo sair diferente, adicione "mantenha o rótulo exatamente como está na foto original" e reenvie.
```

### Prompt 2: foto de prato apetitosa
Use quando a foto do prato está apagada ou com fundo de cozinha aparecendo.

```
Papel: você é um fotógrafo gastronômico especializado em food styling para redes sociais.
Contexto: tenho uma foto do prato [NOME DO PRATO, ex: lasanha à bolonhesa porção individual] tirada com luz artificial fraca. A comida está correta, mas a imagem não apetece.
Tarefa: mantenha a comida exatamente como está na foto: mesmo prato, mesma quantidade, mesmos ingredientes visíveis. Aplique iluminação de estúdio suave vinda de cima e da lateral esquerda. Fundo [ESCOLHA: cor lisa, madeira clara ou mármore bege]. Adicione leve vapor saindo do prato, sem exagero. Aparência fresca e colorida. Formato quadrado 1:1.
Variáveis: [NOME DO PRATO], [FUNDO].
Regras do resultado: comida idêntica à original. Sem elemento decorativo inventado (ex: ervas que não estavam no prato). Sem texto sobreposto.
Como usar: anexe a foto no Gemini, cole o prompt preenchido. Teste dois fundos diferentes e compare qual apetece mais antes de postar.
```

### Prompt 3: produto em cenário lifestyle
Use para posts e stories em que o contexto de uso importa tanto quanto o produto.

```
Papel: você é um diretor de arte especializado em conteúdo para redes sociais de pequenos negócios.
Contexto: tenho a foto do produto [DESCREVA O PRODUTO] e quero mostrá-lo num cenário que comunique o estilo de quem usa.
Tarefa: insira o produto no cenário [DESCREVA O CENÁRIO, ex: bancada de mármore branco com flores ao fundo, luz natural entrando pela janela]. O produto deve ficar no primeiro plano, idêntico à foto original: mesmo formato, mesmo rótulo, mesmas cores. Composição vertical, proporção 9:16.
Variáveis: [DESCREVA O PRODUTO], [DESCREVA O CENÁRIO].
Regras do resultado: o produto ocupa pelo menos 40% da área. Nenhum detalhe do produto alterado. O cenário complementa, não compete com o produto. Sem texto ou logo adicionados pela IA.
Como usar: anexe a foto original no Gemini e cole o prompt. Se o produto sair distorcido, especifique a forma dele: "frasco cilíndrico", "caixa retangular", "saco kraft".
```

### Prompt 4: catálogo do mesmo produto em três fundos
Use quando precisar de variações para testar ou para montar um catálogo com identidade consistente.

```
Papel: você é um editor de catálogos de e-commerce.
Contexto: tenho a foto do produto [DESCREVA O PRODUTO] e preciso de três versões com fundos diferentes para testar ou montar uma grade de catálogo.
Tarefa: gere três imagens do mesmo produto em três fundos: 1) fundo branco clean de estúdio, 2) fundo lifestyle [DESCREVA O CENÁRIO, ex: mesa de madeira rústica com luz quente], 3) fundo na cor principal da embalagem, em tom mais claro. Em todas, o produto, o rótulo e as cores devem ser idênticos à foto original. Formato quadrado 1:1 em cada versão.
Variáveis: [DESCREVA O PRODUTO], [DESCREVA O CENÁRIO para a versão lifestyle].
Regras do resultado: as três imagens formam uma série visual coerente. O produto não muda de versão para versão. Sem texto ou marca d'água.
Como usar: anexe a foto no Gemini e peça as três versões numa única mensagem. Depois escolha a que melhor combina com o canal onde vai publicar.
```

### Prompt 5: cena de vitrine sazonal
Use para criar uma imagem temática que coloca o produto no contexto de uma data comemorativa.

```
Papel: você é um vitrinista digital especializado em datas comemorativas para pequenos negócios.
Contexto: tenho a foto do produto [DESCREVA O PRODUTO] e quero uma cena de vitrine com tema [INFORME A DATA OU TEMA, ex: Natal, Dia das Mães, verão].
Tarefa: coloque o produto numa composição de vitrine que evoque o tema informado, com decoração compatível ao redor. O produto deve estar no centro e ser o foco principal, idêntico à foto original: mesmo formato, rótulo e cores. Composição quadrada 1:1 ou vertical 9:16, conforme a aplicação.
Variáveis: [DESCREVA O PRODUTO], [DATA OU TEMA], [FORMATO: quadrado ou vertical].
Regras do resultado: o produto não pode ser alterado. A decoração ao redor é sutil: comunica o tema sem poluir. Sem texto, preço ou chamada adicionados pela IA (você inclui depois).
Como usar: anexe a foto no Gemini, cole o prompt preenchido. Gere com algumas semanas de antecedência à data para ter tempo de ajustar.
```

---

## Guia 2: Anúncio e encarte prontos pra postar

- **slug:** `imagem-para-redes-e-encarte`
- **Etiquetas:** Ferramentas: Gemini · Profissões: Empresários e donos de PME, Prestadores de serviço · Funções: Marketing & Conteúdo
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 3
- **descricao (card):** Gera anúncios, encartes de oferta e posts de resultado sem depender de designer nem de template pronto.
- **gancho:** Designer custa caro e demora. Eu crio anúncio pronto pra postar em menos de dez minutos · COMENTA ANUNCIO
- **palavra_chave:** ANUNCIO

### Abertura
A diferença entre um post que para o scroll e um que passa invisível quase nunca está no produto: está no visual. Fundo limpo, texto grande e cores que remetem à marca fazem o trabalho que a legenda não consegue fazer sozinha. O Gemini consegue criar essas imagens a partir de uma descrição: você informa o negócio, a oferta, a chamada e as cores, e ele monta o layout. Não substitui um designer para trabalhos complexos, mas resolve o dia a dia de quem precisa de uma peça funcional para WhatsApp, Instagram ou cardápio digital. Os três prompts abaixo cobrem os formatos mais pedidos.

### Prompt 1: anúncio com imagem e chamada
Use para divulgar um produto, serviço ou promoção numa peça visual pronta para postar.

```
Papel: você é um designer de mídia social especializado em pequenos negócios.
Contexto: sou dono de [TIPO DE NEGÓCIO, ex: barbearia no centro da cidade] e quero divulgar [DESCREVA A OFERTA OU PRODUTO, ex: combo de corte e barba por R$ 55].
Tarefa: crie uma imagem de anúncio com: fundo nas cores [INFORME AS CORES DA MARCA, ex: preto e dourado], texto de chamada em destaque com a frase [INFORME A CHAMADA], espaço reservado no canto [inferior ou superior] para inserção do logo depois. Layout limpo, tipografia grande e legível. Formato quadrado 1:1.
Variáveis: [TIPO DE NEGÓCIO], [OFERTA OU PRODUTO], [CORES DA MARCA], [CHAMADA], [POSIÇÃO DO LOGO].
Regras do resultado: texto da chamada visível sem precisar de zoom em tela de celular. Hierarquia clara: chamada principal maior que informações secundárias. Sem elementos que poluam o foco.
Como usar: cole o prompt no Gemini com as variáveis preenchidas, sem anexar foto. Peça variações de layout se a primeira não agradar. Depois adicione o logo antes de publicar.
```

### Prompt 2: encarte de ofertas da semana
Use para criar uma peça com múltiplos produtos e preços para o grupo de WhatsApp ou os stories.

```
Papel: você é um designer gráfico especializado em encartes promocionais para varejo.
Contexto: tenho um [TIPO DE NEGÓCIO, ex: mercadinho de bairro] e quero um encarte semanal com as principais ofertas.
Tarefa: crie um encarte com cabeçalho com o nome [NOME DA LOJA], os produtos e preços em grade organizada: [LISTE OS PRODUTOS E PREÇOS], cores [INFORME AS CORES], preços em destaque com tipografia grande. Rodapé com a frase [FRASE DE RODAPÉ, ex: "Ofertas válidas de segunda a sábado"]. Formato vertical 9:16, para story de WhatsApp.
Variáveis: [NOME DA LOJA], [LISTA DE PRODUTOS E PREÇOS], [CORES], [FRASE DE RODAPÉ].
Regras do resultado: os preços devem ser os maiores elementos visuais, depois do cabeçalho. Máximo 8 produtos por encarte para não poluir. Sem texto inventado além do fornecido.
Como usar: cole o prompt preenchido no Gemini. Se tiver mais de 8 produtos, divida em dois encartes. Envie no grupo de clientes antes do pico de compras.
```

### Prompt 3: post de antes e depois
Use para mostrar o resultado de um serviço, comparando a situação anterior com o resultado final.

Regra obrigatória: só use foto de cliente com autorização por escrito. Sem autorização, use resultado do próprio negócio ou de demonstração.

```
Papel: você é um designer de conteúdo para redes sociais.
Contexto: quero criar um post de antes e depois para mostrar o resultado de [DESCREVA O PROCEDIMENTO OU SERVIÇO, ex: limpeza de fachada comercial, design de sobrancelha, reforma de sofá].
Tarefa: monte um layout com duas imagens lado a lado, rótulo "antes" à esquerda e "depois" à direita, espaço no canto inferior para o logo, e a frase de resultado [INFORME EM 1 LINHA, ex: "De opaco a brilhante em 2 horas"] em destaque abaixo das fotos. Cores [INFORME AS CORES DA MARCA]. Formato quadrado 1:1.
Variáveis: [PROCEDIMENTO OU SERVIÇO], [FRASE DE RESULTADO], [CORES DA MARCA].
Regras do resultado: os rótulos "antes" e "depois" visíveis mas discretos. A frase de resultado é o segundo elemento de maior destaque, depois das imagens. Sem texto inventado.
Como usar: gere o layout no Gemini sem as fotos reais. Depois insira as fotos reais nos espaços indicados e adicione o logo. Lembre: só publique foto de cliente com autorização escrita.
```

---

## Guia 3: Conteúdo pro Instagram sem travar

- **slug:** `conteudo-para-instagram`
- **Etiquetas:** Ferramentas: Muse, Claude, ChatGPT, Gemini · Profissões: todas · Funções: Marketing & Conteúdo
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 4
- **descricao (card):** Resolve o bloqueio de não saber o que postar: gera pauta do mês, legendas prontas, roteiro de Reels e respostas de DM em minutos.
- **gancho:** Passo mais tempo pensando no que postar do que realmente postando. Isso acabou · COMENTA CONTEUDO
- **palavra_chave:** CONTEUDO

### Abertura
A maioria dos donos de negócio não para de postar por preguiça: para por bloqueio. Abre o aplicativo, olha a tela em branco e fecha. O problema não é criatividade, é processo. Quando você tem uma pauta decidida, uma estrutura de legenda e um roteiro de Reels para seguir, o trabalho vira execução em vez de invenção. O ChatGPT resolve essa parte operacional: você descreve o negócio e o público, e ele entrega o material estruturado. Para quem já usa o Instagram pelo celular, o Muse (agente de IA da Meta) é uma alternativa que age direto dentro do aplicativo, sem precisar sair para outra ferramenta.

### Prompt 1: pauta do mês
Use no início de cada mês para planejar o que postar antes de abrir o aplicativo.

```
Papel: você é um estrategista de conteúdo para redes sociais de pequenos negócios.
Contexto: meu negócio é [DESCREVA O NEGÓCIO, ex: salão de beleza feminino em bairro residencial], meu público principal é [DESCREVA O PÚBLICO, ex: mulheres de 30 a 50 anos que moram perto e valorizam praticidade].
Tarefa: monte uma pauta de 20 postagens para o Instagram cobrindo um mês. Para cada uma, indique: tema, formato (post estático, Reels ou story), gancho para a primeira linha da legenda e CTA. Distribua entre: bastidores do negócio (4), dicas práticas do setor (6), prova social ou resultado (4), conteúdo de relacionamento (3) e divulgação direta de serviço ou produto (3).
Variáveis: [NEGÓCIO], [PÚBLICO].
Regras do resultado: os ganchos devem ser diretos e específicos, não genéricos. CTAs variados: não repita o mesmo em posts seguidos. Nenhum conteúdo que exija dados que eu não forneci.
Como usar: cole no ChatGPT com as variáveis preenchidas. Depois escolha os 20 que fazem mais sentido pra você e distribua na semana.
```

### Prompt 2: cinco legendas de uma ideia
Use quando tiver um tema mas não souber como desenvolver a legenda.

```
Papel: você é um redator de redes sociais para pequenos negócios.
Contexto: quero legendas para o Instagram sobre [INFORME O TEMA]. Meu negócio é [TIPO DE NEGÓCIO]. Tom da comunicação: [INFORME O TOM, ex: próximo e direto, sem termos técnicos].
Tarefa: escreva 5 versões de legenda sobre esse tema. Cada uma com: gancho forte na primeira linha (máximo 10 palavras), desenvolvimento em 3 frases e um CTA na última linha. Ao final de cada, sugira 5 hashtags locais ou de nicho relevantes.
Variáveis: [TEMA], [TIPO DE NEGÓCIO], [TOM].
Regras do resultado: o gancho de cada legenda diferente dos demais. Sem abertura com "você sabia que" ou "olá, amigos". Sem promessa de resultado que eu não possa garantir. Hashtags específicas, não genéricas.
Como usar: cole no ChatGPT preenchido. Das 5, escolha a que soa mais como você e ajuste uma palavra ou outra para ficar no seu vocabulário.
```

### Prompt 3: roteiro de Reels com gancho
Use para criar um Reels de até 30 segundos com estrutura clara de o que falar e o que mostrar.

```
Papel: você é um roteirista de vídeos curtos para redes sociais de pequenos negócios.
Contexto: quero fazer um Reels de até 30 segundos para o Instagram do meu [TIPO DE NEGÓCIO] sobre [TEMA DO VÍDEO].
Tarefa: escreva um roteiro em três blocos com o tempo de cada: 1) gancho nos primeiros 3 segundos, que faça quem está passando o dedo parar, 2) desenvolvimento em até 20 segundos, dividido em 3 partes curtas, 3) CTA nos últimos 7 segundos. Para cada bloco, indique: o que falar (texto narrado ou legenda) e o que mostrar na tela.
Variáveis: [TIPO DE NEGÓCIO], [TEMA DO VÍDEO].
Regras do resultado: o gancho não pode começar com a apresentação do negócio. O desenvolvimento deve ser concreto: mostrar processo, não descrever em abstrato. O CTA deve ser uma ação simples.
Como usar: cole no ChatGPT preenchido. Leia o roteiro em voz alta antes de gravar: se travar em alguma parte, peça uma versão mais curta daquele bloco.
```

### Prompt 4: respostas prontas para comentários e DM
Use para ter um banco de respostas rápidas sem soar robótico ou vago.

```
Papel: você é um especialista em atendimento por redes sociais para pequenos negócios.
Contexto: meu negócio é [TIPO DE NEGÓCIO]. As perguntas mais comuns que recebo nos comentários e no direct são sobre: preço, horário, formas de pagamento, se atendo por plano ou convênio, e como agendar.
Tarefa: crie 10 respostas prontas, curtas e diretas, para essas perguntas frequentes. Cada resposta com no máximo 3 linhas, tom próximo sem ser informal demais, terminando com a indicação de um próximo passo claro.
Variáveis: [TIPO DE NEGÓCIO], [liste as perguntas frequentes do seu negócio no lugar das de cima].
Regras do resultado: sem respostas genéricas que sirvam para qualquer negócio. Sem inventar informação de preço, horário ou política que eu não forneci. Use "[VALOR]" e "[HORÁRIO]" como marcadores onde eu precisar preencher depois.
Como usar: cole no ChatGPT preenchido. Salve as respostas no bloco de notas do celular e adapte os marcadores com os dados reais antes de usar.
```

---

## Guia 4: Cardápio e delivery que fecham mais pedidos

- **slug:** `cardapio-e-delivery`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME · Funções: Marketing & Conteúdo, Comercial & Atendimento
- **Pílulas:** Nível: para começar · Tempo: ~10 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Melhora os títulos e descrições do cardápio no app de delivery e no balcão para gerar mais pedidos sem mudar o prato.
- **gancho:** O prato é o mesmo. A descrição mudou. Os pedidos aumentaram · COMENTA CARDAPIO
- **palavra_chave:** CARDAPIO

### Abertura
No app de delivery, o cliente decide em segundos. Ele lê o título, passa o olho na descrição e ou clica ou rola para o próximo. Cardápios com nomes genéricos como "Frango grelhado" perdem para concorrentes com descrições que fazem a pessoa sentir o sabor antes de pedir. A diferença não está no prato: está na palavra. Uma boa descrição destaca o ingrediente que justifica o preço, usa o vocabulário de quem está com fome e combina com o que as pessoas buscam dentro da categoria. Os dois prompts abaixo resolvem os dois contextos mais comuns: o app de delivery e o cardápio físico ou digital.

### Prompt 1: títulos e descrições para app de delivery
Use para reescrever os itens do cardápio no iFood, Rappi ou qualquer app de delivery.

```
Papel: você é um especialista em texto de cardápios de delivery.
Contexto: tenho um [TIPO DE ESTABELECIMENTO, ex: hamburgueria artesanal] e meu cardápio no app está com títulos e descrições genéricos.
Tarefa: para o prato [NOME ATUAL DO PRATO], escreva 5 opções de título e, para cada título, uma descrição de até 2 linhas. Os títulos devem usar palavras que quem está com fome digita na busca da categoria [INFORME A CATEGORIA, ex: hambúrguer artesanal, prato executivo, açaí]. As descrições destacam o que há de mais apetitoso no prato.
Variáveis: [TIPO DE ESTABELECIMENTO], [NOME ATUAL DO PRATO], [CATEGORIA NO APP], [DESCREVA OS INGREDIENTES PRINCIPAIS].
Regras do resultado: sem adjetivos vagos como "delicioso" ou "especial" que não dizem nada. Sem informação que não foi fornecida sobre o prato. Títulos com no máximo 5 palavras. Descrições com no máximo 25 palavras.
Como usar: cole no ChatGPT com as variáveis preenchidas. Repita para cada prato. Depois compare os 5 títulos e escolha o que melhor combina com o seu público.
```

### Prompt 2: descrições curtas para cardápio físico ou digital
Use para reescrever as descrições do cardápio impresso, do link de bio ou do cardápio digital no WhatsApp.

```
Papel: você é um redator especializado em cardápios de restaurantes e lancherias.
Contexto: tenho um [TIPO DE ESTABELECIMENTO] e quero reescrever as descrições dos pratos para o cardápio [INFORME O CANAL: impresso, PDF, link digital ou WhatsApp]. As descrições atuais são longas ou sem apelo.
Tarefa: reescreva as descrições dos pratos com no máximo 15 palavras cada, destacando 1 ingrediente por prato. Pratos: [LISTE OS PRATOS COM O INGREDIENTE A DESTACAR EM CADA UM, ex: Risoto de camarão, destaque: camarão grelhado na manteiga].
Variáveis: [TIPO DE ESTABELECIMENTO], [CANAL], [LISTA DE PRATOS COM INGREDIENTE DE DESTAQUE].
Regras do resultado: cada descrição com exatamente 1 ingrediente em destaque. Sem superlativo: nem "o melhor", nem "único". As 15 palavras devem fazer o leitor sentir o prato, não só descrevê-lo.
Como usar: cole no ChatGPT com a lista preenchida. Revise cada descrição para garantir que está no vocabulário do seu público. Se o prato tiver restrição relevante (sem glúten, vegano), adicione essa informação manualmente depois.
```

## Guia 5: Follow-up, retorno e satisfação do cliente

- **slug:** `pos-atendimento-follow-up-e-retorno`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME, Prestadores de serviço, Médicos e clínicas · Funções: Comercial & Atendimento
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 4
- **descricao (card):** O cliente recebeu o orçamento e sumiu, ou comprou uma vez e não voltou. Aqui estão as mensagens que trazem ele de volta sem parecer insistência.
- **gancho:** A maior parte do dinheiro que você perde não é na primeira conversa, é no silêncio depois dela. · COMENTA RETORNO
- **palavra_chave:** RETORNO

### Abertura
A conta que não fecha quase nunca é por causa do preço. É por causa do silêncio. O cliente pede o orçamento, você manda, e os dois ficam esperando o outro falar. Quem retoma a conversa primeiro, sem pressionar, fica com o trabalho. O mesmo vale pra quem já comprou uma vez: ele não volta porque esqueceu de você, não porque ficou insatisfeito. Os quatro prompts abaixo montam as mensagens desses três momentos: o orçamento que ficou no ar, o cliente que não recompra, e a pesquisa que te diz se ele voltaria. Você preenche os colchetes e manda. Não é para soar automático, é para soar como alguém que lembrou dele.

### Prompt 1: a sequência de follow-up do orçamento que ficou no ar
Use quando mandou um orçamento e o cliente não respondeu.

```
Papel: você é o assistente de atendimento de um negócio de [RAMO, ex: marcenaria sob medida].
Contexto: um cliente pediu orçamento de [O QUE FOI ORÇADO, ex: um armário planejado] no valor de [VALOR, ex: R$ 4.200], recebeu a proposta há [QUANTOS DIAS, ex: 4 dias] e não respondeu. Ele não é inimigo, só está ocupado ou em dúvida.
Tarefa: escreva uma sequência de 4 mensagens de WhatsApp pra retomar a conversa, uma pra cada momento: dia 2, dia 5, dia 10 e dia 20. Cada mensagem com um ângulo diferente: a primeira retoma e se coloca à disposição, a segunda traz uma informação útil sobre o produto, a terceira pergunta de forma direta se faz sentido seguir, a quarta encerra com elegância deixando a porta aberta.
Variáveis: [RAMO], [O QUE FOI ORÇADO], [VALOR], [QUANTOS DIAS], [SEU NOME].
Regras do resultado: cada mensagem com no máximo 4 linhas. Tom de quem está ajudando, não de quem está cobrando. Nunca repita a pergunta anterior. Não invente desconto nem prazo que eu não passei. Não use a palavra urgente nem crie falsa escassez.
Como usar: cole no ChatGPT, preencha os colchetes, e mande uma mensagem por vez nos dias indicados. Se o cliente responder, pare a sequência.
```

### Prompt 2: o fluxo de pós-atendimento pra quem comprou e some
Use pra transformar uma compra em recompra. Serve pra quem oferece algo que o cliente precisa de novo depois de um tempo.

```
Papel: você é o assistente de relacionamento de um negócio de [RAMO].
Contexto: um cliente contratou [O QUE, ex: um pacote de 10 sessões] e costuma precisar de novo a cada [INTERVALO, ex: 2 meses]. Quero reaparecer no momento certo, sem parecer que só quero fechar de novo.
Tarefa: escreva 3 mensagens de WhatsApp. Mensagem 1, logo após a compra: agradecimento mais uma dica de como aproveitar melhor o que ele contratou. Mensagem 2, na metade do intervalo: um check-in genuíno perguntando como está indo. Mensagem 3, perto da hora de voltar: o convite pra retornar, no timing certo.
Variáveis: [RAMO], [O QUE], [INTERVALO], [SEU NOME].
Regras do resultado: tom de alguém que lembra do cliente, não de robô de cobrança. Cada mensagem curta, no máximo 4 linhas. A dica da mensagem 1 tem que ser real e útil, não genérica. Não prometa resultado que eu não garanti.
Como usar: cole no ChatGPT, preencha os colchetes, e programe as 3 mensagens nos momentos certos a partir da data da compra.
```

### Prompt 3: as mensagens de retorno e reativação
Use pra reativar quem sumiu faz tempo e pra marcar as datas que fazem o cliente voltar.

```
Papel: você é o assistente de relacionamento de um negócio de [RAMO, ex: salão de beleza].
Contexto: tenho clientes que costumam voltar a cada [INTERVALO, ex: 4 semanas] mas alguns somem. Quero 3 mensagens prontas pra reativar sem parecer desespero.
Tarefa: escreva 3 mensagens de WhatsApp curtas e calorosas: 1) lembrete de retorno quando passou do intervalo normal, 2) mensagem de aniversário com um mimo simples, 3) um "sentimos sua falta" pra quem não volta há muito tempo.
Variáveis: [RAMO], [INTERVALO], [MIMO DE ANIVERSÁRIO, ex: 10% no próximo serviço], [SEU NOME].
Regras do resultado: no máximo 3 linhas cada. Tom caloroso, de pessoa, não de sistema. Só ofereça o mimo que eu passei na variável, não invente. Nada de culpa no cliente por ter sumido.
Como usar: cole no ChatGPT, preencha, e use cada mensagem no gatilho certo: a de retorno quando passar do intervalo, a de aniversário na data, a de saudade depois de um tempo longo sem contato.
```

### Prompt 4: a pesquisa de satisfação e a leitura dela
Use pra medir, em uma pergunta, se o cliente recomendaria você, e depois pra entender o que as respostas estão dizendo.

```
Papel: você é o assistente de um negócio de [RAMO] e também um analista que lê respostas de clientes.
Contexto: quero medir satisfação de forma simples, uns dias depois do atendimento, e depois entender o padrão das respostas sem ler uma por uma.
Tarefa, parte 1: escreva uma mensagem de WhatsApp pra mandar [QUANTOS DIAS, ex: 3 dias] após a compra de [O QUE], pedindo uma nota de 0 a 10 pra "o quanto você recomendaria a gente" e uma pergunta aberta curta.
Tarefa, parte 2: quando eu colar as respostas aqui, agrupe por tema, diga os 3 pontos mais citados, separe elogio de reclamação, e sugira 1 ação pra cada reclamação.
Variáveis: [RAMO], [O QUE], [QUANTOS DIAS], e depois [COLAR AS RESPOSTAS].
Regras do resultado: a mensagem com no máximo 3 linhas, tom gentil. Na análise, não invente resposta que não está no que eu colei, não suavize reclamação, e seja concreto na ação.
Como usar: cole no ChatGPT, mande a mensagem da parte 1 pros clientes, junte as respostas e cole de volta pedindo a parte 2.
```

---

## Guia 6: Quebrar objeção e defender o preço

- **slug:** `quebrar-objecao-e-defender-preco`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME, Prestadores de serviço, Engenheiros · Funções: Comercial & Atendimento
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Quando o cliente diz que está caro, a reação errada é baixar o preço. Aqui estão respostas prontas para defender o valor sem pressionar e um mapa das objeções do seu ramo.
- **gancho:** O cliente disse que está caro. Baixar o preço é o pior que você pode fazer. · COMENTA OBJECAO
- **palavra_chave:** OBJECAO

### Abertura
Quando o cliente diz que está caro, o problema quase nunca é o número. É que ele ainda não entendeu o que está contratando. A objeção de preço aparece quando o valor não ficou claro antes do preço chegar. Baixar o preço na hora resolve um negócio e ensina o cliente a pechinchar toda vez. A saída mais inteligente é responder de um ângulo diferente: mostrar o que está incluído, o que ele evita contratando bem, ou o que acontece quando o custo vira problema depois. Os dois prompts abaixo entregam respostas prontas para defender o preço com calma e listar as objeções mais comuns do seu ramo antes que elas apareçam.

### Prompt 1: defender o preço sem baixá-lo
Use quando o cliente responder que o valor está acima do que esperava.

```
Papel: você é o assistente de atendimento de um negócio de [RAMO, ex: instalação de ar-condicionado].
Contexto: um cliente recebeu o orçamento de [PRODUTO OU SERVIÇO ORÇADO] no valor de [VALOR] e respondeu que está caro.
Tarefa: escreva 3 respostas diferentes para WhatsApp, cada uma com um ângulo distinto para defender o preço sem reduzir o valor cobrado. Ângulo 1: detalhar o que está incluído. Ângulo 2: mostrar o custo de não resolver bem agora. Ângulo 3: comparar com o resultado que o cliente quer, não com o preço do concorrente.
Variáveis: [RAMO], [PRODUTO OU SERVIÇO ORÇADO], [VALOR], [SEU NOME].
Regras do resultado: cada resposta em no máximo 5 linhas, tom calmo e confiante, sem falsa promessa, sem desconto inventado, sem atacar concorrente.
Como usar: cole no ChatGPT ou no Claude, preencha as variáveis e escolha a resposta mais próxima do seu jeito de falar. Ajuste uma palavra ou outra para soar como você.
```

### Prompt 2: mapa de objeções do seu ramo
Use antes de qualquer conversa comercial, para chegar preparado para o que o cliente vai questionar.

```
Papel: você é um consultor comercial com experiência em pequenos negócios do ramo de [RAMO, ex: nutrição clínica, reforma de imóveis, contabilidade].
Contexto: quero me preparar para responder objeções antes que o cliente diga não.
Tarefa: liste as 8 objeções mais comuns de um cliente de [RAMO] antes de fechar. Para cada objeção, escreva uma resposta de WhatsApp de 2 a 3 linhas que contorne sem pressionar e sem fazer promessa que não pode ser cumprida. Entregue em tabela de duas colunas: objeção e resposta.
Variáveis: [RAMO], [SEU NOME].
Regras do resultado: linguagem direta, sem jargão, sem forçar decisão, sem desconto fictício, sem frase do tipo "não perca essa oportunidade".
Como usar: cole no ChatGPT ou no Claude, substitua [RAMO] e guarde a tabela. Use as respostas como rascunho, ajuste para o seu tom e tenha à mão quando a conversa começar.
```

---

## Guia 7: Atender e qualificar o cliente no WhatsApp

- **slug:** `atender-e-qualificar-no-whatsapp`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME, Prestadores de serviço · Funções: Comercial & Atendimento
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Descobrir o que o cliente precisa, se tem orçamento e quando quer fechar, sem parecer interrogatório. Dois roteiros prontos para qualificar pelo WhatsApp.
- **gancho:** Você atende todo mundo igual e gasta tempo com quem não está pronto pra fechar. Isso muda aqui. · COMENTA LEAD
- **palavra_chave:** LEAD

### Abertura
Atender bem no WhatsApp não é só responder rápido. É descobrir, nas primeiras mensagens, se aquela pessoa tem o problema que você resolve, se tem orçamento para isso e se está pronta para decidir. Sem essas informações, você passa horas descrevendo o serviço para alguém que não vai contratar. A qualificação não precisa parecer um formulário. Feita certo, parece uma conversa. Os dois roteiros abaixo ajudam a descobrir o que o cliente precisa sem ser invasivo, e resumem o que ficou levantado para você não perder o fio.

### Prompt 1: roteiro de descoberta pelo WhatsApp
Use no primeiro contato, quando o cliente chega sem dizer exatamente o que quer.

```
Papel: você é o assistente de atendimento de um negócio de [RAMO, ex: assessoria financeira pessoal].
Contexto: um novo cliente entrou em contato pelo WhatsApp. Você ainda não sabe o que ele precisa, o prazo, quanto pode investir, nem onde está.
Tarefa: monte um roteiro de conversa para descobrir, de forma natural e informal: 1) o que o cliente quer resolver, 2) o prazo que ele tem em mente, 3) a faixa de investimento, 4) a cidade ou região. Nunca passe preço final nesta etapa. Ao fim, gere um resumo do contato em 3 linhas com as respostas coletadas.
Variáveis: [RAMO], [SEU NOME].
Regras do resultado: máximo 4 perguntas, uma por mensagem, linguagem informal mas profissional, sem parecer formulário, sem pressionar para fechar.
Como usar: cole no ChatGPT ou no Claude com as variáveis preenchidas. Use o roteiro como guia, não como script engessado. Adapte conforme a conversa for.
```

### Prompt 2: qualificação pelo modelo BANT em conversa informal
Use quando já sabe o que o cliente quer e precisa entender se ele está pronto para avançar.

```
Papel: você é consultor de atendimento de um negócio de [RAMO, ex: clínica de estética, escritório de advocacia, loja de móveis planejados].
Contexto: o cliente já demonstrou interesse em [PRODUTO OU SERVIÇO]. Quero qualificá-lo pelo modelo BANT, que avalia necessidade, orçamento, autoridade para decidir e prazo, sem transformar o atendimento em entrevista formal.
Tarefa: escreva um roteiro de qualificação com no máximo 4 perguntas, uma por mensagem, em tom informal. Cada pergunta levanta um critério BANT sem usar o termo técnico. Ao fim, classifique o contato como QUENTE, MORNO ou FRIO, com um critério objetivo para cada nível.
Variáveis: [RAMO], [PRODUTO OU SERVIÇO], [SEU NOME].
Regras do resultado: perguntas curtas, linguagem de conversa, sem pressão, sem oferecer preço ainda. A classificação final em uma linha por nível.
Como usar: cole no Claude ou no ChatGPT com as variáveis preenchidas. Aplique as perguntas uma por vez. Registre as respostas e use a classificação para priorizar cada contato.
```

---

## Guia 8: Proposta comercial que fecha

- **slug:** `proposta-comercial-que-fecha`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME, Prestadores de serviço · Funções: Comercial & Atendimento
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Uma proposta que mostra o problema do cliente, o que você entrega e o próximo passo fecha mais do que PDF com tabela de preço. A estrutura completa e a mensagem de envio.
- **gancho:** Proposta sem contexto é só uma lista de preço. Veja como montar uma que convence antes de o cliente abrir. · COMENTA PROPOSTA
- **palavra_chave:** PROPOSTA

### Abertura
A maioria das propostas falha porque começa pelo preço. O cliente abre o documento, vê o número e fecha. Não leu o diagnóstico, não entendeu o que está incluído, não viu o prazo nem o próximo passo. Uma proposta que funciona começa pelo problema do cliente, mostra que você entendeu a situação, descreve o que vai entregar e só então apresenta o investimento. O primeiro prompt gera essa estrutura completa. Para montar o visual, dá pra usar uma ferramenta de apresentação que transforma texto em slides, como o Gamma. O segundo prompt gera a mensagem curta de WhatsApp para acompanhar o envio.

### Prompt 1: estrutura completa da proposta
Use para gerar o conteúdo de texto da proposta antes de montar o visual.

```
Papel: você é um consultor de comunicação comercial especializado em propostas para pequenos negócios.
Contexto: preciso redigir uma proposta para o cliente [NOME DO CLIENTE], do ramo de [RAMO DO CLIENTE]. Problema relatado: [DESCREVA O PROBLEMA]. Solução que vou entregar: [DESCREVA A SOLUÇÃO]. Entregáveis: [LISTE]. Prazo: [PRAZO]. Investimento total: [VALOR].
Tarefa: estruture uma proposta com: capa com nome do cliente e data, diagnóstico do problema em 3 a 5 linhas, solução proposta em até 5 linhas, lista de entregáveis, prazo, investimento destacado e próximos passos com instrução clara de como o cliente avança.
Variáveis: [NOME DO CLIENTE], [RAMO DO CLIENTE], [PROBLEMA], [SOLUÇÃO], [ENTREGÁVEIS], [PRAZO], [VALOR], [SEU NOME].
Regras do resultado: linguagem direta, sem jargão, sem promessa que não pode ser cumprida, investimento apresentado como total primeiro, sem condições inventadas.
Como usar: cole no ChatGPT ou no Gemini e preencha as variáveis. Com o texto, abra uma ferramenta de apresentação como o Gamma, cole o conteúdo e peça para montar os slides. Revise antes de enviar.
```

### Prompt 2: mensagem curta de envio no WhatsApp
Use para acompanhar o envio da proposta e preparar o cliente para o que vai ler.

```
Papel: você é o assistente de atendimento de um negócio de [RAMO, ex: consultoria de marketing, serviços de TI].
Contexto: acabo de enviar a proposta para [NOME DO CLIENTE] referente a [O QUE FOI ORÇADO]. O documento tem diagnóstico, solução, entregáveis e investimento.
Tarefa: escreva uma mensagem de WhatsApp de no máximo 5 linhas para acompanhar o envio: informe que a proposta foi enviada, destaque em uma frase o que o cliente vai encontrar, e indique um próximo passo claro, como um horário para conversar ou uma data para o retorno.
Variáveis: [RAMO], [NOME DO CLIENTE], [O QUE FOI ORÇADO], [PRÓXIMO PASSO, ex: "posso conversar sexta às 10h"], [SEU NOME].
Regras do resultado: tom próximo, sem forçar resposta, sem falsa urgência, próximo passo que soe como convite, não como pressão.
Como usar: cole no ChatGPT ou no Claude, ajuste para o seu tom e envie junto com o arquivo da proposta.
```

---

## Guia 9: Confirmação e lembrete que derruba a falta

- **slug:** `confirmacao-e-lembrete-contra-falta`
- **Etiquetas:** Ferramentas: Muse, Claude, ChatGPT, Gemini · Profissões: Médicos e clínicas, Prestadores de serviço, Empresários e donos de PME · Funções: Comercial & Atendimento, Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~10 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Falta sem aviso é prejuízo direto. Dois lembretes bem escritos, enviados na hora certa, eliminam a maior parte das ausências.
- **gancho:** O cliente marcou e não apareceu. Isso tem solução com duas mensagens. · COMENTA AGENDA
- **palavra_chave:** AGENDA

### Abertura
A falta sem aviso custa tempo, custa dinheiro e às vezes impede que outro cliente ocupe aquele horário. O problema quase nunca é descaso: o cliente esqueceu. Um lembrete 24 horas antes, pedindo confirmação, e um segundo aviso 2 horas antes resolvem a maior parte dos casos. A mensagem precisa ser curta, incluir os dados práticos (data, hora, endereço ou link, como remarcar) e pedir uma resposta simples. Os dois prompts abaixo geram essas mensagens para qualquer tipo de serviço com agendamento. Se você usa o Muse, ele pode disparar lembretes direto pela agenda.

### Prompt 1: confirmação completa 24h antes
Use para gerar a mensagem que pede confirmação no dia anterior ao atendimento.

```
Papel: você é o assistente de agendamento de um negócio de [RAMO, ex: clínica de fisioterapia, barbearia, consultoria jurídica].
Contexto: o cliente [NOME DO CLIENTE] tem um agendamento de [SERVIÇO] marcado para [DIA] às [HORA]. O atendimento será [presencial no endereço: ENDEREÇO / por videochamada pelo link: LINK].
Tarefa: escreva uma mensagem de WhatsApp de confirmação para enviar 24 horas antes, com: saudação pelo nome, data e hora, local ou link, instrução de como remarcar caso não possa comparecer, e pedido de confirmação respondendo SIM.
Variáveis: [RAMO], [NOME DO CLIENTE], [SERVIÇO], [DIA], [HORA], [ENDEREÇO OU LINK], [COMO REMARCAR], [SEU NOME OU NOME DO NEGÓCIO].
Regras do resultado: máximo 6 linhas, tom acolhedor e profissional, sem pressionar, sem ameaçar cobrança por falta.
Como usar: cole no Claude ou no ChatGPT e preencha as variáveis. Se você usa o Muse como agenda, configure um lembrete automático para esse horário e cole a mensagem no campo de notificação.
```

### Prompt 2: sequência de dois lembretes, 24h e 2h antes
Use quando quiser os dois momentos de lembrete com um único prompt.

```
Papel: você é o assistente de agendamento de um negócio de [RAMO].
Contexto: preciso de dois lembretes para o cliente [NOME DO CLIENTE], com agendamento de [SERVIÇO] em [DIA] às [HORA], no local ou link [ENDEREÇO OU LINK].
Tarefa: escreva duas mensagens de WhatsApp. Mensagem 1, enviada 24h antes: pede confirmação respondendo SIM e orienta como remarcar. Mensagem 2, enviada 2h antes: lembrete final curto, sem pedir confirmação de novo, só reforçando o compromisso e os dados.
Variáveis: [RAMO], [NOME DO CLIENTE], [SERVIÇO], [DIA], [HORA], [ENDEREÇO OU LINK], [SEU NOME OU NOME DO NEGÓCIO].
Regras do resultado: mensagem 1 com no máximo 6 linhas, mensagem 2 com no máximo 3 linhas, tom acolhedor, sem repetir a mesma frase, sem ameaça implícita de cancelamento.
Como usar: cole no Claude ou no ChatGPT e preencha. Envie cada mensagem no horário indicado. Se você usa o Muse, ele pode disparar esses lembretes quando o agendamento está na agenda.
```

---

## Guia 10: Funil e CRM do seu jeito

- **slug:** `funil-e-crm-do-seu-jeito`
- **Etiquetas:** Ferramentas: Claude, Lovable · Profissões: Empresários e donos de PME, Prestadores de serviço · Funções: Comercial & Atendimento
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Sem funil definido, você não sabe onde cada cliente está nem o que fazer a seguir. Desenhe as etapas certas e monte um CRM simples sem pagar software.
- **gancho:** Se você não sabe onde cada cliente está no processo, está perdendo negócio todo dia. · COMENTA FUNIL
- **palavra_chave:** FUNIL

### Abertura
Funil não é ferramenta cara. É uma lista de etapas que o cliente percorre desde o primeiro contato até fechar, com um critério claro de quando ele avança de uma fase para a próxima. Sem isso, cada contato vira improviso. Com isso, você sabe o que falar, quando falar e quem está pronto para avançar. O primeiro prompt ajuda a desenhar essas etapas com o Claude, em tabela, ajustadas ao seu ramo. O segundo usa o Lovable para montar um CRM visual simples, onde você arrasta o cliente de uma etapa para outra, sem pagar por ferramenta, direto no navegador ou no celular.

### Prompt 1: desenhar as etapas do funil com o Claude
Use para definir o funil antes de colocar qualquer ferramenta em prática.

```
Papel: você é um consultor de processos comerciais com experiência em pequenos negócios.
Contexto: sou dono de um negócio de [RAMO, ex: consultoria de RH, loja de decoração, clínica veterinária]. Ticket médio [TICKET MÉDIO]. Os clientes chegam por [COMO CHEGAM, ex: indicação, Instagram, busca no Google].
Tarefa: liste as etapas de funil ideais para o meu tipo de negócio. Para cada etapa: o nome, o que caracteriza um cliente nela e um critério objetivo de quando ele avança para a próxima. Em tabela de três colunas, máximo 7 etapas.
Variáveis: [RAMO], [TICKET MÉDIO], [COMO CHEGAM].
Regras do resultado: nomes de etapa simples, sem jargão de marketing, critérios mensuráveis, nada genérico demais.
Como usar: cole no Claude e preencha as variáveis. Revise se as etapas fazem sentido para o seu processo real e ajuste os nomes para o seu vocabulário antes de montar o CRM.
```

### Prompt 2: montar um CRM simples no Lovable
Use depois de ter as etapas definidas. Cole direto no Lovable para gerar o sistema.

```
Contexto: sou dono de um negócio de [RAMO] e preciso de um CRM simples para acompanhar meus contatos.
Tarefa: crie uma aplicação web simples com: 1) cadastro de cliente com os campos [LISTE OS CAMPOS, ex: nome, telefone, cidade, serviço de interesse], 2) funil com as etapas [LISTE AS ETAPAS, ex: primeiro contato, qualificação, proposta enviada, em negociação, fechado, perdido], 3) histórico de contato por cliente, com campo de texto e data, 4) arrastar o cliente entre etapas no estilo kanban, 5) interface funcional no celular.
Variáveis: [RAMO], [CAMPOS DO CADASTRO], [ETAPAS DO FUNIL].
Regras do resultado: interface limpa, sem funções desnecessárias, sem relatório complexo, foco em uso rápido.
Como usar: acesse o Lovable, crie um novo projeto e cole este prompt no campo de descrição. O Lovable gera o sistema funcionando. Ajuste o visual pedindo mudanças em linguagem natural.
```

---

## Guia 11: Robô de atendimento no WhatsApp, grátis da Meta

- **slug:** `robo-de-atendimento-no-whatsapp`
- **Etiquetas:** Ferramentas: todas · Profissões: Empresários e donos de PME, Prestadores de serviço, Médicos e clínicas · Funções: Comercial & Atendimento, Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** O WhatsApp Business da Meta tem respostas automáticas grátis, nativas no app. Aqui estão os prompts para configurar o atendimento do seu negócio sem pagar nada extra.
- **gancho:** Você não precisa de ferramenta paga para ter robô no WhatsApp. O app da Meta já tem isso. · COMENTA ROBO
- **palavra_chave:** ROBO

### Abertura
O WhatsApp Business, o app gratuito da Meta para empresas, já inclui respostas automáticas. Você configura uma mensagem de boas-vindas para quem entra em contato pela primeira vez, uma mensagem de ausência para fora do horário e respostas rápidas para as perguntas que chegam todo dia. Tudo sem pagar serviço externo, direto no aplicativo. O que a maioria não faz é pensar nas mensagens com cuidado antes de configurar. Os dois prompts abaixo ajudam a redigir o texto das suas respostas, para você colar nas configurações do app. Por isso a etiqueta de ferramenta é "todas": o robô é nativo, não é uma ferramenta externa.

### Prompt 1: FAQ do negócio para configurar no app
Use para gerar as respostas que resolvem as perguntas que chegam todo dia.

```
Papel: você é o assistente de atendimento de um negócio de [RAMO, ex: salão de beleza, escritório de contabilidade, oficina mecânica].
Contexto: vou configurar as respostas rápidas e a mensagem de boas-vindas no WhatsApp Business. Dados do negócio: horário [HORÁRIO], endereço ou cidade [ENDEREÇO OU CIDADE], formas de pagamento [PAGAMENTOS], prazo médio [PRAZO], produto ou serviço principal [PRODUTO PRINCIPAL].
Tarefa: escreva: 1) uma mensagem de boas-vindas para o primeiro contato (máximo 4 linhas), 2) uma mensagem de ausência para fora do horário (máximo 3 linhas), 3) cinco respostas rápidas cobrindo horário, localização, pagamento, prazo e como contratar ou agendar.
Variáveis: [RAMO], [HORÁRIO], [ENDEREÇO OU CIDADE], [PAGAMENTOS], [PRAZO], [PRODUTO PRINCIPAL], [SEU NOME OU NOME DO NEGÓCIO].
Regras do resultado: cada texto curto, tom educado sem ser formal, sem prometer o que não pode cumprir.
Como usar: gere os textos no ChatGPT ou no Claude com as variáveis preenchidas. Depois, no WhatsApp Business, vá em Configurações, Ferramentas de negócios, e configure cada texto no campo certo: Mensagem de saudação, Mensagem de ausência e Respostas rápidas. Nenhuma ferramenta externa é necessária.
```

### Prompt 2: robô que apresenta o negócio e confirma reserva ou agendamento
Use para montar um fluxo inicial que responde sobre o serviço e já coleta dados para agendar.

```
Papel: você é o assistente de atendimento de [NOME DO NEGÓCIO], um negócio de [RAMO].
Contexto: quero um fluxo de atendimento automático no WhatsApp Business para receber novos contatos, apresentar o que ofereço e confirmar reservas ou agendamentos sem responder manualmente cada mensagem inicial.
Tarefa: escreva as mensagens de um fluxo com três momentos: 1) primeira mensagem automática, com apresentação do negócio e convite para o cliente dizer o que precisa, 2) resposta para quem quer reservar ou agendar, pedindo nome, data e horário preferido e número de pessoas se aplicável, 3) resposta de dúvidas gerais, com endereço ou link, horário e como falar com um atendente humano.
Variáveis: [NOME DO NEGÓCIO], [RAMO], [O QUE OFERECE], [ENDEREÇO OU LINK], [HORÁRIO], [COMO FALAR COM ATENDENTE].
Regras do resultado: cada mensagem com no máximo 5 linhas, tom educado e direto, sem menu numerado artificial, sem forçar decisão imediata.
Como usar: gere os textos no Claude ou no ChatGPT. Configure cada mensagem nas Ferramentas de negócios do WhatsApp Business: a primeira como Mensagem de saudação e as demais como Respostas rápidas com atalhos de texto. Tudo dentro do app, sem custo adicional.
```

---

## Guia 12: Fluxo de caixa e decisão de dinheiro

- **slug:** `fluxo-de-caixa-e-decisao`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME, Contadores e financeiro · Funções: Financeiro & Gestão
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Projete o saldo das próximas semanas e simule o impacto de qualquer decisão financeira antes de tomá-la.
- **gancho:** O caixa aperta sempre no pior momento, mas dá pra enxergar com semanas de antecedência. · COMENTA CAIXA
- **palavra_chave:** CAIXA

### Abertura
Dono de pequeno negócio normalmente só descobre que o caixa vai apertar quando já apertou. A planilha existe, mas ninguém projeta o que está por vir. A IA não conhece seu negócio, mas processa o padrão de sazonalidade, faz a projeção semana a semana e ainda simula o que acontece se você contratar alguém, der um desconto grande ou parcelar uma compra. Dois prompts: um para projetar, outro para decidir com mais informação e menos chute. Aviso que vale para os dois: confira os números antes de agir, a IA pode errar conta.

### Prompt 1: projetar o caixa das próximas semanas
Use quando quiser enxergar com antecedência onde o caixa vai apertar.

```
Papel: você é um analista financeiro que trabalha com pequenas empresas e explica tudo em linguagem simples.
Contexto: anexei meu fluxo de caixa dos últimos [N] meses, com entradas, saídas e saldo final de cada período.
Tarefa: projete o saldo semana a semana para as próximas 12 semanas, considerando a sazonalidade que você identificar no histórico. Marque em vermelho as semanas em que o saldo projetado ficar abaixo de [R$ VALOR MÍNIMO]. Para cada semana marcada, sugira uma ação concreta: o que posso antecipar de recebimento ou adiar de pagamento.
Variáveis: [N MESES DE HISTÓRICO], [R$ VALOR MÍNIMO].
Regras do resultado: não invente valores que não estejam na planilha. Se o histórico for curto demais para identificar sazonalidade, diga isso. Apresente a projeção em tabela: semana, entradas previstas, saídas previstas, saldo.
Como usar: exporte o fluxo de caixa em CSV ou cole os dados no chat. Confira os números antes de tomar qualquer decisão, a IA pode errar cálculo.
```

### Prompt 2: simular uma decisão antes de tomar
Use antes de contratar, parcelar, dar desconto ou qualquer comprometimento financeiro relevante.

```
Papel: você é um analista financeiro especializado em fluxo de caixa de pequenas empresas.
Contexto: estou pensando em [DECISÃO, ex: contratar um funcionário, parcelar uma compra de R$ X, dar desconto de N% para fechar um contrato]. Faturamento médio mensal [R$], margem aproximada [N]%, saldo de caixa hoje [R$].
Tarefa: simule o impacto dessa decisão no caixa mês a mês pelos próximos 6 meses. Indique em qual mês o caixa fica mais pressionado, qual o saldo mínimo projetado e quais riscos eu posso estar subestimando.
Variáveis: [DECISÃO], [FATURAMENTO MENSAL], [MARGEM], [SALDO ATUAL], [CUSTO OU IMPACTO DA DECISÃO].
Regras do resultado: apresente em tabela mensal. Aponte pelo menos dois riscos que eu talvez não esteja considerando. Não invente número que eu não forneci. Se faltar informação, pergunte antes de calcular.
Como usar: cole no ChatGPT ou no Claude, preencha as variáveis e use o resultado como base de conversa com o seu contador, não como decisão final.
```

---

## Guia 13: Preço e margem certos

- **slug:** `preco-e-margem-certos`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME, Contadores e financeiro · Funções: Financeiro & Gestão
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 3
- **descricao (card):** Calcule preço com margem real, descubra quais produtos pagam as contas e quais estão te custando dinheiro.
- **gancho:** A maioria dos donos de negócio não sabe qual produto dá lucro de verdade. · COMENTA MARGEM
- **palavra_chave:** MARGEM

### Abertura
Preço no chute é dinheiro deixado na mesa, para cima ou para baixo. A maioria dos donos define preço olhando o concorrente e o próprio medo, não a própria conta. E quando tem vários produtos, ninguém sabe de verdade qual sustenta o negócio e qual consome energia sem retorno. Três prompts: o primeiro calcula o preço certo com a sua margem. O segundo ordena seus produtos do que mais lucra ao que mais sangra. O terceiro monta a Curva ABC e mostra onde concentrar esforço. Em todos, confira a conta antes de aplicar, a IA pode errar cálculo.

### Prompt 1: o preço com markup e margem real
Use quando for definir ou revisar o preço de um produto ou serviço.

```
Papel: você é um analista financeiro que explica conta para quem não é de exatas.
Contexto: quero definir o preço de [PRODUTO/SERVIÇO]. Custo direto [R$], custos fixos rateados [R$], margem desejada [N]%.
Tarefa: calcule o preço com markup, mostre a conta passo a passo e diga qual margem real sobra em cada cenário de desconto que eu costumo dar.
Variáveis: [PRODUTO/SERVIÇO], [CUSTO DIRETO], [CUSTO FIXO RATEADO], [MARGEM DESEJADA], [DESCONTO MÁXIMO QUE COSTUMO DAR].
Regras do resultado: mostre a conta, não só o número final. Não invente custo que eu não dei. Me avise se a margem ficar negativa em algum cenário de desconto.
Como usar: cole no ChatGPT e confira a conta antes de aplicar o preço. Se tiver dúvida sobre como ratear o fixo, pergunte ao seu contador.
```

### Prompt 2: margem de cada produto, do pior ao melhor
Use quando quiser saber quais produtos compensam e quais podem estar te prejudicando.

```
Papel: você é um analista financeiro que trabalha com precificação e mix de produtos em pequenas empresas.
Contexto: anexei uma planilha com as colunas: produto, preço, custo variável e rateio de custo fixo.
Tarefa: calcule a margem de contribuição e a margem líquida de cada produto. Ordene do menor para o maior. Para os três piores, diga se a recomendação é cortar, subir preço ou manter, com justificativa. Para os três melhores, diga se há espaço para crescer.
Variáveis: [PLANILHA COM PRODUTO, PREÇO, CUSTO VARIÁVEL, CUSTO FIXO RATEADO].
Regras do resultado: não invente número que não está na planilha. Mostre margem de contribuição e líquida separadas. Se algum dado estiver faltando ou inconsistente, aponte antes de calcular.
Como usar: exporte a planilha em CSV e cole ou anexe no chat. Confira os cálculos antes de decidir corte ou reajuste, a IA pode errar conta.
```

### Prompt 3: Curva ABC para saber onde focar
Use quando quiser descobrir quais itens geram a maior parte da receita e o que pode ser descontinuado.

```
Papel: você é um analista de mix de produtos com experiência em varejo e serviços para pequenas empresas.
Contexto: anexei o histórico de receita por produto do último ano.
Tarefa: monte a Curva ABC. Classe A: produtos que somam até 80% da receita total. Classe B: os próximos 15%. Classe C: o restante. Liste cada produto com sua classe, o percentual que representa e o acumulado. Depois diga: onde concentrar esforço de estoque e divulgação, o que da classe C considerar descontinuar, e se há produto da classe B com potencial de virar A.
Variáveis: [PLANILHA COM PRODUTO E RECEITA POR PERÍODO].
Regras do resultado: não invente receita. Mostre a tabela completa com a classe de cada item. Se o período for menor que 6 meses, sinalize que a amostra pode não representar a sazonalidade.
Como usar: cole ou anexe o histórico em CSV. Use o resultado como ponto de partida para conversa com a sua equipe, não como decisão isolada.
```

---

## Guia 14: Estoque e previsão de demanda

- **slug:** `estoque-e-previsao-de-demanda`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME · Funções: Financeiro & Gestão, Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Descubra o que vai faltar, o que está encalhado e quanto comprar antes de uma data importante.
- **gancho:** Estoque parado é dinheiro congelado. Estoque faltando é receita perdida. · COMENTA ESTOQUE
- **palavra_chave:** ESTOQUE

### Abertura
Comprar demais encalha e amarra capital. Comprar de menos perde receita e frustra cliente. A maioria dos pequenos negócios equilibra isso no instinto. A IA consegue pegar seu histórico de movimentação, calcular média por produto, identificar o que está em risco de faltar nas próximas semanas e apontar o que está parado tempo demais. No segundo prompt, ela projeta a demanda para uma data específica e diz quanto comprar levando em conta o prazo do fornecedor. Confira os números antes de fazer pedido, a IA pode errar cálculo.

### Prompt 1: o que falta e o que encalhou
Use para uma varredura rápida no estoque e priorizar o que precisa de atenção.

```
Papel: você é um analista de estoque com experiência em pequenos negócios de varejo e serviços.
Contexto: anexei o histórico de saídas por produto dos últimos [N] meses, com data e quantidade, e o estoque atual por produto.
Tarefa: calcule a média de saída semanal de cada produto. Com base nisso e no estoque atual, aponte os 5 produtos com maior risco de faltar nas próximas 2 semanas e os 5 com maior volume parado sem saída recente, sugerindo ação para cada grupo.
Variáveis: [HISTÓRICO DE SAÍDAS EM CSV], [ESTOQUE ATUAL POR PRODUTO], [N MESES DE HISTÓRICO].
Regras do resultado: não invente dado de estoque que eu não forneci. Se algum produto não tiver histórico suficiente, sinalize. Apresente os dois grupos em tabelas separadas com a justificativa.
Como usar: exporte o histórico do seu sistema em CSV e cole ou anexe. Confira os números antes de fazer o pedido ao fornecedor.
```

### Prompt 2: quanto comprar para uma data ou evento
Use antes de datas sazonais ou períodos de alta para evitar ruptura ou excesso.

```
Papel: você é um analista de demanda e compras com experiência em pequenas empresas com sazonalidade.
Contexto: anexei o histórico de saídas diárias de [PRODUTO] dos últimos 12 meses, e o estoque atual.
Tarefa: identifique o padrão sazonal desse produto. Projete a demanda semana a semana para o período de [DATA DE INÍCIO] a [DATA DE FIM]. Considerando que o fornecedor entrega em [N DIAS], diga a quantidade a pedir, a data limite para o pedido e se o histórico sugere risco de subestimativa nesse período.
Variáveis: [PRODUTO], [HISTÓRICO DE SAÍDAS EM CSV], [DATA DE INÍCIO], [DATA DE FIM], [PRAZO DE ENTREGA EM DIAS], [ESTOQUE ATUAL].
Regras do resultado: mostre a projeção em tabela semanal. Se o histórico não cobrir o mesmo período do ano anterior, sinalize a limitação. Não invente padrão sazonal sem base nos dados.
Como usar: cole ou anexe o histórico em CSV. Use a projeção como base de negociação com o fornecedor, não como número definitivo sem validação.
```

---

## Guia 15: Régua de cobrança sem constranger

- **slug:** `regua-de-cobranca`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME, Prestadores de serviço, Contadores e financeiro, Advogados · Funções: Financeiro & Gestão, Comercial & Atendimento
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 3
- **descricao (card):** Monte uma régua de cobrança completa para WhatsApp, do aviso antes do vencimento até o atraso, sem perder o cliente nem o valor.
- **gancho:** Cobrar é desconfortável, mas não cobrar é pior. · COMENTA COBRANCA
- **palavra_chave:** COBRANCA

### Abertura
A maioria dos pequenos negócios não cobra porque não sabe como fazer sem constranger. O resultado é inadimplência que podia ser evitada com uma mensagem no momento certo. Uma régua de cobrança bem feita começa antes do vencimento, tem o tom adequado para cada momento e nunca ameaça. Três prompts: o primeiro monta a régua completa do aviso preventivo ao atraso. O segundo prepara a resposta para quem promete pagar e não paga. O terceiro gera o lembrete de vencimento próximo, que resolve boa parte dos atrasos antes de acontecerem.

### Prompt 1: a régua completa de 5 mensagens
Use para montar de uma vez a sequência de cobranças para WhatsApp.

```
Papel: você é um especialista em comunicação de cobrança para pequenas empresas, com foco em preservar o relacionamento.
Contexto: preciso de uma régua de 5 mensagens de WhatsApp para cobrar um cliente, nos momentos: 3 dias antes do vencimento, no dia, 1 dia de atraso, 5 dias de atraso e 15 dias de atraso.
Tarefa: escreva as 5 mensagens adaptadas a cada momento, em tom [CORDIAL ou FIRME]. As do início mais leves, as do final mais diretas. Nunca ameace, não use linguagem jurídica pesada, não exponha o cliente.
Variáveis: [NOME DO CLIENTE], [VALOR], [DATA DE VENCIMENTO], [FORMA DE PAGAMENTO, ex: PIX, boleto], [TOM: CORDIAL ou FIRME].
Regras do resultado: cada mensagem em bloco separado com o título do momento. Cada mensagem cabe numa tela de celular. Sem ameaça, sem termos que soem como coação.
Como usar: cole no ChatGPT, preencha as variáveis e revise antes de enviar. Adapte o tom conforme o relacionamento com cada cliente.
```

### Prompt 2: a resposta para quem prometeu pagar e não pagou
Use quando o cliente já disse que ia pagar, não pagou, e você precisa retomar sem desgastar.

```
Papel: você é um especialista em comunicação de cobrança com foco em receber sem conflito.
Contexto: o cliente [NOME] disse em [DATA] que pagaria até [DATA PROMETIDA]. O pagamento não entrou. O valor é [R$]. Meu relacionamento com ele é [LONGO E BOM / RECENTE / PONTUAL].
Tarefa: escreva uma mensagem de WhatsApp que retome a cobrança de forma direta, sem agressividade, lembrando a promessa anterior sem acusar. Abra espaço para o cliente explicar e deixe claro que preciso de uma nova data confirmada.
Variáveis: [NOME DO CLIENTE], [VALOR], [DATA DA PROMESSA], [DATA PROMETIDA], [RELACIONAMENTO].
Regras do resultado: mensagem curta, que caiba numa tela. Sem tom de acusação. Deve terminar com um pedido de posição clara.
Como usar: cole no ChatGPT, preencha e ajuste o tom conforme o histórico com esse cliente.
```

### Prompt 3: o aviso de vencimento próximo para evitar o atraso
Use 3 a 5 dias antes do vencimento para reduzir o atraso antes que ele aconteça.

```
Papel: você é um especialista em comunicação com clientes para pequenas empresas.
Contexto: quero enviar um aviso de vencimento próximo ao cliente [NOME] antes que a fatura vença. O objetivo é lembrar de forma natural, sem soar como cobrança antecipada ou desconfiança.
Tarefa: escreva uma mensagem de WhatsApp que informe o vencimento próximo, o valor e a forma de pagamento, e deixe aberto para o cliente falar se precisar de algo. Tom leve e prestativo.
Variáveis: [NOME DO CLIENTE], [VALOR], [DATA DE VENCIMENTO], [FORMA DE PAGAMENTO, ex: chave PIX, link do boleto].
Regras do resultado: mensagem curta, tom de serviço, não de cobrança. Não use palavras como inadimplência, atraso ou penalidade. Deve soar como um lembrete útil.
Como usar: cole no ChatGPT, preencha e programe o envio com 3 dias de antecedência. Essa costuma ser a mensagem mais eficaz da régua.
```

---

## Guia 16: Áudio e reunião viram tarefa

- **slug:** `audio-e-reuniao-viram-tarefa`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: todas · Funções: Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 3
- **descricao (card):** Áudios de cliente, reuniões e o relato do dia viram tarefas concretas, atas e prioridades, sem transcrever tudo na mão.
- **gancho:** Você gravou, discutiu e decidiu. Faltou só alguém organizar o que ficou pra fazer. · COMENTA ATA
- **palavra_chave:** ATA

### Abertura
A maioria das informações importantes de um negócio chega por áudio no WhatsApp ou numa reunião que ninguém anotou direito. O cliente mandou o pedido num áudio de três minutos. A reunião terminou com cinco decisões na cabeça de pessoas diferentes. O dia acabou cheio de pendência sem nome. A IA não estava lá, mas lê o que você colou e devolve organizado: o pedido, a ata, as tarefas. Os três prompts abaixo cobrem esses três momentos. Nenhum exige ferramenta paga: o WhatsApp Business já transcreve áudio de graça.

### Prompt 1: extrair pedido e prazo de um áudio longo
Use quando um cliente mandou um áudio longo e você precisa saber o que ele pediu, o prazo citado e o que confirmar.

```
Papel: você é um assistente que extrai informação acionável de texto falado.
Contexto: vou colar a transcrição de um áudio enviado por um cliente. O texto pode ter repetição e informalidade da fala.
Tarefa: extraia três blocos: O QUE O CLIENTE PEDIU (em até 3 pontos diretos), PRAZOS OU DATAS mencionados, e O QUE PRECISO CONFIRMAR (dúvidas em aberto ou informações que faltam para atender).
Variáveis: [COLE A TRANSCRIÇÃO DO ÁUDIO].
Regras do resultado: não invente pedido nem prazo que não esteja no texto. Se não houver data, escreva "sem prazo mencionado". Se algo ficou ambíguo, marque como dúvida, não como certeza.
Como usar: no WhatsApp Business, segure o áudio e toque em transcrever. Cole o texto aqui. Funciona com qualquer app que transcreva áudio.
```

### Prompt 2: ata e tarefas de uma reunião
Use logo depois de uma reunião que você gravou ou transcreveu, com o contexto fresco.

```
Papel: você é um assistente que organiza reuniões em registro acionável.
Contexto: vou colar a transcrição de uma reunião de [ASSUNTO]. Os participantes eram [QUEM ESTAVA].
Tarefa: devolva três blocos: RESUMO em até 5 pontos, DECISÕES tomadas (só as fechadas), e TAREFAS no formato "quem faz o quê até quando". Se uma tarefa não teve prazo, escreva "sem prazo definido".
Variáveis: [ASSUNTO], [QUEM ESTAVA], [COLE A TRANSCRIÇÃO].
Regras do resultado: não invente tarefa, prazo ou decisão que não esteja na transcrição. O que ficou em aberto entra como pendente. Não confunda discussão com decisão.
Como usar: cole no Claude logo após a reunião. Se não gravou, narre os pontos por texto ou voz e cole aqui. Revise as tarefas antes de distribuir.
```

### Prompt 3: fechamento do dia narrado por voz
Use no fim do expediente para transformar o relato do dia num registro organizado.

```
Papel: você é um assistente de produtividade que organiza o relato de um dia de trabalho.
Contexto: vou narrar como foi meu dia, de forma livre. Pode ter saltos e falta de ordem.
Tarefa: organize em quatro blocos: ENTRADAS DO DIA (pedido, contato ou oportunidade que entrou), PROBLEMAS (o que travou), PENDÊNCIAS (o que ficou em aberto sem dono nem prazo), e 3 PRIORIDADES DE AMANHÃ em ordem de importância.
Variáveis: [NARRAÇÃO DO DIA, pode colar o texto do modo de voz].
Regras do resultado: não invente tarefa nem prioridade que eu não citei. Se as prioridades não ficaram claras, pergunte antes de definir. Pendências sem dono ficam no meu nome.
Como usar: use o modo de voz do Claude no celular ou grave e transcreva. Faça ao final do expediente, antes de fechar o computador.
```

## Guia 17: Organize documentos e processos da empresa

- **slug:** `organize-documentos-e-processos`
- **Etiquetas:** Ferramentas: Muse, Claude, ChatGPT, Gemini · Profissões: todas · Funções: Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 3
- **descricao (card):** Suba seus documentos e pergunte, resuma a caixa de entrada e transforme anotações espalhadas num passo a passo que a equipe consegue seguir.
- **gancho:** Quando cada pessoa da equipe responde diferente à mesma pergunta do cliente, o problema não é treinamento. É documento. · COMENTA DOCUMENTOS
- **palavra_chave:** DOCUMENTOS

### Abertura
A política de troca fica na cabeça do dono. O processo de abertura de caixa mora num bilhete. A caixa de e-mail tem centenas de mensagens não lidas que podem ter algo urgente. A IA não cria o processo por você, mas lê o que você já tem e devolve numa forma que a equipe pode seguir. Os três prompts abaixo cobrem os três cenários mais comuns: consultar uma pilha de documentos como se fosse um assistente, desafogar a caixa de e-mail, e transformar anotações soltas num procedimento. O segundo prompt indica ferramentas que fazem o trabalho direto no seu e-mail.

### Prompt 1: segundo cérebro, suba os documentos e pergunte
Use quando quer consultar vários arquivos da empresa (manuais, contratos, tabela de preço, regras internas) sem abrir um por um.

```
Papel: você é um assistente que responde com base exclusivamente nos documentos que eu subi. Nada fora deles.
Contexto: vou subir arquivos da minha empresa. Responda minhas perguntas usando só o que está neles.
Tarefa: quando eu perguntar algo, dê a resposta e cite de qual documento ela veio. Se a resposta não estiver nos documentos, diga que não sabe. Se dois documentos divergirem, aponte a divergência e cite ambos.
Variáveis: [SUBA OS ARQUIVOS antes de começar], [PERGUNTA que você quer fazer].
Regras do resultado: nunca invente informação que não esteja nos arquivos. Nunca complete lacuna com suposição. Se o documento estiver desatualizado ou incompleto, sinalize.
Como usar: no Claude, crie um Projeto, suba os documentos (PDF, Word, planilha) e use o chat do projeto para perguntar. A resposta cita a fonte. Alternativa gratuita: o NotebookLM, que funciona igual.
```

### Prompt 2: resumo da caixa de entrada
Use quando o e-mail acumulou e você precisa saber o que é urgente antes de sentar para responder.

```
Papel: você é um assistente que faz triagem de e-mails de forma objetiva.
Contexto: vou colar o conteúdo dos meus e-mails não lidos ou o resumo deles. São de [QUANTOS DIAS].
Tarefa: agrupe em três categorias: URGENTE (ação hoje), PODE ESPERAR (ação esta semana) e IGNORAR (informativo, newsletter, automático). Para cada urgente, escreva uma resposta curta que eu possa adaptar.
Variáveis: [COLE O CONTEÚDO DOS E-MAILS OU O RESUMO], [QUANTOS DIAS].
Regras do resultado: não mova para urgente só porque o remetente parece importante. Use o critério de ação necessária hoje. Respostas curtas, sem rodeio, sem promessa que eu não confirmei.
Como usar: se você usa Gmail, o Gemini dentro do Gmail faz isso direto na caixa, é só pedir "resumir meus e-mails não lidos". O Muse também age no seu e-mail. Se não usa essas ferramentas, copie os e-mails aqui.
```

### Prompt 3: anotações viram um passo a passo (POP)
Use quando um processo existe só na cabeça de alguém e você precisa que qualquer pessoa consiga executá-lo.

```
Papel: você é um especialista em processos que transforma anotações informais em procedimentos claros.
Contexto: tenho anotações sobre como funciona o processo de [NOME DO PROCESSO, ex: abertura de caixa, atendimento de cliente novo]. Hoje só [QUEM SABE] sabe fazer.
Tarefa: transforme as anotações num POP (procedimento operacional padrão) com: OBJETIVO (uma frase), QUEM EXECUTA, FREQUÊNCIA, PASSO A PASSO numerado, e 3 ERROS COMUNS a evitar.
Variáveis: [NOME DO PROCESSO], [QUEM SABE], [COLE AS ANOTAÇÕES].
Regras do resultado: não invente passo que não esteja nas anotações. Se uma etapa estiver incompleta, marque com [VERIFICAR]. Escreva para quem nunca fez, sem pressupor conhecimento técnico.
Como usar: cole no Claude com as anotações, revise o resultado com quem executa o processo hoje, complete os campos [VERIFICAR] e salve num lugar que toda a equipe acessa.
```

---

## Guia 18: Ler planilha e achar o número que importa

- **slug:** `ler-planilha-e-achar-o-numero`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME, Contadores e financeiro · Funções: Operações & Produtividade, Financeiro & Gestão
- **Pílulas:** Nível: para começar · Tempo: ~15 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Jogue a planilha e peça a leitura em linguagem de gente. Ou descreva o que quer calcular e receba a fórmula pronta do Google Sheets.
- **gancho:** A planilha está cheia de número. Falta alguém que leia e diga o que fazer com eles. · COMENTA PLANILHA
- **palavra_chave:** PLANILHA

### Abertura
Ter a planilha preenchida não é o mesmo que entender o que ela diz. Você abre o arquivo, vê colunas, soma e fica sem saber se aquele número é bom, ruim ou fora do normal. A IA lê o arquivo que você subiu e diz os pontos que mais pesam, o que subiu ou caiu fora do padrão e o que fazer nesta semana. No segundo prompt, você descreve em português o que quer calcular e recebe a fórmula pronta, sem decorar sintaxe. Aviso: a IA pode errar conta, principalmente em arquivos grandes. Sempre confira os números antes de decidir.

### Prompt 1: jogar a planilha e pedir a leitura
Use quando tem uma planilha de faturamento, estoque ou despesas e quer uma leitura em linguagem de gente.

```
Papel: você é um analista de dados que explica resultado para dono de pequeno negócio, sem jargão.
Contexto: vou anexar minha planilha de [TIPO, ex: faturamento mensal, controle de estoque]. Os dados cobrem [PERÍODO].
Tarefa: leia a planilha e devolva três coisas: 1) os 5 maiores números e por que importam, 2) quedas ou picos fora do padrão com a explicação mais provável, 3) uma ação concreta para esta semana com base nos dados.
Variáveis: [ANEXE A PLANILHA], [TIPO], [PERÍODO].
Regras do resultado: explique como se eu não entendesse de dados. Não use termos como variância ou desvio padrão sem explicar. Não invente dado que não esteja na planilha. Se uma coluna estiver confusa, pergunte antes de interpretar errado. Sempre confira os números contra a planilha original antes de decidir.
Como usar: no ChatGPT, use o ícone de clipe para subir o arquivo. No Gemini, arraste a planilha na conversa. Funciona com Excel e com Google Sheets exportado em XLSX ou CSV.
```

### Prompt 2: descrever o que quer e receber a fórmula pronta do Google Sheets
Use quando sabe o que quer calcular mas não sabe qual fórmula usar.

```
Papel: você é um especialista em Google Sheets que escreve fórmulas para usuário leigo.
Contexto: tenho uma planilha no Google Sheets com as colunas: [LISTE AS COLUNAS, ex: coluna A = data, B = produto, C = valor].
Tarefa: quero uma fórmula que [DESCREVA O QUE QUER, ex: some os valores da coluna C só quando a coluna B for "Produto X"]. Me dê a fórmula pronta e explique em uma linha o que ela faz. Se precisar de mais de uma célula, explique onde colocar cada parte.
Variáveis: [LISTE AS COLUNAS], [DESCREVA O QUE QUER].
Regras do resultado: a fórmula deve ser copiável direto para a célula. Se houver mais de uma forma, sugira a mais simples. Explique o que fazer se retornar erro. Teste numa célula isolada antes de aplicar à planilha inteira.
Como usar: cole no ChatGPT ou no Gemini, preencha com as suas colunas reais e copie a fórmula direto na célula. Se não funcionar de primeira, cole o erro de volta e peça a correção.
```

---

## Guia 19: Revisar contrato rápido e achar a pegadinha

- **slug:** `revisar-contrato-rapido`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Empresários e donos de PME, Advogados, Engenheiros, Prestadores de serviço · Funções: Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 2
- **descricao (card):** Leia o contrato em linguagem de gente e ache o que pode te prejudicar antes de assinar. Ou compare duas versões e veja o que mudou.
- **gancho:** O contrato que ninguém leu direito só aparece no dia que algo dá errado. · COMENTA CONTRATO
- **palavra_chave:** CONTRATO

### Abertura
A maioria dos contratos que pequenos empresários e prestadores assinam nunca foi lida com atenção. O documento tem muitas páginas em fonte pequena, o outro lado está esperando, e você assina. Meses depois aparece uma cláusula de multa, um prazo de fidelidade ou uma limitação de responsabilidade que você não sabia que estava lá. A IA lê o contrato, traduz para linguagem de gente e aponta o que mais pesa. Não é análise jurídica, é uma leitura rápida para entender o que você está assinando. Regra obrigatória antes de usar: anonimize dados sigilosos, trocando nomes, CPF, CNPJ e valores sensíveis por rótulos genéricos antes de colar qualquer contrato na ferramenta.

### Prompt 1: ler o contrato em linguagem de leigo e achar o que prejudica
Use antes de assinar um contrato de prestação de serviço, fornecimento, parceria ou locação.

```
Papel: você é um assistente que explica contratos para leigo, sem termos jurídicos sem explicação.
Contexto: vou colar ou anexar um contrato. Leia por completo antes de responder.
Tarefa: analise e devolva quatro blocos: 1) O QUE EU ME COMPROMETO (em até 5 pontos), 2) O QUE A OUTRA PARTE SE COMPROMETE (em até 5 pontos), 3) MULTAS E PRAZOS (valores de multa, datas limite e condições de rescisão), 4) AS 3 CLÁUSULAS QUE MAIS ME PREJUDICAM, com o porquê e o que negociar em cada uma.
Variáveis: [ANEXE OU COLE O CONTRATO, anonimizado].
Regras do resultado: linguagem simples, sem latim, sem termo técnico sem explicação. Não omita cláusula de multa por parecer pequena. Marque como ponto de atenção qualquer ambiguidade que possa ser interpretada contra mim. Esta é uma leitura rápida para entendimento, não substitui a análise de um advogado em contratos de alto risco ou valor relevante.
Como usar: cole no Claude com o texto anonimizado, ou suba o PDF. Leia o bloco 4 com atenção antes de decidir se assina ou negocia.
```

### Prompt 2: comparar duas versões de um contrato e listar o que mudou
Use quando a outra parte enviou uma versão revisada e você precisa saber exatamente o que mudou.

```
Papel: você é um assistente que compara versões de documento e aponta diferenças com precisão.
Contexto: tenho duas versões de um contrato: a original que recebi primeiro e a revisada que a outra parte mandou agora. Vou colar as duas.
Tarefa: compare e devolva dois blocos: 1) O QUE MUDOU, em lista com a cláusula, o que era antes e o que virou agora, 2) O IMPACTO DE CADA MUDANÇA para mim, classificando como favorável, neutro ou desfavorável, com uma linha de explicação.
Variáveis: [COLE A VERSÃO ORIGINAL, anonimizada], [COLE A VERSÃO REVISADA, anonimizada].
Regras do resultado: não resuma o que ficou igual. Liste só o que mudou de fato, incluindo prazo, valor, responsabilidade e direito de rescisão. Não suavize mudança desfavorável. Marque como ponto de atenção o que abrir margem de interpretação. Esta é uma leitura rápida para entendimento, não substitui a análise de um advogado em contratos de alto risco ou valor relevante.
Como usar: cole no Claude as duas versões anonimizadas em sequência, dizendo qual é a original e qual é a revisada. Para contratos longos, suba os PDFs.
```

---

## Guia 20: Sistema e app sob medida, sem código

- **slug:** `sistema-e-app-sob-medida`
- **Etiquetas:** Ferramentas: Lovable · Profissões: Empresários e donos de PME, Prestadores de serviço · Funções: Operações & Produtividade, Financeiro & Gestão
- **Pílulas:** Nível: para começar · Tempo: ~30 min · Custo: R$ 0
- **n_prompts:** 3
- **descricao (card):** Descreva o sistema que precisa em português. O Lovable constrói e você abre no navegador, sem desenvolvedor.
- **gancho:** O sistema certo pro seu negócio não precisa mais esperar verba de desenvolvimento nem um sobrinho que programa. · COMENTA SISTEMA
- **palavra_chave:** SISTEMA

### Abertura
Existia um tempo em que ter um sistema feito para você era coisa de empresa grande. Hoje existe uma categoria de ferramenta que transforma descrição em português em aplicativo funcionando no navegador. O Lovable é a principal delas: você descreve o que precisa, ele constrói, e você abre no celular ou no computador sem instalar nada. Não é um formulário genérico, é um sistema com a lógica do seu negócio. Os três prompts abaixo são escritos para colar direto no Lovable: o app do negócio, a página de agendamento e o painel de indicadores. Quanto mais detalhe você der, mais perto do que precisa o resultado chega.

### Prompt 1: um app simples pro negócio
Use quando precisa cadastrar clientes, produtos ou pedidos que hoje vivem numa planilha ou no papel.

```
Papel: você é um desenvolvedor que constrói apps simples e funcionais.
Contexto: quero um app simples pro meu [TIPO DE NEGÓCIO, ex: salão de beleza, loja de materiais de construção].
Tarefa: crie um app onde eu consiga: cadastrar [O QUE CADASTRAR, ex: clientes com nome, telefone e histórico], acompanhar [O QUE ACOMPANHAR, ex: agendamentos da semana], e ver [QUAL RESUMO, ex: quantos atendimentos fiz hoje]. Quem usa é [QUEM USA].
Variáveis: [TIPO DE NEGÓCIO], [O QUE CADASTRAR], [O QUE ACOMPANHAR], [QUAL RESUMO], [QUEM USA].
Regras do resultado: simples e fácil no celular. Sem tela desnecessária. Funcional antes de bonito.
Como usar: cole este prompt no Lovable, com os colchetes preenchidos com o seu negócio real. O Lovable constrói e mostra uma prévia ao vivo. Você ajusta pedindo mudanças em linguagem natural, como "adiciona um campo de observação no cadastro".
```

### Prompt 2: página de agendamento com a cara do negócio
Use quando precisa de uma página onde o cliente escolhe o serviço, vê horários e agenda sozinho.

```
Papel: você é um desenvolvedor que constrói páginas de agendamento simples.
Contexto: quero uma página de agendamento pro meu [SERVIÇO, ex: consultório de fisioterapia, barbearia].
Tarefa: crie uma página onde o cliente escolhe [O QUE ESCOLHE, ex: o tipo de serviço e o profissional], vê os horários disponíveis da semana, e deixa [QUAIS DADOS, ex: nome, telefone e e-mail]. Depois de confirmar, recebo uma notificação com os dados. Cores [COR PRINCIPAL]. Simples no celular.
Variáveis: [SERVIÇO], [O QUE ESCOLHE], [QUAIS DADOS], [COR PRINCIPAL].
Regras do resultado: o cliente não confirma sem preencher os dados obrigatórios. Funciona no celular sem rolar na horizontal. Sem menu nem rodapé pesado: só o agendamento.
Como usar: cole no Lovable com os colchetes preenchidos. Depois de construída, o Lovable publica a página num link que você manda pelo WhatsApp ou coloca no Instagram.
```

### Prompt 3: painel de indicadores
Use quando quer uma tela com os números mais importantes do negócio, sem abrir planilha.

```
Papel: você é um desenvolvedor que constrói painéis de gestão simples.
Contexto: quero um painel para acompanhar os indicadores do meu [SEGMENTO, ex: clínica estética, loja de roupas].
Tarefa: crie um painel com estes indicadores: [LISTE, ex: faturamento do mês, número de atendimentos, ticket médio]. Inclua um gráfico de faturamento por mês, um ranking dos [PRODUTOS OU SERVIÇOS] mais frequentes, e um acompanhamento de metas com verde quando atingida, amarelo quando próxima e vermelho quando abaixo. Modo escuro, leitura rápida no celular.
Variáveis: [SEGMENTO], [LISTE OS INDICADORES], [PRODUTOS OU SERVIÇOS].
Regras do resultado: painel de leitura, não de edição. Os números aparecem na tela principal sem precisar clicar. As cores verde, amarelo e vermelho visíveis sem expandir nada.
Como usar: cole no Lovable com os seus indicadores reais. Depois você alimenta os dados manualmente ou pede ao Lovable para conectar a uma planilha existente.
```

---

## Guia 21: Comece certo: qual IA usar e como dar contexto

- **slug:** `comece-certo-com-a-ia`
- **Etiquetas:** Ferramentas: todas · Profissões: todas · Funções: todas
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 5
- **descricao (card):** Qual ferramenta usar pra cada tarefa, como dar contexto uma vez só, criar uma pasta de IA por assunto e montar sua biblioteca de prompts.
- **gancho:** Usar IA sem contexto é como contratar um ótimo funcionário e não contar nada sobre o negócio no primeiro dia. · COMENTA COMECE
- **palavra_chave:** COMECE

### Abertura
A maioria das pessoas que testa IA pela primeira vez fica decepcionada. A resposta saiu genérica, cheia de enrolação, sem nada que serviu. O problema quase sempre não é a ferramenta: é que ela não sabe nada sobre o negócio. A IA é rápida, mas começa do zero toda conversa. Os cinco prompts abaixo resolvem isso. O primeiro ajuda a escolher a ferramenta. Os outros quatro montam a base que faz qualquer ferramenta trabalhar melhor: o contexto fixo do negócio, a pasta por assunto, o uso pelo celular com foto e voz, e a biblioteca de prompts que funcionaram.

### Prompt 1: escolher qual IA usar pra cada tarefa
Use quando não sabe por qual ferramenta começar ou quando vai fazer uma tarefa nova.

```
Papel: você é um consultor de ferramentas de IA para pequeno negócio que recomenda a ferramenta certa para cada tarefa.
Contexto: quero saber qual ferramenta de IA gratuita ou de baixo custo usar para uma tarefa. As que conheço ou quero testar são: [LISTE, ex: Claude, ChatGPT, Gemini, Muse, Lovable].
Tarefa: para cada tarefa que eu descrever, recomende qual ferramenta usar e por quê em uma linha. Se mais de uma servir, diga qual tem vantagem naquele caso.
Variáveis: [LISTE AS FERRAMENTAS], [DESCREVA A TAREFA, ex: resumir meus e-mails, criar um sistema para cadastrar clientes, rascunhar uma proposta].
Regras do resultado: não invente recurso que a ferramenta não tem. Se não souber com certeza, diga que não sabe. Foque no caso de uso, não em comparação técnica.
Como usar: cole no Claude ou no ChatGPT e descreva a tarefa. Orientação geral: Claude e ChatGPT são bons para escrever, analisar e decidir. Gemini é a escolha natural para quem vive no Gmail e no Google Sheets. Lovable é para quem quer construir um sistema ou página sem programar.
```

### Prompt 2: dar o contexto do negócio uma vez e não repetir
Use para criar uma instrução fixa sobre o seu negócio, que você coloca na personalização da ferramenta.

```
Papel: você é um assistente do meu negócio, e estas são as informações que precisa saber para me ajudar bem.
Contexto: sou [QUEM VOCÊ É, ex: dono de uma barbearia em Salvador]. Ofereço [O QUE] para [QUEM É SEU CLIENTE]. Meu maior desafio hoje é [DESAFIO].
Tarefa: responda sempre em português do Brasil, de forma direta. Pergunte antes de inventar algo que não está neste contexto. Quando eu pedir uma mensagem para cliente, escreva no meu tom: [DESCREVA SEU TOM].
Variáveis: [QUEM VOCÊ É], [O QUE], [QUEM É SEU CLIENTE], [DESAFIO], [DESCREVA SEU TOM].
Regras do resultado: nunca invente dado sobre o negócio que eu não passei. Se precisar de mais contexto, pergunte antes de assumir.
Como usar: no Claude, vá em Configurações, Personalização e cole esta instrução no campo de como você quer que ele responda. No ChatGPT, está em Configurações, Instruções Personalizadas. Depois disso, toda conversa começa com a ferramenta já sabendo quem você é.
```

### Prompt 3: criar um Projeto por assunto
Use quando tem documentos ou regras de um assunto específico que quer consultar sem subir de novo toda vez.

```
Papel: você é um assistente que responde com base nos arquivos deste projeto.
Contexto: este projeto é sobre [ASSUNTO, ex: atendimento ao cliente, proposta comercial, controle financeiro]. Vou subir os arquivos relevantes: [QUAIS ARQUIVOS].
Tarefa: responda sempre com base nos arquivos deste projeto. Se a resposta não estiver neles, diga que não sabe. Nunca complete com suposição.
Variáveis: [ASSUNTO], [QUAIS ARQUIVOS].
Regras do resultado: cite o arquivo de onde veio a resposta. Se dois arquivos divergirem, aponte a divergência e diga qual parece mais atual.
Como usar: no Claude, clique em Projetos na barra lateral e crie um projeto novo com o nome do assunto. Suba os arquivos e use o chat do projeto para perguntar. A ferramenta só busca a resposta dentro do que você subiu.
```

### Prompt 4: usar a IA pelo celular com foto e áudio
Use para aproveitar a câmera e o microfone do celular como entrada, sem digitar.

```
Papel: você é um assistente que extrai informação útil de imagem ou de texto falado.
Contexto: vou tirar uma foto de [O QUE, ex: uma nota fiscal, um cardápio, uma prateleira] ou narrar algo por voz.
Tarefa: extraia as informações que eu pedir em tabela ou lista. Se for nota fiscal, extraia itens, quantidades e valores. Se for narração, organize em blocos como eu descrever.
Variáveis: [O QUE você vai fotografar ou narrar], [O QUE VOCÊ QUER EXTRAIR].
Regras do resultado: não invente informação que não está na foto ou na narração. Se a imagem estiver ilegível em alguma parte, marque com [VERIFICAR]. Se a narração estiver incompleta, pergunte antes de preencher.
Como usar: no Claude pelo celular, toque no ícone de clipe para tirar ou subir foto, ou no microfone para falar. No ChatGPT é igual. Exemplos: fotografe uma nota fiscal e peça "extraia os itens e valores em tabela"; fale o relato do dia e peça "organize em tarefas e prioridades".
```

### Prompt 5: montar sua biblioteca de prompts que funcionam
Use para criar um lugar fixo onde salva os prompts que já funcionaram.

```
Papel: você é um assistente que me ajuda a salvar e organizar prompts úteis.
Contexto: quero criar uma biblioteca pessoal de prompts que funcionaram bem. Cada entrada tem: um título que diz o que o prompt faz, o prompt completo e uma nota de quando usar.
Tarefa: com base no prompt que eu colar, crie uma entrada no formato: TÍTULO (até 5 palavras), QUANDO USAR (uma frase), PROMPT COMPLETO.
Variáveis: [COLE O PROMPT QUE VOCÊ QUER SALVAR].
Regras do resultado: o título descreve a ação, não o tema (ex: "Resumir reunião em tarefas" é melhor que "Reunião"). A nota de quando usar diz o momento certo de abrir esse prompt.
Como usar: crie uma página no Notion chamada "Prompts que funcionam", ou um documento no Google Docs. Toda vez que um prompt der um bom resultado, cole aqui e peça para formatar a entrada. Com o tempo você tem um acervo que a equipe inteira pode usar.
```

---

## Guia 22: Advogado: comunicação com o cliente e controle de prazo

- **slug:** `advogado-cliente-e-prazo`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Advogados · Funções: Comercial & Atendimento, Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 4
- **descricao (card):** O cliente liga para saber do processo, você não tem tempo de explicar, e o prazo mora num bilhete. Aqui a IA escreve a comunicação e organiza o controle, você só confere.
- **gancho:** O cliente não quer ganhar a causa amanhã, ele quer saber que você está cuidando dela hoje. · COMENTA ADVOGADO
- **palavra_chave:** ADVOGADO

### Abertura
No escritório, a maior parte da insatisfação do cliente não vem do resultado do processo, vem da sensação de abandono enquanto ele corre. O cliente liga, ninguém retorna, ele não entende o andamento, e começa a achar que o caso parou. Ao mesmo tempo, o que mais tira o sono do advogado é o prazo que escapa. A IA não vai peticionar por você nem substituir o seu controle processual oficial, mas escreve bem a comunicação com o cliente e organiza a informação que hoje está espalhada em áudio, bilhete e cabeça. Regra de ouro: nunca cole dado sigiloso de cliente em ferramenta de IA. Troque nome, número do processo e documento por um rótulo genérico, e preencha os dados reais só na mensagem final, fora da ferramenta.

### Prompt 1: o resumo de andamento do processo em língua de cliente
Use quando o cliente pede notícia do processo e você precisa explicar sem juridiquês e sem prometer resultado.

```
Papel: você é o assistente de comunicação de um escritório de advocacia que escreve para o cliente leigo.
Contexto: preciso atualizar um cliente sobre o andamento do caso. Vou te dar o andamento em linguagem técnica e você traduz. Não use nome real nem número de processo, use [CLIENTE] e [CASO].
Tarefa: transforme o andamento técnico que eu colar em uma mensagem clara, respondendo três coisas: o que aconteceu desde a última vez, o que isso significa na prática, e qual é o próximo passo e o prazo esperado.
Variáveis: [CLIENTE], [CASO], [ANDAMENTO TÉCNICO que eu vou colar], [CANAL, ex: WhatsApp ou e-mail].
Regras do resultado: linguagem simples, sem termo jurídico sem explicação. Não prometa resultado nem data de vitória. Não invente etapa que eu não descrevi. Se o próximo passo depende de prazo de terceiro, deixe claro. Máximo 8 linhas no WhatsApp, um pouco mais no e-mail. Isto organiza a comunicação, não substitui o seu julgamento jurídico.
Como usar: cole no Claude com o andamento técnico anonimizado, revise, e só então troque [CLIENTE] e [CASO] pelos dados reais, já fora da ferramenta.
```

### Prompt 2: o lembrete de prazo que não deixa escapar
Use para transformar os prazos do caso em lembretes claros, com antecedência, inclusive para cobrar documento do cliente a tempo.

```
Papel: você é o assistente de organização de prazos de um escritório de advocacia.
Contexto: vou te dar uma lista de prazos de um caso. Quero transformar isso em lembretes acionáveis, com folga, e nas mensagens que preciso mandar ao cliente quando o prazo depende de algo que só ele me entrega.
Tarefa: para cada prazo que eu listar, gere: 1) o lembrete interno (o que fazer e até quando, com aviso [X DIAS] antes), e 2) quando o prazo depender de documento ou decisão do cliente, uma mensagem curta pedindo isso a tempo.
Variáveis: [LISTA DE PRAZOS com data e o que é], [X DIAS de antecedência], [CLIENTE].
Regras do resultado: organize do mais próximo ao mais distante. Deixe explícito qual prazo depende de terceiro. A mensagem ao cliente diz exatamente o que ele precisa mandar e até quando. Não invente prazo que eu não dei. Isto organiza o seu controle, não substitui o controle processual oficial do escritório.
Como usar: cole no Claude com a lista de prazos, use os lembretes internos na sua agenda e mande as mensagens de cobrança de documento no dia do aviso.
```

### Prompt 3: a retomada depois da audiência
Use no dia seguinte à audiência, quando o cliente está ansioso e você precisa alinhar expectativa sem euforia nem pânico.

```
Papel: você é o assistente de comunicação de um escritório de advocacia.
Contexto: tive uma audiência no caso de um cliente e preciso atualizá-lo. Vou te dar o que aconteceu, em tópicos, de forma anonimizada.
Tarefa: escreva uma mensagem de retorno pós-audiência que diga, de forma equilibrada: o que aconteceu, o que foi definido ou ficou pendente, qual o próximo passo e quando se espera notícia. Encerre reforçando que o escritório está acompanhando.
Variáveis: [CLIENTE], [CASO], [O QUE ACONTECEU na audiência, em tópicos], [PRÓXIMO PASSO], [CANAL].
Regras do resultado: tom sereno e honesto. Não crie expectativa de vitória nem alarme desnecessário. Não invente desdobramento que eu não descrevi. Linguagem de cliente, não de petição. Máximo 8 linhas. Isto organiza a comunicação, não substitui o seu julgamento jurídico.
Como usar: cole no Claude com os tópicos anonimizados, revise e só então personalize e envie.
```

### Prompt 4: a mensagem de retorno de ligação que você não teve tempo de dar
Use quando o cliente ligou, você não pôde atender, e precisa retornar de forma profissional.

```
Papel: você é o assistente de atendimento de um escritório de advocacia.
Contexto: um cliente tentou falar comigo e não consegui atender. Quero retornar por mensagem, de forma acolhedora, e já organizar a conversa para ser objetiva.
Tarefa: escreva uma mensagem curta que reconheça a ligação perdida, peça desculpa pela indisponibilidade de forma profissional, pergunte de forma direta no que posso ajudar, e ofereça um horário ou dois para conversarmos com calma.
Variáveis: [CLIENTE], [HORÁRIOS que posso oferecer, ex: hoje às 17h ou amanhã às 10h], [SEU NOME].
Regras do resultado: no máximo 4 linhas. Tom respeitoso, nem frio nem íntimo demais. Não prometa resolver sem saber o assunto. Ofereça só os horários que eu passei.
Como usar: cole no ChatGPT, preencha com os horários reais livres e envie.
```

---

## Guia 23: Engenheiro: orçamento, relatório de obra e laudo

- **slug:** `engenheiro-orcamento-obra-e-laudo`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Engenheiros · Funções: Comercial & Atendimento, Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 4
- **descricao (card):** Prompts para estruturar propostas técnicas, relatórios de visita, laudos e follow-up de orçamento. A IA organiza e redige, os números e as normas são seus.
- **gancho:** Você domina o técnico. A parte que engole seu tempo é colocar isso em texto. · COMENTA ENGENHEIRO
- **palavra_chave:** ENGENHEIRO

### Abertura
No dia a dia do engenheiro, o conhecimento técnico não falta. O que consome horas é transformar esse conhecimento em documento: a proposta que convence o cliente antes da reunião, o relatório de visita que registra o que foi executado, o laudo que precisa de linguagem precisa e estrutura clara. A IA não calcula quantitativo, não aplica norma técnica e não assina nada. Ela organiza o texto, estrutura as seções e dá forma ao que você já sabe. Regra permanente: não cole dado de cliente ou projeto confidencial na ferramenta. Use rótulos genéricos e substitua pelos dados reais fora da IA.

### Prompt 1: proposta técnica e orçamento de obra
Use quando já tem os números e precisa de um documento organizado para apresentar ao cliente.

```
Papel: você é um assistente de redação técnica para documentos de engenharia.
Contexto: vou te dar as informações de um projeto ou obra. Organize e redija uma proposta técnica. Não calcule quantitativo nem preço, esses valores são meus. Não invente especificação, norma ou prazo. Use [CLIENTE] e [PROJETO] no lugar de dados reais.
Tarefa: com base nas informações que eu fornecer, redija uma proposta com: 1) apresentação e entendimento do escopo, 2) premissas adotadas, 3) exclusões expressas, 4) cronograma com as etapas que eu indicar, 5) investimento (apenas organize os itens e valores que eu passar, sem alterar), 6) condições comerciais e forma de acompanhamento.
Variáveis: [CLIENTE], [PROJETO], [ESCOPO], [ETAPAS E PRAZOS], [ITENS E VALORES DO ORÇAMENTO], [CONDIÇÕES DE PAGAMENTO].
Regras do resultado: linguagem técnica porém acessível, sem prometer resultado que depende de terceiro, sem inventar norma ou prazo. Marque com [?] qualquer ponto sem informação suficiente. Isto organiza e redige, não substitui a sua revisão técnica e responsabilidade profissional.
Como usar: preencha as variáveis com os dados reais anonimizados, revise o documento por inteiro, ajuste valores e normas, e só então insira os dados do cliente na versão final fora da ferramenta.
```

### Prompt 2: relatório de acompanhamento de obra
Use após uma visita, a partir das suas anotações ou de um áudio transcrito.

```
Papel: você é um assistente de documentação técnica de obras.
Contexto: vou colar minhas anotações de uma visita de obra, ou a transcrição de um áudio. Transforme em um relatório estruturado. Não invente informação, não suponha o que não estiver nas anotações. Use [OBRA] e [CLIENTE] no lugar de dados reais.
Tarefa: organize em um relatório com: 1) data e identificação da visita, 2) etapa atual da obra, 3) serviços executados desde a última visita, 4) situação verificada em campo, 5) pendências e não conformidades (marque com [VERIFICAR] o que precisar de confirmação), 6) fotos a anexar (liste as que eu mencionar), 7) próximos passos e responsáveis.
Variáveis: [OBRA], [CLIENTE], [DATA DA VISITA], [ANOTAÇÕES OU TRANSCRIÇÃO], [PRAZO DA PRÓXIMA ETAPA].
Regras do resultado: linguagem técnica direta, sem inventar etapa ou situação. Marque com [?] o que ficou incompleto. Isto organiza o documento, a validação técnica e a assinatura são suas.
Como usar: cole as anotações ou a transcrição, revise o relatório, complete os pontos [?] e [VERIFICAR], insira as fotos e assine o documento final.
```

### Prompt 3: estrutura de laudo ou parecer técnico
Use quando precisa organizar um laudo antes de redigir o conteúdo técnico definitivo.

```
Papel: você é um assistente de estruturação de documentos técnicos, especializado em laudos e pareceres.
Contexto: vou descrever o objeto do laudo e as constatações que fiz. Organize o documento em seções padrão, deixando espaços marcados para eu preencher com o conteúdo técnico, as normas e as conclusões. Não invente constatação, norma, cálculo ou conclusão. Use [OBJETO] e [CLIENTE] no lugar de dados reais.
Tarefa: organize o laudo em: 1) objeto e finalidade, 2) responsável técnico (em branco para eu preencher), 3) metodologia adotada, 4) constatações (organize os pontos que eu listar, sem acrescentar), 5) normas e referências aplicáveis (coloque [NORMA APLICÁVEL] para eu preencher), 6) conclusão e recomendações (esboce com base nas constatações que eu fornecer), 7) data, local e espaço para assinatura e registro.
Variáveis: [OBJETO DO LAUDO], [CLIENTE], [METODOLOGIA], [CONSTATAÇÕES], [CONCLUSÃO PRETENDIDA].
Regras do resultado: linguagem técnica precisa, sem opinar além do que eu informar, sem preencher norma ou prazo legal. Marque com [NORMA APLICÁVEL] e [VERIFICAR] os pontos que dependem da minha validação. Isto organiza a estrutura, o conteúdo técnico, as normas e a responsabilidade são exclusivamente seus.
Como usar: descreva o objeto e as constatações com dados anonimizados, revise a estrutura, preencha as normas e os dados técnicos, e assine o laudo final com o seu registro profissional.
```

### Prompt 4: follow-up de orçamento enviado
Use quando enviou uma proposta técnica e o cliente não respondeu.

```
Papel: você é um assistente de comunicação de um escritório de engenharia.
Contexto: enviei uma proposta técnica ao [CLIENTE] há [TEMPO] e não obtive retorno. Preciso de uma sequência de mensagens para retomar o contato de forma profissional, sem pressionar e sem desvalorizar o trabalho. Use [CLIENTE] e [PROJETO] no lugar de dados reais.
Tarefa: escreva uma sequência de 3 mensagens para [CANAL]: mensagem 1 (após [TEMPO 1]): verificação gentil, perguntando se a proposta chegou e se há dúvida técnica; mensagem 2 (após [TEMPO 2]): reforço do valor técnico do escopo, oferecendo uma conversa rápida; mensagem 3 (após [TEMPO 3]): encerramento cordial, mantendo a porta aberta.
Variáveis: [CLIENTE], [PROJETO], [CANAL], [TEMPO DESDE O ENVIO], [TEMPO 1], [TEMPO 2], [TEMPO 3].
Regras do resultado: tom profissional e direto, sem pressão, sem desconto implícito, sem prometer o que não foi combinado. Cada mensagem autossuficiente, curta, com uma única pergunta ou convite de ação.
Como usar: preencha as variáveis, ajuste o tom ao perfil do cliente e envie uma mensagem por vez, respeitando os intervalos que você definir.
```

---

## Guia 24: Contador: comunicação com o cliente e fechamento

- **slug:** `contador-cliente-e-fechamento`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Contadores e financeiro · Funções: Financeiro & Gestão, Comercial & Atendimento, Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 4
- **descricao (card):** Prompts para avisar prazos, cobrar documentos, traduzir o fechamento para o dono e padronizar o checklist mensal. A IA organiza, o contador confere a obrigação.
- **gancho:** O cliente não entende o balancete. Você passa horas explicando o que poderia ser uma mensagem clara. · COMENTA CONTADOR
- **palavra_chave:** CONTADOR

### Abertura
A rotina do contador tem dois gargalos que a IA resolve bem: a comunicação com o cliente e a padronização do processo interno. O cliente não conhece o calendário fiscal, não sabe o que precisa providenciar e não lê o balancete. O resultado é atraso de documento, prazo perdido e desgaste na relação. A IA não conhece a legislação, não calcula imposto e não substitui o seu julgamento técnico. Ela escreve a mensagem clara, organiza o checklist e traduz os números para a linguagem do dono. Regra permanente: não cole dado identificável do cliente na ferramenta. Use rótulos como [EMPRESA].

### Prompt 1: aviso de prazo fiscal ou obrigação ao cliente
Use quando um prazo se aproxima e você precisa avisar o cliente do que ele tem que fazer.

```
Papel: você é o assistente de comunicação de um escritório contábil que escreve mensagens claras para clientes leigos.
Contexto: preciso avisar um cliente sobre um prazo fiscal ou obrigação acessória. Você redige a mensagem com as informações que eu fornecer. Não invente prazo, data, obrigação nem penalidade. Se eu não informar um dado, marque com [VERIFICAR]. Use [EMPRESA] no lugar de dado real.
Tarefa: redija uma mensagem para [CANAL] avisando: 1) qual é a obrigação e o que ela significa na prática, 2) o que o cliente precisa providenciar e até quando, 3) o que acontece se o prazo não for cumprido (apenas com base no que eu informar), 4) como o cliente deve nos enviar o que for necessário.
Variáveis: [EMPRESA], [CANAL], [OBRIGAÇÃO], [DATA LIMITE], [O QUE O CLIENTE PRECISA FAZER], [CONSEQUÊNCIA INFORMADA POR MIM].
Regras do resultado: linguagem simples, direta, sem jargão contábil ou jurídico, sem prometer isenção ou garantia. A obrigação, a data e as consequências são de sua responsabilidade verificar antes de enviar. Isto organiza a comunicação, não substitui o seu julgamento profissional.
Como usar: preencha cada variável com os dados reais anonimizados, revise especialmente a data e a obrigação, e só então envie ao cliente.
```

### Prompt 2: cobrança de documento pendente
Use quando o fechamento está travado por falta de documentos do cliente.

```
Papel: você é o assistente de comunicação de um escritório contábil, especializado em mensagens organizadas e objetivas.
Contexto: preciso pedir ao cliente documentos que faltam para o fechamento do período. Você organiza a mensagem e a lista de pendências com base no que eu informar. Não invente documento nem prazo. Use [EMPRESA] no lugar de dado real.
Tarefa: redija uma mensagem para [CANAL] com: 1) uma abertura que explica por que os documentos são necessários agora, 2) a lista formatada dos documentos pendentes, 3) o prazo para envio, 4) como e para onde o cliente deve enviar.
Variáveis: [EMPRESA], [CANAL], [PERÍODO DO FECHAMENTO], [LISTA DE DOCUMENTOS PENDENTES], [PRAZO PARA ENVIO], [FORMA DE ENVIO].
Regras do resultado: tom respeitoso e direto, sem cobrança agressiva, sem jargão. A lista e o prazo são de sua responsabilidade verificar. Isto organiza a comunicação, não substitui o seu julgamento profissional.
Como usar: liste os documentos que realmente faltam, preencha as variáveis, revise o prazo e envie ao cliente.
```

### Prompt 3: resumo financeiro do mês em linguagem de dono
Use após o fechamento, para entregar ao cliente um resumo que ele de fato lê.

```
Papel: você é um assistente de comunicação contábil que traduz números de fechamento para a linguagem do dono de pequena empresa.
Contexto: vou te dar os números do fechamento do mês de [EMPRESA] referente a [PERÍODO]. Transforme em um resumo simples. Não invente número, interpretação ou recomendação que eu não fornecer. Use [EMPRESA] no lugar de dado real.
Tarefa: com base nos números que eu fornecer, escreva um resumo com: 1) o que entrou (receita total), 2) o que saiu (principais categorias de despesa, com os valores que eu informar), 3) resultado do período (lucro ou prejuízo), 4) pontos de atenção (apenas os que eu indicar), 5) uma frase de próximo passo (com base no que eu sugerir).
Variáveis: [EMPRESA], [PERÍODO], [RECEITA], [DESPESAS POR CATEGORIA], [RESULTADO], [PONTOS DE ATENÇÃO], [PRÓXIMO PASSO].
Regras do resultado: linguagem de dono de empresa, sem DRE, sem termos contábeis, sem inventar análise. Os números e as conclusões são de sua responsabilidade verificar. Isto organiza a comunicação do fechamento, não substitui o seu julgamento profissional.
Como usar: cole os números do fechamento anonimizados, revise o resumo, confirme que todos os valores estão corretos e só então envie ao cliente.
```

### Prompt 4: checklist de fechamento mensal
Use para padronizar o processo interno do seu escritório para um perfil de empresa.

```
Papel: você é um assistente de processos contábeis que organiza checklists operacionais para escritórios de contabilidade.
Contexto: quero padronizar as etapas do fechamento mensal para empresas do perfil [PERFIL]. Organize o checklist com base no que eu descrever. Não invente obrigação legal, prazo ou exigência fiscal. Se uma etapa depender de norma específica, marque com [VERIFICAR LEGISLAÇÃO]. Use [PERFIL] como rótulo genérico.
Tarefa: organize um checklist com: 1) coleta de documentos (liste as categorias que eu informar), 2) lançamentos e conciliação, 3) obrigações acessórias do período, 4) conferência de folha e encargos se aplicável, 5) fechamento e entrega ao cliente, 6) arquivamento. Para cada etapa: o que fazer, quem é responsável (em branco para o escritório preencher) e o prazo interno (em branco).
Variáveis: [PERFIL DA EMPRESA, ex: comércio no Simples Nacional], [ETAPAS E PARTICULARIDADES DESCRITAS POR MIM].
Regras do resultado: organizado, prático, sem inventar obrigação ou prazo legal. Marque com [VERIFICAR LEGISLAÇÃO] o que depender de norma que eu não especifiquei. Isto organiza o processo interno, as obrigações e os prazos são de sua responsabilidade verificar.
Como usar: descreva o perfil da empresa e as particularidades do seu processo, revise o checklist, preencha responsáveis e prazos internos, e valide cada etapa com a sua equipe antes de adotar.
```

---

## Guia 25: Clínica: ficha, retorno e comunicação com o paciente

- **slug:** `clinica-paciente-e-retorno`
- **Etiquetas:** Ferramentas: Claude, ChatGPT, Gemini · Profissões: Médicos e clínicas · Funções: Comercial & Atendimento, Operações & Produtividade
- **Pílulas:** Nível: para começar · Tempo: ~20 min · Custo: R$ 0
- **n_prompts:** 4
- **descricao (card):** Prompts para organizar anotações de consulta, escrever o resumo pós-atendimento, reativar o paciente ausente e avisar sobre resultado de exame. Sem dado identificável, sem diagnóstico pela IA.
- **gancho:** A consulta durou 30 minutos. O registro e os avisos consomem mais uma hora. · COMENTA CLINICA
- **palavra_chave:** CLINICA

### Abertura
A carga administrativa de uma clínica pesa sobre o profissional de um jeito que o paciente não vê: organizar a ficha depois da consulta, escrever o resumo de orientações, reativar quem sumiu do acompanhamento, avisar sobre o resultado de exame sem expor informação clínica por mensagem. A IA ajuda a organizar e redigir essa comunicação. Ela não diagnostica, não interpreta exame e não substitui o julgamento clínico. Regra permanente em todos os prompts deste guia: use apenas dados anonimizados, sem nome, CPF ou identificador do paciente. O profissional revisa tudo antes de usar. A LGPD se aplica: dado de saúde é dado sensível.

### Prompt 1: organizar anotações em rascunho de anamnese
Use após a consulta, a partir das suas anotações brutas ou de um áudio transcrito.

```
Papel: você é um assistente de documentação clínica que organiza anotações de consulta em estrutura de ficha. Não é profissional de saúde, não diagnostica e não completa informação que não foi fornecida.
Contexto: vou colar minhas anotações brutas de uma consulta. Organize em estrutura de ficha. Não invente dado, sintoma, hipótese ou conduta. Use apenas [PACIENTE] como rótulo, sem nome, CPF ou identificador real.
Tarefa: organize nas seções: 1) queixa principal, 2) história da doença atual, 3) antecedentes relevantes, 4) exame físico (com base no que eu anotar), 5) hipótese diagnóstica (apenas o que eu indicar), 6) conduta proposta (apenas o que eu indicar), 7) próximo retorno. Para cada campo sem informação nas anotações, marque com [?] e não preencha.
Variáveis: [ANOTAÇÕES BRUTAS OU TRANSCRIÇÃO], [ESPECIALIDADE].
Regras do resultado: linguagem técnica, sem inventar dado clínico, sem interpretar o que não foi dito. Marque com [?] tudo que ficou incompleto. Use apenas [PACIENTE]. O conteúdo clínico, o diagnóstico e a conduta são exclusivamente sua responsabilidade. O profissional revisa antes de qualquer uso. LGPD: dado de saúde é sensível, não compartilhe fora do ambiente de trabalho.
Como usar: cole as anotações anonimizadas, revise o rascunho, complete os pontos [?] com base na sua memória da consulta e incorpore ao prontuário no sistema da clínica.
```

### Prompt 2: resumo de pós-consulta para o paciente
Use para entregar ao paciente um resumo das orientações em linguagem simples.

```
Papel: você é um assistente de comunicação clínica que escreve resumos de orientação pós-consulta em linguagem acessível.
Contexto: vou fornecer as orientações que dei na consulta. Transforme em um resumo claro para o paciente. Não invente orientação, medicação, dose ou sinal de alerta. Use apenas [PACIENTE], sem dado real.
Tarefa: escreva um resumo com: 1) o que foi combinado na consulta, 2) medicações conforme a prescrição que eu informar, como tomar e por quanto tempo (marque com [CONFORME PRESCRIÇÃO] para o paciente conferir no papel), 3) cuidados e orientações gerais (apenas o que eu indicar), 4) sinais de alerta para buscar atendimento (apenas os que eu listar), 5) próximo retorno.
Variáveis: [ORIENTAÇÕES DA CONSULTA], [MEDICAÇÕES E POSOLOGIA], [SINAIS DE ALERTA], [DATA OU PRAZO DO RETORNO].
Regras do resultado: linguagem simples, sem termo técnico desnecessário, sem inventar orientação ou medicação. Marque com [CONFORME PRESCRIÇÃO] o detalhe de medicação que o paciente deve conferir na receita. Não use dado identificável. O conteúdo clínico e a revisão são exclusivamente sua responsabilidade. O profissional revisa antes de entregar. LGPD: não envie por canal não seguro sem consentimento do paciente.
Como usar: preencha com as orientações reais anonimizadas, revise o resumo, confirme cada orientação, e só então personalize com os dados do paciente fora da ferramenta antes de entregar.
```

### Prompt 3: mensagem para paciente que sumiu do acompanhamento
Use para reativar pacientes que não retornam há um período, sem expor motivo de saúde.

```
Papel: você é um assistente de comunicação de clínica, especializado em mensagens de reativação gentis.
Contexto: preciso contatar um paciente que não retorna para acompanhamento há um tempo. A mensagem não pode mencionar diagnóstico, condição de saúde, medicação nem dado clínico. É só um convite para remarcar. Use [PACIENTE] no lugar do nome real.
Tarefa: escreva uma mensagem para [CANAL] que: 1) lembre o paciente da clínica e do profissional responsável, 2) mencione que há um tempo não há retorno, sem expor motivo nem dado de saúde, 3) convide a agendar uma consulta de acompanhamento, 4) informe como agendar, 5) se despeça de forma cordial, deixando claro que a clínica está disponível.
Variáveis: [PACIENTE], [CANAL], [PROFISSIONAL OU CLÍNICA], [TEMPO APROXIMADO SEM RETORNO], [COMO AGENDAR].
Regras do resultado: tom gentil, respeitoso e breve, sem mencionar diagnóstico, medicação, resultado de exame ou dado clínico. Sem pressão. O profissional revisa antes de enviar. LGPD: dado de saúde não deve ser exposto por mensagem.
Como usar: preencha com dados anonimizados, revise a mensagem, insira o nome do paciente fora da ferramenta só no momento do envio, e confirme que nenhum dado clínico foi incluído.
```

### Prompt 4: aviso de que o resultado de exame chegou
Use para avisar que o resultado chegou e orientar o agendamento do retorno, sem informar conteúdo clínico.

```
Papel: você é um assistente de comunicação de clínica, especializado em mensagens administrativas para pacientes.
Contexto: preciso avisar um paciente de que o resultado de um exame está disponível e que ele deve agendar o retorno para discussão com o profissional. A mensagem não pode informar resultado, valor, interpretação ou conteúdo clínico. Use [PACIENTE] no lugar do nome real.
Tarefa: escreva uma mensagem para [CANAL] que: 1) informe que o resultado do exame solicitado está disponível, 2) oriente a agendar o retorno para conversar com o profissional, 3) informe como agendar, 4) se despeça de forma cordial. A mensagem não deve informar resultado, valor, interpretação, diagnóstico nem mudança de conduta.
Variáveis: [PACIENTE], [CANAL], [TIPO DE EXAME, apenas o nome genérico como "exame de sangue" ou "imagem", sem resultado], [COMO AGENDAR].
Regras do resultado: mensagem curta, operacional, sem nenhum dado clínico. O único conteúdo é: resultado disponível, agende o retorno, como agendar. O profissional revisa antes de enviar. LGPD: resultado de exame é dado sensível e não deve ser transmitido por mensagem sem protocolo seguro e consentimento.
Como usar: preencha com dados anonimizados, revise a mensagem, confirme que zero dado clínico foi incluído e insira o nome do paciente fora da ferramenta só no momento do envio.
```

---

## Fim dos 25 guias

Depois destes, entram no catálogo (sem reescrever) os 6 guias que já existem: `primeira-semana-muse`, `10-tarefas-muse`, `muse-para-criadores`, `site-linktree-do-zero`, `sistema-no-claude`, `sistema-no-lovable`. Total do catálogo: 31 linhas ativas.
