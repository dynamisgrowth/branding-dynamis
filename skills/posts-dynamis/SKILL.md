---
name: "posts-dynamis"
description: "Cria posts únicos, carrosséis e stories de Instagram da Dynamis (ou de produtos dela) a partir da estratégia do mês e de imagens de referência, seguindo o design system Dynamis."
---

# Posts Dynamis

Use quando o Pedro pedir post, carrossel, story, criativos ou o conteúdo do mês da Dynamis (ou de um produto dela, como o Dynamis Finance), mandando a estratégia, um tema e/ou imagens de referência. Responda sempre em português e de forma direta.

## Entrada esperada
- Estratégia do mês ou tema (dor do público, oferta, produto, CTA) e quantos posts/formatos.
- Imagens de referência de estilo (opcional): analise o que faz a referência funcionar (hierarquia, elemento de marca, cor de destaque, composição) e adapte ao design system abaixo. Nunca copie texto ou marca da referência.
- Fotos (do Pedro, do time, do cliente) e prints de app (opcional).
- Se faltar o tema ou o objetivo, pergunte uma vez só. O resto, decida.

## Fluxo (sempre nesta ordem)
1. **Planejar**: proponha a lista de peças com formato de cada uma (post único, carrossel ou story), gancho, texto e CTA. Padrão do plano de redes: 8 posts no mês.
2. **Amostra para aprovação**: mostre o roteiro peça a peça e, para carrossel, uma prévia com todas as telas lado a lado. Espere o OK antes das finais.
3. **Gerar** as imagens finais.
4. **Conferir** cada imagem contra a área segura e as regras abaixo (desenhe o retângulo de 110 px numa cópia de checagem).
5. **Entregar**: PNGs numerados na ordem + um .zip com todos (o Pedro arrasta do zip para o Canva) + legenda com hashtags para cada peça. Se ele pedir edição no Canva, gere também PDF com texto editável.

## Formatos
- Post único e carrossel (feed): **1080×1350** (4:5).
- Story: 1080×1920.
- **Área segura: 110 px de margem nos 4 lados.** Todo texto, card com texto e a logo ficam dentro, com folga (~25 px; texto começando em x=135). Fotos, celulares, prints e a linha de conexão podem sair da área.

## Identidade visual (não mudar sem pedido)
- Cores: navy **#1E2A4A** (fundo), azul **#007AFF** (destaque, fixo), branco **#FFFFFF**, neutro **#131313**. Sem rosa, roxo ou preto puro de fundo. Fundo navy liso ou com brilho radial suave.
- Tipografia: **Montserrat**. Título em Light (300) com a palavra-chave em ExtraBold (800); palavra de impacto em Black (900). **Nunca itálico.** Etiqueta acima do título: 20 px, Bold, espaçamento 6 px, azul, caixa alta.
- **Uma só cor de destaque por peça** (o azul).
- Destaque/botão: bloco azul sólido atrás do texto.
- Logo: **só o D redondo** (logo-dynamis.png do artifact "Dynamis Brand Kit": https://claude.ai/artifact/QFTZQc1UoxK9PM8MBrikc1), 60 px, **canto superior direito, dentro da área segura**, mesma posição em todas as peças. Nunca escrever "DYNAMIS" ao lado.
- Marca d'água: o D pequeno e suave atrás dos títulos. Nunca gigante.
- **Proibido**: selos tipo "AUTOMAÇÃO COM IA", barrinha + bolinhas de paginação, emojis na arte, excesso de informação, efeitos exagerados, visual infantil.

## Composição
- **Pouca informação**: um título, no máximo uma linha de apoio e **um único card** de notificação por peça/tela.
- Card de notificação (vidro escuro rgba(16,24,48,.8), borda azul fina, ponto colorido, "agora"): sempre com contexto real do produto. Inteiro dentro da área segura.
- **Fotos de pessoas: foto inteira, sem recorte seco.** Tom frio (menos saturação, sombras azuladas), foto entrando pela direita e **degradê forte da esquerda** em navy, degradê embaixo e vinheta.
- Prints de app: dentro de mockup de celular (moldura escura arredondada, sombra, leve brilho azul). Se o print for menor que a tela, complete com a cor de fundo do app e amplie o conteúdo.
- Capa/post forte: dor do empresário em título grande, palavra-chave em Black com detalhe azul, linha de apoio curta, bloco de solução e CTA dentro da área segura.

## Carrossel conectado (padrão para carrossel)
- Monte as telas como **uma arte panorâmica** (1080 × N) e corte em telas de 1080×1350.
- Elementos que atravessam: **linha azul brilhante** contínua (começa na capa), celulares cortados entre duas telas, painéis de print inclinados. Textos e cards com texto **nunca** atravessam.
- Última tela: CTA de comentário (ex.: "Comente ORGANIZAR") + card de lead.

## Como produzir (técnico)
- Cada peça em HTML/CSS, renderizada com Chrome headless (Playwright, executable /usr/bin/google-chrome); panorama com viewport 1080×N e corte com PIL.
- Fonte Montserrat via npm (@fontsource/montserrat, .woff2) com @font-face local.
- Tratamento de foto com PIL. Tela de celular composta em 1170×2532.
- PDF com texto editável: page.pdf do Chrome, várias páginas.

## Legenda
- Abre com a dor em 1 a 2 linhas, solução em tópicos curtos com ✅, frase de efeito, CTA de comentário + salvar/compartilhar.
- 12 a 15 hashtags: amplas (#empreendedorismo #pequenasempresas #gestaoempresarial) + nicho do tema + #dynamis; sugerir 1 a 2 locais do RJ.
- Não prometer função que o produto ainda não tem: se o texto citar algo que não aparece nos prints, avisar antes de entregar.