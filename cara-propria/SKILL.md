---
name: cara-propria
description: "/cara-propria: tira a cara de IA de qualquer interface. Antes de desenhar qualquer coisa, obriga a escolher um mundo (material, luz, uma cor de ação), escreve os tokens (cor por papel, escala tipográfica 1,25, base de 8px, grade de 12), fixa a moldura de toda tela e dá a cada tela UMA estrutura dominante própria, com o porquê escrito. Depois mede no navegador (360, 390 e 1440px, claro e escuro) e passa a lista anti-IA até zerar. No fim deixa um DESIGN.md no projeto para todo agente seguir. Use quando a pessoa digitar /cara-propria, pedir site, landing page, painel, dashboard, app, tela, componente ou sistema de design, disser que algo está com cara de IA, genérico, template ou feio, pedir um DESIGN.md, ou pedir para revisar ou refazer o visual de algo que já existe. Qualquer stack (HTML, React, Next.js, Vue, Svelte, Astro, Tailwind) e qualquer nicho."
---

# cara-propria

Cara de IA não é falta de enfeite. É falta de decisão. A IA não decide, ela tira a
média: fonte padrão, roxo-azul, três cards iguais, todo bloco com o mesmo espaço,
toda tela com a mesma forma. Esta skill força as decisões que um designer toma
antes de abrir o editor, escreve cada uma num arquivo e mede o resultado num
navegador de verdade. Não confia no gosto do modelo: manda e mede.

Saiu de seis projetos reais (painel Central, mamaevireidev.com.br, Garimpo,
Pega Oferta, o editor PageCraft e deidegraca.com.br). Cada um está em `casos/` com os tokens e as
regras que fizeram ele não parecer feito por IA.

## Regra zero: o que já existe manda

Antes de qualquer pixel, leia na raiz do projeto, nesta ordem:

1. `DESIGN.md` (ou `design.md`, `docs/DESIGN.md`). Se existir, ele é lei. Onde o
   código diverge dele, a regra do DESIGN.md ganha e a tela é ajustada.
