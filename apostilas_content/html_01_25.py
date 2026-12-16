# JL Code — Apostilas de HTML, aulas 1 a 25
LESSONS = [
{
"number": 1,
"title": "O que é HTML",
"objective": "Ao final desta aula, você saberá explicar o que é HTML, para que ele serve na construção de páginas e como uma tag marca o significado de cada parte do conteúdo. Você também criará e abrirá sua primeira página no navegador.",
"explanation": [
"HTML é a sigla de HyperText Markup Language, ou linguagem de marcação de hipertexto. Ela não é uma linguagem de programação: não faz contas, não toma decisões e não guarda dados. O trabalho do HTML é descrever a estrutura e o significado do conteúdo de uma página, indicando o que é um título, o que é um parágrafo, o que é um link e o que é uma imagem. Pense num jornal impresso: antes de escolher fontes e cores, alguém decide qual texto é a manchete, qual é o corpo da notícia e qual é a legenda da foto. É exatamente esse tipo de decisão que o HTML registra.",
"A marcação é feita com tags, palavras entre sinais de menor e maior, como <p> para parágrafo. A maioria das tags trabalha em pares: uma tag de abertura, o conteúdo e uma tag de fechamento com barra, como em <p>Olá, mundo!</p>. Esse conjunto completo se chama elemento. Algumas tags não envolvem conteúdo e por isso não têm fechamento, como a tag de imagem, que veremos adiante. Quando o navegador lê o arquivo, ele transforma cada elemento numa peça da página e decide como exibi-la, usando também as regras de estilo quando elas existem.",
"Uma página da web é resultado do trabalho de três tecnologias que se complementam. O HTML cuida da estrutura e do significado; o CSS cuida da aparência, como cores, tamanhos e espaçamentos; e o JavaScript cuida do comportamento, como reagir a cliques e atualizar informações sem recarregar a página. Separar essas responsabilidades deixa o código mais fácil de manter: se você quer mudar a cor de todos os títulos, altera o CSS, sem tocar no conteúdo. Nesta trilha, o foco é dominar bem a primeira camada, porque uma estrutura bem feita facilita tudo o que vem depois.",
"Escrever HTML é escrever um arquivo de texto comum, salvo com a extensão .html, que qualquer navegador sabe abrir. Não é preciso instalar programas pesados: um editor de texto simples já resolve, embora editores voltados para código ajudem com cores e indentação. O ciclo de trabalho é curto e gratificante: você escreve, salva, atualiza a página no navegador e vê o resultado na hora. Errar faz parte do processo, pois o navegador é tolerante e tenta exibir algo mesmo quando há falhas; por isso, aprender a conferir o próprio código com atenção é uma habilidade tão importante quanto conhecer as tags.",
],
"code": '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>Minha primeira página</title>
</head>
<body>
  <h1>Olá, mundo!</h1>
  <p>Esta é a minha primeira página feita com HTML.</p>
</body>
</html>''',
"code_explanation": [
"`<!DOCTYPE html>` — avisa ao navegador que o documento segue o padrão HTML atual; fica sempre na primeira linha.",
"`<html lang=\"pt-BR\">` — abre o elemento raiz que envolve tudo e declara que o idioma da página é português do Brasil.",
"`<head>` — guarda informações sobre a página, como o título da aba, que não aparecem no corpo visível.",
"`<title>Minha primeira página</title>` — define o texto exibido na aba do navegador e nos resultados de busca.",
"`<body>` — delimita tudo o que aparece na tela para quem visita a página.",
"`<h1>Olá, mundo!</h1>` — marca o título principal, o texto de maior importância da página.",
"`<p>...</p>` — marca um parágrafo de texto comum, abaixo do título.",
],
"example2_title": "Aplicando numa página de uma padaria",
"example2_context": "Imagine que a Padaria Trigo Dourado quer uma página simples para divulgar o pão de fermentação natural. Mesmo sem nenhum estilo visual, o HTML já organiza a informação: um título com o nome do produto e parágrafos com a descrição e o horário de funcionamento.",
"code2": '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>Padaria Trigo Dourado</title>
</head>
<body>
  <h1>Pão de fermentação natural</h1>
  <p>Assado todas as manhãs, com farinha orgânica e crosta crocante.</p>
  <p>Aberto de segunda a sábado, das 6h às 19h.</p>
</body>
</html>''',
"example2_explanation": "A estrutura é a mesma do primeiro exemplo, mas o conteúdo muda completamente: o título da aba vira o nome da padaria, o <h1> apresenta o produto em destaque e cada informação ganha seu próprio parágrafo. Isso mostra que o HTML é um molde de significado reutilizável; quem muda é o conteúdo que colocamos dentro de cada elemento, e é por isso que aprender as tags uma única vez serve para construir qualquer tipo de página.",
"hands_on": [
"Crie uma pasta chamada meus-estudos e, dentro dela, um arquivo chamado index.html usando seu editor de texto.",
"Digite o código do primeiro exemplo exatamente como está, sem copiar e colar, para acostumar os dedos com as tags.",
"Salve o arquivo e abra-o no navegador com dois cliques; observe o título grande e o parágrafo abaixo dele.",
"Volte ao editor, troque o texto do <h1> pelo seu nome e o parágrafo por uma frase sobre você; salve e atualize a página.",
"Adicione um segundo parágrafo com a cidade onde você mora e confira se ele aparece abaixo do primeiro.",
"Apague propositalmente a tag de fechamento </p> de um parágrafo, salve, atualize e observe como o navegador tenta se recuperar do erro; depois corrija.",
],
"exercise": "Crie uma página chamada sobre-mim.html com título de aba 'Sobre mim', um <h1> com seu nome, um parágrafo contando o que você faz ou estuda e outro parágrafo dizendo o que você quer construir com HTML. A página deve abrir no navegador sem mostrar nenhuma tag como texto visível.",
"solution_code": '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>Sobre mim</title>
</head>
<body>
  <h1>Marina Souza</h1>
  <p>Sou estudante de administração e adoro organizar planilhas e processos.</p>
  <p>Quero construir um site para divulgar os bolos caseiros da minha família.</p>
</body>
</html>''',
"solution_explanation": "A solução segue o esqueleto mínimo completo: declaração do tipo de documento, idioma declarado, título de aba coerente com o conteúdo e corpo com um único título principal seguido de dois parágrafos. O critério de acerto é abrir o arquivo e ver apenas o nome em destaque e os dois textos, sem tags aparecendo na tela e sem o navegador precisar adivinhar a estrutura.",
"challenge": "Pesquise por conta própria o que fazem as tags <strong> e <em> e use uma delas numa palavra importante do segundo parágrafo. Guarde a dúvida que surgir, porque a aula 6 aprofunda esse tema.",
"common_error": "Um erro clássico de quem começa é esquecer a barra na tag de fechamento, escrevendo <p>texto<p> em vez de <p>texto</p>. O navegador até exibe o texto, mas cria parágrafos vazios e a estrutura fica confusa para leitores de tela e para o CSS futuro. Para diagnosticar, leia cada linha procurando pares: toda tag que abre e envolve conteúdo precisa da sua correspondente com barra. Editores de código ajudam destacando a tag parceira quando você clica numa delas.",
"quiz": [
{"question": "O HTML é uma linguagem de programação?", "answer": "Não. É uma linguagem de marcação.", "explanation": "O HTML descreve estrutura e significado do conteúdo; quem executa lógica e cálculos na página é o JavaScript."},
{"question": "Qual é a diferença entre <p> e </p>?", "answer": "<p> abre o parágrafo e </p> fecha o parágrafo.", "explanation": "A barra logo depois do sinal de menor indica fechamento; o conteúdo fica entre as duas tags."},
{"question": "Qual tecnologia cuida das cores e dos espaçamentos da página?", "answer": "O CSS.", "explanation": "HTML estrutura, CSS apresenta e JavaScript dá comportamento; separar as três camadas facilita a manutenção."},
],
"summary": "Você aprendeu que o HTML marca o significado do conteúdo com tags que, em geral, trabalham em pares de abertura e fechamento. Viu o esqueleto mínimo de uma página, com head para informações sobre o documento e body para o que aparece na tela. Também entendeu a divisão de trabalho entre HTML, CSS e JavaScript e praticou o ciclo de escrever, salvar e atualizar no navegador.",
"next_bridge": "Na próxima aula, vamos dissecar esse esqueleto peça por peça, entendendo o papel do doctype, do elemento html e da divisão entre head e body para você nunca mais decorar a estrutura sem saber o porquê.",
},
{
"number": 2,
"title": "Estrutura de um documento HTML",
"objective": "Ao final desta aula, você saberá montar de cabeça o esqueleto completo de um documento HTML e explicar a função de cada parte: doctype, html, head e body. Você também reconhecerá documentos malformados e saberá corrigi-los.",
"explanation": [
"Todo documento HTML bem construído segue a mesma espinha dorsal, e dominá-la evita uma série de comportamentos estranhos do navegador. A primeira linha é sempre <!DOCTYPE html>, uma declaração que não é uma tag, mas um aviso de que o arquivo segue o padrão moderno do HTML. Sem ela, alguns navegadores entram num modo de compatibilidade antigo, chamado quirks mode, no qual regras de layout mudam e a página pode ficar desalinhada sem motivo aparente. É uma linha curta que compra previsibilidade.",
"Depois do doctype vem o elemento <html>, a raiz que envolve absolutamente tudo. Nele costumamos declarar o atributo lang, que informa o idioma principal do conteúdo, algo essencial para leitores de tela pronunciarem o texto corretamente e para mecanismos de busca entenderem o público da página. Dentro do <html> existem exatamente dois filhos diretos: o <head>, com informações sobre o documento, e o <body>, com o conteúdo visível. Qualquer elemento fora dessa ordem ou solto entre os dois é sinal de documento malformado.",
"O <head> funciona como a ficha catalográfica da página: guarda o título da aba, a codificação de caracteres, descrições para buscadores e referências a arquivos de estilo. Nada do que está nele é desenhado na área principal da tela, mas ele influencia diretamente como a página é encontrada, compartilhada e interpretada. Já o <body> é o palco: títulos, parágrafos, imagens, listas, links e formulários vivem dentro dele, na ordem em que devem ser lidos. Misturar os papéis, como colocar um parágrafo dentro do head, faz o navegador mover elementos por conta própria, gerando resultados difíceis de prever.",
"Além da ordem, importa o aninhamento correto: quem abre por último, fecha primeiro, como bonecas russas. Escrever <p>Texto <strong>importante</p></strong> cruza as tags e obriga o navegador a adivinhar sua intenção. A indentação, aqueles espaços no início das linhas, não muda o resultado visual, mas revela a hierarquia para quem lê o código e torna erros de fechamento muito mais visíveis. Adotar o hábito de indentar dois espaços por nível desde o início paga dividendos em todos os projetos futuros.",
],
"code": '''<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8">
    <title>Estrutura da página</title>
  </head>
  <body>
    <h1>Um título dentro do body</h1>
    <p>Um parágrafo também dentro do body, onde o conteúdo visível mora.</p>
  </body>
</html>''',
"code_explanation": [
"`<!DOCTYPE html>` — primeira linha, declara o padrão moderno e evita o modo de compatibilidade antigo.",
"`<html lang=\"pt-BR\">` — elemento raiz; o atributo lang declara o idioma português do Brasil.",
"`<head>` — seção de informações sobre o documento, sem conteúdo visível direto.",
"`<meta charset=\"utf-8\">` — define a codificação que permite acentos e cedilha sem caracteres quebrados.",
"`<title>Estrutura da página</title>` — texto da aba do navegador e dos resultados de busca.",
"`<body>` — seção do conteúdo que aparece na tela, onde títulos e parágrafos vivem.",
"Os fechamentos `</body>` e `</html>` encerram o documento na ordem inversa da abertura.",
],
"example2_title": "Aplicando numa página de um consultório",
"example2_context": "Um consultório de fisioterapia precisa de uma página institucional simples. Repare como o esqueleto é idêntico ao do exemplo anterior; apenas o título e o conteúdo do corpo mudam para refletir o negócio.",
"code2": '''<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8">
    <title>Clínica Movimento — Fisioterapia</title>
  </head>
  <body>
    <h1>Clínica Movimento</h1>
    <p>Reabilitação esportiva e pilates clínico no centro da cidade.</p>
    <p>Agende sua avaliação pelo telefone (11) 4002-8922.</p>
  </body>
</html>''',
"example2_explanation": "O que muda é só o conteúdo: o título da aba passa a identificar a clínica, o <h1> traz o nome do negócio e os parágrafos apresentam serviços e contato. A lição é que o esqueleto do documento é um molde fixo e confiável; você o escreve uma vez por página e concentra sua energia no conteúdo do body e nos metadados do head, em vez de reinventar a estrutura a cada arquivo.",
"hands_on": [
"Crie um arquivo chamado estrutura.html e digite o esqueleto completo da aula, com indentação de dois espaços por nível.",
"Abra o arquivo no navegador e confirme que o título da aba mostra 'Estrutura da página'.",
"Remova a linha do doctype, salve e atualize; depois abra as ferramentas de desenvolvedor e procure o modo de renderização para ver a diferença.",
"Mova o parágrafo para dentro do <head>, salve, atualize e observe como o navegador reorganiza a página por conta própria.",
"Desfaça a alteração, devolvendo o parágrafo ao body, e confira se a página voltou ao normal.",
"Troque o valor de lang para en, salve e note que nada muda visualmente; volte para pt-BR, pois o atributo serve a tecnologias assistivas e buscadores.",
],
"exercise": "Escreva do zero, sem consultar o exemplo, um documento completo para uma página de receitas: doctype, html com lang pt-BR, head com charset e título 'Receitas da Vó Lúcia', e body com um <h1> e dois parágrafos. Confira o aninhamento e a indentação antes de abrir no navegador.",
"solution_code": '''<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8">
    <title>Receitas da Vó Lúcia</title>
  </head>
  <body>
    <h1>Receitas da Vó Lúcia</h1>
    <p>Pratos de família testados e aprovados há três gerações.</p>
    <p>Toda semana, uma receita nova com ingredientes simples.</p>
  </body>
</html>''',
"solution_explanation": "A solução acerta quando as quatro peças aparecem na ordem certa e cada fechamento corresponde à sua abertura, sem cruzamentos. O título da aba identifica a página, o charset garante os acentos de 'Vó Lúcia' e o conteúdo visível está todo dentro do body. Se algum acento aparecer quebrado, o problema quase certamente está na ausência ou posição tardia do meta charset.",
"challenge": "Crie uma segunda página, contato.html, com o mesmo esqueleto e conteúdo de contato da clínica ou da vó Lúcia. Perceba quanto do trabalho foi repetir a estrutura e pense em como um modelo reutilizável economizaria tempo num site com dezenas de páginas.",
"common_error": "O erro mais comum nesta etapa é colocar conteúdo visível dentro do <head> ou esquecer de fechar o <body> e o <html>. Como o navegador é tolerante, a página pode até parecer normal, mas a estrutura real vira uma adivinhação do navegador, que pode diferir entre Chrome, Firefox e Safari. Para diagnosticar, conte aberturas e fechamentos de html, head e body: deve haver exatamente um de cada, na ordem doctype, html, head, body. Validadores on-line também apontam esse tipo de falha em segundos.",
"quiz": [
{"question": "Para que serve a linha <!DOCTYPE html>?", "answer": "Declarar que o documento segue o padrão HTML moderno.", "explanation": "Sem ela, navegadores podem entrar no modo de compatibilidade antigo e alterar regras de layout."},
{"question": "Quais são os dois filhos diretos do elemento <html>?", "answer": "<head> e <body>, nessa ordem.", "explanation": "O head guarda informações sobre o documento e o body guarda o conteúdo visível."},
{"question": "O que significa aninhar tags corretamente?", "answer": "Fechar primeiro a tag que foi aberta por último.", "explanation": "Como bonecas russas: <p><strong>texto</strong></p> está correto; cruzar os fechamentos gera adivinhação do navegador."},
],
"summary": "Você dominou o esqueleto de um documento HTML: doctype na primeira linha, elemento html com idioma declarado, head para metadados e body para o conteúdo visível. Aprendeu que aninhamento e indentação corretos tornam o código previsível e fácil de revisar. Esse molde será a base de todas as páginas das próximas aulas.",
"next_bridge": "Na próxima aula, vamos abrir o <head> e entender cada metadado essencial, começando pelo charset e pelo título, que decidem como sua página aparece em abas, buscas e compartilhamentos.",
},
{
"number": 3,
"title": "A seção head: título e metadados essenciais",
"objective": "Ao final desta aula, você saberá montar um head completo e correto, com charset, viewport, título e descrição. Você entenderá como cada metadado afeta acentos, exibição no celular e a forma como a página aparece nas buscas.",
"explanation": [
"O <head> é a parte do documento que conversa com máquinas: navegador, buscadores, redes sociais e tecnologias assistivas. O primeiro metadado a declarar é o charset, com <meta charset=\"utf-8\">, que diz ao navegador como transformar os bytes do arquivo em caracteres. O UTF-8 cobre praticamente todos os alfabetos e símbolos, incluindo nossos acentos, cedilha e o sinal de travessão. Ele deve aparecer bem no início do head, idealmente na primeira linha, porque o navegador precisa dessa informação antes de interpretar o restante do texto; declarar tarde demais pode gerar aqueles caracteres quebrados do tipo 'pÃ¡gina'.",
"O segundo metadado essencial é o viewport, responsável pela adaptação ao celular: <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">. Sem ele, o navegador móvel finge que a tela tem cerca de 980 pixels de largura, encolhe a página inteira e obriga a pessoa a dar zoom para ler. Com ele, a largura da página acompanha a largura real do aparelho e o texto nasce legível. Quase todo site moderno inclui essa linha, e esquecê-la é um dos motivos mais frequentes de uma página 'quebrada no celular' mesmo com o restante do código correto.",
"O elemento <title> define o nome oficial da página: aparece na aba do navegador, no histórico, nos favoritos e como título clicável nos resultados de busca. Um bom título é curto, descritivo e único por página, geralmente combinando o assunto da página e o nome do site, como 'Cardápio — Padaria Trigo Dourado'. Títulos genéricos como 'Página inicial' ou repetidos em todo o site prejudicam tanto quem navega com várias abas abertas quanto o posicionamento nas buscas, porque o buscador usa esse texto para entender do que a página trata.",
"Por fim, a meta description resume a página em uma ou duas frases: <meta name=\"description\" content=\"...\">. Ela não aparece na página em si, mas costuma ser exibida abaixo do título nos resultados de busca, funcionando como um convite ao clique. Uma descrição bem escrita, com até cerca de 155 caracteres, aumenta a chance de a pessoa escolher seu resultado entre os concorrentes. Repare que meta é uma tag vazia: ela não envolve conteúdo, apenas carrega informações nos atributos name e content, e por isso não tem tag de fechamento.",
],
"code": '''<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Cardápio — Padaria Trigo Dourado</title>
    <meta name="description" content="Conheça pães, bolos e salgados da Padaria Trigo Dourado, com preços e horários de funcionamento.">
  </head>
  <body>
    <h1>Nosso cardápio</h1>
    <p>Pães de fermentação natural, bolos caseiros e salgados assados na hora.</p>
  </body>
</html>''',
"code_explanation": [
"`<meta charset=\"utf-8\">` — primeira linha do head, garante acentos e cedilha corretos em todo o documento.",
"`<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">` — faz a página acompanhar a largura real do celular, sem zoom forçado.",
"`<title>Cardápio — Padaria Trigo Dourado</title>` — nome da aba e título clicável na busca, combinando assunto e marca.",
"`<meta name=\"description\" content=\"...\">` — resumo que costuma aparecer sob o título nos resultados de busca.",
"`<h1>Nosso cardápio</h1>` — título visível da página, que complementa o título da aba sem precisar ser idêntico.",
"Note que as tags meta não têm fechamento: toda a informação vai nos atributos.",
],
"example2_title": "Aplicando numa página de um curso de violão",
"example2_context": "Uma escola de música quer divulgar o curso de violão para iniciantes. O head precisa atrair cliques na busca e funcionar bem no celular, onde a maioria dos interessados vai abrir a página.",
"code2": '''<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Curso de Violão para Iniciantes — Escola Som Livre</title>
    <meta name="description" content="Aprenda violão do zero em 12 semanas, com aulas presenciais e material incluso. Primeira aula gratuita.">
  </head>
  <body>
    <h1>Violão para iniciantes</h1>
    <p>Do primeiro acorde à sua primeira música completa, em turmas pequenas.</p>
  </body>
</html>''',
"example2_explanation": "Os metadados foram escritos pensando em quem procura: o título traz o termo que a pessoa digitaria na busca, 'curso de violão para iniciantes', seguido do nome da escola; a descrição destaca duração, formato e o benefício da aula gratuita, tudo em uma frase. O viewport garante leitura confortável no celular e o charset protege os acentos de 'violão' e 'música'. O corpo da página continua simples, mas o head já trabalha pela divulgação.",
"hands_on": [
"Abra o arquivo estrutura.html da aula anterior e adicione a linha do viewport logo depois do charset.",
"Acrescente uma meta description resumindo a página em uma frase de até 155 caracteres e salve.",
"Abra a página no navegador e passe o mouse sobre a aba para ver o título completo aparecer.",
"Apague temporariamente a linha do charset, salve, atualize e observe como os acentos podem quebrar; depois restaure a linha.",
"Use as ferramentas de desenvolvedor para simular um celular e compare a página com e sem a meta viewport.",
"Reescreva o título da aba seguindo o padrão assunto mais nome do site e confira o resultado na aba.",
],
"exercise": "Monte o head completo de uma página de uma loja de plantas chamada Verde em Casa, cuja página atual é a de suculentas. Inclua charset, viewport, título no padrão assunto e marca, e descrição de até 155 caracteres mencionando entrega na cidade. Complete com um body mínimo de título e parágrafo.",
"solution_code": '''<!DOCTYPE html>
<html lang="pt-BR">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Suculentas — Verde em Casa</title>
    <meta name="description" content="Suculentas saudáveis e vasos artesanais com entrega rápida na cidade. Cuidados simples para quem está começando.">
  </head>
  <body>
    <h1>Suculentas para todos os cantos</h1>
    <p>Espécies resistentes, ideais para apartamentos e escritórios.</p>
  </body>
</html>''',
"solution_explanation": "O acerto está na ordem e na completude: charset primeiro, viewport em seguida, título único e descritivo e descrição convidativa dentro do tamanho recomendado. Se a descrição passar muito de 155 caracteres, o buscador corta o final; se o título for só o nome da loja, perde-se a chance de dizer o assunto da página. Cada página do site deve ter título e descrição próprios.",
"challenge": "Imagine um site com três páginas: inicial, produtos e contato da Verde em Casa. Escreva os três títulos e as três descrições, garantindo que nenhum se repita e que cada um descreva apenas a sua página.",
"common_error": "Dois erros se destacam: esquecer o viewport, deixando a página minúscula no celular, e escrever a meta description com o atributo errado, como <meta description=\"...\"> em vez de name e content. No segundo caso, o navegador ignora a tag silenciosamente e a descrição simplesmente não existe para o buscador. Para diagnosticar, confira se toda meta segue o padrão name mais content, exceto a de charset, e teste a página em largura de celular nas ferramentas de desenvolvedor.",
"quiz": [
{"question": "Por que o meta charset deve ficar no início do head?", "answer": "Porque o navegador precisa saber a codificação antes de interpretar o texto.", "explanation": "Declarado tarde, ele pode não valer para o trecho já lido, gerando acentos quebrados."},
{"question": "O que acontece sem a meta viewport num celular?", "answer": "A página é encolhida como se a tela fosse larga, exigindo zoom.", "explanation": "O navegador móvel simula cerca de 980 pixels e reduz tudo; o viewport corrige isso."},
{"question": "Onde a meta description costuma aparecer?", "answer": "Abaixo do título nos resultados de busca.", "explanation": "Ela não aparece na página, mas funciona como convite ao clique no buscador."},
],
"summary": "Você aprendeu os quatro metadados essenciais do head: charset para os caracteres, viewport para o celular, title para aba e busca, e description para o resumo nos resultados. Entendeu que tags meta são vazias e carregam tudo nos atributos. Com isso, suas páginas já nascem legíveis, encontráveis e bem apresentadas.",
"next_bridge": "Na próxima aula, saímos do head e entramos no conteúdo visível, começando pelos títulos de h1 a h6 e pela hierarquia que organiza a leitura da página.",
},
{
"number": 4,
"title": "Títulos e hierarquia de cabeçalhos",
"objective": "Ao final desta aula, você saberá usar os cabeçalhos de h1 a h6 para criar uma hierarquia clara de títulos e subtítulos. Você entenderá por que a ordem dos níveis importa para leitura, acessibilidade e buscadores.",
"explanation": [
"O HTML oferece seis níveis de cabeçalho, de <h1> a <h6>, do mais importante para o menos importante. O <h1> é o título principal da página e, na prática, deve existir um único por documento, resumindo o assunto central. Os demais funcionam como subtítulos em cascata: um <h2> abre uma grande seção, um <h3> subdivide essa seção, e assim por diante. Pense no sumário de um livro: capítulos, seções e subseções formam uma árvore que permite entender a estrutura inteira só de bater o olho nos títulos.",
"A regra de ouro é não pular níveis: depois de um <h2>, o próximo subtítulo é <h3>, nunca <h4> direto. Pular níveis quebra a árvore e confunde quem navega por títulos com leitor de tela, recurso muito usado por pessoas cegas para varrer a página como quem lê um sumário. Também é errado escolher o nível pelo tamanho da fonte que o navegador mostra por padrão. Tamanho é trabalho do CSS; o nível do cabeçalho comunica importância e hierarquia. Se um <h2> parece grande demais, ajuste o estilo, não rebaixe o título para <h4>.",
"Cabeçalhos bem escritos também ajudam os buscadores a entender os temas da página e ajudam qualquer visitante a escanear o conteúdo antes de ler. Um bom título de seção é específico: 'Horários de funcionamento' informa muito mais que 'Informações'. Evite repetir o mesmo texto em vários cabeçalhos e evite usar cabeçalho para frases longas ou para destacar qualquer texto em negrito; para ênfase dentro de um parágrafo existem outras tags, que veremos na aula 6.",
"Na prática, a maioria das páginas usa apenas h1, h2 e h3; níveis h5 e h6 aparecem em documentos muito longos e técnicos. Isso é normal e não indica falta de capricho: a hierarquia deve refletir a profundidade real do conteúdo, não uma obrigação de usar todos os níveis. Antes de escrever, vale rascunhar o esqueleto de títulos da página num papel ou comentário; se o esqueleto faz sentido sozinho, o texto que entra embaixo de cada título tende a ficar bem organizado também.",
],
"code": '''<body>
  <h1>Guia de cuidados com suculentas</h1>
  <p>Plantas resistentes que pedem pouca água e muita luz.</p>

  <h2>Rega</h2>
  <p>Regue apenas quando a terra estiver completamente seca.</p>

  <h3>Frequência no verão</h3>
  <p>Em dias quentes, a rega pode ser semanal.</p>

  <h3>Frequência no inverno</h3>
  <p>No frio, espaçe as regas para cada quinze dias.</p>

  <h2>Luz</h2>
  <p>Prefira janelas voltadas para o sol da manhã.</p>
</body>''',
"code_explanation": [
"`<h1>Guia de cuidados com suculentas</h1>` — título principal único, resume o assunto da página inteira.",
"`<h2>Rega</h2>` e `<h2>Luz</h2>` — grandes seções do guia, no mesmo nível de importância.",
"`<h3>Frequência no verão</h3>` — subseção dentro de Rega, um nível abaixo do seu pai.",
"O segundo `<h3>` mostra que subseções irmãs repetem o mesmo nível, sem descer mais.",
"Os parágrafos entre os títulos carregam o conteúdo de cada seção, na ordem da hierarquia.",
],
"example2_title": "Aplicando na página de um restaurante",
"example2_context": "O restaurante Sabor da Serra quer uma página com a história da casa, o cardápio resumido e as informações de reserva. Os cabeçalhos organizam essas três frentes e ainda detalham os pratos por categoria.",
"code2": '''<body>
  <h1>Restaurante Sabor da Serra</h1>
  <p>Cozinha mineira contemporânea no coração da cidade.</p>

  <h2>Nossa história</h2>
  <p>Fundado em 1998 pela família Almeida, com receitas de fogão a lenha.</p>

  <h2>Cardápio</h2>
  <h3>Pratos principais</h3>
  <p>Frango com quiabo, tutu de feijão e leitão pururuca.</p>
  <h3>Sobremesas</h3>
  <p>Doce de leite caseiro e queijo minas com goiabada.</p>

  <h2>Reservas</h2>
  <p>Reserve pelo telefone ou na recepção, de terça a domingo.</p>
</body>''',
"example2_explanation": "O <h1> apresenta o restaurante e cada <h2> abre uma área que o visitante procura: história, cardápio e reservas. Dentro do cardápio, os <h3> separam pratos principais de sobremesas sem competir com as seções maiores. Quem usa leitor de tela pode saltar direto para 'Reservas', e quem lê visualmente escaneia os títulos em segundos. A hierarquia, e não o tamanho da fonte, é o que cria essa navegação.",
"hands_on": [
"Crie um arquivo titulos.html com o esqueleto completo e o exemplo do guia de suculentas no body.",
"Abra no navegador e observe os tamanhos padrão de cada nível de cabeçalho.",
"Troque um <h3> por <h5> propositalmente e perceba que visualmente muda, mas a hierarquia fica quebrada; depois corrija.",
"Adicione uma nova seção <h2> chamada Vasos e drenagem, com um parágrafo e um subtítulo <h3> sobre furos no fundo do vaso.",
"Instale ou use o painel de acessibilidade das ferramentas de desenvolvedor para ver a árvore de títulos da página.",
"Reescreva um título genérico, como 'Informações', para algo específico do conteúdo que ele introduz.",
],
"exercise": "Monte a estrutura de títulos de uma página sobre aprender violão: um h1, três seções h2 (primeiros acordes, ritmo e repertório) e, dentro de primeiros acordes, dois subtítulos h3. Inclua um parágrafo curto sob cada título, sem pular níveis.",
"solution_code": '''<body>
  <h1>Aprendendo violão do zero</h1>
  <p>Um roteiro simples para os primeiros meses de estudo.</p>

  <h2>Primeiros acordes</h2>
  <p>Comece pelos acordes abertos mais usados nas músicas populares.</p>
  <h3>Acordes maiores</h3>
  <p>Sol, dó e ré formam a base de centenas de canções.</p>
  <h3>Acordes menores</h3>
  <p>Lá menor e mi menor trazem o clima das baladas.</p>

  <h2>Ritmo</h2>
  <p>Treine a mão direita com batidas simples e constantes.</p>

  <h2>Repertório</h2>
  <p>Escolha músicas com poucos acordes para ganhar confiança.</p>
</body>''',
"solution_explanation": "A estrutura acerta porque desce um nível por vez e volta ao h2 para as seções irmãs, formando uma árvore coerente: h1 no topo, três h2 abaixo e dois h3 dentro da primeira seção. Se você listasse só os títulos, entenderia o roteiro inteiro. Esse é o teste prático de uma boa hierarquia, válido para qualquer página.",
"challenge": "Pegue um artigo longo que você goste, identifique os títulos e subtítulos dele e recrie apenas o esqueleto de cabeçalhos em HTML, decidindo o nível de cada um. Compare sua árvore com a estrutura original do texto.",
"common_error": "O erro mais frequente é escolher o cabeçalho pelo tamanho, usando <h4> num título importante só porque o <h2> parecia grande demais, ou usar vários <h1> para destacar frases. Isso destrói a hierarquia para leitores de tela e buscadores, mesmo que visualmente pareça certo. Para diagnosticar, liste os títulos da página em ordem com seus níveis e pergunte se eles formam um sumário coerente; se algum nível pula ou se há mais de um h1, corrija a semântica e deixe o tamanho para o CSS.",
"quiz": [
{"question": "Quantos elementos <h1> uma página deve ter, em geral?", "answer": "Um único, o título principal.", "explanation": "O h1 resume o assunto central; os demais títulos entram como h2 em diante."},
{"question": "Depois de um <h2>, qual é o nível correto do subtítulo?", "answer": "<h3>, sem pular níveis.", "explanation": "Pular para h4 quebra a árvore de títulos usada por leitores de tela."},
{"question": "Um título está grande demais. Troco o nível ou o estilo?", "answer": "O estilo, com CSS.", "explanation": "O nível comunica hierarquia; tamanho e aparência são responsabilidade do CSS."},
],
"summary": "Você aprendeu a organizar páginas com cabeçalhos de h1 a h6, descendo um nível por vez e voltando aos níveis superiores para seções irmãs. Entendeu que hierarquia é significado, não tamanho de fonte, e que bons títulos formam um sumário navegável. Essa estrutura sustenta acessibilidade, buscadores e leitura rápida.",
"next_bridge": "Na próxima aula, vamos cuidar do texto que vive sob os títulos: parágrafos, quebras de linha e os cuidados para não usar <br> como ferramenta de espaçamento.",
},
{
"number": 5,
"title": "Parágrafos e quebras de linha",
"objective": "Ao final desta aula, você saberá estruturar textos com parágrafos bem delimitados e usar a quebra de linha apenas onde ela faz sentido. Você entenderá como o navegador trata espaços e linhas em branco no código-fonte.",
"explanation": [
"O elemento <p> marca um parágrafo: um bloco de texto com uma ideia completa, separado visualmente dos blocos vizinhos por um respiro. Cada parágrafo novo pede um novo <p>, mesmo que no editor eles estejam em linhas seguidas. Um detalhe que surpreende quem começa é que o navegador ignora quebras de linha e espaços repetidos no código-fonte: escrever o texto em várias linhas dentro de um mesmo <p> não quebra a linha na tela, apenas deixa o código mais legível para você. Quem decide onde a linha quebra na exibição é a largura da janela, e é assim que o texto se adapta ao celular e ao monitor grande.",
"Quando a quebra de linha faz parte do conteúdo, e não do layout, entra a tag <br>, que força o texto seguinte para a linha de baixo sem abrir um novo parágrafo. Ela é uma tag vazia, sem fechamento, e tem usos legítimos bem específicos: versos de um poema, linhas de um endereço postal, a assinatura no fim de uma carta. Nesses casos, as linhas pertencem ao mesmo bloco de sentido, mas precisam aparecer separadas. Fora dessas situações, o <br> costuma ser sinal de que ali deveria haver um novo parágrafo ou um ajuste de espaçamento via CSS.",
"Usar vários <br> seguidos para 'empurrar' o conteúdo para baixo é um dos vícios mais comuns de quem começa. O problema é que esse espaçamento é frágil: muda de aparelho para aparelho, atrapalha leitores de tela, que podem anunciar pausas estranhas, e vira um pesadelo de manutenção quando o design muda. Espaçamento entre blocos é responsabilidade do CSS, com margens; o HTML só declara onde um parágrafo termina e outro começa. Da mesma forma, parágrafos vazios, <p></p>, não devem ser usados como espaçadores.",
"Também vale cuidar do tamanho dos parágrafos. Blocos enormes, sem respiro, cansam a leitura na tela, onde as pessoas escaneiam antes de ler. Em páginas da web, parágrafos de duas a cinco linhas costumam funcionar bem, cada um com uma ideia principal. E quando um trecho precisa de destaque visual ou de uma separação temática forte entre assuntos, existem elementos próprios para isso, como o <hr>, que marca uma mudança de tema com uma linha horizontal. A regra prática é simples: se mudou a ideia, novo parágrafo; se a linha quebra dentro da mesma ideia, <br>; se mudou o assunto, considere <hr> ou um novo título.",
],
"code": '''<body>
  <h1>Entregas da Verde em Casa</h1>
  <p>Entregamos plantas e vasos em toda a cidade, de segunda a sábado.
     Pedidos feitos até às 14h chegam no mesmo dia.</p>
  <p>Nosso endereço para retirada é:</p>
  <p>Rua das Flores, 123<br>
     Jardim Botânico<br>
     São Paulo — SP</p>
  <hr>
  <p>Em feriados, o horário de entrega pode mudar. Consulte a loja.</p>
</body>''',
"code_explanation": [
"O primeiro `<p>` ocupa duas linhas no código, mas aparece como um parágrafo contínuo na tela.",
"`<p>Nosso endereço para retirada é:</p>` — parágrafo curto que apresenta o bloco seguinte.",
"`Rua das Flores, 123<br>` — o <br> quebra a linha do endereço sem abrir novo parágrafo.",
"As três linhas do endereço formam um único parágrafo, porque pertencem ao mesmo bloco de sentido.",
"`<hr>` — marca a mudança de tema entre endereço e aviso de feriados, desenhando uma linha.",
"O último `<p>` retoma o texto normal depois da separação temática.",
],
"example2_title": "Aplicando numa página de poesia",
"example2_context": "Um sarau de bairro quer publicar um poema curto no site. Aqui a quebra de linha é parte da obra: cada verso precisa começar em sua própria linha, mas todos pertencem à mesma estrofe.",
"code2": '''<body>
  <h1>Sarau do Bairro</h1>
  <p>Poema de abertura, de autoria de Dona Cida:</p>
  <p>Na rua onde eu nasci<br>
     o sino toca às seis,<br>
     e o cheiro de café<br>
     acorda quem eu sou.</p>
  <p>Leitura completa no encontro de sábado, às 19h, na praça central.</p>
</body>''',
"example2_explanation": "Os versos ficam dentro de um único <p>, separados por <br>, porque a quebra faz parte do poema e não indica um novo bloco de ideias. Se cada verso fosse um parágrafo, o espaçamento entre eles seria grande demais e o leitor de tela trataria cada linha como um bloco isolado. Já o convite para o encontro é outro assunto, então ganha seu próprio parágrafo. A escolha entre <p> e <br> é sempre uma decisão sobre o significado, não sobre a aparência.",
"hands_on": [
"Crie paragrafos.html com o exemplo das entregas e abra no navegador para ver como as linhas do código se comportam.",
"Redimensione a janela do navegador, estreitando e alargando, e observe o texto se reorganizar sem quebrar palavras.",
"Substitua os <br> do endereço por parágrafos separados e compare o espaçamento resultante; depois volte ao original.",
"Adicione três <br> seguidos entre dois parágrafos, veja o buraco que surge e remova-os, anotando por que isso é má prática.",
"Escreva um poema de quatro versos usando um único <p> com <br> entre as linhas.",
"Insira um <hr> entre o poema e um parágrafo de encerramento e confira a linha desenhada.",
],
"exercise": "Escreva a página de avisos de uma biblioteca: um h1, um parágrafo explicando o empréstimo de livros, um parágrafo com o endereço em três linhas usando <br>, um <hr> e um parágrafo final sobre o horário de sábado. Não use <br> para espaçar blocos nem parágrafos vazios.",
"solution_code": '''<body>
  <h1>Biblioteca Municipal</h1>
  <p>Cada leitor pode emprestar até três livros por quinze dias,
     com renovação pelo telefone ou no balcão de atendimento.</p>
  <p>Praça da Leitura, 45<br>
     Centro<br>
     Campinas — SP</p>
  <hr>
  <p>Aos sábados, abrimos das 9h às 13h para devoluções e leitura no local.</p>
</body>''',
"solution_explanation": "A solução separa as ideias em parágrafos próprios e reserva o <br> para as linhas do endereço, que formam um bloco único. O <hr> sinaliza a mudança de assunto antes do horário de sábado. Se você precisou de <br> duplo em algum ponto para 'dar um respiro', esse é o sinal de que faltou um parágrafo ou de que o espaçamento deve ir para o CSS.",
"challenge": "Reescreva um texto longo qualquer, como a descrição de um produto, quebrando um parágrafo gigante em três parágrafos menores, cada um com uma ideia. Compare a facilidade de leitura antes e depois.",
"common_error": "O erro clássico é tentar formatar o texto com Enter no editor, esperando quebras na tela, e depois compensar com uma fileira de <br> ou parágrafos vazios. O navegador colapsa espaços e quebras do código-fonte, então o resultado fica imprevisível. Para diagnosticar, procure por <br><br> ou <p></p> no código: quase sempre indicam espaçamento disfarçado. A correção é estruturar com parágrafos de verdade e deixar margens e respiros para o CSS.",
"quiz": [
{"question": "O que acontece com quebras de linha dentro de um <p> no código-fonte?", "answer": "São ignoradas na exibição; o texto flui conforme a largura da tela.", "explanation": "O navegador colapsa espaços e quebras; quem quebra a linha é a janela, não o editor."},
{"question": "Quando o <br> é a escolha certa?", "answer": "Quando a quebra faz parte do conteúdo, como versos e endereços.", "explanation": "Ele separa linhas do mesmo bloco sem abrir um novo parágrafo."},
{"question": "Por que evitar <br><br> para espaçar blocos?", "answer": "Porque espaçamento é papel do CSS e o truque quebra a semântica.", "explanation": "Parágrafos de verdade e margens no CSS dão respiro previsível em qualquer aparelho."},
],
"summary": "Você aprendeu que parágrafos delimitam ideias, que o navegador ignora quebras do código-fonte e que o <br> serve apenas para quebras que fazem parte do conteúdo, como versos e endereços. Viu também o <hr> como marcador de mudança de tema. Com isso, seus textos ficam bem estruturados e adaptáveis a qualquer largura de tela.",
"next_bridge": "Na próxima aula, vamos destacar palavras dentro dos parágrafos com <strong> e <em>, entendendo a diferença entre importância, ênfase e simples negrito visual.",
},
{
"number": 6,
"title": "Ênfase e importância: strong e em",
"objective": "Ao final desta aula, você saberá destacar trechos de texto com <strong> e <em> pelo significado, e não só pela aparência. Você também conhecerá <b> e <i> e saberá quando eles são aceitáveis.",
"explanation": [
"Dentro de um parágrafo, nem todas as palavras têm o mesmo peso. O HTML oferece duas tags principais para marcar essa diferença de significado: <strong>, para conteúdo de grande importância, seriedade ou urgência, e <em>, para ênfase que muda o sentido da frase quando lida em voz alta. Por padrão, o navegador mostra <strong> em negrito e <em> em itálico, mas a aparência é consequência, não o motivo da escolha. Leitores de tela podem mudar a entonação nesses trechos, e mecanismos de busca entendem que ali há algo relevante.",
"A diferença entre as duas aparece bem em exemplos. Em 'Não desligue o aparelho durante a atualização', o destaque é de importância e urgência, então <strong> é o certo. Já em 'Eu disse para entregar hoje, não amanhã', a ênfase em 'hoje' altera o sentido da frase, papel do <em>. Repare que <em> pode ser aninhado para reforçar a ênfase, e que usar <strong> dentro de um título ou de um link também é válido quando aquela parte é realmente mais importante que o restante.",
"Existem ainda as tags <b> e <i>, herdadas de uma época em que o HTML cuidava da aparência. Hoje elas têm significados estreitos: <b> marca texto que deve chamar atenção sem importância extra, como palavras-chave num resumo ou nomes de produtos; <i> marca texto em voz ou modo alternado, como termos técnicos, expressões em outro idioma ou o nome de um navio. Na dúvida entre <b> e <strong>, pergunte se o trecho é importante ou só chamativo; entre <i> e <em>, pergunte se há ênfase de sentido ou apenas um termo especial. Na maioria dos casos de iniciante, <strong> e <em> resolvem.",
"O exagero é o maior inimigo do destaque: se metade do parágrafo está em negrito, nada se destaca, e a leitura fica cansativa. Reserve <strong> para poucas palavras ou frases curtas por parágrafo, aquelas que a pessoa precisa captar mesmo lendo na diagonal. Também evite usar essas tags para fingir títulos, colocando uma frase inteira em <strong> numa linha sozinha; título de seção pede cabeçalho, como vimos na aula 4. Semântica correta é uma questão de escolher a tag pelo que o texto é, não pelo que você quer que ele pareça.",
],
"code": '''<body>
  <h1>Cuidados com a atualização</h1>
  <p><strong>Atenção:</strong> não desligue o aparelho durante a atualização
     do sistema. A interrupção pode danificar os arquivos.</p>
  <p>O processo leva <em>cerca de dez minutos</em> e a tela pode piscar
     algumas vezes. Isso é normal.</p>
  <p>Se algo der errado, anote a mensagem de erro e procure o suporte
     <strong>antes</strong> de tentar reiniciar o aparelho.</p>
</body>''',
"code_explanation": [
"`<strong>Atenção:</strong>` — importância e urgência logo no início, para ninguém passar batido.",
"`<em>cerca de dez minutos</em>` — ênfase que tranquiliza, destacando a duração esperada.",
"`<strong>antes</strong>` — palavra decisiva da instrução, marcada como importante.",
"Os destaques são curtos e poucos, então cada um realmente chama atenção.",
"Nenhum parágrafo inteiro foi destacado; o texto comum continua fácil de ler.",
],
"example2_title": "Aplicando num aviso de uma academia",
"example2_context": "Uma academia precisa avisar sobre a manutenção da piscina e reforçar uma regra de segurança. O texto mistura urgência, ênfase e um termo em inglês muito usado no meio fitness.",
"code2": '''<body>
  <h1>Avisos da academia</h1>
  <p>A piscina ficará fechada para manutenção de <strong>segunda a quarta-feira</strong>.
     As aulas de hidroginástica serão remarcadas.</p>
  <p>É <em>obrigatório</em> o uso de touca na área da piscina, mesmo para
     quem tem cabelo curto.</p>
  <p>Na sala de musculação, devolva os pesos ao suporte após o <i>treino</i>
     e limpe os aparelhos com o álcool disponível.</p>
</body>''',
"example2_explanation": "As datas ganham <strong> porque são a informação que ninguém pode perder; 'obrigatório' recebe <em> porque a ênfase muda o tom da regra, de recomendação para exigência. O <i> em 'treino' aqui é discutível, e serve de exemplo: como não há termo especial nem voz alternada, o mais correto seria não destacar nada ou usar <em> se houvesse ênfase. A lição é justificar cada destaque pelo significado antes de pensar no visual.",
"hands_on": [
"Crie enfase.html com o exemplo da atualização e abra no navegador para ver negrito e itálico padrão.",
"Troque um <strong> por <b> e perceba que visualmente nada muda, mas o significado se perde.",
"Leia os parágrafos em voz alta, forçando a entonação nos trechos com <em>, e note como o sentido muda.",
"Escreva um aviso próprio com um <strong> de urgência e um <em> de ênfase, justificando cada escolha num comentário do código.",
"Exagere de propósito: coloque metade de um parágrafo em <strong> e observe como o destaque perde o efeito; depois reduza.",
"Use o leitor de tela do seu sistema, se disponível, para ouvir como os destaques são anunciados.",
],
"exercise": "Escreva um aviso de uma clínica veterinária informando que cães devem vir de coleira e guia, que gatos devem vir em caixa de transporte e que o jejum antes da cirurgia é de oito horas. Use <strong> para o que é crítico, <em> para uma ênfase de sentido e nenhum destaque desnecessário.",
"solution_code": '''<body>
  <h1>Orientações para a consulta</h1>
  <p>Cães devem chegar <strong>de coleira e guia</strong>, mesmo os mais dóceis,
     para a segurança de todos na sala de espera.</p>
  <p>Gatos devem vir em caixa de transporte; <em>nunca</em> soltos no colo.</p>
  <p>Para cirurgias, o jejum é de <strong>oito horas</strong> sem comida
     e duas horas sem água.</p>
</body>''',
"solution_explanation": "Os destaques em <strong> marcam o que pode causar problema real se for ignorado: a guia e o tempo de jejum. O <em> em 'nunca' carrega a ênfase da proibição, mudando o tom da frase. Nenhum trecho longo foi destacado, então a leitura continua leve e cada negrito ou itálico cumpre uma função clara.",
"challenge": "Reescreva um parágrafo de um site qualquer trocando todos os negritos decorativos por escolhas semânticas justificadas: <strong>, <em>, <b>, <i> ou nenhum destaque. Anote ao lado de cada um o motivo da decisão.",
"common_error": "O erro mais comum é usar <strong> como ferramenta de layout: negritar títulos improvisados, frases inteiras ou até parágrafos completos para 'chamar atenção'. Além de cansar a leitura, isso diz aos leitores de tela e buscadores que tudo é importante, ou seja, nada é. Para diagnosticar, conte os destaques por parágrafo; mais de dois ou três merecem revisão. Se o trecho é título, use cabeçalho; se é só enfeite, o CSS resolve sem poluir o significado.",
"quiz": [
{"question": "Qual tag marca conteúdo de grande importância ou urgência?", "answer": "<strong>.", "explanation": "Ela indica importância semântica, exibida em negrito por padrão."},
{"question": "Quando usar <em> em vez de <strong>?", "answer": "Quando a ênfase muda o sentido ou o tom da frase.", "explanation": "O <em> é a ênfase de leitura, exibida em itálico; o <strong> é importância."},
{"question": "Por que evitar destacar metade do parágrafo?", "answer": "Porque o destaque perde o efeito e cansa a leitura.", "explanation": "Se tudo é importante, nada se sobressai para quem lê nem para tecnologias assistivas."},
],
"summary": "Você aprendeu a diferenciar importância, com <strong>, de ênfase, com <em>, e conheceu os usos estreitos de <b> e <i>. Entendeu que a escolha da tag é pelo significado, que destaques devem ser curtos e poucos, e que título improvisado em negrito é um erro de semântica. Seus textos agora comunicam peso e tom, não só aparência.",
"next_bridge": "Na próxima aula, vamos organizar conjuntos de itens com listas não ordenadas, ideais para ingredientes, serviços e características em que a ordem não importa.",
},
{
"number": 7,
"title": "Listas não ordenadas",
"objective": "Ao final desta aula, você saberá criar listas de itens sem ordem obrigatória com <ul> e <li>, incluindo listas dentro de listas. Você reconhecerá quando um conjunto de informações pede lista em vez de parágrafos soltos.",
"explanation": [
"Quando várias informações pertencem ao mesmo conjunto e a ordem entre elas não altera o sentido, o elemento certo é a lista não ordenada, <ul>, de unordered list. Cada item vive num <li>, de list item, e o navegador desenha um marcador, geralmente uma bolinha, antes de cada um. Ingredientes de uma receita, serviços de uma empresa, características de um produto e itens de um menu de navegação são exemplos clássicos: trocar a ordem de 'farinha' e 'ovos' não muda a receita, então a lista não ordenada comunica exatamente isso.",
"A estrutura tem uma regra rígida: dentro do <ul> só podem existir elementos <li> como filhos diretos. Texto solto ou parágrafos jogados dentro do <ul>, fora de um <li>, são inválidos e geram comportamentos imprevisíveis. Já dentro de cada <li> cabe quase tudo: texto, links, imagens, parágrafos e até outra lista inteira. Essa liberdade permite itens ricos, como um serviço com nome em destaque e descrição curta, sem quebrar a estrutura do conjunto.",
"Listas aninhadas, uma dentro do item da outra, representam hierarquias: categorias e subcategorias, tópicos e subtópicos. O cuidado é aninhar no lugar certo: a lista interna vai dentro do <li> ao qual ela pertence, antes do fechamento dele, e não como irmã solta entre itens. O navegador muda o marcador dos níveis internos automaticamente, de bolinha cheia para vazia e depois quadradinho, o que ajuda a enxergar a profundidade. Com CSS, depois, é possível trocar ou remover esses marcadores, mas a estrutura continua comunicando o agrupamento.",
"Usar lista de verdade, em vez de parágrafos começando com hífen ou bolinha digitada, traz benefícios concretos. Leitores de tela anunciam 'lista com cinco itens' e permitem navegar item a item, dando à pessoa uma noção do tamanho do conjunto antes de ouvi-lo. Buscadores entendem o agrupamento e podem exibir os itens de forma destacada nos resultados. E o CSS consegue estilizar todos os itens de uma vez, sem caçar hífens pelo texto. Sempre que você se pegar digitando marcadores manualmente, é sinal de que uma lista semântica deveria estar ali.",
],
"code": '''<body>
  <h1>Bolo de cenoura</h1>
  <h2>Ingredientes</h2>
  <ul>
    <li>3 cenouras médias</li>
    <li>4 ovos</li>
    <li>2 xícaras de açúcar</li>
    <li>2 xícaras de farinha de trigo</li>
    <li>1 colher de sopa de fermento em pó</li>
  </ul>
</body>''',
"code_explanation": [
"`<ul>` — abre a lista não ordenada, indicando um conjunto sem ordem obrigatória.",
"Cada `<li>...</li>` é um ingrediente, filho direto do <ul>.",
"`<li>3 cenouras médias</li>` — o item carrega só o texto, sem hífen ou bolinha digitados.",
"O navegador desenha os marcadores automaticamente antes de cada item.",
"`</ul>` — fecha o conjunto; nenhum texto ficou solto fora dos itens.",
],
"example2_title": "Aplicando nos serviços de uma oficina",
"example2_context": "Uma oficina mecânica quer listar os serviços oferecidos, agrupando os de revisão em subitens. A ordem dos serviços não importa, mas a hierarquia entre serviço e detalhes importa.",
"code2": '''<body>
  <h1>Oficina do Carlos</h1>
  <h2>Serviços</h2>
  <ul>
    <li>Troca de óleo e filtros</li>
    <li>Revisão completa
      <ul>
        <li>Freios e suspensão</li>
        <li>Correia dentada</li>
        <li>Sistema elétrico</li>
      </ul>
    </li>
    <li>Alinhamento e balanceamento</li>
    <li>Diagnóstico eletrônico</li>
  </ul>
</body>''',
"example2_explanation": "A lista principal reúne os serviços, e o item 'Revisão completa' contém uma segunda lista com os detalhes da revisão. Repare que a lista interna está dentro do <li>, antes do fechamento dele: é isso que a torna filha daquele item. Os marcadores diferentes dos dois níveis mostram a hierarquia sem nenhum estilo aplicado. Se a lista interna ficasse fora do <li>, o HTML seria inválido e a relação de pertencimento se perderia.",
"hands_on": [
"Crie listas.html com a receita do bolo de cenoura e abra no navegador para ver os marcadores padrão.",
"Adicione dois ingredientes novos como <li> e confira se ganham marcador automaticamente.",
"Transforme um ingrediente em item com destaque, usando <strong> dentro do <li>.",
"Crie uma sublista dentro de um item, como coberturas possíveis para o bolo, e observe a mudança do marcador.",
"Escreva de propósito um texto solto dentro do <ul>, fora de qualquer <li>, veja o resultado estranho e corrija.",
"Remova os marcadores digitados de um texto qualquer que você tenha e substitua por uma lista de verdade.",
],
"exercise": "Monte a página de uma papelaria com um h1, um h2 'Material escolar' e uma lista não ordenada de pelo menos seis itens, sendo que um deles, 'Cadernos', deve conter uma sublista com três tipos. Nenhum item deve ter hífen ou bolinha digitados.",
"solution_code": '''<body>
  <h1>Papelaria Central</h1>
  <h2>Material escolar</h2>
  <ul>
    <li>Mochilas</li>
    <li>Cadernos
      <ul>
        <li>Brochura</li>
        <li>Espiral universitário</li>
        <li>De desenho</li>
      </ul>
    </li>
    <li>Lápis e canetas</li>
    <li>Borrachas e apontadores</li>
    <li>Réguas e esquadros</li>
    <li>Colas e tesouras</li>
  </ul>
</body>''',
"solution_explanation": "A lista principal tem seis itens e a sublista de cadernos está aninhada dentro do seu <li>, que é o ponto onde a maioria erra. Os marcadores vêm do navegador, sem caracteres digitados, e a ordem dos itens poderia mudar sem prejuízo, confirmando que a lista não ordenada é a escolha certa. Se a ordem importasse, seria caso da próxima aula.",
"challenge": "Liste os recursos de um produto que você conhece usando uma lista não ordenada em que cada item tenha um <strong> com o nome do recurso seguido de uma descrição curta. Mantenha os itens com tamanhos parecidos para facilitar a leitura diagonal.",
"common_error": "Os erros mais comuns são colocar a sublista como irmã dos itens, fora do <li> pai, e digitar hífens ou bolinhas dentro dos itens, duplicando o marcador. O primeiro quebra a validade e a hierarquia; o segundo aparece como '• - item' na tela e é lido em voz alta pelo leitor de tela. Para diagnosticar, verifique se todo filho direto do <ul> é um <li> e se nenhum item começa com caractere de marcador. A indentação caprichada torna os dois problemas visíveis de imediato.",
"quiz": [
{"question": "Quando usar <ul> em vez de parágrafos com hífen?", "answer": "Quando há um conjunto de itens sem ordem obrigatória.", "explanation": "A lista comunica o agrupamento a leitores de tela, buscadores e ao CSS."},
{"question": "O que pode ser filho direto de um <ul>?", "answer": "Apenas elementos <li>.", "explanation": "Texto ou parágrafos soltos dentro do ul são inválidos; o conteúdo vai dentro dos itens."},
{"question": "Onde entra uma lista aninhada?", "answer": "Dentro do <li> ao qual ela pertence, antes do fechamento dele.", "explanation": "Assim a hierarquia fica clara e o HTML permanece válido."},
],
"summary": "Você aprendeu a agrupar itens sem ordem com <ul> e <li>, a aninhar listas dentro de itens e a reconhecer os sinais de que um conjunto pede lista semântica. Viu que marcadores são desenhados pelo navegador e que a estrutura beneficia acessibilidade, busca e estilização. Listas são um dos blocos mais reutilizados de qualquer página.",
"next_bridge": "Na próxima aula, quando a ordem dos itens importa, entram as listas ordenadas e as listas de descrição, para passos, rankings e pares de termo e definição.",
},
{
"number": 8,
"title": "Listas ordenadas e listas de descrição",
"objective": "Ao final desta aula, você saberá criar listas numeradas com <ol>, controlar início e tipo de numeração, e montar listas de descrição com <dl>, <dt> e <dd>. Você escolherá o tipo de lista certo para cada situação.",
"explanation": [
"Quando a ordem dos itens faz parte do significado, a lista certa é a ordenada, <ol>, de ordered list. Passos de uma receita, instruções de montagem, ranking de um campeonato e o roteiro de um cadastro são casos em que trocar a ordem quebra o sentido. O navegador numera os itens automaticamente, e essa numeração é gerada, não digitada: se você inserir um passo no meio, todos os números seguintes se ajustam sozinhos. Digitar '1.', '2.', '3.' dentro dos itens é, portanto, trabalho dobrado e fonte de erro na primeira edição.",
"O elemento <ol> aceita atributos que controlam a numeração. O atributo start define o número inicial, útil quando uma lista continua depois de um parágrafo de interrupção. O atributo type muda o estilo do marcador: 'A' para letras maiúsculas, 'a' para minúsculas, 'I' e 'i' para algarismos romanos. E o atributo reversed inverte a contagem, perfeito para um top 5 em contagem regressiva. Na prática, o padrão numérico resolve a maioria dos casos, mas conhecer essas opções evita gambiarras quando o conteúdo pede algo diferente.",
"A terceira lista do HTML é a de descrição, <dl>, feita para pares de termo e definição. Dentro dela, cada termo vai num <dt> e cada descrição num <dd>. Ela serve para glossários, fichas técnicas, perguntas e respostas curtas e metadados como autor, data e categoria de um artigo. Um termo pode ter mais de uma descrição, e uma descrição pode responder a mais de um termo, o que dá flexibilidade. Visualmente, o navegador indenta as descrições, deixando o pareamento evidente mesmo sem CSS.",
"Escolher entre os três tipos é uma decisão de significado. Pergunte: a ordem importa? Se sim, <ol>. São itens de um conjunto qualquer? <ul>. São pares de nome e valor ou termo e explicação? <dl>. Usar <ul> para passos numerados à mão, ou parágrafos com negrito fingindo um glossário, perde os benefícios de acessibilidade e manutenção que as listas oferecem. Com os três tipos dominados, praticamente todo conjunto de informações de uma página encontra uma estrutura adequada.",
],
"code": '''<body>
  <h1>Bolo de cenoura</h1>
  <h2>Modo de preparo</h2>
  <ol>
    <li>Bata no liquidificador as cenouras, os ovos e o óleo.</li>
    <li>Misture o açúcar e a farinha numa tigela grande.</li>
    <li>Junte a mistura do liquidificador e mexa até homogeneizar.</li>
    <li>Acrescente o fermento e misture delicadamente.</li>
    <li>Asse em forno preaquecido a 180 °C por 40 minutos.</li>
  </ol>
</body>''',
"code_explanation": [
"`<ol>` — abre a lista ordenada, porque a sequência dos passos importa.",
"Cada `<li>` é um passo, numerado automaticamente pelo navegador.",
"Nenhum número foi digitado: inserir um passo novo renumera o restante.",
"`<li>Asse em forno preaquecido...` — último passo, que só faz sentido depois dos anteriores.",
"`</ol>` — fecha a lista; fora dela, o texto volta a ser parágrafo comum.",
],
"example2_title": "Aplicando na ficha técnica de um produto",
"example2_context": "Uma loja de eletrônicos quer exibir as especificações de um fone de ouvido. São pares de nome e valor, o caso perfeito para uma lista de descrição, combinada a um ranking de avaliações em lista ordenada invertida.",
"code2": '''<body>
  <h1>Fone SomClaro Pro</h1>
  <h2>Especificações</h2>
  <dl>
    <dt>Bateria</dt>
    <dd>Até 30 horas de reprodução</dd>
    <dt>Conectividade</dt>
    <dd>Bluetooth 5.3 e cabo P2</dd>
    <dt>Peso</dt>
    <dd>248 gramas</dd>
    <dt>Garantia</dt>
    <dd>1 ano, com suporte no Brasil</dd>
  </dl>

  <h2>Top 3 da semana</h2>
  <ol reversed>
    <li>Fone SomClaro Pro</li>
    <li>Caixa de som EcoMini</li>
    <li>Teclado mecânico Teckla</li>
  </ol>
</body>''',
"example2_explanation": "Na lista de descrição, cada <dt> nomeia a característica e o <dd> seguinte traz o valor, formando pares que o leitor de tela e o buscador entendem como associados. Já o ranking usa <ol reversed>: a contagem começa em 3 e desce até 1, criando o efeito de contagem regressiva sem digitar número algum. Se um produto novo entrar no ranking, basta adicionar o item e a numeração se recalcula.",
"hands_on": [
"Crie listas2.html com o modo de preparo do bolo e confira a numeração automática no navegador.",
"Insira um passo novo entre o segundo e o terceiro e observe os números seguintes se ajustarem.",
"Adicione start=\"6\" a uma segunda lista ordenada de continuação e veja a numeração seguir de onde parou.",
"Teste type=\"A\" e type=\"I\" na mesma lista, recarregando a página a cada troca para comparar os marcadores.",
"Monte uma lista de descrição com três termos de um assunto que você domina, cada um com sua definição.",
"Reescreva um glossário que esteja em parágrafos com negrito usando <dl>, <dt> e <dd>.",
],
"exercise": "Crie a página de um curso de fotografia com: uma lista ordenada dos quatro passos para tirar a primeira foto em modo manual e uma lista de descrição com os termos abertura, velocidade e ISO, cada um com uma definição de uma frase. Não digite números dentro dos itens.",
"solution_code": '''<body>
  <h1>Fotografia em modo manual</h1>
  <h2>Primeiros passos</h2>
  <ol>
    <li>Coloque a câmera no modo M.</li>
    <li>Ajuste a abertura conforme a profundidade de campo desejada.</li>
    <li>Escolha a velocidade para congelar ou borrar o movimento.</li>
    <li>Confira o fotômetro e faça a foto de teste.</li>
  </ol>

  <h2>Glossário rápido</h2>
  <dl>
    <dt>Abertura</dt>
    <dd>Controla quanta luz entra e a profundidade de campo.</dd>
    <dt>Velocidade</dt>
    <dd>Tempo em que o sensor fica exposto à luz.</dd>
    <dt>ISO</dt>
    <dd>Sensibilidade do sensor; valores altos geram ruído.</dd>
  </dl>
</body>''',
"solution_explanation": "Os passos usam <ol> porque a sequência importa e a numeração é automática; o glossário usa <dl> porque são pares de termo e definição. O acerto se confirma ao inserir um passo novo e ver a renumeração, e ao perceber que cada definição está visualmente indentada sob seu termo. Trocar os tipos de lista entre si seria o erro conceitual a evitar.",
"challenge": "Monte um ranking dos seus cinco filmes favoritos usando <ol reversed> para revelar do quinto ao primeiro, e acrescente uma lista de descrição com diretor e ano de cada filme, ou de pelo menos três deles.",
"common_error": "O erro mais comum é digitar a numeração dentro dos itens de uma lista ordenada, gerando '1. 1. Primeiro passo' na tela, ou usar <ul> com números digitados para fingir uma lista ordenada. Outro deslize frequente é montar glossário com parágrafos e negrito, perdendo o pareamento termo e definição. Para diagnosticar, procure números ou hífens digitados no início dos itens: eles denunciam que a estrutura semântica não está sendo usada. Remova-os e deixe o navegador gerar os marcadores.",
"quiz": [
{"question": "Quando a lista ordenada é a escolha certa?", "answer": "Quando a ordem dos itens faz parte do significado.", "explanation": "Passos, instruções e rankings dependem da sequência; conjuntos livres pedem ul."},
{"question": "Para que serve o atributo start no <ol>?", "answer": "Definir o número inicial da contagem.", "explanation": "Ele permite continuar uma numeração depois de uma interrupção no texto."},
{"question": "Quais tags formam uma lista de descrição?", "answer": "<dl> com <dt> para termos e <dd> para descrições.", "explanation": "O pareamento serve a glossários, fichas técnicas e metadados."},
],
"summary": "Você completou o trio de listas do HTML: não ordenada para conjuntos, ordenada para sequências e de descrição para pares de termo e valor. Aprendeu a controlar início, tipo e direção da numeração sem digitar números. Escolher a lista pelo significado mantém o conteúdo acessível e fácil de manter.",
"next_bridge": "Na próxima aula, as páginas começam a se conectar: links com a tag <a>, o atributo href e os cuidados para criar navegação clara entre páginas e sites.",
},
{
"number": 9,
"title": "Links e navegação entre páginas",
"objective": "Ao final desta aula, você saberá criar links para outras páginas, sites externos, e-mails e telefones com a tag <a> e o atributo href. Você escreverá textos de link descritivos e acessíveis.",
"explanation": [
"O link é a invenção central da web: é ele que transforma documentos isolados numa rede navegável. Em HTML, quem cria um link é o elemento <a>, de anchor, com o atributo href indicando o destino. O conteúdo entre as tags é o texto clicável, e pode ser uma palavra, uma frase, uma imagem ou até um bloco inteiro. Por padrão, o navegador mostra links em azul e sublinhados, e muda a cor dos já visitados, convenções visuais que ajudam a pessoa a reconhecer o que é clicável sem precisar testar cada palavra.",
"O destino no href pode assumir várias formas. Um endereço completo, começando com https://, leva a outro site. Um nome de arquivo, como contato.html, leva a uma página da mesma pasta, usando o chamado caminho relativo, que estudaremos a fundo mais adiante. Prefixos especiais criam ações: mailto: abre o programa de e-mail com o endereço preenchido, e tel: oferece a ligação em aparelhos com telefone. Também é possível ligar para um ponto da própria página com um identificador após o sinal de cerquilha, recurso das âncoras internas.",
"O texto do link merece tanto cuidado quanto o destino. Textos como 'clique aqui' ou 'saiba mais' não dizem para onde o link leva, o que prejudica quem lê na diagonal e, principalmente, quem usa leitor de tela e pode listar todos os links da página fora de contexto: uma lista de 'clique aqui' repetidos é inútil. O bom texto de link descreve o destino de forma autossuficiente, como 'veja nosso cardápio completo' ou 'baixe o formulário de inscrição em PDF'. Se o destino abre um arquivo ou sai do site, avisar no próprio texto é uma gentileza bem-vinda.",
"Dois atributos completam o uso responsável dos links. O target=\"_blank\" abre o destino numa nova aba; ele deve ser usado com parcimônia, porque tirar o controle de quem navega costuma irritar, mas faz sentido para documentos de referência que a pessoa consultará sem perder a página atual. Ao usá-lo, acrescente rel=\"noopener\" por segurança, para a nova página não ter acesso à janela de origem. Já o atributo title pode complementar o link com uma dica, mas nunca deve carregar informação essencial, pois não aparece em telas de toque nem é lido de forma consistente.",
],
"code": '''<body>
  <h1>Padaria Trigo Dourado</h1>
  <p>Conheça nosso <a href="cardapio.html">cardápio completo com preços</a>
     ou faça seu pedido pelo telefone
     <a href="tel:+551140028922">(11) 4002-8922</a>.</p>
  <p>Encomendas para festas pelo e-mail
     <a href="mailto:encomendas@trigodourado.com.br">encomendas@trigodourado.com.br</a>.</p>
  <p>Siga as novidades no nosso
     <a href="https://www.instagram.com/" target="_blank" rel="noopener">perfil no Instagram (abre em nova aba)</a>.</p>
</body>''',
"code_explanation": [
"`<a href=\"cardapio.html\">cardápio completo com preços</a>` — link relativo para outra página do mesmo site, com texto descritivo.",
"`<a href=\"tel:+551140028922\">(11) 4002-8922</a>` — o prefixo tel: oferece a ligação no celular, com número em formato internacional.",
"`<a href=\"mailto:encomendas@trigodourado.com.br\">` — abre o programa de e-mail já endereçado.",
"`href=\"https://www.instagram.com/\"` — endereço completo para um site externo.",
"`target=\"_blank\" rel=\"noopener\"` — abre em nova aba com proteção, e o texto avisa sobre isso.",
],
"example2_title": "Aplicando na página de um curso",
"example2_context": "A Escola Som Livre quer ligar a página do curso de violão à grade de horários, ao formulário de matrícula e a um vídeo de apresentação dos alunos, sem textos vagos como 'clique aqui'.",
"code2": '''<body>
  <h1>Curso de violão para iniciantes</h1>
  <p>As turmas de sábado têm vagas abertas. Confira a
     <a href="horarios.html">grade completa de horários e valores</a>
     antes de se matricular.</p>
  <p>Pronto para começar? Preencha o
     <a href="matricula.html">formulário de matrícula on-line</a>
     em menos de cinco minutos.</p>
  <p>Veja como nossos alunos evoluem no
     <a href="https://www.youtube.com/" target="_blank" rel="noopener">vídeo da apresentação de fim de ano (abre em nova aba)</a>.</p>
</body>''',
"example2_explanation": "Cada texto de link descreve o destino sem depender da frase ao redor: grade de horários, formulário de matrícula e vídeo da apresentação. Os dois primeiros são caminhos relativos para páginas do próprio site; o terceiro sai para um serviço externo, abre em nova aba e avisa isso no texto. Se um leitor de tela listar os três links isolados, a pessoa entende perfeitamente para onde cada um leva.",
"hands_on": [
"Crie duas páginas, index.html e contato.html, e ligue uma à outra com links de ida e volta.",
"Abra a página inicial e navegue pelos links, observando a mudança de cor dos links visitados.",
"Adicione um link mailto com seu e-mail e um link tel com um número fictício; teste o comportamento de cada um.",
"Reescreva três links vagos do tipo 'clique aqui' para textos descritivos do destino.",
"Crie um link externo com target=\"_blank\" e rel=\"noopener\" e confira a abertura em nova aba.",
"Quebre um link de propósito, digitando o nome do arquivo errado, clique e veja a página de erro; depois corrija.",
],
"exercise": "Monte a página inicial de uma biblioteca com links para: a página de acervo (acervo.html), a página de horários (horarios.html), o e-mail de atendimento e o site da prefeitura da sua cidade. Todos os textos de link devem descrever o destino, e o link externo deve abrir em nova aba com rel de segurança e aviso no texto.",
"solution_code": '''<body>
  <h1>Biblioteca Municipal</h1>
  <p>Pesquise títulos disponíveis no nosso
     <a href="acervo.html">catálogo do acervo</a> antes de visitar a biblioteca.</p>
  <p>Confira os <a href="horarios.html">horários de funcionamento e feriados</a>
     para planejar sua visita.</p>
  <p>Dúvidas pelo e-mail
     <a href="mailto:atendimento@biblioteca.exemplo.br">atendimento@biblioteca.exemplo.br</a>.</p>
  <p>Outros serviços públicos estão no
     <a href="https://www.gov.br/" target="_blank" rel="noopener">portal do governo federal (abre em nova aba)</a>.</p>
</body>''',
"solution_explanation": "Os links internos usam caminhos relativos simples e textos que se sustentam sozinhos; o e-mail usa mailto e o destino externo combina endereço completo, nova aba, rel=\"noopener\" e aviso no texto. O critério de acerto é listar mentalmente só os textos clicáveis e entender todos os destinos sem ler os parágrafos.",
"challenge": "Crie um pequeno site de três páginas sobre um hobby, com um menu de links no topo de cada página ligando todas entre si. Garanta que nenhuma página fique isolada, sem caminho de volta.",
"common_error": "Os erros mais comuns são esquecer as aspas ou o próprio href, deixando um <a> que não leva a lugar nenhum, e usar textos vagos como 'clique aqui', que arruínam a acessibilidade. Outro deslize é abrir tudo em nova aba sem rel=\"noopener\", irritando quem navega e abrindo brecha de segurança. Para diagnosticar, passe o mouse ou toque e segure cada link para conferir o destino exibido pelo navegador, e leia apenas os textos clicáveis em sequência: se eles não fizerem sentido sozinhos, reescreva-os.",
"quiz": [
{"question": "Qual atributo do <a> indica o destino do link?", "answer": "O href.", "explanation": "Sem href, o elemento a não é um link navegável."},
{"question": "Por que 'clique aqui' é um mau texto de link?", "answer": "Porque não descreve o destino fora de contexto.", "explanation": "Leitores de tela listam links isolados; o texto precisa se sustentar sozinho."},
{"question": "Ao usar target=\"_blank\", o que mais deve acompanhar?", "answer": "rel=\"noopener\" e, de preferência, aviso no texto do link.", "explanation": "O rel protege a página de origem e o aviso evita surpresa para quem navega."},
],
"summary": "Você aprendeu a criar links internos, externos, de e-mail e de telefone, sempre com textos descritivos que funcionam fora de contexto. Entendeu o uso parcimonioso de nova aba com rel de segurança. Links bem escritos são a base da navegação e da acessibilidade de qualquer site.",
"next_bridge": "Na próxima aula, entra o conteúdo visual: imagens com a tag <img> e o texto alternativo que as torna acessíveis para quem não pode vê-las.",
},
{
"number": 10,
"title": "Imagens e texto alternativo",
"objective": "Ao final desta aula, você saberá inserir imagens com <img>, src e alt, escolher formatos adequados e escrever textos alternativos que descrevem a função da imagem. Você também declarará dimensões para evitar saltos de layout.",
"explanation": [
"A tag <img> insere uma imagem na página e é um elemento vazio: não envolve conteúdo nem tem fechamento. Dois atributos são obrigatórios na prática. O src indica o endereço do arquivo da imagem, que pode ser um caminho relativo, como imagens/bolo.jpg, ou um endereço completo. O alt traz o texto alternativo, a descrição que substitui a imagem quando ela não pode ser vista: por uma pessoa cega usando leitor de tela, por uma conexão que falhou ou por um buscador que indexa o conteúdo. Uma imagem sem alt é uma caixa-preta para todas essas situações.",
"Escrever um bom alt é descrever a função e a informação da imagem, não apenas nomear o arquivo. Para a foto de um bolo de cenoura numa receita, 'Bolo de cenoura com cobertura de chocolate, fatiado sobre um prato azul' informa de verdade; 'imagem', 'foto' ou 'bolo.jpg' não informam nada. Não comece com 'imagem de', pois o leitor de tela já anuncia que é uma imagem. E quando a imagem é puramente decorativa, sem informação alguma, o correto é alt vazio, alt=\"\", para que o leitor de tela a ignore em silêncio em vez de anunciar um ruído.",
"Declarar as dimensões com os atributos width e height, em pixels, ajuda o navegador a reservar o espaço da imagem antes de ela carregar. Sem isso, o texto pula de lugar conforme as imagens chegam, um fenômeno chamado mudança de layout que irrita quem já começou a ler ou prestes a clicar. Os valores devem refletir as proporções reais do arquivo; o tamanho final de exibição pode ser ajustado depois com CSS, mas a proporção declarada evita distorções e saltos. Imagens muito pesadas também prejudicam: uma foto de vários megabytes atrasa a página inteira, especialmente no celular.",
"Quanto aos formatos, cada um tem seu terreno. JPEG é o padrão para fotografias, com boa compressão e sem transparência. PNG serve para gráficos com transparência ou poucos detalhes, mas gera arquivos maiores em fotos. WebP e AVIF são formatos modernos que comprimem bem mais mantendo a qualidade, e já são aceitos pelos navegadores atuais. SVG, que veremos em aula própria, é vetorial e ideal para logotipos e ícones. Escolher o formato e o tamanho certos é parte do trabalho: a imagem deve ter, no máximo, as dimensões em que será exibida, com alguma folga para telas de alta densidade.",
],
"code": '''<body>
  <h1>Bolo de cenoura com chocolate</h1>
  <p>Receita de família, com cobertura brilhante e massa fofinha.</p>
  <img src="imagens/bolo-de-cenoura.jpg"
       alt="Bolo de cenoura com cobertura de chocolate, fatiado sobre um prato azul"
       width="800" height="600">
  <p>O bolo rende doze fatias generosas e dura três dias fora da geladeira.</p>
</body>''',
"code_explanation": [
"`<img src=\"imagens/bolo-de-cenoura.jpg\">` — caminho relativo para o arquivo dentro da pasta imagens.",
"`alt=\"Bolo de cenoura com cobertura de chocolate, fatiado sobre um prato azul\"` — descreve o que a imagem mostra, sem começar com 'imagem de'.",
"`width=\"800\" height=\"600\"` — dimensões que reservam o espaço e evitam saltos de layout.",
"A tag não tem fechamento, porque não envolve conteúdo: tudo vai nos atributos.",
"O parágrafo seguinte continua o texto normalmente após a imagem.",
],
"example2_title": "Aplicando na página de uma pousada",
"example2_context": "Uma pousada quer mostrar o quarto principal e um detalhe decorativo de fundo. As duas imagens pedem tratamentos de alt opostos: uma informa, a outra apenas enfeita.",
"code2": '''<body>
  <h1>Pousada Serra Verde</h1>
  <img src="imagens/quarto-vista-montanha.jpg"
       alt="Quarto com cama de casal, janela ampla e vista para as montanhas ao amanhecer"
       width="1200" height="800">
  <p>Quartos com varanda, café da manhã colonial e trilhas guiadas.</p>
  <img src="imagens/divisor-floral.png" alt="" width="600" height="40">
  <p>Reservas pelo telefone ou pelo formulário de contato.</p>
</body>''',
"example2_explanation": "A foto do quarto carrega informação de venda, então o alt descreve cama, janela e vista, permitindo a quem não vê a imagem imaginar o ambiente. Já o divisor floral é decoração pura: alt vazio faz o leitor de tela ignorá-lo, em vez de interromper a leitura com uma descrição inútil. As duas imagens declaram dimensões para a página não pular durante o carregamento. A decisão sobre o alt é sempre sobre a função da imagem na página.",
"hands_on": [
"Coloque uma foto qualquer numa pasta imagens ao lado do seu arquivo HTML e insira-a com src relativo.",
"Abra a página e confirme que a imagem aparece; depois renomeie o arquivo e recarregue para ver o ícone de imagem quebrada e o alt em ação.",
"Escreva o alt descrevendo o conteúdo e a função da foto, sem usar as palavras 'imagem' ou 'foto'.",
"Adicione width e height com as dimensões reais e observe o espaço reservado antes do carregamento.",
"Insira uma imagem decorativa com alt vazio e pense em como um leitor de tela trataria cada uma das duas.",
"Teste um caminho errado no src e corrija-o conferindo pasta e nome do arquivo, incluindo maiúsculas e extensão.",
],
"exercise": "Monte a página de um pet shop com um h1, um parágrafo de apresentação, a foto de um cachorro sendo tosado com alt descritivo e dimensões declaradas, e um parágrafo final sobre agendamento. Use caminho relativo para a imagem, dentro de uma pasta imagens.",
"solution_code": '''<body>
  <h1>Pet Shop Bicho Solto</h1>
  <p>Banho, tosa e hidratação para cães e gatos, com agendamento pelo telefone.</p>
  <img src="imagens/tosa-cachorro.jpg"
       alt="Cachorro de pelo branco recebendo tosa higiênica sobre mesa de aço"
       width="900" height="600">
  <p>Agende com um dia de antecedência para garantir o horário da manhã.</p>
</body>''',
"solution_explanation": "A imagem tem src relativo coerente com a pasta, alt que descreve a cena e o serviço, e dimensões que reservam o espaço. O teste de acerto é imaginar a página sem a foto: o alt, lido no lugar dela, deve transmitir a mesma informação essencial. Se o alt fosse só 'cachorro' ou o nome do arquivo, a descrição falharia nesse teste.",
"challenge": "Pegue três imagens de naturezas diferentes, uma foto, um logotipo e um enfeite decorativo, e escreva o alt adequado para cada uma, justificando por que o decorativo merece alt vazio e o logotipo merece o nome da empresa.",
"common_error": "Os erros mais frequentes são esquecer o alt, preenchê-lo com o nome do arquivo ou com 'imagem', e errar o caminho do src, gerando imagem quebrada. Também é comum declarar dimensões com proporção diferente da real, distorcendo a foto. Para diagnosticar imagem quebrada, confira pasta, nome e extensão caractere a caractere, lembrando que servidores diferenciam maiúsculas de minúsculas. Para o alt, aplique o teste de ler a página em voz alta substituindo a imagem pelo texto alternativo.",
"quiz": [
{"question": "Quais atributos são essenciais numa tag <img>?", "answer": "src, com o endereço do arquivo, e alt, com o texto alternativo.", "explanation": "Sem src não há imagem; sem alt, ela é invisível para leitores de tela e buscadores."},
{"question": "Quando o alt deve ficar vazio?", "answer": "Quando a imagem é puramente decorativa.", "explanation": "O alt=\"\" faz o leitor de tela ignorar a imagem em vez de anunciar ruído."},
{"question": "Para que declarar width e height?", "answer": "Para reservar o espaço e evitar saltos de layout no carregamento.", "explanation": "O navegador usa a proporção para segurar o lugar da imagem antes de ela chegar."},
],
"summary": "Você aprendeu a inserir imagens com src e alt, a escrever textos alternativos pela função da imagem e a usar alt vazio para decoração. Viu a importância das dimensões declaradas e uma noção de formatos para cada uso. Imagens acessíveis e bem dimensionadas melhoram a página para todas as pessoas e conexões.",
"next_bridge": "Na próxima aula, imagens ganham companhia: figure e figcaption para agrupar imagem e legenda como uma unidade de significado.",
},
{
"number": 11,
"title": "Figuras e legendas",
"objective": "Ao final desta aula, você saberá agrupar imagens, gráficos e trechos de código com suas legendas usando <figure> e <figcaption>. Você entenderá a diferença entre texto alternativo e legenda visível.",
"explanation": [
"Nem toda imagem da página é apenas ilustração solta no fluxo do texto. Às vezes ela é uma unidade completa de informação, com título ou legenda próprios: a foto de uma reportagem com crédito do fotógrafo, o gráfico de um relatório com a fonte dos dados, o diagrama de um manual com a explicação do que ele mostra. Para esses casos existe o elemento <figure>, que agrupa o conteúdo visual e sua legenda, <figcaption>, declarando que os dois pertencem um ao outro e podem ser movidos juntos sem perder o sentido.",
"A estrutura é simples: dentro do <figure> vai a imagem e um único <figcaption>, que pode ficar antes ou depois dela, conforme o desenho da página. A legenda é texto visível para todo mundo, então ela complementa o alt em vez de repeti-lo. O alt descreve a imagem para quem não a vê; a legenda acrescenta contexto para quem vê: onde a foto foi tirada, quem é o autor, o que o gráfico conclui. Repetir a mesma frase nos dois lugares faz o leitor de tela ouvir a informação duas vezes, o que é cansativo e desnecessário.",
"O <figure> não serve só para imagens. Ele pode envolver um trecho de código com sua explicação, uma citação destacada com a fonte, um vídeo, um mapa incorporado ou até uma tabela que funciona como ilustração do texto. O critério é o agrupamento ser autossuficiente: se você recortasse aquele bloco e o colocasse em outro ponto da página, ou numa lista de figuras, ele continuaria fazendo sentido com a legenda. Se a imagem é apenas enfeite do parágrafo vizinho, sem legenda nem autonomia, o <img> sozinho continua sendo a escolha certa.",
"Usar figure e figcaption traz ganhos práticos. O CSS consegue estilizar o conjunto como um cartão, com borda e fundo próprios, sem classes extras para amarrar imagem e legenda. Leitores de tela anunciam a figura e sua legenda de forma associada. E quem mantém o código enxerga de imediato quais imagens têm legenda e qual texto pertence a qual imagem, evitando o clássico desencontro em que a legenda de uma foto acaba colada na foto errada depois de uma edição apressada.",
],
"code": '''<body>
  <h1>Colheita de café na Serra</h1>
  <p>A safra deste ano superou as expectativas dos produtores da região.</p>
  <figure>
    <img src="imagens/colheita-cafe.jpg"
         alt="Trabalhadores colhendo grãos de café vermelhos em fileiras de cafezais"
         width="1000" height="667">
    <figcaption>Colheita manual na Fazenda Boa Vista, em junho. Foto: Ana Ribeiro.</figcaption>
  </figure>
  <p>Segundo a cooperativa, a produção cresceu 12% em relação ao ano passado.</p>
</body>''',
"code_explanation": [
"`<figure>` — abre o agrupamento autossuficiente de imagem e legenda.",
"`<img ... alt=\"Trabalhadores colhendo grãos...\">` — o alt descreve a cena para quem não vê a foto.",
"`<figcaption>Colheita manual na Fazenda Boa Vista...` — a legenda visível acrescenta local, data e crédito.",
"Alt e legenda se complementam sem repetir a mesma informação.",
"`</figure>` — fecha o conjunto, que pode ser movido inteiro sem perder o sentido.",
],
"example2_title": "Aplicando num relatório de vendas",
"example2_context": "Uma pequena loja quer publicar o gráfico de vendas do trimestre no seu blog interno. O gráfico precisa de legenda com a fonte e a conclusão principal, para ser entendido mesmo fora do texto.",
"code2": '''<body>
  <h1>Resultados do trimestre</h1>
  <p>As vendas cresceram após a reforma da vitrine e a nova linha de produtos.</p>
  <figure>
    <img src="imagens/grafico-vendas.png"
         alt="Gráfico de barras com vendas mensais subindo de 40 mil reais em janeiro para 62 mil em março"
         width="900" height="540">
    <figcaption>Figura 1 — Vendas mensais do primeiro trimestre. Fonte: sistema interno da loja.</figcaption>
  </figure>
  <p>A meta do próximo trimestre é manter o ritmo com a campanha de inverno.</p>
</body>''',
"example2_explanation": "Aqui a divisão de papéis fica clara: o alt resume os dados do gráfico, porque quem não enxerga as barras precisa dos números; a legenda identifica a figura, dá a fonte e permite citar 'Figura 1' no restante do texto. Se alt e legenda dissessem a mesma coisa, faltaria ou o dado ou a referência. Esse cuidado é o que separa uma imagem meramente presente de uma figura de informação completa.",
"hands_on": [
"Crie figuras.html com o exemplo da colheita de café e abra no navegador para ver imagem e legenda agrupadas.",
"Mova o <figcaption> para antes da imagem e observe que a legenda passa a funcionar como título da figura.",
"Reescreva alt e legenda de propósito com o mesmo texto e perceba a redundância; depois diferencie os dois.",
"Transforme um trecho de código qualquer numa figura, com o código dentro de <pre> e uma legenda explicativa.",
"Adicione uma segunda figura à página e numere as legendas como Figura 1 e Figura 2.",
"Apague o <figure> mantendo imagem e parágrafo de legenda, e reflita sobre o que se perde em associação e estilo.",
],
"exercise": "Monte um trecho de página de museu com um h1, um parágrafo sobre uma exposição e uma figura com a foto de uma obra, alt descritivo, dimensões e legenda com nome da obra, autor e ano. O alt não pode repetir a legenda.",
"solution_code": '''<body>
  <h1>Exposição Mestres do Interior</h1>
  <p>A mostra reúne quarenta obras de artistas da região, de 1950 aos dias atuais.</p>
  <figure>
    <img src="imagens/obra-por-do-sol.jpg"
         alt="Pintura a óleo de um campo dourado com uma casa branca ao fundo, sob céu laranja"
         width="1000" height="750">
    <figcaption>Pôr do sol no sítio, de Helena Prado, 1978. Óleo sobre tela.</figcaption>
  </figure>
</body>''',
"solution_explanation": "O alt descreve o que se vê na pintura, enquanto a legenda identifica título, autora, ano e técnica. Juntos, eles atendem quem vê e quem não vê sem redundância. Se a legenda apenas repetisse a descrição da cena, faltaria a ficha da obra; se o alt trouxesse só o título, quem usa leitor de tela não saberia como a pintura é.",
"challenge": "Crie uma galeria simples com três figuras, cada uma com imagem, alt próprio e legenda numerada. Garanta que nenhuma legenda repita o alt correspondente e que as figuras façam sentido fora de ordem.",
"common_error": "Os erros mais comuns são usar <figcaption> fora de um <figure>, colocar duas legendas na mesma figura e repetir o alt na legenda palavra por palavra. Também aparece o <figure> usado como contêiner genérico para qualquer imagem decorativa, sem legenda nem autonomia, o que dilui o significado do elemento. Para diagnosticar, pergunte de cada figura: ela se sustenta sozinha com a legenda? O alt e a legenda dizem coisas diferentes e complementares? Se alguma resposta for não, ajuste a estrutura.",
"quiz": [
{"question": "Qual é a diferença entre alt e figcaption?", "answer": "O alt descreve a imagem para quem não a vê; a legenda é texto visível de contexto.", "explanation": "Eles se complementam e não devem repetir a mesma frase."},
{"question": "Quantos <figcaption> uma figura pode ter?", "answer": "Um único, antes ou depois do conteúdo.", "explanation": "A legenda é uma só por figura, embora possa ter várias frases."},
{"question": "O <figure> serve apenas para imagens?", "answer": "Não; também agrupa código, gráficos, vídeos e citações com legenda.", "explanation": "O critério é o bloco ser autossuficiente com sua legenda."},
],
"summary": "Você aprendeu a agrupar conteúdo visual e legenda com figure e figcaption, diferenciando o papel do alt e o da legenda visível. Viu que a figura é uma unidade autossuficiente, útil para fotos, gráficos e código. Essa associação clara melhora acessibilidade, estilo e manutenção.",
"next_bridge": "Na próxima aula, subimos um nível de organização: header e footer, as regiões de cabeçalho e rodapé que emolduram o conteúdo da página.",
},
{
"number": 12,
"title": "Cabeçalho e rodapé da página: header e footer",
"objective": "Ao final desta aula, você saberá estruturar o cabeçalho e o rodapé da página com <header> e <footer>, e reconhecer quando eles aparecem dentro de artigos e seções. Você evitará confundi-los com head e com divs genéricas.",
"explanation": [
"Quase toda página tem uma faixa superior com logotipo, nome do site e menu, e uma faixa inferior com direitos autorais, contatos e links institucionais. O HTML tem elementos próprios para essas regiões: <header> para o cabeçalho e <footer> para o rodapé. Eles são marcos de navegação, os chamados landmarks, que leitores de tela usam para saltar direto ao topo ou ao fim da página. Usar divs genéricas nesses lugares funciona visualmente, mas esconde a estrutura de quem navega por tecnologia assistiva.",
"Não confunda <header> com <head>: o head é invisível e guarda metadados, enquanto o header é conteúdo visível no corpo da página. Dentro do header costumam viver o nome ou logotipo do site, um slogan curto e a navegação principal, que estudaremos na próxima aula. Se o header é o da página inteira, o título do site pode aparecer como texto comum ou como link para a página inicial, prática consagrada: clicar no logotipo volta para a home. O <h1> da página, por sua vez, geralmente fica no conteúdo principal, descrevendo aquela página específica, e não o site todo.",
"O <footer> reúne as informações de encerramento: aviso de direitos autorais com o ano, endereço, telefone, links para política de privacidade e termos de uso, e às vezes um mapa de links do site. É um conteúdo que se repete em todas as páginas, servindo de rede de segurança para quem não encontrou o que procurava no meio do caminho. Um rodapé bem feito responde às perguntas 'de quem é este site, como falo com eles e onde estão as regras' sem obrigar a pessoa a caçar essas respostas.",
"Um detalhe que amplia o uso: header e footer não existem só no nível da página. Um artigo de blog pode ter seu próprio header, com título, autor e data, e seu próprio footer, com etiquetas e link para comentários. Uma seção de produto pode ter footer com preço e botão de compra. A regra é que eles marcam a introdução e o encerramento do elemento ao qual pertencem, seja a página, um artigo ou uma seção. O que não se deve fazer é aninhar header dentro de header ou footer dentro de footer, nem colocá-los dentro de elementos como address, que veremos adiante.",
],
"code": '''<body>
  <header>
    <p><a href="index.html">Padaria Trigo Dourado</a></p>
    <p>Pães artesanais desde 1998</p>
  </header>

  <main>
    <h1>Nosso cardápio</h1>
    <p>Pães de fermentação natural, bolos e salgados assados na hora.</p>
  </main>

  <footer>
    <p>© 2026 Padaria Trigo Dourado. Todos os direitos reservados.</p>
    <p>Rua das Flores, 123 — São Paulo, SP · (11) 4002-8922</p>
    <p><a href="privacidade.html">Política de privacidade</a></p>
  </footer>
</body>''',
"code_explanation": [
"`<header>` — cabeçalho visível da página, com marca e slogan.",
"`<a href=\"index.html\">Padaria Trigo Dourado</a>` — o nome do site como link para a página inicial, convenção conhecida.",
"`<main>` — conteúdo principal da página, entre cabeçalho e rodapé, que aprofundaremos na aula 14.",
"`<h1>Nosso cardápio</h1>` — título desta página específica, dentro do conteúdo principal.",
"`<footer>` — rodapé com direitos autorais, endereço, telefone e link institucional.",
"O símbolo © e o ano identificam a titularidade do conteúdo.",
],
"example2_title": "Aplicando num artigo de blog",
"example2_context": "Um blog de jardinagem publica um artigo sobre compostagem. Além do cabeçalho e rodapé do site, o próprio artigo ganha header com título e autoria e footer com etiquetas.",
"code2": '''<body>
  <header>
    <p><a href="index.html">Quintal Vivo</a> — jardinagem para apartamentos</p>
  </header>

  <main>
    <article>
      <header>
        <h1>Compostagem sem cheiro em apartamento</h1>
        <p>Por Marina Souza, em 10 de dezembro de 2026</p>
      </header>
      <p>Com uma composteira de caixas empilhadas, é possível transformar
         restos de cozinha em adubo sem atrair mosquinhas.</p>
      <footer>
        <p>Etiquetas: compostagem, apartamento, sustentabilidade</p>
      </footer>
    </article>
  </main>

  <footer>
    <p>© 2026 Quintal Vivo. Feito com carinho e terra nas unhas.</p>
  </footer>
</body>''',
"example2_explanation": "Existem dois headers e dois footers, cada um no seu escopo: o do site apresenta a marca, o do artigo apresenta título e autoria; o do artigo encerra com etiquetas, o do site com direitos autorais. Essa repetição em níveis diferentes é válida e desejável, porque cada elemento marca introdução e encerramento do seu dono. Leitores de tela distinguem o cabeçalho da página dos cabeçalhos internos pelo contexto.",
"hands_on": [
"Crie pagina.html com header, main e footer seguindo o exemplo da padaria e abra no navegador.",
"Troque o nome da padaria pelo nome de um negócio inventado por você, mantendo o link para index.html.",
"Adicione ao footer um link para uma página de termos de uso e um e-mail de contato com mailto.",
"Crie um artigo dentro do main com header e footer próprios, como no exemplo do blog.",
"Use o painel de acessibilidade das ferramentas de desenvolvedor para localizar os marcos banner e contentinfo, que correspondem a header e footer da página.",
"Substitua temporariamente header e footer por divs e perceba que visualmente nada muda, mas os marcos somem da árvore de acessibilidade; depois reverta.",
],
"exercise": "Monte a moldura completa da página de uma escola de música: header com nome da escola linkando para a home e um slogan, main com h1 e parágrafo sobre o curso em destaque, e footer com direitos autorais de 2026, endereço, telefone e link para a política de privacidade.",
"solution_code": '''<body>
  <header>
    <p><a href="index.html">Escola Som Livre</a></p>
    <p>Música para todas as idades, desde 2010</p>
  </header>

  <main>
    <h1>Violão para iniciantes</h1>
    <p>Turmas pequenas, material incluso e primeira aula gratuita.</p>
  </main>

  <footer>
    <p>© 2026 Escola Som Livre. Todos os direitos reservados.</p>
    <p>Avenida Central, 500 — Belo Horizonte, MG · (31) 3222-1010</p>
    <p><a href="privacidade.html">Política de privacidade</a></p>
  </footer>
</body>''',
"solution_explanation": "A moldura está completa e semântica: marca clicável e slogan no header, conteúdo da página no main com seu h1, e informações institucionais no footer. O teste é imaginar a mesma moldura repetida nas outras páginas do site, mudando só o main. Se header ou footer precisassem mudar a cada página, provavelmente conteúdo específico vazou para a moldura.",
"challenge": "Acrescente ao footer um pequeno mapa do site com links para as principais páginas, agrupados numa lista. Pense em quais links merecem estar no rodapé de todas as páginas e quais seriam excesso.",
"common_error": "Os erros mais comuns são confundir <header> com <head>, colocando metadados no corpo ou conteúdo visível no head, e usar divs genéricas para topo e rodapé, perdendo os marcos de acessibilidade. Outro deslize é repetir o <h1> do site em todas as páginas dentro do header, competindo com o título específico de cada página. Para diagnosticar, verifique se existe um header e um footer de página, se o h1 descreve a página atual e se a árvore de acessibilidade mostra os marcos esperados.",
"quiz": [
{"question": "Qual é a diferença entre <head> e <header>?", "answer": "O head guarda metadados invisíveis; o header é o cabeçalho visível da página.", "explanation": "São elementos diferentes, apesar dos nomes parecidos."},
{"question": "O que costuma viver no footer da página?", "answer": "Direitos autorais, contato e links institucionais.", "explanation": "É o encerramento repetido em todas as páginas do site."},
{"question": "Um artigo pode ter seu próprio header e footer?", "answer": "Sim, marcando introdução e encerramento do artigo.", "explanation": "Header e footer valem para a página e também para artigos e seções."},
],
"summary": "Você aprendeu a emoldurar páginas com header e footer semânticos, a diferenciar header de head e a usar esses elementos também dentro de artigos. Viu que eles funcionam como marcos de navegação para tecnologias assistivas. Com a moldura pronta, falta a peça que liga as páginas dentro dela.",
"next_bridge": "Na próxima aula, o menu principal ganha seu elemento próprio: o <nav>, com as boas práticas de listas de links e identificação de navegações múltiplas.",
},
{
"number": 13,
"title": "Navegação principal: nav",
"objective": "Ao final desta aula, você saberá marcar menus de navegação com <nav> e listas de links, identificar a página atual e rotular navegações quando houver mais de uma. Você saberá o que não deve ir dentro de um nav.",
"explanation": [
"O elemento <nav> marca um bloco de links de navegação importante: o menu principal do site, um sumário do artigo, a trilha de migalhas de pão ou a paginação de uma lista. Ele é um marco de acessibilidade, e leitores de tela oferecem atalho direto para ele, além de permitir pular o menu e ir ao conteúdo. Nem todo conjunto de links merece um nav: os links soltos dentro de um parágrafo ou a fileira de links institucionais do rodapé, em geral, não precisam. Reservar o nav para navegação de verdade mantém o mapa da página limpo.",
"A estrutura consagrada do menu é uma lista de links: um <ul> dentro do <nav>, com cada item contendo um <a>. A lista comunica quantas opções existem e permite estilizar o menu em linha ou coluna com CSS, sem mudar o HTML. Menus com subitens usam listas aninhadas, como aprendemos nas aulas de listas. Essa combinação de nav, ul, li e a é tão padrão que qualquer pessoa desenvolvedora reconhece um menu só de olhar o código, e tecnologias assistivas anunciam 'navegação, lista com cinco itens', dando o tamanho do menu antes de percorrê-lo.",
"Quando a página tem mais de um nav, como menu principal e sumário do artigo, é preciso diferenciá-los com um rótulo acessível, usando aria-label: aria-label=\"Navegação principal\" e aria-label=\"Sumário do artigo\". Sem rótulo, o leitor de tela anuncia apenas 'navegação' duas vezes, e a pessoa não sabe qual é qual. Com um único nav, o rótulo é dispensável. Esse é um dos poucos usos de ARIA que vale aprender cedo, porque resolve um problema real com uma linha de código; aprofundaremos ARIA mais adiante na trilha.",
"Outro cuidado é indicar em qual página a pessoa está. Visualmente, o item do menu correspondente costuma ganhar destaque; semanticamente, isso se faz com aria-current=\"page\" no link da página atual. Assim, quem usa leitor de tela ouve 'página atual' junto ao item, em vez de precisar adivinhar. Em muitos sites, o link da página atual continua clicável e apenas recarrega a página, o que é aceitável; o importante é a indicação existir tanto no visual quanto no código.",
],
"code": '''<body>
  <header>
    <p><a href="index.html">Padaria Trigo Dourado</a></p>
    <nav aria-label="Navegação principal">
      <ul>
        <li><a href="index.html">Início</a></li>
        <li><a href="cardapio.html" aria-current="page">Cardápio</a></li>
        <li><a href="encomendas.html">Encomendas</a></li>
        <li><a href="contato.html">Contato</a></li>
      </ul>
    </nav>
  </header>

  <main>
    <h1>Nosso cardápio</h1>
    <p>Pães, bolos e salgados assados ao longo do dia.</p>
  </main>
</body>''',
"code_explanation": [
"`<nav aria-label=\"Navegação principal\">` — marca o menu e o rotula, preparando para possíveis outros navs.",
"`<ul>` com itens `<li>` — a lista comunica quantas opções o menu tem.",
"Cada `<a href=\"...\">` leva a uma página do site, com texto curto e claro.",
"`aria-current=\"page\"` no link Cardápio — indica semanticamente a página atual.",
"O nav vive dentro do header, o lugar clássico do menu principal.",
],
"example2_title": "Aplicando num artigo com sumário",
"example2_context": "Um guia longo sobre compostagem tem, além do menu do site, um sumário com links para as seções do próprio artigo. São duas navegações, e cada uma precisa do seu rótulo.",
"code2": '''<body>
  <header>
    <p><a href="index.html">Quintal Vivo</a></p>
    <nav aria-label="Navegação principal">
      <ul>
        <li><a href="index.html">Início</a></li>
        <li><a href="artigos.html" aria-current="page">Artigos</a></li>
        <li><a href="cursos.html">Cursos</a></li>
      </ul>
    </nav>
  </header>

  <main>
    <h1>Compostagem sem cheiro em apartamento</h1>
    <nav aria-label="Sumário do artigo">
      <ul>
        <li><a href="#materiais">Materiais necessários</a></li>
        <li><a href="#montagem">Montagem da composteira</a></li>
        <li><a href="#cuidados">Cuidados semanais</a></li>
      </ul>
    </nav>
    <h2 id="materiais">Materiais necessários</h2>
    <p>Três caixas plásticas empilháveis, torneira e minhocas californianas.</p>
    <h2 id="montagem">Montagem da composteira</h2>
    <p>Faça furos no fundo das duas caixas superiores e empilhe sobre a terceira.</p>
    <h2 id="cuidados">Cuidados semanais</h2>
    <p>Alterne camadas de restos úmidos e material seco, como folhas e serragem.</p>
  </main>
</body>''',
"example2_explanation": "Os dois navs têm rótulos diferentes, então quem navega por marcos distingue o menu do site do sumário do artigo. Os links do sumário apontam para identificadores das seções, com href começando por cerquilha, e cada título carrega o id correspondente. Esse padrão de sumário é um presente para artigos longos: a pessoa vê a estrutura inteira e salta direto ao trecho que procura.",
"hands_on": [
"Crie menu.html com header, nav de quatro itens e main, seguindo o exemplo da padaria.",
"Crie as páginas ligadas, mesmo que só com um título, e navegue pelo menu conferindo cada destino.",
"Mova o aria-current=\"page\" para o item correspondente em cada página criada.",
"Adicione um segundo nav de sumário numa página longa e rotule os dois com aria-label diferentes.",
"Use as ferramentas de desenvolvedor para inspecionar os marcos de navegação e seus rótulos.",
"Retire a lista e deixe os links soltos dentro do nav; perceba a perda de estrutura e restaure a lista.",
],
"exercise": "Monte o topo da página de uma clínica de fisioterapia: header com o nome da clínica linkando para a home e nav principal com Início, Serviços, Equipe e Agendamento, marcando Serviços como página atual. Inclua um main com h1 e parágrafo coerentes.",
"solution_code": '''<body>
  <header>
    <p><a href="index.html">Clínica Movimento</a></p>
    <nav aria-label="Navegação principal">
      <ul>
        <li><a href="index.html">Início</a></li>
        <li><a href="servicos.html" aria-current="page">Serviços</a></li>
        <li><a href="equipe.html">Equipe</a></li>
        <li><a href="agendamento.html">Agendamento</a></li>
      </ul>
    </nav>
  </header>

  <main>
    <h1>Nossos serviços</h1>
    <p>Fisioterapia esportiva, pilates clínico e reabilitação pós-cirúrgica.</p>
  </main>
</body>''',
"solution_explanation": "O menu está dentro do header, estruturado como lista de links, rotulado e com a página atual indicada por aria-current. O critério de acerto inclui a coerência: o h1 do main confirma que estamos em Serviços, combinando com o item marcado. Se o aria-current apontasse para outro item, quem usa leitor de tela receberia informação contraditória.",
"challenge": "Acrescente ao menu um item com submenu usando lista aninhada, por exemplo Serviços com Fisioterapia e Pilates dentro. Reflita sobre como esse submenu seria operado só com teclado, tema que retomaremos em acessibilidade.",
"common_error": "Os erros frequentes são envolver qualquer grupo de links em nav, inclusive os do rodapé e os do meio do texto, diluindo o marco de navegação, e esquecer de rotular quando há dois navs na página. Também é comum marcar a página atual só com uma classe visual, sem aria-current, deixando a informação invisível para leitores de tela. Para diagnosticar, liste os marcos da página nas ferramentas de acessibilidade: cada nav deve ser uma navegação importante e ter rótulo se houver mais de um.",
"quiz": [
{"question": "Todo conjunto de links deve ficar dentro de <nav>?", "answer": "Não, só blocos importantes de navegação.", "explanation": "Links no texto e no rodapé, em geral, não precisam do marco nav."},
{"question": "Quando o aria-label no nav se torna necessário?", "answer": "Quando há mais de um nav na página.", "explanation": "Os rótulos permitem distinguir menu principal, sumário e outras navegações."},
{"question": "Como indicar a página atual no menu?", "answer": "Com aria-current=\"page\" no link correspondente.", "explanation": "Assim a indicação existe no visual e também para leitores de tela."},
],
"summary": "Você aprendeu a marcar menus com nav e lista de links, a rotular navegações múltiplas e a indicar a página atual com aria-current. Entendeu que nav é para navegação importante, não para qualquer grupo de links. O topo da página agora está completo e acessível.",
"next_bridge": "Na próxima aula, o miolo da página: main, section e article, os elementos que organizam o conteúdo principal em blocos com significado.",
},
{
"number": 14,
"title": "Conteúdo principal: main, section e article",
"objective": "Ao final desta aula, você saberá delimitar o conteúdo principal com <main> e dividir esse conteúdo em <section> e <article> com critério. Você decidirá entre os dois sem cair nas armadilhas mais comuns.",
"explanation": [
"O elemento <main> envolve o conteúdo principal e único da página: aquilo que muda de uma página para outra e que não se repete no site inteiro, como o artigo, a lista de produtos ou o formulário de contato. Deve existir um único main visível por página, e ele não pode ficar dentro de header, footer, nav ou aside. Para quem usa leitor de tela, o main é o atalho mais valioso da página, pois permite pular cabeçalho e menu e cair direto no conteúdo. Páginas sem main obrigam a pessoa a atravessar a moldura inteira a cada visita.",
"Dentro do main, o conteúdo se divide em blocos temáticos com <section>: uma seção é um agrupamento de conteúdo relacionado, geralmente com um título próprio. A página de um restaurante pode ter seções de história, cardápio e reservas; a de um curso, seções de programa, professores e valores. A pergunta que valida uma section é: ela tem um tema identificável e mereceria um título no sumário da página? Se a resposta for não, provavelmente é só um agrupamento visual, caso de div, que veremos em breve.",
"O <article> é um conteúdo autossuficiente e reutilizável: um post de blog, uma notícia, um comentário, um cartão de produto, um anúncio. O teste clássico é imaginar aquele bloco publicado sozinho, num leitor de feeds ou em outro site; se ele continua fazendo sentido completo, é article. Numa página de blog, cada post resumido na listagem é um article; numa página de artigo único, o texto inteiro é um article, que pode conter sections internas para suas partes. Article e section podem se aninhar nos dois sentidos, conforme a estrutura do conteúdo.",
"A confusão entre section e article é a dúvida mais comum de quem aprende HTML semântico, e a boa notícia é que raramente ela é fatal: o importante é usar os marcos principais e títulos coerentes. Como regra prática, se o bloco tem autor, data e poderia ser distribuído separadamente, prefira article; se é apenas uma parte temática de um todo maior, prefira section. Evite criar sections sem título apenas para agrupar coisas para o CSS, e evite embrulhar a página inteira num article genérico quando ela é, na verdade, uma página institucional comum.",
],
"code": '''<body>
  <header>
    <p><a href="index.html">Quintal Vivo</a></p>
  </header>

  <main>
    <h1>Artigos recentes</h1>

    <article>
      <h2>Compostagem sem cheiro em apartamento</h2>
      <p>Por Marina Souza, em 10 de dezembro de 2026</p>
      <p>Transforme restos de cozinha em adubo com caixas empilhadas.</p>
      <p><a href="compostagem.html">Leia o artigo sobre compostagem</a></p>
    </article>

    <article>
      <h2>Ervas aromáticas na janela</h2>
      <p>Por João Pedro, em 3 de dezembro de 2026</p>
      <p>Manjericão, alecrim e hortelã em vasos pequenos e bem drenados.</p>
      <p><a href="ervas.html">Leia o artigo sobre ervas aromáticas</a></p>
    </article>
  </main>

  <footer>
    <p>© 2026 Quintal Vivo</p>
  </footer>
</body>''',
"code_explanation": [
"`<main>` — único na página, guarda o conteúdo que muda de página para página.",
"`<h1>Artigos recentes</h1>` — título da página, dentro do main.",
"Cada `<article>` é um post autossuficiente, com título, autoria, resumo e link.",
"`<h2>` dentro de cada article — título do post, um nível abaixo do h1 da página.",
"Header e footer ficam fora do main, porque se repetem no site inteiro.",
],
"example2_title": "Aplicando numa página de curso",
"example2_context": "A página do curso de violão não é um artigo distribuível, mas um todo dividido em temas: programa, professores e investimento. Aqui, sections com títulos organizam melhor que articles.",
"code2": '''<body>
  <main>
    <h1>Curso de violão para iniciantes</h1>
    <p>Do primeiro acorde à primeira música completa, em 12 semanas.</p>

    <section>
      <h2>Programa do curso</h2>
      <p>Acordes abertos, ritmo, leitura de cifras e repertório popular.</p>
    </section>

    <section>
      <h2>Professores</h2>
      <p>Aulas com músicos experientes em ensino para adultos.</p>
    </section>

    <section>
      <h2>Investimento</h2>
      <p>Mensalidade acessível, material incluso e primeira aula gratuita.</p>
    </section>
  </main>
</body>''',
"example2_explanation": "Cada section tem tema e título próprios, formando um sumário natural da página: programa, professores e investimento. Nenhum bloco faria sentido publicado sozinho fora da página do curso, então article não se aplica. Se amanhã a escola publicar depoimentos de alunos, cada depoimento poderia ser um article dentro de uma section de depoimentos, combinando os dois elementos.",
"hands_on": [
"Crie conteudo.html com header, main com dois articles e footer, seguindo o exemplo do blog.",
"Adicione um terceiro article de post e observe como a estrutura se repete sem esforço.",
"Transforme uma página institucional simples em main com três sections tituladas.",
"Aplique o teste do article a cada bloco: ele faria sentido sozinho num leitor de feeds?",
"Verifique nas ferramentas de acessibilidade se existe um único marco main na página.",
"Tente colocar um segundo main na página e reflita sobre por que isso quebra o atalho de navegação.",
],
"exercise": "Monte o main da página inicial de uma livraria com h1 de boas-vindas, uma section de lançamentos contendo dois articles de livros, cada um com h3, autor e resumo curto, e uma section de eventos com um parágrafo. Mantenha a hierarquia de títulos coerente.",
"solution_code": '''<main>
  <h1>Livraria Páginas Vivas</h1>
  <p>Novidades, clássicos e um café para acompanhar a leitura.</p>

  <section>
    <h2>Lançamentos da semana</h2>

    <article>
      <h3>O rio que cantava</h3>
      <p>Por Helena Prado</p>
      <p>Romance sobre três gerações de uma família ribeirinha.</p>
    </article>

    <article>
      <h3>Manual do jardineiro urbano</h3>
      <p>Por Carlos Menezes</p>
      <p>Guia prático para cultivar temperos e hortaliças em vasos.</p>
    </article>
  </section>

  <section>
    <h2>Eventos</h2>
    <p>Clube de leitura toda quinta-feira, às 19h, com entrada gratuita.</p>
  </section>
</main>''',
"solution_explanation": "A section de lançamentos agrupa tematicamente os livros, e cada livro é um article autossuficiente com título em h3, respeitando a descida h1, h2, h3. A section de eventos fecha o main com seu próprio tema. A combinação mostra que section e article não competem: eles se aninham conforme o conteúdo pede.",
"challenge": "Pegue a página inicial de um portal de notícias e classifique os blocos principais como section ou article, justificando cada escolha com o teste da autossuficiência. Anote os casos duvidosos e como você decidiria.",
"common_error": "Os erros mais comuns são ter dois elementos main, colocar o main dentro do header ou do footer e usar section como div genérica sem título para agrupar qualquer coisa. Também aparece o article embrulhando a página inteira sem necessidade. Para diagnosticar, conte os mains, confira se cada section tem título e aplique o teste da autossuficiência aos articles. Se uma section não merece título no sumário, ela provavelmente deveria ser uma div.",
"quiz": [
{"question": "Quantos elementos <main> visíveis uma página deve ter?", "answer": "Um único.", "explanation": "Ele marca o conteúdo principal e único, atalho essencial para leitores de tela."},
{"question": "Qual é o teste para reconhecer um <article>?", "answer": "Ele faria sentido publicado sozinho, fora da página.", "explanation": "Posts, notícias e cartões de produto são autossuficientes e reutilizáveis."},
{"question": "Quando uma <section> está bem usada?", "answer": "Quando agrupa um tema identificável, geralmente com título.", "explanation": "Sem tema nem título, o agrupamento é só visual e pede div."},
],
"summary": "Você aprendeu a delimitar o conteúdo principal com um único main e a dividir esse conteúdo em sections temáticas e articles autossuficientes, inclusive aninhando os dois. Essa é a espinha dorsal semântica das páginas de conteúdo. Com moldura, menu e miolo prontos, falta o conteúdo que acompanha sem ser o centro.",
"next_bridge": "Na próxima aula, o <aside>: barras laterais, caixas de destaque e conteúdos complementares que conversam com o principal sem fazer parte dele.",
},
{
"number": 15,
"title": "Conteúdo complementar: aside",
"objective": "Ao final desta aula, você saberá usar <aside> para conteúdo relacionado, mas não essencial, como barras laterais, caixas de destaque e notas. Você distinguirá o aside da página do aside dentro de um artigo.",
"explanation": [
"O elemento <aside> marca conteúdo complementar: algo relacionado ao que está ao redor, mas que não faz parte do fluxo principal e poderia ser removido sem quebrar o sentido do restante. Barras laterais com links relacionados, caixas de 'você também pode gostar', glossários rápidos, citações destacadas e anúncios são usos típicos. O teste prático é a remoção: se você apagar o aside e o texto principal continuar completo e coerente, o uso está correto; se faltar um pedaço essencial da explicação, aquele conteúdo pertencia ao fluxo principal.",
"Existem dois escopos principais. O aside de página, filho do body ou irmão do main, traz complementos do site ou da página inteira: artigos mais lidos, categorias, newsletter. O aside de artigo, dentro de um <article> ou <section>, traz complementos daquele texto específico: uma definição rápida de um termo, um dado curioso, uma citação em destaque. Leitores de tela tratam o aside como marco complementar e permitem saltar até ele ou ignorá-lo, conforme o interesse de quem lê, o que só funciona se o conteúdo for realmente complementar.",
"Um erro de interpretação frequente é achar que aside significa 'coluna lateral visual'. O nome sugere posição, mas o significado é de relação com o conteúdo, não de lugar na tela. Um aside pode aparecer no meio do artigo, como caixa destacada entre parágrafos, e uma coluna lateral pode conter, por exemplo, a navegação principal, que continua sendo nav. Quem decide a posição visual é o CSS; o HTML só declara que aquele bloco é complementar. Confundir os dois planos leva a marcar como aside coisas que são, na verdade, navegação ou conteúdo principal disfarçado.",
"Como os demais blocos semânticos, o aside se beneficia de um título próprio, geralmente um h2 ou h3 conforme o nível do contexto, como 'Artigos relacionados' ou 'Você sabia?'. O título ajuda quem escaneia a página e dá nome ao marco para tecnologias assistivas, especialmente quando há mais de um aside. Também vale manter o conteúdo do aside curto e focado: se ele cresce a ponto de competir com o artigo, provavelmente virou uma section ou um article próprio e merece promoção na estrutura.",
],
"code": '''<body>
  <main>
    <article>
      <h1>Compostagem sem cheiro em apartamento</h1>
      <p>Com caixas empilhadas e minhocas, restos de cozinha viram adubo
         em poucas semanas, sem atrair mosquinhas.</p>
      <aside>
        <h2>Você sabia?</h2>
        <p>Uma família de quatro pessoas produz cerca de 200 kg de restos
           orgânicos por ano, que podem virar adubo em vez de lixo.</p>
      </aside>
      <p>O segredo está em alternar camadas úmidas e secas a cada adição.</p>
    </article>
  </main>
</body>''',
"code_explanation": [
"`<aside>` dentro do article — complemento daquele texto específico, não da página inteira.",
"`<h2>Você sabia?</h2>` — título próprio que nomeia a caixa complementar.",
"O dado curioso enriquece a leitura, mas o artigo funciona sem ele.",
"O parágrafo seguinte retoma o fluxo principal depois da caixa.",
"Visualmente, o CSS pode destacar essa caixa com fundo e borda.",
],
"example2_title": "Aplicando numa página de produto",
"example2_context": "A página de um fone de ouvido tem a descrição principal e, ao lado, complementos de compra: produtos relacionados e informações de troca. Nada disso é a descrição do produto, mas tudo ajuda a decisão.",
"code2": '''<body>
  <main>
    <h1>Fone SomClaro Pro</h1>
    <p>Cancelamento de ruído, 30 horas de bateria e microfone para chamadas.</p>
    <p>Preço: R$ 499,00 em até 10 vezes sem juros.</p>
  </main>

  <aside>
    <h2>Quem viu este produto também viu</h2>
    <ul>
      <li><a href="caixa-ecomini.html">Caixa de som EcoMini</a></li>
      <li><a href="fone-esporte.html">Fone SomClaro Esporte</a></li>
    </ul>
    <h2>Trocas e devoluções</h2>
    <p>Você tem 30 dias para trocar ou devolver, sem custo de frete.</p>
  </aside>
</body>''',
"example2_explanation": "O aside aqui é de página, irmão do main, porque os complementos dizem respeito à compra como um todo, não a um parágrafo específico. Produtos relacionados e política de troca ajudam a decisão, mas a página do produto continua completa sem eles, passando no teste da remoção. Os títulos internos organizam os dois complementos e nomeiam o marco para quem navega por acessibilidade.",
"hands_on": [
"Crie complementar.html com o artigo de compostagem e a caixa 'Você sabia?' e abra no navegador.",
"Remova o aside temporariamente e confirme que o artigo continua completo e coerente.",
"Adicione um aside de página, depois do main, com links para artigos relacionados.",
"Coloque títulos h2 nos dois asides e confira a hierarquia em relação ao h1.",
"Inspecione os marcos de acessibilidade e localize o marco complementar.",
"Pense num conteúdo essencial do artigo e tente colocá-lo no aside; perceba o desconforto e devolva-o ao fluxo principal.",
],
"exercise": "Monte a página de um artigo sobre corrida de rua com main e article contendo título, dois parágrafos e um aside interno com uma dica rápida de hidratação. Depois do main, acrescente um aside de página com links para dois artigos relacionados, com título próprio.",
"solution_code": '''<body>
  <main>
    <article>
      <h1>Primeiros 5 km sem sofrimento</h1>
      <p>Alterne corrida e caminhada nas primeiras semanas para o corpo
         se adaptar sem lesões.</p>
      <aside>
        <h2>Dica rápida</h2>
        <p>Beba água antes, durante e depois do treino, mesmo sem sede.</p>
      </aside>
      <p>Registre cada treino num caderno ou aplicativo para ver o progresso.</p>
    </article>
  </main>

  <aside>
    <h2>Continue lendo</h2>
    <ul>
      <li><a href="tenis-corrida.html">Como escolher o tênis de corrida</a></li>
      <li><a href="alongamento.html">Alongamentos para depois do treino</a></li>
    </ul>
  </aside>
</body>''',
"solution_explanation": "Os dois asides têm escopos diferentes e títulos próprios: a dica complementa o artigo por dentro, e os links complementam a página por fora do main. Ambos passam no teste da remoção, pois o artigo e a página funcionam sem eles. Se a dica de hidratação fosse parte essencial do método, ela deveria estar num parágrafo comum do artigo.",
"challenge": "Transforme uma citação marcante de um artigo numa caixa de destaque com aside, contendo apenas a frase em destaque. Reflita sobre quando a citação destacada é complemento e quando ela deveria permanecer no fluxo do texto.",
"common_error": "O erro mais comum é usar aside como sinônimo de coluna lateral, colocando nele navegação principal ou conteúdo essencial só porque visualmente fica ao lado. Outro deslize é encher a página de asides sem título, criando marcos complementares anônimos e confusos. Para diagnosticar, aplique o teste da remoção a cada aside e confira se ele tem título que o identifique. Se o conteúdo é indispensável ou é navegação, promova-o ao elemento correto.",
"quiz": [
{"question": "Qual é o teste para validar um <aside>?", "answer": "Removê-lo sem que o conteúdo principal perca o sentido.", "explanation": "Aside é complemento relacionado, nunca pedaço essencial do fluxo."},
{"question": "Aside significa coluna lateral?", "answer": "Não; significa conteúdo complementar, em qualquer posição visual.", "explanation": "A posição é decisão do CSS; o HTML declara a relação com o conteúdo."},
{"question": "Qual a diferença entre aside de página e de artigo?", "answer": "O de página complementa o todo; o de artigo, aquele texto específico.", "explanation": "O escopo é dado pelo elemento pai: body ou article/section."},
],
"summary": "Você aprendeu a marcar conteúdo complementar com aside, nos escopos de página e de artigo, sempre com título próprio e passando no teste da remoção. Entendeu que aside é relação de conteúdo, não posição na tela. Com isso, o mapa semântico da página está quase completo.",
"next_bridge": "Na próxima aula, os elementos sem significado próprio: div e span, quando usá-los para agrupar e estilizar sem poluir a semântica.",
},
{
"number": 16,
"title": "Div e span: agrupando sem significado",
"objective": "Ao final desta aula, você saberá usar <div> e <span> como contêineres genéricos para agrupar e estilizar, sem substituir elementos semânticos. Você reconhecerá a 'divite', o excesso de divs, e saberá evitá-la.",
"explanation": [
"Depois de conhecer tantos elementos com significado, chegamos aos dois que não significam nada: <div> e <span>. A div é um contêiner genérico de bloco, que ocupa a largura disponível e quebra a linha antes e depois; o span é um contêiner genérico em linha, que envolve um trecho dentro do texto sem quebrar nada. Eles existem para quando você precisa agrupar elementos para aplicar estilo ou comportamento, mas nenhum elemento semântico descreve aquele agrupamento. São ferramentas legítimas, desde que sejam a última opção, não a primeira.",
"O uso correto da div aparece em situações como envolver um conjunto de cartões para o CSS organizar em grade, criar uma caixa de destaque puramente visual ou agrupar campos de um formulário para alinhamento. O span aparece ao destacar visualmente uma palavra para o CSS pintar de outra cor, ou ao marcar um trecho que o JavaScript vai atualizar, como um contador. Nos dois casos, o agrupamento serve à apresentação ou ao comportamento, sem carregar significado próprio para leitores de tela e buscadores.",
"O problema surge quando div e span substituem tudo: página feita só de divs, com classes como cabecalho, menu, conteudo e rodape, é o que a comunidade chama de divite. Visualmente pode ficar idêntica à versão semântica, mas perde os marcos de acessibilidade, a estrutura para buscadores e a clareza para quem mantém o código. A regra de decisão é simples e vale decorar: se existe um elemento semântico que descreve o bloco, use-o; a div entra apenas quando nenhum descreve. Header, nav, main, article, section, aside e footer cobrem a maioria das regiões de uma página.",
"Quando a div ou o span forem necessários, as classes dão nome ao agrupamento para o CSS e o JavaScript o encontrarem, como class=\"cartao-produto\" ou class=\"preco\". Nomes de classe claros e consistentes funcionam como documentação do layout. Também vale evitar aninhamentos profundos sem necessidade: cada div extra é uma camada que alguém terá de entender depois. Antes de adicionar uma div, pergunte se o estilo não poderia ir direto no elemento que já existe; muitas vezes, pode.",
],
"code": '''<body>
  <main>
    <h1>Produtos em destaque</h1>
    <div class="grade-produtos">
      <article class="cartao-produto">
        <h2>Fone SomClaro Pro</h2>
        <p>Cancelamento de ruído e 30 horas de bateria.</p>
        <p class="preco">R$ <span class="valor">499</span>,00</p>
      </article>
      <article class="cartao-produto">
        <h2>Caixa de som EcoMini</h2>
        <p>Som potente em tamanho compacto, com Bluetooth.</p>
        <p class="preco">R$ <span class="valor">299</span>,00</p>
      </article>
    </div>
  </main>
</body>''',
"code_explanation": [
"`<div class=\"grade-produtos\">` — agrupa os cartões só para o CSS organizar a grade; não há elemento semântico para 'grade'.",
"Cada produto continua sendo um `<article>`, porque é conteúdo autossuficiente.",
"`<span class=\"valor\">499</span>` — marca o número dentro do preço para estilo ou atualização via JavaScript.",
"A div não substitui main nem article; ela apenas envolve o conjunto.",
"As classes nomeiam os agrupamentos de forma clara para quem mantém o código.",
],
"example2_title": "Aplicando num aviso destacado",
"example2_context": "Uma escola quer uma caixa visual de aviso na página de matrículas, com fundo colorido, e destacar a data limite dentro da frase. O agrupamento é puramente visual, caso clássico de div e span.",
"code2": '''<body>
  <main>
    <h1>Matrículas abertas</h1>
    <div class="caixa-aviso">
      <p>As matrículas para o próximo semestre vão até
         <span class="data-limite">20 de janeiro</span>.
         Garanta sua vaga com desconto de matrícula antecipada.</p>
    </div>
    <p>Confira os cursos disponíveis e os horários de cada turma.</p>
  </main>
</body>''',
"example2_explanation": "A div cria a caixa que o CSS vai pintar e espaçar; o span marca a data para receber cor ou peso diferentes. Nenhum dos dois carrega significado: se a data fosse realmente crítica, mereceria também um <strong>, e se a caixa fosse um complemento do conteúdo, poderia ser um aside. A escolha genérica aqui é honesta porque o objetivo declarado é apenas apresentação.",
"hands_on": [
"Crie agrupando.html com a grade de produtos e abra no navegador, notando que sem CSS a div é invisível.",
"Troque temporariamente os articles por divs e compare o que se perde na árvore de acessibilidade; depois reverta.",
"Use um span para marcar uma palavra de um parágrafo e imagine o CSS pintando-a de outra cor.",
"Reescreva um trecho de página feito só de divs com classes, substituindo cada uma pelo elemento semântico equivalente.",
"Conte as divs aninhadas de uma página qualquer e pergunte, de cada uma, se ela é realmente necessária.",
"Nomeie as classes de um agrupamento seu com nomes claros, como cartao, grade e preco, evitando nomes como caixa1 e azul.",
],
"exercise": "Monte a seção de depoimentos de uma academia: um main com h1, uma div agrupando dois articles de depoimento, cada um com o texto entre aspas e o nome do aluno, sendo o nome marcado com span de classe autor. Não use div onde um elemento semântico servir.",
"solution_code": '''<main>
  <h1>O que dizem nossos alunos</h1>
  <div class="grade-depoimentos">
    <article class="depoimento">
      <p>Perdi oito quilos em quatro meses com o acompanhamento da equipe.</p>
      <p><span class="autor">Fernanda Lima</span>, aluna desde 2024</p>
    </article>
    <article class="depoimento">
      <p>As aulas de pilates acabaram com a minha dor nas costas.</p>
      <p><span class="autor">Roberto Alves</span>, aluno desde 2023</p>
    </article>
  </div>
</main>''',
"solution_explanation": "A div agrupa os depoimentos para o layout em grade, cada depoimento é um article autossuficiente e o span marca o autor para estilização. Nenhum elemento semântico foi substituído por genérico. O critério de acerto é justificar cada div e span pela apresentação, e cada elemento semântico pelo significado.",
"challenge": "Encontre uma página real e inspecione o código dela nas ferramentas de desenvolvedor, contando quantas divs existem e quantos elementos semânticos de região. Escreva um parágrafo avaliando se há sinais de divite e o que você mudaria.",
"common_error": "O erro clássico é a divite: construir a página inteira com divs e classes, ignorando header, nav, main, article e footer. O visual pode estar perfeito, mas acessibilidade, busca e manutenção sofrem. Outro deslize é usar span para fingir títulos ou botões clicáveis. Para diagnosticar, procure classes com nomes de regiões semânticas, como class=\"menu\" numa div: quase sempre ali cabia o elemento de verdade. A correção é trocar a div pelo elemento semântico mantendo a classe para o estilo.",
"quiz": [
{"question": "Qual é a diferença entre div e span?", "answer": "A div é contêiner de bloco; o span é contêiner em linha.", "explanation": "A div quebra linhas e ocupa a largura; o span envolve trechos dentro do texto."},
{"question": "Quando a div é a escolha certa?", "answer": "Quando nenhum elemento semântico descreve o agrupamento.", "explanation": "Ela serve a estilo e comportamento, como última opção, não como padrão."},
{"question": "O que é divite?", "answer": "O excesso de divs substituindo elementos semânticos.", "explanation": "A página perde marcos de acessibilidade e clareza de estrutura."},
],
"summary": "Você aprendeu que div e span são contêineres genéricos para agrupar por apresentação ou comportamento, e que devem entrar apenas quando nenhum elemento semântico descreve o bloco. Reconhece a divite e sabe corrigi-la. Com isso, fechamos o mapa de regiões da página.",
"next_bridge": "Na próxima aula, dados em grade: tabelas com table, tr, th e td, e os cuidados para não usar tabela como ferramenta de layout.",
},
{
"number": 17,
"title": "Tabelas de dados",
"objective": "Ao final desta aula, você saberá montar tabelas de dados com <table>, <tr>, <th> e <td>, e reconhecer quando os dados pedem tabela em vez de lista. Você evitará o uso de tabelas para layout.",
"explanation": [
"Tabelas servem para dados que se cruzam em linhas e colunas: horários de aulas, preços por plano, resultados de jogos, notas de alunos. O sinal de que uma tabela é necessária é a relação dupla: cada célula só faz sentido combinando a linha e a coluna a que pertence, como 'terça-feira' cruzando com '19h' para indicar a aula de violão. Se os dados são apenas uma sequência de itens, lista resolve; se cada item tem vários atributos comparáveis entre si, a tabela organiza e permite comparar valores num relance.",
"A estrutura básica usa quatro elementos. O <table> envolve tudo; cada linha é um <tr>, de table row; dentro da linha, células de cabeçalho são <th>, de table header, e células de dados são <td>, de table data. A primeira linha costuma trazer os títulos das colunas em <th>, e a primeira célula de cada linha pode ser um <th> com o nome daquela linha. O navegador desenha os cabeçalhos em negrito e centralizados por padrão, mas o papel deles vai além do visual: eles nomeiam linhas e colunas para tecnologias assistivas, tema da próxima aula.",
"Um capítulo importante da história da web é o uso de tabelas para montar o layout inteiro das páginas, com menus e textos dentro de células invisíveis. Essa prática ficou para trás porque mistura estrutura com apresentação, quebra em telas pequenas e torna a página um labirinto para leitores de tela, que anunciam linhas e colunas onde só há desenho. Hoje, layout é trabalho do CSS, com flexbox e grid. Tabela, no HTML moderno, é exclusivamente para dados tabulares de verdade, e usá-la para posicionar blocos é considerado erro de semântica.",
"Ao montar uma tabela, alguns cuidados práticos fazem diferença. Mantenha o número de células consistente entre as linhas, para a grade não ficar torta. Escreva cabeçalhos curtos e claros, pois eles serão repetidos na leitura acessível. Evite células vazias sem necessidade; quando um dado não existe, um travessão ou a palavra 'não se aplica' comunica melhor que o vazio. E pense na largura: tabelas muito largas sofrem no celular, então, se as colunas forem muitas, considere se parte dos dados não ficaria melhor como lista ou cartões, decisão que o CSS pode ajudar a adaptar depois.",
],
"code": '''<body>
  <h1>Horários das turmas</h1>
  <table>
    <tr>
      <th>Turma</th>
      <th>Dia</th>
      <th>Horário</th>
      <th>Professor</th>
    </tr>
    <tr>
      <th>Violão iniciante</th>
      <td>Terça-feira</td>
      <td>19h</td>
      <td>Marina Souza</td>
    </tr>
    <tr>
      <th>Piano infantil</th>
      <td>Quarta-feira</td>
      <td>15h</td>
      <td>João Pedro</td>
    </tr>
    <tr>
      <th>Canto adulto</th>
      <td>Sábado</td>
      <td>10h</td>
      <td>Ana Ribeiro</td>
    </tr>
  </table>
</body>''',
"code_explanation": [
"`<table>` — envolve a grade inteira de dados.",
"O primeiro `<tr>` traz os títulos das colunas, todos em `<th>`.",
"`<th>Violão iniciante</th>` — cabeçalho da linha, nomeando aquela turma.",
"As células `<td>` trazem os dados: dia, horário e professor de cada turma.",
"Todas as linhas têm quatro células, mantendo a grade regular.",
],
"example2_title": "Aplicando numa tabela de preços",
"example2_context": "Uma academia quer comparar os planos mensal, trimestral e anual. A comparação atributo a atributo é o caso clássico de tabela, pois cada preço só faz sentido cruzando plano e condição.",
"code2": '''<body>
  <h1>Planos da academia</h1>
  <table>
    <tr>
      <th>Plano</th>
      <th>Mensalidade</th>
      <th>Matrícula</th>
      <th>Aulas inclusas</th>
    </tr>
    <tr>
      <th>Mensal</th>
      <td>R$ 129,00</td>
      <td>R$ 50,00</td>
      <td>Musculação</td>
    </tr>
    <tr>
      <th>Trimestral</th>
      <td>R$ 109,00</td>
      <td>Grátis</td>
      <td>Musculação e pilates</td>
    </tr>
    <tr>
      <th>Anual</th>
      <td>R$ 89,00</td>
      <td>Grátis</td>
      <td>Todas as modalidades</td>
    </tr>
  </table>
</body>''',
"example2_explanation": "Cada linha é um plano e cada coluna, um atributo comparável, então a pessoa bate o olho e compara mensalidades e benefícios em segundos. Os nomes dos planos são cabeçalhos de linha em <th>, e os valores são dados em <td>. Se essas informações estivessem em três parágrafos soltos, a comparação exigiria caçar números no texto. A tabela transforma dados cruzados em leitura imediata.",
"hands_on": [
"Crie tabelas.html com a tabela de horários e abra no navegador para ver a grade sem estilos.",
"Adicione uma quarta turma como nova linha, mantendo as quatro células.",
"Troque um <th> de coluna por <td> e observe a perda do destaque; depois corrija.",
"Remova uma célula de uma linha de propósito, veja a grade entortar e restaure a célula.",
"Monte uma tabela com dados seus, como despesas da semana por categoria e valor.",
"Redimensione a janela para largura de celular e observe como a tabela se comporta.",
],
"exercise": "Monte a tabela de classificação de um campeonato de bairro com colunas posição, time, pontos e vitórias, e pelo menos quatro times. Use cabeçalhos de coluna em th e o nome de cada time como cabeçalho de linha.",
"solution_code": '''<body>
  <h1>Classificação do campeonato</h1>
  <table>
    <tr>
      <th>Posição</th>
      <th>Time</th>
      <th>Pontos</th>
      <th>Vitórias</th>
    </tr>
    <tr>
      <td>1º</td>
      <th>Estrela do Bairro</th>
      <td>18</td>
      <td>6</td>
    </tr>
    <tr>
      <td>2º</td>
      <th>União Central</th>
      <td>15</td>
      <td>5</td>
    </tr>
    <tr>
      <td>3º</td>
      <th>Atlético da Vila</th>
      <td>11</td>
      <td>3</td>
    </tr>
    <tr>
      <td>4º</td>
      <th>Real Jardim</th>
      <td>7</td>
      <td>2</td>
    </tr>
  </table>
</body>''',
"solution_explanation": "A tabela cruza times com seus números, com cabeçalhos de coluna e o nome de cada time como cabeçalho de linha. Todas as linhas têm quatro células, mantendo a grade íntegra. O acerto se confirma comparando dois times quaisquer num relance, sem precisar reler texto corrido.",
"challenge": "Transforme uma lista de produtos com preço, estoque e categoria, que esteja em parágrafos, numa tabela de dados. Compare a facilidade de responder 'qual produto está sem estoque' nas duas versões.",
"common_error": "Os erros mais comuns são usar tabela para montar layout da página, esquecer os cabeçalhos th deixando só td, e criar linhas com números diferentes de células, entortando a grade. Outro deslize é colocar texto solto dentro do table, fora das linhas, que o navegador expulsa para antes da tabela de forma surpreendente. Para diagnosticar, confira se todo conteúdo está dentro de células, se cada linha tem o mesmo número de células e se a tabela representa dados cruzados, não desenho de página.",
"quiz": [
{"question": "Quando os dados pedem uma tabela?", "answer": "Quando cada valor depende do cruzamento de linha e coluna.", "explanation": "Horários, preços e classificações são dados tabulares clássicos."},
{"question": "Qual é a diferença entre th e td?", "answer": "O th é célula de cabeçalho; o td, célula de dados.", "explanation": "Cabeçalhos nomeiam linhas e colunas, também para leitores de tela."},
{"question": "Por que não usar tabela para layout?", "answer": "Porque layout é papel do CSS e a tabela quebra acessibilidade e responsividade.", "explanation": "Tabela moderna é só para dados tabulares de verdade."},
],
"summary": "Você aprendeu a montar tabelas de dados com table, tr, th e td, a reconhecer dados tabulares e a manter a grade consistente. Entendeu por que tabelas de layout ficaram no passado. Na sequência, vamos deixar essas tabelas realmente acessíveis e bem estruturadas.",
"next_bridge": "Na próxima aula, cabeçalhos com scope, caption e as seções thead, tbody e tfoot, que fazem a tabela ser compreendida por qualquer pessoa e tecnologia.",
},
{
"number": 18,
"title": "Cabeçalhos e estrutura de tabelas acessíveis",
"objective": "Ao final desta aula, você saberá estruturar tabelas com caption, thead, tbody e tfoot, e associar cabeçalhos às células com o atributo scope. Você entenderá como um leitor de tela percorre uma tabela.",
"explanation": [
"Para quem enxerga, uma tabela se entende num relance: o olho cruza linha e coluna sem esforço. Para quem usa leitor de tela, a leitura é sequencial, célula a célula, e sem ajuda a pessoa ouve apenas uma fileira de números soltos, sem saber a que linha e coluna pertencem. A estrutura acessível da tabela existe para resolver isso: cabeçalhos bem associados fazem o leitor anunciar, por exemplo, 'Violão iniciante, Horário: 19h', devolvendo o contexto que o olho capta de graça.",
"O primeiro recurso é o <caption>, o título da tabela, colocado como primeiro filho do <table>. Ele resume o que a tabela mostra, como 'Horários das turmas do segundo semestre', e é anunciado antes da leitura, permitindo decidir se vale percorrer a grade inteira. Diferente de um título comum acima da tabela, o caption faz parte dela semanticamente. Toda tabela de dados relevante merece um caption curto e descritivo; tabelas decorativas não deveriam existir, como vimos na aula anterior.",
"O segundo recurso é a divisão em seções: <thead> para as linhas de cabeçalho, <tbody> para o corpo de dados e <tfoot> para o rodapé, como uma linha de totais. Além de organizar o código, essas seções permitem ao CSS estilizar cada parte e ao navegador repetir o cabeçalho ao imprimir tabelas longas em várias páginas. Mesmo quando você escreve apenas linhas soltas, o navegador cria um tbody implícito; declarar as seções explicitamente deixa a intenção clara e evita surpresas de estilização.",
"O terceiro recurso é o atributo scope nos cabeçalhos: scope=\"col\" indica que o th nomeia a coluna abaixo dele, e scope=\"row\", que nomeia a linha ao lado. Com isso, a associação entre cabeçalho e células fica explícita e inequívoca, mesmo em tabelas com cabeçalhos nos dois eixos. Em tabelas simples, muitos leitores de tela inferem a associação, mas o scope elimina a adivinhação e é exigido pelas boas práticas de acessibilidade. É um atributo pequeno que transforma números soltos em informação compreensível.",
],
"code": '''<body>
  <h1>Horários das turmas</h1>
  <table>
    <caption>Horários das turmas do segundo semestre</caption>
    <thead>
      <tr>
        <th scope="col">Turma</th>
        <th scope="col">Dia</th>
        <th scope="col">Horário</th>
        <th scope="col">Professor</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Violão iniciante</th>
        <td>Terça-feira</td>
        <td>19h</td>
        <td>Marina Souza</td>
      </tr>
      <tr>
        <th scope="row">Piano infantil</th>
        <td>Quarta-feira</td>
        <td>15h</td>
        <td>João Pedro</td>
      </tr>
    </tbody>
  </table>
</body>''',
"code_explanation": [
"`<caption>Horários das turmas do segundo semestre</caption>` — título da tabela, primeiro filho do table.",
"`<thead>` — seção com a linha de cabeçalhos das colunas.",
"`<th scope=\"col\">Turma</th>` — o scope col declara que o cabeçalho nomeia a coluna abaixo.",
"`<tbody>` — seção com as linhas de dados.",
"`<th scope=\"row\">Violão iniciante</th>` — cabeçalho de linha, nomeando os dados ao lado.",
"Com scope nos dois eixos, cada célula pode ser anunciada com seu contexto completo.",
],
"example2_title": "Aplicando num extrato de despesas",
"example2_context": "Uma família quer publicar o resumo de despesas do mês numa página de controle financeiro. A tabela tem rodapé com o total, caso perfeito para o tfoot.",
"code2": '''<body>
  <h1>Despesas de novembro</h1>
  <table>
    <caption>Despesas mensais por categoria, em reais</caption>
    <thead>
      <tr>
        <th scope="col">Categoria</th>
        <th scope="col">Valor</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Moradia</th>
        <td>R$ 1.800,00</td>
      </tr>
      <tr>
        <th scope="row">Alimentação</th>
        <td>R$ 1.250,00</td>
      </tr>
      <tr>
        <th scope="row">Transporte</th>
        <td>R$ 420,00</td>
      </tr>
    </tbody>
    <tfoot>
      <tr>
        <th scope="row">Total</th>
        <td>R$ 3.470,00</td>
      </tr>
    </tfoot>
  </table>
</body>''',
"example2_explanation": "O caption avisa o assunto e a unidade, os cabeçalhos de coluna e de linha têm scope declarado, e o total mora no tfoot, separado dos dados comuns. Quem usa leitor de tela ouve cada valor com sua categoria, e o total é anunciado como rodapé da tabela. Na impressão de uma tabela longa, o thead se repetiria a cada página, mantendo as colunas identificadas.",
"hands_on": [
"Pegue a tabela da aula anterior e acrescente caption, thead e tbody.",
"Adicione scope=\"col\" aos cabeçalhos de coluna e scope=\"row\" aos de linha.",
"Crie uma linha de totais dentro de um tfoot numa tabela de valores.",
"Mova o caption para o fim da tabela de propósito, veja o comportamento e devolva-o ao início.",
"Se houver leitor de tela disponível, percorra a tabela célula a célula e ouça os cabeçalhos anunciados.",
"Escreva captions para duas tabelas diferentes, curtos e descritivos, sem repetir o h1 da página.",
],
"exercise": "Monte a tabela de notas de uma turma com caption, thead com colunas Aluno, Prova 1 e Prova 2, tbody com três alunos como cabeçalhos de linha com scope, e tfoot com a média da turma em cada prova. Todos os cabeçalhos devem ter scope correto.",
"solution_code": '''<body>
  <h1>Notas do bimestre</h1>
  <table>
    <caption>Notas das provas de matemática, de zero a dez</caption>
    <thead>
      <tr>
        <th scope="col">Aluno</th>
        <th scope="col">Prova 1</th>
        <th scope="col">Prova 2</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Alice Santos</th>
        <td>8,5</td>
        <td>9,0</td>
      </tr>
      <tr>
        <th scope="row">Bruno Costa</th>
        <td>7,0</td>
        <td>7,5</td>
      </tr>
      <tr>
        <th scope="row">Clara Mendes</th>
        <td>9,5</td>
        <td>10,0</td>
      </tr>
    </tbody>
    <tfoot>
      <tr>
        <th scope="row">Média da turma</th>
        <td>8,3</td>
        <td>8,8</td>
      </tr>
    </tfoot>
  </table>
</body>''',
"solution_explanation": "A tabela está completa: caption descritivo, seções declaradas, scope em todos os cabeçalhos e médias no rodapé. O teste de acessibilidade é imaginar a leitura sequencial: cada nota pode ser anunciada com aluno e prova correspondentes. Sem scope e sem caption, os mesmos números virariam uma sequência sem contexto.",
"challenge": "Pesquise como mesclar células com colspan e rowspan e monte uma tabela de horários em que o almoço ocupe uma linha inteira mesclada. Mantenha caption e scope corretos mesmo com a mesclagem.",
"common_error": "Os erros mais comuns são esquecer o caption ou colocá-lo fora do table, usar td no lugar de th nos cabeçalhos e omitir o scope, deixando a associação por conta da adivinhação. Outro deslize é colocar o tfoot antes do tbody no código esperando que ele apareça no fim, o que confunde a manutenção, embora o navegador o desenhe embaixo. Para diagnosticar, confira a ordem caption, thead, tbody, tfoot e se todo th declara seu scope.",
"quiz": [
{"question": "Onde fica o <caption> e para que serve?", "answer": "Como primeiro filho do table, ele é o título da tabela.", "explanation": "Ele é anunciado antes da leitura e resume o conteúdo da grade."},
{"question": "O que o atributo scope declara?", "answer": "Se o cabeçalho nomeia a coluna ou a linha.", "explanation": "scope col para colunas, scope row para linhas, sem adivinhação."},
{"question": "Para que servem thead, tbody e tfoot?", "answer": "Dividir a tabela em cabeçalho, corpo e rodapé.", "explanation": "Isso organiza o código, ajuda o CSS e a impressão de tabelas longas."},
],
"summary": "Você aprendeu a tornar tabelas acessíveis com caption, seções thead, tbody e tfoot e cabeçalhos associados por scope. Entendeu como a leitura sequencial de um leitor de tela depende dessa estrutura. Suas tabelas agora comunicam contexto, não só números.",
"next_bridge": "Na próxima aula, começamos o bloco de formulários: a tag form, seus atributos de envio e a estrutura que recebe os dados de quem visita a página.",
},
{
"number": 19,
"title": "Formulários: a tag form",
"objective": "Ao final desta aula, você saberá criar a estrutura de um formulário com <form>, entendendo action, method e a diferença entre GET e POST. Você saberá o que acontece quando o formulário é enviado.",
"explanation": [
"Até aqui, nossas páginas só entregavam informação. Formulários invertem o fluxo: são o meio pelo qual quem visita envia dados ao site, seja uma busca, um cadastro, uma mensagem de contato ou um pedido de compra. O elemento <form> envolve todos os campos que pertencem àquele envio, como uma envelope que agrupa as respostas antes de despachá-las. Fora de um form, campos e botões podem até aparecer na tela, mas não têm para onde enviar o que foi preenchido.",
"Dois atributos comandam o envio. O action indica o endereço que receberá os dados, geralmente uma página ou serviço no servidor; se omitido, os dados vão para a própria página atual. O method indica como os dados viajam: com GET, eles são anexados ao endereço, visíveis na barra do navegador, como numa busca em que o termo aparece na URL; com POST, eles viajam no corpo da requisição, fora da vista. GET combina com buscas e filtros, que podem ser compartilhados por link; POST é o método de cadastros, logins e qualquer envio que cria ou altera informações.",
"A escolha errada de método tem consequências práticas. Enviar uma senha com GET a expõe no endereço, no histórico e em registros de servidor, um vazamento inaceitável. Enviar uma busca com POST impede compartilhar o link dos resultados e quebra o botão de voltar, que passa a pedir confirmação de reenvio. Também há limite de tamanho para o GET, já que endereços não podem crescer sem fim, enquanto o POST comporta textos longos e arquivos. A regra prática: se o envio apenas consulta e pode ser repetido sem efeito colateral, GET; se altera algo ou carrega dados sensíveis, POST.",
"Um formulário bem estruturado também é uma questão de organização do código. Todos os campos que serão enviados juntos vivem dentro do mesmo form, e uma página pode ter vários formulários independentes, como busca no topo e newsletter no rodapé, cada um com seu action e method. Não se aninha form dentro de form: o navegador ignora o interno e os campos acabam no formulário errado. Nas próximas aulas, preencheremos esse envelope com rótulos, campos, tipos de entrada, validação e botões, até o envio completo funcionar.",
],
"code": '''<body>
  <h1>Busque no site</h1>
  <form action="resultados.html" method="get">
    <label for="termo">Termo de busca</label>
    <input type="search" id="termo" name="q">
    <button type="submit">Buscar</button>
  </form>
</body>''',
"code_explanation": [
"`<form action=\"resultados.html\" method=\"get\">` — o envelope do envio, apontando para a página de resultados.",
"`method=\"get\"` — os dados viajam no endereço, ideal para busca compartilhável.",
"`<label for=\"termo\">Termo de busca</label>` — rótulo ligado ao campo, tema da próxima aula.",
"`<input type=\"search\" id=\"termo\" name=\"q\">` — campo cujo valor será enviado com o nome q.",
"`<button type=\"submit\">Buscar</button>` — botão que dispara o envio do formulário.",
"Ao enviar, o endereço vira algo como resultados.html?q=violao.",
],
"example2_title": "Aplicando num formulário de contato",
"example2_context": "A Padaria Trigo Dourado quer receber encomendas pelo site. Como o envio cria um pedido com dados pessoais, o método correto é POST, e o destino é o serviço que processa encomendas.",
"code2": '''<body>
  <h1>Encomende seu bolo</h1>
  <form action="/encomendas" method="post">
    <p>
      <label for="nome">Seu nome</label><br>
      <input type="text" id="nome" name="nome">
    </p>
    <p>
      <label for="sabor">Sabor do bolo</label><br>
      <input type="text" id="sabor" name="sabor">
    </p>
    <button type="submit">Enviar encomenda</button>
  </form>
</body>''',
"example2_explanation": "O action aponta para o endereço que processa encomendas no servidor e o method post mantém os dados fora da barra de endereços, como convém a um pedido com nome e preferências. Cada campo tem name, que é a chave com que o valor chega ao servidor: sem name, o campo é simplesmente ignorado no envio. Os detalhes de label e input serão aprofundados nas próximas aulas; aqui, o foco é o envelope e suas decisões.",
"hands_on": [
"Crie formulario.html com o formulário de busca e abra no navegador.",
"Digite um termo, envie e observe o endereço resultante com o parâmetro na URL.",
"Troque o method para post, envie de novo e note que o endereço não mostra mais o termo.",
"Remova o action e veja os dados serem enviados para a própria página.",
"Adicione um segundo formulário independente na mesma página, como uma newsletter no rodapé.",
"Tente aninhar um form dentro do outro e observe, nas ferramentas de desenvolvedor, como o navegador descarta o interno.",
],
"exercise": "Monte a estrutura de dois formulários numa página de biblioteca: uma busca de livros com method get apontando para busca.html, com campo de termo e botão, e um cadastro de leitor com method post apontando para /cadastro, com campos de nome e e-mail e botão de enviar. Use label e name em todos os campos.",
"solution_code": '''<body>
  <h1>Biblioteca Municipal</h1>

  <form action="busca.html" method="get">
    <label for="termo">Buscar livro</label>
    <input type="search" id="termo" name="q">
    <button type="submit">Buscar</button>
  </form>

  <h2>Cadastre-se como leitor</h2>
  <form action="/cadastro" method="post">
    <p>
      <label for="nome">Nome completo</label><br>
      <input type="text" id="nome" name="nome">
    </p>
    <p>
      <label for="email">E-mail</label><br>
      <input type="email" id="email" name="email">
    </p>
    <button type="submit">Cadastrar</button>
  </form>
</body>''',
"solution_explanation": "A busca usa GET, porque consultar o acervo pode ser compartilhado por link, e o cadastro usa POST, porque cria um registro com dados pessoais. Cada formulário é independente, com seu action, e todos os campos têm label associado e name para o envio. Trocar os métodos entre eles seria o erro conceitual a evitar.",
"challenge": "Observe os formulários de sites que você usa e tente identificar, pelo comportamento do endereço após o envio, quais usam GET e quais usam POST. Anote um exemplo de cada e justifique a escolha do site.",
"common_error": "Os erros mais comuns são esquecer o form e deixar campos e botão soltos, sem envio possível, e usar GET para dados sensíveis, expondo-os no endereço. Também aparece o form aninhado, que o navegador ignora silenciosamente, e campos sem name, que não viajam no envio. Para diagnosticar, envie o formulário e observe o endereço e o comportamento: busca deve mostrar parâmetros, cadastro não deve mostrar nada.",
"quiz": [
{"question": "Para que serve o atributo action?", "answer": "Indicar o endereço que receberá os dados do formulário.", "explanation": "Sem action, o envio vai para a própria página atual."},
{"question": "Quando usar GET e quando usar POST?", "answer": "GET para consultas compartilháveis; POST para envios que alteram dados ou são sensíveis.", "explanation": "Busca combina com GET; cadastro, login e pedidos pedem POST."},
{"question": "O que acontece com um campo sem atributo name?", "answer": "Ele não é enviado junto com o formulário.", "explanation": "O name é a chave com que o valor chega ao servidor."},
],
"summary": "Você aprendeu que o form é o envelope do envio, que action define o destino e method define como os dados viajam, com GET para consultas e POST para alterações e dados sensíveis. Viu que uma página pode ter vários formulários independentes, mas nunca aninhados. Agora vamos preencher esse envelope com campos bem rotulados.",
"next_bridge": "Na próxima aula, label e input: como rotular campos corretamente para que qualquer pessoa, com qualquer tecnologia, saiba o que preencher.",
},
{
"number": 20,
"title": "Rótulos e campos: label e input",
"objective": "Ao final desta aula, você saberá associar rótulos a campos com for e id, e usar os atributos essenciais do input, como name, placeholder e autocomplete. Você entenderá por que placeholder nunca substitui o rótulo.",
"explanation": [
"Todo campo de formulário precisa de um rótulo visível que diga o que deve ser preenchido, e o elemento <label> é quem cumpre esse papel. A associação entre rótulo e campo se faz com dois atributos que se encontram: o for do label aponta para o id do input. Com essa ligação, clicar no rótulo coloca o cursor no campo, aumentando a área clicável, e o leitor de tela anuncia o rótulo ao chegar ao campo. Sem associação, o rótulo é só um texto próximo, e quem usa tecnologia assistiva ouve apenas 'campo de edição', sem saber o que digitar.",
"Existe uma segunda forma de associar: colocar o input dentro do label, envolvendo os dois. Nesse caso, o for e o id podem ser dispensados, porque o aninhamento já declara a relação. As duas formas são válidas; a explícita, com for e id, é a mais comum e a mais clara quando o layout separa rótulo e campo. O que não funciona é deixar o texto solto num parágrafo ao lado do campo, fingindo ser rótulo: visualmente pode parecer igual, mas a associação não existe para quem mais precisa dela.",
"O elemento <input> é vazio, sem fechamento, e seu comportamento é definido pelo atributo type, que estudaremos em detalhe na próxima aula. Além de type, id e name, dois atributos merecem atenção imediata. O placeholder mostra um texto de exemplo dentro do campo vazio, como 'exemplo@email.com', que some ao digitar; ele é uma dica, nunca o rótulo, porque desaparece justamente quando a pessoa começa a preencher e costuma ter contraste baixo. O autocomplete indica ao navegador que tipo de dado é aquele, como name, email ou tel, permitindo preenchimento automático correto e rápido.",
"Campos bem rotulados também pedem instruções claras quando o formato importa. Se a senha precisa de oito caracteres ou o telefone deve incluir o DDD, essa informação deve estar em texto visível associado ao campo, e não escondida num placeholder que some. Nas aulas de validação, veremos como ligar textos de ajuda e de erro ao campo. Por ora, a base é: todo input com label associado, name para o envio, placeholder apenas como exemplo opcional e autocomplete sempre que o dado for conhecido do navegador.",
],
"code": '''<body>
  <h1>Cadastro de leitor</h1>
  <form action="/cadastro" method="post">
    <p>
      <label for="nome">Nome completo</label><br>
      <input type="text" id="nome" name="nome" autocomplete="name"
             placeholder="Ex.: Maria Silva">
    </p>
    <p>
      <label for="email">E-mail</label><br>
      <input type="email" id="email" name="email" autocomplete="email"
             placeholder="Ex.: maria@exemplo.com">
    </p>
    <p>
      <label for="telefone">Telefone com DDD</label><br>
      <input type="tel" id="telefone" name="telefone" autocomplete="tel"
             placeholder="Ex.: (11) 98765-4321">
    </p>
    <button type="submit">Cadastrar</button>
  </form>
</body>''',
"code_explanation": [
"`<label for=\"nome\">Nome completo</label>` — o for aponta para o id do campo correspondente.",
"`<input type=\"text\" id=\"nome\" name=\"nome\">` — id liga ao rótulo; name é a chave do envio.",
"`autocomplete=\"name\"` — avisa ao navegador que ali vai o nome da pessoa, para preenchimento automático.",
"`placeholder=\"Ex.: Maria Silva\"` — exemplo dentro do campo, que some ao digitar e não substitui o rótulo.",
"`type=\"email\"` e `type=\"tel\"` — tipos que trazem teclado adequado no celular, tema da próxima aula.",
"Clicar em qualquer rótulo coloca o cursor no campo associado.",
],
"example2_title": "Aplicando num formulário de reserva",
"example2_context": "Um restaurante quer reservas pelo site com nome, telefone e número de pessoas. Os rótulos precisam ser claros e os campos, fáceis de preencher no celular, de onde virão a maioria das reservas.",
"code2": '''<body>
  <h1>Reserve sua mesa</h1>
  <form action="/reservas" method="post">
    <p>
      <label for="responsavel">Nome do responsável</label><br>
      <input type="text" id="responsavel" name="responsavel" autocomplete="name">
    </p>
    <p>
      <label for="celular">Celular para confirmação</label><br>
      <input type="tel" id="celular" name="celular" autocomplete="tel"
             placeholder="Ex.: (31) 98765-4321">
    </p>
    <p>
      <label for="pessoas">Número de pessoas</label><br>
      <input type="number" id="pessoas" name="pessoas" min="1" max="20">
    </p>
    <button type="submit">Solicitar reserva</button>
  </form>
</body>''',
"example2_explanation": "Cada campo tem rótulo associado e nome de envio, e os autocomplete ajudam o navegador a preencher nome e celular com um toque. O placeholder aparece só onde o formato pode gerar dúvida, o telefone, e o campo de pessoas já limita valores entre 1 e 20. Quem navega por leitor de tela ouve exatamente o que cada campo pede, e quem toca no rótulo acerta o campo mesmo com o dedo em tela pequena.",
"hands_on": [
"Crie rotulos.html com o cadastro de leitor e clique nos rótulos para ver o cursor ir aos campos.",
"Quebre uma associação de propósito, mudando o for para um id inexistente, e perceba que o clique no rótulo para de funcionar; corrija.",
"Reescreva um campo usando o input dentro do label, sem for e id, e teste o clique no rótulo.",
"Apague os rótulos deixando só placeholders e tente preencher lembrando o que cada campo pedia; restaure os rótulos.",
"Preencha o formulário com o preenchimento automático do navegador e observe o papel do autocomplete.",
"Inspecione um campo nas ferramentas de acessibilidade para ver o nome acessível vindo do label.",
],
"exercise": "Monte um formulário de inscrição para uma corrida de rua com campos de nome completo, e-mail, telefone com DDD e cidade, todos com label associado por for e id, name, autocomplete adequado e placeholder apenas onde houver exemplo útil. Inclua botão de envio e method post.",
"solution_code": '''<body>
  <h1>Inscrição — Corrida do Parque</h1>
  <form action="/inscricao" method="post">
    <p>
      <label for="nome">Nome completo</label><br>
      <input type="text" id="nome" name="nome" autocomplete="name">
    </p>
    <p>
      <label for="email">E-mail</label><br>
      <input type="email" id="email" name="email" autocomplete="email"
             placeholder="Ex.: voce@exemplo.com">
    </p>
    <p>
      <label for="telefone">Telefone com DDD</label><br>
      <input type="tel" id="telefone" name="telefone" autocomplete="tel"
             placeholder="Ex.: (41) 98765-4321">
    </p>
    <p>
      <label for="cidade">Cidade</label><br>
      <input type="text" id="cidade" name="cidade" autocomplete="address-level2">
    </p>
    <button type="submit">Inscrever-se</button>
  </form>
</body>''',
"solution_explanation": "Todos os campos têm rótulo associado, name e autocomplete coerente com o dado pedido, e o placeholder aparece apenas como exemplo de formato. O teste prático é clicar em cada rótulo e ver o campo correspondente ganhar foco. Se algum clique não focar nada, há for e id desencontrados para corrigir.",
"challenge": "Adicione ao formulário um campo de data de nascimento com label e autocomplete bday, e um campo de CPF com instrução visível de formato logo abaixo do rótulo. Reflita sobre por que a instrução não deve ir só no placeholder.",
"common_error": "Os erros mais comuns são usar placeholder como se fosse rótulo, deixando o campo sem identificação ao digitar, e escrever o rótulo como texto solto sem associação for e id. Também aparece o id repetido em dois campos, o que faz os rótulos apontarem para o primeiro deles. Para diagnosticar, clique em cada rótulo: o campo certo deve ganhar foco. Se nada acontece, a associação está quebrada ou o id está duplicado.",
"quiz": [
{"question": "Como se associa um label a um input?", "answer": "Com o for do label apontando para o id do input, ou aninhando o input no label.", "explanation": "A associação faz o clique no rótulo focar o campo e o leitor de tela anunciar o nome."},
{"question": "Por que placeholder não substitui o rótulo?", "answer": "Porque ele some ao digitar e tem contraste baixo.", "explanation": "Placeholder é dica de exemplo; o rótulo precisa estar sempre visível."},
{"question": "Para que serve o atributo autocomplete?", "answer": "Indicar ao navegador o tipo de dado para preenchimento automático.", "explanation": "Valores como name, email e tel aceleram e acertam o preenchimento."},
],
"summary": "Você aprendeu a rotular campos com label associado por for e id, a usar name, placeholder e autocomplete com critério e a nunca deixar um campo sem identificação. Formulários acessíveis começam por rótulos de verdade. Agora vamos variar o comportamento dos campos pelo tipo.",
"next_bridge": "Na próxima aula, os tipos de input: e-mail, senha, número, data e outros, que trazem teclado, validação e controles adequados de graça.",
},
{
"number": 21,
"title": "Tipos de input",
"objective": "Ao final desta aula, você saberá escolher o tipo de input adequado para cada dado, como e-mail, senha, número, data e cor. Você entenderá os benefícios de teclado, validação e controles que cada tipo traz.",
"explanation": [
"O atributo type transforma o mesmo elemento input em controles muito diferentes. O tipo text é o campo comum de uma linha; email espera um endereço de e-mail; password mascara os caracteres digitados; tel é para telefone; url, para endereços da web; number, para valores numéricos com setinhas de incremento; date abre um seletor de calendário; time, um seletor de horário; color, um seletor de cores; e range, um controle deslizante. Escolher o tipo certo é declarar a natureza do dado, e o navegador responde com a interface adequada.",
"Os benefícios aparecem principalmente no celular. Um campo email traz teclado com arroba em destaque; tel traz teclado numérico de telefone; number e date evitam digitação propensa a erro. Além do teclado, tipos como email e url participam da validação nativa: se o valor não tiver formato minimamente válido, o navegador impede o envio e avisa. É uma primeira linha de defesa gratuita, que não dispensa a validação no servidor, mas evita que erros óbvios viajem até lá.",
"Alguns tipos aceitam atributos de controle próprios. Campos number e range aceitam min, max e step, definindo limites e saltos; date aceita min e max para restringir o período escolhível, como impedir reservas no passado. O tipo search é um campo de busca com botão de limpar em alguns navegadores. Já o tipo hidden guarda um valor invisível que viaja no envio, útil para identificadores que o sistema precisa receber de volta, mas nunca para dados secretos, pois qualquer pessoa pode vê-lo no código da página.",
"A escolha do tipo também é uma decisão de honestidade com quem preenche. Pedir telefone num campo number, por exemplo, é um erro clássico: números de telefone têm parênteses, espaços, hífens e zero à esquerda, e o campo number pode apagar caracteres, mostrar setinhas inúteis e até interpretar a digitação como notação científica. Telefone pede tel; documento com formatação pede text com instrução clara. Da mesma forma, quantidade de pessoas pede number, e data de nascimento pede date. Tipo certo é menos erro, menos frustração e dado mais limpo chegando ao servidor.",
],
"code": '''<body>
  <h1>Crie sua conta</h1>
  <form action="/conta" method="post">
    <p>
      <label for="email">E-mail</label><br>
      <input type="email" id="email" name="email" autocomplete="email">
    </p>
    <p>
      <label for="senha">Senha</label><br>
      <input type="password" id="senha" name="senha" autocomplete="new-password">
    </p>
    <p>
      <label for="nascimento">Data de nascimento</label><br>
      <input type="date" id="nascimento" name="nascimento" autocomplete="bday">
    </p>
    <p>
      <label for="site">Seu site (opcional)</label><br>
      <input type="url" id="site" name="site" placeholder="https://exemplo.com">
    </p>
    <button type="submit">Criar conta</button>
  </form>
</body>''',
"code_explanation": [
"`type=\"email\"` — teclado com arroba no celular e validação de formato no envio.",
"`type=\"password\"` — mascara a digitação e, com autocomplete new-password, conversa com gerenciadores de senha.",
"`type=\"date\"` — abre seletor de calendário, evitando datas digitadas em formatos variados.",
"`type=\"url\"` — espera endereço completo, com protocolo, e valida o formato.",
"Cada tipo declara a natureza do dado e recebe a interface correspondente.",
],
"example2_title": "Aplicando numa reserva de hotel",
"example2_context": "Um hotel quer reservas com datas de entrada e saída, número de hóspedes e preferência de andar. Tipos bem escolhidos reduzem erros que custariam uma ligação para corrigir.",
"code2": '''<body>
  <h1>Reserve seu quarto</h1>
  <form action="/reservas" method="post">
    <p>
      <label for="entrada">Data de entrada</label><br>
      <input type="date" id="entrada" name="entrada" min="2026-12-17">
    </p>
    <p>
      <label for="saida">Data de saída</label><br>
      <input type="date" id="saida" name="saida" min="2026-12-18">
    </p>
    <p>
      <label for="hospedes">Hóspedes</label><br>
      <input type="number" id="hospedes" name="hospedes" min="1" max="6" value="2">
    </p>
    <p>
      <label for="andar">Andar preferido</label><br>
      <input type="range" id="andar" name="andar" min="1" max="10" value="5">
    </p>
    <button type="submit">Verificar disponibilidade</button>
  </form>
</body>''',
"example2_explanation": "As datas usam seletor de calendário com mínimo, impedindo reservas no passado já na interface. Hóspedes é number entre 1 e 6, com valor inicial 2, e o andar preferido é um deslizante de 1 a 10, adequado para uma preferência aproximada. Cada controle combina com a natureza do dado, e o hotel recebe valores limpos, sem precisar interpretar textos livres como 'semana que vem' ou 'uns três'.",
"hands_on": [
"Crie tipos.html com o formulário de conta e teste cada campo no navegador.",
"Digite um e-mail sem arroba e tente enviar para ver a validação nativa em ação.",
"Troque o campo de telefone de um formulário seu para type number, digite um número com DDD e observe os problemas; volte para tel.",
"Adicione um campo color para escolher a cor de um tema e veja o seletor que o navegador oferece.",
"Monte um campo range com min, max e step e perceba como o deslizante respeita os saltos.",
"Se possível, abra a página no celular e compare os teclados de email, tel e number.",
],
"exercise": "Monte um formulário de pedido de orçamento de uma gráfica com: e-mail de contato, telefone, quantidade de cópias em number entre 10 e 10000, data desejada de entrega em date e cor predominante do material em color. Todos os campos com label associado e name.",
"solution_code": '''<body>
  <h1>Peça seu orçamento</h1>
  <form action="/orcamento" method="post">
    <p>
      <label for="email">E-mail</label><br>
      <input type="email" id="email" name="email" autocomplete="email">
    </p>
    <p>
      <label for="telefone">Telefone com DDD</label><br>
      <input type="tel" id="telefone" name="telefone" autocomplete="tel">
    </p>
    <p>
      <label for="quantidade">Quantidade de cópias</label><br>
      <input type="number" id="quantidade" name="quantidade" min="10" max="10000" step="10">
    </p>
    <p>
      <label for="entrega">Data desejada de entrega</label><br>
      <input type="date" id="entrega" name="entrega">
    </p>
    <p>
      <label for="cor">Cor predominante</label><br>
      <input type="color" id="cor" name="cor" value="#3366cc">
    </p>
    <button type="submit">Solicitar orçamento</button>
  </form>
</body>''',
"solution_explanation": "Cada dado ganhou o tipo correspondente, com limites onde fazem sentido: quantidade entre 10 e 10000 em saltos de 10, data por calendário e cor por seletor. O telefone ficou em tel, preservando formatação e zero à esquerda. O acerto se mede pela interface que cada campo apresenta e pelos erros que ela impede antes do envio.",
"challenge": "Adicione ao formulário um campo de horário de retirada com type time e um campo oculto com o código da campanha. Reflita sobre por que o campo oculto nunca deve guardar informação secreta.",
"common_error": "O erro mais comum é usar text para tudo, perdendo teclado adequado e validação, ou o oposto, usar number para telefone e documentos, que têm formatação e zeros à esquerda. Outro deslize é confiar só na validação do navegador e esquecer que o servidor precisa conferir tudo de novo. Para diagnosticar, pergunte de cada campo: qual é a natureza deste dado e qual interface o navegador oferece para ela? Se a resposta for 'texto livre', text está certo; senão, há um tipo específico esperando.",
"quiz": [
{"question": "Por que telefone não deve usar type number?", "answer": "Porque telefone tem formatação, espaços e zero à esquerda.", "explanation": "O tipo tel preserva o formato e traz o teclado de telefone."},
{"question": "O que o type email oferece além do campo de texto?", "answer": "Teclado com arroba e validação de formato no envio.", "explanation": "É a primeira linha de defesa, sem dispensar a validação no servidor."},
{"question": "Para que servem min, max e step?", "answer": "Definir limites e saltos de valores em campos numéricos e de data.", "explanation": "Eles impedem valores fora do intervalo já na interface."},
],
"summary": "Você conheceu os principais tipos de input e os benefícios de teclado, validação e controles que cada um traz. Aprendeu a não usar number para telefone e a declarar limites com min, max e step. Escolher o tipo pela natureza do dado é meio caminho para formulários sem frustração.",
"next_bridge": "Na próxima aula, validação nativa em profundidade: campos obrigatórios, padrões, tamanhos e as mensagens que o navegador mostra quando algo está errado.",
},
{
"number": 22,
"title": "Validação nativa e campos obrigatórios",
"objective": "Ao final desta aula, você saberá marcar campos obrigatórios e aplicar restrições de formato, tamanho e padrão com atributos HTML. Você entenderá os limites da validação no navegador e a importância de mensagens claras.",
"explanation": [
"A validação nativa é o conjunto de conferências que o próprio navegador faz antes de enviar o formulário, sem nenhuma linha de JavaScript. O atributo mais conhecido é o required, que marca o campo como obrigatório: se estiver vazio, o envio é bloqueado e o navegador mostra uma mensagem junto ao campo, levando o foco até ele. Campos obrigatórios devem ser sinalizados também no rótulo, com a palavra 'obrigatório' ou um asterisco explicado, porque a pessoa precisa saber o que é exigido antes de tentar enviar, e não descobrir pelo erro.",
"Além do required, vários atributos restringem o formato aceito. O minlength e o maxlength limitam o tamanho do texto, úteis para senhas e nomes de usuário. O pattern aceita uma expressão regular que o valor precisa satisfazer, como um código postal em formato específico, e deve vir acompanhado do atributo title explicando o formato esperado, pois a mensagem padrão do navegador é genérica. Para números e datas, min, max e step, que já conhecemos, também participam da validação. Combinados com os tipos certos, esses atributos cobrem a maioria das regras simples de formulário.",
"É importante conhecer os limites dessa validação. As mensagens variam de navegador para navegador e de idioma para idioma, e o visual delas não pode ser estilizado com CSS comum. Mais grave: a validação no navegador é apenas uma conveniência para quem preenche, nunca uma garantia de segurança, porque pode ser desativada ou contornada por quem envia dados diretamente ao servidor. Toda regra importante precisa ser conferida de novo no servidor. A validação nativa existe para dar retorno rápido e evitar viagens desnecessárias, não para proteger o sistema.",
"Boas práticas de validação são, acima de tudo, boas práticas de comunicação. Peça apenas o que é realmente necessário: cada campo obrigatório a mais é um motivo para abandonar o formulário. Explique o formato antes do erro, com instruções visíveis junto ao campo, e não só depois. Quando houver erro, a mensagem ideal diz o que está errado e como corrigir, em linguagem simples. E evite regras rígidas demais para dados variáveis, como exigir um formato único de telefone num país com tantos formatos; validar de menos frustra menos que validar errado.",
],
"code": '''<body>
  <h1>Crie sua conta</h1>
  <form action="/conta" method="post">
    <p>
      <label for="nome">Nome completo (obrigatório)</label><br>
      <input type="text" id="nome" name="nome" autocomplete="name" required>
    </p>
    <p>
      <label for="email">E-mail (obrigatório)</label><br>
      <input type="email" id="email" name="email" autocomplete="email" required>
    </p>
    <p>
      <label for="senha">Senha (obrigatório, mínimo de 8 caracteres)</label><br>
      <input type="password" id="senha" name="senha"
             autocomplete="new-password" required minlength="8">
    </p>
    <p>
      <label for="apelido">Apelido (opcional, até 20 caracteres)</label><br>
      <input type="text" id="apelido" name="apelido" maxlength="20">
    </p>
    <button type="submit">Criar conta</button>
  </form>
</body>''',
"code_explanation": [
"`required` nos três primeiros campos — o envio é bloqueado se algum estiver vazio.",
"O rótulo avisa '(obrigatório)', para a exigência ser conhecida antes do erro.",
"`minlength=\"8\"` na senha — regra de tamanho mínimo conferida pelo navegador.",
"A instrução do mínimo está no próprio rótulo, visível antes da digitação.",
"`maxlength=\"20\"` no apelido opcional — limita o tamanho sem tornar o campo obrigatório.",
"Campos opcionais são identificados como opcionais, reduzindo a dúvida de quem preenche.",
],
"example2_title": "Aplicando numa inscrição com código postal",
"example2_context": "Um curso presencial pede o CEP para organizar o transporte dos alunos. O campo precisa do formato brasileiro de CEP, com instrução clara e validação por padrão.",
"code2": '''<body>
  <h1>Inscrição no curso presencial</h1>
  <form action="/inscricao" method="post">
    <p>
      <label for="nome">Nome completo (obrigatório)</label><br>
      <input type="text" id="nome" name="nome" autocomplete="name" required>
    </p>
    <p>
      <label for="cep">CEP (obrigatório, formato 00000-000)</label><br>
      <input type="text" id="cep" name="cep" autocomplete="postal-code"
             inputmode="numeric" required
             pattern="[0-9]{5}-[0-9]{3}"
             title="Digite o CEP no formato 00000-000">
    </p>
    <button type="submit">Inscrever-se</button>
  </form>
</body>''',
"example2_explanation": "O pattern exige cinco dígitos, hífen e três dígitos, e o title explica o formato na mensagem de erro, compensando a genericidade do aviso padrão. O rótulo já mostra o formato esperado antes da digitação, e o inputmode numeric traz teclado numérico no celular sem os problemas do type number. Mesmo assim, o servidor deve conferir o CEP de novo, porque a validação do navegador pode ser contornada.",
"hands_on": [
"Crie validacao.html com o formulário de conta e tente enviar com campos vazios para ver as mensagens.",
"Preencha uma senha com menos de oito caracteres e observe o bloqueio e a mensagem exibida.",
"Teste o campo de CEP com formatos errados, como sem hífen ou com letras, e leia as mensagens.",
"Remova o title do campo de CEP e compare a clareza da mensagem de erro; depois restaure.",
"Marque um campo opcional como required de propósito e reflita sobre o atrito que isso cria; reverta.",
"Desative temporariamente a validação com o atributo novalidate no form e perceba que o envio passa sem conferência alguma.",
],
"exercise": "Monte um formulário de cadastro de voluntário com nome obrigatório, e-mail obrigatório e válido, telefone opcional, senha de voluntário com mínimo de 10 caracteres e um código de turma no padrão de duas letras maiúsculas seguidas de dois dígitos, com title explicando. Sinalize obrigatoriedade e formatos nos rótulos.",
"solution_code": '''<body>
  <h1>Cadastro de voluntário</h1>
  <form action="/voluntarios" method="post">
    <p>
      <label for="nome">Nome completo (obrigatório)</label><br>
      <input type="text" id="nome" name="nome" autocomplete="name" required>
    </p>
    <p>
      <label for="email">E-mail (obrigatório)</label><br>
      <input type="email" id="email" name="email" autocomplete="email" required>
    </p>
    <p>
      <label for="telefone">Telefone (opcional)</label><br>
      <input type="tel" id="telefone" name="telefone" autocomplete="tel">
    </p>
    <p>
      <label for="senha">Senha (obrigatório, mínimo de 10 caracteres)</label><br>
      <input type="password" id="senha" name="senha"
             autocomplete="new-password" required minlength="10">
    </p>
    <p>
      <label for="turma">Código da turma (obrigatório, formato AA00)</label><br>
      <input type="text" id="turma" name="turma" required
             pattern="[A-Z]{2}[0-9]{2}"
             title="Digite duas letras maiúsculas e dois dígitos, como AB12">
    </p>
    <button type="submit">Cadastrar</button>
  </form>
</body>''',
"solution_explanation": "Cada regra tem sua instrução visível no rótulo e sua conferência no navegador: required nos campos essenciais, minlength na senha e pattern com title no código da turma. O telefone opcional está identificado como tal. O teste é tentar enviar com cada erro possível e receber uma mensagem compreensível, sem precisar adivinhar o formato.",
"challenge": "Reescreva as instruções de um formulário real que você usa, tornando obrigatoriedade e formatos claros antes do erro. Anote quais campos obrigatórios poderiam virar opcionais sem prejuízo para o serviço.",
"common_error": "Os erros mais comuns são marcar tudo como obrigatório, afastando quem preenche, usar pattern sem title nem instrução, gerando mensagens enigmáticas, e confiar só na validação do navegador para regras de segurança. Também aparece o asterisco de obrigatório sem explicação em lugar nenhum. Para diagnosticar, tente enviar o formulário vazio e com formatos errados, lendo cada mensagem como se fosse a primeira vez: se você não souber como corrigir, a comunicação falhou, mesmo que a validação funcione.",
"quiz": [
{"question": "O que o atributo required faz?", "answer": "Marca o campo como obrigatório e bloqueia o envio se estiver vazio.", "explanation": "O navegador mostra mensagem e leva o foco ao campo com problema."},
{"question": "Por que acompanhar o pattern de um title?", "answer": "Para explicar o formato esperado na mensagem de erro.", "explanation": "Sem isso, o aviso padrão é genérico e não ensina a corrigir."},
{"question": "A validação do navegador garante segurança?", "answer": "Não; ela pode ser contornada e o servidor deve conferir tudo.", "explanation": "Ela serve para retorno rápido a quem preenche, não como barreira de proteção."},
],
"summary": "Você aprendeu a validar formulários com required, minlength, maxlength e pattern acompanhado de title, sempre comunicando as regras antes do erro. Entendeu que a validação nativa é conveniência, não segurança. Formulários claros pedem pouco, explicam o formato e ajudam a corrigir.",
"next_bridge": "Na próxima aula, campos de escolha: radio, checkbox e fieldset, para selecionar uma opção, várias opções ou confirmar concordâncias.",
},
{
"number": 23,
"title": "Escolhas: radio, checkbox e fieldset",
"objective": "Ao final desta aula, você saberá criar grupos de opções exclusivas com radio, seleções múltiplas com checkbox e agrupar campos relacionados com fieldset e legend. Você entenderá o papel do atributo name nos grupos.",
"explanation": [
"Nem todo dado é texto livre: muitas vezes a pessoa escolhe entre opções conhecidas. Para escolha única entre alternativas, o controle é o radio, aqueles círculos em que marcar um desmarca os outros. O segredo do comportamento está no atributo name: todos os radios do grupo compartilham o mesmo name, e é isso que os torna mutuamente exclusivos e faz o envio levar apenas o valor escolhido. Cada opção tem seu value, que é o dado enviado, enquanto o rótulo mostra o texto amigável para quem preenche.",
"Para escolhas múltiplas independentes, o controle é o checkbox, a caixinha que pode ser marcada e desmarcada livremente. Ele serve para selecionar vários interesses, adicionais de um pedido ou confirmações isoladas, como aceitar os termos de uso. Checkboxes de um mesmo conjunto costumam compartilhar o name, e o envio leva todos os valores marcados. Um checkbox sozinho, como o de aceite, tem comportamento próprio: se estiver desmarcado, nada é enviado, fato importante para o servidor interpretar a ausência como recusa.",
"Grupos de opções precisam de uma pergunta que os apresente, e é aí que entram fieldset e legend. O fieldset agrupa campos relacionados e desenha uma borda ao redor por padrão; o legend é o título do grupo, como 'Forma de pagamento' ou 'Interesses'. Para leitores de tela, o legend é anunciado junto de cada opção, dando o contexto da escolha: sem ele, a pessoa ouve 'Pix, botão de opção' sem saber a que pergunta aquilo responde. O legend deve ser o primeiro filho do fieldset, e cada opção continua precisando do seu próprio label.",
"Algumas decisões de uso merecem cuidado. Se uma opção já vem marcada com o atributo checked, que seja a mais comum ou a recomendada, nunca uma armadilha de consentimento pré-marcado, prática condenada em privacidade. Para grupos obrigatórios de radio, o required em um dos itens torna a escolha exigida pelo grupo inteiro. E quando as opções são muitas, mais de seis ou sete, radio e checkbox ocupam espaço demais; nesses casos, o select da próxima aula costuma ser melhor, desde que as opções não precisem ficar todas visíveis para comparação.",
],
"code": '''<body>
  <h1>Finalizar pedido</h1>
  <form action="/pedido" method="post">
    <fieldset>
      <legend>Forma de pagamento</legend>
      <p>
        <input type="radio" id="pag-pix" name="pagamento" value="pix" checked>
        <label for="pag-pix">Pix (aprovação imediata)</label>
      </p>
      <p>
        <input type="radio" id="pag-cartao" name="pagamento" value="cartao">
        <label for="pag-cartao">Cartão de crédito</label>
      </p>
      <p>
        <input type="radio" id="pag-boleto" name="pagamento" value="boleto">
        <label for="pag-boleto">Boleto bancário</label>
      </p>
    </fieldset>

    <fieldset>
      <legend>Adicionais</legend>
      <p>
        <input type="checkbox" id="adic-queijo" name="adicionais" value="queijo">
        <label for="adic-queijo">Queijo extra</label>
      </p>
      <p>
        <input type="checkbox" id="adic-bacon" name="adicionais" value="bacon">
        <label for="adic-bacon">Bacon crocante</label>
      </p>
    </fieldset>

    <button type="submit">Confirmar pedido</button>
  </form>
</body>''',
"code_explanation": [
"`<fieldset>` com `<legend>Forma de pagamento</legend>` — agrupa as opções sob a pergunta que elas respondem.",
"Os três radios compartilham `name=\"pagamento\"`, o que os torna exclusivos entre si.",
"`value=\"pix\"` é o dado enviado; o label mostra o texto amigável 'Pix (aprovação imediata)'.",
"`checked` no Pix — opção mais comum já marcada, sem armadilha.",
"Os checkboxes compartilham `name=\"adicionais\"` e podem ser marcados em qualquer combinação.",
"Cada opção tem label associado, então clicar no texto marca o controle.",
],
"example2_title": "Aplicando numa pesquisa de satisfação",
"example2_context": "Uma escola de música quer saber a avaliação geral do curso e quais atividades extras interessam aos alunos. Avaliação é escolha única; interesses, escolha múltipla.",
"code2": '''<body>
  <h1>Pesquisa de satisfação</h1>
  <form action="/pesquisa" method="post">
    <fieldset>
      <legend>Como você avalia o curso?</legend>
      <p>
        <input type="radio" id="aval-otimo" name="avaliacao" value="otimo" required>
        <label for="aval-otimo">Ótimo</label>
      </p>
      <p>
        <input type="radio" id="aval-bom" name="avaliacao" value="bom">
        <label for="aval-bom">Bom</label>
      </p>
      <p>
        <input type="radio" id="aval-regular" name="avaliacao" value="regular">
        <label for="aval-regular">Regular</label>
      </p>
    </fieldset>

    <fieldset>
      <legend>Quais atividades extras interessam a você?</legend>
      <p>
        <input type="checkbox" id="extra-coral" name="extras" value="coral">
        <label for="extra-coral">Coral da escola</label>
      </p>
      <p>
        <input type="checkbox" id="extra-orquestra" name="extras" value="orquestra">
        <label for="extra-orquestra">Orquestra de alunos</label>
      </p>
      <p>
        <input type="checkbox" id="extra-teoria" name="extras" value="teoria">
        <label for="extra-teoria">Aulas de teoria musical</label>
      </p>
    </fieldset>

    <button type="submit">Enviar respostas</button>
  </form>
</body>''',
"example2_explanation": "A avaliação usa radio com required no primeiro item, tornando a resposta obrigatória para o grupo todo, e nenhuma opção vem pré-marcada para não induzir a resposta. Os interesses usam checkbox, permitindo marcar quantos quiser, inclusive nenhum. Os legends formulam as perguntas, então cada opção é anunciada com seu contexto por leitores de tela. A estrutura separa claramente o que é escolha única do que é múltipla.",
"hands_on": [
"Crie escolhas.html com o formulário de pedido e alterne os radios para ver a exclusividade.",
"Mude o name de um radio para outro valor e observe que ele passa a poder ficar marcado junto com os demais; corrija.",
"Marque os dois checkboxes e envie o formulário observando os valores na URL ao trocar o método para get.",
"Remova o legend de um grupo e reflita sobre a perda de contexto; depois restaure.",
"Clique nos textos dos rótulos e confirme que os controles correspondentes são marcados.",
"Adicione um checkbox de aceite de termos com required e tente enviar sem marcá-lo.",
],
"exercise": "Monte um formulário de inscrição para um congresso com: um fieldset de turno com radios manhã, tarde e noite, sendo manhã pré-marcada; um fieldset de oficinas com três checkboxes; e um checkbox obrigatório de aceite do código de conduta, com label claro. Todos com name, value e label associados.",
"solution_code": '''<body>
  <h1>Inscrição no congresso</h1>
  <form action="/congresso" method="post">
    <fieldset>
      <legend>Turno preferido</legend>
      <p>
        <input type="radio" id="turno-manha" name="turno" value="manha" checked>
        <label for="turno-manha">Manhã</label>
      </p>
      <p>
        <input type="radio" id="turno-tarde" name="turno" value="tarde">
        <label for="turno-tarde">Tarde</label>
      </p>
      <p>
        <input type="radio" id="turno-noite" name="turno" value="noite">
        <label for="turno-noite">Noite</label>
      </p>
    </fieldset>

    <fieldset>
      <legend>Oficinas de interesse</legend>
      <p>
        <input type="checkbox" id="oficina-escrita" name="oficinas" value="escrita">
        <label for="oficina-escrita">Escrita criativa</label>
      </p>
      <p>
        <input type="checkbox" id="oficina-foto" name="oficinas" value="fotografia">
        <label for="oficina-foto">Fotografia com celular</label>
      </p>
      <p>
        <input type="checkbox" id="oficina-video" name="oficinas" value="video">
        <label for="oficina-video">Edição de vídeo</label>
      </p>
    </fieldset>

    <p>
      <input type="checkbox" id="aceite" name="aceite" value="sim" required>
      <label for="aceite">Li e aceito o código de conduta do congresso (obrigatório)</label>
    </p>

    <button type="submit">Inscrever-se</button>
  </form>
</body>''',
"solution_explanation": "Os radios de turno compartilham o name e têm a opção comum pré-marcada; as oficinas são checkboxes independentes; o aceite é um checkbox obrigatório isolado, sem pré-marcação, como manda a ética do consentimento. Cada grupo tem fieldset e legend formulando a pergunta. Tentar enviar sem aceitar o código deve bloquear com mensagem junto à caixinha.",
"challenge": "Transforme um grupo de oito radios de uma pesquisa qualquer em uma decisão fundamentada: manter radios visíveis ou migrar para select? Escreva os prós e contras considerando comparação das opções, espaço na tela e uso no celular.",
"common_error": "Os erros mais comuns são dar names diferentes aos radios do mesmo grupo, quebrando a exclusividade, esquecer o value, enviando apenas 'on' sem dizer qual opção foi escolhida, e deixar grupos sem fieldset e legend, sem a pergunta que dá contexto. Também aparece o checkbox de consentimento pré-marcado, que invalida o aceite. Para diagnosticar, marque duas opções do grupo: se as duas ficarem marcadas num radio, o name está errado; envie e confira os valores recebidos.",
"quiz": [
{"question": "O que torna radios mutuamente exclusivos?", "answer": "Compartilharem o mesmo atributo name.", "explanation": "O name define o grupo; marcar um desmarca os outros do mesmo grupo."},
{"question": "Para que servem fieldset e legend?", "answer": "Agrupar campos relacionados sob um título que formula a pergunta.", "explanation": "O legend dá contexto a cada opção, inclusive para leitores de tela."},
{"question": "Por que não pré-marcar o aceite de termos?", "answer": "Porque consentimento precisa ser uma ação consciente da pessoa.", "explanation": "Pré-marcação é armadilha e pode invalidar o aceite."},
],
"summary": "Você aprendeu a criar escolhas únicas com radio, múltiplas com checkbox e a agrupar tudo com fieldset e legend, entendendo o papel do name e do value. Viu os cuidados com pré-marcação e obrigatoriedade de grupo. Seus formulários agora perguntam e registram escolhas com clareza.",
"next_bridge": "Na próxima aula, listas suspensas e textos longos: select, textarea e datalist, para quando as opções são muitas ou a resposta é livre e extensa.",
},
{
"number": 24,
"title": "Select, textarea e datalist",
"objective": "Ao final desta aula, você saberá criar listas suspensas com <select> e <option>, agrupar opções com <optgroup>, coletar textos longos com <textarea> e sugerir valores com <datalist>. Você escolherá entre essas ferramentas e os radios.",
"explanation": [
"Quando as opções de escolha são muitas, mostrar todas como radios ocupa a página inteira. O elemento <select> resolve isso com uma lista suspensa: fechado, mostra a opção atual; aberto, revela as alternativas em <option> para escolher uma. Cada option tem um value, que é o dado enviado, e um texto visível. Estados, países, categorias de produto e horários disponíveis são usos clássicos. A primeira opção costuma ser um convite neutro, como 'Selecione o estado', com value vazio, para não fingir que a primeira alternativa real já foi escolhida.",
"O select também pode permitir múltiplas escolhas com o atributo multiple, transformando-se numa lista visível em que se seleciona com cliques combinados a teclas. Na prática, esse controle é pouco conhecido de quem usa e funciona mal no celular, então checkboxes costumam ser a melhor escolha para seleção múltipla. Já o agrupamento de opções dentro do select se faz com <optgroup>, que cria subtítulos não selecionáveis, como regiões agrupando estados ou categorias agrupando produtos, facilitando a varredura de listas longas.",
"Para respostas livres e longas, como mensagens, descrições e comentários, o campo é o <textarea>, uma área de texto de várias linhas. Diferente do input, ele tem abertura e fechamento, e o conteúdo entre as tags é o valor inicial. Os atributos rows e cols sugerem o tamanho visível, embora o CSS costume assumir esse papel, e maxlength pode limitar o tamanho da mensagem, com a instrução correspondente no rótulo. Um textarea bem dimensionado comunica a expectativa: caixa grande convida a escrever bastante; caixa de duas linhas sugere resposta curta.",
"O <datalist> é um meio-termo elegante entre texto livre e lista fechada: ligado a um input pelo atributo list, ele sugere opções enquanto a pessoa digita, mas aceita qualquer valor, inclusive fora das sugestões. Serve para cidades atendidas, marcas ou assuntos frequentes, em que a sugestão acelera sem aprisionar. Se o valor precisa ser exatamente um dos listados, o select é a ferramenta certa; se a lista é só ajuda, datalist. Conhecer os três controles permite casar cada pergunta com a liberdade de resposta adequada.",
],
"code": '''<body>
  <h1>Fale conosco</h1>
  <form action="/contato" method="post">
    <p>
      <label for="assunto">Assunto</label><br>
      <select id="assunto" name="assunto" required>
        <option value="">Selecione o assunto</option>
        <option value="pedido">Dúvida sobre pedido</option>
        <option value="troca">Troca ou devolução</option>
        <option value="elogio">Elogio</option>
        <option value="outro">Outro assunto</option>
      </select>
    </p>
    <p>
      <label for="mensagem">Sua mensagem</label><br>
      <textarea id="mensagem" name="mensagem" rows="6" cols="50"
                maxlength="1000" required
                placeholder="Conte com detalhes o que aconteceu"></textarea>
    </p>
    <button type="submit">Enviar mensagem</button>
  </form>
</body>''',
"code_explanation": [
"`<select id=\"assunto\" name=\"assunto\" required>` — lista suspensa obrigatória, com rótulo associado.",
"`<option value=\"\">Selecione o assunto</option>` — opção neutra inicial, que não conta como escolha válida.",
"Cada `<option value=\"pedido\">` envia o value curto, enquanto o texto visível explica a opção.",
"`<textarea ... rows=\"6\" cols=\"50\">` — área de várias linhas, dimensionada para uma mensagem detalhada.",
"`maxlength=\"1000\"` limita a mensagem, e o placeholder orienta o que escrever.",
"O textarea tem fechamento próprio, diferente do input vazio.",
],
"example2_title": "Aplicando num pedido de entrega",
"example2_context": "Uma pizzaria quer o bairro da entrega, com sugestões dos bairros atendidos, e o tamanho da pizza agrupado por faixa. O bairro aceita texto livre com ajuda; o tamanho é escolha fechada.",
"code2": '''<body>
  <h1>Peça sua pizza</h1>
  <form action="/pedido" method="post">
    <p>
      <label for="bairro">Bairro de entrega</label><br>
      <input type="text" id="bairro" name="bairro" list="bairros-atendidos"
             placeholder="Comece a digitar o bairro">
      <datalist id="bairros-atendidos">
        <option value="Centro"></option>
        <option value="Jardim Botânico"></option>
        <option value="Vila Nova"></option>
        <option value="Parque das Flores"></option>
      </datalist>
    </p>
    <p>
      <label for="tamanho">Tamanho da pizza</label><br>
      <select id="tamanho" name="tamanho" required>
        <option value="">Selecione o tamanho</option>
        <optgroup label="Para uma ou duas pessoas">
          <option value="broto">Broto, 4 fatias</option>
          <option value="media">Média, 6 fatias</option>
        </optgroup>
        <optgroup label="Para a família">
          <option value="grande">Grande, 8 fatias</option>
          <option value="familia">Família, 12 fatias</option>
        </optgroup>
      </select>
    </p>
    <p>
      <label for="observacoes">Observações (opcional)</label><br>
      <textarea id="observacoes" name="observacoes" rows="3" cols="50"
                placeholder="Ex.: sem cebola, ponto da massa bem assado"></textarea>
    </p>
    <button type="submit">Fazer pedido</button>
  </form>
</body>''',
"example2_explanation": "O bairro usa datalist: quem mora num bairro atendido escolhe da sugestão em dois toques, e quem está fora ainda consegue digitar o nome para a pizzaria avaliar. O tamanho usa select com optgroup, separando pizzas pequenas das familiares e obrigando uma escolha válida. As observações vão num textarea curto e opcional, dimensionado para recados breves. Cada controle combina com a liberdade que a resposta pede.",
"hands_on": [
"Crie selecoes.html com o formulário de contato e teste a lista suspensa e a área de mensagem.",
"Tente enviar sem escolher o assunto e veja a validação do required no select.",
"Adicione um optgroup ao select de assuntos, separando dúvidas de elogios.",
"Digite no campo com datalist do exemplo da pizzaria e observe as sugestões filtrando.",
"Escreva uma mensagem longa no textarea e observe a rolagem interna e o limite de caracteres.",
"Compare um grupo de quatro radios com um select de quatro opções, pensando em espaço e comparação.",
],
"exercise": "Monte um formulário de adoção de animais com: select de espécie com opção neutra e pelo menos três espécies, campo de cidade com datalist de quatro cidades atendidas, e textarea de motivação com seis linhas, obrigatória e limite de 800 caracteres sinalizado no rótulo. Todos com label e name.",
"solution_code": '''<body>
  <h1>Adote um amigo</h1>
  <form action="/adocao" method="post">
    <p>
      <label for="especie">Espécie desejada</label><br>
      <select id="especie" name="especie" required>
        <option value="">Selecione a espécie</option>
        <option value="cachorro">Cachorro</option>
        <option value="gato">Gato</option>
        <option value="coelho">Coelho</option>
      </select>
    </p>
    <p>
      <label for="cidade">Sua cidade</label><br>
      <input type="text" id="cidade" name="cidade" list="cidades-atendidas"
             placeholder="Comece a digitar a cidade">
      <datalist id="cidades-atendidas">
        <option value="Campinas"></option>
        <option value="Valinhos"></option>
        <option value="Vinhedo"></option>
        <option value="Sumaré"></option>
      </datalist>
    </p>
    <p>
      <label for="motivacao">Por que você quer adotar? (até 800 caracteres)</label><br>
      <textarea id="motivacao" name="motivacao" rows="6" cols="50"
                maxlength="800" required></textarea>
    </p>
    <button type="submit">Enviar candidatura</button>
  </form>
</body>''',
"solution_explanation": "A espécie é escolha fechada em select com opção neutra e required; a cidade é texto livre ajudado por datalist; a motivação é texto longo em textarea dimensionado e limitado, com o limite anunciado no rótulo. O acerto está em casar cada pergunta com o controle certo, em vez de usar um único tipo de campo para tudo.",
"challenge": "Acrescente ao formulário um select de porte do animal com optgroup separando portes pequenos e grandes, e reflita sobre quando optgroup ajuda e quando apenas complica uma lista curta.",
"common_error": "Os erros mais comuns são deixar a primeira opção real do select como se já estivesse escolhida, sem opção neutra, esquecer o name do select ou do textarea, perdendo o dado no envio, e usar input de uma linha para mensagens longas. Também aparece o datalist tratado como lista fechada, frustrando quem digita fora das sugestões e é barrado depois. Para diagnosticar, envie o formulário e confira os valores; e pergunte de cada campo se a resposta é fechada, sugerida ou livre.",
"quiz": [
{"question": "Para que serve a primeira opção com value vazio no select?", "answer": "Ser um convite neutro, sem fingir uma escolha já feita.", "explanation": "Com required, ela obriga uma seleção consciente entre as opções reais."},
{"question": "Qual a diferença entre select e datalist?", "answer": "O select fecha as opções; o datalist apenas sugere, aceitando texto livre.", "explanation": "Escolha a ferramenta conforme a liberdade que a resposta pede."},
{"question": "Quando usar textarea em vez de input text?", "answer": "Para respostas longas de várias linhas, como mensagens.", "explanation": "O tamanho da caixa comunica a extensão esperada da resposta."},
],
"summary": "Você aprendeu a criar listas suspensas com select, option e optgroup, textos longos com textarea e sugestões livres com datalist. Sabe escolher entre radios, select e datalist conforme número de opções e liberdade de resposta. Falta a peça que dispara tudo isso.",
"next_bridge": "Na próxima aula, botões e envio de formulário: submit, reset, button e os cuidados para a ação principal ser clara e segura.",
},
{
"number": 25,
"title": "Botões e envio de formulário",
"objective": "Ao final desta aula, você saberá criar botões de envio, limpeza e ação com <button>, escolher textos que descrevem a ação e evitar envios acidentais ou duplicados. Você fechará o ciclo completo de um formulário.",
"explanation": [
"O botão é o ponto de decisão do formulário: é ele que transforma campos preenchidos em envio. O elemento <button> é a forma moderna e flexível de criá-lo, aceitando texto e até pequenos elementos internos, como um ícone acompanhado de rótulo. O atributo type define o comportamento: submit envia o formulário, reset limpa os campos de volta aos valores iniciais e button não faz nada por si só, servindo para ações controladas por JavaScript. Um detalhe traiçoeiro: dentro de um formulário, um button sem type se comporta como submit, então declarar o tipo sempre é a prática segura.",
"O texto do botão deve descrever a ação e, quando possível, o objeto: 'Enviar encomenda', 'Criar conta', 'Solicitar reserva' comunicam muito mais que 'Enviar', 'OK' ou 'Clique aqui'. Quem usa leitor de tela pode navegar só pelos botões da página, e textos genéricos repetidos não dizem o que cada um faz. Também vale manter um único botão principal de envio por formulário, para não gerar dúvida sobre qual caminho concluir; ações secundárias, como cancelar, costumam ser links ou botões de menor destaque visual.",
"O botão reset merece um aviso: ele apaga tudo o que foi preenchido com um clique, sem pedir confirmação, e quase nunca é o que a pessoa quer. Um toque acidental num formulário longo destrói minutos de trabalho e gera frustração desproporcional ao benefício. Por isso, a recomendação moderna é simplesmente não oferecer reset na maioria dos formulários. Se a limpeza for realmente necessária, que seja uma ação secundária, distante do botão principal e, idealmente, com confirmação. O mesmo cuidado vale para botões de excluir dados, que pedem confirmação explícita.",
"Também existe a forma antiga de criar botões com <input type=\"submit\" value=\"Enviar\">, em que o texto vai no atributo value. Ela funciona, mas o elemento button é mais flexível e legível, sendo a escolha recomendada em código novo. Por fim, o envio em si fecha o ciclo que começamos na aula do form: ao clicar em submit, o navegador valida os campos, monta os pares de name e valor e despacha para o action pelo method definido. Entender esse caminho completo, do rótulo ao botão, é dominar a base de toda interação na web.",
],
"code": '''<body>
  <h1>Encomende seu bolo</h1>
  <form action="/encomendas" method="post">
    <p>
      <label for="nome">Seu nome (obrigatório)</label><br>
      <input type="text" id="nome" name="nome" autocomplete="name" required>
    </p>
    <p>
      <label for="sabor">Sabor do bolo (obrigatório)</label><br>
      <input type="text" id="sabor" name="sabor" required>
    </p>
    <p>
      <button type="submit">Enviar encomenda</button>
      <a href="cardapio.html">Voltar ao cardápio</a>
    </p>
  </form>
</body>''',
"code_explanation": [
"`<button type=\"submit\">Enviar encomenda</button>` — botão principal, com texto que descreve ação e objeto.",
"O type declarado explicitamente evita o comportamento padrão surpreendente do button sem tipo.",
"`<a href=\"cardapio.html\">Voltar ao cardápio</a>` — ação secundária como link, sem competir com o envio.",
"Não há botão reset: nada aqui pode apagar o preenchimento por acidente.",
"Ao enviar, o navegador valida os required antes de despachar os dados ao action.",
],
"example2_title": "Aplicando numa tela de login",
"example2_context": "Uma área do aluno pede e-mail e senha. A ação principal é entrar; recuperar a senha e criar conta são caminhos secundários que não devem parecer botões de envio.",
"code2": '''<body>
  <h1>Área do aluno</h1>
  <form action="/entrar" method="post">
    <p>
      <label for="email">E-mail</label><br>
      <input type="email" id="email" name="email" autocomplete="email" required>
    </p>
    <p>
      <label for="senha">Senha</label><br>
      <input type="password" id="senha" name="senha"
             autocomplete="current-password" required>
    </p>
    <p>
      <button type="submit">Entrar na minha conta</button>
    </p>
    <p>
      <a href="recuperar-senha.html">Esqueci minha senha</a> ·
      <a href="cadastro.html">Ainda não tenho conta</a>
    </p>
  </form>
</body>''',
"example2_explanation": "Há um único botão de envio, com texto completo e inequívoco, e os caminhos alternativos são links, que não submetem nada. O autocomplete current-password conversa com gerenciadores de senha para o preenchimento correto. Se 'esqueci minha senha' fosse um button sem type dentro do form, ele enviaria o login por acidente, o tipo de bug que a declaração explícita de type evita.",
"hands_on": [
"Crie botoes.html com o formulário de encomenda e teste o envio com campos vazios e preenchidos.",
"Adicione um button sem type dentro do form e observe que ele também envia; depois declare type button e compare.",
"Acrescente um botão reset, preencha tudo, clique nele e sinta a perda do preenchimento; remova-o em seguida.",
"Reescreva textos vagos de botão, como 'OK' e 'Enviar', para ações completas e específicas.",
"Transforme uma ação secundária que esteja como botão em link e avalie a hierarquia resultante.",
"Pressione Enter dentro de um campo de texto e observe que o formulário é enviado, mesmo sem clicar no botão.",
],
"exercise": "Monte um formulário de agendamento de consulta com nome, telefone e data, um único botão principal com texto descritivo, um link secundário para voltar à página inicial e nenhum botão reset. Todos os campos com label, name e validações básicas coerentes.",
"solution_code": '''<body>
  <h1>Agende sua consulta</h1>
  <form action="/agendamento" method="post">
    <p>
      <label for="nome">Nome completo (obrigatório)</label><br>
      <input type="text" id="nome" name="nome" autocomplete="name" required>
    </p>
    <p>
      <label for="telefone">Telefone com DDD (obrigatório)</label><br>
      <input type="tel" id="telefone" name="telefone" autocomplete="tel" required>
    </p>
    <p>
      <label for="data">Data preferida (obrigatório)</label><br>
      <input type="date" id="data" name="data" required>
    </p>
    <p>
      <button type="submit">Solicitar agendamento</button>
      <a href="index.html">Voltar à página inicial</a>
    </p>
  </form>
</body>''',
"solution_explanation": "O formulário tem uma única ação principal clara, 'Solicitar agendamento', e a volta é um link que não envia nada. Não há reset para apagar o preenchimento por acidente, e os campos obrigatórios estão sinalizados e validados. O critério de acerto é qualquer pessoa saber, só olhando os botões e links, o que acontece ao clicar em cada um.",
"challenge": "Projete os botões de uma tela de exclusão de conta: ação destrutiva, cancelamento e confirmação. Decida textos, tipos e hierarquia visual, e justifique como o desenho evita exclusões acidentais.",
"common_error": "Os erros mais comuns são button sem type dentro do formulário enviando sem querer, textos vagos como 'OK' que não descrevem a ação e o botão reset ao lado do principal, pronto para apagar tudo num clique errado. Também aparece o botão de envio fora do form, que não envia coisa alguma. Para diagnosticar, clique em cada botão e link da tela conferindo o que acontece, e leia apenas os textos clicáveis em sequência: eles devem contar a história das ações possíveis.",
"quiz": [
{"question": "O que acontece com um <button> sem type dentro de um formulário?", "answer": "Ele se comporta como submit e envia o formulário.", "explanation": "Por isso o type deve ser sempre declarado explicitamente."},
{"question": "Por que evitar o botão reset?", "answer": "Porque ele apaga todo o preenchimento com um clique, sem confirmação.", "explanation": "O benefício é pequeno e o custo de um clique acidental é alto."},
{"question": "Como deve ser o texto do botão principal?", "answer": "Descritivo da ação e do objeto, como 'Enviar encomenda'.", "explanation": "Textos vagos não dizem o que acontece, inclusive para quem navega só por botões."},
],
"summary": "Você fechou o ciclo dos formulários aprendendo os tipos de botão, a importância de textos descritivos, o perigo do reset e a hierarquia entre ação principal e secundárias. Da tag form ao botão de envio, você já constrói formulários completos, acessíveis e validados. É uma base sólida para tudo o que a web interativa exige.",
"next_bridge": "Na próxima aula, voltamos ao conteúdo rico com áudio e vídeo nativos, incorporando mídia sem depender de complementos externos.",
},
]
