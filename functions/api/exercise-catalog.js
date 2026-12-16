// Catálogo de exercícios profissionais do JL Code: 180 exercícios
// (60 por tecnologia; código com correção automática, quiz, lacunas e ordenar).
export const exerciseCatalog = [
 {
  "id": "html-title",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Meu primeiro título",
  "description": "O h1 é o título principal da página e o p guarda um parágrafo de texto. Juntos, eles são a base de qualquer página.",
  "goal": "Crie um único h1 com o seu nome (pelo menos 3 letras) e um p com uma frase que contenha a palavra \"aprender\", contando o que você quer aprender.",
  "points": 20,
  "apostilaSlug": "html-04",
  "hints": [
   "Título principal usa a tag h1: <h1>Seu nome</h1>.",
   "Parágrafo usa a tag p, logo abaixo do título.",
   "Exemplo de frase: <p>Quero aprender a criar sites.</p>"
  ],
  "solutionNote": "Um único h1 identifica o assunto da página para pessoas e buscadores; o parágrafo desenvolve a ideia. Evite vários h1 ou usar h1 só para deixar o texto grande.",
  "starterCode": "<h1>Meu nome</h1>\n<!-- Escreva abaixo um parágrafo contando o que você quer aprender -->",
  "solution": "<h1>Luana</h1>\n<p>Quero aprender a criar sites com HTML, CSS e JavaScript.</p>",
  "tests": [
   {
    "label": "Existe exatamente um h1",
    "check": {
     "kind": "count",
     "selector": "h1",
     "equals": 1
    }
   },
   {
    "label": "O h1 tem um nome de verdade (3+ letras)",
    "check": {
     "kind": "expr",
     "expression": "document.querySelector('h1').textContent.trim().length >= 3",
     "expected": true
    }
   },
   {
    "label": "Existe um parágrafo",
    "check": {
     "kind": "exists",
     "selector": "p"
    }
   },
   {
    "label": "O parágrafo fala em aprender",
    "check": {
     "kind": "text",
     "selector": "p",
     "includes": "aprender"
    }
   }
  ]
 },
 {
  "id": "html-quiz-o-que-e",
  "technology": "HTML",
  "type": "quiz",
  "level": "Básico",
  "title": "O que é HTML, afinal?",
  "description": "HTML é a linguagem de marcação que estrutura o conteúdo de uma página: títulos, textos, links, imagens e formulários.",
  "goal": "Escolha a afirmação correta sobre o papel do HTML em um site.",
  "points": 10,
  "apostilaSlug": "html-01",
  "hints": [
   "Pense em quem cuida da estrutura, quem cuida do visual e quem cuida do comportamento.",
   "HTML usa tags como <h1> e <p> para marcar o significado do conteúdo.",
   "CSS estiliza e JavaScript dá comportamento; sobra um papel para o HTML."
  ],
  "solutionNote": "HTML marca a estrutura e o significado do conteúdo. O visual fica com o CSS e a interatividade, com o JavaScript.",
  "options": [
   "HTML é uma linguagem de programação que roda no servidor",
   "HTML estrutura e dá significado ao conteúdo da página",
   "HTML serve apenas para deixar a página colorida",
   "HTML substitui o navegador na hora de exibir o site"
  ],
  "answer": 1,
  "explanation": "HTML é linguagem de marcação: ele organiza títulos, parágrafos, links e demais conteúdos. Cor e layout são trabalho do CSS; cliques e lógica, do JavaScript."
 },
 {
  "id": "html-documento-basico",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Documento HTML completo",
  "description": "Toda página começa com <!doctype html>, declara o idioma com lang e separa metadados (head) do conteúdo visível (body).",
  "goal": "Monte um documento completo: doctype, html com lang=\"pt-BR\", head com o title \"Minha primeira página\" e body com um h1.",
  "points": 20,
  "apostilaSlug": "html-02",
  "hints": [
   "A primeira linha é sempre <!doctype html>.",
   "O idioma vai na tag de abertura: <html lang=\"pt-BR\">.",
   "O title fica dentro do head; o h1, dentro do body."
  ],
  "solutionNote": "O doctype ativa o modo padrão do navegador, o lang ajuda leitores de tela e buscadores, e o title é o nome da página na aba e nos resultados de busca.",
  "starterCode": "<!doctype html>\n<html>\n  <head>\n    <meta charset=\"utf-8\">\n    <!-- Falta o título da aba aqui -->\n  </head>\n  <body>\n    <!-- Escreva um h1 aqui -->\n  </body>\n</html>",
  "solution": "<!doctype html>\n<html lang=\"pt-BR\">\n  <head>\n    <meta charset=\"utf-8\">\n    <title>Minha primeira página</title>\n  </head>\n  <body>\n    <h1>Olá, mundo!</h1>\n    <p>Esta é a minha primeira página completa.</p>\n  </body>\n</html>",
  "tests": [
   {
    "label": "O documento começa com doctype",
    "check": {
     "kind": "code",
     "matches": "^\\s*<!doctype html>",
     "flags": "i"
    }
   },
   {
    "label": "O idioma pt-BR está declarado",
    "check": {
     "kind": "attr",
     "selector": "html",
     "name": "lang",
     "equals": "pt-BR"
    }
   },
   {
    "label": "O title é \"Minha primeira página\"",
    "check": {
     "kind": "text",
     "selector": "title",
     "equals": "Minha primeira página"
    }
   },
   {
    "label": "Existe um h1 no corpo da página",
    "check": {
     "kind": "exists",
     "selector": "body h1"
    }
   }
  ]
 },
 {
  "id": "html-fill-estrutura",
  "technology": "HTML",
  "type": "fill",
  "level": "Básico",
  "title": "Complete a estrutura",
  "description": "A estrutura mínima de um documento HTML tem doctype, html, head e body, sempre nessa ordem de abertura e fechamento.",
  "goal": "Preencha as lacunas com os nomes das tags que completam o documento.",
  "points": 20,
  "apostilaSlug": "html-02",
  "hints": [
   "A primeira lacuna declara o tipo do documento.",
   "Metadados e title vivem na seção head.",
   "O conteúdo visível vive no body."
  ],
  "solutionNote": "doctype avisa o navegador, head guarda informações sobre a página e body guarda o que a pessoa vê.",
  "template": "<!{{1}} html>\n<html lang=\"pt-BR\">\n  <{{2}}>\n    <meta charset=\"utf-8\">\n    <title>Minha página</title>\n  </head>\n  <{{3}}>\n    <h1>Olá!</h1>\n  </body>\n</html>",
  "blanks": [
   {
    "answer": "doctype",
    "alternatives": []
   },
   {
    "answer": "head",
    "alternatives": []
   },
   {
    "answer": "body",
    "alternatives": []
   }
  ]
 },
 {
  "id": "html-paragrafos",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Sobre mim em parágrafos",
  "description": "Cada ideia nova merece um parágrafo próprio. A tag br quebra a linha sem começar um parágrafo novo, útil em endereços e versos.",
  "goal": "Crie uma página \"Sobre mim\" com um h1, pelo menos dois parágrafos e uma quebra de linha <br> dentro de um deles (por exemplo, separando cidade e estado).",
  "points": 20,
  "apostilaSlug": "html-05",
  "hints": [
   "Use um p para cada bloco de texto.",
   "A quebra de linha é <br>, sem tag de fechamento.",
   "Exemplo: <p>Moro em São Paulo.<br>Estudo programação à noite.</p>"
  ],
  "solutionNote": "Parágrafos separados facilitam a leitura e a navegação por leitores de tela. O br é só para quebras que fazem parte do conteúdo, não para dar espaçamento visual.",
  "starterCode": "<h1>Sobre mim</h1>\n<p>Escreva aqui quem você é.</p>\n<!-- Adicione um segundo parágrafo com uma quebra de linha -->",
  "solution": "<h1>Sobre mim</h1>\n<p>Sou estudante de programação e estou construindo meu primeiro site.</p>\n<p>Moro em São Paulo, SP.<br>Estudo um pouco todos os dias depois do trabalho.</p>",
  "tests": [
   {
    "label": "Existe um h1",
    "check": {
     "kind": "count",
     "selector": "h1",
     "equals": 1
    }
   },
   {
    "label": "Existem pelo menos dois parágrafos",
    "check": {
     "kind": "count",
     "selector": "p",
     "min": 2
    }
   },
   {
    "label": "Existe uma quebra de linha <br>",
    "check": {
     "kind": "exists",
     "selector": "p br"
    }
   }
  ]
 },
 {
  "id": "html-enfase",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Ênfase com strong e em",
  "description": "strong marca importância (o navegador mostra em negrito) e em marca ênfase na leitura (itálico). O significado vem antes do visual.",
  "goal": "Escreva um aviso em um parágrafo destacando a parte mais importante com strong e uma palavra com ênfase usando em.",
  "points": 20,
  "apostilaSlug": "html-06",
  "hints": [
   "Envolva o trecho importante: <strong>texto</strong>.",
   "Para ênfase de leitura: <em>texto</em>.",
   "Os dois ficam dentro do mesmo parágrafo do aviso."
  ],
  "solutionNote": "Leitores de tela podem mudar a entonação em strong e em. Usar b e i só pelo visual perde esse significado.",
  "starterCode": "<h1>Aviso da turma</h1>\n<p>A prova final será na sexta-feira. Não se esqueça de revisar as apostilas.</p>\n<!-- Destaque a parte importante e dê ênfase a uma palavra -->",
  "solution": "<h1>Aviso da turma</h1>\n<p><strong>A prova final será na sexta-feira.</strong> Não se esqueça de <em>revisar</em> as apostilas.</p>",
  "tests": [
   {
    "label": "Existe um destaque com strong",
    "check": {
     "kind": "exists",
     "selector": "p strong"
    }
   },
   {
    "label": "Existe uma ênfase com em",
    "check": {
     "kind": "exists",
     "selector": "p em"
    }
   },
   {
    "label": "O aviso continua em um parágrafo",
    "check": {
     "kind": "exists",
     "selector": "p"
    }
   }
  ]
 },
 {
  "id": "html-order-cabecalhos",
  "technology": "HTML",
  "type": "order",
  "level": "Básico",
  "title": "Hierarquia de títulos",
  "description": "Títulos formam um sumário: h1 é o tema, h2 abre seções e o texto vem depois de cada título, sem pular níveis.",
  "goal": "Coloque as linhas na ordem de uma página bem estruturada.",
  "points": 20,
  "apostilaSlug": "html-04",
  "hints": [
   "Comece pelo título principal da página.",
   "Depois do h1, cada seção abre com h2 seguido do seu parágrafo.",
   "Nunca coloque um parágrafo de seção antes do título dela."
  ],
  "solutionNote": "Uma hierarquia sem saltos (h1 → h2 → h3) permite navegar pelo sumário da página com teclado e leitor de tela.",
  "lines": [
   "<h1>Guia de estudos</h1>",
   "<h2>HTML</h2>",
   "<p>Estruture o conteúdo da página.</p>",
   "<h2>CSS</h2>",
   "<p>Cuide do visual e do layout.</p>"
  ]
 },
 {
  "id": "html-listas",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Lista de estudos",
  "description": "A lista não ordenada (ul) agrupa itens sem ordem obrigatória; cada item é um li. É a estrutura de menus e listas de compras.",
  "goal": "Crie um h1 e uma lista não ordenada com pelo menos 3 itens do que você vai estudar esta semana.",
  "points": 20,
  "apostilaSlug": "html-07",
  "hints": [
   "A lista abre com <ul> e fecha com </ul>.",
   "Cada item fica entre <li> e </li>.",
   "Adicione itens até ter pelo menos três."
  ],
  "solutionNote": "Usar ul/li comunica que aqueles textos formam um conjunto; leitores de tela anunciam quantos itens a lista tem.",
  "starterCode": "<h1>Estudos da semana</h1>\n<ul>\n  <li>HTML</li>\n  <!-- Adicione mais itens aqui -->\n</ul>",
  "solution": "<h1>Estudos da semana</h1>\n<ul>\n  <li>HTML: títulos e parágrafos</li>\n  <li>CSS: cores e espaçamentos</li>\n  <li>JavaScript: primeiros cliques</li>\n  <li>Revisar as anotações</li>\n</ul>",
  "tests": [
   {
    "label": "Existe uma lista não ordenada",
    "check": {
     "kind": "exists",
     "selector": "ul"
    }
   },
   {
    "label": "A lista tem pelo menos 3 itens",
    "check": {
     "kind": "count",
     "selector": "ul li",
     "min": 3
    }
   },
   {
    "label": "Existe um título h1",
    "check": {
     "kind": "exists",
     "selector": "h1"
    }
   }
  ]
 },
 {
  "id": "html-lista-ordenada",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Receita passo a passo",
  "description": "Quando a ordem importa — receita, instruções, ranking — a lista certa é a ordenada (ol), que numera os itens automaticamente.",
  "goal": "Escreva uma receita simples com h1 e uma lista ordenada de pelo menos 4 passos.",
  "points": 20,
  "apostilaSlug": "html-08",
  "hints": [
   "Troque ul por ol para ganhar a numeração automática.",
   "Cada passo é um li, na ordem em que acontece.",
   "Não escreva os números à mão: o navegador numera."
  ],
  "solutionNote": "A numeração automática se ajusta sozinha se você inserir um passo no meio, e o leitor de tela anuncia a posição de cada item.",
  "starterCode": "<h1>Bolo de caneca</h1>\n<ol>\n  <li>Misture os ingredientes secos na caneca.</li>\n  <li>Adicione o leite e mexa bem.</li>\n  <!-- Continue a receita -->\n</ol>",
  "solution": "<h1>Bolo de caneca</h1>\n<ol>\n  <li>Misture os ingredientes secos na caneca.</li>\n  <li>Adicione o leite e mexa bem.</li>\n  <li>Leve ao micro-ondas por 2 minutos.</li>\n  <li>Espere esfriar um pouco e sirva.</li>\n</ol>",
  "tests": [
   {
    "label": "Existe uma lista ordenada",
    "check": {
     "kind": "exists",
     "selector": "ol"
    }
   },
   {
    "label": "A receita tem pelo menos 4 passos",
    "check": {
     "kind": "count",
     "selector": "ol li",
     "min": 4
    }
   },
   {
    "label": "Existe um título h1",
    "check": {
     "kind": "exists",
     "selector": "h1"
    }
   }
  ]
 },
 {
  "id": "html-quiz-listas",
  "technology": "HTML",
  "type": "quiz",
  "level": "Básico",
  "title": "Lista ordenada ou não?",
  "description": "ul é para conjuntos sem ordem (ingredientes, menu); ol é para sequências em que a posição importa (passos, ranking).",
  "goal": "Você vai listar os 3 primeiros colocados de um campeonato. Qual estrutura é a mais correta?",
  "points": 10,
  "apostilaSlug": "html-08",
  "hints": [
   "Pense se trocar a ordem dos itens mudaria o significado.",
   "Ranking tem primeiro, segundo e terceiro: a posição importa.",
   "A tag que numera automaticamente é a ol."
  ],
  "solutionNote": "Em um ranking, a ordem é a informação. A ol numera os itens e comunica essa sequência para qualquer tecnologia de leitura.",
  "options": [
   "Uma ul, porque listas nunca têm ordem",
   "Vários parágrafos separados por <br>",
   "Uma ol, porque a posição de cada colocado importa",
   "Uma tabela, porque ranking é sempre tabela"
  ],
  "answer": 2,
  "explanation": "A ol representa uma sequência ordenada: o navegador numera e o leitor de tela anuncia \"item 1 de 3\", \"item 2 de 3\" e assim por diante."
 },
 {
  "id": "html-links",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Links e imagens",
  "description": "A tag a cria links com o atributo href e a tag img exibe imagens com src e um texto alternativo (alt) que descreve a imagem.",
  "goal": "Adicione uma imagem com alt descritivo e um link para um site que você gosta, com href começando com https:// e texto que explique o destino.",
  "points": 20,
  "apostilaSlug": "html-09",
  "hints": [
   "O destino do link vai em href=\"https://...\".",
   "A imagem precisa de alt=\"descrição da imagem\".",
   "Evite texto de link genérico como \"clique aqui\": diga para onde ele leva."
  ],
  "solutionNote": "O alt é lido quando a imagem não carrega ou para quem usa leitor de tela. Texto de link descritivo ajuda todo mundo a decidir se vale o clique.",
  "starterCode": "<h1>Meu site favorito</h1>\n<img src=\"https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=500&q=80\">\n<p><a href=\"#\">Clique aqui</a></p>\n<!-- Descreva a imagem com alt e aponte o link para um site real -->",
  "solution": "<h1>Meu site favorito</h1>\n<img src=\"https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=500&q=80\" alt=\"Pessoa estudando programação em um notebook\">\n<p><a href=\"https://developer.mozilla.org/pt-BR/\">Consultar a documentação na MDN</a></p>",
  "tests": [
   {
    "label": "Existe uma imagem",
    "check": {
     "kind": "exists",
     "selector": "img"
    }
   },
   {
    "label": "A imagem tem texto alternativo (alt)",
    "check": {
     "kind": "attr",
     "selector": "img",
     "name": "alt",
     "exists": true
    }
   },
   {
    "label": "O link aponta para um endereço https",
    "check": {
     "kind": "attr",
     "selector": "a",
     "name": "href",
     "includes": "https://"
    }
   },
   {
    "label": "O texto do link é descritivo (mais de 10 letras)",
    "check": {
     "kind": "expr",
     "expression": "document.querySelector('a').textContent.trim().length > 10",
     "expected": true
    }
   }
  ]
 },
 {
  "id": "html-imagem-figura",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Figura com legenda",
  "description": "A tag figure agrupa uma imagem e sua legenda (figcaption), deixando claro que os dois formam uma unidade.",
  "goal": "Monte uma figure com uma imagem com alt e uma legenda em figcaption explicando a foto.",
  "points": 20,
  "apostilaSlug": "html-11",
  "hints": [
   "A estrutura é <figure> imagem + <figcaption>legenda</figcaption> </figure>.",
   "O alt descreve a imagem; a legenda complementa, não repete o alt.",
   "A legenda fica dentro da figure, depois da imagem."
  ],
  "solutionNote": "figure/figcaption associam legenda e imagem semanticamente, o que ajuda leitores de tela e buscadores de imagem.",
  "starterCode": "<h1>Minha cidade</h1>\n<figure>\n  <img src=\"https://images.unsplash.com/photo-1449824913935-59a10b8d2000?auto=format&fit=crop&w=600&q=80\">\n  <!-- Adicione o alt na imagem e a legenda aqui -->\n</figure>",
  "solution": "<h1>Minha cidade</h1>\n<figure>\n  <img src=\"https://images.unsplash.com/photo-1449824913935-59a10b8d2000?auto=format&fit=crop&w=600&q=80\" alt=\"Avenida movimentada ao entardecer, com prédios dos dois lados\">\n  <figcaption>Avenida central no fim da tarde, horário de maior movimento.</figcaption>\n</figure>",
  "tests": [
   {
    "label": "Existe uma figure com imagem",
    "check": {
     "kind": "exists",
     "selector": "figure img"
    }
   },
   {
    "label": "A imagem tem alt",
    "check": {
     "kind": "attr",
     "selector": "figure img",
     "name": "alt",
     "exists": true
    }
   },
   {
    "label": "Existe uma legenda figcaption",
    "check": {
     "kind": "exists",
     "selector": "figure figcaption"
    }
   }
  ]
 },
 {
  "id": "html-fill-links",
  "technology": "HTML",
  "type": "fill",
  "level": "Básico",
  "title": "Link em nova aba, com segurança",
  "description": "target=\"_blank\" abre o link em nova aba e rel=\"noopener\" impede que a página aberta controle a sua.",
  "goal": "Complete os atributos do link que abre em nova aba.",
  "points": 20,
  "apostilaSlug": "html-09",
  "hints": [
   "O atributo que escolhe onde o link abre é o target.",
   "O valor \"_blank\" significa nova aba.",
   "A proteção vai no atributo rel, com o valor noopener."
  ],
  "solutionNote": "Sem rel=\"noopener\", a página aberta pode redirecionar a sua aba original. É um cuidado simples e profissional.",
  "template": "<p>Consulte a <a href=\"https://developer.mozilla.org/pt-BR/\" {{1}}=\"_blank\" {{2}}=\"noopener\">documentação da MDN</a> em outra aba.</p>",
  "blanks": [
   {
    "answer": "target",
    "alternatives": []
   },
   {
    "answer": "rel",
    "alternatives": []
   }
  ]
 },
 {
  "id": "html-quiz-alt",
  "technology": "HTML",
  "type": "quiz",
  "level": "Básico",
  "title": "Para que serve o alt?",
  "description": "O atributo alt guarda a descrição textual da imagem, usada quando ela não pode ser vista ou carregada.",
  "goal": "Qual é a função principal do atributo alt em uma imagem?",
  "points": 10,
  "apostilaSlug": "html-10",
  "hints": [
   "Pense em quem navega sem enxergar a tela.",
   "Também pense no que aparece se a imagem falhar ao carregar.",
   "O alt não é legenda nem título: é a descrição da imagem."
  ],
  "solutionNote": "Um bom alt transmite a informação da imagem em palavras. Imagem puramente decorativa leva alt=\"\" vazio para ser ignorada pelo leitor de tela.",
  "options": [
   "Deixar a imagem mais bonita no celular",
   "Descrever a imagem para leitores de tela e quando ela não carrega",
   "Guardar o endereço do arquivo da imagem",
   "Fazer a imagem virar um link"
  ],
  "answer": 1,
  "explanation": "O alt é a alternativa textual da imagem: leitores de tela o leem em voz alta e o navegador o mostra se o arquivo falhar."
 },
 {
  "id": "html-ancoras",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Links internos da página",
  "description": "Um link com href=\"#sobre\" leva até o elemento com id=\"sobre\" na mesma página. É assim que menus de uma página só funcionam.",
  "goal": "Crie uma navegação com links para #sobre e #contato e as duas seções correspondentes, cada uma com seu id e um h2.",
  "points": 20,
  "apostilaSlug": "html-37",
  "hints": [
   "O href interno começa com #: href=\"#sobre\".",
   "O destino é o elemento com o mesmo id, sem o #: id=\"sobre\".",
   "Repita o par link + seção para o contato."
  ],
  "solutionNote": "Âncoras internas precisam casar href e id exatamente. Elas também alimentam o \"pular para o conteúdo\" usado por quem navega por teclado.",
  "starterCode": "<h1>Meu portfólio</h1>\n<nav>\n  <a href=\"#sobre\">Sobre</a>\n  <!-- Adicione o link para o contato -->\n</nav>\n<section id=\"sobre\">\n  <h2>Sobre mim</h2>\n  <p>Sou estudante de programação.</p>\n</section>\n<!-- Crie a seção de contato -->",
  "solution": "<h1>Meu portfólio</h1>\n<nav>\n  <a href=\"#sobre\">Sobre</a>\n  <a href=\"#contato\">Contato</a>\n</nav>\n<section id=\"sobre\">\n  <h2>Sobre mim</h2>\n  <p>Sou estudante de programação.</p>\n</section>\n<section id=\"contato\">\n  <h2>Contato</h2>\n  <p>Escreva para mim pelo e-mail da turma.</p>\n</section>",
  "tests": [
   {
    "label": "Existe link para #sobre",
    "check": {
     "kind": "exists",
     "selector": "a[href=\"#sobre\"]"
    }
   },
   {
    "label": "Existe a seção #sobre",
    "check": {
     "kind": "exists",
     "selector": "section#sobre"
    }
   },
   {
    "label": "Existe link para #contato",
    "check": {
     "kind": "exists",
     "selector": "a[href=\"#contato\"]"
    }
   },
   {
    "label": "Existe a seção #contato com título",
    "check": {
     "kind": "exists",
     "selector": "section#contato h2"
    }
   }
  ]
 },
 {
  "id": "html-comentarios",
  "technology": "HTML",
  "type": "code",
  "level": "Básico",
  "title": "Comentários que organizam",
  "description": "Comentários <!-- assim --> não aparecem na página, mas ajudam quem lê o código a entender cada parte.",
  "goal": "Monte uma página com h1 e parágrafo e inclua pelo menos um comentário HTML explicando uma seção do código.",
  "points": 20,
  "apostilaSlug": "html-33",
  "hints": [
   "Comentário abre com <!-- e fecha com -->.",
   "Escreva dentro dele para que serve aquela parte do código.",
   "O comentário pode ficar logo acima do h1."
  ],
  "solutionNote": "Comentários bons explicam o porquê, não repetem o óbvio. Eles somem na tela, mas ficam no código para a equipe (e para você daqui a um mês).",
  "starterCode": "<h1>Página da turma</h1>\n<p>Bem-vindo ao nosso espaço de estudos.</p>",
  "solution": "<!-- Cabeçalho da página da turma -->\n<h1>Página da turma</h1>\n<!-- Texto de boas-vindas -->\n<p>Bem-vindo ao nosso espaço de estudos.</p>",
  "tests": [
   {
    "label": "Existe um comentário HTML no código",
    "check": {
     "kind": "code",
     "includes": "<!--"
    }
   },
   {
    "label": "Existe um h1",
    "check": {
     "kind": "exists",
     "selector": "h1"
    }
   },
   {
    "label": "Existe um parágrafo",
    "check": {
     "kind": "exists",
     "selector": "p"
    }
   }
  ]
 },
 {
  "id": "html-order-documento",
  "technology": "HTML",
  "type": "order",
  "level": "Básico",
  "title": "Ordem do documento",
  "description": "Um documento HTML sempre segue a mesma espinha dorsal: doctype, html, head com title, e body com o conteúdo.",
  "goal": "Coloque as linhas na ordem correta de um documento completo.",
  "points": 20,
  "apostilaSlug": "html-02",
  "hints": [
   "A primeira linha declara o tipo do documento.",
   "O head vem antes do body e guarda o title.",
   "As tags de fechamento espelham as de abertura."
  ],
  "solutionNote": "Essa ordem é o contrato com o navegador: metadados primeiro, conteúdo depois, tudo dentro do html.",
  "lines": [
   "<!doctype html>",
   "<html lang=\"pt-BR\">",
   "<head>",
   "<title>Minha página</title>",
   "</head>",
   "<body><h1>Olá!</h1></body>",
   "</html>"
  ]
 },
 {
  "id": "html-quiz-head-body",
  "technology": "HTML",
  "type": "quiz",
  "level": "Básico",
  "title": "head ou body?",
  "description": "O head guarda informações sobre a página (title, metadados); o body guarda tudo o que aparece na tela.",
  "goal": "Onde deve ficar a tag <title> de uma página?",
  "points": 10,
  "apostilaSlug": "html-03",
  "hints": [
   "O title aparece na aba do navegador, não no meio da página.",
   "Informações sobre a página ficam na seção de metadados.",
   "A seção de metadados se chama head."
  ],
  "solutionNote": "title, meta e links de CSS vivem no head. Títulos visíveis (h1), textos e imagens vivem no body.",
  "options": [
   "Dentro do body, logo após o h1",
   "Dentro do head, junto dos metadados",
   "Depois do fechamento do html",
   "Dentro de um parágrafo no topo"
  ],
  "answer": 1,
  "explanation": "O title é um metadado: ele nomeia a aba e o resultado de busca, e por isso fica no head, não no conteúdo visível."
 },
 {
  "id": "html-semantic",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Página semântica",
  "description": "Tags semânticas como header, main, article e footer dizem o papel de cada parte da página, em vez de divs genéricas.",
  "goal": "Monte uma notícia curta com header (com o h1), main contendo um article com h2 e parágrafo, e footer. Use apenas um h1.",
  "points": 40,
  "apostilaSlug": "html-14",
  "hints": [
   "O topo da página é o header; o rodapé, o footer.",
   "O conteúdo principal vai em um único main.",
   "A notícia em si é um article dentro do main, com seu h2."
  ],
  "solutionNote": "Landmarks semânticos permitem pular direto ao conteúdo principal com leitor de tela e deixam o código legível para a equipe.",
  "starterCode": "<header><h1>Jornal da JL Code</h1></header>\n<main>\n  <p>Escreva a notícia aqui.</p>\n</main>\n<!-- Falta o article da notícia e o rodapé -->",
  "solution": "<header><h1>Jornal da JL Code</h1></header>\n<main>\n  <article>\n    <h2>Turma conclui o módulo de HTML</h2>\n    <p>Os alunos publicaram suas primeiras páginas nesta semana.</p>\n  </article>\n</main>\n<footer>Feito pela turma da JL Code</footer>",
  "tests": [
   {
    "label": "Existe um header",
    "check": {
     "kind": "exists",
     "selector": "header"
    }
   },
   {
    "label": "Existe um main com article",
    "check": {
     "kind": "exists",
     "selector": "main article"
    }
   },
   {
    "label": "O article tem um h2",
    "check": {
     "kind": "exists",
     "selector": "article h2"
    }
   },
   {
    "label": "Existe um footer",
    "check": {
     "kind": "exists",
     "selector": "footer"
    }
   },
   {
    "label": "Existe exatamente um h1",
    "check": {
     "kind": "count",
     "selector": "h1",
     "equals": 1
    }
   }
  ]
 },
 {
  "id": "html-nav",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Navegação principal",
  "description": "A tag nav marca o bloco de links de navegação; dentro dela, uma lista ul organiza os itens do menu.",
  "goal": "Crie um header com o nome do site e um nav contendo uma lista com pelo menos 3 links.",
  "points": 40,
  "apostilaSlug": "html-13",
  "hints": [
   "O nav fica dentro do header, ao lado do nome do site.",
   "Menu é lista: ul com um li para cada link.",
   "Cada li guarda um a com href."
  ],
  "solutionNote": "nav + lista é o padrão que leitores de tela reconhecem como menu, anunciando quantos itens ele tem.",
  "starterCode": "<header>\n  <strong>JL Code</strong>\n  <nav>\n    <a href=\"#inicio\">Início</a>\n  </nav>\n</header>\n<!-- Transforme o menu em lista com pelo menos 3 links -->",
  "solution": "<header>\n  <strong>JL Code</strong>\n  <nav aria-label=\"Navegação principal\">\n    <ul>\n      <li><a href=\"#inicio\">Início</a></li>\n      <li><a href=\"#cursos\">Cursos</a></li>\n      <li><a href=\"#contato\">Contato</a></li>\n    </ul>\n  </nav>\n</header>",
  "tests": [
   {
    "label": "Existe um header com nav",
    "check": {
     "kind": "exists",
     "selector": "header nav"
    }
   },
   {
    "label": "O menu é uma lista",
    "check": {
     "kind": "exists",
     "selector": "nav ul li"
    }
   },
   {
    "label": "O menu tem pelo menos 3 links",
    "check": {
     "kind": "count",
     "selector": "nav a",
     "min": 3
    }
   }
  ]
 },
 {
  "id": "html-aside",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Conteúdo complementar",
  "description": "O aside guarda conteúdo relacionado, mas não essencial: links extras, caixa do autor, publicidade. Se remover, o texto principal continua fazendo sentido.",
  "goal": "Monte um main com um article e um aside ao lado com um h2 \"Leia também\" e pelo menos 2 links.",
  "points": 40,
  "apostilaSlug": "html-15",
  "hints": [
   "O article guarda o texto principal.",
   "O aside é irmão do article, dentro do main.",
   "Dentro do aside: h2 e uma lista de links."
  ],
  "solutionNote": "Separar o complementar do principal ajuda leitores de tela e mecanismos de busca a entenderem o que é o conteúdo central.",
  "starterCode": "<main>\n  <article>\n    <h1>Como estudar programação</h1>\n    <p>Estude um pouco todos os dias e pratique o código.</p>\n  </article>\n  <!-- Adicione o conteúdo complementar aqui -->\n</main>",
  "solution": "<main>\n  <article>\n    <h1>Como estudar programação</h1>\n    <p>Estude um pouco todos os dias e pratique o código.</p>\n  </article>\n  <aside>\n    <h2>Leia também</h2>\n    <ul>\n      <li><a href=\"#html\">Guia de HTML</a></li>\n      <li><a href=\"#css\">Guia de CSS</a></li>\n    </ul>\n  </aside>\n</main>",
  "tests": [
   {
    "label": "Existe um article no main",
    "check": {
     "kind": "exists",
     "selector": "main article"
    }
   },
   {
    "label": "Existe um aside",
    "check": {
     "kind": "exists",
     "selector": "aside"
    }
   },
   {
    "label": "O aside tem título h2",
    "check": {
     "kind": "exists",
     "selector": "aside h2"
    }
   },
   {
    "label": "O aside tem pelo menos 2 links",
    "check": {
     "kind": "count",
     "selector": "aside a",
     "min": 2
    }
   }
  ]
 },
 {
  "id": "html-quiz-semantica",
  "technology": "HTML",
  "type": "quiz",
  "level": "Intermediário",
  "title": "div, section ou article?",
  "description": "article é um conteúdo independente (post, notícia, cartão); section agrupa um tema com título; div não significa nada, só agrupa para estilizar.",
  "goal": "Um post de blog que faz sentido sozinho, fora da página, deve ser marcado como:",
  "points": 10,
  "apostilaSlug": "html-14",
  "hints": [
   "Pergunte: esse conteúdo se sustenta sozinho, como em um feed?",
   "section é um capítulo temático da página.",
   "div é o último recurso, sem significado."
  ],
  "solutionNote": "Se o conteúdo pode ser distribuído de forma independente (feed, compartilhamento), ele é um article. Seções temáticas da página são section; div fica para agrupamento visual.",
  "options": [
   "div, porque tudo pode ser div",
   "article, porque é um conteúdo independente",
   "aside, porque blog é conteúdo complementar",
   "nav, porque posts têm links"
  ],
  "answer": 1,
  "explanation": "Posts, notícias e cartões de produto são articles clássicos: completos por si sós, com título e texto próprios."
 },
 {
  "id": "html-div-span",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Agrupando com div e span",
  "description": "div agrupa blocos e span marca um trecho dentro do texto. Com classes, eles viram os ganchos que o CSS usa para estilizar.",
  "goal": "Crie um cartão: uma div com a classe \"card\", um h2 com o nome do curso e um parágrafo com o preço dentro de um span com a classe \"preco\".",
  "points": 40,
  "apostilaSlug": "html-16",
  "hints": [
   "A classe vai no atributo class=\"card\" da div.",
   "O span fica dentro do parágrafo, só em volta do preço.",
   "Exemplo: <p>Investimento: <span class=\"preco\">R$ 49</span></p>"
  ],
  "solutionNote": "Classes nomeiam o papel visual do elemento para o CSS. Use div/span quando nenhuma tag semântica descreve aquele agrupamento.",
  "starterCode": "<div>\n  <h2>Curso de HTML</h2>\n  <p>Investimento: R$ 49 por mês</p>\n</div>\n<!-- Adicione as classes e destaque o preço -->",
  "solution": "<div class=\"card\">\n  <h2>Curso de HTML</h2>\n  <p>Aprenda a estruturar páginas do zero.</p>\n  <p>Investimento: <span class=\"preco\">R$ 49</span> por mês</p>\n</div>",
  "tests": [
   {
    "label": "Existe uma div com a classe card",
    "check": {
     "kind": "class",
     "selector": "div",
     "name": "card"
    }
   },
   {
    "label": "O cartão tem um título h2",
    "check": {
     "kind": "exists",
     "selector": "div.card h2"
    }
   },
   {
    "label": "O preço está em um span.preco",
    "check": {
     "kind": "exists",
     "selector": "p span.preco"
    }
   }
  ]
 },
 {
  "id": "exam-html-article",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Artigo com ênfase e data",
  "description": "Um article completo tem título, texto com destaque e a data de publicação marcada com time e o atributo datetime legível por máquinas.",
  "goal": "Estruture um artigo com h2, parágrafo contendo um strong e um time com datetime no formato AAAA-MM-DD.",
  "points": 40,
  "apostilaSlug": "html-41",
  "hints": [
   "O artigo abre com <article> e o título é um h2.",
   "Destaque a mensagem principal com strong.",
   "A data: <time datetime=\"2026-12-16\">16 de dezembro de 2026</time>."
  ],
  "solutionNote": "O datetime entrega a data em formato padronizado para buscadores e agendas, enquanto o texto mostra a data do jeito que pessoas leem.",
  "starterCode": "<article>\n  <h2>Como estudar melhor</h2>\n  <p>Estude um pouco todos os dias e pratique o código.</p>\n</article>\n<!-- Destaque a parte importante e adicione a data -->",
  "solution": "<article>\n  <h2>Como estudar melhor</h2>\n  <p>Estude um pouco todos os dias e <strong>pratique o código</strong>.</p>\n  <p>Publicado em <time datetime=\"2026-12-16\">16 de dezembro de 2026</time>.</p>\n</article>",
  "tests": [
   {
    "label": "Existe um article com h2",
    "check": {
     "kind": "exists",
     "selector": "article h2"
    }
   },
   {
    "label": "Existe um destaque com strong",
    "check": {
     "kind": "exists",
     "selector": "article strong"
    }
   },
   {
    "label": "Existe um time com datetime",
    "check": {
     "kind": "attr",
     "selector": "time",
     "name": "datetime",
     "exists": true
    }
   },
   {
    "label": "O datetime está no formato AAAA-MM-DD",
    "check": {
     "kind": "code",
     "matches": "datetime=\"\\d{4}-\\d{2}-\\d{2}\""
    }
   }
  ]
 },
 {
  "id": "html-tabela",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Tabela de horários",
  "description": "Tabelas organizam dados em linhas e colunas: caption dá o título, th marca cabeçalhos e td guarda cada célula de dado.",
  "goal": "Crie uma tabela com caption, cabeçalho com pelo menos 2 th e corpo com pelo menos 2 linhas de dados.",
  "points": 40,
  "apostilaSlug": "html-17",
  "hints": [
   "A estrutura é table > caption + thead + tbody.",
   "Cabeçalhos de coluna são th dentro do thead.",
   "Cada linha do tbody é um tr com seus td."
  ],
  "solutionNote": "caption e th permitem que o leitor de tela anuncie \"coluna Dia, linha Segunda\" ao navegar pelas células. Tabela é para dados, não para layout.",
  "starterCode": "<h1>Horários da turma</h1>\n<table>\n  <tr><td>Segunda</td><td>HTML</td></tr>\n</table>\n<!-- Adicione caption, cabeçalho e mais uma linha -->",
  "solution": "<h1>Horários da turma</h1>\n<table>\n  <caption>Aulas da semana</caption>\n  <thead>\n    <tr><th scope=\"col\">Dia</th><th scope=\"col\">Tema</th></tr>\n  </thead>\n  <tbody>\n    <tr><td>Segunda</td><td>HTML</td></tr>\n    <tr><td>Quarta</td><td>CSS</td></tr>\n    <tr><td>Sexta</td><td>JavaScript</td></tr>\n  </tbody>\n</table>",
  "tests": [
   {
    "label": "A tabela tem caption",
    "check": {
     "kind": "exists",
     "selector": "table caption"
    }
   },
   {
    "label": "Existem pelo menos 2 cabeçalhos th",
    "check": {
     "kind": "count",
     "selector": "th",
     "min": 2
    }
   },
   {
    "label": "O corpo tem pelo menos 2 linhas",
    "check": {
     "kind": "count",
     "selector": "tbody tr",
     "min": 2
    }
   },
   {
    "label": "Existem células de dados td",
    "check": {
     "kind": "count",
     "selector": "td",
     "min": 4
    }
   }
  ]
 },
 {
  "id": "html-fill-tabela",
  "technology": "HTML",
  "type": "fill",
  "level": "Intermediário",
  "title": "Complete a tabela acessível",
  "description": "O caption nomeia a tabela e o scope=\"col\" diz que aquele th é o cabeçalho da coluna abaixo dele.",
  "goal": "Preencha as lacunas da tabela de progresso.",
  "points": 20,
  "apostilaSlug": "html-18",
  "hints": [
   "O título da tabela usa a tag caption.",
   "Cabeçalho de coluna leva scope=\"col\".",
   "Célula de dado comum é td."
  ],
  "solutionNote": "Com caption e scope, quem usa leitor de tela ouve o nome da tabela e a qual coluna cada valor pertence.",
  "template": "<table>\n  <{{1}}>Progresso nas trilhas</caption>\n  <thead>\n    <tr><th {{2}}=\"col\">Tecnologia</th><th scope=\"col\">Progresso</th></tr>\n  </thead>\n  <tbody>\n    <tr><{{3}}>HTML</td><td>60%</td></tr>\n  </tbody>\n</table>",
  "blanks": [
   {
    "answer": "caption",
    "alternatives": []
   },
   {
    "answer": "scope",
    "alternatives": []
   },
   {
    "answer": "td",
    "alternatives": []
   }
  ]
 },
 {
  "id": "html-form",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Formulário de contato",
  "description": "Cada campo precisa de um label associado pelo par for/id: clicar no rótulo foca o campo e o leitor de tela anuncia o nome dele.",
  "goal": "Crie um formulário com campo de nome (id=\"nome\"), campo de e-mail (id=\"email\", type=\"email\"), labels associados com for e um botão de envio type=\"submit\".",
  "points": 40,
  "apostilaSlug": "html-20",
  "hints": [
   "O label aponta para o campo: <label for=\"nome\">Nome</label>.",
   "O input carrega o mesmo id: <input id=\"nome\" type=\"text\">.",
   "E-mail usa type=\"email\" e o botão, type=\"submit\"."
  ],
  "solutionNote": "Label associado aumenta a área clicável e é requisito básico de acessibilidade. type=\"email\" traz teclado certo no celular e validação gratuita.",
  "starterCode": "<h1>Fale comigo</h1>\n<form>\n  <label>Nome</label>\n  <input type=\"text\">\n  <!-- Associe os labels, adicione o e-mail e o botão -->\n</form>",
  "solution": "<h1>Fale comigo</h1>\n<form>\n  <label for=\"nome\">Nome</label>\n  <input id=\"nome\" name=\"nome\" type=\"text\" autocomplete=\"name\">\n  <label for=\"email\">E-mail</label>\n  <input id=\"email\" name=\"email\" type=\"email\" autocomplete=\"email\">\n  <button type=\"submit\">Enviar</button>\n</form>",
  "tests": [
   {
    "label": "Existe um formulário",
    "check": {
     "kind": "exists",
     "selector": "form"
    }
   },
   {
    "label": "O campo de nome existe",
    "check": {
     "kind": "exists",
     "selector": "input#nome"
    }
   },
   {
    "label": "O label do nome está associado",
    "check": {
     "kind": "exists",
     "selector": "label[for=\"nome\"]"
    }
   },
   {
    "label": "O campo de e-mail usa type=\"email\"",
    "check": {
     "kind": "attr",
     "selector": "input#email",
     "name": "type",
     "equals": "email"
    }
   },
   {
    "label": "O label do e-mail está associado",
    "check": {
     "kind": "exists",
     "selector": "label[for=\"email\"]"
    }
   },
   {
    "label": "Existe botão de envio",
    "check": {
     "kind": "exists",
     "selector": "button[type=\"submit\"]"
    }
   }
  ]
 },
 {
  "id": "html-input-tipos",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Tipos de input certos",
  "description": "Cada type de input traz teclado, validação e controles próprios: date abre calendário, number aceita só números, checkbox marca opções.",
  "goal": "Monte um formulário de inscrição em evento com: campo de data (type=\"date\"), quantidade de vagas (type=\"number\" com min e max) e um checkbox de aceite, todos com label.",
  "points": 40,
  "apostilaSlug": "html-21",
  "hints": [
   "Data: <input type=\"date\">.",
   "Quantidade: type=\"number\" min=\"1\" max=\"10\".",
   "Aceite: <input type=\"checkbox\"> dentro ou ao lado do label."
  ],
  "solutionNote": "Escolher o type certo evita validação manual e melhora a experiência no celular, onde cada type abre o teclado adequado.",
  "starterCode": "<h1>Inscrição no evento</h1>\n<form>\n  <label>Data <input type=\"text\"></label>\n  <label>Vagas <input type=\"text\"></label>\n  <button type=\"submit\">Inscrever</button>\n</form>\n<!-- Troque os tipos e adicione o aceite -->",
  "solution": "<h1>Inscrição no evento</h1>\n<form>\n  <label for=\"data\">Data do evento</label>\n  <input id=\"data\" name=\"data\" type=\"date\" required>\n  <label for=\"vagas\">Quantidade de vagas</label>\n  <input id=\"vagas\" name=\"vagas\" type=\"number\" min=\"1\" max=\"10\" value=\"1\">\n  <label><input type=\"checkbox\" name=\"aceite\" required> Aceito receber avisos do evento</label>\n  <button type=\"submit\">Inscrever</button>\n</form>",
  "tests": [
   {
    "label": "Existe campo de data",
    "check": {
     "kind": "exists",
     "selector": "input[type=\"date\"]"
    }
   },
   {
    "label": "Existe campo numérico com mínimo",
    "check": {
     "kind": "attr",
     "selector": "input[type=\"number\"]",
     "name": "min",
     "exists": true
    }
   },
   {
    "label": "O campo numérico tem máximo",
    "check": {
     "kind": "attr",
     "selector": "input[type=\"number\"]",
     "name": "max",
     "exists": true
    }
   },
   {
    "label": "Existe um checkbox de aceite",
    "check": {
     "kind": "exists",
     "selector": "input[type=\"checkbox\"]"
    }
   },
   {
    "label": "Existem labels para os campos",
    "check": {
     "kind": "count",
     "selector": "label",
     "min": 3
    }
   }
  ]
 },
 {
  "id": "html-order-formulario",
  "technology": "HTML",
  "type": "order",
  "level": "Intermediário",
  "title": "Ordem de um formulário",
  "description": "Um formulário legível segue o fluxo: abre o form, rótulo antes de cada campo e botão de envio no fim.",
  "goal": "Coloque as linhas do formulário de inscrição na ordem correta.",
  "points": 20,
  "apostilaSlug": "html-20",
  "hints": [
   "O form abre antes de qualquer campo.",
   "Cada label vem imediatamente antes do seu input.",
   "O botão de envio fecha o formulário, antes do </form>."
  ],
  "solutionNote": "Essa ordem visual é também a ordem de leitura e de navegação por Tab: rótulo, campo, rótulo, campo, enviar.",
  "lines": [
   "<form>",
   "<label for=\"nome\">Nome</label>",
   "<input id=\"nome\" type=\"text\">",
   "<label for=\"email\">E-mail</label>",
   "<input id=\"email\" type=\"email\">",
   "<button type=\"submit\">Enviar</button>",
   "</form>"
  ]
 },
 {
  "id": "html-select-textarea",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Select e textarea",
  "description": "O select oferece uma lista fechada de opções (option) e o textarea aceita textos longos com várias linhas (rows).",
  "goal": "Crie um formulário com um select de trilha com pelo menos 3 opções e um textarea com rows definido, ambos com label associado.",
  "points": 40,
  "apostilaSlug": "html-24",
  "hints": [
   "Cada escolha do select é um <option value=\"...\">Texto</option>.",
   "O textarea abre e fecha: <textarea rows=\"4\"></textarea>.",
   "Associe os labels com for/id, como nos inputs."
  ],
  "solutionNote": "Select evita erros de digitação em listas fechadas; textarea é o campo certo para mensagens e comentários longos.",
  "starterCode": "<h1>Conte pra gente</h1>\n<form>\n  <label for=\"trilha\">Trilha</label>\n  <select id=\"trilha\" name=\"trilha\">\n    <option value=\"html\">HTML</option>\n  </select>\n  <button type=\"submit\">Enviar</button>\n</form>\n<!-- Adicione opções e o campo de mensagem -->",
  "solution": "<h1>Conte pra gente</h1>\n<form>\n  <label for=\"trilha\">Trilha</label>\n  <select id=\"trilha\" name=\"trilha\">\n    <option value=\"html\">HTML</option>\n    <option value=\"css\">CSS</option>\n    <option value=\"javascript\">JavaScript</option>\n  </select>\n  <label for=\"mensagem\">Mensagem</label>\n  <textarea id=\"mensagem\" name=\"mensagem\" rows=\"4\" placeholder=\"Escreva sua dúvida\"></textarea>\n  <button type=\"submit\">Enviar</button>\n</form>",
  "tests": [
   {
    "label": "O select tem pelo menos 3 opções",
    "check": {
     "kind": "count",
     "selector": "select option",
     "min": 3
    }
   },
   {
    "label": "Existe um textarea",
    "check": {
     "kind": "exists",
     "selector": "textarea"
    }
   },
   {
    "label": "O textarea define o número de linhas",
    "check": {
     "kind": "attr",
     "selector": "textarea",
     "name": "rows",
     "exists": true
    }
   },
   {
    "label": "Os campos têm labels associados",
    "check": {
     "kind": "count",
     "selector": "label[for]",
     "min": 2
    }
   }
  ]
 },
 {
  "id": "html-radio-checkbox",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Escolhas com radio e fieldset",
  "description": "Radios com o mesmo name formam um grupo de escolha única. O fieldset agrupa os campos e o legend dá o título do grupo.",
  "goal": "Crie um fieldset com legend \"Escolha seu plano\", pelo menos 2 radios com name=\"plano\" e um checkbox de novidades.",
  "points": 40,
  "apostilaSlug": "html-23",
  "hints": [
   "Agrupe tudo em <fieldset> com <legend> como primeiro filho.",
   "Radios do mesmo grupo compartilham name=\"plano\".",
   "Cada opção leva seu label para ser clicável."
  ],
  "solutionNote": "Sem o mesmo name, os radios não se excluem. Sem legend, o leitor de tela lê as opções sem dizer a que pergunta elas respondem.",
  "starterCode": "<form>\n  <fieldset>\n    <legend>Escolha seu plano</legend>\n    <label><input type=\"radio\" name=\"plano\" value=\"beta\"> Beta</label>\n  </fieldset>\n  <button type=\"submit\">Assinar</button>\n</form>\n<!-- Adicione a outra opção e o checkbox -->",
  "solution": "<form>\n  <fieldset>\n    <legend>Escolha seu plano</legend>\n    <label><input type=\"radio\" name=\"plano\" value=\"beta\"> Beta — só HTML</label>\n    <label><input type=\"radio\" name=\"plano\" value=\"pro\" checked> Pro — HTML, CSS e JavaScript</label>\n    <label><input type=\"checkbox\" name=\"novidades\"> Quero receber novidades por e-mail</label>\n  </fieldset>\n  <button type=\"submit\">Assinar</button>\n</form>",
  "tests": [
   {
    "label": "Existe fieldset com legend",
    "check": {
     "kind": "exists",
     "selector": "fieldset legend"
    }
   },
   {
    "label": "Existem pelo menos 2 radios do grupo plano",
    "check": {
     "kind": "count",
     "selector": "input[type=\"radio\"][name=\"plano\"]",
     "min": 2
    }
   },
   {
    "label": "Existe um checkbox",
    "check": {
     "kind": "exists",
     "selector": "input[type=\"checkbox\"]"
    }
   }
  ]
 },
 {
  "id": "html-quiz-label",
  "technology": "HTML",
  "type": "quiz",
  "level": "Intermediário",
  "title": "Por que associar o label?",
  "description": "Ligar label e campo com for/id não é enfeite: muda o comportamento do clique e o que o leitor de tela anuncia.",
  "goal": "Qual é o benefício direto de associar um label ao campo com for e id?",
  "points": 10,
  "apostilaSlug": "html-20",
  "hints": [
   "Teste mental: clicar no texto \"E-mail\" ao lado do campo.",
   "Pense também em quem ouve o formulário em vez de vê-lo.",
   "Placeholder não substitui label: ele some ao digitar."
  ],
  "solutionNote": "Label associado vira parte clicável do campo e é o nome que tecnologias assistivas anunciam. É o item mais básico de um formulário acessível.",
  "options": [
   "O campo ganha uma borda colorida automaticamente",
   "Clicar no rótulo foca o campo e o leitor de tela anuncia o nome dele",
   "O formulário envia mais rápido",
   "O campo fica obrigatório"
  ],
  "answer": 1,
  "explanation": "Com for/id casando, o rótulo foca o campo ao clique e serve de nome acessível. Sem associação, o campo é anunciado só como \"caixa de texto\"."
 },
 {
  "id": "html-midia",
  "technology": "HTML",
  "type": "code",
  "level": "Intermediário",
  "title": "Vídeo nativo com fallback",
  "description": "A tag video toca mídia sem plugins: controls mostra os botões, source aponta o arquivo e o texto interno é o plano B para navegadores antigos.",
  "goal": "Adicione um vídeo com controls, um source do tipo video/mp4 e um texto de fallback contendo a palavra \"navegador\".",
  "points": 40,
  "apostilaSlug": "html-26",
  "hints": [
   "Os controles vêm do atributo controls, sem valor.",
   "O arquivo vai em <source src=\"aula.mp4\" type=\"video/mp4\">.",
   "O fallback é texto comum dentro do video, depois do source."
  ],
  "solutionNote": "controls devolve o comando a quem assiste (pausar, volume, tela cheia). O fallback garante que ninguém fique sem saber o que havia ali.",
  "starterCode": "<h1>Aula em vídeo</h1>\n<video width=\"640\">\n  <!-- Adicione os controles, o arquivo e o texto alternativo -->\n</video>",
  "solution": "<h1>Aula em vídeo</h1>\n<video width=\"640\" controls poster=\"capa-da-aula.jpg\">\n  <source src=\"aula-html.mp4\" type=\"video/mp4\">\n  Seu navegador não suporta vídeo. Baixe a apostila da aula para estudar o conteúdo.\n</video>",
  "tests": [
   {
    "label": "O vídeo tem controles",
    "check": {
     "kind": "attr",
     "selector": "video",
     "name": "controls",
     "exists": true
    }
   },
   {
    "label": "Existe uma fonte de vídeo MP4",
    "check": {
     "kind": "attr",
     "selector": "video source",
     "name": "type",
     "includes": "mp4"
    }
   },
   {
    "label": "Existe texto de fallback sobre o navegador",
    "check": {
     "kind": "text",
     "selector": "video",
     "includes": "navegador"
    }
   }
  ]
 },
 {
  "id": "html-fill-validacao",
  "technology": "HTML",
  "type": "fill",
  "level": "Intermediário",
  "title": "Validação nativa",
  "description": "required torna o campo obrigatório e type=\"email\" faz o navegador conferir o formato antes de enviar, sem JavaScript.",
  "goal": "Complete os atributos do formulário de inscrição.",
  "points": 20,
  "apostilaSlug": "html-22",
  "hints": [
   "O atributo que torna o campo obrigatório é required.",
   "O tipo que valida o formato de e-mail é email.",
   "O botão que envia o formulário é type=\"submit\"."
  ],
  "solutionNote": "A validação nativa é a primeira linha de defesa: gratuita, acessível e funciona mesmo com JavaScript desligado.",
  "template": "<form>\n  <label for=\"nome\">Nome</label>\n  <input id=\"nome\" type=\"text\" {{1}}>\n  <label for=\"email\">E-mail</label>\n  <input id=\"email\" type=\"{{2}}\" required>\n  <button type=\"{{3}}\">Inscrever</button>\n</form>",
  "blanks": [
   {
    "answer": "required",
    "alternatives": []
   },
   {
    "answer": "email",
    "alternatives": []
   },
   {
    "answer": "submit",
    "alternatives": []
   }
  ]
 },
 {
  "id": "html-order-tabela",
  "technology": "HTML",
  "type": "order",
  "level": "Intermediário",
  "title": "Ordem das partes da tabela",
  "description": "Uma tabela bem montada abre com o título (caption), depois o cabeçalho (thead) e por fim as linhas de dados (tbody).",
  "goal": "Coloque as linhas da tabela na ordem correta.",
  "points": 20,
  "apostilaSlug": "html-17",
  "hints": [
   "O caption é o primeiro filho da tabela.",
   "O cabeçalho vem antes dos dados.",
   "Feche na ordem inversa da abertura."
  ],
  "solutionNote": "Caption primeiro é exigência da especificação e garante que o nome da tabela seja anunciado antes dos dados.",
  "lines": [
   "<table>",
   "<caption>Progresso nas trilhas</caption>",
   "<thead><tr><th scope=\"col\">Trilha</th><th scope=\"col\">Progresso</th></tr></thead>",
   "<tbody>",
   "<tr><td>HTML</td><td>60%</td></tr>",
   "</tbody>",
   "</table>"
  ]
 },
 {
  "id": "html-quiz-validacao",
  "technology": "HTML",
  "type": "quiz",
  "level": "Intermediário",
  "title": "required e type=\"email\"",
  "description": "A validação nativa do HTML barra envios incompletos antes de qualquer código seu rodar.",
  "goal": "Um campo com type=\"email\" e required, deixado vazio, faz o navegador:",
  "points": 10,
  "apostilaSlug": "html-22",
  "hints": [
   "required significa \"não pode ficar vazio\".",
   "A conferência acontece no clique em enviar, no próprio navegador.",
   "Nenhum dado sai da página enquanto houver erro."
  ],
  "solutionNote": "O navegador bloqueia o envio e mostra a mensagem perto do campo. Validação no servidor continua necessária, mas a nativa resolve o básico na hora.",
  "options": [
   "Enviar o formulário mesmo assim, sem avisar",
   "Impedir o envio e pedir o preenchimento do campo",
   "Apagar os outros campos do formulário",
   "Transformar o campo em senha"
  ],
  "answer": 1,
  "explanation": "required + type=\"email\" fazem o navegador impedir o envio e apontar o campo problemático, sem uma linha de JavaScript."
 },
 {
  "id": "exam-html-document",
  "technology": "HTML",
  "type": "code",
  "level": "Avançado",
  "title": "Documento completo e pronto para busca",
  "description": "Um documento profissional declara charset, viewport para celular e meta description: o resumo que aparece no resultado de busca.",
  "goal": "Monte o documento completo com lang=\"pt-BR\", meta charset, meta viewport, title e meta description com um resumo da página, além de um h1 no body.",
  "points": 60,
  "apostilaSlug": "html-28",
  "hints": [
   "O charset é a primeira meta do head: <meta charset=\"utf-8\">.",
   "Viewport: <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">.",
   "A description: <meta name=\"description\" content=\"resumo da página\">."
  ],
  "solutionNote": "Charset evita acentos quebrados, viewport faz o layout caber no celular e a description vende o clique no Google. São os três metadados que nenhuma página pode esquecer.",
  "starterCode": "<!doctype html>\n<html lang=\"pt-BR\">\n  <head>\n    <title>Meu projeto</title>\n  </head>\n  <body>\n    <main><h1>JL Code</h1><p>Minha primeira página completa.</p></main>\n  </body>\n</html>\n<!-- Faltam os metadados essenciais no head -->",
  "solution": "<!doctype html>\n<html lang=\"pt-BR\">\n  <head>\n    <meta charset=\"utf-8\">\n    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n    <title>Meu projeto — JL Code</title>\n    <meta name=\"description\" content=\"Projeto de programação feito no curso JL Code, com HTML semântico e acessível.\">\n  </head>\n  <body>\n    <main><h1>JL Code</h1><p>Minha primeira página completa.</p></main>\n  </body>\n</html>",
  "tests": [
   {
    "label": "O documento começa com doctype",
    "check": {
     "kind": "code",
     "matches": "^\\s*<!doctype html>",
     "flags": "i"
    }
   },
   {
    "label": "O idioma pt-BR está declarado",
    "check": {
     "kind": "attr",
     "selector": "html",
     "name": "lang",
     "equals": "pt-BR"
    }
   },
   {
    "label": "Existe meta charset utf-8",
    "check": {
     "kind": "attr",
     "selector": "meta[charset]",
     "name": "charset",
     "equals": "utf-8"
    }
   },
   {
    "label": "Existe meta viewport",
    "check": {
     "kind": "exists",
     "selector": "meta[name=\"viewport\"]"
    }
   },
   {
    "label": "Existe meta description com conteúdo",
    "check": {
     "kind": "attr",
     "selector": "meta[name=\"description\"]",
     "name": "content",
     "exists": true
    }
   },
   {
    "label": "Existe title e h1",
    "check": {
     "kind": "exists",
     "selector": "body h1"
    }
   }
  ]
 },
 {
  "id": "html-meta-social",
  "technology": "HTML",
  "type": "code",
  "level": "Avançado",
  "title": "Compartilhamento social (Open Graph)",
  "description": "As metas og: controlam como o link aparece ao ser compartilhado no WhatsApp, Facebook e outras redes: título, descrição e tipo.",
  "goal": "Complete o head de um artigo com og:title, og:description e og:type, mantendo title e meta description comuns.",
  "points": 60,
  "apostilaSlug": "html-29",
  "hints": [
   "Open Graph usa property, não name: <meta property=\"og:title\" content=\"...\">.",
   "og:type de um artigo é \"article\".",
   "A og:description pode repetir a meta description."
  ],
  "solutionNote": "Sem Open Graph, a rede social chuta título e imagem — geralmente mal. Três metas garantem um cartão de compartilhamento profissional.",
  "starterCode": "<!doctype html>\n<html lang=\"pt-BR\">\n  <head>\n    <meta charset=\"utf-8\">\n    <title>Como estudar HTML — JL Code</title>\n    <meta name=\"description\" content=\"Guia prático para estudar HTML um pouco todos os dias.\">\n    <!-- Adicione as metas de compartilhamento aqui -->\n  </head>\n  <body>\n    <main><h1>Como estudar HTML</h1></main>\n  </body>\n</html>",
  "solution": "<!doctype html>\n<html lang=\"pt-BR\">\n  <head>\n    <meta charset=\"utf-8\">\n    <title>Como estudar HTML — JL Code</title>\n    <meta name=\"description\" content=\"Guia prático para estudar HTML um pouco todos os dias.\">\n    <meta property=\"og:title\" content=\"Como estudar HTML — JL Code\">\n    <meta property=\"og:description\" content=\"Guia prático para estudar HTML um pouco todos os dias.\">\n    <meta property=\"og:type\" content=\"article\">\n  </head>\n  <body>\n    <main><h1>Como estudar HTML</h1></main>\n  </body>\n</html>",
  "tests": [
   {
    "label": "Existe og:title com conteúdo",
    "check": {
     "kind": "attr",
     "selector": "meta[property=\"og:title\"]",
     "name": "content",
     "exists": true
    }
   },
   {
    "label": "Existe og:description com conteúdo",
    "check": {
     "kind": "attr",
     "selector": "meta[property=\"og:description\"]",
     "name": "content",
     "exists": true
    }
   },
   {
    "label": "O og:type é article",
    "check": {
     "kind": "attr",
     "selector": "meta[property=\"og:type\"]",
     "name": "content",
     "equals": "article"
    }
   },
   {
    "label": "A meta description comum continua presente",
    "check": {
     "kind": "exists",
     "selector": "meta[name=\"description\"]"
    }
   }
  ]
 },
 {
  "id": "html-quiz-seo",
  "technology": "HTML",
  "type": "quiz",
  "level": "Avançado",
  "title": "Meta description na prática",
  "description": "A meta description é o texto de resumo que buscadores costumam mostrar abaixo do título do resultado.",
  "goal": "Qual é o papel principal da meta description?",
  "points": 10,
  "apostilaSlug": "html-28",
  "hints": [
   "Ela não aparece dentro da página aberta.",
   "Pense no que você lê antes de clicar em um resultado de busca.",
   "Ela resume a página em uma ou duas frases."
  ],
  "solutionNote": "Uma boa description não garante posição, mas aumenta o clique: é o anúncio gratuito da sua página no resultado de busca.",
  "options": [
   "Definir a cor de fundo da página",
   "Resumir a página para o resultado de busca e convidar ao clique",
   "Esconder a página dos buscadores",
   "Substituir o título da aba"
  ],
  "answer": 1,
  "explanation": "A description vira o resumo exibido na busca. Escreva como um convite honesto: o que a pessoa encontra ao clicar."
 },
 {
  "id": "html-imagem-responsiva",
  "technology": "HTML",
  "type": "code",
  "level": "Avançado",
  "title": "Imagem responsiva com picture",
  "description": "A tag picture entrega arquivos diferentes conforme a tela: imagem leve no celular, detalhada no monitor. O img interno é o padrão e carrega o alt.",
  "goal": "Monte um picture com um source com media e srcset para telas pequenas e um img com alt e loading=\"lazy\".",
  "points": 60,
  "apostilaSlug": "html-45",
  "hints": [
   "Estrutura: <picture><source media=\"...\" srcset=\"...\"><img ...></picture>.",
   "O media pode ser \"(max-width: 600px)\".",
   "loading=\"lazy\" adia o carregamento até a imagem chegar perto da tela."
  ],
  "solutionNote": "Servir a imagem certa para cada tela economiza dados no celular e deixa a página rápida, sem perder qualidade no desktop.",
  "starterCode": "<h1>Turma de 2026</h1>\n<img src=\"turma-grande.jpg\" alt=\"Turma reunida na sala de aula\">\n<!-- Entregue uma versão leve para o celular e adie o carregamento -->",
  "solution": "<h1>Turma de 2026</h1>\n<picture>\n  <source media=\"(max-width: 600px)\" srcset=\"turma-pequena.jpg\">\n  <img src=\"turma-grande.jpg\" alt=\"Turma reunida na sala de aula\" loading=\"lazy\">\n</picture>",
  "tests": [
   {
    "label": "Existe um picture com source",
    "check": {
     "kind": "exists",
     "selector": "picture source"
    }
   },
   {
    "label": "O source define a condição de tela (media)",
    "check": {
     "kind": "attr",
     "selector": "picture source",
     "name": "media",
     "exists": true
    }
   },
   {
    "label": "O source aponta o arquivo alternativo (srcset)",
    "check": {
     "kind": "attr",
     "selector": "picture source",
     "name": "srcset",
     "exists": true
    }
   },
   {
    "label": "O img mantém o alt",
    "check": {
     "kind": "attr",
     "selector": "picture img",
     "name": "alt",
     "exists": true
    }
   },
   {
    "label": "O carregamento é preguiçoso (lazy)",
    "check": {
     "kind": "attr",
     "selector": "picture img",
     "name": "loading",
     "equals": "lazy"
    }
   }
  ]
 },
 {
  "id": "html-detalhes",
  "technology": "HTML",
  "type": "code",
  "level": "Avançado",
  "title": "Perguntas frequentes com details",
  "description": "details e summary criam conteúdo expansível nativo, sem JavaScript: o summary é o título clicável e o resto abre e fecha.",
  "goal": "Crie uma seção de perguntas frequentes com pelo menos 2 details, cada um com summary, e deixe um deles aberto com o atributo open.",
  "points": 60,
  "apostilaSlug": "html-38",
  "hints": [
   "Estrutura: <details><summary>Pergunta</summary><p>Resposta</p></details>.",
   "O summary é sempre o primeiro filho do details.",
   "Para começar aberto, adicione o atributo open no details."
  ],
  "solutionNote": "FAQ com details funciona com teclado, leitor de tela e JavaScript desligado — acessibilidade de graça, direto do navegador.",
  "starterCode": "<h1>Perguntas frequentes</h1>\n<details>\n  <summary>Preciso saber programar para começar?</summary>\n  <p>Não. O curso começa do zero.</p>\n</details>\n<!-- Adicione outra pergunta, já aberta -->",
  "solution": "<h1>Perguntas frequentes</h1>\n<details open>\n  <summary>Preciso saber programar para começar?</summary>\n  <p>Não. O curso começa do zero, com apostilas e exercícios guiados.</p>\n</details>\n<details>\n  <summary>O certificado está incluído?</summary>\n  <p>O certificado faz parte do plano Pro, após a prova final.</p>\n</details>",
  "tests": [
   {
    "label": "Existem pelo menos 2 blocos details",
    "check": {
     "kind": "count",
     "selector": "details",
     "min": 2
    }
   },
   {
    "label": "Cada bloco tem um summary",
    "check": {
     "kind": "count",
     "selector": "details summary",
     "min": 2
    }
   },
   {
    "label": "Um bloco começa aberto",
    "check": {
     "kind": "exists",
     "selector": "details[open]"
    }
   }
  ]
 },
 {
  "id": "html-progresso",
  "technology": "HTML",
  "type": "code",
  "level": "Avançado",
  "title": "Progresso e medidas",
  "description": "progress mostra o andamento de uma tarefa (value de max) e meter mostra uma medida dentro de uma faixa conhecida, como nota ou ocupação.",
  "goal": "Mostre o progresso do curso com um progress de value e max definidos e uma nota com meter, cada um com seu label.",
  "points": 60,
  "apostilaSlug": "html-40",
  "hints": [
   "Progresso: <progress value=\"70\" max=\"100\">70%</progress>.",
   "Nota: <meter value=\"8\" min=\"0\" max=\"10\">8 de 10</meter>.",
   "Associe um label a cada um com for/id."
  ],
  "solutionNote": "progress e meter são anunciados como porcentagem/medida por leitores de tela — bem melhor que uma div com largura em porcentagem.",
  "starterCode": "<h1>Meu progresso</h1>\n<p>HTML: 70%</p>\n<p>Nota do simulado: 8 de 10</p>\n<!-- Marque progresso e nota com as tags certas -->",
  "solution": "<h1>Meu progresso</h1>\n<label for=\"progresso-html\">HTML</label>\n<progress id=\"progresso-html\" value=\"70\" max=\"100\">70%</progress>\n<label for=\"nota\">Nota do simulado</label>\n<meter id=\"nota\" value=\"8\" min=\"0\" max=\"10\">8 de 10</meter>",
  "tests": [
   {
    "label": "Existe um progress com valor",
    "check": {
     "kind": "attr",
     "selector": "progress",
     "name": "value",
     "exists": true
    }
   },
   {
    "label": "O progress define o máximo",
    "check": {
     "kind": "attr",
     "selector": "progress",
     "name": "max",
     "exists": true
    }
   },
   {
    "label": "Existe um meter com valor",
    "check": {
     "kind": "attr",
     "selector": "meter",
     "name": "value",
     "exists": true
    }
   },
   {
    "label": "Existem labels associados",
    "check": {
     "kind": "count",
     "selector": "label[for]",
     "min": 2
    }
   }
  ]
 },
 {
  "id": "html-fill-aria",
  "technology": "HTML",
  "type": "fill",
  "level": "Avançado",
  "title": "Nomes acessíveis com aria-label",
  "description": "Quando o texto visível não basta — botão só com ícone, dois navs na página — o aria-label dá o nome que o leitor de tela anuncia.",
  "goal": "Complete os atributos que nomeiam o botão e a navegação.",
  "points": 20,
  "apostilaSlug": "html-49",
  "hints": [
   "O atributo que nomeia um elemento para tecnologias assistivas é o aria-label.",
   "Ele vai no botão e também no nav.",
   "O valor é o nome falado: \"Fechar\", \"Navegação principal\"."
  ],
  "solutionNote": "aria-label é para quando não há texto visível suficiente. Se já existe um label ou texto claro, prefira o HTML nativo.",
  "template": "<nav {{1}}=\"Navegação principal\">\n  <a href=\"#inicio\">Início</a>\n</nav>\n<button type=\"button\" aria-label=\"Fechar aviso\"><span {{2}}=\"true\">×</span></button>",
  "blanks": [
   {
    "answer": "aria-label",
    "alternatives": []
   },
   {
    "answer": "aria-hidden",
    "alternatives": []
   }
  ]
 },
 {
  "id": "html-order-artigo",
  "technology": "HTML",
  "type": "order",
  "level": "Avançado",
  "title": "Anatomia de um artigo",
  "description": "Um artigo profissional abre com cabeçalho (título e data), desenvolve o texto e fecha com o rodapé do autor.",
  "goal": "Coloque as linhas do artigo na ordem correta.",
  "points": 20,
  "apostilaSlug": "html-87",
  "hints": [
   "O article envolve tudo.",
   "Título e data ficam no header do artigo.",
   "O rodapé do artigo vem depois do texto."
  ],
  "solutionNote": "header e footer também existem dentro de article e section: eles marcam o começo e o fim daquele bloco, não só da página.",
  "lines": [
   "<article>",
   "<header><h2>Como estudar HTML</h2><time datetime=\"2026-12-16\">16/12/2026</time></header>",
   "<p>Estude um pouco todos os dias e pratique o código.</p>",
   "<footer>Escrito pela equipe JL Code</footer>",
   "</article>"
  ]
 },
 {
  "id": "html-dados-estruturados",
  "technology": "HTML",
  "type": "code",
  "level": "Avançado",
  "title": "Dados estruturados (JSON-LD)",
  "description": "Um script do tipo application/ld+json descreve a página para buscadores em formato de dados: curso, produto, evento, receita.",
  "goal": "Adicione à página de um curso um bloco JSON-LD com \"@type\": \"Course\" e o nome do curso, mantendo o h1 visível.",
  "points": 60,
  "apostilaSlug": "html-70",
  "hints": [
   "A tag é <script type=\"application/ld+json\">.",
   "Dentro vai um JSON com \"@context\": \"https://schema.org\".",
   "Inclua \"@type\": \"Course\" e \"name\": \"Curso de HTML\"."
  ],
  "solutionNote": "Dados estruturados podem render resultados ricos no Google (nota, preço, duração). O bloco não aparece na tela: é só para máquinas.",
  "starterCode": "<h1>Curso de HTML</h1>\n<p>Aprenda a estruturar páginas do zero, com exercícios práticos.</p>\n<!-- Descreva o curso para os buscadores -->",
  "solution": "<h1>Curso de HTML</h1>\n<p>Aprenda a estruturar páginas do zero, com exercícios práticos.</p>\n<script type=\"application/ld+json\">\n{\n  \"@context\": \"https://schema.org\",\n  \"@type\": \"Course\",\n  \"name\": \"Curso de HTML\",\n  \"provider\": { \"@type\": \"Organization\", \"name\": \"JL Code\" }\n}\n</script>",
  "tests": [
   {
    "label": "Existe o bloco JSON-LD",
    "check": {
     "kind": "exists",
     "selector": "script[type=\"application/ld+json\"]"
    }
   },
   {
    "label": "O bloco declara um Course",
    "check": {
     "kind": "text",
     "selector": "script[type=\"application/ld+json\"]",
     "includes": "Course"
    }
   },
   {
    "label": "O bloco traz o nome do curso",
    "check": {
     "kind": "text",
     "selector": "script[type=\"application/ld+json\"]",
     "includes": "Curso de HTML"
    }
   },
   {
    "label": "O h1 visível continua na página",
    "check": {
     "kind": "exists",
     "selector": "h1"
    }
   }
  ]
 },
 {
  "id": "html-quiz-aria",
  "technology": "HTML",
  "type": "quiz",
  "level": "Avançado",
  "title": "A primeira regra do ARIA",
  "description": "ARIA complementa o HTML quando ele não dá conta. A primeira regra do ARIA é simples: se existe um elemento nativo que faz o trabalho, use ele.",
  "goal": "Você precisa de um botão. Qual é a escolha mais correta?",
  "points": 10,
  "apostilaSlug": "html-49",
  "hints": [
   "Botão nativo já nasce focável e responde a Enter e Espaço.",
   "role=\"button\" em div exige recriar teclado e foco na mão.",
   "ARIA não conserta semântica errada: ele só adiciona informação."
  ],
  "solutionNote": "Elementos nativos trazem comportamento, foco e nome acessível de fábrica. ARIA entra onde o HTML não tem resposta, como abas e menus complexos.",
  "options": [
   "<div role=\"button\">Enviar</div>, porque div é mais flexível",
   "<button type=\"button\">Enviar</button>, usando o elemento nativo",
   "<span aria-label=\"Enviar\">Enviar</span>",
   "Um link com href=\"#\" e aria-hidden"
  ],
  "answer": 1,
  "explanation": "O button nativo já é focável, ativável por teclado e anunciado como botão. Recriar isso numa div é mais trabalho e mais erro."
 },
 {
  "id": "html-fill-autocomplete",
  "technology": "HTML",
  "type": "fill",
  "level": "Avançado",
  "title": "Preenchimento automático",
  "description": "O atributo autocomplete diz ao navegador o que cada campo guarda (nome, e-mail, senha), liberando o preenchimento automático seguro.",
  "goal": "Complete os atributos dos campos de cadastro.",
  "points": 20,
  "apostilaSlug": "html-83",
  "hints": [
   "O atributo é autocomplete nos dois campos.",
   "Para o nome da pessoa, o valor é \"name\".",
   "Para o e-mail, o valor é \"email\"."
  ],
  "solutionNote": "Autocomplete correto acelera o cadastro, reduz erro de digitação e é exigência de acessibilidade para campos de dados pessoais.",
  "template": "<form>\n  <label for=\"nome\">Nome completo</label>\n  <input id=\"nome\" type=\"text\" {{1}}=\"{{2}}\">\n  <label for=\"email\">E-mail</label>\n  <input id=\"email\" type=\"email\" {{4}}=\"{{3}}\">\n  <button type=\"submit\">Cadastrar</button>\n</form>",
  "blanks": [
   {
    "answer": "autocomplete",
    "alternatives": []
   },
   {
    "answer": "name",
    "alternatives": [
     "nome"
    ]
   },
   {
    "answer": "email",
    "alternatives": [
     "e-mail"
    ]
   },
   {
    "answer": "autocomplete",
    "alternatives": []
   }
  ]
 },
 {
  "id": "html-order-head",
  "technology": "HTML",
  "type": "order",
  "level": "Avançado",
  "title": "Ordem dos metadados no head",
  "description": "No head, a ordem importa: o charset precisa aparecer cedo para os acentos serem lidos corretamente, antes de qualquer texto.",
  "goal": "Coloque os metadados do head na ordem recomendada.",
  "points": 20,
  "apostilaSlug": "html-03",
  "hints": [
   "O charset vem primeiro, antes do title com acentos.",
   "Viewport e description vêm depois do charset.",
   "O title fecha o conjunto essencial."
  ],
  "solutionNote": "Charset nas primeiras linhas evita caracteres quebrados; os demais metadados completam a apresentação da página para celular e buscadores.",
  "lines": [
   "<meta charset=\"utf-8\">",
   "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
   "<title>Curso de HTML — JL Code</title>",
   "<meta name=\"description\" content=\"Aprenda HTML do zero, com apostilas e exercícios.\">",
   "<meta property=\"og:title\" content=\"Curso de HTML — JL Code\">"
  ]
 },
 {
  "id": "exam-html-structure",
  "technology": "HTML",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Estrutura e semântica",
  "description": "Tema certo da prova final: um único h1 e a página organizada com header, nav, main e footer.",
  "goal": "Use apenas um h1 e organize a página com header, nav com link para #conteudo, main com id=\"conteudo\" contendo um article, e footer.",
  "points": 40,
  "apostilaSlug": "html-94",
  "hints": [
   "O h1 fica no header, junto do nav.",
   "O link do menu aponta para #conteudo e o main carrega esse id.",
   "Não esqueça o footer no fim da página."
  ],
  "solutionNote": "Landmarks bem usados são a base da navegação por leitor de tela e um dos critérios mais cobrados em avaliações de HTML.",
  "starterCode": "<header>\n  <h1>Minha jornada na JL Code</h1>\n  <nav><a href=\"#conteudo\">Conteúdo</a></nav>\n</header>\n<main>\n  <p>Escreva seu conteúdo.</p>\n</main>\n<!-- Falta o id do main, o article e o rodapé -->",
  "solution": "<header>\n  <h1>Minha jornada na JL Code</h1>\n  <nav><a href=\"#conteudo\">Conteúdo</a></nav>\n</header>\n<main id=\"conteudo\">\n  <article>\n    <h2>Primeiro passo</h2>\n    <p>Comecei estudando a estrutura das páginas e já publiquei meu primeiro site.</p>\n  </article>\n</main>\n<footer>JL Code — trilha de HTML</footer>",
  "tests": [
   {
    "label": "Existe exatamente um h1",
    "check": {
     "kind": "count",
     "selector": "h1",
     "equals": 1
    }
   },
   {
    "label": "Existe header com nav",
    "check": {
     "kind": "exists",
     "selector": "header nav"
    }
   },
   {
    "label": "O main é o destino do link interno",
    "check": {
     "kind": "exists",
     "selector": "main#conteudo"
    }
   },
   {
    "label": "Existe um article com h2",
    "check": {
     "kind": "exists",
     "selector": "main article h2"
    }
   },
   {
    "label": "Existe um footer",
    "check": {
     "kind": "exists",
     "selector": "footer"
    }
   }
  ]
 },
 {
  "id": "exam-html-content",
  "technology": "HTML",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Links, listas e imagens",
  "description": "Revisão do trio mais cobrado: imagem com alt, lista de itens e link com destino real.",
  "goal": "Adicione uma imagem com alt, uma lista não ordenada com pelo menos 3 itens e um link https com texto descritivo.",
  "points": 40,
  "apostilaSlug": "html-98",
  "hints": [
   "O alt descreve a imagem em palavras.",
   "A lista usa ul com um li por item.",
   "O link precisa de href https e texto que explique o destino."
  ],
  "solutionNote": "Alt, lista semântica e texto de link descritivo são os três itens que mais aparecem em provas e auditorias de acessibilidade.",
  "starterCode": "<h1>Recursos para estudar</h1>\n<img src=\"https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=500&q=80\">\n<ul><li>HTML</li><li>CSS</li></ul>\n<a href=\"#\">Clique aqui</a>",
  "solution": "<h1>Recursos para estudar</h1>\n<img src=\"https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=500&q=80\" alt=\"Notebook usado para estudar programação\">\n<ul><li>HTML</li><li>CSS</li><li>JavaScript</li></ul>\n<a href=\"https://developer.mozilla.org/pt-BR/\">Visitar a documentação da MDN</a>",
  "tests": [
   {
    "label": "A imagem tem alt",
    "check": {
     "kind": "attr",
     "selector": "img",
     "name": "alt",
     "exists": true
    }
   },
   {
    "label": "A lista tem pelo menos 3 itens",
    "check": {
     "kind": "count",
     "selector": "ul li",
     "min": 3
    }
   },
   {
    "label": "O link aponta para um endereço https",
    "check": {
     "kind": "attr",
     "selector": "a",
     "name": "href",
     "includes": "https://"
    }
   },
   {
    "label": "O texto do link é descritivo",
    "check": {
     "kind": "expr",
     "expression": "document.querySelector('a').textContent.trim().length > 10",
     "expected": true
    }
   }
  ]
 },
 {
  "id": "exam-html-table",
  "technology": "HTML",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Tabela de progresso",
  "description": "Na prova, tabela boa tem caption, cabeçalhos com scope e linhas de dados completas.",
  "goal": "Complete a tabela de progresso: caption, cabeçalhos com scope=\"col\" e pelo menos 3 linhas de tecnologias no corpo.",
  "points": 40,
  "apostilaSlug": "html-98",
  "hints": [
   "O caption é o primeiro filho da table.",
   "Cada th de coluna leva scope=\"col\".",
   "Adicione linhas tr com td até ter três tecnologias."
  ],
  "solutionNote": "Caption nomeia a tabela e scope liga cada valor ao seu cabeçalho — é o que separa uma tabela acessível de uma grade de textos.",
  "starterCode": "<h1>Meu progresso</h1>\n<table>\n  <thead><tr><th>Tecnologia</th><th>Progresso</th></tr></thead>\n  <tbody>\n    <tr><td>HTML</td><td>60%</td></tr>\n    <tr><td>CSS</td><td>35%</td></tr>\n  </tbody>\n</table>",
  "solution": "<h1>Meu progresso</h1>\n<table>\n  <caption>Trilhas estudadas</caption>\n  <thead><tr><th scope=\"col\">Tecnologia</th><th scope=\"col\">Progresso</th></tr></thead>\n  <tbody>\n    <tr><td>HTML</td><td>60%</td></tr>\n    <tr><td>CSS</td><td>35%</td></tr>\n    <tr><td>JavaScript</td><td>10%</td></tr>\n  </tbody>\n</table>",
  "tests": [
   {
    "label": "A tabela tem caption",
    "check": {
     "kind": "exists",
     "selector": "table caption"
    }
   },
   {
    "label": "Os cabeçalhos usam scope=\"col\"",
    "check": {
     "kind": "count",
     "selector": "th[scope=\"col\"]",
     "min": 2
    }
   },
   {
    "label": "O corpo tem pelo menos 3 linhas",
    "check": {
     "kind": "count",
     "selector": "tbody tr",
     "min": 3
    }
   }
  ]
 },
 {
  "id": "exam-html-form",
  "technology": "HTML",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Formulário acessível",
  "description": "O formulário da prova pede o pacote completo: label associado, type certo, required e botão de envio.",
  "goal": "Crie um formulário de inscrição com nome e e-mail obrigatórios, labels associados com for/id, type=\"email\" e botão type=\"submit\".",
  "points": 40,
  "apostilaSlug": "html-95",
  "hints": [
   "Cada label aponta para o id do seu campo.",
   "Obrigatório é o atributo required, sem valor.",
   "O e-mail usa type=\"email\" para validar o formato."
  ],
  "solutionNote": "Label associado + type certo + required é o trio que a avaliação procura em qualquer formulário.",
  "starterCode": "<h1>Inscrição</h1>\n<form>\n  <label>Nome</label>\n  <input id=\"nome\">\n  <label>E-mail</label>\n  <input id=\"email\">\n  <button>Enviar</button>\n</form>",
  "solution": "<h1>Inscrição</h1>\n<form>\n  <label for=\"nome\">Nome</label>\n  <input id=\"nome\" name=\"nome\" type=\"text\" required>\n  <label for=\"email\">E-mail</label>\n  <input id=\"email\" name=\"email\" type=\"email\" required>\n  <button type=\"submit\">Enviar</button>\n</form>",
  "tests": [
   {
    "label": "O label do nome está associado",
    "check": {
     "kind": "exists",
     "selector": "label[for=\"nome\"]"
    }
   },
   {
    "label": "O nome é obrigatório",
    "check": {
     "kind": "attr",
     "selector": "input#nome",
     "name": "required",
     "exists": true
    }
   },
   {
    "label": "O label do e-mail está associado",
    "check": {
     "kind": "exists",
     "selector": "label[for=\"email\"]"
    }
   },
   {
    "label": "O e-mail usa type=\"email\" e é obrigatório",
    "check": {
     "kind": "attr",
     "selector": "input#email",
     "name": "type",
     "equals": "email"
    }
   },
   {
    "label": "Existe botão de envio",
    "check": {
     "kind": "exists",
     "selector": "button[type=\"submit\"]"
    }
   }
  ]
 },
 {
  "id": "exam-html-fieldset",
  "technology": "HTML",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Cadastro bem estruturado",
  "description": "fieldset e legend agrupam campos relacionados; dentro do grupo, cada campo mantém label associado e validação nativa.",
  "goal": "Monte um cadastro com fieldset e legend, usuário e e-mail obrigatórios com labels associados e botão de envio.",
  "points": 40,
  "apostilaSlug": "html-95",
  "hints": [
   "O legend é o primeiro filho do fieldset e nomeia o grupo.",
   "Usuário e e-mail levam required.",
   "O e-mail mantém type=\"email\"."
  ],
  "solutionNote": "Agrupar com fieldset/legend faz o leitor de tela anunciar o contexto do grupo antes de cada campo — detalhe que diferencia cadastro profissional.",
  "starterCode": "<form>\n  <fieldset>\n    <legend>Dados de contato</legend>\n    <label>Usuário</label>\n    <input id=\"usuario\">\n  </fieldset>\n  <button>Cadastrar</button>\n</form>\n<!-- Associe o label, torne obrigatório e adicione o e-mail -->",
  "solution": "<form>\n  <fieldset>\n    <legend>Dados de contato</legend>\n    <label for=\"usuario\">Usuário</label>\n    <input id=\"usuario\" name=\"usuario\" type=\"text\" required autocomplete=\"username\">\n    <label for=\"contato\">E-mail</label>\n    <input id=\"contato\" name=\"contato\" type=\"email\" required autocomplete=\"email\">\n  </fieldset>\n  <button type=\"submit\">Cadastrar</button>\n</form>",
  "tests": [
   {
    "label": "Existe fieldset com legend",
    "check": {
     "kind": "exists",
     "selector": "fieldset legend"
    }
   },
   {
    "label": "O usuário tem label associado e é obrigatório",
    "check": {
     "kind": "exists",
     "selector": "label[for=\"usuario\"]"
    }
   },
   {
    "label": "O campo de usuário é obrigatório",
    "check": {
     "kind": "attr",
     "selector": "input#usuario",
     "name": "required",
     "exists": true
    }
   },
   {
    "label": "O e-mail usa type=\"email\"",
    "check": {
     "kind": "attr",
     "selector": "input#contato",
     "name": "type",
     "equals": "email"
    }
   },
   {
    "label": "Existe botão de envio",
    "check": {
     "kind": "exists",
     "selector": "button[type=\"submit\"]"
    }
   }
  ]
 },
 {
  "id": "exam-html-media",
  "technology": "HTML",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Mídia com fallback",
  "description": "Áudio e vídeo nativos pedem controls, source com type e um texto de fallback para quem não consegue reproduzir.",
  "goal": "Inclua um áudio com controls, um source do tipo audio/mpeg e um texto de fallback contendo a palavra \"navegador\".",
  "points": 40,
  "apostilaSlug": "html-96",
  "hints": [
   "controls mostra play, pausa e volume.",
   "O arquivo vai em <source src=\"aula.mp3\" type=\"audio/mpeg\">.",
   "O fallback é o texto dentro do audio, depois do source."
  ],
  "solutionNote": "Sem controls, o áudio fica mudo para quem usa teclado. Sem fallback, quem não reproduz fica sem saber que havia conteúdo ali.",
  "starterCode": "<h1>Aula em áudio</h1>\n<audio>\n  <source src=\"aula.mp3\">\n</audio>\n<!-- Adicione os controles, o tipo do arquivo e o fallback -->",
  "solution": "<h1>Aula em áudio</h1>\n<audio controls>\n  <source src=\"aula.mp3\" type=\"audio/mpeg\">\n  Seu navegador não suporta áudio. Leia a transcrição da aula na apostila.\n</audio>",
  "tests": [
   {
    "label": "O áudio tem controles",
    "check": {
     "kind": "attr",
     "selector": "audio",
     "name": "controls",
     "exists": true
    }
   },
   {
    "label": "A fonte declara o tipo audio/mpeg",
    "check": {
     "kind": "attr",
     "selector": "audio source",
     "name": "type",
     "includes": "mpeg"
    }
   },
   {
    "label": "Existe texto de fallback sobre o navegador",
    "check": {
     "kind": "text",
     "selector": "audio",
     "includes": "navegador"
    }
   }
  ]
 },
 {
  "id": "html-quiz-auditoria",
  "technology": "HTML",
  "type": "quiz",
  "level": "Profissional",
  "title": "Auditoria de uma página real",
  "description": "Auditar HTML é conferir, em ordem, estrutura, semântica, formulários e mídia — os pontos que quebram a experiência de quem usa tecnologia assistiva.",
  "goal": "Em uma auditoria rápida de acessibilidade, qual problema é o mais grave?",
  "points": 10,
  "apostilaSlug": "html-97",
  "hints": [
   "Pense no que impede a pessoa de concluir a tarefa.",
   "Um campo sem nome acessível é inutilizável para quem ouve a tela.",
   "Cor de fundo é questão visual; label ausente é barreira funcional."
  ],
  "solutionNote": "Barreiras funcionais vêm primeiro: sem label, a pessoa não sabe o que digitar. Ajustes visuais importam, mas depois de a tarefa ser possível.",
  "options": [
   "O título da aba está um pouco longo",
   "Um campo de formulário sem label associado",
   "A página usa dois tons de azul parecidos",
   "O rodapé tem muitos links"
  ],
  "answer": 1,
  "explanation": "Campo sem label é anunciado apenas como \"caixa de texto\": a pessoa não consegue completar o formulário. É o tipo de falha que uma auditoria corrige primeiro."
 },
 {
  "id": "html-accessibility",
  "technology": "HTML",
  "type": "code",
  "level": "Profissional",
  "title": "Acessibilidade auditável",
  "description": "Formulário profissional tem label associado, instrução ligada ao campo com aria-describedby e erro descrito em texto, nunca só com cor.",
  "goal": "Crie um formulário de inscrição com e-mail obrigatório (id=\"email\", type=\"email\", autocomplete=\"email\"), label associado, aria-describedby=\"erro-email\" e um parágrafo id=\"erro-email\" explicando o erro em texto.",
  "points": 80,
  "apostilaSlug": "html-53",
  "hints": [
   "O label aponta para o campo: for=\"email\" e id=\"email\".",
   "A descrição do erro liga pelo aria-describedby=\"erro-email\".",
   "O parágrafo do erro precisa existir com id=\"erro-email\" e texto claro."
  ],
  "solutionNote": "aria-describedby faz o leitor de tela ler a instrução/erro junto do campo. Erro só com borda vermelha exclui quem não enxerga cor — texto resolve para todo mundo.",
  "starterCode": "<main>\n  <h1>Inscrição no desafio JL Code</h1>\n  <form>\n    <label>E-mail</label>\n    <input type=\"text\">\n    <button type=\"submit\">Inscrever</button>\n  </form>\n</main>\n<!-- Torne o formulário auditável: label, tipo, obrigatório e erro descrito -->",
  "solution": "<main>\n  <h1>Inscrição no desafio JL Code</h1>\n  <form>\n    <label for=\"email\">E-mail</label>\n    <input id=\"email\" name=\"email\" type=\"email\" required autocomplete=\"email\" aria-describedby=\"erro-email\">\n    <p id=\"erro-email\">Use um e-mail válido, como nome@exemplo.com, para receber a confirmação.</p>\n    <button type=\"submit\">Inscrever</button>\n  </form>\n</main>",
  "tests": [
   {
    "label": "O label está associado ao campo",
    "check": {
     "kind": "exists",
     "selector": "label[for=\"email\"]"
    }
   },
   {
    "label": "O campo usa type=\"email\"",
    "check": {
     "kind": "attr",
     "selector": "input#email",
     "name": "type",
     "equals": "email"
    }
   },
   {
    "label": "O campo é obrigatório",
    "check": {
     "kind": "attr",
     "selector": "input#email",
     "name": "required",
     "exists": true
    }
   },
   {
    "label": "O preenchimento automático está declarado",
    "check": {
     "kind": "attr",
     "selector": "input#email",
     "name": "autocomplete",
     "equals": "email"
    }
   },
   {
    "label": "O erro está ligado com aria-describedby",
    "check": {
     "kind": "attr",
     "selector": "input#email",
     "name": "aria-describedby",
     "equals": "erro-email"
    }
   },
   {
    "label": "A mensagem de erro existe em texto",
    "check": {
     "kind": "text",
     "selector": "p#erro-email",
     "includes": "e-mail"
    }
   }
  ]
 },
 {
  "id": "html-portfolio",
  "technology": "HTML",
  "type": "code",
  "level": "Profissional",
  "title": "Portfólio semântico",
  "description": "Um portfólio pronto para recrutadores e leitores de tela usa landmarks claros, navegação por âncoras e projetos como articles com links descritivos.",
  "goal": "Estruture o portfólio com header e nav (links para #projetos e #contato), main com uma section id=\"projetos\" contendo pelo menos 2 articles de projeto com link, uma section id=\"contato\" e footer. Apenas um h1.",
  "points": 80,
  "apostilaSlug": "html-57",
  "hints": [
   "O header guarda o h1 com seu nome e o nav com as âncoras.",
   "Cada projeto é um article com h3 e link descritivo.",
   "As seções carregam os ids que o menu aponta: projetos e contato."
  ],
  "solutionNote": "Landmarks + âncoras casando com ids é o que torna o portfólio navegável por teclado e leitor de tela — e legível para quem avalia seu código.",
  "starterCode": "<header>\n  <h1>Meu nome</h1>\n</header>\n<main>\n  <!-- Apresente seus projetos e o contato aqui -->\n</main>",
  "solution": "<header>\n  <h1>Ana Souza — desenvolvedora front-end</h1>\n  <nav aria-label=\"Navegação principal\">\n    <ul>\n      <li><a href=\"#projetos\">Projetos</a></li>\n      <li><a href=\"#contato\">Contato</a></li>\n    </ul>\n  </nav>\n</header>\n<main>\n  <section id=\"projetos\">\n    <h2>Projetos</h2>\n    <article>\n      <h3>Site da padaria do bairro</h3>\n      <p>Página institucional com cardápio e horários.</p>\n      <a href=\"https://exemplo.com/padaria\">Ver o site da padaria</a>\n    </article>\n    <article>\n      <h3>Lista de estudos</h3>\n      <p>Organizador de tarefas feito com HTML semântico.</p>\n      <a href=\"https://exemplo.com/estudos\">Ver a lista de estudos</a>\n    </article>\n  </section>\n  <section id=\"contato\">\n    <h2>Contato</h2>\n    <p>Escreva para ana@exemplo.com.</p>\n  </section>\n</main>\n<footer>Portfólio de Ana Souza</footer>",
  "tests": [
   {
    "label": "Existe exatamente um h1",
    "check": {
     "kind": "count",
     "selector": "h1",
     "equals": 1
    }
   },
   {
    "label": "O menu aponta para os projetos",
    "check": {
     "kind": "exists",
     "selector": "nav a[href=\"#projetos\"]"
    }
   },
   {
    "label": "A seção de projetos tem pelo menos 2 articles",
    "check": {
     "kind": "count",
     "selector": "section#projetos article",
     "min": 2
    }
   },
   {
    "label": "Os projetos têm links",
    "check": {
     "kind": "count",
     "selector": "section#projetos article a",
     "min": 2
    }
   },
   {
    "label": "Existe a seção de contato",
    "check": {
     "kind": "exists",
     "selector": "section#contato"
    }
   },
   {
    "label": "Existe um footer",
    "check": {
     "kind": "exists",
     "selector": "footer"
    }
   }
  ]
 },
 {
  "id": "html-seo",
  "technology": "HTML",
  "type": "code",
  "level": "Profissional",
  "title": "SEO técnico",
  "description": "Uma página de artigo pronta para busca combina documento completo, metadados sociais, hierarquia limpa e mídia descrita.",
  "goal": "Monte o documento do artigo com title, meta description, og:title, apenas um h1, um article com imagem com alt e time com datetime.",
  "points": 80,
  "apostilaSlug": "html-89",
  "hints": [
   "Comece pelo documento completo: doctype, lang, charset e viewport.",
   "Description e og:title vivem no head.",
   "No corpo: um h1, article, img com alt e time datetime."
  ],
  "solutionNote": "SEO técnico é a soma de documento válido, metadados completos e conteúdo bem marcado. Nenhum truque compensa a falta dessa base.",
  "starterCode": "<!doctype html>\n<html lang=\"pt-BR\">\n  <head>\n    <meta charset=\"utf-8\">\n    <title>Artigo</title>\n  </head>\n  <body>\n    <main><h1>Artigo</h1></main>\n  </body>\n</html>\n<!-- Complete os metadados e o conteúdo do artigo -->",
  "solution": "<!doctype html>\n<html lang=\"pt-BR\">\n  <head>\n    <meta charset=\"utf-8\">\n    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n    <title>Como estudar HTML todos os dias — JL Code</title>\n    <meta name=\"description\" content=\"Rotina simples para estudar HTML um pouco todos os dias e publicar seu primeiro site.\">\n    <meta property=\"og:title\" content=\"Como estudar HTML todos os dias — JL Code\">\n    <meta property=\"og:type\" content=\"article\">\n  </head>\n  <body>\n    <main>\n      <article>\n        <h1>Como estudar HTML todos os dias</h1>\n        <p>Publicado em <time datetime=\"2026-12-16\">16 de dezembro de 2026</time>.</p>\n        <img src=\"estudos.jpg\" alt=\"Caderno de anotações ao lado de um notebook com código HTML\">\n        <p>Constância vence intensidade: vinte minutos por dia constroem a base.</p>\n      </article>\n    </main>\n  </body>\n</html>",
  "tests": [
   {
    "label": "Existe meta description com conteúdo",
    "check": {
     "kind": "attr",
     "selector": "meta[name=\"description\"]",
     "name": "content",
     "exists": true
    }
   },
   {
    "label": "Existe og:title para compartilhamento",
    "check": {
     "kind": "exists",
     "selector": "meta[property=\"og:title\"]"
    }
   },
   {
    "label": "Existe exatamente um h1",
    "check": {
     "kind": "count",
     "selector": "h1",
     "equals": 1
    }
   },
   {
    "label": "A imagem do artigo tem alt",
    "check": {
     "kind": "attr",
     "selector": "article img",
     "name": "alt",
     "exists": true
    }
   },
   {
    "label": "A data usa time com datetime",
    "check": {
     "kind": "attr",
     "selector": "time",
     "name": "datetime",
     "exists": true
    }
   }
  ]
 },
 {
  "id": "html-dialog",
  "technology": "HTML",
  "type": "code",
  "level": "Profissional",
  "title": "Diálogo nativo acessível",
  "description": "A tag dialog cria janelas modais nativas. Com aria-labelledby apontando para o título e um form method=\"dialog\", fechar funciona sem JavaScript.",
  "goal": "Crie um dialog aberto (atributo open) com aria-labelledby=\"titulo-dialogo\", um h2 com esse id e um formulário method=\"dialog\" com botão \"Fechar\".",
  "points": 80,
  "apostilaSlug": "html-39",
  "hints": [
   "O dialog aberto leva o atributo open.",
   "O nome acessível vem de aria-labelledby=\"titulo-dialogo\".",
   "Fechar sem script: <form method=\"dialog\"><button>Fechar</button></form>."
  ],
  "solutionNote": "dialog nativo cuida de foco e tecla Escape quando aberto com showModal(). O form method=\"dialog\" fecha a janela declarativamente.",
  "starterCode": "<main>\n  <h1>Confirmação de inscrição</h1>\n  <dialog>\n    <p>Inscrição recebida!</p>\n  </dialog>\n</main>\n<!-- Abra o diálogo, nomeie e adicione o botão de fechar -->",
  "solution": "<main>\n  <h1>Confirmação de inscrição</h1>\n  <dialog open aria-labelledby=\"titulo-dialogo\">\n    <h2 id=\"titulo-dialogo\">Inscrição recebida!</h2>\n    <p>Você receberá os detalhes da turma por e-mail.</p>\n    <form method=\"dialog\">\n      <button>Fechar</button>\n    </form>\n  </dialog>\n</main>",
  "tests": [
   {
    "label": "O diálogo está aberto",
    "check": {
     "kind": "exists",
     "selector": "dialog[open]"
    }
   },
   {
    "label": "O diálogo é nomeado pelo título",
    "check": {
     "kind": "attr",
     "selector": "dialog",
     "name": "aria-labelledby",
     "equals": "titulo-dialogo"
    }
   },
   {
    "label": "O título do diálogo existe",
    "check": {
     "kind": "exists",
     "selector": "dialog h2#titulo-dialogo"
    }
   },
   {
    "label": "Existe o formulário que fecha o diálogo",
    "check": {
     "kind": "exists",
     "selector": "form[method=\"dialog\"] button"
    }
   },
   {
    "label": "O botão diz Fechar",
    "check": {
     "kind": "text",
     "selector": "form[method=\"dialog\"] button",
     "includes": "fechar"
    }
   }
  ]
 },
 {
  "id": "html-projeto-final",
  "technology": "HTML",
  "type": "code",
  "level": "Profissional",
  "title": "Projeto final: página de curso",
  "description": "O projeto final junta tudo: skip link para teclado, landmarks, seções com projetos, formulário de inscrição e rodapé.",
  "goal": "Monte a página do curso com link \"Pular para o conteúdo\" apontando para #conteudo, header com nav, main id=\"conteudo\" com h1 único, pelo menos 2 articles de módulos, formulário com label e campo de e-mail, e footer.",
  "points": 80,
  "apostilaSlug": "html-100",
  "hints": [
   "O skip link é o primeiro elemento: <a href=\"#conteudo\">Pular para o conteúdo</a>.",
   "O main carrega id=\"conteudo\" para receber o salto.",
   "Módulos viram articles; a inscrição, um form com label e type=\"email\"."
  ],
  "solutionNote": "Essa página resume a trilha: estrutura, semântica, acessibilidade e formulário trabalhando juntos, como em um site real.",
  "starterCode": "<header>\n  <strong>JL Code</strong>\n</header>\n<main>\n  <h1>Curso de HTML</h1>\n</main>\n<!-- Complete a página: skip link, navegação, módulos, inscrição e rodapé -->",
  "solution": "<a href=\"#conteudo\">Pular para o conteúdo</a>\n<header>\n  <strong>JL Code</strong>\n  <nav aria-label=\"Navegação principal\">\n    <ul>\n      <li><a href=\"#modulos\">Módulos</a></li>\n      <li><a href=\"#inscricao\">Inscrição</a></li>\n    </ul>\n  </nav>\n</header>\n<main id=\"conteudo\">\n  <h1>Curso de HTML</h1>\n  <p>Aprenda a estruturar páginas profissionais, do primeiro título ao projeto final.</p>\n  <section id=\"modulos\">\n    <h2>Módulos</h2>\n    <article>\n      <h3>Estrutura e texto</h3>\n      <p>Documento, títulos, parágrafos, listas e links.</p>\n    </article>\n    <article>\n      <h3>Formulários e acessibilidade</h3>\n      <p>Labels, validação nativa e navegação por teclado.</p>\n    </article>\n  </section>\n  <section id=\"inscricao\">\n    <h2>Inscrição</h2>\n    <form>\n      <label for=\"email\">E-mail</label>\n      <input id=\"email\" name=\"email\" type=\"email\" required autocomplete=\"email\">\n      <button type=\"submit\">Quero me inscrever</button>\n    </form>\n  </section>\n</main>\n<footer>JL Code — curso de programação</footer>",
  "tests": [
   {
    "label": "Existe o link para pular ao conteúdo",
    "check": {
     "kind": "text",
     "selector": "a[href=\"#conteudo\"]",
     "includes": "pular"
    }
   },
   {
    "label": "O main recebe o salto do skip link",
    "check": {
     "kind": "exists",
     "selector": "main#conteudo"
    }
   },
   {
    "label": "Existe exatamente um h1",
    "check": {
     "kind": "count",
     "selector": "h1",
     "equals": 1
    }
   },
   {
    "label": "Existem pelo menos 2 módulos em article",
    "check": {
     "kind": "count",
     "selector": "article",
     "min": 2
    }
   },
   {
    "label": "O formulário tem label e e-mail",
    "check": {
     "kind": "exists",
     "selector": "form label[for=\"email\"]"
    }
   },
   {
    "label": "Existe um footer",
    "check": {
     "kind": "exists",
     "selector": "footer"
    }
   }
  ]
 },
 {
  "id": "css-seletores-elemento",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Primeiros seletores de elemento",
  "description": "Toda regra de CSS começa escolhendo o que será estilizado. Aqui você usa seletores de elemento para dar identidade a um título e a um parágrafo.",
  "goal": "Deixe o h1 com a cor #0b5fc0 e fonte de 32px, e o parágrafo com cor #334155 e fonte de 18px.",
  "points": 20,
  "apostilaSlug": "css-04",
  "hints": [
   "O seletor é o nome da tag, sem < >: h1 { ... } e p { ... }.",
   "Cor do texto é a propriedade color; tamanho da fonte é font-size.",
   "Confira os valores exatos: h1 com color: #0b5fc0 e font-size: 32px; p com color: #334155 e font-size: 18px."
  ],
  "solutionNote": "Seletores de elemento atingem todas as tags daquele tipo na página. É o ponto de partida antes de classes e ids.",
  "starterCode": "<style>\n  /* Complete as regras do h1 e do p */\n  h1 {\n    /* cor e tamanho do título */\n  }\n  p {\n    /* cor e tamanho do parágrafo */\n  }\n</style>\n<h1>Bem-vindo ao JL Code</h1>\n<p>Você está dando os primeiros passos em CSS.</p>",
  "solution": "<style>\n  h1 {\n    color: #0b5fc0;\n    font-size: 32px;\n  }\n  p {\n    color: #334155;\n    font-size: 18px;\n  }\n</style>\n<h1>Bem-vindo ao JL Code</h1>\n<p>Você está dando os primeiros passos em CSS.</p>",
  "tests": [
   {
    "label": "O título h1 está na cor #0b5fc0",
    "check": {
     "kind": "style",
     "selector": "h1",
     "property": "color",
     "equals": "rgb(11, 95, 192)"
    }
   },
   {
    "label": "O título tem fonte de 32px",
    "check": {
     "kind": "style",
     "selector": "h1",
     "property": "fontSize",
     "equals": "32px"
    }
   },
   {
    "label": "O parágrafo está na cor #334155",
    "check": {
     "kind": "style",
     "selector": "p",
     "property": "color",
     "equals": "rgb(51, 65, 85)"
    }
   },
   {
    "label": "O parágrafo tem fonte de 18px",
    "check": {
     "kind": "style",
     "selector": "p",
     "property": "fontSize",
     "equals": "18px"
    }
   }
  ]
 },
 {
  "id": "css-colors",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Cores e tipografia",
  "description": "Estilize uma apresentação usando CSS dentro da página, combinando cor, fonte e espaçamento como em um cartão de visita digital.",
  "goal": "Deixe o título na cor #1769e0, o parágrafo com fonte Arial (com sans-serif de reserva) e o corpo da página com margem de 24px e fundo #f4f8ff.",
  "points": 20,
  "apostilaSlug": "css-13",
  "hints": [
   "A cor do título já está no código: confira se ela continua #1769e0.",
   "Fonte se declara com font-family: Arial, sans-serif; — a segunda é a reserva.",
   "Estilize o body com margin: 24px e background: #f4f8ff para dar respiro e fundo à página."
  ],
  "solutionNote": "Cor, família de fonte e margem do body são a base visual de qualquer página: definem identidade e respiro antes dos componentes.",
  "starterCode": "<style>\n  h1 { color: #1769e0; }\n  p { font-family: Arial, sans-serif; }\n  /* Falta estilizar o body: margem e cor de fundo */\n</style>\n<h1>Meu cartão</h1>\n<p>Eu estou aprendendo CSS.</p>",
  "solution": "<style>\n  body {\n    margin: 24px;\n    background: #f4f8ff;\n    font-family: Arial, sans-serif;\n  }\n  h1 { color: #1769e0; }\n  p { font-family: Arial, sans-serif; }\n</style>\n<h1>Meu cartão</h1>\n<p>Eu estou aprendendo CSS.</p>",
  "tests": [
   {
    "label": "O título está na cor #1769e0",
    "check": {
     "kind": "style",
     "selector": "h1",
     "property": "color",
     "equals": "rgb(23, 105, 224)"
    }
   },
   {
    "label": "O parágrafo usa a fonte Arial",
    "check": {
     "kind": "style",
     "selector": "p",
     "property": "fontFamily",
     "includes": "Arial"
    }
   },
   {
    "label": "A página tem margem de 24px",
    "check": {
     "kind": "style",
     "selector": "body",
     "property": "marginTop",
     "equals": "24px"
    }
   },
   {
    "label": "O fundo da página é #f4f8ff",
    "check": {
     "kind": "style",
     "selector": "body",
     "property": "backgroundColor",
     "equals": "rgb(244, 248, 255)"
    }
   }
  ]
 },
 {
  "id": "css-quiz-sintaxe",
  "technology": "CSS",
  "type": "quiz",
  "level": "Básico",
  "title": "Anatomia de uma regra CSS",
  "description": "Antes de escrever muito CSS, vale dominar o vocabulário: seletor, propriedade, valor e declaração.",
  "goal": "Na regra h1 { color: #1769e0; }, identifique o papel de cada parte.",
  "points": 10,
  "apostilaSlug": "css-03",
  "hints": [
   "O que vem antes das chaves escolhe o elemento.",
   "Dentro das chaves, o que vem antes dos dois-pontos é o que será mudado.",
   "color é a propriedade; #1769e0 é o valor; h1 é o seletor."
  ],
  "solutionNote": "Regra = seletor + bloco de declarações. Cada declaração é propriedade: valor, terminada por ponto e vírgula.",
  "options": [
   "h1 é a propriedade, color é o seletor e #1769e0 é o valor",
   "h1 é o seletor, color é a propriedade e #1769e0 é o valor",
   "h1 é o valor, color é o seletor e #1769e0 é a propriedade",
   "Os três são seletores diferentes para o mesmo elemento"
  ],
  "answer": 1,
  "explanation": "O seletor (h1) escolhe o elemento, a propriedade (color) diz o que muda e o valor (#1769e0) diz como fica. Juntos, propriedade e valor formam uma declaração."
 },
 {
  "id": "css-classes",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Classes reutilizáveis",
  "description": "Classes permitem estilizar só alguns elementos e reaproveitar o mesmo visual em vários lugares, como selos e avisos.",
  "goal": "Crie a classe .destaque com fundo #fff3cd, texto #7a5b00 e padding de 12px; e a classe .aviso com texto #b91c1c e fonte em negrito (peso 700).",
  "points": 20,
  "apostilaSlug": "css-05",
  "hints": [
   "No CSS, classe se escreve com ponto: .destaque { ... }.",
   "Fundo é background, cor do texto é color e respiro interno é padding.",
   "Negrito com número: font-weight: 700."
  ],
  "solutionNote": "Classes são o seletor mais usado no dia a dia: reutilizáveis, previsíveis e sem a força exagerada do id.",
  "starterCode": "<style>\n  /* Crie as regras das classes .destaque e .aviso */\n</style>\n<p class=\"destaque\">Promoção da semana: trilha Pro com certificado.</p>\n<p class=\"aviso\">Atenção: as vagas são limitadas.</p>\n<p>Texto comum, sem classe.</p>",
  "solution": "<style>\n  .destaque {\n    background: #fff3cd;\n    color: #7a5b00;\n    padding: 12px;\n  }\n  .aviso {\n    color: #b91c1c;\n    font-weight: 700;\n  }\n</style>\n<p class=\"destaque\">Promoção da semana: trilha Pro com certificado.</p>\n<p class=\"aviso\">Atenção: as vagas são limitadas.</p>\n<p>Texto comum, sem classe.</p>",
  "tests": [
   {
    "label": "O destaque tem fundo #fff3cd",
    "check": {
     "kind": "style",
     "selector": ".destaque",
     "property": "backgroundColor",
     "equals": "rgb(255, 243, 205)"
    }
   },
   {
    "label": "O destaque tem padding de 12px",
    "check": {
     "kind": "style",
     "selector": ".destaque",
     "property": "paddingTop",
     "equals": "12px"
    }
   },
   {
    "label": "O aviso está em vermelho #b91c1c",
    "check": {
     "kind": "style",
     "selector": ".aviso",
     "property": "color",
     "equals": "rgb(185, 28, 28)"
    }
   },
   {
    "label": "O aviso está em negrito (peso 700)",
    "check": {
     "kind": "style",
     "selector": ".aviso",
     "property": "fontWeight",
     "equals": "700"
    }
   }
  ]
 },
 {
  "id": "css-fill-seletores",
  "technology": "CSS",
  "type": "fill",
  "level": "Básico",
  "title": "Complete os seletores",
  "description": "Complete as lacunas com o símbolo certo para cada tipo de seletor: elemento, classe e id.",
  "goal": "Preencha cada lacuna para que as três regras funcionem: título, classe .preco e id #topo.",
  "points": 20,
  "apostilaSlug": "css-05",
  "hints": [
   "Seletor de elemento é só o nome da tag.",
   "Classe começa com ponto.",
   "Id começa com cerquilha (#)."
  ],
  "solutionNote": "Elemento sem símbolo, classe com ponto e id com # são os três seletores fundamentais.",
  "template": "<style>\n  {{1}} { color: #0b5fc0; }\n  {{2}}preco { font-weight: 700; }\n  {{3}}topo { background: #0f172a; color: white; }\n</style>\n<header id=\"topo\">JL Code</header>\n<h1>Planos</h1>\n<p class=\"preco\">R$ 49,90</p>",
  "blanks": [
   {
    "answer": "h1",
    "alternatives": []
   },
   {
    "answer": ".",
    "alternatives": []
   },
   {
    "answer": "#",
    "alternatives": []
   }
  ]
 },
 {
  "id": "css-combinadores",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Combinadores: descendente e filho",
  "description": "Combinadores deixam o CSS preciso: estilize só os links dentro do menu, sem afetar o resto da página.",
  "goal": "Deixe os links dentro de .menu sem sublinhado e na cor #0b5fc0, e os itens filhos diretos da lista .menu com padding de 8px.",
  "points": 20,
  "apostilaSlug": "css-07",
  "hints": [
   "Descendente se escreve com espaço: .menu a atinge links em qualquer profundidade dentro do menu.",
   "Filho direto usa > : .menu > li só atinge os li filhos imediatos.",
   "Remover sublinhado: text-decoration: none."
  ],
  "solutionNote": "Espaço = descendente em qualquer nível; > = filho direto. Essa diferença evita estilos vazando para componentes internos.",
  "starterCode": "<style>\n  .menu { list-style: none; padding: 0; }\n  /* Estilize os links do menu e os itens filhos diretos */\n</style>\n<ul class=\"menu\">\n  <li><a href=\"#\">Início</a></li>\n  <li><a href=\"#\">Cursos</a></li>\n  <li><a href=\"#\">Planos</a></li>\n</ul>\n<p>Veja também <a href=\"#\">nosso blog</a>.</p>",
  "solution": "<style>\n  .menu { list-style: none; padding: 0; }\n  .menu a {\n    color: #0b5fc0;\n    text-decoration: none;\n    font-weight: 600;\n  }\n  .menu > li { padding: 8px; }\n</style>\n<ul class=\"menu\">\n  <li><a href=\"#\">Início</a></li>\n  <li><a href=\"#\">Cursos</a></li>\n  <li><a href=\"#\">Planos</a></li>\n</ul>\n<p>Veja também <a href=\"#\">nosso blog</a>.</p>",
  "tests": [
   {
    "label": "Os links do menu estão na cor #0b5fc0",
    "check": {
     "kind": "style",
     "selector": ".menu a",
     "property": "color",
     "equals": "rgb(11, 95, 192)"
    }
   },
   {
    "label": "Os links do menu não têm sublinhado",
    "check": {
     "kind": "code",
     "matches": "\\.menu\\s+a\\s*\\{[^}]*text-decoration:\\s*none",
     "flags": "i"
    }
   },
   {
    "label": "Os itens do menu têm padding de 8px",
    "check": {
     "kind": "style",
     "selector": ".menu > li",
     "property": "paddingTop",
     "equals": "8px"
    }
   },
   {
    "label": "O combinador de filho direto foi usado",
    "check": {
     "kind": "code",
     "matches": "\\.menu\\s*>\\s*li",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "css-quiz-cascata",
  "technology": "CSS",
  "type": "quiz",
  "level": "Básico",
  "title": "Cascata: a última regra vence",
  "description": "Quando duas regras iguais disputam o mesmo elemento, o CSS precisa de um desempate. Entenda a regra mais simples da cascata.",
  "goal": "Duas regras p { color: ... } aparecem no arquivo. Qual cor o parágrafo recebe?",
  "points": 10,
  "apostilaSlug": "css-10",
  "hints": [
   "Pense no nome: cascata é como uma folha que cai por cima da outra.",
   "Com a mesma especificidade, a ordem no arquivo decide.",
   "A regra escrita por último sobrescreve a anterior."
  ],
  "solutionNote": "Mesma especificidade, vence a última declaração no arquivo. Por isso a ordem do CSS importa.",
  "options": [
   "A cor da primeira regra, porque ela foi definida primeiro",
   "A cor da última regra, porque ela sobrescreve a anterior",
   "Uma mistura das duas cores",
   "Nenhuma: o navegador ignora regras repetidas"
  ],
  "answer": 1,
  "explanation": "Com especificidade igual, a cascata aplica a declaração que aparece por último no arquivo."
 },
 {
  "id": "css-fundo-gradiente",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Fundos com gradiente",
  "description": "Gradientes dão profundidade a cabeçalhos e botões sem precisar de imagem. Monte um banner com degradê azul.",
  "goal": "Crie um banner .hero com gradiente linear de #1769e0 para #38bdf8, texto branco, padding de 32px e cantos arredondados de 16px.",
  "points": 20,
  "apostilaSlug": "css-15",
  "hints": [
   "Gradiente é valor de background: linear-gradient(...).",
   "A sintaxe: linear-gradient(135deg, #1769e0, #38bdf8).",
   "Cantos arredondados: border-radius: 16px."
  ],
  "solutionNote": "linear-gradient(ângulo, cor inicial, cor final) cria o degradê; o texto branco precisa de contraste suficiente sobre as duas cores.",
  "starterCode": "<style>\n  .hero {\n    /* fundo em gradiente, texto branco, padding e cantos */\n  }\n</style>\n<section class=\"hero\">\n  <h1>Aprenda programação</h1>\n  <p>HTML, CSS e JavaScript com a professora Gabriela.</p>\n</section>",
  "solution": "<style>\n  .hero {\n    background: linear-gradient(135deg, #1769e0, #38bdf8);\n    color: white;\n    padding: 32px;\n    border-radius: 16px;\n  }\n</style>\n<section class=\"hero\">\n  <h1>Aprenda programação</h1>\n  <p>HTML, CSS e JavaScript com a professora Gabriela.</p>\n</section>",
  "tests": [
   {
    "label": "O banner usa um gradiente linear",
    "check": {
     "kind": "code",
     "matches": "linear-gradient\\([^)]*#1769e0[^)]*#38bdf8",
     "flags": "i"
    }
   },
   {
    "label": "O texto do banner é branco",
    "check": {
     "kind": "style",
     "selector": ".hero",
     "property": "color",
     "equals": "rgb(255, 255, 255)"
    }
   },
   {
    "label": "O banner tem padding de 32px",
    "check": {
     "kind": "style",
     "selector": ".hero",
     "property": "paddingTop",
     "equals": "32px"
    }
   },
   {
    "label": "Os cantos têm raio de 16px",
    "check": {
     "kind": "style",
     "selector": ".hero",
     "property": "borderRadius",
     "equals": "16px"
    }
   }
  ]
 },
 {
  "id": "css-tipografia",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Tipografia que respira",
  "description": "Boa tipografia é tamanho, peso, altura de linha e alinhamento trabalhando juntos para o texto ser fácil de ler.",
  "goal": "Centralize o título, deixe-o com 36px e peso 800; o parágrafo deve ter altura de linha 1.6 e alinhamento centralizado.",
  "points": 20,
  "apostilaSlug": "css-17",
  "hints": [
   "Centralizar texto: text-align: center.",
   "Peso da fonte: font-weight (800 é bem forte).",
   "Altura de linha sem unidade: line-height: 1.6 — ela multiplica o tamanho da fonte."
  ],
  "solutionNote": "line-height sem unidade (1.6) escala com a fonte e é o padrão recomendado para textos longos.",
  "starterCode": "<style>\n  h1 {\n    /* tamanho, peso e alinhamento do título */\n  }\n  p {\n    /* altura de linha e alinhamento do parágrafo */\n  }\n</style>\n<h1>Programação para todos</h1>\n<p>Com aulas práticas e apostilas completas, você aprende construindo projetos reais desde a primeira semana.</p>",
  "solution": "<style>\n  h1 {\n    font-size: 36px;\n    font-weight: 800;\n    text-align: center;\n  }\n  p {\n    line-height: 1.6;\n    text-align: center;\n  }\n</style>\n<h1>Programação para todos</h1>\n<p>Com aulas práticas e apostilas completas, você aprende construindo projetos reais desde a primeira semana.</p>",
  "tests": [
   {
    "label": "O título tem 36px",
    "check": {
     "kind": "style",
     "selector": "h1",
     "property": "fontSize",
     "equals": "36px"
    }
   },
   {
    "label": "O título tem peso 800",
    "check": {
     "kind": "style",
     "selector": "h1",
     "property": "fontWeight",
     "equals": "800"
    }
   },
   {
    "label": "O título está centralizado",
    "check": {
     "kind": "style",
     "selector": "h1",
     "property": "textAlign",
     "equals": "center"
    }
   },
   {
    "label": "O parágrafo tem altura de linha 1.6",
    "check": {
     "kind": "code",
     "matches": "line-height:\\s*1\\.6",
     "flags": "i"
    }
   },
   {
    "label": "O parágrafo está centralizado",
    "check": {
     "kind": "style",
     "selector": "p",
     "property": "textAlign",
     "equals": "center"
    }
   }
  ]
 },
 {
  "id": "css-order-regra",
  "technology": "CSS",
  "type": "order",
  "level": "Básico",
  "title": "Monte uma regra CSS",
  "description": "Coloque as peças de uma regra na ordem em que o navegador espera lê-las.",
  "goal": "Ordene as linhas para formar uma regra válida que pinta o título de azul.",
  "points": 20,
  "apostilaSlug": "css-03",
  "hints": [
   "A regra começa pelo seletor.",
   "A chave de abertura vem logo depois do seletor.",
   "A declaração termina com ponto e vírgula, e a chave fecha a regra."
  ],
  "solutionNote": "Seletor, abre-chaves, declarações e fecha-chaves: essa é a estrutura de toda regra CSS.",
  "lines": [
   "h1 {",
   "  color: #1769e0;",
   "  font-size: 32px;",
   "}"
  ]
 },
 {
  "id": "css-box-model",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Box model na prática",
  "description": "Todo elemento é uma caixa: conteúdo, padding, borda e margem. Ajuste as camadas de um cartão de curso.",
  "goal": "Dê ao .cartao padding de 24px, margem de 16px, borda sólida de 2px na cor #49b7ff e box-sizing: border-box.",
  "points": 20,
  "apostilaSlug": "css-22",
  "hints": [
   "Padding é o respiro interno; margin é o espaço externo.",
   "Borda completa: border: 2px solid #49b7ff.",
   "box-sizing: border-box faz a largura incluir padding e borda — o padrão profissional."
  ],
  "solutionNote": "Com border-box, width passa a ser a largura total da caixa, o que torna layouts previsíveis.",
  "starterCode": "<style>\n  .cartao {\n    background: #f4f8ff;\n    /* padding, margem, borda e box-sizing */\n  }\n</style>\n<article class=\"cartao\">\n  <h2>Curso de CSS</h2>\n  <p>Do seletor ao layout responsivo.</p>\n</article>",
  "solution": "<style>\n  .cartao {\n    background: #f4f8ff;\n    padding: 24px;\n    margin: 16px;\n    border: 2px solid #49b7ff;\n    box-sizing: border-box;\n  }\n</style>\n<article class=\"cartao\">\n  <h2>Curso de CSS</h2>\n  <p>Do seletor ao layout responsivo.</p>\n</article>",
  "tests": [
   {
    "label": "O cartão tem padding de 24px",
    "check": {
     "kind": "style",
     "selector": ".cartao",
     "property": "paddingTop",
     "equals": "24px"
    }
   },
   {
    "label": "O cartão tem margem de 16px",
    "check": {
     "kind": "style",
     "selector": ".cartao",
     "property": "marginTop",
     "equals": "16px"
    }
   },
   {
    "label": "A borda tem 2px",
    "check": {
     "kind": "style",
     "selector": ".cartao",
     "property": "borderTopWidth",
     "equals": "2px"
    }
   },
   {
    "label": "A borda é sólida",
    "check": {
     "kind": "style",
     "selector": ".cartao",
     "property": "borderTopStyle",
     "equals": "solid"
    }
   },
   {
    "label": "O box-sizing é border-box",
    "check": {
     "kind": "style",
     "selector": ".cartao",
     "property": "boxSizing",
     "equals": "border-box"
    }
   }
  ]
 },
 {
  "id": "exam-css-foundations",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Seletores e box model",
  "description": "Aplique cor, padding, margin e borda em um cartão — exatamente o tipo de tarefa da avaliação de CSS.",
  "goal": "Complete o .card com cor #0b5fc0, padding de 24px, margem de 24px, borda sólida de 2px #49b7ff e cantos de 16px.",
  "points": 20,
  "apostilaSlug": "css-92",
  "hints": [
   "Comece pela cor do texto e pelo padding.",
   "A borda junta largura, estilo e cor: border: 2px solid #49b7ff.",
   "Cantos arredondados: border-radius: 16px."
  ],
  "solutionNote": "Este cartão resume a base da prova: seletor de classe + camadas do box model + border-radius.",
  "starterCode": "<style>\n  .card {\n    /* cor, padding, margem, borda e cantos do cartão */\n  }\n</style>\n<article class=\"card\"><h1>CSS na prática</h1><p>Organize com o box model.</p></article>",
  "solution": "<style>\n  .card {\n    color: #0b5fc0;\n    padding: 24px;\n    margin: 24px;\n    border: 2px solid #49b7ff;\n    border-radius: 16px;\n  }\n</style>\n<article class=\"card\"><h1>CSS na prática</h1><p>Organize com o box model.</p></article>",
  "tests": [
   {
    "label": "O texto do cartão é #0b5fc0",
    "check": {
     "kind": "style",
     "selector": ".card",
     "property": "color",
     "equals": "rgb(11, 95, 192)"
    }
   },
   {
    "label": "O cartão tem padding de 24px",
    "check": {
     "kind": "style",
     "selector": ".card",
     "property": "paddingTop",
     "equals": "24px"
    }
   },
   {
    "label": "O cartão tem margem de 24px",
    "check": {
     "kind": "style",
     "selector": ".card",
     "property": "marginTop",
     "equals": "24px"
    }
   },
   {
    "label": "A borda tem 2px sólidos",
    "check": {
     "kind": "style",
     "selector": ".card",
     "property": "borderTopWidth",
     "equals": "2px"
    }
   },
   {
    "label": "Os cantos têm raio de 16px",
    "check": {
     "kind": "style",
     "selector": ".card",
     "property": "borderRadius",
     "equals": "16px"
    }
   }
  ]
 },
 {
  "id": "css-fill-box",
  "technology": "CSS",
  "type": "fill",
  "level": "Básico",
  "title": "Complete o box model",
  "description": "Complete as propriedades do box model de um botão: respiro interno, espaço externo e cantos.",
  "goal": "Preencha as lacunas com padding, margin e border-radius.",
  "points": 20,
  "apostilaSlug": "css-25",
  "hints": [
   "Respiro dentro da caixa, entre conteúdo e borda.",
   "Espaço fora da caixa, entre ela e os vizinhos.",
   "A propriedade dos cantos arredondados."
  ],
  "solutionNote": "Padding = dentro, margin = fora, border-radius = cantos. Não confunda padding com margin.",
  "template": "<style>\n  .botao {\n    background: #1769e0;\n    color: white;\n    {{1}}: 12px 20px;\n    {{2}}: 16px;\n    {{3}}: 8px;\n  }\n</style>\n<button class=\"botao\">Começar</button>",
  "blanks": [
   {
    "answer": "padding",
    "alternatives": []
   },
   {
    "answer": "margin",
    "alternatives": []
   },
   {
    "answer": "border-radius",
    "alternatives": []
   }
  ]
 },
 {
  "id": "css-bordas-sombras",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Bordas, cantos e sombra",
  "description": "Cartões profissionais combinam borda sutil, cantos arredondados e uma sombra suave que os descola do fundo.",
  "goal": "Estilize o .produto com borda de 1px sólida #dbeafe, cantos de 12px, sombra suave e padding de 20px.",
  "points": 20,
  "apostilaSlug": "css-26",
  "hints": [
   "Borda fina: border: 1px solid #dbeafe.",
   "Sombra: box-shadow: 0 8px 24px rgba(15, 23, 42, 0.12).",
   "Não esqueça o padding de 20px e o border-radius de 12px."
  ],
  "solutionNote": "box-shadow recebe deslocamento x, y, desfoque e cor; sombras suaves e translúcidas parecem profissionais.",
  "starterCode": "<style>\n  .produto {\n    background: white;\n    /* borda, cantos, sombra e padding */\n  }\n</style>\n<article class=\"produto\">\n  <h2>Teclado mecânico</h2>\n  <p>R$ 349,90</p>\n</article>",
  "solution": "<style>\n  .produto {\n    background: white;\n    border: 1px solid #dbeafe;\n    border-radius: 12px;\n    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.12);\n    padding: 20px;\n  }\n</style>\n<article class=\"produto\">\n  <h2>Teclado mecânico</h2>\n  <p>R$ 349,90</p>\n</article>",
  "tests": [
   {
    "label": "A borda tem 1px",
    "check": {
     "kind": "style",
     "selector": ".produto",
     "property": "borderTopWidth",
     "equals": "1px"
    }
   },
   {
    "label": "Os cantos têm raio de 12px",
    "check": {
     "kind": "style",
     "selector": ".produto",
     "property": "borderRadius",
     "equals": "12px"
    }
   },
   {
    "label": "O cartão tem sombra (box-shadow)",
    "check": {
     "kind": "code",
     "matches": "box-shadow:\\s*[^;]*rgba?\\(",
     "flags": "i"
    }
   },
   {
    "label": "O cartão tem padding de 20px",
    "check": {
     "kind": "style",
     "selector": ".produto",
     "property": "paddingTop",
     "equals": "20px"
    }
   }
  ]
 },
 {
  "id": "css-quiz-unidades",
  "technology": "CSS",
  "type": "quiz",
  "level": "Básico",
  "title": "Unidades: px, rem e em",
  "description": "Unidades relativas deixam o layout respeitar as preferências do usuário. Qual usar para tamanhos de fonte?",
  "goal": "Por que profissionais preferem rem a px para font-size?",
  "points": 10,
  "apostilaSlug": "css-19",
  "hints": [
   "Pense em quem aumenta a fonte do navegador por acessibilidade.",
   "rem é relativo ao tamanho de fonte da raiz (html).",
   "Com rem, o layout acompanha a preferência do usuário; px é fixo."
  ],
  "solutionNote": "rem escala com a fonte raiz e respeita o zoom de texto do usuário; px ignora essa preferência.",
  "options": [
   "Porque rem é mais rápido de digitar",
   "Porque rem acompanha o tamanho de fonte definido pelo usuário no navegador",
   "Porque px não funciona em celulares",
   "Porque rem deixa a fonte sempre maior"
  ],
  "answer": 1,
  "explanation": "1rem equivale ao font-size do elemento raiz. Se o usuário aumenta a fonte do navegador, tudo em rem cresce junto — acessibilidade de verdade."
 },
 {
  "id": "css-display",
  "technology": "CSS",
  "type": "code",
  "level": "Básico",
  "title": "Display: botões lado a lado",
  "description": "Links nascem inline e ignoram padding vertical direito. Transforme-os em botões com display: inline-block.",
  "goal": "Faça os links de .acoes virarem inline-block com padding de 10px 16px, fundo #1769e0, texto branco e sem sublinhado; centralize o bloco .acoes.",
  "points": 20,
  "apostilaSlug": "css-29",
  "hints": [
   "display: inline-block aceita padding e margem, mas continua na mesma linha.",
   "Centralize o contêiner com text-align: center.",
   "Fundo azul, texto branco e text-decoration: none completam o botão."
  ],
  "solutionNote": "inline-block é o meio-termo: flui na linha como texto, mas aceita dimensões e padding como bloco.",
  "starterCode": "<style>\n  .acoes {\n    /* centralize os botões */\n  }\n  .acoes a {\n    /* transforme os links em botões */\n  }\n</style>\n<div class=\"acoes\">\n  <a href=\"#\">Ver planos</a>\n  <a href=\"#\">Falar com a Gabriela</a>\n</div>",
  "solution": "<style>\n  .acoes { text-align: center; }\n  .acoes a {\n    display: inline-block;\n    padding: 10px 16px;\n    background: #1769e0;\n    color: white;\n    text-decoration: none;\n    border-radius: 8px;\n  }\n</style>\n<div class=\"acoes\">\n  <a href=\"#\">Ver planos</a>\n  <a href=\"#\">Falar com a Gabriela</a>\n</div>",
  "tests": [
   {
    "label": "Os links viraram inline-block",
    "check": {
     "kind": "style",
     "selector": ".acoes a",
     "property": "display",
     "equals": "inline-block"
    }
   },
   {
    "label": "Os botões têm padding vertical de 10px",
    "check": {
     "kind": "style",
     "selector": ".acoes a",
     "property": "paddingTop",
     "equals": "10px"
    }
   },
   {
    "label": "Os botões têm fundo #1769e0",
    "check": {
     "kind": "style",
     "selector": ".acoes a",
     "property": "backgroundColor",
     "equals": "rgb(23, 105, 224)"
    }
   },
   {
    "label": "O bloco de ações está centralizado",
    "check": {
     "kind": "style",
     "selector": ".acoes",
     "property": "textAlign",
     "equals": "center"
    }
   }
  ]
 },
 {
  "id": "css-order-box",
  "technology": "CSS",
  "type": "order",
  "level": "Básico",
  "title": "Camadas do box model",
  "description": "Ordene as camadas de uma caixa, da mais interna para a mais externa.",
  "goal": "Coloque as camadas do box model na ordem correta, de dentro para fora.",
  "points": 20,
  "apostilaSlug": "css-22",
  "hints": [
   "No centro fica o texto, a imagem: o conteúdo.",
   "O padding abraça o conteúdo; a borda vem depois dele.",
   "A margem é a camada mais externa, o espaço até os vizinhos."
  ],
  "solutionNote": "Conteúdo → padding → borda → margem. Essa ordem explica quase todo espaçamento em CSS.",
  "lines": [
   "conteúdo",
   "padding (respiro interno)",
   "borda",
   "margin (espaço externo)"
  ]
 },
 {
  "id": "css-quiz-heranca",
  "technology": "CSS",
  "type": "quiz",
  "level": "Básico",
  "title": "Herança de estilos",
  "description": "Algumas propriedades descem dos pais para os filhos automaticamente. Saber quais evita repetir CSS.",
  "goal": "Se você define color e font-family no body, o que acontece com os parágrafos dentro dele?",
  "points": 10,
  "apostilaSlug": "css-12",
  "hints": [
   "Propriedades de texto costumam ser herdadas.",
   "color e font-family são clássicas propriedades herdáveis.",
   "Os filhos herdam, a menos que tenham regra própria."
  ],
  "solutionNote": "color, font-family e outras propriedades de texto são herdadas; margin e padding, não.",
  "options": [
   "Nada: cada elemento precisa da própria regra",
   "Eles herdam a cor e a fonte, salvo se tiverem regra própria",
   "Eles herdam só a cor, nunca a fonte",
   "O navegador mostra um erro de CSS"
  ],
  "answer": 1,
  "explanation": "Propriedades de texto (color, font-family, line-height) são herdadas dos ancestrais. Definir no body cria a base tipográfica da página inteira."
 },
 {
  "id": "css-flex",
  "technology": "CSS",
  "type": "code",
  "level": "Intermediário",
  "title": "Layout com Flexbox",
  "description": "Posicione cartões lado a lado e mantenha espaço entre eles — o trabalho mais comum do Flexbox.",
  "goal": "Faça .cards virar flex com gap de 16px e quebra de linha (flex-wrap: wrap); cada .card com padding de 20px, fundo #e7f1ff e cantos de 10px.",
  "points": 40,
  "apostilaSlug": "css-37",
  "hints": [
   "Quem vira flex é o contêiner: .cards { display: flex; }.",
   "Espaço entre itens: gap: 16px (não use margin nos cartões).",
   "Para quebrar em tela estreita: flex-wrap: wrap."
  ],
  "solutionNote": "Flexbox organiza itens em uma direção; gap cuida do espaçamento e flex-wrap permite a quebra em telas estreitas.",
  "starterCode": "<style>\n  .cards {\n    /* contêiner flexível com espaço e quebra */\n  }\n  .card { padding: 20px; background: #e7f1ff; border-radius: 10px; }\n</style>\n<div class=\"cards\">\n  <div class=\"card\">HTML</div><div class=\"card\">CSS</div><div class=\"card\">JavaScript</div>\n</div>",
  "solution": "<style>\n  .cards {\n    display: flex;\n    gap: 16px;\n    flex-wrap: wrap;\n  }\n  .card { padding: 20px; background: #e7f1ff; border-radius: 10px; }\n</style>\n<div class=\"cards\">\n  <div class=\"card\">HTML</div><div class=\"card\">CSS</div><div class=\"card\">JavaScript</div>\n</div>",
  "tests": [
   {
    "label": "O contêiner usa display: flex",
    "check": {
     "kind": "style",
     "selector": ".cards",
     "property": "display",
     "equals": "flex"
    }
   },
   {
    "label": "Espaçamento de 16px entre os cartões (gap)",
    "check": {
     "kind": "style",
     "selector": ".cards",
     "property": "gap",
     "equals": "16px"
    }
   },
   {
    "label": "Quebra de linha ativada (flex-wrap: wrap)",
    "check": {
     "kind": "style",
     "selector": ".cards",
     "property": "flexWrap",
     "equals": "wrap"
    }
   },
   {
    "label": "Os cartões têm fundo #e7f1ff",
    "check": {
     "kind": "style",
     "selector": ".card",
     "property": "backgroundColor",
     "equals": "rgb(231, 241, 255)"
    }
   }
  ]
 },
 {
  "id": "css-flex-alinhamento",
  "technology": "CSS",
  "type": "code",
  "level": "Intermediário",
  "title": "Flexbox: alinhar nas duas direções",
  "description": "Cabeçalhos vivem de Flexbox: logo de um lado, menu do outro, tudo alinhado ao centro verticalmente.",
  "goal": "Faça o .topo virar flex com justify-content: space-between, align-items: center, gap de 16px e padding de 16px 24px.",
  "points": 40,
  "apostilaSlug": "css-39",
  "hints": [
   "justify-content distribui no eixo principal (horizontal, por padrão).",
   "space-between empurra o primeiro e o último item para as pontas.",
   "align-items: center alinha no eixo cruzado (vertical)."
  ],
  "solutionNote": "justify-content = eixo principal; align-items = eixo cruzado. space-between é o clássico logo × menu.",
  "starterCode": "<style>\n  .topo {\n    background: #0f172a;\n    color: white;\n    /* flex com distribuição e alinhamento */\n  }\n</style>\n<header class=\"topo\">\n  <strong>JL Code</strong>\n  <nav>Início · Cursos · Planos</nav>\n</header>",
  "solution": "<style>\n  .topo {\n    background: #0f172a;\n    color: white;\n    display: flex;\n    justify-content: space-between;\n    align-items: center;\n    gap: 16px;\n    padding: 16px 24px;\n  }\n</style>\n<header class=\"topo\">\n  <strong>JL Code</strong>\n  <nav>Início · Cursos · Planos</nav>\n</header>",
  "tests": [
   {
    "label": "O cabeçalho usa display: flex",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "display",
     "equals": "flex"
    }
   },
   {
    "label": "Itens distribuídos com space-between",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "justifyContent",
     "equals": "space-between"
    }
   },
   {
    "label": "Itens centralizados na vertical",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "alignItems",
     "equals": "center"
    }
   },
   {
    "label": "O cabeçalho tem padding vertical de 16px",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "paddingTop",
     "equals": "16px"
    }
   }
  ]
 },
 {
  "id": "css-quiz-flex-eixo",
  "technology": "CSS",
  "type": "quiz",
  "level": "Intermediário",
  "title": "Eixos do Flexbox",
  "description": "Flexbox tem dois eixos, e confundir os dois é o erro número um de quem está começando.",
  "goal": "Em um contêiner flex com flex-direction: row, o que justify-content controla?",
  "points": 10,
  "apostilaSlug": "css-38",
  "hints": [
   "row significa itens em linha, da esquerda para a direita.",
   "justify-content atua no eixo principal.",
   "Com row, o eixo principal é o horizontal."
  ],
  "solutionNote": "justify-content = eixo principal; align-items = eixo cruzado. Trocar a direção troca os eixos.",
  "options": [
   "O alinhamento vertical dos itens",
   "A distribuição dos itens no eixo horizontal (principal)",
   "O tamanho da fonte dos itens",
   "A ordem dos itens no HTML"
  ],
  "answer": 1,
  "explanation": "Com flex-direction: row, o eixo principal é horizontal, e justify-content distribui os itens nele. O alinhamento vertical fica com align-items."
 },
 {
  "id": "css-fill-flex",
  "technology": "CSS",
  "type": "fill",
  "level": "Intermediário",
  "title": "Complete o Flexbox",
  "description": "Complete as propriedades que centralizam um aviso no meio de uma caixa flexível.",
  "goal": "Preencha as lacunas para centralizar o conteúdo na horizontal e na vertical, com gap de 12px.",
  "points": 20,
  "apostilaSlug": "css-39",
  "hints": [
   "Eixo principal se controla com justify-content.",
   "Eixo cruzado se controla com align-items.",
   "O valor que centraliza nos dois é center."
  ],
  "solutionNote": "justify-content: center + align-items: center = centralização total, o truque mais usado do Flexbox.",
  "template": "<style>\n  .caixa {\n    display: flex;\n    {{1}}: center;\n    {{2}}: center;\n    {{3}}: 12px;\n    min-height: 160px;\n    background: #f4f8ff;\n  }\n</style>\n<div class=\"caixa\"><strong>Centralizado!</strong></div>",
  "blanks": [
   {
    "answer": "justify-content",
    "alternatives": []
   },
   {
    "answer": "align-items",
    "alternatives": []
   },
   {
    "answer": "gap",
    "alternatives": []
   }
  ]
 },
 {
  "id": "css-flex-itens",
  "technology": "CSS",
  "type": "code",
  "level": "Intermediário",
  "title": "Itens flexíveis que crescem",
  "description": "Com flex nos itens, você decide quem ocupa o espaço que sobra — perfeito para barras de ferramentas e cartões iguais.",
  "goal": "Faça .barra virar flex com gap de 12px; cada .item deve crescer igualmente (flex: 1) e o .item.destaque deve crescer o dobro (flex: 2).",
  "points": 40,
  "apostilaSlug": "css-40",
  "hints": [
   "flex: 1 é atalho para crescer e dividir o espaço igualmente.",
   "O destaque precisa de uma regra mais específica: .item.destaque.",
   "Não esqueça o display: flex e o gap no contêiner."
  ],
  "solutionNote": "flex: 1 distribui o espaço livre em partes iguais; flex: 2 recebe o dobro da fatia.",
  "starterCode": "<style>\n  .barra {\n    /* contêiner flexível */\n  }\n  .item {\n    background: #e7f1ff;\n    padding: 16px;\n    text-align: center;\n    /* cresça para dividir o espaço */\n  }\n  /* o destaque cresce o dobro */\n</style>\n<div class=\"barra\">\n  <div class=\"item\">HTML</div>\n  <div class=\"item destaque\">CSS</div>\n  <div class=\"item\">JavaScript</div>\n</div>",
  "solution": "<style>\n  .barra {\n    display: flex;\n    gap: 12px;\n  }\n  .item {\n    background: #e7f1ff;\n    padding: 16px;\n    text-align: center;\n    flex: 1;\n  }\n  .item.destaque {\n    flex: 2;\n    background: #bfdbfe;\n  }\n</style>\n<div class=\"barra\">\n  <div class=\"item\">HTML</div>\n  <div class=\"item destaque\">CSS</div>\n  <div class=\"item\">JavaScript</div>\n</div>",
  "tests": [
   {
    "label": "A barra usa display: flex",
    "check": {
     "kind": "style",
     "selector": ".barra",
     "property": "display",
     "equals": "flex"
    }
   },
   {
    "label": "Os itens crescem igualmente (flex-grow: 1)",
    "check": {
     "kind": "style",
     "selector": ".item",
     "property": "flexGrow",
     "equals": "1"
    }
   },
   {
    "label": "O destaque cresce o dobro (flex-grow: 2)",
    "check": {
     "kind": "style",
     "selector": ".item.destaque",
     "property": "flexGrow",
     "equals": "2"
    }
   },
   {
    "label": "Espaçamento de 12px entre os itens",
    "check": {
     "kind": "style",
     "selector": ".barra",
     "property": "gap",
     "equals": "12px"
    }
   }
  ]
 },
 {
  "id": "exam-css-specificity",
  "technology": "CSS",
  "type": "code",
  "level": "Intermediário",
  "title": "Cascata e especificidade",
  "description": "Entenda como classe, id e seletor de elemento disputam estilos — e vença a disputa do jeito certo, sem !important.",
  "goal": "O parágrafo tem classe .aviso e id #principal. Faça a cor final ser #b91c1c alterando a regra mais específica, sem usar !important.",
  "points": 40,
  "apostilaSlug": "css-11",
  "hints": [
   "Elemento < classe < id: o id é a regra mais específica das três.",
   "Mude a cor dentro da regra do id para #b91c1c.",
   "Nada de !important: ele quebra a cascata e vira dívida técnica."
  ],
  "solutionNote": "Especificidade: id vence classe, que vence elemento. Corrigir na regra vencedora é a solução limpa.",
  "starterCode": "<style>\n  p { color: #334155; }\n  .aviso { color: #b45309; }\n  #principal { color: #fbbf24; }\n  /* A cor final precisa ser #b91c1c, sem forçar nada */\n</style>\n<p class=\"aviso\" id=\"principal\">Qual regra está sendo aplicada?</p>",
  "solution": "<style>\n  p { color: #334155; }\n  .aviso { color: #b45309; }\n  #principal { color: #b91c1c; }\n</style>\n<p class=\"aviso\" id=\"principal\">Qual regra está sendo aplicada?</p>",
  "tests": [
   {
    "label": "A cor final do parágrafo é #b91c1c",
    "check": {
     "kind": "style",
     "selector": "#principal",
     "property": "color",
     "equals": "rgb(185, 28, 28)"
    }
   },
   {
    "label": "A regra do id foi a alterada",
    "check": {
     "kind": "code",
     "matches": "#principal\\s*\\{[^}]*color:\\s*#b91c1c",
     "flags": "i"
    }
   },
   {
    "label": "Sem uso de !important",
    "check": {
     "kind": "notCode",
     "includes": "!important"
    }
   }
  ]
 },
 {
  "id": "css-quiz-especificidade",
  "technology": "CSS",
  "type": "quiz",
  "level": "Intermediário",
  "title": "Quem vence a disputa?",
  "description": "Três regras tentam pintar o mesmo parágrafo. A especificidade decide — saiba prever o resultado.",
  "goal": "Um p tem class=\"aviso\" e id=\"principal\". As regras são p {color: gray}, .aviso {color: orange} e #principal {color: red}. Qual cor vence?",
  "points": 10,
  "apostilaSlug": "css-11",
  "hints": [
   "Compare a força: elemento, classe e id.",
   "Id é o seletor mais específico dos três.",
   "A cor do id vence, independente da ordem no arquivo."
  ],
  "solutionNote": "Id (1,0,0) > classe (0,1,0) > elemento (0,0,1). A ordem no arquivo só desempata forças iguais.",
  "options": [
   "Cinza, da regra do elemento p",
   "Laranja, da regra da classe .aviso",
   "Vermelho, da regra do id #principal",
   "A última regra escrita no arquivo, sempre"
  ],
  "answer": 2,
  "explanation": "O id tem a maior especificidade entre os três, então a cor dele vence mesmo que a regra apareça antes das outras."
 },
 {
  "id": "css-grid",
  "technology": "CSS",
  "type": "code",
  "level": "Intermediário",
  "title": "Grid: três colunas iguais",
  "description": "Grid organiza em linhas e colunas ao mesmo tempo. Comece com a grade mais pedida: três colunas iguais.",
  "goal": "Faça .grade virar grid com 3 colunas de 1fr e gap de 16px; cada .celula com padding de 20px e fundo #e0f2fe.",
  "points": 40,
  "apostilaSlug": "css-41",
  "hints": [
   "O contêiner vira grade com display: grid.",
   "Colunas: grid-template-columns: repeat(3, 1fr).",
   "1fr é uma fração do espaço livre; três frações iguais, três colunas iguais."
  ],
  "solutionNote": "repeat(3, 1fr) cria três colunas que dividem o espaço igualmente — a base de quase toda grade.",
  "starterCode": "<style>\n  .grade {\n    /* grade de 3 colunas com espaçamento */\n  }\n  .celula { padding: 20px; background: #e0f2fe; border-radius: 12px; }\n</style>\n<section class=\"grade\">\n  <div class=\"celula\">HTML</div><div class=\"celula\">CSS</div><div class=\"celula\">JavaScript</div>\n  <div class=\"celula\">Git</div><div class=\"celula\">Projeto</div><div class=\"celula\">Certificado</div>\n</section>",
  "solution": "<style>\n  .grade {\n    display: grid;\n    grid-template-columns: repeat(3, 1fr);\n    gap: 16px;\n  }\n  .celula { padding: 20px; background: #e0f2fe; border-radius: 12px; }\n</style>\n<section class=\"grade\">\n  <div class=\"celula\">HTML</div><div class=\"celula\">CSS</div><div class=\"celula\">JavaScript</div>\n  <div class=\"celula\">Git</div><div class=\"celula\">Projeto</div><div class=\"celula\">Certificado</div>\n</section>",
  "tests": [
   {
    "label": "O contêiner usa display: grid",
    "check": {
     "kind": "style",
     "selector": ".grade",
     "property": "display",
     "equals": "grid"
    }
   },
   {
    "label": "Três colunas iguais definidas",
    "check": {
     "kind": "code",
     "matches": "grid-template-columns:\\s*repeat\\(\\s*3\\s*,\\s*1fr\\s*\\)",
     "flags": "i"
    }
   },
   {
    "label": "Espaçamento de 16px na grade",
    "check": {
     "kind": "style",
     "selector": ".grade",
     "property": "gap",
     "equals": "16px"
    }
   },
   {
    "label": "As células têm padding de 20px",
    "check": {
     "kind": "style",
     "selector": ".celula",
     "property": "paddingTop",
     "equals": "20px"
    }
   }
  ]
 },
 {
  "id": "css-order-grid",
  "technology": "CSS",
  "type": "order",
  "level": "Intermediário",
  "title": "Passos para montar uma grade",
  "description": "Ordene os passos de construção de um layout em Grid, do contêiner ao ajuste fino.",
  "goal": "Coloque na ordem os passos para criar uma grade de cartões.",
  "points": 20,
  "apostilaSlug": "css-42",
  "hints": [
   "Primeiro o contêiner precisa virar grade.",
   "Depois você define quantas colunas e de que tamanho.",
   "Espaçamento e estilos dos itens vêm por último."
  ],
  "solutionNote": "Contêiner → colunas → gap → itens: a ordem natural de montar qualquer Grid.",
  "lines": [
   "display: grid no contêiner",
   "grid-template-columns com as colunas",
   "gap para o espaçamento entre células",
   "padding e fundo em cada item"
  ]
 },
 {
  "id": "css-grid-areas",
  "technology": "CSS",
  "type": "code",
  "level": "Intermediário",
  "title": "Áreas nomeadas do Grid",
  "description": "Com áreas nomeadas, o layout vira um desenho em texto: cabeçalho em cima, menu ao lado, conteúdo e rodapé.",
  "goal": "Monte .pagina como grid de 2 colunas (200px e 1fr) com áreas \"topo topo\", \"menu conteudo\" e \"rodape rodape\", gap de 12px, e atribua cada área ao seu elemento.",
  "points": 40,
  "apostilaSlug": "css-43",
  "hints": [
   "Desenhe o mapa em grid-template-areas, uma linha entre aspas por vez.",
   "Repetir o nome (topo topo) faz a área ocupar as duas colunas.",
   "Cada elemento se encaixa com grid-area: nome-da-area."
  ],
  "solutionNote": "Áreas nomeadas tornam layouts complexos legíveis: o mapa em texto mostra exatamente onde cada bloco fica.",
  "starterCode": "<style>\n  .pagina {\n    display: grid;\n    /* colunas, áreas e espaçamento */\n  }\n  /* encaixe topo, menu, conteudo e rodape nas áreas */\n  .bloco { background: #e7f1ff; padding: 16px; border-radius: 8px; }\n</style>\n<div class=\"pagina\">\n  <header class=\"bloco topo\">Topo</header>\n  <nav class=\"bloco menu\">Menu</nav>\n  <main class=\"bloco conteudo\">Conteúdo</main>\n  <footer class=\"bloco rodape\">Rodapé</footer>\n</div>",
  "solution": "<style>\n  .pagina {\n    display: grid;\n    grid-template-columns: 200px 1fr;\n    grid-template-areas:\n      \"topo topo\"\n      \"menu conteudo\"\n      \"rodape rodape\";\n    gap: 12px;\n  }\n  .topo { grid-area: topo; }\n  .menu { grid-area: menu; }\n  .conteudo { grid-area: conteudo; }\n  .rodape { grid-area: rodape; }\n  .bloco { background: #e7f1ff; padding: 16px; border-radius: 8px; }\n</style>\n<div class=\"pagina\">\n  <header class=\"bloco topo\">Topo</header>\n  <nav class=\"bloco menu\">Menu</nav>\n  <main class=\"bloco conteudo\">Conteúdo</main>\n  <footer class=\"bloco rodape\">Rodapé</footer>\n</div>",
  "tests": [
   {
    "label": "A página usa display: grid",
    "check": {
     "kind": "style",
     "selector": ".pagina",
     "property": "display",
     "equals": "grid"
    }
   },
   {
    "label": "O mapa de áreas foi desenhado",
    "check": {
     "kind": "code",
     "matches": "grid-template-areas:[^;]*\"topo topo\"[^;]*\"menu conteudo\"",
     "flags": "i"
    }
   },
   {
    "label": "Colunas de 200px e 1fr",
    "check": {
     "kind": "code",
     "matches": "grid-template-columns:\\s*200px\\s+1fr",
     "flags": "i"
    }
   },
   {
    "label": "Cada bloco foi encaixado na sua área",
    "check": {
     "kind": "code",
     "matches": "\\.conteudo\\s*\\{[^}]*grid-area:\\s*conteudo",
     "flags": "i"
    }
   },
   {
    "label": "Espaçamento de 12px na grade",
    "check": {
     "kind": "style",
     "selector": ".pagina",
     "property": "gap",
     "equals": "12px"
    }
   }
  ]
 },
 {
  "id": "css-fill-grid",
  "technology": "CSS",
  "type": "fill",
  "level": "Intermediário",
  "title": "Complete a grade",
  "description": "Complete as lacunas da grade de produtos: colunas que se repetem e o espaçamento.",
  "goal": "Preencha para criar 4 colunas iguais com gap de 20px.",
  "points": 20,
  "apostilaSlug": "css-42",
  "hints": [
   "A função que repete colunas se chama repeat.",
   "Fração do espaço livre se escreve 1fr.",
   "Espaçamento entre células é gap."
  ],
  "solutionNote": "repeat(4, 1fr) + gap: a receita da grade uniforme.",
  "template": "<style>\n  .produtos {\n    display: grid;\n    grid-template-columns: {{1}}(4, {{2}});\n    {{3}}: 20px;\n  }\n</style>\n<section class=\"produtos\"><div>Item</div><div>Item</div><div>Item</div><div>Item</div></section>",
  "blanks": [
   {
    "answer": "repeat",
    "alternatives": []
   },
   {
    "answer": "1fr",
    "alternatives": []
   },
   {
    "answer": "gap",
    "alternatives": []
   }
  ]
 },
 {
  "id": "css-sticky-header",
  "technology": "CSS",
  "type": "code",
  "level": "Intermediário",
  "title": "Cabeçalho pegajoso (sticky)",
  "description": "Menus que grudam no topo ao rolar usam position: sticky — simples, sem JavaScript e sem tirar o elemento do fluxo.",
  "goal": "Faça o .topo grudar no topo da tela (position: sticky, top: 0), acima do conteúdo (z-index: 10), com fundo #0f172a, texto branco e padding de 16px.",
  "points": 40,
  "apostilaSlug": "css-34",
  "hints": [
   "position: sticky só gruda quando você diz onde: top: 0.",
   "z-index alto mantém o cabeçalho acima do conteúdo que rola.",
   "Fundo sólido é essencial, senão o texto de baixo aparece através dele."
  ],
  "solutionNote": "sticky alterna entre relativo e fixo: rola junto até encostar no top definido, depois gruda.",
  "starterCode": "<style>\n  .topo {\n    /* grude no topo, acima do conteúdo */\n  }\n  .texto { padding: 16px; line-height: 1.6; }\n</style>\n<header class=\"topo\"><strong>JL Code</strong></header>\n<p class=\"texto\">Role a página e veja o cabeçalho grudar no topo. Este parágrafo existe para dar altura à página e você perceber o efeito do posicionamento pegajoso enquanto o conteúdo passa por baixo do menu.</p>",
  "solution": "<style>\n  .topo {\n    position: sticky;\n    top: 0;\n    z-index: 10;\n    background: #0f172a;\n    color: white;\n    padding: 16px;\n  }\n  .texto { padding: 16px; line-height: 1.6; }\n</style>\n<header class=\"topo\"><strong>JL Code</strong></header>\n<p class=\"texto\">Role a página e veja o cabeçalho grudar no topo. Este parágrafo existe para dar altura à página e você perceber o efeito do posicionamento pegajoso enquanto o conteúdo passa por baixo do menu.</p>",
  "tests": [
   {
    "label": "O cabeçalho usa position: sticky",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "position",
     "equals": "sticky"
    }
   },
   {
    "label": "Ele gruda no topo (top: 0)",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "top",
     "equals": "0px"
    }
   },
   {
    "label": "Ele fica acima do conteúdo (z-index: 10)",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "zIndex",
     "equals": "10"
    }
   },
   {
    "label": "O fundo é sólido #0f172a",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "backgroundColor",
     "equals": "rgb(15, 23, 42)"
    }
   }
  ]
 },
 {
  "id": "css-quiz-position",
  "technology": "CSS",
  "type": "quiz",
  "level": "Intermediário",
  "title": "Absolute se posiciona em relação a quê?",
  "description": "Um selo absoluto dentro de um cartão só fica no canto certo se o cartão for a referência. Entenda a regra.",
  "goal": "Um elemento com position: absolute se posiciona em relação a quê?",
  "points": 10,
  "apostilaSlug": "css-33",
  "hints": [
   "Não é sempre a página inteira.",
   "Ele procura um ancestral posicionado.",
   "O ancestral mais próximo com position diferente de static é a referência."
  ],
  "solutionNote": "Absolute usa como referência o ancestral posicionado mais próximo; sem nenhum, usa a página. Por isso o pai costuma receber position: relative.",
  "options": [
   "Sempre em relação à janela do navegador",
   "Ao ancestral posicionado mais próximo (ex.: pai com position: relative)",
   "Ao elemento anterior no HTML",
   "Ao centro da tela"
  ],
  "answer": 1,
  "explanation": "Por isso o padrão é: pai com position: relative, filho com position: absolute e top/right para o canto desejado."
 },
 {
  "id": "css-pseudo-classes",
  "technology": "CSS",
  "type": "code",
  "level": "Intermediário",
  "title": "Estados: hover e foco visível",
  "description": "Botões profissionais reagem ao mouse e ao teclado. Monte os dois estados sem esquecer quem navega com Tab.",
  "goal": "Estilize o .botao com fundo #1677ff, texto branco, padding de 12px 20px e transição suave; no hover, fundo #0e5fcf; no foco visível, contorno de 3px sólido #fbbf24 com afastamento de 3px.",
  "points": 40,
  "apostilaSlug": "css-50",
  "hints": [
   "Estado se escreve com dois-pontos colado no seletor: .botao:hover.",
   "Quem usa teclado precisa de :focus-visible com outline bem visível.",
   "Transição suave: transition: background 0.2s."
  ],
  "solutionNote": "Hover é enfeite; foco visível é acessibilidade. Botão profissional tem os dois, com transição curta.",
  "starterCode": "<style>\n  .botao {\n    border: 0;\n    border-radius: 8px;\n    cursor: pointer;\n    /* fundo, texto, padding e transição */\n  }\n  /* estado ao passar o mouse */\n  /* estado de foco pelo teclado */\n</style>\n<button class=\"botao\">Começar agora</button>",
  "solution": "<style>\n  .botao {\n    border: 0;\n    border-radius: 8px;\n    cursor: pointer;\n    background: #1677ff;\n    color: white;\n    padding: 12px 20px;\n    transition: background 0.2s;\n  }\n  .botao:hover { background: #0e5fcf; }\n  .botao:focus-visible {\n    outline: 3px solid #fbbf24;\n    outline-offset: 3px;\n  }\n</style>\n<button class=\"botao\">Começar agora</button>",
  "tests": [
   {
    "label": "O botão tem fundo #1677ff",
    "check": {
     "kind": "style",
     "selector": ".botao",
     "property": "backgroundColor",
     "equals": "rgb(22, 119, 255)"
    }
   },
   {
    "label": "O botão tem padding vertical de 12px",
    "check": {
     "kind": "style",
     "selector": ".botao",
     "property": "paddingTop",
     "equals": "12px"
    }
   },
   {
    "label": "Há estado hover com fundo mais escuro",
    "check": {
     "kind": "code",
     "matches": "\\.botao:hover\\s*\\{[^}]*background:\\s*#0e5fcf",
     "flags": "i"
    }
   },
   {
    "label": "Há foco visível com contorno",
    "check": {
     "kind": "code",
     "matches": "\\.botao:focus-visible\\s*\\{[^}]*outline:\\s*3px solid",
     "flags": "i"
    }
   },
   {
    "label": "A mudança de cor é suave (transition)",
    "check": {
     "kind": "code",
     "matches": "transition:[^;]*0\\.2s",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "css-order-estados",
  "technology": "CSS",
  "type": "order",
  "level": "Intermediário",
  "title": "Ordem dos estados de link",
  "description": "A ordem das regras de estado de um link importa: a última com mesma especificidade vence.",
  "goal": "Ordene as pseudo-classes de link na sequência recomendada (a famosa regra LoVe HAte).",
  "points": 20,
  "apostilaSlug": "css-50",
  "hints": [
   "O estado normal do link vem primeiro.",
   "Visitado vem antes de hover, senão o hover não aparece em links já clicados.",
   "Ativo (durante o clique) é o último."
  ],
  "solutionNote": ":link → :visited → :hover → :active. Fora dessa ordem, estados somem por causa da cascata.",
  "lines": [
   "a:link — link normal",
   "a:visited — link já visitado",
   "a:hover — mouse por cima",
   "a:active — durante o clique"
  ]
 },
 {
  "id": "css-nth-child",
  "technology": "CSS",
  "type": "code",
  "level": "Intermediário",
  "title": "Listas zebradas com nth-child",
  "description": "Alternar a cor das linhas facilita a leitura de listas e tabelas — e o CSS faz isso sozinho com nth-child.",
  "goal": "Deixe as linhas pares da .lista com fundo #eef4ff, todos os itens com padding de 10px 14px e remova os marcadores da lista.",
  "points": 40,
  "apostilaSlug": "css-51",
  "hints": [
   "Linhas pares: .lista li:nth-child(even).",
   "Remover marcadores: list-style: none na lista.",
   "Padding igual em todos os itens mantém o ritmo."
  ],
  "solutionNote": "nth-child(even) seleciona os filhos pares; odd, os ímpares. Zebra sem tocar no HTML.",
  "starterCode": "<style>\n  .lista {\n    /* sem marcadores e sem padding padrão */\n  }\n  .lista li {\n    /* respiro de cada linha */\n  }\n  /* linhas pares com fundo suave */\n</style>\n<ul class=\"lista\">\n  <li>HTML — estrutura</li>\n  <li>CSS — estilo</li>\n  <li>JavaScript — comportamento</li>\n  <li>Projeto final</li>\n</ul>",
  "solution": "<style>\n  .lista {\n    list-style: none;\n    padding: 0;\n  }\n  .lista li { padding: 10px 14px; }\n  .lista li:nth-child(even) { background: #eef4ff; }\n</style>\n<ul class=\"lista\">\n  <li>HTML — estrutura</li>\n  <li>CSS — estilo</li>\n  <li>JavaScript — comportamento</li>\n  <li>Projeto final</li>\n</ul>",
  "tests": [
   {
    "label": "A lista não tem marcadores",
    "check": {
     "kind": "code",
     "matches": "\\.lista\\s*\\{[^}]*list-style:\\s*none",
     "flags": "i"
    }
   },
   {
    "label": "Os itens têm padding vertical de 10px",
    "check": {
     "kind": "style",
     "selector": ".lista li",
     "property": "paddingTop",
     "equals": "10px"
    }
   },
   {
    "label": "A segunda linha tem fundo #eef4ff",
    "check": {
     "kind": "style",
     "selector": ".lista li:nth-child(2)",
     "property": "backgroundColor",
     "equals": "rgb(238, 244, 255)"
    }
   },
   {
    "label": "A regra usa nth-child(even)",
    "check": {
     "kind": "code",
     "matches": "nth-child\\(\\s*even\\s*\\)",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "css-fill-pseudo",
  "technology": "CSS",
  "type": "fill",
  "level": "Intermediário",
  "title": "Complete o pseudo-elemento",
  "description": "Pseudo-elementos criam conteúdo decorativo sem poluir o HTML, como um marcador antes de cada item.",
  "goal": "Complete para mostrar um \"★ \" antes do título da oferta, na cor #f59e0b.",
  "points": 20,
  "apostilaSlug": "css-54",
  "hints": [
   "Pseudo-elemento usa dois-pontos duplos: ::before.",
   "O texto decorativo vai na propriedade content.",
   "A cor do marcador é um color comum."
  ],
  "solutionNote": "::before + content insere decoração via CSS; lembre que leitores de tela podem ignorar esse conteúdo.",
  "template": "<style>\n  .oferta::{{1}} {\n    {{2}}: \"★ \";\n    {{3}}: #f59e0b;\n  }\n</style>\n<h2 class=\"oferta\">Oferta da semana</h2>",
  "blanks": [
   {
    "answer": "before",
    "alternatives": []
   },
   {
    "answer": "content",
    "alternatives": []
   },
   {
    "answer": "color",
    "alternatives": []
   }
  ]
 },
 {
  "id": "css-quiz-overflow",
  "technology": "CSS",
  "type": "quiz",
  "level": "Intermediário",
  "title": "Quando o conteúdo transborda",
  "description": "Texto longo em caixa pequena: o CSS decide se corta, rola ou vaza. Escolha o comportamento certo.",
  "goal": "Uma caixa de altura fixa recebe texto demais. Qual declaração cria rolagem só quando necessário?",
  "points": 10,
  "apostilaSlug": "css-31",
  "hints": [
   "hidden corta o conteúdo sem avisar.",
   "scroll mostra barras sempre, mesmo sem precisar.",
   "auto mostra a rolagem apenas quando o conteúdo transborda."
  ],
  "solutionNote": "overflow: auto é o comportamento educado: barra de rolagem só quando o conteúdo não cabe.",
  "options": [
   "overflow: hidden",
   "overflow: visible",
   "overflow: auto",
   "overflow: none"
  ],
  "answer": 2,
  "explanation": "Com auto, o navegador adiciona rolagem apenas se o conteúdo transbordar. hidden cortaria o texto e visible deixaria vazar sobre o layout."
 },
 {
  "id": "css-responsive",
  "technology": "CSS",
  "type": "code",
  "level": "Avançado",
  "title": "Cartão responsivo",
  "description": "Use uma media query para adaptar um cartão ao celular, sem duplicar o HTML.",
  "goal": "O .box deve ter largura máxima de 520px, padding de 24px, margem automática nas laterais, fundo #172b4d, texto branco e cantos de 12px. Em telas de até 600px, margem de 10px e título com 24px.",
  "points": 60,
  "apostilaSlug": "css-47",
  "hints": [
   "Centralizar bloco com largura máxima: max-width + margin: 20px auto.",
   "A media query de celular: @media (max-width: 600px) { ... }.",
   "Dentro dela, ajuste .box e h1 só para telas estreitas."
  ],
  "solutionNote": "max-width com margin auto centraliza no desktop; a media query ajusta respiro e tipografia no celular.",
  "starterCode": "<style>\n  .box {\n    /* largura máxima, padding, centralização, fundo e cantos */\n  }\n  /* ajuste para telas de até 600px */\n</style>\n<section class=\"box\"><h1>Site responsivo</h1><p>Teste diminuindo a janela.</p></section>",
  "solution": "<style>\n  .box {\n    max-width: 520px;\n    padding: 24px;\n    margin: 20px auto;\n    background: #172b4d;\n    color: white;\n    border-radius: 12px;\n  }\n  @media (max-width: 600px) {\n    .box { margin: 10px; }\n    h1 { font-size: 24px; }\n  }\n</style>\n<section class=\"box\"><h1>Site responsivo</h1><p>Teste diminuindo a janela.</p></section>",
  "tests": [
   {
    "label": "O cartão tem largura máxima de 520px",
    "check": {
     "kind": "style",
     "selector": ".box",
     "property": "maxWidth",
     "equals": "520px"
    }
   },
   {
    "label": "O cartão tem padding de 24px",
    "check": {
     "kind": "style",
     "selector": ".box",
     "property": "paddingTop",
     "equals": "24px"
    }
   },
   {
    "label": "O fundo é #172b4d",
    "check": {
     "kind": "style",
     "selector": ".box",
     "property": "backgroundColor",
     "equals": "rgb(23, 43, 77)"
    }
   },
   {
    "label": "Existe media query para até 600px",
    "check": {
     "kind": "code",
     "matches": "@media\\s*\\(\\s*max-width:\\s*600px\\s*\\)",
     "flags": "i"
    }
   },
   {
    "label": "No celular o título cai para 24px",
    "check": {
     "kind": "code",
     "matches": "@media\\s*\\(\\s*max-width:\\s*600px\\s*\\)\\s*\\{[\\s\\S]*?h1\\s*\\{[^}]*font-size:\\s*24px",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "css-variaveis",
  "technology": "CSS",
  "type": "code",
  "level": "Avançado",
  "title": "Variáveis CSS (tokens)",
  "description": "Variáveis CSS guardam cores e espaçamentos em um lugar só: mudou o token, mudou o site inteiro.",
  "goal": "Declare em :root as variáveis --marca: #1769e0, --fundo: #f4f8ff e --espaco: 20px. Use-as no .painel (fundo e padding) e no título (cor).",
  "points": 60,
  "apostilaSlug": "css-60",
  "hints": [
   "Variáveis moram em :root e começam com dois hífens: --marca: #1769e0;.",
   "Para usar: color: var(--marca);.",
   "Padding também aceita variável: padding: var(--espaco);."
  ],
  "solutionNote": "Custom properties em :root são a base de temas e design systems: um token, muitos usos.",
  "starterCode": "<style>\n  :root {\n    /* declare os tokens de cor e espaçamento */\n  }\n  .painel {\n    border-radius: 12px;\n    /* fundo e padding vindos das variáveis */\n  }\n  .painel h2 {\n    /* cor vinda da variável */\n  }\n</style>\n<section class=\"painel\">\n  <h2>Painel do aluno</h2>\n  <p>Suas apostilas e exercícios em um só lugar.</p>\n</section>",
  "solution": "<style>\n  :root {\n    --marca: #1769e0;\n    --fundo: #f4f8ff;\n    --espaco: 20px;\n  }\n  .painel {\n    border-radius: 12px;\n    background: var(--fundo);\n    padding: var(--espaco);\n  }\n  .painel h2 { color: var(--marca); }\n</style>\n<section class=\"painel\">\n  <h2>Painel do aluno</h2>\n  <p>Suas apostilas e exercícios em um só lugar.</p>\n</section>",
  "tests": [
   {
    "label": "O token --marca foi declarado",
    "check": {
     "kind": "code",
     "matches": "--marca:\\s*#1769e0",
     "flags": "i"
    }
   },
   {
    "label": "O token --espaco foi declarado",
    "check": {
     "kind": "code",
     "matches": "--espaco:\\s*20px",
     "flags": "i"
    }
   },
   {
    "label": "O painel usa a variável de fundo",
    "check": {
     "kind": "code",
     "matches": "\\.painel\\s*\\{[^}]*background:\\s*var\\(--fundo\\)",
     "flags": "i"
    }
   },
   {
    "label": "O título usa a variável de cor",
    "check": {
     "kind": "code",
     "matches": "color:\\s*var\\(--marca\\)",
     "flags": "i"
    }
   },
   {
    "label": "O padding vem da variável de espaço",
    "check": {
     "kind": "code",
     "matches": "padding:\\s*var\\(--espaco\\)",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "css-quiz-media",
  "technology": "CSS",
  "type": "quiz",
  "level": "Avançado",
  "title": "Mobile-first de verdade",
  "description": "Mobile-first não é só uma frase: muda a direção das suas media queries e a qualidade do resultado.",
  "goal": "No mobile-first, como as media queries costumam ser escritas?",
  "points": 10,
  "apostilaSlug": "css-46",
  "hints": [
   "Você começa pelo layout do celular, sem media query.",
   "Depois adiciona complexidade para telas maiores.",
   "A condição que olha para telas maiores é min-width."
  ],
  "solutionNote": "Base = celular; @media (min-width: ...) adiciona o layout de telas maiores. Menos sobrescrita, CSS mais limpo.",
  "options": [
   "Com max-width, desfazendo o layout de desktop",
   "Com min-width, partindo do layout do celular e expandindo",
   "Sem media queries, só com porcentagens",
   "Com uma media query para cada modelo de celular"
  ],
  "answer": 1,
  "explanation": "Mobile-first escreve o essencial primeiro e usa min-width para acrescentar colunas e respiro conforme a tela cresce."
 },
 {
  "id": "css-imagem-responsiva",
  "technology": "CSS",
  "type": "code",
  "level": "Avançado",
  "title": "Imagem responsiva sem distorcer",
  "description": "Imagens de vitrine precisam preencher o cartão sem esticar: largura fluida, proporção fixa e object-fit.",
  "goal": "Faça a imagem do .foto ocupar 100% da largura, manter proporção 16/9 com aspect-ratio, cobrir a área com object-fit: cover e cantos de 12px; a legenda com padding de 12px.",
  "points": 60,
  "apostilaSlug": "css-49",
  "hints": [
   "Largura fluida: width: 100% e display: block para tirar o espaço fantasma.",
   "Proporção: aspect-ratio: 16 / 9.",
   "object-fit: cover preenche cortando as bordas, sem distorcer."
  ],
  "solutionNote": "aspect-ratio reserva o espaço (sem pulo de layout) e object-fit: cover recorta em vez de deformar.",
  "starterCode": "<style>\n  .foto { margin: 0; max-width: 480px; }\n  .foto img {\n    /* largura total, proporção, recorte e cantos */\n  }\n  .foto figcaption {\n    /* respiro da legenda */\n  }\n</style>\n<figure class=\"foto\">\n  <img src=\"https://picsum.photos/640/360\" alt=\"Equipe estudando programação\">\n  <figcaption>Turma do JL Code em ação.</figcaption>\n</figure>",
  "solution": "<style>\n  .foto { margin: 0; max-width: 480px; }\n  .foto img {\n    display: block;\n    width: 100%;\n    aspect-ratio: 16 / 9;\n    object-fit: cover;\n    border-radius: 12px;\n  }\n  .foto figcaption { padding: 12px; }\n</style>\n<figure class=\"foto\">\n  <img src=\"https://picsum.photos/640/360\" alt=\"Equipe estudando programação\">\n  <figcaption>Turma do JL Code em ação.</figcaption>\n</figure>",
  "tests": [
   {
    "label": "A imagem ocupa a largura toda",
    "check": {
     "kind": "style",
     "selector": ".foto img",
     "property": "width",
     "equals": "100%"
    }
   },
   {
    "label": "A imagem recorta sem distorcer (object-fit: cover)",
    "check": {
     "kind": "style",
     "selector": ".foto img",
     "property": "objectFit",
     "equals": "cover"
    }
   },
   {
    "label": "A proporção 16/9 foi definida",
    "check": {
     "kind": "code",
     "matches": "aspect-ratio:\\s*16\\s*/\\s*9",
     "flags": "i"
    }
   },
   {
    "label": "Os cantos da imagem têm raio de 12px",
    "check": {
     "kind": "style",
     "selector": ".foto img",
     "property": "borderRadius",
     "equals": "12px"
    }
   },
   {
    "label": "A legenda tem padding de 12px",
    "check": {
     "kind": "style",
     "selector": ".foto figcaption",
     "property": "paddingTop",
     "equals": "12px"
    }
   }
  ]
 },
 {
  "id": "css-fill-clamp",
  "technology": "CSS",
  "type": "fill",
  "level": "Avançado",
  "title": "Complete o clamp",
  "description": "A função clamp mantém um valor entre mínimo e máximo, ideal para tipografia fluida.",
  "goal": "Complete a declaração para o título variar entre 2rem e 4rem conforme a largura da tela.",
  "points": 20,
  "apostilaSlug": "css-62",
  "hints": [
   "clamp recebe três valores: mínimo, ideal e máximo.",
   "O valor ideal usa unidade de viewport: vw.",
   "A ordem é clamp(mínimo, ideal, máximo)."
  ],
  "solutionNote": "clamp(2rem, 6vw, 4rem): cresce com a tela, mas nunca abaixo de 2rem nem acima de 4rem.",
  "template": "<style>\n  h1 {\n    font-size: {{1}}(2rem, 6{{2}}, 4rem);\n    line-height: 1.1;\n  }\n</style>\n<h1>Tipografia fluida</h1>",
  "blanks": [
   {
    "answer": "clamp",
    "alternatives": []
   },
   {
    "answer": "vw",
    "alternatives": []
   }
  ]
 },
 {
  "id": "css-transicao-transform",
  "technology": "CSS",
  "type": "code",
  "level": "Avançado",
  "title": "Transição e transformação",
  "description": "Cartões que levantam ao passar o mouse combinam transform com transition — movimento curto e suave.",
  "goal": "O .cartao deve ter padding de 24px, fundo branco, borda de 1px #dbeafe, cantos de 12px e transição de transform e box-shadow em 0.25s. No hover, sobe 6px (translateY(-6px)) e ganha sombra.",
  "points": 60,
  "apostilaSlug": "css-55",
  "hints": [
   "A transição vai no estado normal, não no hover, para animar ida e volta.",
   "Subir é translateY com valor negativo.",
   "transition: transform 0.25s, box-shadow 0.25s; anima as duas propriedades."
  ],
  "solutionNote": "Transform não causa redesenho de layout: é a propriedade certa para animações suaves e baratas.",
  "starterCode": "<style>\n  .cartao {\n    /* base do cartão e a transição */\n  }\n  /* ao passar o mouse: sobe e ganha sombra */\n</style>\n<article class=\"cartao\">\n  <h2>Plano Pro</h2>\n  <p>HTML, CSS, JavaScript e certificado.</p>\n</article>",
  "solution": "<style>\n  .cartao {\n    padding: 24px;\n    background: white;\n    border: 1px solid #dbeafe;\n    border-radius: 12px;\n    transition: transform 0.25s, box-shadow 0.25s;\n  }\n  .cartao:hover {\n    transform: translateY(-6px);\n    box-shadow: 0 16px 32px rgba(15, 23, 42, 0.16);\n  }\n</style>\n<article class=\"cartao\">\n  <h2>Plano Pro</h2>\n  <p>HTML, CSS, JavaScript e certificado.</p>\n</article>",
  "tests": [
   {
    "label": "O cartão tem padding de 24px",
    "check": {
     "kind": "style",
     "selector": ".cartao",
     "property": "paddingTop",
     "equals": "24px"
    }
   },
   {
    "label": "A transição dura 0.25s",
    "check": {
     "kind": "code",
     "matches": "transition:[^;]*transform[^;]*0\\.25s",
     "flags": "i"
    }
   },
   {
    "label": "No hover o cartão sobe 6px",
    "check": {
     "kind": "code",
     "matches": "\\.cartao:hover\\s*\\{[^}]*transform:\\s*translateY\\(-6px\\)",
     "flags": "i"
    }
   },
   {
    "label": "No hover o cartão ganha sombra",
    "check": {
     "kind": "code",
     "matches": "\\.cartao:hover\\s*\\{[^}]*box-shadow:",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "css-order-responsivo",
  "technology": "CSS",
  "type": "order",
  "level": "Avançado",
  "title": "Fluxo mobile-first",
  "description": "Ordene o fluxo de trabalho de quem constrói uma página responsiva do jeito profissional.",
  "goal": "Coloque os passos na ordem do desenvolvimento mobile-first.",
  "points": 20,
  "apostilaSlug": "css-46",
  "hints": [
   "Comece pelo menor tamanho de tela, sem media query.",
   "Depois expanda para tablet e desktop com min-width.",
   "Testar em larguras reais fecha o ciclo."
  ],
  "solutionNote": "Celular primeiro, expansão com min-width e teste em vários tamanhos: o fluxo que evita retrabalho.",
  "lines": [
   "Layout base para celular (uma coluna)",
   "Media query min-width para tablet (duas colunas)",
   "Media query min-width para desktop (grade completa)",
   "Teste em larguras reais e ajuste de respiros"
  ]
 },
 {
  "id": "css-motion",
  "technology": "CSS",
  "type": "code",
  "level": "Avançado",
  "title": "Animação responsável",
  "description": "Adicione feedback visual sem prejudicar pessoas sensíveis a movimento: animação bonita e respeito à preferência do sistema.",
  "goal": "Crie um .cartao com padding de 24px e cantos de 12px que entra com animação @keyframes subir (de opacity 0 e translateY(16px) para o estado normal) em 0.5s; em prefers-reduced-motion, desligue a animação.",
  "points": 60,
  "apostilaSlug": "css-71",
  "hints": [
   "A animação se define com @keyframes subir { from { ... } to { ... } }.",
   "Aplique com animation: subir 0.5s ease-out.",
   "Respeite o usuário: @media (prefers-reduced-motion: reduce) { .cartao { animation: none; } }."
  ],
  "solutionNote": "Animação de entrada curta + prefers-reduced-motion: movimento como enfeite, nunca como barreira.",
  "starterCode": "<style>\n  .cartao {\n    background: #e7f1ff;\n    /* padding, cantos e a animação de entrada */\n  }\n  /* defina os quadros da animação */\n  /* desligue o movimento para quem prefere assim */\n</style>\n<article class=\"cartao\">\n  <h2>Bem-vindo de volta!</h2>\n  <p>Continue de onde parou na trilha de CSS.</p>\n</article>",
  "solution": "<style>\n  .cartao {\n    background: #e7f1ff;\n    padding: 24px;\n    border-radius: 12px;\n    animation: subir 0.5s ease-out;\n  }\n  @keyframes subir {\n    from { opacity: 0; transform: translateY(16px); }\n    to { opacity: 1; transform: translateY(0); }\n  }\n  @media (prefers-reduced-motion: reduce) {\n    .cartao { animation: none; }\n  }\n</style>\n<article class=\"cartao\">\n  <h2>Bem-vindo de volta!</h2>\n  <p>Continue de onde parou na trilha de CSS.</p>\n</article>",
  "tests": [
   {
    "label": "O cartão tem padding de 24px",
    "check": {
     "kind": "style",
     "selector": ".cartao",
     "property": "paddingTop",
     "equals": "24px"
    }
   },
   {
    "label": "A animação subir foi definida com keyframes",
    "check": {
     "kind": "code",
     "matches": "@keyframes\\s+subir",
     "flags": "i"
    }
   },
   {
    "label": "A animação é aplicada ao cartão",
    "check": {
     "kind": "code",
     "matches": "animation:\\s*subir\\s+0\\.5s",
     "flags": "i"
    }
   },
   {
    "label": "Quem prefere menos movimento é respeitado",
    "check": {
     "kind": "code",
     "matches": "prefers-reduced-motion:\\s*reduce",
     "flags": "i"
    }
   },
   {
    "label": "No modo reduzido a animação é desligada",
    "check": {
     "kind": "code",
     "matches": "prefers-reduced-motion[^}]*animation:\\s*none",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "css-quiz-animacao",
  "technology": "CSS",
  "type": "quiz",
  "level": "Avançado",
  "title": "Keyframes e desempenho",
  "description": "Animar a propriedade errada deixa a página travando. Saiba quais propriedades o navegador anima de graça.",
  "goal": "Quais propriedades são as mais baratas de animar, sem forçar recálculo de layout?",
  "points": 10,
  "apostilaSlug": "css-58",
  "hints": [
   "Mudar width e height obriga o navegador a recalcular a página.",
   "Propriedades compostas na GPU são as leves.",
   "transform e opacity são as duas clássicas."
  ],
  "solutionNote": "transform e opacity são animadas pelo compositor, sem layout nem pintura: 60fps com facilidade.",
  "options": [
   "width e height",
   "margin e padding",
   "transform e opacity",
   "top e left"
  ],
  "answer": 2,
  "explanation": "Animar transform e opacity evita recálculo de layout e repintura. Para mover elementos, prefira translate a top/left."
 },
 {
  "id": "css-layout",
  "technology": "CSS",
  "type": "code",
  "level": "Avançado",
  "title": "Layout editorial",
  "description": "Monte uma página editorial combinando Grid, Flexbox e conteúdo fluido, como um blog profissional.",
  "goal": "Crie .pagina em grid de 2 colunas (1fr e 300px) com gap de 32px e largura máxima de 1100px centralizada; o .topo em flex com space-between; em telas de até 800px, uma coluna só.",
  "points": 60,
  "apostilaSlug": "css-86",
  "hints": [
   "Grade editorial: grid-template-columns: 1fr 300px (texto fluido + lateral fixa).",
   "Centralize com max-width: 1100px e margin: 0 auto.",
   "No celular, a media query troca para grid-template-columns: 1fr."
  ],
  "solutionNote": "Coluna de leitura fluida + lateral fixa no desktop, empilhado no celular: o layout editorial clássico.",
  "starterCode": "<style>\n  .topo {\n    padding: 16px 0;\n    /* logo e menu nas pontas */\n  }\n  .pagina {\n    /* grade editorial centralizada */\n  }\n  .lateral { background: #f4f8ff; padding: 20px; border-radius: 12px; }\n  /* celular: uma coluna só */\n</style>\n<header class=\"topo\"><strong>Blog JL Code</strong><nav>Artigos · Cursos</nav></header>\n<div class=\"pagina\">\n  <main>\n    <h1>Como aprender CSS de verdade</h1>\n    <p>Prática diária, projetos pequenos e revisão constante vencem maratonas de vídeo.</p>\n  </main>\n  <aside class=\"lateral\"><h2>Mais lidos</h2><p>Flexbox, Grid e responsividade.</p></aside>\n</div>",
  "solution": "<style>\n  .topo {\n    padding: 16px 0;\n    display: flex;\n    justify-content: space-between;\n    align-items: center;\n    gap: 16px;\n  }\n  .pagina {\n    display: grid;\n    grid-template-columns: 1fr 300px;\n    gap: 32px;\n    max-width: 1100px;\n    margin: 0 auto;\n  }\n  .lateral { background: #f4f8ff; padding: 20px; border-radius: 12px; }\n  @media (max-width: 800px) {\n    .pagina { grid-template-columns: 1fr; }\n  }\n</style>\n<header class=\"topo\"><strong>Blog JL Code</strong><nav>Artigos · Cursos</nav></header>\n<div class=\"pagina\">\n  <main>\n    <h1>Como aprender CSS de verdade</h1>\n    <p>Prática diária, projetos pequenos e revisão constante vencem maratonas de vídeo.</p>\n  </main>\n  <aside class=\"lateral\"><h2>Mais lidos</h2><p>Flexbox, Grid e responsividade.</p></aside>\n</div>",
  "tests": [
   {
    "label": "A página usa display: grid",
    "check": {
     "kind": "style",
     "selector": ".pagina",
     "property": "display",
     "equals": "grid"
    }
   },
   {
    "label": "Colunas de 1fr e 300px",
    "check": {
     "kind": "code",
     "matches": "grid-template-columns:\\s*1fr\\s+300px",
     "flags": "i"
    }
   },
   {
    "label": "Largura máxima de 1100px",
    "check": {
     "kind": "style",
     "selector": ".pagina",
     "property": "maxWidth",
     "equals": "1100px"
    }
   },
   {
    "label": "O topo distribui logo e menu com flex",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "justifyContent",
     "equals": "space-between"
    }
   },
   {
    "label": "No celular vira uma coluna",
    "check": {
     "kind": "code",
     "matches": "@media\\s*\\(\\s*max-width:\\s*800px\\s*\\)[^}]*grid-template-columns:\\s*1fr",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "css-component-states",
  "technology": "CSS",
  "type": "code",
  "level": "Avançado",
  "title": "Estados de componente",
  "description": "Modele estados de carregamento, vazio, erro e sucesso para um componente, mantendo a mesma hierarquia visual.",
  "goal": "Crie a base .estado com padding de 20px, cantos de 12px e borda de 1px; e as variantes .estado--erro (fundo #fef2f2, texto #991b1b), .estado--sucesso (fundo #f0fdf4, texto #166534) e .estado--vazio (texto #64748b, alinhado ao centro).",
  "points": 60,
  "apostilaSlug": "css-77",
  "hints": [
   "Base compartilhada na classe .estado; cada variante muda só o necessário.",
   "Erro e sucesso precisam de fundo e texto próprios, com contraste.",
   "O estado vazio é discreto: cinza e centralizado."
  ],
  "solutionNote": "Componente profissional prevê todos os estados, não só o feliz: carregando, vazio, erro e sucesso.",
  "starterCode": "<style>\n  .estado {\n    margin: 12px 0;\n    /* base comum dos estados */\n  }\n  /* variantes de erro, sucesso e vazio */\n</style>\n<div class=\"estado estado--erro\">Não foi possível carregar suas apostilas. Tente de novo.</div>\n<div class=\"estado estado--sucesso\">Progresso salvo com sucesso!</div>\n<div class=\"estado estado--vazio\">Nenhum exercício concluído ainda.</div>",
  "solution": "<style>\n  .estado {\n    margin: 12px 0;\n    padding: 20px;\n    border-radius: 12px;\n    border: 1px solid #e2e8f0;\n  }\n  .estado--erro { background: #fef2f2; color: #991b1b; }\n  .estado--sucesso { background: #f0fdf4; color: #166534; }\n  .estado--vazio { color: #64748b; text-align: center; }\n</style>\n<div class=\"estado estado--erro\">Não foi possível carregar suas apostilas. Tente de novo.</div>\n<div class=\"estado estado--sucesso\">Progresso salvo com sucesso!</div>\n<div class=\"estado estado--vazio\">Nenhum exercício concluído ainda.</div>",
  "tests": [
   {
    "label": "A base dos estados tem padding de 20px",
    "check": {
     "kind": "style",
     "selector": ".estado",
     "property": "paddingTop",
     "equals": "20px"
    }
   },
   {
    "label": "O erro tem fundo #fef2f2",
    "check": {
     "kind": "style",
     "selector": ".estado--erro",
     "property": "backgroundColor",
     "equals": "rgb(254, 242, 242)"
    }
   },
   {
    "label": "O sucesso tem texto #166534",
    "check": {
     "kind": "style",
     "selector": ".estado--sucesso",
     "property": "color",
     "equals": "rgb(22, 101, 52)"
    }
   },
   {
    "label": "O vazio está centralizado",
    "check": {
     "kind": "style",
     "selector": ".estado--vazio",
     "property": "textAlign",
     "equals": "center"
    }
   },
   {
    "label": "Os cantos têm raio de 12px",
    "check": {
     "kind": "style",
     "selector": ".estado",
     "property": "borderRadius",
     "equals": "12px"
    }
   }
  ]
 },
 {
  "id": "css-order-especificidade",
  "technology": "CSS",
  "type": "order",
  "level": "Avançado",
  "title": "Força dos seletores",
  "description": "Ordene os tipos de seletor do mais fraco para o mais forte na disputa da cascata.",
  "goal": "Coloque os seletores em ordem crescente de especificidade.",
  "points": 20,
  "apostilaSlug": "css-92",
  "hints": [
   "O seletor de elemento é o mais fraco.",
   "Classe e atributo têm a mesma força, acima do elemento.",
   "Id vence todos; estilo inline vence até o id."
  ],
  "solutionNote": "Elemento < classe < id < inline. Saber a escala evita apelar para !important.",
  "lines": [
   "seletor de elemento (p)",
   "seletor de classe (.aviso)",
   "seletor de id (#principal)",
   "estilo inline (style=\"...\")"
  ]
 },
 {
  "id": "css-dashboard",
  "technology": "CSS",
  "type": "code",
  "level": "Profissional",
  "title": "Dashboard responsivo",
  "description": "Construa um painel que organize métricas sem quebrar em celular, como os dashboards que você usará no trabalho.",
  "goal": "Monte o .painel em grid com áreas \"topo topo\" e \"menu metricas\" (colunas 220px e 1fr, gap de 20px, padding com clamp); as .metricas em grid auto-fit minmax(160px, 1fr) com gap de 16px; em até 720px, uma coluna com áreas empilhadas.",
  "points": 80,
  "apostilaSlug": "css-82",
  "hints": [
   "O esqueleto do painel é grid-template-areas: topo em cima, menu e métricas abaixo.",
   "Métricas fluidas: repeat(auto-fit, minmax(160px, 1fr)).",
   "Espaçamento fluido com clamp(16px, 3vw, 32px) e media query empilhando as áreas no celular."
  ],
  "solutionNote": "Dashboard profissional = áreas nomeadas para o esqueleto + auto-fit para as métricas + empilhamento no celular.",
  "starterCode": "<style>\n  :root { --marca: #1769e0; }\n  .painel {\n    /* grade com áreas, colunas e respiro fluido */\n  }\n  .topo { background: var(--marca); color: white; padding: 16px 20px; border-radius: 12px; }\n  .menu { background: #f4f8ff; padding: 16px; border-radius: 12px; }\n  .metricas {\n    /* grade fluida de cartões de métrica */\n  }\n  .metrica { background: white; border: 1px solid #dbeafe; border-radius: 12px; padding: 20px; }\n  /* celular: empilhe as áreas */\n</style>\n<main class=\"painel\">\n  <header class=\"topo\"><strong>Painel JL Code</strong></header>\n  <nav class=\"menu\">Início<br>Apostilas<br>Exercícios<br>Certificado</nav>\n  <section class=\"metricas\">\n    <article class=\"metrica\"><h2>128</h2><p>Apostilas lidas</p></article>\n    <article class=\"metrica\"><h2>64</h2><p>Exercícios feitos</p></article>\n    <article class=\"metrica\"><h2>92%</h2><p>Aproveitamento</p></article>\n    <article class=\"metrica\"><h2>12</h2><p>Dias de sequência</p></article>\n  </section>\n</main>",
  "solution": "<style>\n  :root { --marca: #1769e0; }\n  .painel {\n    display: grid;\n    grid-template-columns: 220px 1fr;\n    grid-template-areas:\n      \"topo topo\"\n      \"menu metricas\";\n    gap: 20px;\n    padding: clamp(16px, 3vw, 32px);\n  }\n  .topo { grid-area: topo; background: var(--marca); color: white; padding: 16px 20px; border-radius: 12px; }\n  .menu { grid-area: menu; background: #f4f8ff; padding: 16px; border-radius: 12px; }\n  .metricas {\n    grid-area: metricas;\n    display: grid;\n    grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));\n    gap: 16px;\n  }\n  .metrica { background: white; border: 1px solid #dbeafe; border-radius: 12px; padding: 20px; }\n  @media (max-width: 720px) {\n    .painel {\n      grid-template-columns: 1fr;\n      grid-template-areas: \"topo\" \"menu\" \"metricas\";\n    }\n  }\n</style>\n<main class=\"painel\">\n  <header class=\"topo\"><strong>Painel JL Code</strong></header>\n  <nav class=\"menu\">Início<br>Apostilas<br>Exercícios<br>Certificado</nav>\n  <section class=\"metricas\">\n    <article class=\"metrica\"><h2>128</h2><p>Apostilas lidas</p></article>\n    <article class=\"metrica\"><h2>64</h2><p>Exercícios feitos</p></article>\n    <article class=\"metrica\"><h2>92%</h2><p>Aproveitamento</p></article>\n    <article class=\"metrica\"><h2>12</h2><p>Dias de sequência</p></article>\n  </section>\n</main>",
  "tests": [
   {
    "label": "O painel usa display: grid",
    "check": {
     "kind": "style",
     "selector": ".painel",
     "property": "display",
     "equals": "grid"
    }
   },
   {
    "label": "O esqueleto usa áreas nomeadas",
    "check": {
     "kind": "code",
     "matches": "grid-template-areas:[^;]*\"topo topo\"[^;]*\"menu metricas\"",
     "flags": "i"
    }
   },
   {
    "label": "As métricas usam grade fluida auto-fit",
    "check": {
     "kind": "code",
     "matches": "repeat\\(\\s*auto-fit\\s*,\\s*minmax\\(160px,\\s*1fr\\)\\s*\\)",
     "flags": "i"
    }
   },
   {
    "label": "O respiro do painel é fluido com clamp",
    "check": {
     "kind": "code",
     "matches": "padding:\\s*clamp\\(16px,\\s*3vw,\\s*32px\\)",
     "flags": "i"
    }
   },
   {
    "label": "No celular as áreas empilham",
    "check": {
     "kind": "code",
     "matches": "@media\\s*\\(\\s*max-width:\\s*720px\\s*\\)[^}]*grid-template-columns:\\s*1fr",
     "flags": "i"
    }
   },
   {
    "label": "Os cartões de métrica têm padding de 20px",
    "check": {
     "kind": "style",
     "selector": ".metrica",
     "property": "paddingTop",
     "equals": "20px"
    }
   }
  ]
 },
 {
  "id": "css-design-system",
  "technology": "CSS",
  "type": "code",
  "level": "Profissional",
  "title": "Mini design system",
  "description": "Crie tokens reutilizáveis para cores, tipografia, espaçamento e estados — a base visual de um produto inteiro.",
  "goal": "Declare em :root os tokens --marca: #1769e0, --marca-hover: #0e5fcf, --texto: #0f172a, --raio: 10px e --espaco: 16px. Aplique-os no .botao (fundo, raio e padding), no hover e no .cartao (cor do texto, raio e padding).",
  "points": 80,
  "apostilaSlug": "css-88",
  "hints": [
   "Tokens em :root: cor, cor de hover, texto, raio e espaço.",
   "Componentes consomem tokens com var(--...), nunca valores soltos.",
   "O hover do botão usa o token --marca-hover."
  ],
  "solutionNote": "Design system começa com tokens: decisões visuais nomeadas uma vez e reutilizadas em todos os componentes.",
  "starterCode": "<style>\n  :root {\n    /* declare os tokens do sistema */\n  }\n  .botao {\n    border: 0;\n    color: white;\n    cursor: pointer;\n    /* fundo, raio e padding vindos dos tokens */\n  }\n  /* hover usando o token de hover */\n  .cartao {\n    border: 1px solid #dbeafe;\n    margin-top: 16px;\n    /* texto, raio e padding vindos dos tokens */\n  }\n</style>\n<button class=\"botao\">Assinar o Pro</button>\n<article class=\"cartao\"><h2>Trilha completa</h2><p>HTML, CSS e JavaScript com certificado.</p></article>",
  "solution": "<style>\n  :root {\n    --marca: #1769e0;\n    --marca-hover: #0e5fcf;\n    --texto: #0f172a;\n    --raio: 10px;\n    --espaco: 16px;\n  }\n  .botao {\n    border: 0;\n    color: white;\n    cursor: pointer;\n    background: var(--marca);\n    border-radius: var(--raio);\n    padding: var(--espaco);\n  }\n  .botao:hover { background: var(--marca-hover); }\n  .cartao {\n    border: 1px solid #dbeafe;\n    margin-top: 16px;\n    color: var(--texto);\n    border-radius: var(--raio);\n    padding: var(--espaco);\n  }\n</style>\n<button class=\"botao\">Assinar o Pro</button>\n<article class=\"cartao\"><h2>Trilha completa</h2><p>HTML, CSS e JavaScript com certificado.</p></article>",
  "tests": [
   {
    "label": "Os tokens de cor foram declarados",
    "check": {
     "kind": "code",
     "matches": "--marca:\\s*#1769e0",
     "flags": "i"
    }
   },
   {
    "label": "Os tokens de raio e espaço foram declarados",
    "check": {
     "kind": "code",
     "matches": "--raio:\\s*10px",
     "flags": "i"
    }
   },
   {
    "label": "O botão consome o token de cor",
    "check": {
     "kind": "code",
     "matches": "\\.botao\\s*\\{[^}]*background:\\s*var\\(--marca\\)",
     "flags": "i"
    }
   },
   {
    "label": "O hover usa o token de hover",
    "check": {
     "kind": "code",
     "matches": "\\.botao:hover\\s*\\{[^}]*var\\(--marca-hover\\)",
     "flags": "i"
    }
   },
   {
    "label": "O cartão consome os tokens de texto e espaço",
    "check": {
     "kind": "code",
     "matches": "\\.cartao\\s*\\{[^}]*color:\\s*var\\(--texto\\)[^}]*padding:\\s*var\\(--espaco\\)",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "css-theme",
  "technology": "CSS",
  "type": "code",
  "level": "Profissional",
  "title": "Tema claro e escuro",
  "description": "Implemente tema consistente usando variáveis e a preferência do sistema, com contraste nos dois modos.",
  "goal": "Defina em :root --fundo: #ffffff e --texto: #0f172a; em @media (prefers-color-scheme: dark), troque para --fundo: #0f172a e --texto: #e2e8f0. O body usa as variáveis, com padding de 24px e fonte Arial.",
  "points": 80,
  "apostilaSlug": "css-61",
  "hints": [
   "O tema claro é o padrão, declarado em :root.",
   "O escuro só redefine as variáveis dentro da media query de esquema de cores.",
   "Componentes usam var(--fundo) e var(--texto) e nem percebem a troca."
  ],
  "solutionNote": "Tema bem feito troca só os tokens: nenhum componente precisa saber qual tema está ativo.",
  "starterCode": "<style>\n  :root {\n    /* tokens do tema claro */\n  }\n  /* tema escuro conforme a preferência do sistema */\n  body {\n    margin: 0;\n    font-family: Arial, sans-serif;\n    /* fundo, texto e respiro */\n  }\n  .cartao { border: 1px solid #94a3b8; border-radius: 12px; padding: 20px; }\n</style>\n<article class=\"cartao\">\n  <h1>Tema adaptável</h1>\n  <p>Alterne o tema do seu sistema e veja a página acompanhar.</p>\n</article>",
  "solution": "<style>\n  :root {\n    --fundo: #ffffff;\n    --texto: #0f172a;\n  }\n  @media (prefers-color-scheme: dark) {\n    :root {\n      --fundo: #0f172a;\n      --texto: #e2e8f0;\n    }\n  }\n  body {\n    margin: 0;\n    font-family: Arial, sans-serif;\n    background: var(--fundo);\n    color: var(--texto);\n    padding: 24px;\n  }\n  .cartao { border: 1px solid #94a3b8; border-radius: 12px; padding: 20px; }\n</style>\n<article class=\"cartao\">\n  <h1>Tema adaptável</h1>\n  <p>Alterne o tema do seu sistema e veja a página acompanhar.</p>\n</article>",
  "tests": [
   {
    "label": "Os tokens do tema claro existem",
    "check": {
     "kind": "code",
     "matches": "--fundo:\\s*#ffffff",
     "flags": "i"
    }
   },
   {
    "label": "Há tema escuro pela preferência do sistema",
    "check": {
     "kind": "code",
     "matches": "prefers-color-scheme:\\s*dark",
     "flags": "i"
    }
   },
   {
    "label": "No escuro o fundo vira #0f172a",
    "check": {
     "kind": "code",
     "matches": "prefers-color-scheme:\\s*dark[^}]*--fundo:\\s*#0f172a",
     "flags": "i"
    }
   },
   {
    "label": "O body usa as variáveis de fundo e texto",
    "check": {
     "kind": "code",
     "matches": "body\\s*\\{[^}]*background:\\s*var\\(--fundo\\)[^}]*color:\\s*var\\(--texto\\)",
     "flags": "i"
    }
   },
   {
    "label": "A página tem padding de 24px",
    "check": {
     "kind": "style",
     "selector": "body",
     "property": "paddingTop",
     "equals": "24px"
    }
   }
  ]
 },
 {
  "id": "css-forms",
  "technology": "CSS",
  "type": "code",
  "level": "Profissional",
  "title": "Formulário premium",
  "description": "Projete um formulário completo com estados de foco, erro e sucesso, sem depender apenas da cor.",
  "goal": "Estilize .campo como bloco com margem inferior de 16px; os inputs com largura de 100%, padding de 12px, borda de 1px #cbd5e1, cantos de 8px e box-sizing border-box; foco visível com contorno #1769e0; campo inválido com borda #dc2626; botão com fundo #1769e0 e texto branco.",
  "points": 80,
  "apostilaSlug": "css-75",
  "hints": [
   "Input profissional: width: 100% + box-sizing: border-box + padding generoso.",
   "Foco visível: input:focus-visible com outline de 3px.",
   "Erro sem depender só da cor: borda vermelha com :invalid, mantendo o rótulo visível."
  ],
  "solutionNote": "Formulário premium = campos largos e tocáveis, foco óbvio para o teclado e erro comunicado por mais de um sinal.",
  "starterCode": "<style>\n  .formulario { max-width: 420px; }\n  .campo {\n    /* rótulo acima do campo, com respiro */\n  }\n  .campo input {\n    /* largura total, padding, borda e cantos */\n  }\n  /* foco visível para quem usa teclado */\n  /* campo inválido em destaque */\n  .enviar {\n    border: 0;\n    padding: 12px 20px;\n    border-radius: 8px;\n    cursor: pointer;\n    /* cores do botão */\n  }\n</style>\n<form class=\"formulario\">\n  <label class=\"campo\">Nome\n    <input type=\"text\" name=\"nome\" required>\n  </label>\n  <label class=\"campo\">E-mail\n    <input type=\"email\" name=\"email\" required>\n  </label>\n  <button class=\"enviar\" type=\"submit\">Criar conta</button>\n</form>",
  "solution": "<style>\n  .formulario { max-width: 420px; }\n  .campo {\n    display: block;\n    margin-bottom: 16px;\n    font-weight: 600;\n  }\n  .campo input {\n    display: block;\n    width: 100%;\n    padding: 12px;\n    margin-top: 6px;\n    border: 1px solid #cbd5e1;\n    border-radius: 8px;\n    box-sizing: border-box;\n  }\n  .campo input:focus-visible {\n    outline: 3px solid #1769e0;\n    outline-offset: 2px;\n  }\n  .campo input:invalid { border-color: #dc2626; }\n  .enviar {\n    border: 0;\n    padding: 12px 20px;\n    border-radius: 8px;\n    cursor: pointer;\n    background: #1769e0;\n    color: white;\n    font-weight: 700;\n  }\n</style>\n<form class=\"formulario\">\n  <label class=\"campo\">Nome\n    <input type=\"text\" name=\"nome\" required>\n  </label>\n  <label class=\"campo\">E-mail\n    <input type=\"email\" name=\"email\" required>\n  </label>\n  <button class=\"enviar\" type=\"submit\">Criar conta</button>\n</form>",
  "tests": [
   {
    "label": "Os campos ocupam a largura toda",
    "check": {
     "kind": "style",
     "selector": ".campo input",
     "property": "width",
     "equals": "100%"
    }
   },
   {
    "label": "Os inputs têm padding de 12px",
    "check": {
     "kind": "style",
     "selector": ".campo input",
     "property": "paddingTop",
     "equals": "12px"
    }
   },
   {
    "label": "Os inputs usam border-box",
    "check": {
     "kind": "style",
     "selector": ".campo input",
     "property": "boxSizing",
     "equals": "border-box"
    }
   },
   {
    "label": "Há foco visível nos campos",
    "check": {
     "kind": "code",
     "matches": "input:focus-visible\\s*\\{[^}]*outline:\\s*3px solid #1769e0",
     "flags": "i"
    }
   },
   {
    "label": "Campo inválido ganha borda vermelha",
    "check": {
     "kind": "code",
     "matches": "input:invalid\\s*\\{[^}]*border-color:\\s*#dc2626",
     "flags": "i"
    }
   },
   {
    "label": "O botão de envio usa a cor da marca",
    "check": {
     "kind": "style",
     "selector": ".enviar",
     "property": "backgroundColor",
     "equals": "rgb(23, 105, 224)"
    }
   }
  ]
 },
 {
  "id": "css-commerce",
  "technology": "CSS",
  "type": "code",
  "level": "Profissional",
  "title": "Vitrine de produtos",
  "description": "Monte uma vitrine com cartões consistentes, imagem responsiva e botão de ação, como em uma loja de verdade.",
  "goal": "A .vitrine deve ser grid auto-fit minmax(200px, 1fr) com gap de 20px; cada .produto em flex coluna com gap de 12px, padding de 16px, borda de 1px #e2e8f0 e cantos de 12px; a imagem com aspect-ratio 4/3 e object-fit cover; o botão com fundo #1769e0 e texto branco.",
  "points": 80,
  "apostilaSlug": "css-81",
  "hints": [
   "Grade da vitrine: repeat(auto-fit, minmax(200px, 1fr)).",
   "Cartão em flex coluna alinha preço e botão mesmo com títulos de tamanhos diferentes.",
   "Imagem consistente: aspect-ratio: 4 / 3 com object-fit: cover."
  ],
  "solutionNote": "Vitrine profissional combina grade fluida, cartão em coluna flexível e imagem com proporção fixa.",
  "starterCode": "<style>\n  .vitrine {\n    /* grade fluida de produtos */\n  }\n  .produto {\n    /* cartão em coluna com borda e respiro */\n  }\n  .produto img {\n    width: 100%;\n    display: block;\n    border-radius: 8px;\n    /* proporção e recorte da imagem */\n  }\n  .produto button {\n    border: 0;\n    padding: 10px;\n    border-radius: 8px;\n    cursor: pointer;\n    /* cores do botão */\n  }\n</style>\n<section class=\"vitrine\">\n  <article class=\"produto\">\n    <img src=\"https://picsum.photos/400/300?1\" alt=\"Teclado mecânico\">\n    <h2>Teclado mecânico</h2><p>R$ 349,90</p><button>Comprar</button>\n  </article>\n  <article class=\"produto\">\n    <img src=\"https://picsum.photos/400/300?2\" alt=\"Mouse sem fio\">\n    <h2>Mouse sem fio</h2><p>R$ 149,90</p><button>Comprar</button>\n  </article>\n  <article class=\"produto\">\n    <img src=\"https://picsum.photos/400/300?3\" alt=\"Monitor ultrawide\">\n    <h2>Monitor ultrawide</h2><p>R$ 1.899,00</p><button>Comprar</button>\n  </article>\n</section>",
  "solution": "<style>\n  .vitrine {\n    display: grid;\n    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));\n    gap: 20px;\n  }\n  .produto {\n    display: flex;\n    flex-direction: column;\n    gap: 12px;\n    padding: 16px;\n    border: 1px solid #e2e8f0;\n    border-radius: 12px;\n  }\n  .produto img {\n    width: 100%;\n    display: block;\n    border-radius: 8px;\n    aspect-ratio: 4 / 3;\n    object-fit: cover;\n  }\n  .produto button {\n    border: 0;\n    padding: 10px;\n    border-radius: 8px;\n    cursor: pointer;\n    background: #1769e0;\n    color: white;\n    font-weight: 700;\n  }\n</style>\n<section class=\"vitrine\">\n  <article class=\"produto\">\n    <img src=\"https://picsum.photos/400/300?1\" alt=\"Teclado mecânico\">\n    <h2>Teclado mecânico</h2><p>R$ 349,90</p><button>Comprar</button>\n  </article>\n  <article class=\"produto\">\n    <img src=\"https://picsum.photos/400/300?2\" alt=\"Mouse sem fio\">\n    <h2>Mouse sem fio</h2><p>R$ 149,90</p><button>Comprar</button>\n  </article>\n  <article class=\"produto\">\n    <img src=\"https://picsum.photos/400/300?3\" alt=\"Monitor ultrawide\">\n    <h2>Monitor ultrawide</h2><p>R$ 1.899,00</p><button>Comprar</button>\n  </article>\n</section>",
  "tests": [
   {
    "label": "A vitrine usa grade fluida auto-fit",
    "check": {
     "kind": "code",
     "matches": "repeat\\(\\s*auto-fit\\s*,\\s*minmax\\(200px,\\s*1fr\\)\\s*\\)",
     "flags": "i"
    }
   },
   {
    "label": "Os cartões são flex em coluna",
    "check": {
     "kind": "style",
     "selector": ".produto",
     "property": "flexDirection",
     "equals": "column"
    }
   },
   {
    "label": "A imagem recorta sem distorcer",
    "check": {
     "kind": "style",
     "selector": ".produto img",
     "property": "objectFit",
     "equals": "cover"
    }
   },
   {
    "label": "A imagem tem proporção 4/3",
    "check": {
     "kind": "code",
     "matches": "aspect-ratio:\\s*4\\s*/\\s*3",
     "flags": "i"
    }
   },
   {
    "label": "O botão usa a cor da marca",
    "check": {
     "kind": "style",
     "selector": ".produto button",
     "property": "backgroundColor",
     "equals": "rgb(23, 105, 224)"
    }
   },
   {
    "label": "Espaçamento de 20px na vitrine",
    "check": {
     "kind": "style",
     "selector": ".vitrine",
     "property": "gap",
     "equals": "20px"
    }
   }
  ]
 },
 {
  "id": "css-data-table",
  "technology": "CSS",
  "type": "code",
  "level": "Profissional",
  "title": "Tabela de dados responsiva",
  "description": "Transforme uma tabela de métricas em uma experiência legível em telas pequenas, sem esmagar as colunas.",
  "goal": "Envolva a rolagem em .rolagem com overflow-x: auto; a tabela com largura de 100% e border-collapse: collapse; células com padding de 12px e alinhamento à esquerda; cabeçalho com fundo #0f172a e texto branco; linhas pares com fundo #f4f8ff.",
  "points": 80,
  "apostilaSlug": "css-78",
  "hints": [
   "Tabela larga em celular rola na horizontal dentro de um contêiner com overflow-x: auto.",
   "border-collapse: collapse une as bordas em linhas limpas.",
   "Zebra com tbody tr:nth-child(even) facilita seguir a linha com os olhos."
  ],
  "solutionNote": "O padrão profissional: contêiner rolável + cabeçalho contrastante + zebra. Nunca esprema a tabela.",
  "starterCode": "<style>\n  .rolagem {\n    /* rolagem horizontal segura */\n  }\n  table {\n    /* largura total e bordas unidas */\n  }\n  th, td {\n    border-bottom: 1px solid #e2e8f0;\n    /* respiro e alinhamento das células */\n  }\n  thead th {\n    /* cabeçalho em destaque */\n  }\n  /* linhas pares zebradas */\n</style>\n<div class=\"rolagem\">\n  <table>\n    <thead><tr><th>Aluno</th><th>Trilha</th><th>Progresso</th><th>Nota</th></tr></thead>\n    <tbody>\n      <tr><td>Ana</td><td>CSS</td><td>80%</td><td>9,2</td></tr>\n      <tr><td>Bruno</td><td>HTML</td><td>100%</td><td>9,8</td></tr>\n      <tr><td>Carla</td><td>JavaScript</td><td>45%</td><td>8,5</td></tr>\n      <tr><td>Diego</td><td>CSS</td><td>60%</td><td>8,9</td></tr>\n    </tbody>\n  </table>\n</div>",
  "solution": "<style>\n  .rolagem { overflow-x: auto; }\n  table {\n    width: 100%;\n    border-collapse: collapse;\n  }\n  th, td {\n    border-bottom: 1px solid #e2e8f0;\n    padding: 12px;\n    text-align: left;\n  }\n  thead th {\n    background: #0f172a;\n    color: white;\n  }\n  tbody tr:nth-child(even) { background: #f4f8ff; }\n</style>\n<div class=\"rolagem\">\n  <table>\n    <thead><tr><th>Aluno</th><th>Trilha</th><th>Progresso</th><th>Nota</th></tr></thead>\n    <tbody>\n      <tr><td>Ana</td><td>CSS</td><td>80%</td><td>9,2</td></tr>\n      <tr><td>Bruno</td><td>HTML</td><td>100%</td><td>9,8</td></tr>\n      <tr><td>Carla</td><td>JavaScript</td><td>45%</td><td>8,5</td></tr>\n      <tr><td>Diego</td><td>CSS</td><td>60%</td><td>8,9</td></tr>\n    </tbody>\n  </table>\n</div>",
  "tests": [
   {
    "label": "O contêiner permite rolagem horizontal",
    "check": {
     "kind": "style",
     "selector": ".rolagem",
     "property": "overflowX",
     "equals": "auto"
    }
   },
   {
    "label": "As bordas da tabela estão unidas",
    "check": {
     "kind": "code",
     "matches": "border-collapse:\\s*collapse",
     "flags": "i"
    }
   },
   {
    "label": "As células têm padding de 12px",
    "check": {
     "kind": "style",
     "selector": "td",
     "property": "paddingTop",
     "equals": "12px"
    }
   },
   {
    "label": "O cabeçalho tem fundo #0f172a",
    "check": {
     "kind": "style",
     "selector": "thead th",
     "property": "backgroundColor",
     "equals": "rgb(15, 23, 42)"
    }
   },
   {
    "label": "As linhas pares são zebradas",
    "check": {
     "kind": "style",
     "selector": "tbody tr:nth-child(2)",
     "property": "backgroundColor",
     "equals": "rgb(244, 248, 255)"
    }
   }
  ]
 },
 {
  "id": "exam-css-layout",
  "technology": "CSS",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Flexbox e Grid",
  "description": "Treine os dois sistemas de layout que aparecem na avaliação, combinados na mesma página.",
  "goal": "O .topo em flex com space-between e gap de 16px; os .cards em grid de 3 colunas iguais com gap de 16px; cada .card com padding de 20px e borda de 1px #66caff.",
  "points": 40,
  "apostilaSlug": "css-93",
  "hints": [
   "Cabeçalho é trabalho do Flexbox: display flex + space-between.",
   "Grade de cartões é trabalho do Grid: repeat(3, 1fr).",
   "Os dois usam gap de 16px para o espaçamento."
  ],
  "solutionNote": "Flexbox para uma direção (cabeçalho), Grid para duas (cartões): a dupla que a prova mais cobra.",
  "starterCode": "<style>\n  .topo {\n    /* flex com itens nas pontas */\n  }\n  .cards {\n    margin-top: 16px;\n    /* grade de 3 colunas */\n  }\n  .card {\n    /* respiro e borda dos cartões */\n  }\n</style>\n<header class=\"topo\"><strong>JL Code</strong><span>Trilha Pro</span></header>\n<section class=\"cards\"><div class=\"card\">HTML</div><div class=\"card\">CSS</div><div class=\"card\">JavaScript</div></section>",
  "solution": "<style>\n  .topo {\n    display: flex;\n    justify-content: space-between;\n    gap: 16px;\n  }\n  .cards {\n    margin-top: 16px;\n    display: grid;\n    grid-template-columns: repeat(3, 1fr);\n    gap: 16px;\n  }\n  .card {\n    padding: 20px;\n    border: 1px solid #66caff;\n    border-radius: 10px;\n  }\n</style>\n<header class=\"topo\"><strong>JL Code</strong><span>Trilha Pro</span></header>\n<section class=\"cards\"><div class=\"card\">HTML</div><div class=\"card\">CSS</div><div class=\"card\">JavaScript</div></section>",
  "tests": [
   {
    "label": "O topo usa flex com space-between",
    "check": {
     "kind": "style",
     "selector": ".topo",
     "property": "justifyContent",
     "equals": "space-between"
    }
   },
   {
    "label": "Os cartões usam display: grid",
    "check": {
     "kind": "style",
     "selector": ".cards",
     "property": "display",
     "equals": "grid"
    }
   },
   {
    "label": "Três colunas iguais na grade",
    "check": {
     "kind": "code",
     "matches": "grid-template-columns:\\s*repeat\\(\\s*3\\s*,\\s*1fr\\s*\\)",
     "flags": "i"
    }
   },
   {
    "label": "Espaçamento de 16px na grade",
    "check": {
     "kind": "style",
     "selector": ".cards",
     "property": "gap",
     "equals": "16px"
    }
   },
   {
    "label": "Os cartões têm padding de 20px",
    "check": {
     "kind": "style",
     "selector": ".card",
     "property": "paddingTop",
     "equals": "20px"
    }
   }
  ]
 },
 {
  "id": "exam-css-responsive",
  "technology": "CSS",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Responsividade profissional",
  "description": "Use media query, max-width e transição em uma interface — o combo clássico da avaliação prática.",
  "goal": "O .app com largura máxima de 900px centralizado; .cards em grid de 3 colunas com gap de 16px; .card com padding de 22px, transição de transform e hover subindo 4px; em até 600px, uma coluna e título de 1.6rem.",
  "points": 40,
  "apostilaSlug": "css-94",
  "hints": [
   "Centralize o app com max-width: 900px e margin: auto.",
   "Hover suave: transition no cartão, transform no hover.",
   "Na media query de 600px, a grade vira 1fr e o h1 cai para 1.6rem."
  ],
  "solutionNote": "max-width + grade + media query + hover com transição: quatro técnicas em um exercício só.",
  "starterCode": "<style>\n  .app {\n    /* largura máxima e centralização */\n  }\n  .cards {\n    /* grade de 3 colunas */\n  }\n  .card {\n    background: #e7f1ff;\n    border-radius: 12px;\n    /* respiro e transição */\n  }\n  /* hover que levanta o cartão */\n  /* celular: uma coluna e título menor */\n</style>\n<main class=\"app\"><h1>Interface responsiva</h1><section class=\"cards\"><div class=\"card\">1</div><div class=\"card\">2</div><div class=\"card\">3</div></section></main>",
  "solution": "<style>\n  .app {\n    max-width: 900px;\n    margin: auto;\n  }\n  .cards {\n    display: grid;\n    grid-template-columns: repeat(3, 1fr);\n    gap: 16px;\n  }\n  .card {\n    background: #e7f1ff;\n    border-radius: 12px;\n    padding: 22px;\n    transition: transform 0.2s;\n  }\n  .card:hover { transform: translateY(-4px); }\n  @media (max-width: 600px) {\n    .cards { grid-template-columns: 1fr; }\n    h1 { font-size: 1.6rem; }\n  }\n</style>\n<main class=\"app\"><h1>Interface responsiva</h1><section class=\"cards\"><div class=\"card\">1</div><div class=\"card\">2</div><div class=\"card\">3</div></section></main>",
  "tests": [
   {
    "label": "O app tem largura máxima de 900px",
    "check": {
     "kind": "style",
     "selector": ".app",
     "property": "maxWidth",
     "equals": "900px"
    }
   },
   {
    "label": "A grade tem 3 colunas",
    "check": {
     "kind": "code",
     "matches": "grid-template-columns:\\s*repeat\\(\\s*3\\s*,\\s*1fr\\s*\\)",
     "flags": "i"
    }
   },
   {
    "label": "O cartão tem transição suave",
    "check": {
     "kind": "code",
     "matches": "transition:\\s*transform\\s+0\\.2s",
     "flags": "i"
    }
   },
   {
    "label": "O hover levanta o cartão",
    "check": {
     "kind": "code",
     "matches": "\\.card:hover\\s*\\{[^}]*translateY\\(-4px\\)",
     "flags": "i"
    }
   },
   {
    "label": "No celular vira uma coluna",
    "check": {
     "kind": "code",
     "matches": "@media\\s*\\(\\s*max-width:\\s*600px\\s*\\)[^}]*grid-template-columns:\\s*1fr",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "exam-css-position",
  "technology": "CSS",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Posicionamento e camadas",
  "description": "Use position e z-index para montar um selo sobre um cartão, sem tirar o conteúdo do fluxo.",
  "goal": "O .card relativo, com largura de 300px, padding de 28px, fundo #10233d, texto branco e cantos de 16px; o .selo absoluto no canto superior direito (top e right de 12px), z-index 1, fundo #fbbf24, texto #111827 e cantos totalmente arredondados.",
  "points": 40,
  "apostilaSlug": "css-35",
  "hints": [
   "O cartão é a referência: position: relative nele.",
   "O selo sai do fluxo: position: absolute com top: 12px e right: 12px.",
   "Selo em formato de pílula: border-radius: 999px."
  ],
  "solutionNote": "Pai relativo + filho absoluto + z-index: o padrão de selos, badges e botões sobre imagens.",
  "starterCode": "<style>\n  .card {\n    /* referência do selo, tamanho e visual do cartão */\n  }\n  .selo {\n    padding: 6px 10px;\n    font-weight: 700;\n    /* posição no canto, camada e cores do selo */\n  }\n</style>\n<article class=\"card\"><span class=\"selo\">PRO</span><h1>Projeto JL Code</h1><p>Organize as camadas.</p></article>",
  "solution": "<style>\n  .card {\n    position: relative;\n    width: 300px;\n    padding: 28px;\n    background: #10233d;\n    color: white;\n    border-radius: 16px;\n  }\n  .selo {\n    padding: 6px 10px;\n    font-weight: 700;\n    position: absolute;\n    top: 12px;\n    right: 12px;\n    z-index: 1;\n    background: #fbbf24;\n    color: #111827;\n    border-radius: 999px;\n  }\n</style>\n<article class=\"card\"><span class=\"selo\">PRO</span><h1>Projeto JL Code</h1><p>Organize as camadas.</p></article>",
  "tests": [
   {
    "label": "O cartão é a referência (relative)",
    "check": {
     "kind": "style",
     "selector": ".card",
     "property": "position",
     "equals": "relative"
    }
   },
   {
    "label": "O selo está absoluto",
    "check": {
     "kind": "style",
     "selector": ".selo",
     "property": "position",
     "equals": "absolute"
    }
   },
   {
    "label": "O selo está a 12px do topo",
    "check": {
     "kind": "style",
     "selector": ".selo",
     "property": "top",
     "equals": "12px"
    }
   },
   {
    "label": "O selo está a 12px da direita",
    "check": {
     "kind": "style",
     "selector": ".selo",
     "property": "right",
     "equals": "12px"
    }
   },
   {
    "label": "O selo fica acima do cartão (z-index: 1)",
    "check": {
     "kind": "style",
     "selector": ".selo",
     "property": "zIndex",
     "equals": "1"
    }
   },
   {
    "label": "O selo tem fundo #fbbf24",
    "check": {
     "kind": "style",
     "selector": ".selo",
     "property": "backgroundColor",
     "equals": "rgb(251, 191, 36)"
    }
   }
  ]
 },
 {
  "id": "exam-css-grid-auto",
  "technology": "CSS",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Grade adaptável",
  "description": "Crie cartões que se reorganizam automaticamente com CSS Grid, sem media query.",
  "goal": "A .grade em grid com colunas repeat(auto-fit, minmax(180px, 1fr)) e gap de 16px; cada .item com padding de 22px, fundo #e0f2fe e cantos de 12px.",
  "points": 40,
  "apostilaSlug": "css-45",
  "hints": [
   "auto-fit cria quantas colunas couberem.",
   "minmax(180px, 1fr) garante mínimo de 180px e crescimento igual.",
   "Juntos: repeat(auto-fit, minmax(180px, 1fr))."
  ],
  "solutionNote": "auto-fit + minmax é a grade responsiva sem media query que a prova adora cobrar.",
  "starterCode": "<style>\n  .grade {\n    /* grade que se adapta sozinha */\n  }\n  .item {\n    /* respiro, fundo e cantos */\n  }\n</style>\n<section class=\"grade\"><div class=\"item\">HTML</div><div class=\"item\">CSS</div><div class=\"item\">JavaScript</div><div class=\"item\">Projeto</div></section>",
  "solution": "<style>\n  .grade {\n    display: grid;\n    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));\n    gap: 16px;\n  }\n  .item {\n    padding: 22px;\n    background: #e0f2fe;\n    border-radius: 12px;\n  }\n</style>\n<section class=\"grade\"><div class=\"item\">HTML</div><div class=\"item\">CSS</div><div class=\"item\">JavaScript</div><div class=\"item\">Projeto</div></section>",
  "tests": [
   {
    "label": "A grade usa display: grid",
    "check": {
     "kind": "style",
     "selector": ".grade",
     "property": "display",
     "equals": "grid"
    }
   },
   {
    "label": "As colunas são adaptáveis com auto-fit e minmax",
    "check": {
     "kind": "code",
     "matches": "repeat\\(\\s*auto-fit\\s*,\\s*minmax\\(180px,\\s*1fr\\)\\s*\\)",
     "flags": "i"
    }
   },
   {
    "label": "Espaçamento de 16px na grade",
    "check": {
     "kind": "style",
     "selector": ".grade",
     "property": "gap",
     "equals": "16px"
    }
   },
   {
    "label": "Os itens têm fundo #e0f2fe",
    "check": {
     "kind": "style",
     "selector": ".item",
     "property": "backgroundColor",
     "equals": "rgb(224, 242, 254)"
    }
   }
  ]
 },
 {
  "id": "exam-css-focus",
  "technology": "CSS",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Estados de interação",
  "description": "Pratique hover e foco visível com acessibilidade, do jeito que a avaliação espera.",
  "goal": "O botão com padding de 12px 18px, sem borda, cantos de 8px, fundo #1677ff, texto branco e transição de 0.2s; no hover, sobe 2px e o fundo escurece para #0e5fcf; no foco visível, contorno de 3px #fbbf24 afastado 3px.",
  "points": 40,
  "apostilaSlug": "css-70",
  "hints": [
   "Base do botão: padding, fundo, texto branco e transition.",
   "Hover: transform: translateY(-2px) e fundo #0e5fcf.",
   "Foco de teclado: :focus-visible com outline e outline-offset."
  ],
  "solutionNote": "Hover para o mouse, focus-visible para o teclado: os dois estados que nenhum botão pode esquecer.",
  "starterCode": "<style>\n  button {\n    cursor: pointer;\n    /* base do botão com transição */\n  }\n  /* mouse por cima */\n  /* foco pelo teclado */\n</style>\n<button>Começar exercício</button>",
  "solution": "<style>\n  button {\n    cursor: pointer;\n    padding: 12px 18px;\n    border: 0;\n    border-radius: 8px;\n    background: #1677ff;\n    color: white;\n    transition: transform 0.2s, background 0.2s;\n  }\n  button:hover {\n    transform: translateY(-2px);\n    background: #0e5fcf;\n  }\n  button:focus-visible {\n    outline: 3px solid #fbbf24;\n    outline-offset: 3px;\n  }\n</style>\n<button>Começar exercício</button>",
  "tests": [
   {
    "label": "O botão tem fundo #1677ff",
    "check": {
     "kind": "style",
     "selector": "button",
     "property": "backgroundColor",
     "equals": "rgb(22, 119, 255)"
    }
   },
   {
    "label": "O botão tem padding vertical de 12px",
    "check": {
     "kind": "style",
     "selector": "button",
     "property": "paddingTop",
     "equals": "12px"
    }
   },
   {
    "label": "Há transição de 0.2s",
    "check": {
     "kind": "code",
     "matches": "transition:[^;]*0\\.2s",
     "flags": "i"
    }
   },
   {
    "label": "O hover levanta e escurece o botão",
    "check": {
     "kind": "code",
     "matches": "button:hover\\s*\\{[^}]*translateY\\(-2px\\)[^}]*#0e5fcf",
     "flags": "i"
    }
   },
   {
    "label": "O foco visível tem contorno afastado",
    "check": {
     "kind": "code",
     "matches": "button:focus-visible\\s*\\{[^}]*outline:\\s*3px solid #fbbf24[^}]*outline-offset:\\s*3px",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "exam-css-clamp",
  "technology": "CSS",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Tipografia fluida",
  "description": "Use clamp e unidades relativas para um título responsivo que dispensa media query.",
  "goal": "O título com font-size: clamp(2rem, 7vw, 5rem), altura de linha 1 e cor #38bdf8; o .conteudo com largura máxima de 72ch, centralizado e padding fluido clamp(16px, 4vw, 48px).",
  "points": 40,
  "apostilaSlug": "css-62",
  "hints": [
   "clamp(mínimo, ideal, máximo): clamp(2rem, 7vw, 5rem).",
   "Largura de leitura confortável: max-width: 72ch com margin: auto.",
   "O padding também pode ser fluido: clamp(16px, 4vw, 48px)."
  ],
  "solutionNote": "clamp + ch + margin auto: tipografia e respiro que acompanham a tela sem nenhum breakpoint.",
  "starterCode": "<style>\n  h1 {\n    /* tamanho fluido, altura de linha e cor */\n  }\n  .conteudo {\n    /* largura de leitura, centralização e respiro fluido */\n  }\n</style>\n<main class=\"conteudo\"><h1>Programação Web</h1><p>Uma interface que se adapta sem quebrar.</p></main>",
  "solution": "<style>\n  h1 {\n    font-size: clamp(2rem, 7vw, 5rem);\n    line-height: 1;\n    color: #38bdf8;\n  }\n  .conteudo {\n    max-width: 72ch;\n    margin: auto;\n    padding: clamp(16px, 4vw, 48px);\n  }\n</style>\n<main class=\"conteudo\"><h1>Programação Web</h1><p>Uma interface que se adapta sem quebrar.</p></main>",
  "tests": [
   {
    "label": "O título usa clamp para o tamanho",
    "check": {
     "kind": "code",
     "matches": "font-size:\\s*clamp\\(2rem,\\s*7vw,\\s*5rem\\)",
     "flags": "i"
    }
   },
   {
    "label": "O título está na cor #38bdf8",
    "check": {
     "kind": "style",
     "selector": "h1",
     "property": "color",
     "equals": "rgb(56, 189, 248)"
    }
   },
   {
    "label": "A largura de leitura é 72ch",
    "check": {
     "kind": "code",
     "matches": "max-width:\\s*72ch",
     "flags": "i"
    }
   },
   {
    "label": "O padding é fluido com clamp",
    "check": {
     "kind": "code",
     "matches": "padding:\\s*clamp\\(16px,\\s*4vw,\\s*48px\\)",
     "flags": "i"
    }
   }
  ]
 },
 {
  "id": "js-quiz-const-let",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Básico",
  "title": "const ou let?",
  "description": "Escolher a declaração certa evita reatribuições acidentais e deixa a intenção do código clara.",
  "goal": "Escolha a declaração ideal para um valor que nunca muda depois de criado.",
  "points": 10,
  "apostilaSlug": "javascript-04",
  "hints": [
   "Pense em qual declaração bloqueia a reatribuição.",
   "let permite trocar o valor depois.",
   "A palavra começa com c."
  ],
  "solutionNote": "const declara um vínculo que não pode ser reatribuído; let é para valores que mudam.",
  "options": [
   "let nome = \"Ana\";",
   "const nome = \"Ana\";",
   "var nome = \"Ana\";",
   "nome := \"Ana\";"
  ],
  "answer": 1,
  "explanation": "const impede reatribuir a variável, ideal para valores fixos como nome, preço base ou elementos do DOM."
 },
 {
  "id": "js-saudacao",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Básico",
  "title": "Função de saudação",
  "description": "Sua primeira função: receber um nome e devolver uma mensagem pronta.",
  "goal": "Declare a função global function saudacao(nome) que devolve \"Olá, <nome>!\". Se o nome estiver vazio, devolva \"Olá, visitante!\".",
  "points": 20,
  "apostilaSlug": "javascript-19",
  "hints": [
   "Use return para devolver o texto, não console.log.",
   "Monte o texto com concatenação: \"Olá, \" + nome + \"!\".",
   "Trate o nome vazio com if (!nome) antes de montar a mensagem."
  ],
  "solutionNote": "A função valida o nome vazio e concatena a saudação com return.",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction saudacao(nome) {\n  // TODO: devolva a saudação\n  return \"\";\n}\ndocument.querySelector(\"#saida\").textContent = saudacao(\"Ana\");\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction saudacao(nome) {\n  if (!nome) return \"Olá, visitante!\";\n  return \"Olá, \" + nome + \"!\";\n}\ndocument.querySelector(\"#saida\").textContent = saudacao(\"Ana\");\n</script>",
  "tests": [
   {
    "label": "saudacao(\"Ana\") devolve \"Olá, Ana!\"",
    "check": {
     "kind": "fn",
     "name": "saudacao",
     "args": [
      "Ana"
     ],
     "expected": "Olá, Ana!"
    }
   },
   {
    "label": "saudacao(\"JL Code\") devolve \"Olá, JL Code!\"",
    "check": {
     "kind": "fn",
     "name": "saudacao",
     "args": [
      "JL Code"
     ],
     "expected": "Olá, JL Code!"
    }
   },
   {
    "label": "saudacao(\"\") devolve \"Olá, visitante!\"",
    "check": {
     "kind": "fn",
     "name": "saudacao",
     "args": [
      ""
     ],
     "expected": "Olá, visitante!"
    }
   },
   {
    "label": "A página mostra a saudação de exemplo",
    "check": {
     "kind": "text",
     "selector": "#saida",
     "includes": "Olá, Ana!"
    }
   }
  ]
 },
 {
  "id": "js-fill-template",
  "technology": "JAVASCRIPT",
  "type": "fill",
  "level": "Básico",
  "title": "Completando a frase",
  "description": "Template strings deixam o texto legível ao misturar variáveis em uma frase.",
  "goal": "Complete as lacunas para montar a frase com o nome e a idade usando uma template string.",
  "points": 20,
  "apostilaSlug": "javascript-06",
  "hints": [
   "Template strings usam crase (`) em vez de aspas.",
   "Para encaixar uma variável, use ${variavel}.",
   "A primeira lacuna é o nome; a segunda, a idade."
  ],
  "solutionNote": "A frase usa crases e ${} para interpolar nome e idade.",
  "template": "const nome = \"Ana\";\nconst idade = 20;\nconst frase = `Olá, eu sou {{1}} e tenho {{2}} anos.`;",
  "blanks": [
   {
    "answer": "${nome}",
    "alternatives": [
     "${ nome }"
    ]
   },
   {
    "answer": "${idade}",
    "alternatives": [
     "${ idade }"
    ]
   }
  ]
 },
 {
  "id": "js-par-impar",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Básico",
  "title": "Par ou ímpar",
  "description": "O operador de resto (%) revela se um número é divisível por 2.",
  "goal": "Declare a função global function parOuImpar(numero) que devolve \"par\" para números pares e \"ímpar\" para ímpares (incluindo negativos e zero).",
  "points": 20,
  "apostilaSlug": "javascript-07",
  "hints": [
   "numero % 2 devolve o resto da divisão por 2.",
   "Se o resto for 0, o número é par.",
   "Use if/else ou o operador ternário com return."
  ],
  "solutionNote": "numero % 2 === 0 decide entre \"par\" e \"ímpar\".",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction parOuImpar(numero) {\n  // TODO: use o operador %\n  return \"\";\n}\ndocument.querySelector(\"#saida\").textContent = parOuImpar(7);\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction parOuImpar(numero) {\n  return numero % 2 === 0 ? \"par\" : \"ímpar\";\n}\ndocument.querySelector(\"#saida\").textContent = parOuImpar(7);\n</script>",
  "tests": [
   {
    "label": "parOuImpar(4) devolve \"par\"",
    "check": {
     "kind": "fn",
     "name": "parOuImpar",
     "args": [
      4
     ],
     "expected": "par"
    }
   },
   {
    "label": "parOuImpar(7) devolve \"ímpar\"",
    "check": {
     "kind": "fn",
     "name": "parOuImpar",
     "args": [
      7
     ],
     "expected": "ímpar"
    }
   },
   {
    "label": "parOuImpar(0) devolve \"par\"",
    "check": {
     "kind": "fn",
     "name": "parOuImpar",
     "args": [
      0
     ],
     "expected": "par"
    }
   },
   {
    "label": "parOuImpar(-3) devolve \"ímpar\"",
    "check": {
     "kind": "fn",
     "name": "parOuImpar",
     "args": [
      -3
     ],
     "expected": "ímpar"
    }
   }
  ]
 },
 {
  "id": "js-quiz-igualdade",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Básico",
  "title": "Igualdade estrita",
  "description": "Comparar sem conversão de tipo evita surpresas como \"5\" == 5 ser verdadeiro.",
  "goal": "Escolha o operador que compara valor e tipo ao mesmo tempo.",
  "points": 10,
  "apostilaSlug": "javascript-08",
  "hints": [
   "Um sinal de igual atribui; dois comparam convertendo tipos.",
   "O operador estrito tem três sinais.",
   "Ele é o recomendado no dia a dia."
  ],
  "solutionNote": "=== compara valor e tipo sem coerção.",
  "options": [
   "=",
   "==",
   "===",
   "!== apenas para textos"
  ],
  "answer": 2,
  "explanation": "=== é a igualdade estrita: \"5\" === 5 é false, porque os tipos são diferentes. Prefira sempre === e !==."
 },
 {
  "id": "js-maior-numero",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Básico",
  "title": "O maior de dois números",
  "description": "Comparações com if/else decidem qual valor devolver.",
  "goal": "Declare a função global function maior(a, b) que devolve o maior dos dois números (se forem iguais, devolva esse valor).",
  "points": 20,
  "apostilaSlug": "javascript-12",
  "hints": [
   "Compare com if (a >= b).",
   "Devolva a ou b com return em cada caminho.",
   "Math.max(a, b) também resolve em uma linha."
  ],
  "solutionNote": "A função compara a e b e devolve o maior.",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction maior(a, b) {\n  // TODO: compare a e b\n  return 0;\n}\ndocument.querySelector(\"#saida\").textContent = maior(3, 9);\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction maior(a, b) {\n  return a >= b ? a : b;\n}\ndocument.querySelector(\"#saida\").textContent = maior(3, 9);\n</script>",
  "tests": [
   {
    "label": "maior(3, 9) devolve 9",
    "check": {
     "kind": "fn",
     "name": "maior",
     "args": [
      3,
      9
     ],
     "expected": 9
    }
   },
   {
    "label": "maior(10, 2) devolve 10",
    "check": {
     "kind": "fn",
     "name": "maior",
     "args": [
      10,
      2
     ],
     "expected": 10
    }
   },
   {
    "label": "maior(5, 5) devolve 5",
    "check": {
     "kind": "fn",
     "name": "maior",
     "args": [
      5,
      5
     ],
     "expected": 5
    }
   },
   {
    "label": "maior(-1, -8) devolve -1",
    "check": {
     "kind": "fn",
     "name": "maior",
     "args": [
      -1,
      -8
     ],
     "expected": -1
    }
   }
  ]
 },
 {
  "id": "js-fill-condicional",
  "technology": "JAVASCRIPT",
  "type": "fill",
  "level": "Básico",
  "title": "Aprovado ou em revisão",
  "description": "O if/else transforma uma nota em uma decisão.",
  "goal": "Complete as lacunas: se a nota for maior ou igual a 7, o resultado é \"Aprovado\"; senão, \"Revise os estudos\".",
  "points": 20,
  "apostilaSlug": "javascript-11",
  "hints": [
   "A comparação de \"maior ou igual\" é >=.",
   "A palavra que abre o caminho contrário é else.",
   "Não esqueça de fechar as chaves dos dois blocos."
  ],
  "solutionNote": "if (nota >= 7) aprova; o else cobre os demais casos.",
  "template": "const nota = 8;\nlet resultado;\nif (nota {{1}} 7) {\n  resultado = \"Aprovado\";\n} {{2}} {\n  resultado = \"Revise os estudos\";\n}",
  "blanks": [
   {
    "answer": ">=",
    "alternatives": []
   },
   {
    "answer": "else",
    "alternatives": []
   }
  ]
 },
 {
  "id": "js-order-aprovacao",
  "technology": "JAVASCRIPT",
  "type": "order",
  "level": "Básico",
  "title": "Ordenando a decisão",
  "description": "A ordem das linhas define o fluxo: declarar, decidir, mostrar.",
  "goal": "Coloque as linhas na ordem certa para mostrar \"Aprovado\" quando a nota for 8.",
  "points": 20,
  "apostilaSlug": "javascript-11",
  "hints": [
   "Primeiro declare a nota.",
   "Depois vem a condição com if.",
   "O textContent só funciona depois que resultado existe."
  ],
  "solutionNote": "Declara a nota, decide com if/else e só então exibe o resultado.",
  "lines": [
   "const nota = 8;",
   "let resultado;",
   "if (nota >= 7) { resultado = \"Aprovado\"; }",
   "else { resultado = \"Revise os estudos\"; }",
   "document.querySelector(\"#saida\").textContent = resultado;"
  ]
 },
 {
  "id": "js-media-notas",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Básico",
  "title": "Média de notas da turma",
  "description": "Funções que recebem dados e devolvem um resultado são o coração do JavaScript.",
  "goal": "Declare a função global function media(notas) que devolve a média das notas. Se a lista estiver vazia, devolva 0.",
  "points": 20,
  "apostilaSlug": "javascript-21",
  "hints": [
   "Some tudo com um laço ou com reduce: notas.reduce((s, n) => s + n, 0).",
   "Média é soma dividida pela quantidade: soma / notas.length.",
   "Trate o caso vazio antes: if (notas.length === 0) return 0;"
  ],
  "solutionNote": "A função soma com reduce, divide pela quantidade e trata a lista vazia.",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction media(notas) {\n  // TODO: calcule a média\n  return 0;\n}\ndocument.querySelector(\"#saida\").textContent = \"Média: \" + media([8, 6, 10]);\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction media(notas) {\n  if (notas.length === 0) return 0;\n  const soma = notas.reduce((total, nota) => total + nota, 0);\n  return soma / notas.length;\n}\ndocument.querySelector(\"#saida\").textContent = \"Média: \" + media([8, 6, 10]);\n</script>",
  "tests": [
   {
    "label": "media([8, 6, 10]) devolve 8",
    "check": {
     "kind": "fn",
     "name": "media",
     "args": [
      [
       8,
       6,
       10
      ]
     ],
     "expected": 8
    }
   },
   {
    "label": "media([5, 5]) devolve 5",
    "check": {
     "kind": "fn",
     "name": "media",
     "args": [
      [
       5,
       5
      ]
     ],
     "expected": 5
    }
   },
   {
    "label": "media([10]) devolve 10",
    "check": {
     "kind": "fn",
     "name": "media",
     "args": [
      [
       10
      ]
     ],
     "expected": 10
    }
   },
   {
    "label": "media([]) devolve 0 (lista vazia)",
    "check": {
     "kind": "fn",
     "name": "media",
     "args": [
      []
     ],
     "expected": 0
    }
   },
   {
    "label": "media([7, 8]) devolve 7.5",
    "check": {
     "kind": "fn",
     "name": "media",
     "args": [
      [
       7,
       8
      ]
     ],
     "expected": 7.5
    }
   }
  ]
 },
 {
  "id": "js-quiz-tipos",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Básico",
  "title": "Tipos primitivos",
  "description": "Saber o tipo de cada valor evita erros de cálculo e de comparação.",
  "goal": "Qual é o resultado de typeof \"42\"?",
  "points": 10,
  "apostilaSlug": "javascript-05",
  "hints": [
   "Aspas indicam texto, mesmo com dígitos dentro.",
   "typeof devolve o nome do tipo como texto.",
   "Não confunda com o tipo number."
  ],
  "solutionNote": "typeof \"42\" é \"string\", pois as aspas criam um texto.",
  "options": [
   "\"number\"",
   "\"string\"",
   "\"boolean\"",
   "\"object\""
  ],
  "answer": 1,
  "explanation": "Valores entre aspas são strings. Para calcular, converta antes com Number(\"42\")."
 },
 {
  "id": "js-tabuada",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Básico",
  "title": "Tabuada com laço for",
  "description": "O laço for repete uma tarefa contando de 1 a 10 sem copiar linhas.",
  "goal": "Declare a função global function tabuada(numero) que devolve um array com os 10 primeiros múltiplos: [numero*1, numero*2, ..., numero*10].",
  "points": 20,
  "apostilaSlug": "javascript-15",
  "hints": [
   "Crie um array vazio e use push dentro do laço.",
   "O for vai de 1 até 10: for (let i = 1; i <= 10; i++).",
   "Devolva o array com return ao final."
  ],
  "solutionNote": "O for de 1 a 10 empurra cada múltiplo para o array devolvido.",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction tabuada(numero) {\n  const resultado = [];\n  // TODO: preencha com o laço for\n  return resultado;\n}\ndocument.querySelector(\"#saida\").textContent = tabuada(3).join(\", \");\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction tabuada(numero) {\n  const resultado = [];\n  for (let i = 1; i <= 10; i++) {\n    resultado.push(numero * i);\n  }\n  return resultado;\n}\ndocument.querySelector(\"#saida\").textContent = tabuada(3).join(\", \");\n</script>",
  "tests": [
   {
    "label": "tabuada(3) devolve os múltiplos de 3",
    "check": {
     "kind": "fn",
     "name": "tabuada",
     "args": [
      3
     ],
     "expected": [
      3,
      6,
      9,
      12,
      15,
      18,
      21,
      24,
      27,
      30
     ]
    }
   },
   {
    "label": "tabuada(1) devolve de 1 a 10",
    "check": {
     "kind": "fn",
     "name": "tabuada",
     "args": [
      1
     ],
     "expected": [
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10
     ]
    }
   },
   {
    "label": "tabuada(0) devolve dez zeros",
    "check": {
     "kind": "fn",
     "name": "tabuada",
     "args": [
      0
     ],
     "expected": [
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0,
      0
     ]
    }
   },
   {
    "label": "Usa um laço for",
    "check": {
     "kind": "code",
     "includes": "for"
    }
   }
  ]
 },
 {
  "id": "js-fill-for",
  "technology": "JAVASCRIPT",
  "type": "fill",
  "level": "Básico",
  "title": "Contando com for",
  "description": "As três partes do for controlam início, condição e passo.",
  "goal": "Complete as lacunas para contar de 1 até 5, somando cada número em total.",
  "points": 20,
  "apostilaSlug": "javascript-15",
  "hints": [
   "A contagem começa em 1: let i = 1.",
   "A condição mantém o laço enquanto i <= 5.",
   "i++ avança um passo por volta."
  ],
  "solutionNote": "for (let i = 1; i <= 5; i++) soma 1+2+3+4+5 em total.",
  "template": "let total = 0;\nfor (let i = {{1}}; i {{2}} 5; i{{3}}) {\n  total += i;\n}",
  "blanks": [
   {
    "answer": "1",
    "alternatives": []
   },
   {
    "answer": "<=",
    "alternatives": [
     "< 6"
    ]
   },
   {
    "answer": "++",
    "alternatives": [
     "+= 1"
    ]
   }
  ]
 },
 {
  "id": "js-order-soma",
  "technology": "JAVASCRIPT",
  "type": "order",
  "level": "Básico",
  "title": "Ordenando uma função",
  "description": "Declarar a função vem antes de chamá-la e mostrar o resultado.",
  "goal": "Coloque as linhas na ordem certa para mostrar a soma de 4 + 6 no parágrafo.",
  "points": 20,
  "apostilaSlug": "javascript-19",
  "hints": [
   "A declaração da função vem primeiro.",
   "Dentro dela, o return devolve a soma.",
   "Só depois chame soma(4, 6) e exiba."
  ],
  "solutionNote": "Declara soma, devolve a + b e exibe soma(4, 6).",
  "lines": [
   "function soma(a, b) {",
   "  return a + b;",
   "}",
   "const resultado = soma(4, 6);",
   "document.querySelector(\"#saida\").textContent = resultado;"
  ]
 },
 {
  "id": "js-quiz-array-indice",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Básico",
  "title": "Índices de array",
  "description": "Arrays começam na posição zero — um detalhe que aparece em toda prova.",
  "goal": "Dado const itens = [\"HTML\", \"CSS\", \"JavaScript\"], o que devolve itens[1]?",
  "points": 10,
  "apostilaSlug": "javascript-25",
  "hints": [
   "A primeira posição é o índice 0.",
   "Conte: 0, 1, 2.",
   "O índice 1 é o segundo item."
  ],
  "solutionNote": "itens[1] é \"CSS\", o segundo elemento.",
  "options": [
   "\"HTML\"",
   "\"CSS\"",
   "\"JavaScript\"",
   "undefined"
  ],
  "answer": 1,
  "explanation": "Índices começam em 0: itens[0] é \"HTML\", itens[1] é \"CSS\" e itens[2] é \"JavaScript\"."
 },
 {
  "id": "js-inverter-texto",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Intermediário",
  "title": "Invertendo um texto",
  "description": "Combinar split, reverse e join transforma textos sem laço manual.",
  "goal": "Declare a função global function inverter(texto) que devolve o texto invertido. Texto vazio devolve \"\".",
  "points": 40,
  "apostilaSlug": "javascript-40",
  "hints": [
   "texto.split(\"\") quebra em letras.",
   "reverse() inverte o array de letras.",
   "join(\"\") cola tudo de volta em texto."
  ],
  "solutionNote": "split(\"\") + reverse() + join(\"\") inverte o texto.",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction inverter(texto) {\n  // TODO: inverta o texto\n  return texto;\n}\ndocument.querySelector(\"#saida\").textContent = inverter(\"código\");\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction inverter(texto) {\n  return texto.split(\"\").reverse().join(\"\");\n}\ndocument.querySelector(\"#saida\").textContent = inverter(\"código\");\n</script>",
  "tests": [
   {
    "label": "inverter(\"abc\") devolve \"cba\"",
    "check": {
     "kind": "fn",
     "name": "inverter",
     "args": [
      "abc"
     ],
     "expected": "cba"
    }
   },
   {
    "label": "inverter(\"JavaScript\") devolve \"tpircSavaJ\"",
    "check": {
     "kind": "fn",
     "name": "inverter",
     "args": [
      "JavaScript"
     ],
     "expected": "tpircSavaJ"
    }
   },
   {
    "label": "inverter(\"\") devolve \"\"",
    "check": {
     "kind": "fn",
     "name": "inverter",
     "args": [
      ""
     ],
     "expected": ""
    }
   },
   {
    "label": "inverter(\"a\") devolve \"a\"",
    "check": {
     "kind": "fn",
     "name": "inverter",
     "args": [
      "a"
     ],
     "expected": "a"
    }
   }
  ]
 },
 {
  "id": "js-contar-vogais",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Intermediário",
  "title": "Contando vogais",
  "description": "Percorrer um texto e testar cada letra treina laços e condições juntos.",
  "goal": "Declare a função global function contarVogais(texto) que conta quantas vogais (a, e, i, o, u, maiúsculas ou minúsculas) existem no texto.",
  "points": 40,
  "apostilaSlug": "javascript-40",
  "hints": [
   "Converta para minúsculas com toLowerCase() antes de contar.",
   "Use \"aeiou\".includes(letra) para testar cada letra.",
   "Some 1 ao contador a cada vogal encontrada."
  ],
  "solutionNote": "O texto em minúsculas é percorrido e cada vogal soma ao contador.",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction contarVogais(texto) {\n  let total = 0;\n  // TODO: percorra o texto contando as vogais\n  return total;\n}\ndocument.querySelector(\"#saida\").textContent = contarVogais(\"programação\");\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction contarVogais(texto) {\n  let total = 0;\n  for (const letra of texto.toLowerCase()) {\n    if (\"aeiou\".includes(letra)) total++;\n  }\n  return total;\n}\ndocument.querySelector(\"#saida\").textContent = contarVogais(\"programação\");\n</script>",
  "tests": [
   {
    "label": "contarVogais(\"banana\") devolve 3",
    "check": {
     "kind": "fn",
     "name": "contarVogais",
     "args": [
      "banana"
     ],
     "expected": 3
    }
   },
   {
    "label": "contarVogais(\"AEIOU\") devolve 5",
    "check": {
     "kind": "fn",
     "name": "contarVogais",
     "args": [
      "AEIOU"
     ],
     "expected": 5
    }
   },
   {
    "label": "contarVogais(\"xyz\") devolve 0",
    "check": {
     "kind": "fn",
     "name": "contarVogais",
     "args": [
      "xyz"
     ],
     "expected": 0
    }
   },
   {
    "label": "contarVogais(\"\") devolve 0",
    "check": {
     "kind": "fn",
     "name": "contarVogais",
     "args": [
      ""
     ],
     "expected": 0
    }
   }
  ]
 },
 {
  "id": "js-quiz-map-foreach",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Intermediário",
  "title": "map ou forEach?",
  "description": "Escolher o método certo deixa a intenção do código óbvia para quem lê.",
  "goal": "Você precisa transformar cada preço em um novo array com desconto. Qual método usar?",
  "points": 10,
  "apostilaSlug": "javascript-30",
  "hints": [
   "Um deles devolve um array novo; o outro, undefined.",
   "Transformar pede retorno por item.",
   "O nome lembra \"mapear\" cada item."
  ],
  "solutionNote": "map devolve um novo array transformado; forEach só executa efeitos.",
  "options": [
   "forEach, pois devolve o array novo",
   "map, pois devolve um array novo transformado",
   "push, pois transforma cada item",
   "sort, pois aplica o desconto"
  ],
  "answer": 1,
  "explanation": "map cria um novo array com o retorno de cada item. forEach serve para efeitos colaterais, como renderizar no DOM."
 },
 {
  "id": "js-aprovados",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Intermediário",
  "title": "Filtrando aprovados",
  "description": "filter e map combinados extraem exatamente os dados que a tela precisa.",
  "goal": "Declare a função global function aprovados(alunos) que recebe [{nome, nota}] e devolve um array só com os nomes de quem tem nota maior ou igual a 7.",
  "points": 40,
  "apostilaSlug": "javascript-31",
  "hints": [
   "Primeiro filtre: alunos.filter(aluno => aluno.nota >= 7).",
   "Depois extraia os nomes com map.",
   "Encadeie os dois métodos em uma expressão."
  ],
  "solutionNote": "filter seleciona nota >= 7 e map extrai os nomes.",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction aprovados(alunos) {\n  // TODO: filtre e extraia os nomes\n  return [];\n}\ndocument.querySelector(\"#saida\").textContent = aprovados([{nome:\"Ana\",nota:9},{nome:\"Beto\",nota:5}]).join(\", \");\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction aprovados(alunos) {\n  return alunos.filter(aluno => aluno.nota >= 7).map(aluno => aluno.nome);\n}\ndocument.querySelector(\"#saida\").textContent = aprovados([{nome:\"Ana\",nota:9},{nome:\"Beto\",nota:5}]).join(\", \");\n</script>",
  "tests": [
   {
    "label": "Devolve só os nomes aprovados",
    "check": {
     "kind": "fn",
     "name": "aprovados",
     "args": [
      [
       {
        "nome": "Ana",
        "nota": 9
       },
       {
        "nome": "Beto",
        "nota": 5
       },
       {
        "nome": "Cida",
        "nota": 7
       }
      ]
     ],
     "expected": [
      "Ana",
      "Cida"
     ]
    }
   },
   {
    "label": "Ninguém aprovado devolve []",
    "check": {
     "kind": "fn",
     "name": "aprovados",
     "args": [
      [
       {
        "nome": "Beto",
        "nota": 5
       }
      ]
     ],
     "expected": []
    }
   },
   {
    "label": "Lista vazia devolve []",
    "check": {
     "kind": "fn",
     "name": "aprovados",
     "args": [
      []
     ],
     "expected": []
    }
   },
   {
    "label": "Usa filter",
    "check": {
     "kind": "code",
     "includes": "filter"
    }
   }
  ]
 },
 {
  "id": "js-fill-filter",
  "technology": "JAVASCRIPT",
  "type": "fill",
  "level": "Intermediário",
  "title": "Completando o filtro",
  "description": "Arrow functions curtas deixam filter e map legíveis em uma linha.",
  "goal": "Complete as lacunas para ficar apenas com os números pares da lista.",
  "points": 20,
  "apostilaSlug": "javascript-31",
  "hints": [
   "O método que seleciona itens é filter.",
   "Par é resto zero: numero % 2 === 0.",
   "A arrow function recebe numero e devolve a comparação."
  ],
  "solutionNote": "numeros.filter(numero => numero % 2 === 0) mantém só os pares.",
  "template": "const numeros = [1, 2, 3, 4, 5, 6];\nconst pares = numeros.{{1}}(numero => numero % 2 {{2}} 0);",
  "blanks": [
   {
    "answer": "filter",
    "alternatives": []
   },
   {
    "answer": "===",
    "alternatives": [
     "=="
    ]
   }
  ]
 },
 {
  "id": "exam-js-objects",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Intermediário",
  "title": "Objetos e desestruturação",
  "description": "Leia dados de um objeto usando propriedades e desestruturação.",
  "goal": "Complete o código: desestruture nome, trilha e progresso do objeto aluno e mostre \"Ana está em JavaScript (40%).\" no parágrafo #perfil.",
  "points": 40,
  "apostilaSlug": "javascript-37",
  "hints": [
   "A desestruturação copia propriedades: const { nome } = aluno.",
   "Monte a frase com concatenação ou template string.",
   "Confira os espaços e o ponto final da frase."
  ],
  "solutionNote": "Desestrutura o objeto e monta a frase dinâmica no #perfil.",
  "starterCode": "<p id=\"perfil\"></p>\n<script>\nconst aluno = { nome: \"Ana\", trilha: \"JavaScript\", progresso: 40 };\n// TODO: desestruture e mostre a frase em #perfil\n</script>",
  "solution": "<p id=\"perfil\"></p>\n<script>\nconst aluno = { nome: \"Ana\", trilha: \"JavaScript\", progresso: 40 };\nconst { nome, trilha, progresso } = aluno;\ndocument.querySelector(\"#perfil\").textContent = nome + \" está em \" + trilha + \" (\" + progresso + \"%).\";\n</script>",
  "tests": [
   {
    "label": "Mostra nome, trilha e progresso",
    "check": {
     "kind": "text",
     "selector": "#perfil",
     "includes": "Ana está em JavaScript (40%)."
    }
   },
   {
    "label": "Usa desestruturação do objeto",
    "check": {
     "kind": "code",
     "includes": "{ nome"
    }
   },
   {
    "label": "O parágrafo #perfil existe",
    "check": {
     "kind": "exists",
     "selector": "#perfil"
    }
   }
  ]
 },
 {
  "id": "js-total-carrinho",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Intermediário",
  "title": "Total do carrinho com reduce",
  "description": "reduce resume uma lista de itens em um único valor: o total a pagar.",
  "goal": "Declare a função global function totalCarrinho(itens) que recebe [{preco, quantidade}] e devolve a soma de preco * quantidade. Carrinho vazio devolve 0.",
  "points": 40,
  "apostilaSlug": "javascript-33",
  "hints": [
   "reduce recebe acumulador e item: (total, item) => total + ...",
   "Multiplique preco por quantidade em cada item.",
   "Comece o acumulador em 0."
  ],
  "solutionNote": "reduce acumula preco * quantidade de cada item a partir de 0.",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction totalCarrinho(itens) {\n  // TODO: some com reduce\n  return 0;\n}\ndocument.querySelector(\"#saida\").textContent = totalCarrinho([{preco:10,quantidade:2}]);\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction totalCarrinho(itens) {\n  return itens.reduce((total, item) => total + item.preco * item.quantidade, 0);\n}\ndocument.querySelector(\"#saida\").textContent = totalCarrinho([{preco:10,quantidade:2}]);\n</script>",
  "tests": [
   {
    "label": "Soma preço vezes quantidade",
    "check": {
     "kind": "fn",
     "name": "totalCarrinho",
     "args": [
      [
       {
        "preco": 10,
        "quantidade": 2
       },
       {
        "preco": 5,
        "quantidade": 3
       }
      ]
     ],
     "expected": 35
    }
   },
   {
    "label": "Um item só",
    "check": {
     "kind": "fn",
     "name": "totalCarrinho",
     "args": [
      [
       {
        "preco": 7.5,
        "quantidade": 2
       }
      ]
     ],
     "expected": 15
    }
   },
   {
    "label": "Carrinho vazio devolve 0",
    "check": {
     "kind": "fn",
     "name": "totalCarrinho",
     "args": [
      []
     ],
     "expected": 0
    }
   },
   {
    "label": "Usa reduce",
    "check": {
     "kind": "code",
     "includes": "reduce"
    }
   }
  ]
 },
 {
  "id": "js-order-reduce",
  "technology": "JAVASCRIPT",
  "type": "order",
  "level": "Intermediário",
  "title": "Ordenando o reduce",
  "description": "Acumular, calcular e exibir: cada linha depende da anterior.",
  "goal": "Coloque as linhas na ordem certa para mostrar a média de progresso dos módulos.",
  "points": 20,
  "apostilaSlug": "javascript-33",
  "hints": [
   "Primeiro declare o array de módulos.",
   "Depois some tudo com reduce.",
   "A média usa a soma e a quantidade."
  ],
  "solutionNote": "Declara os módulos, soma com reduce, calcula a média e exibe.",
  "lines": [
   "const modulos = [100, 80, 60];",
   "const total = modulos.reduce((soma, valor) => soma + valor, 0);",
   "const media = total / modulos.length;",
   "document.querySelector(\"#progresso\").textContent = \"Média: \" + media.toFixed(0) + \"%\";"
  ]
 },
 {
  "id": "exam-js-reduce",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Cálculo de progresso",
  "description": "Use reduce para resumir uma lista de módulos concluídos.",
  "goal": "Declare a função global function mediaProgresso(modulos) que devolve a média arredondada (Math.round) dos percentuais, ou 0 para lista vazia; e mostre \"Média: 80%\" para [100, 80, 60] em #progresso.",
  "points": 60,
  "apostilaSlug": "javascript-33",
  "hints": [
   "Some com reduce começando em 0.",
   "Divida pela quantidade e arredonde com Math.round.",
   "Trate a lista vazia antes de dividir."
  ],
  "solutionNote": "reduce soma, a divisão gera a média e Math.round arredonda.",
  "starterCode": "<p id=\"progresso\"></p>\n<script>\nfunction mediaProgresso(modulos) {\n  // TODO: calcule a média arredondada\n  return 0;\n}\ndocument.querySelector(\"#progresso\").textContent = \"Média: \" + mediaProgresso([100, 80, 60]) + \"%\";\n</script>",
  "solution": "<p id=\"progresso\"></p>\n<script>\nfunction mediaProgresso(modulos) {\n  if (modulos.length === 0) return 0;\n  const total = modulos.reduce((soma, valor) => soma + valor, 0);\n  return Math.round(total / modulos.length);\n}\ndocument.querySelector(\"#progresso\").textContent = \"Média: \" + mediaProgresso([100, 80, 60]) + \"%\";\n</script>",
  "tests": [
   {
    "label": "mediaProgresso([100, 80, 60]) devolve 80",
    "check": {
     "kind": "fn",
     "name": "mediaProgresso",
     "args": [
      [
       100,
       80,
       60
      ]
     ],
     "expected": 80
    }
   },
   {
    "label": "mediaProgresso([50, 51]) devolve 51 (arredonda)",
    "check": {
     "kind": "fn",
     "name": "mediaProgresso",
     "args": [
      [
       50,
       51
      ]
     ],
     "expected": 51
    }
   },
   {
    "label": "mediaProgresso([]) devolve 0",
    "check": {
     "kind": "fn",
     "name": "mediaProgresso",
     "args": [
      []
     ],
     "expected": 0
    }
   },
   {
    "label": "Mostra a média na página",
    "check": {
     "kind": "text",
     "selector": "#progresso",
     "includes": "Média: 80%"
    }
   }
  ]
 },
 {
  "id": "js-quiz-spread",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Intermediário",
  "title": "Copiando sem mutar",
  "description": "Imutabilidade evita que uma tela altere os dados de outra sem querer.",
  "goal": "Qual código cria uma cópia do array itens adicionando \"CSS\" sem alterar o original?",
  "points": 10,
  "apostilaSlug": "javascript-38",
  "hints": [
   "push altera o array original.",
   "O spread ... espalha os itens em um array novo.",
   "A cópia nasce entre colchetes."
  ],
  "solutionNote": "[...itens, \"CSS\"] cria um array novo com spread.",
  "options": [
   "itens.push(\"CSS\")",
   "[...itens, \"CSS\"]",
   "itens + \"CSS\"",
   "itens.copy(\"CSS\")"
  ],
  "answer": 1,
  "explanation": "O spread cria um array novo; push mutaria o original, o que quebra previsibilidade de estado."
 },
 {
  "id": "js-agrupar-categoria",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Agrupando por categoria",
  "description": "Transformar uma lista plana em grupos é tarefa clássica de catálogos e relatórios.",
  "goal": "Declare a função global function agruparPorCategoria(produtos) que recebe [{nome, categoria}] e devolve um objeto { categoria: [nomes] }. Lista vazia devolve {}.",
  "points": 60,
  "apostilaSlug": "javascript-96",
  "hints": [
   "Comece com um objeto vazio e percorra os produtos.",
   "Se a categoria ainda não existe, crie o array dela.",
   "Empurre o nome para o array da categoria."
  ],
  "solutionNote": "Um objeto acumulador recebe um array por categoria com os nomes.",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nfunction agruparPorCategoria(produtos) {\n  const grupos = {};\n  // TODO: agrupe os nomes por categoria\n  return grupos;\n}\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nfunction agruparPorCategoria(produtos) {\n  const grupos = {};\n  for (const produto of produtos) {\n    if (!grupos[produto.categoria]) grupos[produto.categoria] = [];\n    grupos[produto.categoria].push(produto.nome);\n  }\n  return grupos;\n}\n</script>",
  "tests": [
   {
    "label": "Agrupa nomes por categoria",
    "check": {
     "kind": "fn",
     "name": "agruparPorCategoria",
     "args": [
      [
       {
        "nome": "Teclado",
        "categoria": "Periféricos"
       },
       {
        "nome": "Mouse",
        "categoria": "Periféricos"
       },
       {
        "nome": "Monitor",
        "categoria": "Telas"
       }
      ]
     ],
     "expected": {
      "Periféricos": [
       "Teclado",
       "Mouse"
      ],
      "Telas": [
       "Monitor"
      ]
     }
    }
   },
   {
    "label": "Lista vazia devolve {}",
    "check": {
     "kind": "fn",
     "name": "agruparPorCategoria",
     "args": [
      []
     ],
     "expected": {}
    }
   },
   {
    "label": "Um produto só",
    "check": {
     "kind": "fn",
     "name": "agruparPorCategoria",
     "args": [
      [
       {
        "nome": "Mouse",
        "categoria": "Periféricos"
       }
      ]
     ],
     "expected": {
      "Periféricos": [
       "Mouse"
      ]
     }
    }
   }
  ]
 },
 {
  "id": "js-quiz-referencia",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Avançado",
  "title": "Referência ou cópia?",
  "description": "Objetos e arrays são passados por referência: entender isso evita bugs silenciosos.",
  "goal": "const a = { pontos: 10 }; const b = a; b.pontos = 20; Quanto vale a.pontos?",
  "points": 10,
  "apostilaSlug": "javascript-80",
  "hints": [
   "b não é uma cópia, é outro nome para o mesmo objeto.",
   "Alterar b.pontos altera o objeto compartilhado.",
   "Para copiar, seria preciso {...a}."
  ],
  "solutionNote": "a e b apontam para o mesmo objeto, então a.pontos vira 20.",
  "options": [
   "10",
   "20",
   "undefined",
   "Erro de sintaxe"
  ],
  "answer": 1,
  "explanation": "Atribuir um objeto copia a referência, não o conteúdo. Use spread {...a} para uma cópia rasa."
 },
 {
  "id": "js-quiz-queryselector",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Básico",
  "title": "Selecionando elementos",
  "description": "querySelector é a ponte entre o JavaScript e os elementos da página.",
  "goal": "Qual código seleciona o elemento com id=\"mensagem\"?",
  "points": 10,
  "apostilaSlug": "javascript-48",
  "hints": [
   "Id em seletor CSS usa #.",
   "querySelector recebe um seletor CSS.",
   "getElementById não usa #."
  ],
  "solutionNote": "document.querySelector(\"#mensagem\") seleciona pelo id.",
  "options": [
   "document.querySelector(\"mensagem\")",
   "document.querySelector(\"#mensagem\")",
   "document.querySelector(\".mensagem\")",
   "document.select(\"#mensagem\")"
  ],
  "answer": 1,
  "explanation": "# indica id e . indica classe nos seletores CSS que querySelector aceita."
 },
 {
  "id": "js-button",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Básico",
  "title": "Botão interativo",
  "description": "Faça uma página reagir a um clique.",
  "goal": "Ao clicar no botão #botao, troque o texto do parágrafo #mensagem para \"Você conseguiu!\".",
  "points": 20,
  "apostilaSlug": "javascript-54",
  "hints": [
   "Pegue o botão com document.querySelector(\"#botao\").",
   "Registre o clique com addEventListener(\"click\", ...).",
   "Dentro do clique, mude textContent do parágrafo."
  ],
  "solutionNote": "O listener de clique troca o textContent de #mensagem.",
  "starterCode": "<button id=\"botao\">Clique aqui</button>\n<p id=\"mensagem\">Esperando o clique...</p>\n<script>\n// TODO: reaja ao clique do botão\n</script>",
  "solution": "<button id=\"botao\">Clique aqui</button>\n<p id=\"mensagem\">Esperando o clique...</p>\n<script>\ndocument.querySelector(\"#botao\").addEventListener(\"click\", () => {\n  document.querySelector(\"#mensagem\").textContent = \"Você conseguiu!\";\n});\n</script>",
  "tests": [
   {
    "label": "Existe o botão #botao",
    "check": {
     "kind": "exists",
     "selector": "#botao"
    }
   },
   {
    "label": "Antes do clique, mostra a espera",
    "check": {
     "kind": "text",
     "selector": "#mensagem",
     "includes": "Esperando o clique"
    }
   },
   {
    "label": "Registra um listener de clique",
    "check": {
     "kind": "code",
     "includes": "addEventListener"
    }
   },
   {
    "label": "Ao clicar, mostra \"Você conseguiu!\"",
    "check": {
     "kind": "clickText",
     "click": "#botao",
     "selector": "#mensagem",
     "includes": "Você conseguiu!"
    }
   }
  ]
 },
 {
  "id": "js-contador",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Básico",
  "title": "Contador de cliques",
  "description": "Guardar um número em variável e atualizar a tela a cada clique é o padrão de todo estado de interface.",
  "goal": "Ao clicar em #somar, some 1 ao contador e mostre o novo valor em #valor (começa em 0, após um clique mostra 1).",
  "points": 20,
  "apostilaSlug": "javascript-54",
  "hints": [
   "Declare let contador = 0 fora do listener.",
   "Dentro do clique: contador++ e atualize o textContent.",
   "A variável precisa viver fora da função do clique para lembrar o valor."
  ],
  "solutionNote": "Uma variável externa guarda o total e o clique incrementa e renderiza.",
  "starterCode": "<button id=\"somar\">Somar</button>\n<p>Valor: <span id=\"valor\">0</span></p>\n<script>\nlet contador = 0;\n// TODO: some 1 a cada clique e atualize #valor\n</script>",
  "solution": "<button id=\"somar\">Somar</button>\n<p>Valor: <span id=\"valor\">0</span></p>\n<script>\nlet contador = 0;\ndocument.querySelector(\"#somar\").addEventListener(\"click\", () => {\n  contador++;\n  document.querySelector(\"#valor\").textContent = contador;\n});\n</script>",
  "tests": [
   {
    "label": "Começa em 0",
    "check": {
     "kind": "text",
     "selector": "#valor",
     "includes": "0"
    }
   },
   {
    "label": "Usa addEventListener de clique",
    "check": {
     "kind": "code",
     "includes": "addEventListener"
    }
   },
   {
    "label": "Após um clique, mostra 1",
    "check": {
     "kind": "clickText",
     "click": "#somar",
     "selector": "#valor",
     "includes": "1"
    }
   }
  ]
 },
 {
  "id": "js-fill-evento",
  "technology": "JAVASCRIPT",
  "type": "fill",
  "level": "Básico",
  "title": "Completando o clique",
  "description": "addEventListener conecta um elemento a uma ação do usuário.",
  "goal": "Complete as lacunas para mostrar \"Olá!\" no parágrafo quando o botão for clicado.",
  "points": 20,
  "apostilaSlug": "javascript-54",
  "hints": [
   "O método que registra o evento é addEventListener.",
   "O nome do evento de clique é \"click\".",
   "Para trocar o texto, use textContent."
  ],
  "solutionNote": "addEventListener(\"click\", ...) troca o textContent para \"Olá!\".",
  "template": "const botao = document.querySelector(\"#botao\");\nbotao.{{1}}(\"{{2}}\", () => {\n  document.querySelector(\"#msg\").{{3}} = \"Olá!\";\n});",
  "blanks": [
   {
    "answer": "addEventListener",
    "alternatives": []
   },
   {
    "answer": "click",
    "alternatives": []
   },
   {
    "answer": "textContent",
    "alternatives": []
   }
  ]
 },
 {
  "id": "js-list",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Intermediário",
  "title": "Lista de tarefas",
  "description": "Pratique arrays e criação de elementos no DOM.",
  "goal": "Renderize as 4 tarefas do array como itens <li> dentro de #lista, usando createElement e textContent (sem innerHTML).",
  "points": 40,
  "apostilaSlug": "javascript-52",
  "hints": [
   "Percorra o array com forEach.",
   "Crie cada item com document.createElement(\"li\").",
   "Defina textContent e faça lista.append(item)."
  ],
  "solutionNote": "forEach cria um <li> por tarefa com createElement e append.",
  "starterCode": "<ul id=\"lista\"></ul>\n<script>\nconst tarefas = [\"Estudar HTML\", \"Praticar CSS\", \"Aprender JavaScript\", \"Revisar apostilas\"];\nconst lista = document.querySelector(\"#lista\");\n// TODO: renderize cada tarefa como <li>\n</script>",
  "solution": "<ul id=\"lista\"></ul>\n<script>\nconst tarefas = [\"Estudar HTML\", \"Praticar CSS\", \"Aprender JavaScript\", \"Revisar apostilas\"];\nconst lista = document.querySelector(\"#lista\");\ntarefas.forEach((tarefa) => {\n  const item = document.createElement(\"li\");\n  item.textContent = tarefa;\n  lista.append(item);\n});\n</script>",
  "tests": [
   {
    "label": "Renderiza as 4 tarefas",
    "check": {
     "kind": "count",
     "selector": "#lista li",
     "equals": 4
    }
   },
   {
    "label": "A lista mostra a primeira tarefa",
    "check": {
     "kind": "text",
     "selector": "#lista",
     "includes": "Estudar HTML"
    }
   },
   {
    "label": "A lista mostra a última tarefa",
    "check": {
     "kind": "text",
     "selector": "#lista",
     "includes": "Revisar apostilas"
    }
   },
   {
    "label": "Usa createElement",
    "check": {
     "kind": "code",
     "includes": "createElement"
    }
   },
   {
    "label": "Não usa innerHTML",
    "check": {
     "kind": "notCode",
     "includes": "innerHTML"
    }
   }
  ]
 },
 {
  "id": "exam-js-foreach",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Intermediário",
  "title": "forEach e createElement",
  "description": "Renderize uma lista sem usar HTML pronto para cada item.",
  "goal": "Exiba as 4 tecnologias do array como <li> em #tecnologias usando forEach, createElement e textContent.",
  "points": 40,
  "apostilaSlug": "javascript-29",
  "hints": [
   "forEach visita cada tecnologia do array.",
   "Crie o <li> com createElement e defina o textContent.",
   "Anexe com lista.append(linha)."
  ],
  "solutionNote": "forEach + createElement + textContent renderiza as tecnologias.",
  "starterCode": "<ul id=\"tecnologias\"></ul>\n<script>\nconst itens = [\"HTML\", \"CSS\", \"JavaScript\", \"Git\"];\nconst lista = document.querySelector(\"#tecnologias\");\n// TODO: renderize os itens\n</script>",
  "solution": "<ul id=\"tecnologias\"></ul>\n<script>\nconst itens = [\"HTML\", \"CSS\", \"JavaScript\", \"Git\"];\nconst lista = document.querySelector(\"#tecnologias\");\nitens.forEach((item) => {\n  const linha = document.createElement(\"li\");\n  linha.textContent = item;\n  lista.append(linha);\n});\n</script>",
  "tests": [
   {
    "label": "Renderiza as 4 tecnologias",
    "check": {
     "kind": "count",
     "selector": "#tecnologias li",
     "equals": 4
    }
   },
   {
    "label": "Mostra JavaScript na lista",
    "check": {
     "kind": "text",
     "selector": "#tecnologias",
     "includes": "JavaScript"
    }
   },
   {
    "label": "Usa forEach",
    "check": {
     "kind": "code",
     "includes": "forEach"
    }
   },
   {
    "label": "Não usa innerHTML",
    "check": {
     "kind": "notCode",
     "includes": "innerHTML"
    }
   }
  ]
 },
 {
  "id": "js-order-lista",
  "technology": "JAVASCRIPT",
  "type": "order",
  "level": "Intermediário",
  "title": "Ordenando a renderização",
  "description": "Criar, preencher e anexar: a sequência que monta cada item da lista.",
  "goal": "Coloque as linhas na ordem certa para renderizar as tecnologias na lista.",
  "points": 20,
  "apostilaSlug": "javascript-52",
  "hints": [
   "Primeiro pegue a lista e declare os itens.",
   "Dentro do forEach, crie o <li> antes de preenchê-lo.",
   "O append é o último passo de cada item."
  ],
  "solutionNote": "Pega a lista, percorre os itens criando, preenchendo e anexando cada <li>.",
  "lines": [
   "const itens = [\"HTML\", \"CSS\", \"JavaScript\"];",
   "const lista = document.querySelector(\"#tecnologias\");",
   "itens.forEach((item) => {",
   "  const linha = document.createElement(\"li\");",
   "  linha.textContent = item;",
   "  lista.append(linha);",
   "});"
  ]
 },
 {
  "id": "js-events",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Delegação de eventos",
  "description": "Implemente uma lista dinâmica sem criar um listener para cada item.",
  "goal": "Com um único listener de clique em #lista, ao clicar no botão \"Remover\" de um item, remova esse <li> da lista. Use event.target.closest(\"li\").",
  "points": 60,
  "apostilaSlug": "javascript-58",
  "hints": [
   "Registre o clique no contêiner #lista, não em cada botão.",
   "Confira se o clique foi em um botão: event.target.matches(\"button\").",
   "Ache o item com closest(\"li\") e remova com .remove()."
  ],
  "solutionNote": "Um listener no contêiner usa closest para remover o item clicado.",
  "starterCode": "<ul id=\"lista\">\n  <li>Estudar HTML <button type=\"button\">Remover</button></li>\n  <li>Praticar CSS <button type=\"button\">Remover</button></li>\n  <li>Aprender JavaScript <button type=\"button\">Remover</button></li>\n</ul>\n<script>\nconst lista = document.querySelector(\"#lista\");\n// TODO: um único listener que remove o item clicado\n</script>",
  "solution": "<ul id=\"lista\">\n  <li>Estudar HTML <button type=\"button\">Remover</button></li>\n  <li>Praticar CSS <button type=\"button\">Remover</button></li>\n  <li>Aprender JavaScript <button type=\"button\">Remover</button></li>\n</ul>\n<script>\nconst lista = document.querySelector(\"#lista\");\nlista.addEventListener(\"click\", (event) => {\n  if (!event.target.matches(\"button\")) return;\n  event.target.closest(\"li\").remove();\n});\n</script>",
  "tests": [
   {
    "label": "Começa com 3 itens",
    "check": {
     "kind": "count",
     "selector": "#lista li",
     "equals": 3
    }
   },
   {
    "label": "Usa closest para achar o item",
    "check": {
     "kind": "code",
     "includes": "closest"
    }
   },
   {
    "label": "Um listener no contêiner",
    "check": {
     "kind": "code",
     "includes": "lista.addEventListener"
    }
   },
   {
    "label": "Clicar em Remover tira o primeiro item e mantém os outros",
    "check": {
     "kind": "clickText",
     "click": "#lista li button",
     "selector": "#lista",
     "includes": "Praticar CSS"
    }
   }
  ]
 },
 {
  "id": "js-state",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Estado de interface",
  "description": "Construa uma lista filtrável sem duplicar elementos ou listeners.",
  "goal": "Mantenha os cursos em um array de estado e renderize #lista a partir dele. Os botões de filtro (#filtro-todos, #filtro-html, #filtro-css) mostram todos, só HTML ou só CSS, sem duplicar itens.",
  "points": 60,
  "apostilaSlug": "javascript-88",
  "hints": [
   "Guarde o filtro atual em uma variável de estado.",
   "A função renderizar limpa a lista e recria os itens do estado.",
   "Cada botão muda o estado e chama renderizar de novo."
  ],
  "solutionNote": "Estado (cursos + filtro) é a fonte única; renderizar redesenha a lista.",
  "starterCode": "<button id=\"filtro-todos\" type=\"button\">Todos</button>\n<button id=\"filtro-html\" type=\"button\">HTML</button>\n<button id=\"filtro-css\" type=\"button\">CSS</button>\n<ul id=\"lista\"></ul>\n<script>\nconst estado = { filtro: \"todos\", cursos: [\n  { nome: \"HTML Essencial\", area: \"html\" },\n  { nome: \"CSS Moderno\", area: \"css\" },\n  { nome: \"HTML Semântico\", area: \"html\" } ] };\n// TODO: renderize a partir do estado e ligue os filtros\n</script>",
  "solution": "<button id=\"filtro-todos\" type=\"button\">Todos</button>\n<button id=\"filtro-html\" type=\"button\">HTML</button>\n<button id=\"filtro-css\" type=\"button\">CSS</button>\n<ul id=\"lista\"></ul>\n<script>\nconst estado = { filtro: \"todos\", cursos: [\n  { nome: \"HTML Essencial\", area: \"html\" },\n  { nome: \"CSS Moderno\", area: \"css\" },\n  { nome: \"HTML Semântico\", area: \"html\" } ] };\nconst lista = document.querySelector(\"#lista\");\nfunction renderizar() {\n  lista.textContent = \"\";\n  estado.cursos\n    .filter(curso => estado.filtro === \"todos\" || curso.area === estado.filtro)\n    .forEach(curso => {\n      const item = document.createElement(\"li\");\n      item.textContent = curso.nome;\n      lista.append(item);\n    });\n}\ndocument.querySelector(\"#filtro-todos\").addEventListener(\"click\", () => { estado.filtro = \"todos\"; renderizar(); });\ndocument.querySelector(\"#filtro-html\").addEventListener(\"click\", () => { estado.filtro = \"html\"; renderizar(); });\ndocument.querySelector(\"#filtro-css\").addEventListener(\"click\", () => { estado.filtro = \"css\"; renderizar(); });\nrenderizar();\n</script>",
  "tests": [
   {
    "label": "Mostra os 3 cursos no início",
    "check": {
     "kind": "count",
     "selector": "#lista li",
     "equals": 3
    }
   },
   {
    "label": "Lista o curso de CSS",
    "check": {
     "kind": "text",
     "selector": "#lista",
     "includes": "CSS Moderno"
    }
   },
   {
    "label": "Renderiza a partir do estado com filter",
    "check": {
     "kind": "code",
     "includes": "filter"
    }
   },
   {
    "label": "Filtrar por CSS mantém o curso de CSS",
    "check": {
     "kind": "clickText",
     "click": "#filtro-css",
     "selector": "#lista",
     "includes": "CSS Moderno"
    }
   }
  ]
 },
 {
  "id": "js-modal",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Modal acessível",
  "description": "Implemente um modal que abra, feche e devolva o foco corretamente.",
  "goal": "O botão #abrir mostra o modal #modal (removendo o atributo hidden e adicionando a classe \"aberto\"); #fechar e a tecla Escape fecham. Ao fechar, o foco volta para #abrir.",
  "points": 60,
  "apostilaSlug": "javascript-59",
  "hints": [
   "Abrir: modal.hidden = false e modal.classList.add(\"aberto\").",
   "Fechar desfaz os dois e chama abrir.focus().",
   "Ouça keydown no document e confira event.key === \"Escape\"."
  ],
  "solutionNote": "Abrir/fechar alterna hidden e a classe; Escape fecha e o foco retorna.",
  "starterCode": "<button id=\"abrir\" type=\"button\">Abrir detalhes</button>\n<div id=\"modal\" hidden role=\"dialog\" aria-modal=\"true\">\n  <p>Detalhes do curso de JavaScript.</p>\n  <button id=\"fechar\" type=\"button\">Fechar</button>\n</div>\n<script>\nconst modal = document.querySelector(\"#modal\");\nconst abrir = document.querySelector(\"#abrir\");\n// TODO: abra, feche e trate a tecla Escape\n</script>",
  "solution": "<button id=\"abrir\" type=\"button\">Abrir detalhes</button>\n<div id=\"modal\" hidden role=\"dialog\" aria-modal=\"true\">\n  <p>Detalhes do curso de JavaScript.</p>\n  <button id=\"fechar\" type=\"button\">Fechar</button>\n</div>\n<script>\nconst modal = document.querySelector(\"#modal\");\nconst abrir = document.querySelector(\"#abrir\");\nfunction abrirModal() { modal.hidden = false; modal.classList.add(\"aberto\"); }\nfunction fecharModal() { modal.hidden = true; modal.classList.remove(\"aberto\"); abrir.focus(); }\nabrir.addEventListener(\"click\", abrirModal);\ndocument.querySelector(\"#fechar\").addEventListener(\"click\", fecharModal);\ndocument.addEventListener(\"keydown\", (event) => {\n  if (event.key === \"Escape\" && !modal.hidden) fecharModal();\n});\n</script>",
  "tests": [
   {
    "label": "Modal começa oculto (hidden)",
    "check": {
     "kind": "attr",
     "selector": "#modal",
     "name": "hidden",
     "equals": ""
    }
   },
   {
    "label": "Trata a tecla Escape",
    "check": {
     "kind": "code",
     "includes": "Escape"
    }
   },
   {
    "label": "Devolve o foco ao fechar",
    "check": {
     "kind": "code",
     "includes": "focus()"
    }
   },
   {
    "label": "Clicar em abrir mostra o conteúdo do modal",
    "check": {
     "kind": "clickText",
     "click": "#abrir",
     "selector": "#modal",
     "includes": "Detalhes do curso"
    }
   }
  ]
 },
 {
  "id": "js-quiz-preventdefault",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Intermediário",
  "title": "Evitando o recarregamento",
  "description": "Controlar o envio do formulário é o que permite validar sem sair da página.",
  "goal": "Para que serve event.preventDefault() no envio de um formulário?",
  "points": 10,
  "apostilaSlug": "javascript-56",
  "hints": [
   "Sem ele, o navegador recarrega a página ao enviar.",
   "Ele não valida os campos sozinho.",
   "É o primeiro passo de quase todo submit."
  ],
  "solutionNote": "preventDefault impede o recarregamento padrão do submit.",
  "options": [
   "Apagar os campos do formulário",
   "Impedir o recarregamento da página no envio",
   "Enviar os dados para o servidor",
   "Validar o e-mail automaticamente"
  ],
  "answer": 1,
  "explanation": "O comportamento padrão do submit é recarregar/navegar. preventDefault cancela isso para o JavaScript cuidar do fluxo."
 },
 {
  "id": "exam-js-submit",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Intermediário",
  "title": "Envio de formulário",
  "description": "Use submit e preventDefault para controlar o fluxo da página.",
  "goal": "Ao enviar #form, impeça o recarregamento com preventDefault e mostre \"Dados salvos para estudo.\" em #retorno.",
  "points": 40,
  "apostilaSlug": "javascript-56",
  "hints": [
   "Ouça o evento \"submit\" do formulário.",
   "A primeira linha do handler é evento.preventDefault().",
   "Depois mostre a confirmação em #retorno."
  ],
  "solutionNote": "O handler de submit chama preventDefault e exibe a confirmação.",
  "starterCode": "<form id=\"form\"><label>Nome <input id=\"nome\" value=\"Ana\"></label>\n<button type=\"submit\">Salvar</button></form>\n<p id=\"retorno\"></p>\n<script>\n// TODO: trate o submit sem recarregar a página\n</script>",
  "solution": "<form id=\"form\"><label>Nome <input id=\"nome\" value=\"Ana\"></label>\n<button type=\"submit\">Salvar</button></form>\n<p id=\"retorno\"></p>\n<script>\ndocument.querySelector(\"#form\").addEventListener(\"submit\", (evento) => {\n  evento.preventDefault();\n  document.querySelector(\"#retorno\").textContent = \"Dados salvos para estudo.\";\n});\n</script>",
  "tests": [
   {
    "label": "Existe o formulário #form",
    "check": {
     "kind": "exists",
     "selector": "#form"
    }
   },
   {
    "label": "Usa preventDefault",
    "check": {
     "kind": "code",
     "includes": "preventDefault"
    }
   },
   {
    "label": "Ouça o evento submit",
    "check": {
     "kind": "code",
     "includes": "\"submit\""
    }
   },
   {
    "label": "Enviar mostra a confirmação",
    "check": {
     "kind": "clickText",
     "click": "#form button",
     "selector": "#retorno",
     "includes": "Dados salvos para estudo."
    }
   }
  ]
 },
 {
  "id": "js-order-submit",
  "technology": "JAVASCRIPT",
  "type": "order",
  "level": "Intermediário",
  "title": "Ordenando o envio",
  "description": "preventDefault precisa vir antes de qualquer outra ação do submit.",
  "goal": "Coloque as linhas na ordem certa para salvar sem recarregar a página.",
  "points": 20,
  "apostilaSlug": "javascript-56",
  "hints": [
   "Pegue o formulário antes de ouvir o submit.",
   "preventDefault é a primeira linha do handler.",
   "A confirmação vem depois."
  ],
  "solutionNote": "Seleciona o form, ouve o submit, previne o padrão e confirma.",
  "lines": [
   "const form = document.querySelector(\"#form\");",
   "form.addEventListener(\"submit\", (evento) => {",
   "  evento.preventDefault();",
   "  document.querySelector(\"#retorno\").textContent = \"Dados salvos para estudo.\";",
   "});"
  ]
 },
 {
  "id": "js-form",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Validação de formulário",
  "description": "Valide dados no navegador com mensagens úteis antes do envio.",
  "goal": "Ao enviar #form: se o nome estiver vazio ou o e-mail não contiver \"@\", mostre \"Verifique nome e e-mail.\" em #erro; senão mostre \"Cadastro válido!\" em #erro. Sempre use preventDefault.",
  "points": 60,
  "apostilaSlug": "javascript-60",
  "hints": [
   "Leia os valores com .value e limpe espaços com trim().",
   "Confira nome vazio e e-mail sem \"@\" com includes.",
   "Mostre a mensagem em #erro nos dois caminhos."
  ],
  "solutionNote": "Valida nome e e-mail no submit e comunica o resultado em #erro.",
  "starterCode": "<form id=\"form\" novalidate>\n  <label>Nome <input id=\"nome\"></label>\n  <label>E-mail <input id=\"email\" type=\"email\"></label>\n  <button type=\"submit\">Cadastrar</button>\n</form>\n<p id=\"erro\" role=\"alert\"></p>\n<script>\n// TODO: valide nome e e-mail no submit\n</script>",
  "solution": "<form id=\"form\" novalidate>\n  <label>Nome <input id=\"nome\"></label>\n  <label>E-mail <input id=\"email\" type=\"email\"></label>\n  <button type=\"submit\">Cadastrar</button>\n</form>\n<p id=\"erro\" role=\"alert\"></p>\n<script>\ndocument.querySelector(\"#form\").addEventListener(\"submit\", (evento) => {\n  evento.preventDefault();\n  const nome = document.querySelector(\"#nome\").value.trim();\n  const email = document.querySelector(\"#email\").value.trim();\n  const erro = document.querySelector(\"#erro\");\n  if (!nome || !email.includes(\"@\")) {\n    erro.textContent = \"Verifique nome e e-mail.\";\n  } else {\n    erro.textContent = \"Cadastro válido!\";\n  }\n});\n</script>",
  "tests": [
   {
    "label": "Existe o campo de e-mail",
    "check": {
     "kind": "exists",
     "selector": "#email"
    }
   },
   {
    "label": "Usa preventDefault",
    "check": {
     "kind": "code",
     "includes": "preventDefault"
    }
   },
   {
    "label": "Confere o \"@\" do e-mail",
    "check": {
     "kind": "code",
     "includes": "includes(\"@\")"
    }
   },
   {
    "label": "Enviar vazio mostra o erro",
    "check": {
     "kind": "clickText",
     "click": "#form button",
     "selector": "#erro",
     "includes": "Verifique nome e e-mail."
    }
   }
  ]
 },
 {
  "id": "js-auth-flow",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Fluxo de autenticação simulado",
  "description": "Crie uma tela que valide credenciais de demonstração e apresente feedback seguro.",
  "goal": "Ao enviar #login: e-mail vazio ou senha com menos de 6 caracteres mostra \"Credenciais inválidas.\" em #feedback; senão mostra \"Bem-vinda de volta!\". Nunca exiba a senha na página.",
  "points": 60,
  "apostilaSlug": "javascript-90",
  "hints": [
   "Leia e-mail e senha, mas nunca escreva a senha no DOM.",
   "Confira email vazio e senha.length < 6.",
   "Use a mesma mensagem genérica para qualquer falha."
  ],
  "solutionNote": "Valida formato sem revelar a senha nem qual campo falhou.",
  "starterCode": "<form id=\"login\" novalidate>\n  <label>E-mail <input id=\"email\" type=\"email\"></label>\n  <label>Senha <input id=\"senha\" type=\"password\"></label>\n  <button type=\"submit\">Entrar</button>\n</form>\n<p id=\"feedback\" role=\"alert\"></p>\n<script>\n// TODO: valide as credenciais sem expor a senha\n</script>",
  "solution": "<form id=\"login\" novalidate>\n  <label>E-mail <input id=\"email\" type=\"email\"></label>\n  <label>Senha <input id=\"senha\" type=\"password\"></label>\n  <button type=\"submit\">Entrar</button>\n</form>\n<p id=\"feedback\" role=\"alert\"></p>\n<script>\ndocument.querySelector(\"#login\").addEventListener(\"submit\", (evento) => {\n  evento.preventDefault();\n  const email = document.querySelector(\"#email\").value.trim();\n  const senha = document.querySelector(\"#senha\").value;\n  const feedback = document.querySelector(\"#feedback\");\n  if (!email.includes(\"@\") || senha.length < 6) {\n    feedback.textContent = \"Credenciais inválidas.\";\n  } else {\n    feedback.textContent = \"Bem-vinda de volta!\";\n  }\n});\n</script>",
  "tests": [
   {
    "label": "Senha usa type password",
    "check": {
     "kind": "attr",
     "selector": "#senha",
     "name": "type",
     "equals": "password"
    }
   },
   {
    "label": "Usa preventDefault",
    "check": {
     "kind": "code",
     "includes": "preventDefault"
    }
   },
   {
    "label": "Exige senha com pelo menos 6 caracteres",
    "check": {
     "kind": "code",
     "includes": "senha.length < 6"
    }
   },
   {
    "label": "Enviar vazio mostra credenciais inválidas",
    "check": {
     "kind": "clickText",
     "click": "#login button",
     "selector": "#feedback",
     "includes": "Credenciais inválidas."
    }
   }
  ]
 },
 {
  "id": "js-storage",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Intermediário",
  "title": "Persistência local",
  "description": "Salve preferências de estudo com LocalStorage e restaure ao recarregar.",
  "goal": "Ao carregar, leia o tema salvo na chave \"tema\" do localStorage (padrão \"claro\") e mostre \"Tema: claro\" ou \"Tema: escuro\" em #status. O botão #alternar troca o tema, salva com localStorage.setItem e atualiza #status.",
  "points": 40,
  "apostilaSlug": "javascript-62",
  "hints": [
   "Leia com localStorage.getItem(\"tema\") e trate o null com || \"claro\".",
   "Salve com localStorage.setItem(\"tema\", tema).",
   "Atualize #status sempre que o tema mudar."
  ],
  "solutionNote": "Lê o tema salvo ao carregar e persiste cada troca no localStorage.",
  "starterCode": "<button id=\"alternar\" type=\"button\">Alternar tema</button>\n<p id=\"status\"></p>\n<script>\n// TODO: leia, mostre e alterne o tema salvo\n</script>",
  "solution": "<button id=\"alternar\" type=\"button\">Alternar tema</button>\n<p id=\"status\"></p>\n<script>\nlet tema = localStorage.getItem(\"tema\") || \"claro\";\nconst status = document.querySelector(\"#status\");\nfunction mostrar() { status.textContent = \"Tema: \" + tema; }\nlocalStorage.setItem(\"tema\", tema);\nmostrar();\ndocument.querySelector(\"#alternar\").addEventListener(\"click\", () => {\n  tema = tema === \"claro\" ? \"escuro\" : \"claro\";\n  localStorage.setItem(\"tema\", tema);\n  mostrar();\n});\n</script>",
  "tests": [
   {
    "label": "Mostra o tema ao carregar",
    "check": {
     "kind": "text",
     "selector": "#status",
     "includes": "Tema:"
    }
   },
   {
    "label": "Salva o tema no localStorage",
    "check": {
     "kind": "storage",
     "key": "tema",
     "includes": "claro"
    }
   },
   {
    "label": "Usa localStorage.setItem",
    "check": {
     "kind": "code",
     "includes": "localStorage.setItem"
    }
   },
   {
    "label": "Alternar troca para o tema escuro",
    "check": {
     "kind": "clickText",
     "click": "#alternar",
     "selector": "#status",
     "includes": "Tema: escuro"
    }
   }
  ]
 },
 {
  "id": "js-security",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Renderização segura",
  "description": "Exiba conteúdo recebido sem usar innerHTML para dados externos.",
  "goal": "Renderize os comentários do array em #comentarios como <li>, usando createElement e textContent — o texto com tags deve aparecer como texto, sem virar HTML. Não use innerHTML.",
  "points": 60,
  "apostilaSlug": "javascript-87",
  "hints": [
   "innerHTML executaria as tags do comentário: evite.",
   "textContent mostra as tags como texto comum.",
   "Crie cada <li> com createElement."
  ],
  "solutionNote": "textContent neutraliza o HTML malicioso dos comentários.",
  "starterCode": "<ul id=\"comentarios\"></ul>\n<script>\nconst comentarios = [\"Ótima aula!\", \"<img src=x onerror=alert(1)>\", \"Obrigada, Gabriela!\"];\n// TODO: renderize com segurança, sem innerHTML\n</script>",
  "solution": "<ul id=\"comentarios\"></ul>\n<script>\nconst comentarios = [\"Ótima aula!\", \"<img src=x onerror=alert(1)>\", \"Obrigada, Gabriela!\"];\nconst lista = document.querySelector(\"#comentarios\");\ncomentarios.forEach((texto) => {\n  const item = document.createElement(\"li\");\n  item.textContent = texto;\n  lista.append(item);\n});\n</script>",
  "tests": [
   {
    "label": "Renderiza os 3 comentários",
    "check": {
     "kind": "count",
     "selector": "#comentarios li",
     "equals": 3
    }
   },
   {
    "label": "Nenhuma imagem é criada a partir do texto",
    "check": {
     "kind": "count",
     "selector": "#comentarios img",
     "equals": 0
    }
   },
   {
    "label": "A tag aparece como texto comum",
    "check": {
     "kind": "text",
     "selector": "#comentarios",
     "includes": "<img"
    }
   },
   {
    "label": "Não usa innerHTML",
    "check": {
     "kind": "notCode",
     "includes": "innerHTML"
    }
   }
  ]
 },
 {
  "id": "js-performance",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Performance de busca",
  "description": "Construa campo de busca com debounce e resultado vazio.",
  "goal": "A lista #resultados mostra os cursos e filtra conforme a digitação em #busca, esperando 300 ms após parar de digitar (debounce com setTimeout/clearTimeout). Sem resultados, mostre \"Nenhum curso encontrado.\".",
  "points": 60,
  "apostilaSlug": "javascript-71",
  "hints": [
   "Guarde o id do temporizador e cancele com clearTimeout a cada tecla.",
   "setTimeout agenda a filtragem para 300 ms depois.",
   "Filtre com includes em minúsculas e trate a lista vazia."
  ],
  "solutionNote": "Debounce adia a filtragem até a digitação parar por 300 ms.",
  "starterCode": "<label>Buscar curso <input id=\"busca\" type=\"search\"></label>\n<ul id=\"resultados\"></ul>\n<script>\nconst cursos = [\"HTML Essencial\", \"CSS Moderno\", \"JavaScript na Prática\"];\nconst resultados = document.querySelector(\"#resultados\");\n// TODO: renderize e filtre com debounce de 300 ms\n</script>",
  "solution": "<label>Buscar curso <input id=\"busca\" type=\"search\"></label>\n<ul id=\"resultados\"></ul>\n<script>\nconst cursos = [\"HTML Essencial\", \"CSS Moderno\", \"JavaScript na Prática\"];\nconst resultados = document.querySelector(\"#resultados\");\nfunction renderizar(termo) {\n  resultados.textContent = \"\";\n  const achados = cursos.filter(curso =>\n    curso.toLowerCase().includes(termo.toLowerCase()));\n  if (achados.length === 0) {\n    const item = document.createElement(\"li\");\n    item.textContent = \"Nenhum curso encontrado.\";\n    resultados.append(item);\n    return;\n  }\n  achados.forEach(curso => {\n    const item = document.createElement(\"li\");\n    item.textContent = curso;\n    resultados.append(item);\n  });\n}\nlet temporizador;\ndocument.querySelector(\"#busca\").addEventListener(\"input\", (event) => {\n  clearTimeout(temporizador);\n  temporizador = setTimeout(() => renderizar(event.target.value), 300);\n});\nrenderizar(\"\");\n</script>",
  "tests": [
   {
    "label": "Mostra os 3 cursos no início",
    "check": {
     "kind": "count",
     "selector": "#resultados li",
     "equals": 3
    }
   },
   {
    "label": "Lista o curso de JavaScript",
    "check": {
     "kind": "text",
     "selector": "#resultados",
     "includes": "JavaScript na Prática"
    }
   },
   {
    "label": "Cancela o temporizador anterior (debounce)",
    "check": {
     "kind": "code",
     "includes": "clearTimeout"
    }
   },
   {
    "label": "Agenda a filtragem com setTimeout",
    "check": {
     "kind": "code",
     "includes": "setTimeout"
    }
   },
   {
    "label": "Prevê a mensagem de resultado vazio",
    "check": {
     "kind": "code",
     "includes": "Nenhum curso encontrado."
    }
   }
  ]
 },
 {
  "id": "js-fill-trycatch",
  "technology": "JAVASCRIPT",
  "type": "fill",
  "level": "Intermediário",
  "title": "Completando o try/catch",
  "description": "try/catch transforma uma falha em mensagem útil em vez de tela quebrada.",
  "goal": "Complete as lacunas para ler o JSON com segurança e avisar se estiver inválido.",
  "points": 20,
  "apostilaSlug": "javascript-44",
  "hints": [
   "O bloco que pode falhar fica dentro de try.",
   "Quem captura o erro é o catch.",
   "JSON.parse converte texto em objeto."
  ],
  "solutionNote": "try tenta o JSON.parse; catch mostra o aviso de dados inválidos.",
  "template": "const entrada = \"{invalido}\";\n{{1}} {\n  const dados = JSON.{{2}}(entrada);\n  mostrar(dados.nome);\n} {{3}} (erro) {\n  mostrar(\"Dados inválidos.\");\n}",
  "blanks": [
   {
    "answer": "try",
    "alternatives": []
   },
   {
    "answer": "parse",
    "alternatives": []
   },
   {
    "answer": "catch",
    "alternatives": []
   }
  ]
 },
 {
  "id": "js-classe-aluno",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Profissional",
  "title": "Classe Aluno",
  "description": "Classes organizam dados e comportamento juntos, como nos modelos de sistemas reais.",
  "goal": "Declare a classe global Aluno com construtor (nome, notas), método media() que devolve a média das notas (0 se vazia) e método aprovado() que devolve true se a média for maior ou igual a 7.",
  "points": 80,
  "apostilaSlug": "javascript-73",
  "hints": [
   "O construtor guarda this.nome e this.notas.",
   "media() soma com reduce e divide pela quantidade.",
   "aprovado() reutiliza this.media() >= 7."
  ],
  "solutionNote": "A classe encapsula nome/notas e expõe media() e aprovado().",
  "starterCode": "<p id=\"saida\"></p>\n<script>\nclass Aluno {\n  constructor(nome, notas) {\n    this.nome = nome;\n    this.notas = notas;\n  }\n  // TODO: implemente media() e aprovado()\n}\n</script>",
  "solution": "<p id=\"saida\"></p>\n<script>\nclass Aluno {\n  constructor(nome, notas) {\n    this.nome = nome;\n    this.notas = notas;\n  }\n  media() {\n    if (this.notas.length === 0) return 0;\n    return this.notas.reduce((soma, nota) => soma + nota, 0) / this.notas.length;\n  }\n  aprovado() { return this.media() >= 7; }\n}\nconst ana = new Aluno(\"Ana\", [8, 10]);\ndocument.querySelector(\"#saida\").textContent = ana.nome + \": média \" + ana.media();\n</script>",
  "tests": [
   {
    "label": "new Aluno(\"Ana\", [8, 10]).media() devolve 9",
    "check": {
     "kind": "expr",
     "expression": "new Aluno(\"Ana\", [8, 10]).media()",
     "expected": 9
    }
   },
   {
    "label": "Aluno com média 9 está aprovado",
    "check": {
     "kind": "expr",
     "expression": "new Aluno(\"Ana\", [8, 10]).aprovado()",
     "expected": true
    }
   },
   {
    "label": "Aluno com média 5 não está aprovado",
    "check": {
     "kind": "expr",
     "expression": "new Aluno(\"Beto\", [4, 6]).aprovado()",
     "expected": false
    }
   },
   {
    "label": "Sem notas, a média é 0",
    "check": {
     "kind": "expr",
     "expression": "new Aluno(\"Cida\", []).media()",
     "expected": 0
    }
   },
   {
    "label": "Mostra o exemplo na página",
    "check": {
     "kind": "text",
     "selector": "#saida",
     "includes": "Ana: média 9"
    }
   }
  ]
 },
 {
  "id": "js-architecture",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Profissional",
  "title": "Módulo de componentes",
  "description": "Organize um componente de cartão com funções pequenas e testáveis.",
  "goal": "Separe em funções: criarCartao(curso) devolve um <article class=\"cartao\"> com o nome do curso, e renderizarCursos(cursos) monta os 3 cartões em #app.",
  "points": 80,
  "apostilaSlug": "javascript-88",
  "hints": [
   "criarCartao monta um elemento e devolve com return.",
   "renderizarCursos percorre a lista e anexa cada cartão.",
   "Dados, criação e renderização ficam separados."
  ],
  "solutionNote": "Funções pequenas separam dados, criação do cartão e renderização.",
  "starterCode": "<main><h1>Cursos JL Code</h1><section id=\"app\"></section></main>\n<script>\nconst cursos = [\n  { nome: \"HTML Essencial\", nivel: \"Básico\" },\n  { nome: \"CSS Moderno\", nivel: \"Intermediário\" },\n  { nome: \"JavaScript na Prática\", nivel: \"Avançado\" } ];\n// TODO: crie criarCartao(curso) e renderizarCursos(cursos)\n</script>",
  "solution": "<main><h1>Cursos JL Code</h1><section id=\"app\"></section></main>\n<script>\nconst cursos = [\n  { nome: \"HTML Essencial\", nivel: \"Básico\" },\n  { nome: \"CSS Moderno\", nivel: \"Intermediário\" },\n  { nome: \"JavaScript na Prática\", nivel: \"Avançado\" } ];\nfunction criarCartao(curso) {\n  const cartao = document.createElement(\"article\");\n  cartao.className = \"cartao\";\n  const titulo = document.createElement(\"h2\");\n  titulo.textContent = curso.nome;\n  const nivel = document.createElement(\"p\");\n  nivel.textContent = \"Nível: \" + curso.nivel;\n  cartao.append(titulo, nivel);\n  return cartao;\n}\nfunction renderizarCursos(lista) {\n  const app = document.querySelector(\"#app\");\n  app.textContent = \"\";\n  lista.forEach(curso => app.append(criarCartao(curso)));\n}\nrenderizarCursos(cursos);\n</script>",
  "tests": [
   {
    "label": "Renderiza os 3 cartões",
    "check": {
     "kind": "count",
     "selector": "#app .cartao",
     "equals": 3
    }
   },
   {
    "label": "Mostra o curso de JavaScript",
    "check": {
     "kind": "text",
     "selector": "#app",
     "includes": "JavaScript na Prática"
    }
   },
   {
    "label": "Tem a função criarCartao",
    "check": {
     "kind": "code",
     "includes": "function criarCartao"
    }
   },
   {
    "label": "Tem a função renderizarCursos",
    "check": {
     "kind": "code",
     "includes": "function renderizarCursos"
    }
   }
  ]
 },
 {
  "id": "js-project-catalog",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Profissional",
  "title": "Projeto catálogo",
  "description": "Crie catálogo com filtro, ordenação e estado vazio.",
  "goal": "Renderize os 4 produtos em #catalogo ordenados do menor para o maior preço. Os botões #filtro-todos, #filtro-perifericos e #filtro-telas filtram por categoria; categoria sem produtos mostra \"Nenhum produto nesta categoria.\".",
  "points": 80,
  "apostilaSlug": "javascript-92",
  "hints": [
   "Ordene uma cópia com [...produtos].sort((a, b) => a.preco - b.preco).",
   "Filtre por categoria antes de renderizar.",
   "Se a lista filtrada estiver vazia, mostre a mensagem de estado vazio."
  ],
  "solutionNote": "Filter + sort sobre os dados alimentam uma única função de renderização.",
  "starterCode": "<button id=\"filtro-todos\" type=\"button\">Todos</button>\n<button id=\"filtro-perifericos\" type=\"button\">Periféricos</button>\n<button id=\"filtro-telas\" type=\"button\">Telas</button>\n<ul id=\"catalogo\"></ul>\n<script>\nconst produtos = [\n  { nome: \"Monitor\", categoria: \"telas\", preco: 900 },\n  { nome: \"Mouse\", categoria: \"perifericos\", preco: 80 },\n  { nome: \"Teclado\", categoria: \"perifericos\", preco: 150 },\n  { nome: \"Webcam\", categoria: \"video\", preco: 300 } ];\n// TODO: renderize ordenado por preço e ligue os filtros\n</script>",
  "solution": "<button id=\"filtro-todos\" type=\"button\">Todos</button>\n<button id=\"filtro-perifericos\" type=\"button\">Periféricos</button>\n<button id=\"filtro-telas\" type=\"button\">Telas</button>\n<ul id=\"catalogo\"></ul>\n<script>\nconst produtos = [\n  { nome: \"Monitor\", categoria: \"telas\", preco: 900 },\n  { nome: \"Mouse\", categoria: \"perifericos\", preco: 80 },\n  { nome: \"Teclado\", categoria: \"perifericos\", preco: 150 },\n  { nome: \"Webcam\", categoria: \"video\", preco: 300 } ];\nconst catalogo = document.querySelector(\"#catalogo\");\nfunction renderizar(categoria) {\n  catalogo.textContent = \"\";\n  const visiveis = produtos\n    .filter(produto => categoria === \"todos\" || produto.categoria === categoria)\n    .sort((a, b) => a.preco - b.preco);\n  if (visiveis.length === 0) {\n    const item = document.createElement(\"li\");\n    item.textContent = \"Nenhum produto nesta categoria.\";\n    catalogo.append(item);\n    return;\n  }\n  visiveis.forEach(produto => {\n    const item = document.createElement(\"li\");\n    item.textContent = produto.nome + \" — R$ \" + produto.preco;\n    catalogo.append(item);\n  });\n}\ndocument.querySelector(\"#filtro-todos\").addEventListener(\"click\", () => renderizar(\"todos\"));\ndocument.querySelector(\"#filtro-perifericos\").addEventListener(\"click\", () => renderizar(\"perifericos\"));\ndocument.querySelector(\"#filtro-telas\").addEventListener(\"click\", () => renderizar(\"telas\"));\nrenderizar(\"todos\");\n</script>",
  "tests": [
   {
    "label": "Mostra os 4 produtos",
    "check": {
     "kind": "count",
     "selector": "#catalogo li",
     "equals": 4
    }
   },
   {
    "label": "O mais barato (Mouse) aparece no catálogo",
    "check": {
     "kind": "text",
     "selector": "#catalogo",
     "includes": "Mouse — R$ 80"
    }
   },
   {
    "label": "Ordena por preço com sort",
    "check": {
     "kind": "code",
     "includes": "sort"
    }
   },
   {
    "label": "Prevê o estado vazio",
    "check": {
     "kind": "code",
     "includes": "Nenhum produto nesta categoria."
    }
   },
   {
    "label": "Filtrar por telas mantém o Monitor",
    "check": {
     "kind": "clickText",
     "click": "#filtro-telas",
     "selector": "#catalogo",
     "includes": "Monitor"
    }
   }
  ]
 },
 {
  "id": "js-dashboard",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Profissional",
  "title": "Dashboard de estudos",
  "description": "Crie painel que calcula progresso e destaca a próxima atividade.",
  "goal": "A partir dos módulos, calcule com reduce o progresso geral e mostre \"Progresso geral: 60%\" em #resumo; em #proxima, mostre \"Próxima atividade: CSS\" (primeiro módulo abaixo de 100%).",
  "points": 80,
  "apostilaSlug": "javascript-88",
  "hints": [
   "Some os percentuais com reduce e divida pela quantidade.",
   "find localiza o primeiro módulo com progresso < 100.",
   "Monte os textos exatamente como pedidos."
  ],
  "solutionNote": "reduce gera o progresso geral e find aponta a próxima atividade.",
  "starterCode": "<p id=\"resumo\"></p>\n<p id=\"proxima\"></p>\n<script>\nconst modulos = [\n  { nome: \"HTML\", progresso: 100 },\n  { nome: \"CSS\", progresso: 80 },\n  { nome: \"JavaScript\", progresso: 0 } ];\n// TODO: calcule o resumo e a próxima atividade\n</script>",
  "solution": "<p id=\"resumo\"></p>\n<p id=\"proxima\"></p>\n<script>\nconst modulos = [\n  { nome: \"HTML\", progresso: 100 },\n  { nome: \"CSS\", progresso: 80 },\n  { nome: \"JavaScript\", progresso: 0 } ];\nconst total = modulos.reduce((soma, modulo) => soma + modulo.progresso, 0);\nconst geral = Math.round(total / modulos.length);\ndocument.querySelector(\"#resumo\").textContent = \"Progresso geral: \" + geral + \"%\";\nconst proxima = modulos.find(modulo => modulo.progresso < 100);\ndocument.querySelector(\"#proxima\").textContent =\n  proxima ? \"Próxima atividade: \" + proxima.nome : \"Tudo concluído!\";\n</script>",
  "tests": [
   {
    "label": "Mostra o progresso geral de 60%",
    "check": {
     "kind": "text",
     "selector": "#resumo",
     "includes": "Progresso geral: 60%"
    }
   },
   {
    "label": "Destaca a próxima atividade",
    "check": {
     "kind": "text",
     "selector": "#proxima",
     "includes": "Próxima atividade: CSS"
    }
   },
   {
    "label": "Usa reduce para o total",
    "check": {
     "kind": "code",
     "includes": "reduce"
    }
   },
   {
    "label": "Usa find para a próxima atividade",
    "check": {
     "kind": "code",
     "includes": "find"
    }
   }
  ]
 },
 {
  "id": "js-project-kanban",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Profissional",
  "title": "Projeto Kanban",
  "description": "Crie quadro com colunas, cartões e persistência local.",
  "goal": "Renderize os cartões salvos nas colunas #a-fazer, #fazendo e #feito. Ao clicar em #adicionar, crie um cartão com o texto de #novo-cartao na coluna \"A fazer\" e salve a lista no localStorage (chave \"kanban\").",
  "points": 80,
  "apostilaSlug": "javascript-91",
  "hints": [
   "Guarde os cartões como [{texto, coluna}] e renderize por coluna.",
   "Salve com localStorage.setItem(\"kanban\", JSON.stringify(cartoes)).",
   "Ao adicionar, empurre o cartão, salve e renderize de novo."
  ],
  "solutionNote": "Estado em array + renderização por coluna + persistência em JSON.",
  "starterCode": "<label>Novo cartão <input id=\"novo-cartao\" value=\"Revisar JavaScript\"></label>\n<button id=\"adicionar\" type=\"button\">Adicionar</button>\n<section><h2>A fazer</h2><ul id=\"a-fazer\"></ul></section>\n<section><h2>Fazendo</h2><ul id=\"fazendo\"></ul></section>\n<section><h2>Feito</h2><ul id=\"feito\"></ul></section>\n<script>\nlet cartoes = [\n  { texto: \"Estudar arrays\", coluna: \"a-fazer\" },\n  { texto: \"Praticar DOM\", coluna: \"fazendo\" },\n  { texto: \"Terminar HTML\", coluna: \"feito\" } ];\n// TODO: renderize, adicione e persista os cartões\n</script>",
  "solution": "<label>Novo cartão <input id=\"novo-cartao\" value=\"Revisar JavaScript\"></label>\n<button id=\"adicionar\" type=\"button\">Adicionar</button>\n<section><h2>A fazer</h2><ul id=\"a-fazer\"></ul></section>\n<section><h2>Fazendo</h2><ul id=\"fazendo\"></ul></section>\n<section><h2>Feito</h2><ul id=\"feito\"></ul></section>\n<script>\nlet cartoes = [\n  { texto: \"Estudar arrays\", coluna: \"a-fazer\" },\n  { texto: \"Praticar DOM\", coluna: \"fazendo\" },\n  { texto: \"Terminar HTML\", coluna: \"feito\" } ];\nfunction salvar() {\n  localStorage.setItem(\"kanban\", JSON.stringify(cartoes));\n}\nfunction renderizar() {\n  [\"a-fazer\", \"fazendo\", \"feito\"].forEach(coluna => {\n    const lista = document.querySelector(\"#\" + coluna);\n    lista.textContent = \"\";\n    cartoes.filter(cartao => cartao.coluna === coluna).forEach(cartao => {\n      const item = document.createElement(\"li\");\n      item.textContent = cartao.texto;\n      lista.append(item);\n    });\n  });\n}\ndocument.querySelector(\"#adicionar\").addEventListener(\"click\", () => {\n  const texto = document.querySelector(\"#novo-cartao\").value.trim();\n  if (!texto) return;\n  cartoes.push({ texto: texto, coluna: \"a-fazer\" });\n  salvar();\n  renderizar();\n});\nsalvar();\nrenderizar();\n</script>",
  "tests": [
   {
    "label": "Um cartão em cada coluna no início",
    "check": {
     "kind": "count",
     "selector": "#a-fazer li",
     "equals": 1
    }
   },
   {
    "label": "Coluna Fazendo mostra o cartão certo",
    "check": {
     "kind": "text",
     "selector": "#fazendo",
     "includes": "Praticar DOM"
    }
   },
   {
    "label": "Persiste os cartões no localStorage",
    "check": {
     "kind": "storage",
     "key": "kanban",
     "includes": "Estudar arrays"
    }
   },
   {
    "label": "Salva com JSON.stringify",
    "check": {
     "kind": "code",
     "includes": "JSON.stringify"
    }
   },
   {
    "label": "Adicionar cria o cartão em A fazer",
    "check": {
     "kind": "clickText",
     "click": "#adicionar",
     "selector": "#a-fazer",
     "includes": "Revisar JavaScript"
    }
   }
  ]
 },
 {
  "id": "js-quiz-fetch-await",
  "technology": "JAVASCRIPT",
  "type": "quiz",
  "level": "Avançado",
  "title": "async e await",
  "description": "await pausa a função assíncrona até a Promise resolver, sem travar a página.",
  "goal": "Onde o await pode ser usado para esperar um fetch?",
  "points": 10,
  "apostilaSlug": "javascript-66",
  "hints": [
   "await só funciona dentro de função async (ou no topo de módulos).",
   "Ele não transforma código síncrono em assíncrono sozinho.",
   "fetch devolve uma Promise."
  ],
  "solutionNote": "await espera a Promise dentro de uma função async.",
  "options": [
   "Em qualquer função comum",
   "Dentro de uma função async",
   "Apenas dentro de um laço for",
   "Somente no console do navegador"
  ],
  "answer": 1,
  "explanation": "Marque a função com async para poder usar await e tratar erros com try/catch."
 },
 {
  "id": "js-order-fetch",
  "technology": "JAVASCRIPT",
  "type": "order",
  "level": "Intermediário",
  "title": "Ordenando o fetch",
  "description": "Carregar, converter e mostrar: a sequência de toda consulta a uma API.",
  "goal": "Coloque as linhas na ordem certa para buscar e mostrar o título recebido.",
  "points": 20,
  "apostilaSlug": "javascript-67",
  "hints": [
   "A função precisa ser async para usar await.",
   "Primeiro o fetch, depois o .json().",
   "Só então mostre o título."
  ],
  "solutionNote": "Função async busca, converte para JSON e exibe o título.",
  "lines": [
   "async function carregar() {",
   "  const resposta = await fetch(\"/api/curso\");",
   "  const dado = await resposta.json();",
   "  document.querySelector(\"#saida\").textContent = dado.titulo;",
   "}",
   "carregar();"
  ]
 },
 {
  "id": "js-api",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Profissional",
  "title": "Consumo robusto de API",
  "description": "Busque dados remotos, trate carregamento, erro e sucesso na interface.",
  "goal": "Usando o fetch simulado do scaffold, busque \"/api/cursos\" com async/await e try/catch: mostre \"Carregando...\" em #status, depois liste os 3 cursos em #lista e limpe o status. Se falhar, mostre \"Não foi possível carregar os cursos.\" em #status.",
  "points": 80,
  "apostilaSlug": "javascript-93",
  "hints": [
   "Mostre \"Carregando...\" antes do await fetch.",
   "Confira resposta.ok e lance erro se não estiver ok.",
   "No catch, mostre a mensagem de falha em #status."
  ],
  "solutionNote": "Estados de carregamento, sucesso e erro tratados com try/catch.",
  "starterCode": "<p id=\"status\" role=\"status\"></p>\n<ul id=\"lista\"></ul>\n<script>\n// Resposta simulada da API (não remova): funciona sem rede.\nwindow.fetch = function () {\n  return Promise.resolve({ ok: true, json: function () {\n    return Promise.resolve({ cursos: [\"HTML Essencial\", \"CSS Moderno\", \"JavaScript na Prática\"] });\n  } });\n};\n</script>\n<script>\n// TODO: busque os cursos e renderize a lista\n</script>",
  "solution": "<p id=\"status\" role=\"status\"></p>\n<ul id=\"lista\"></ul>\n<script>\n// Resposta simulada da API (não remova): funciona sem rede.\nwindow.fetch = function () {\n  return Promise.resolve({ ok: true, json: function () {\n    return Promise.resolve({ cursos: [\"HTML Essencial\", \"CSS Moderno\", \"JavaScript na Prática\"] });\n  } });\n};\n</script>\n<script>\nasync function carregarCursos() {\n  const status = document.querySelector(\"#status\");\n  const lista = document.querySelector(\"#lista\");\n  status.textContent = \"Carregando...\";\n  try {\n    const resposta = await fetch(\"/api/cursos\");\n    if (!resposta.ok) throw new Error(\"Falha na API\");\n    const dado = await resposta.json();\n    dado.cursos.forEach(nome => {\n      const item = document.createElement(\"li\");\n      item.textContent = nome;\n      lista.append(item);\n    });\n    status.textContent = \"\";\n  } catch (erro) {\n    status.textContent = \"Não foi possível carregar os cursos.\";\n  }\n}\ncarregarCursos();\n</script>",
  "tests": [
   {
    "label": "Lista os 3 cursos recebidos",
    "check": {
     "kind": "count",
     "selector": "#lista li",
     "equals": 3
    }
   },
   {
    "label": "Mostra o curso de JavaScript",
    "check": {
     "kind": "text",
     "selector": "#lista",
     "includes": "JavaScript na Prática"
    }
   },
   {
    "label": "Usa fetch com await",
    "check": {
     "kind": "code",
     "includes": "await fetch"
    }
   },
   {
    "label": "Trata erros com try/catch",
    "check": {
     "kind": "code",
     "includes": "catch"
    }
   },
   {
    "label": "Prevê o estado de carregamento",
    "check": {
     "kind": "code",
     "includes": "Carregando..."
    }
   }
  ]
 },
 {
  "id": "js-error-boundary",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Avançado",
  "title": "Tratamento de falhas",
  "description": "Crie uma interface resiliente para uma consulta que pode falhar.",
  "goal": "Usando o fetch simulado (falha na 1ª chamada, funciona na 2ª): ao carregar, mostre em #saida \"Algo deu errado. Tente novamente.\" e exiba o botão #tentar. Ao clicar em #tentar, busque de novo e mostre a mensagem recebida.",
  "points": 60,
  "apostilaSlug": "javascript-69",
  "hints": [
   "Envolva o fetch em try/catch dentro de uma função reutilizável.",
   "No catch, mostre o erro e revele o botão #tentar (hidden = false).",
   "O clique em #tentar chama a mesma função de novo."
  ],
  "solutionNote": "Erro com botão de tentar novamente que repete a consulta.",
  "starterCode": "<p id=\"saida\" role=\"status\">Carregando...</p>\n<button id=\"tentar\" type=\"button\" hidden>Tentar novamente</button>\n<script>\n// API simulada: falha na primeira chamada e funciona na segunda (não remova).\nlet tentativasApi = 0;\nwindow.fetch = function () {\n  tentativasApi++;\n  if (tentativasApi === 1) return Promise.reject(new Error(\"Sem conexão\"));\n  return Promise.resolve({ ok: true, json: function () {\n    return Promise.resolve({ mensagem: \"Dados carregados com sucesso!\" });\n  } });\n};\n</script>\n<script>\n// TODO: trate a falha e permita tentar de novo\n</script>",
  "solution": "<p id=\"saida\" role=\"status\">Carregando...</p>\n<button id=\"tentar\" type=\"button\" hidden>Tentar novamente</button>\n<script>\n// API simulada: falha na primeira chamada e funciona na segunda (não remova).\nlet tentativasApi = 0;\nwindow.fetch = function () {\n  tentativasApi++;\n  if (tentativasApi === 1) return Promise.reject(new Error(\"Sem conexão\"));\n  return Promise.resolve({ ok: true, json: function () {\n    return Promise.resolve({ mensagem: \"Dados carregados com sucesso!\" });\n  } });\n};\n</script>\n<script>\nconst saida = document.querySelector(\"#saida\");\nconst tentar = document.querySelector(\"#tentar\");\nasync function carregar() {\n  saida.textContent = \"Carregando...\";\n  try {\n    const resposta = await fetch(\"/api/dados\");\n    if (!resposta.ok) throw new Error(\"Falha na API\");\n    const dado = await resposta.json();\n    saida.textContent = dado.mensagem;\n    tentar.hidden = true;\n  } catch (erro) {\n    saida.textContent = \"Algo deu errado. Tente novamente.\";\n    tentar.hidden = false;\n  }\n}\ntentar.addEventListener(\"click\", carregar);\ncarregar();\n</script>",
  "tests": [
   {
    "label": "A primeira falha mostra a mensagem de erro",
    "check": {
     "kind": "text",
     "selector": "#saida",
     "includes": "Algo deu errado"
    }
   },
   {
    "label": "Trata a falha com try/catch",
    "check": {
     "kind": "code",
     "includes": "catch"
    }
   },
   {
    "label": "Revela o botão de tentar novamente",
    "check": {
     "kind": "code",
     "includes": "tentar.hidden = false"
    }
   },
   {
    "label": "Tentar novamente carrega os dados",
    "check": {
     "kind": "clickText",
     "click": "#tentar",
     "selector": "#saida",
     "includes": "Dados carregados com sucesso!"
    }
   }
  ]
 },
 {
  "id": "exam-js-logic",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Variáveis, funções e condições",
  "description": "Pratique const, função, if/else e comparação estrita.",
  "goal": "Declare a função global function avaliar(nota) que devolve \"Aprovado\" para nota maior ou igual a 7 e \"Revise os estudos\" abaixo disso; mostre avaliar(8) em #resultado.",
  "points": 40,
  "apostilaSlug": "javascript-95",
  "hints": [
   "Compare com nota >= 7.",
   "Devolva os textos exatos com return.",
   "O ternário resolve em uma linha."
  ],
  "solutionNote": "avaliar decide entre aprovado e revisão a partir do corte 7.",
  "starterCode": "<p id=\"resultado\"></p>\n<script>\nfunction avaliar(nota) {\n  // TODO: devolva o resultado da avaliação\n  return \"\";\n}\ndocument.querySelector(\"#resultado\").textContent = avaliar(8);\n</script>",
  "solution": "<p id=\"resultado\"></p>\n<script>\nfunction avaliar(nota) {\n  return nota >= 7 ? \"Aprovado\" : \"Revise os estudos\";\n}\ndocument.querySelector(\"#resultado\").textContent = avaliar(8);\n</script>",
  "tests": [
   {
    "label": "avaliar(8) devolve \"Aprovado\"",
    "check": {
     "kind": "fn",
     "name": "avaliar",
     "args": [
      8
     ],
     "expected": "Aprovado"
    }
   },
   {
    "label": "avaliar(7) devolve \"Aprovado\" (limite)",
    "check": {
     "kind": "fn",
     "name": "avaliar",
     "args": [
      7
     ],
     "expected": "Aprovado"
    }
   },
   {
    "label": "avaliar(6.9) devolve \"Revise os estudos\"",
    "check": {
     "kind": "fn",
     "name": "avaliar",
     "args": [
      6.9
     ],
     "expected": "Revise os estudos"
    }
   },
   {
    "label": "Mostra o resultado na página",
    "check": {
     "kind": "text",
     "selector": "#resultado",
     "includes": "Aprovado"
    }
   }
  ]
 },
 {
  "id": "exam-js-arrays",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Arrays, map e filter",
  "description": "Use arrays e métodos modernos para organizar dados.",
  "goal": "Declare a função global function filtrarLongas(itens) que devolve só os itens com mais de 3 letras, e renderize filtrarLongas([\"HTML\", \"CSS\", \"JavaScript\"]) como <li> em #lista.",
  "points": 40,
  "apostilaSlug": "javascript-96",
  "hints": [
   "filter mantém itens com item.length > 3.",
   "Renderize o resultado com forEach e createElement.",
   "CSS tem 3 letras: fica de fora."
  ],
  "solutionNote": "filter por tamanho e renderização da lista filtrada.",
  "starterCode": "<ul id=\"lista\"></ul>\n<script>\nfunction filtrarLongas(itens) {\n  // TODO: devolva os itens com mais de 3 letras\n  return [];\n}\n// TODO: renderize o resultado em #lista\n</script>",
  "solution": "<ul id=\"lista\"></ul>\n<script>\nfunction filtrarLongas(itens) {\n  return itens.filter(item => item.length > 3);\n}\nconst lista = document.querySelector(\"#lista\");\nfiltrarLongas([\"HTML\", \"CSS\", \"JavaScript\"]).forEach(item => {\n  const linha = document.createElement(\"li\");\n  linha.textContent = item;\n  lista.append(linha);\n});\n</script>",
  "tests": [
   {
    "label": "Filtra itens com mais de 3 letras",
    "check": {
     "kind": "fn",
     "name": "filtrarLongas",
     "args": [
      [
       "HTML",
       "CSS",
       "JavaScript"
      ]
     ],
     "expected": [
      "HTML",
      "JavaScript"
     ]
    }
   },
   {
    "label": "Nenhum item longo devolve []",
    "check": {
     "kind": "fn",
     "name": "filtrarLongas",
     "args": [
      [
       "CSS",
       "Git"
      ]
     ],
     "expected": []
    }
   },
   {
    "label": "Renderiza os 2 itens filtrados",
    "check": {
     "kind": "count",
     "selector": "#lista li",
     "equals": 2
    }
   },
   {
    "label": "A lista mostra JavaScript",
    "check": {
     "kind": "text",
     "selector": "#lista",
     "includes": "JavaScript"
    }
   }
  ]
 },
 {
  "id": "exam-js-dom",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Preparação para prova",
  "title": "DOM e evento de clique",
  "description": "Treine querySelector, addEventListener e textContent.",
  "goal": "Ao clicar em #praticar, troque o texto de #status para \"Exercício concluído!\" sem recarregar a página.",
  "points": 40,
  "apostilaSlug": "javascript-97",
  "hints": [
   "Pegue o botão com querySelector(\"#praticar\").",
   "Ouça o clique com addEventListener.",
   "Atualize o textContent de #status."
  ],
  "solutionNote": "Clique atualiza o status via textContent.",
  "starterCode": "<button id=\"praticar\">Praticar agora</button>\n<p id=\"status\">Pronto para começar.</p>\n<script>\n// TODO: reaja ao clique\n</script>",
  "solution": "<button id=\"praticar\">Praticar agora</button>\n<p id=\"status\">Pronto para começar.</p>\n<script>\ndocument.querySelector(\"#praticar\").addEventListener(\"click\", () => {\n  document.querySelector(\"#status\").textContent = \"Exercício concluído!\";\n});\n</script>",
  "tests": [
   {
    "label": "Status inicial de prontidão",
    "check": {
     "kind": "text",
     "selector": "#status",
     "includes": "Pronto para começar"
    }
   },
   {
    "label": "Usa querySelector",
    "check": {
     "kind": "code",
     "includes": "querySelector"
    }
   },
   {
    "label": "Usa addEventListener",
    "check": {
     "kind": "code",
     "includes": "addEventListener"
    }
   },
   {
    "label": "Clicar conclui o exercício",
    "check": {
     "kind": "clickText",
     "click": "#praticar",
     "selector": "#status",
     "includes": "Exercício concluído!"
    }
   }
  ]
 },
 {
  "id": "exam-js-json",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Preparação para prova",
  "title": "JSON e persistência",
  "description": "Pratique JSON.stringify, JSON.parse e LocalStorage.",
  "goal": "Salve { trilha: \"JavaScript\", progresso: 25 } na chave \"estudo\" do localStorage com JSON.stringify, leia de volta com JSON.parse e mostre \"JavaScript: 25%\" em #preferencia.",
  "points": 40,
  "apostilaSlug": "javascript-43",
  "hints": [
   "Guarde o texto: localStorage.setItem(\"estudo\", JSON.stringify(dados)).",
   "Leia e converta: JSON.parse(localStorage.getItem(\"estudo\")).",
   "Monte o texto com trilha e progresso lidos."
  ],
  "solutionNote": "Serializa, persiste, relê e exibe a preferência salva.",
  "starterCode": "<p id=\"preferencia\"></p>\n<script>\nconst dados = { trilha: \"JavaScript\", progresso: 25 };\n// TODO: salve, leia de volta e mostre em #preferencia\n</script>",
  "solution": "<p id=\"preferencia\"></p>\n<script>\nconst dados = { trilha: \"JavaScript\", progresso: 25 };\nlocalStorage.setItem(\"estudo\", JSON.stringify(dados));\nconst salvo = JSON.parse(localStorage.getItem(\"estudo\"));\ndocument.querySelector(\"#preferencia\").textContent =\n  salvo.trilha + \": \" + salvo.progresso + \"%\";\n</script>",
  "tests": [
   {
    "label": "Mostra a preferência relida",
    "check": {
     "kind": "text",
     "selector": "#preferencia",
     "includes": "JavaScript: 25%"
    }
   },
   {
    "label": "Salva o JSON na chave \"estudo\"",
    "check": {
     "kind": "storage",
     "key": "estudo",
     "includes": "JavaScript"
    }
   },
   {
    "label": "Usa JSON.stringify",
    "check": {
     "kind": "code",
     "includes": "JSON.stringify"
    }
   },
   {
    "label": "Usa JSON.parse",
    "check": {
     "kind": "code",
     "includes": "JSON.parse"
    }
   }
  ]
 },
 {
  "id": "exam-js-fetch",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Fetch e tratamento de erro",
  "description": "Monte a estrutura segura de carregamento, sucesso e falha.",
  "goal": "Usando o fetch simulado do scaffold, busque \"/api/tarefa\" com async/await dentro de try/catch e mostre o title recebido em #saida. Se falhar, mostre \"Não foi possível carregar os dados.\".",
  "points": 40,
  "apostilaSlug": "javascript-98",
  "hints": [
   "A função precisa ser async para usar await.",
   "Converta a resposta com await resposta.json().",
   "O catch mostra a mensagem de falha."
  ],
  "solutionNote": "Fetch assíncrono com try/catch exibe o título recebido.",
  "starterCode": "<p id=\"saida\">Carregando...</p>\n<script>\n// Resposta simulada da API (não remova): funciona sem rede.\nwindow.fetch = function () {\n  return Promise.resolve({ ok: true, json: function () {\n    return Promise.resolve({ title: \"Estudar JavaScript\" });\n  } });\n};\n</script>\n<script>\n// TODO: busque a tarefa e mostre o título\n</script>",
  "solution": "<p id=\"saida\">Carregando...</p>\n<script>\n// Resposta simulada da API (não remova): funciona sem rede.\nwindow.fetch = function () {\n  return Promise.resolve({ ok: true, json: function () {\n    return Promise.resolve({ title: \"Estudar JavaScript\" });\n  } });\n};\n</script>\n<script>\nasync function carregar() {\n  try {\n    const resposta = await fetch(\"/api/tarefa\");\n    const dado = await resposta.json();\n    document.querySelector(\"#saida\").textContent = dado.title;\n  } catch (erro) {\n    document.querySelector(\"#saida\").textContent = \"Não foi possível carregar os dados.\";\n  }\n}\ncarregar();\n</script>",
  "tests": [
   {
    "label": "Mostra o título recebido da API",
    "check": {
     "kind": "text",
     "selector": "#saida",
     "includes": "Estudar JavaScript"
    }
   },
   {
    "label": "Usa await fetch",
    "check": {
     "kind": "code",
     "includes": "await fetch"
    }
   },
   {
    "label": "Trata erros com try/catch",
    "check": {
     "kind": "code",
     "includes": "catch"
    }
   }
  ]
 },
 {
  "id": "exam-js-errors",
  "technology": "JAVASCRIPT",
  "type": "code",
  "level": "Preparação para prova",
  "title": "Tratamento de erros",
  "description": "Use try/catch para transformar uma falha em mensagem útil.",
  "goal": "Declare a função global function lerNome(entrada) que faz JSON.parse da entrada e devolve o nome; se o JSON for inválido ou não tiver nome, devolva \"Dados inválidos. Revise o formato JSON.\". Mostre lerNome(\"{invalido}\") em #aviso.",
  "points": 40,
  "apostilaSlug": "javascript-44",
  "hints": [
   "Envolva o JSON.parse em try/catch.",
   "No catch, devolva a mensagem de dados inválidos.",
   "Confira se dados.nome existe antes de devolver."
  ],
  "solutionNote": "try/catch converte JSON inválido em mensagem amigável.",
  "starterCode": "<p id=\"aviso\"></p>\n<script>\nfunction lerNome(entrada) {\n  // TODO: leia o nome com segurança\n  return \"\";\n}\ndocument.querySelector(\"#aviso\").textContent = lerNome(\"{invalido}\");\n</script>",
  "solution": "<p id=\"aviso\"></p>\n<script>\nfunction lerNome(entrada) {\n  try {\n    const dados = JSON.parse(entrada);\n    return dados.nome || \"Dados inválidos. Revise o formato JSON.\";\n  } catch (erro) {\n    return \"Dados inválidos. Revise o formato JSON.\";\n  }\n}\ndocument.querySelector(\"#aviso\").textContent = lerNome(\"{invalido}\");\n</script>",
  "tests": [
   {
    "label": "JSON válido devolve o nome",
    "check": {
     "kind": "fn",
     "name": "lerNome",
     "args": [
      "{\"nome\":\"Ana\"}"
     ],
     "expected": "Ana"
    }
   },
   {
    "label": "JSON inválido devolve o aviso",
    "check": {
     "kind": "fn",
     "name": "lerNome",
     "args": [
      "{invalido}"
     ],
     "expected": "Dados inválidos. Revise o formato JSON."
    }
   },
   {
    "label": "JSON sem nome devolve o aviso",
    "check": {
     "kind": "fn",
     "name": "lerNome",
     "args": [
      "{\"idade\":20}"
     ],
     "expected": "Dados inválidos. Revise o formato JSON."
    }
   },
   {
    "label": "Mostra o aviso na página",
    "check": {
     "kind": "text",
     "selector": "#aviso",
     "includes": "Dados inválidos"
    }
   }
  ]
 }
];