2. `decisions.md`, `AGENTS.md`, `CLAUDE.md`: travas de estilo ("nada de vidro
   escuro", "identidade própria, nada das cores do projeto X").
3. Os tokens que o código já tem (`globals.css`, `:root`, `tailwind.config`,
   `@theme`). Reaproveite os nomes. Nunca crie um segundo sistema ao lado do
   primeiro.

Se não existe nada disso, você vai criar o DESIGN.md no fim (passo 8).

## O loop

Rode os oito passos em ordem. Não pule para o 6.

### 1. A ficha (5 linhas, nada mais)

Escreva antes de desenhar:

- **O que é:** a tela ou o produto, numa frase.
- **Para quem:** quem usa, em que aparelho, com que pressa, do que desconfia.
- **O que ganha em 5 segundos:** a única coisa que a pessoa precisa entender.
- **A ação que conta:** o clique que vale (comprar, visitar, decidir, salvar).
- **A prova que existe:** só dado real (número do banco, foto real, print real).
  Se não tem prova, não inventa: corta a seção.

Falta um fato que muda tudo (público, nicho, aparelho)? Pergunte UMA vez, tudo
junto, com um padrão sugerido para cada item. Depois siga.

### 2. O mundo

Escolha UM mundo e escreva em quatro linhas. É isso que dá cara própria. Ver
`referencias/01-mundo.md`.

- **Material:** do que a interface é feita (papel mineral morno, mármore e papel
  rasgado, grafite seco, papel editorial com listra fina, mesa de ferramenta neutra).
- **Luz e profundidade:** sombra macia **ou** borda de 1px. Nunca as duas no mesmo
  card. Vidro e glow só se o mundo pede.
- **A cor de ação:** uma só, por contexto. Todo o resto é neutro do mundo.
- **A voz da letra:** a família de título e a de texto, e por quê combinam com o
  material.

Projeto com várias marcas? Cada uma tem mundo próprio. O Garimpo travou "nada das
cores nem da composição do Mamãe Virei Dev"; essa trava é o que impede tudo de
virar a mesma coisa.

### 3. Os tokens, antes de qualquer tela

Escreva os tokens no CSS (ou no tema do framework) antes de montar componente.
Modelo pronto em `modelos/tokens.css`. Regras em `referencias/02-cor.md`,
`referencias/03-tipografia.md` e `referencias/04-espaco-e-grade.md`.

- **Cor por papel, não por nome de cor:** fundo, superfície, rebaixo, tinta 1/2/3,
  linha, linha forte, ação (+ suave, + texto), estados (ok, alerta, erro, info,
  cada um com o seu suave). Escuro redefine os mesmos nomes.
- **Tipo:** no máximo 2 famílias + 1 mono opcional. Escala 1,25 a partir do corpo
  (15 a 17px). Título com tracking negativo, rótulo em maiúsculas com tracking
  positivo, número com `tabular-nums`.
- **Espaço:** base de 8px. 4px só dentro de componente pequeno.
- **Grade:** 12 colunas. Arranjos com tensão: 8/4, 7/5, 4/8, 3/9. 6/6 só quando
  os dois lados valem o mesmo.
- **Raio:** um valor por família de objeto (botão e campo, card, pílula).

Número fora dos tokens precisa de porquê escrito no código.

### 4. Moldura igual, miolo diferente

Ver `referencias/05-composicao.md`.

- **Moldura (igual em toda tela):** sobrelinha curta em maiúsculas na cor de ação,
  título grande com ponto final, uma linha de subtítulo, controles à direita na
  linha do título (no celular descem). É isso que faz o produto parecer um só.
- **Miolo (diferente em cada tela):** cada tela tem UMA estrutura dominante que diz
  o que ela é: número gigante, prontuário, calendário, linha do tempo, pilha de
  cartas, mapa, log com instrumentos, pódio, estante, extrato. Antes de montar,
  escreva: `Estrutura dominante: X. Por quê: Y.` Duas telas seguidas com a mesma
  forma (faixa de KPI + tabela, de novo) é reprovação.

### 5. A composição de cada tela ou página

Para página de venda ou site, faça a tabela de capítulos (ver
`modelos/composicao.md`): capítulo, função, pergunta do visitante, eixo e
colunas, peso, porquê. Para tela de sistema, basta a linha da estrutura dominante
mais o arranjo de colunas.

Regras que mais tiram a cara de IA:

- **Um único bloco cheio na cor de ação por tela.** O número ou a ação que mais
  importa. O resto em superfície.
- **Ritmo:** 1× de espaço quando o assunto continua, 2× quando muda, 3× na virada.
  Nunca todas as seções com o mesmo padding.
- **Costura entre seções:** algo atravessa a borda (o friso que morde o hero em
  −40px, a linha do gráfico que abre a próxima seção, a forma do mundo). Linha
  cinza de 1px e troca seca de fundo são preguiça.
- **Nunca card dentro de card.** Card é para coisa que se move junto (uma pessoa,
  uma ação). Lista é lista, tabela é tabela.
- **Pouco texto:** onde cabe um número, um gráfico ou um botão, não vai parágrafo.

### 6. Construir

Construa usando só os tokens. Ver `referencias/06-componentes.md` (botão, campo,
chip, número, card, gaveta, estado vazio, tabela), `referencias/07-imagem-e-icone.md`
e `referencias/08-movimento.md`.

Mínimos que não se negociam:

- Texto de leitura ≥ 15px (público amplo: 17px). 12–13px só para rótulo e metadado.
- Contraste AA: 4,5:1 texto, 3:1 elemento grande. Nos dois temas.
- Alvo de toque ≥ 44px. O CTA principal é o maior alvo da tela (48px).
- Funciona a 360px sem rolagem horizontal.
- Foco visível (anel de 2px na cor de foco, offset 2px).
- Toda animação some com `prefers-reduced-motion: reduce`.
- Ícone de uma biblioteca só, traço uniforme. Emoji como ícone: nunca.
- Imagem real sempre que existir. Sem imagem real, efeito desenhado com código ou
  nada. Foto de banco com gente sorrindo para a câmera: nunca.

### 7. Medir e corrigir

Ver `referencias/09-verificacao.md`. Obrigatório em toda tarefa que mexe em tela.

1. Rode `node <pasta-da-skill>/scripts/varredura.mjs <pasta-do-projeto>` e corrija
   o que ele apontar (hex solto, fonte demais, emoji em botão, roxo-azul, vidro,
   tamanho fora da escala, `transition: all`).
2. Abra a tela num navegador de verdade (extensão do Chrome, Playwright, o que
   tiver) em **360, 390 e 1440px**, claro e escuro.
3. Cole `scripts/medir-no-navegador.js` no console (ou rode pela ferramenta de
   JavaScript do navegador). Ele devolve rolagem horizontal, texto pequeno demais,
   alvo de toque pequeno, contraste ruim e imagem sem dimensão.
4. Passe `referencias/10-anti-ia.md` item por item, olhando o print.
5. Corrija e repita 2 a 4 até não sobrar falha. Só então diga que acabou.

Não deu para abrir navegador? Diga isso com todas as letras. Não declare "testado".

### 8. Deixar o DESIGN.md

Escreva (ou atualize) o `DESIGN.md` na raiz do projeto com `modelos/DESIGN.md`:
frontmatter com os tokens, atmosfera, cores e papéis, tipografia, componentes,
layout, regras daqui pra frente (moldura, estrutura dominante de cada tela com o
porquê, números, cards, imagem, acessibilidade) e a rotina de verificação. Sem
segredo, senha ou caminho de máquina dentro dele.

Com isso, o próximo agente (ou o próximo modelo, ou você daqui a um mês) segue o
mesmo design sem reexplicar nada.

## Modo revisão

Pediram para revisar ou "tirar a cara de IA" de algo pronto? Pule para o passo 7,
liste as falhas em ordem de dano (a que mais denuncia IA primeiro), depois volte
aos passos 2 a 5 só no que precisar. Não reescreva o que já funciona.

## Junto com outras skills

Se estiverem instaladas, use como complemento, sem trocar o método:

- **chicote**: página que precisa vender (história, oferta, medidas pelo público,
  nota até 100). A cara-propria entra nos passos 2–5 e no DESIGN.md.
- **impeccable**, **emil-design-eng**, **better-typography**: auditoria extra e
  acabamento fino no passo 7.
- **animate** / **review-animations**: quando o passo 6 pedir movimento de verdade.

## Mapa da pasta

| Arquivo | Quando ler |
|---|---|
| `referencias/01-mundo.md` | passo 2: como escolher material, luz, cor e voz |
| `referencias/02-cor.md` | passo 3: papéis, escuro, estados, cor por nicho/pessoa |
| `referencias/03-tipografia.md` | passo 3: pares que funcionam, escala, fórmula do título do hero |
| `referencias/04-espaco-e-grade.md` | passo 3: base 8, 12 colunas, container queries, ritmo |
| `referencias/05-composicao.md` | passos 4 e 5: moldura, catálogo de estruturas dominantes, costuras |
| `referencias/06-componentes.md` | passo 6: medidas de cada componente |
| `referencias/07-imagem-e-icone.md` | passo 6: imagem real, filtro de foto, prompt de imagem, ícone |
| `referencias/08-movimento.md` | passo 6: quando animar, duração, curva |
| `referencias/09-verificacao.md` | passo 7: a rotina no navegador |
| `referencias/10-anti-ia.md` | passo 7: a lista completa do que denuncia IA |
| `referencias/11-referencias-e-nichos.md` | passos 2 e 5: estudar referência sem copiar, direção por nicho, vitrine real, formulário |
| `casos/*.md` | sempre que quiser ver as regras aplicadas num projeto real |
| `modelos/DESIGN.md` | passo 8 |
| `modelos/tokens.css` | passo 3 |
| `modelos/composicao.md` | passo 5 |
| `scripts/varredura.mjs` | passo 7.1 |
| `scripts/medir-no-navegador.js` | passo 7.3 |
