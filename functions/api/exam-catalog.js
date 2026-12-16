// Banco da prova final: 150 questões teóricas (50 por tecnologia) + 9 desafios práticos (3 por tecnologia).
// Gerado para a nova prova; gabaritos e padrões de correção ficam SOMENTE no servidor.
export const examBank = [
 {
  "code": null,
  "correct": 0,
  "explanation": "Deve haver um único <main> visível com o conteúdo principal; header, nav e footer criam landmarks complementares de navegação.",
  "id": "html-001",
  "level": "intermediario",
  "options": [
   "Um único <main> para o artigo, com <header>, <nav> e <footer> como marcos distintos fora dele",
   "Vários <main>, um para cada seção do artigo, para facilitar o salto entre elas",
   "<div role=\"main\"> repetido em cada bloco importante da página",
   "<article> envolvendo toda a página, incluindo menu e rodapé"
  ],
  "prompt": "Uma página de artigo tem cabeçalho do site, menu principal, conteúdo do artigo e rodapé. Qual estrutura oferece a melhor navegação por landmarks para leitores de tela?",
  "review": "HTML semântico: landmarks e estrutura da página",
  "tech": "html",
  "topic": "Landmarks"
 },
 {
  "code": "<img src=\"divisor-ornamental.png\" alt=\"???\">",
  "correct": 1,
  "explanation": "Alt vazio sinaliza imagem decorativa e a remove da árvore de acessibilidade; omitir o alt faz alguns leitores anunciarem o nome do arquivo.",
  "id": "html-002",
  "level": "intermediario",
  "options": [
   "alt=\"imagem decorativa\" para o leitor de tela anunciar sua presença",
   "alt=\"\" (vazio), para que tecnologias assistivas a ignorem",
   "Sem o atributo alt, pois ele é opcional em imagens decorativas",
   "alt=\"divisor-ornamental.png\", usando o nome do arquivo como descrição"
  ],
  "prompt": "Uma imagem puramente decorativa, que não acrescenta informação ao texto ao redor, deve ser marcada como?",
  "review": "Acessibilidade: texto alternativo de imagens",
  "tech": "html",
  "topic": "Texto alternativo"
 },
 {
  "code": "<label>E-mail</label>\n<input type=\"email\" name=\"email\">",
  "correct": 2,
  "explanation": "A associação programática via for/id (ou aninhamento) liga o rótulo ao campo, permitindo clique para focar e anúncio correto por leitores de tela.",
  "id": "html-003",
  "level": "intermediario",
  "options": [
   "Adicionar placeholder=\"E-mail\" ao input e remover o label",
   "Envolver o label em um <a href=\"#email\"> para torná-lo clicável",
   "Associar label e campo com for/id correspondentes, ou envolver o input pelo label",
   "Adicionar tabindex=\"0\" ao label para que ele receba foco"
  ],
  "prompt": "Ao clicar no texto \"E-mail\", o campo não recebe foco. Qual é a correção mais adequada?",
  "review": "Formulários acessíveis: label, for e id",
  "tech": "html",
  "topic": "Rótulos de formulário"
 },
 {
  "code": "<form>\n  <input type=\"email\" required>\n  <button>Enviar</button>\n</form>",
  "correct": 3,
  "explanation": "required e type=\"email\" ativam a validação nativa: o envio é impedido e o navegador mostra a mensagem e foca o campo inválido.",
  "id": "html-004",
  "level": "intermediario",
  "options": [
   "O formulário é enviado com o campo vazio, pois required só vale com JavaScript",
   "O navegador preenche o campo automaticamente com o e-mail do usuário",
   "O campo é removido do envio e o formulário segue normalmente",
   "O navegador bloqueia o envio e exibe sua mensagem de validação no campo"
  ],
  "prompt": "Com o código abaixo, o que acontece ao enviar o formulário com o campo vazio, sem JavaScript envolvido?",
  "review": "Formulários: validação nativa e required",
  "tech": "html",
  "topic": "Validação nativa"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "Cabeçalhos marcados com th e scope criam a relação programática entre título e células, essencial para compreender a tabela sem enxergá-la.",
  "id": "html-005",
  "level": "intermediario",
  "options": [
   "O scope associa cada cabeçalho às suas células, permitindo ao leitor de tela anunciar a coluna de cada valor",
   "Porque <th> centraliza o texto automaticamente em todos os navegadores",
   "Porque <td> não pode conter texto em negrito dentro de tabelas",
   "Porque scope=\"col\" ordena as colunas da tabela ao clicar no cabeçalho"
  ],
  "prompt": "Em uma tabela de preços, por que usar <th scope=\"col\"> nos cabeçalhos em vez de <td> em negrito?",
  "review": "Tabelas acessíveis: th, scope e caption",
  "tech": "html",
  "topic": "Tabelas acessíveis"
 },
 {
  "code": "<picture>\n  <source media=\"(max-width: 600px)\" srcset=\"banner-mobile.jpg\">\n  <img src=\"banner-desktop.jpg\" alt=\"Promoção de verão\">\n</picture>",
  "correct": 1,
  "explanation": "O <picture> faz direção de arte: o navegador usa o primeiro <source> cuja condição casa, e o <img> interno é o elemento renderizado e o fallback.",
  "id": "html-006",
  "level": "intermediario",
  "options": [
   "Carregar as duas imagens e exibir ambas, uma sobre a outra",
   "Permitir ao navegador escolher a imagem mobile em telas estreitas, mantendo o <img> como base e fallback",
   "Substituir o atributo alt em telas pequenas",
   "Pré-carregar a imagem desktop enquanto a mobile é exibida"
  ],
  "prompt": "Qual é a função do elemento <source> dentro de <picture> no código abaixo?",
  "review": "Mídia responsiva: picture, source e srcset",
  "tech": "html",
  "topic": "Imagens responsivas"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "rel=\"noopener\" impede que a página aberta acesse window.opener, e avisar sobre a nova aba evita surpresa para quem usa leitor de tela.",
  "id": "html-007",
  "level": "intermediario",
  "options": [
   "<a href=\"https://exemplo.com\" target=\"_blank\">Site parceiro</a>",
   "<a href=\"https://exemplo.com\" target=\"new\">Site parceiro</a>",
   "<a href=\"https://exemplo.com\" target=\"_blank\" rel=\"noopener\">Site parceiro (abre em nova aba)</a>",
   "<a href=\"https://exemplo.com\" onclick=\"window.open(this.href)\">Site parceiro</a>"
  ],
  "prompt": "Um link abre um site externo em nova aba. Qual marcação é a mais segura e acessível?",
  "review": "Links: target, rel e segurança",
  "tech": "html",
  "topic": "Links externos"
 },
 {
  "code": "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">",
  "correct": 3,
  "explanation": "Sem viewport, navegadores móveis usam uma largura de layout virtual (cerca de 980px) e escalam a página; width=device-width faz o layout usar a largura real.",
  "id": "html-008",
  "level": "intermediario",
  "options": [
   "Porque o navegador mobile desativa o CSS sem essa meta",
   "Porque a meta viewport aumenta a resolução física da tela do aparelho",
   "Porque sem ela as media queries de largura são ignoradas pelo CSS",
   "Porque o navegador assume uma largura de layout larga, típica de desktop, e reduz a página para caber"
  ],
  "prompt": "Sem a meta viewport, um site responsivo aparece \"afastado\" (zoom out) no celular. Por quê?",
  "review": "Estrutura do documento: meta viewport e responsividade",
  "tech": "html",
  "topic": "Meta viewport"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "A ausência do doctype ativa o quirks mode, com regras de caixa e layout legadas que variam entre navegadores.",
  "id": "html-009",
  "level": "intermediario",
  "options": [
   "O navegador entra em modo quirks, emulando comportamentos antigos e inconsistentes de layout",
   "A página não é renderizada e o navegador exibe um erro de sintaxe",
   "O navegador trata o documento como XML e exige tags fechadas",
   "Nada muda, pois o doctype é apenas um comentário para desenvolvedores"
  ],
  "prompt": "O que acontece se uma página HTML5 for servida sem o <!DOCTYPE html> no início?",
  "review": "Estrutura do documento: doctype e modos de renderização",
  "tech": "html",
  "topic": "Estrutura do documento"
 },
 {
  "code": null,
  "correct": 1,
  "explanation": "aria-hidden não afeta a exibição visual nem o foco por teclado, criando o risco de focar algo invisível para o leitor de tela; hidden oculta de fato.",
  "id": "html-010",
  "level": "intermediario",
  "options": [
   "São equivalentes: ambos escondem o elemento de todos os usuários",
   "hidden remove o elemento da exibição e da acessibilidade; aria-hidden só o esconde de tecnologias assistivas, e o botão continua focável",
   "aria-hidden remove o elemento do layout; hidden apenas o torna transparente",
   "hidden só funciona em elementos de formulário; aria-hidden funciona em qualquer elemento"
  ],
  "prompt": "Qual é a diferença prática entre hidden e aria-hidden=\"true\" em um elemento que contém um botão?",
  "review": "Atributos globais: hidden e aria-hidden",
  "tech": "html",
  "topic": "Atributos globais"
 },
 {
  "code": "<details>\n  <summary>Como funciona o certificado?</summary>\n  <p>Ele é emitido após a aprovação na prova final.</p>\n</details>",
  "correct": 2,
  "explanation": "O elemento nativo traz comportamento, foco por teclado e semântica de disclosure prontos, sem depender de script.",
  "id": "html-011",
  "level": "intermediario",
  "options": [
   "O <details> anima a abertura automaticamente com transição suave",
   "O conteúdo de <details> é indexado com prioridade pelos buscadores",
   "Funciona sem JavaScript, já é focável e anuncia estado expandido/recolhido para tecnologias assistivas",
   "O <summary> pode ser estilizado, enquanto botões comuns não podem"
  ],
  "prompt": "Para uma seção de perguntas frequentes que expande ao clicar, qual é a vantagem de <details> com <summary> sobre uma div com JavaScript?",
  "review": "Elementos interativos nativos: details e summary",
  "tech": "html",
  "topic": "Details e summary"
 },
 {
  "code": "<iframe src=\"https://maps.exemplo.com/embed\" ???></iframe>",
  "correct": 3,
  "explanation": "O atributo title do iframe fornece seu nome acessível, permitindo identificar o conteúdo incorporado antes de entrar nele.",
  "id": "html-012",
  "level": "intermediario",
  "options": [
   "alt=\"Mapa da loja\"",
   "aria-label no elemento pai do iframe",
   "name=\"Mapa da loja\"",
   "title=\"Mapa com a localização da loja\""
  ],
  "prompt": "Um mapa incorporado via iframe é anunciado pelo leitor de tela apenas como \"frame\". Qual atributo resolve isso?",
  "review": "Iframes: title, acessibilidade e incorporação",
  "tech": "html",
  "topic": "Iframes acessíveis"
 },
 {
  "code": "<img src=\"foto.jpg\" width=\"800\" height=\"450\" alt=\"Turma em aula\">",
  "correct": 0,
  "explanation": "Com as dimensões, o navegador reserva a caixa na proporção correta antes de a imagem chegar, reduzindo o deslocamento do conteúdo.",
  "id": "html-013",
  "level": "intermediario",
  "options": [
   "O navegador calcula a proporção e reserva o espaço antes do download, evitando saltos de layout (CLS)",
   "A imagem é baixada já redimensionada pelo servidor nesses tamanhos",
   "O atributo dispensa o uso de srcset em telas retina",
   "A imagem passa a carregar apenas quando entra na tela"
  ],
  "prompt": "Por que declarar width e height em um <img> melhora a experiência, mesmo com CSS responsivo?",
  "review": "Performance: dimensões de imagem e CLS",
  "tech": "html",
  "topic": "Performance de imagens"
 },
 {
  "code": null,
  "correct": 1,
  "explanation": "lang identifica o idioma para pronúncia correta do leitor de tela e dir=\"rtl\" define a direção de escrita do trecho.",
  "id": "html-014",
  "level": "intermediario",
  "options": [
   "<span dir=\"rtl\">Texto em árabe</span>, sem indicar o idioma",
   "<span lang=\"ar\" dir=\"rtl\">Texto em árabe</span>",
   "<span lang=\"pt-BR\" dir=\"ltr\">Texto em árabe</span>",
   "<bdo lang=\"ar\">Texto em árabe</bdo>, pois bdo define idioma e direção"
  ],
  "prompt": "Uma página em português cita um trecho em árabe. Qual marcação está correta para esse trecho?",
  "review": "Internacionalização: lang e dir",
  "tech": "html",
  "topic": "Internacionalização"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "No código-fonte HTML, o & de um atributo deve ser escrito como &amp;; o navegador interpreta a URL final com & separando os parâmetros.",
  "id": "html-015",
  "level": "intermediario",
  "options": [
   "<a href=\"busca?q=html&pagina=2\">Resultados</a>, pois & é sempre literal em atributos",
   "<a href=\"busca?q=html&amp;amp;pagina=2\">Resultados</a>",
   "<a href=\"busca?q=html&amp;pagina=2\">Resultados</a>",
   "<a href=\"busca?q=html%26pagina=2\">Resultados</a>, codificando o separador"
  ],
  "prompt": "Em um href com dois parâmetros, qual escrita é a correta no HTML?",
  "review": "Entidades HTML e caracteres especiais",
  "tech": "html",
  "topic": "Entidades e caracteres"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "Leitores de tela navegam pela hierarquia de títulos; o nível deve refletir a estrutura do conteúdo, e a aparência é responsabilidade do CSS.",
  "id": "html-016",
  "level": "intermediario",
  "options": [
   "Nenhum problema: títulos servem apenas para tamanho de fonte",
   "O problema é o h1; páginas devem começar em h2 para o buscador",
   "Basta adicionar role=\"heading\" aos h4 para corrigir a hierarquia",
   "A hierarquia quebrada confunde a navegação por títulos; deve-se usar h2/h3 na ordem e ajustar o tamanho via CSS"
  ],
  "prompt": "Uma página usa h1 no título, depois salta para h4 nos subtítulos só pelo tamanho da fonte. Qual é o problema e a correção?",
  "review": "Semântica: hierarquia de títulos h1-h6",
  "tech": "html",
  "topic": "Hierarquia de títulos"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "O GET anexa os campos à URL; dados sensíveis devem ir no corpo da requisição via POST, sempre sobre HTTPS.",
  "id": "html-017",
  "level": "intermediario",
  "options": [
   "No GET os dados vão na URL, ficando expostos em histórico, logs e barra de endereço",
   "Porque o GET não suporta campos do tipo password",
   "Porque o POST criptografa os dados automaticamente, sem precisar de HTTPS",
   "Porque formulários com GET não podem ter botão de envio"
  ],
  "prompt": "Um formulário de login envia senha. Por que ele deve usar method=\"post\" e não \"get\"?",
  "review": "Formulários: métodos GET e POST",
  "tech": "html",
  "topic": "Formulários e método"
 },
 {
  "code": "<video controls src=\"aula.mp4\">\n  ???\n</video>",
  "correct": 1,
  "explanation": "O elemento <track kind=\"captions\"> associa legendas sincronizadas em WebVTT ao vídeo, selecionáveis nos controles nativos.",
  "id": "html-018",
  "level": "intermediario",
  "options": [
   "<source kind=\"captions\" src=\"legenda.vtt\">",
   "<track kind=\"captions\" src=\"legenda.vtt\" srclang=\"pt\" label=\"Português\">",
   "<subtitle src=\"legenda.vtt\" lang=\"pt\">",
   "O atributo alt no elemento <video> com a transcrição completa"
  ],
  "prompt": "Para tornar um vídeo acessível a pessoas surdas, qual recurso nativo deve ser adicionado?",
  "review": "Mídia acessível: video, track e legendas",
  "tech": "html",
  "topic": "Vídeo e legendas"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "Landmarks repetidos devem ter nomes acessíveis distintos para serem diferenciáveis na navegação por marcos; role=\"navigation\" em <nav> é redundante.",
  "id": "html-019",
  "level": "avancado",
  "options": [
   "Adicionar role=\"navigation\" aos dois para reforçar o landmark",
   "Usar apenas um <nav> e transformar o outro em <div> sem rótulo",
   "Dar um nome acessível a cada um, por exemplo aria-label=\"Principal\" e aria-label=\"Rodapé\"",
   "Adicionar tabindex=\"0\" aos dois para que sejam alcançáveis por teclado"
  ],
  "prompt": "Quando há dois elementos <nav> na página (menu principal e rodapé), qual é a melhor prática?",
  "review": "ARIA: landmarks repetidos e nomes acessíveis",
  "tech": "html",
  "topic": "ARIA redundante"
 },
 {
  "code": "<dialog id=\"confirmacao\">...</dialog>\n<script>confirmacao.showModal()</script>",
  "correct": 3,
  "explanation": "showModal() coloca o diálogo na camada superior, torna o restante da página inerte, prende o foco e responde ao Esc nativamente.",
  "id": "html-020",
  "level": "avancado",
  "options": [
   "Animação de entrada e fechamento ao clicar fora, em qualquer navegador",
   "Envio do formulário interno ao pressionar Enter em qualquer campo",
   "Conversão do diálogo em janela separada do sistema operacional",
   "Foco preso dentro do diálogo, fechamento com Esc e conteúdo de fundo inerte"
  ],
  "prompt": "O que o método showModal() de um <dialog> oferece automaticamente, sem código extra?",
  "review": "Elementos interativos: dialog e showModal",
  "tech": "html",
  "topic": "Dialog nativo"
 },
 {
  "code": "<template id=\"card\">\n  <article><h3></h3><img src=\"foto.jpg\" alt=\"\"></article>\n</template>",
  "correct": 0,
  "explanation": "O <template> guarda um fragmento inerte, sem renderização nem carregamento de recursos, feito para ser clonado e preenchido por script.",
  "id": "html-021",
  "level": "avancado",
  "options": [
   "Ele é inerte até ser clonado via JavaScript (template.content.cloneNode) e inserido no DOM",
   "Ele só é exibido em navegadores antigos que não suportam componentes",
   "Basta remover o atributo id para que o conteúdo seja renderizado",
   "Ele é exibido apenas quando o CSS define template { display: block }"
  ],
  "prompt": "O conteúdo dentro de <template> não aparece na página nem carrega suas imagens. Por quê, e como usá-lo?",
  "review": "Template e clonagem de conteúdo",
  "tech": "html",
  "topic": "Template"
 },
 {
  "code": "<input name=\"cep\" pattern=\"[0-9]{5}-[0-9]{3}\" required>",
  "correct": 1,
  "explanation": "A mensagem de patternMismatch do navegador incorpora o title; sem instrução visível e title claro, o usuário não sabe o formato aceito.",
  "id": "html-022",
  "level": "avancado",
  "options": [
   "Nada: o navegador mostra a expressão regular traduzida automaticamente",
   "Instrução visível do formato e um title descritivo, pois a mensagem nativa usa o title como explicação",
   "Um placeholder é suficiente, pois ele permanece visível durante a digitação",
   "Apenas o atributo maxlength=\"9\" para impedir formatos errados"
  ],
  "prompt": "Um campo de CEP usa pattern=\"[0-9]{5}-[0-9]{3}\". O que o usuário precisa para entender o formato esperado quando erra?",
  "review": "Validação nativa: pattern, title e mensagens",
  "tech": "html",
  "topic": "Validação com pattern"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "type=\"number\" com min, max e step traz validação de faixa e controles nativos adequados a uma quantidade inteira limitada.",
  "id": "html-023",
  "level": "avancado",
  "options": [
   "<input type=\"text\" inputmode=\"numeric\">, pois type number é inacessível",
   "<input type=\"tel\" maxlength=\"2\"> para abrir o teclado numérico",
   "<input type=\"number\" min=\"1\" max=\"10\" step=\"1\" required>",
   "<input type=\"range\" min=\"1\" max=\"10\">, pois dispensa digitação"
  ],
  "prompt": "Para um campo de quantidade de ingressos (inteiro de 1 a 10), qual marcação oferece a melhor experiência e validação?",
  "review": "Formulários: tipos de input, min, max e step",
  "tech": "html",
  "topic": "Tipos de input"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "O caption é anunciado como título da tabela por leitores de tela, e o agrupamento semântico organiza cabeçalho e dados.",
  "id": "html-024",
  "level": "avancado",
  "options": [
   "<caption> é apenas decorativo e <thead> serve para fixar o cabeçalho na rolagem",
   "Ambos servem só para aplicar CSS sem classes",
   "<caption> substitui os <th> e dispensa o atributo scope",
   "<caption> dá o título acessível da tabela e thead/tbody agrupam cabeçalho e corpo, ajudando leitura e impressão"
  ],
  "prompt": "Qual é o papel de <caption> e de <thead>/<tbody> em uma tabela de dados longa?",
  "review": "Tabelas acessíveis: caption, thead e tbody",
  "tech": "html",
  "topic": "Estrutura de tabela"
 },
 {
  "code": "<img src=\"foto-800.jpg\"\n     srcset=\"foto-400.jpg 400w, foto-800.jpg 800w, foto-1600.jpg 1600w\"\n     sizes=\"(max-width: 600px) 100vw, 50vw\" alt=\"Equipe reunida\">",
  "correct": 0,
  "explanation": "sizes diz quanto espaço a imagem ocupará; combinado aos descritores w e à densidade da tela, o navegador escolhe a melhor candidata.",
  "id": "html-025",
  "level": "avancado",
  "options": [
   "Informar ao navegador a largura de exibição prevista, para ele escolher o arquivo adequado antes do layout",
   "Definir a largura máxima que a imagem pode ter no CSS",
   "Listar os tamanhos de tela em que a imagem deve ser escondida",
   "Forçar o download de todos os arquivos para telas de alta densidade"
  ],
  "prompt": "Em uma imagem com srcset usando descritores w, para que serve o atributo sizes?",
  "review": "Imagens responsivas: srcset com w e sizes",
  "tech": "html",
  "topic": "Srcset e sizes"
 },
 {
  "code": null,
  "correct": 1,
  "explanation": "O elemento principal da viewport deve ter prioridade alta e nunca lazy loading; preload indiscriminado desperdiça banda e atrasa o essencial.",
  "id": "html-026",
  "level": "avancado",
  "options": [
   "loading=\"lazy\" na imagem hero, para ela não competir com o texto",
   "fetchpriority=\"high\" nela (e preload apenas se ela estiver em CSS ou descoberta tardia), sem lazy",
   "Pré-carregar todas as imagens da página com rel=\"preload\"",
   "Colocar a imagem em um iframe para carregamento paralelo"
  ],
  "prompt": "A imagem principal (hero) é o maior elemento da primeira tela. Qual técnica ajuda seu carregamento sem prejudicar o resto?",
  "review": "Performance: preload, fetchpriority e LCP",
  "tech": "html",
  "topic": "Preload"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "Redes sociais leem as meta tags Open Graph (e equivalentes do Twitter/X) para montar título, descrição e imagem da prévia.",
  "id": "html-027",
  "level": "avancado",
  "options": [
   "<meta name=\"keywords\"> e <meta name=\"author\">",
   "O atributo title da tag <html> e o favicon",
   "Meta tags Open Graph, como og:title, og:description e og:image",
   "Apenas o <title> e o primeiro <h1> da página, sem alternativas"
  ],
  "prompt": "Ao compartilhar uma página, a prévia mostra título e imagem errados. Quais tags controlam essa prévia?",
  "review": "Meta tags: SEO, Open Graph e compartilhamento",
  "tech": "html",
  "topic": "SEO e compartilhamento"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "A codificação deve ser declarada nos primeiros bytes do documento; caso contrário o navegador pode decodificar acentos incorretamente e até reiniciar a análise.",
  "id": "html-028",
  "level": "avancado",
  "options": [
   "Porque o CSS só é aplicado depois da declaração de charset",
   "Porque buscadores ignoram páginas com charset tardio",
   "Porque o charset define o idioma principal da página",
   "Porque o navegador precisa saber a codificação cedo para interpretar os bytes; declaração tardia pode causar texto quebrado"
  ],
  "prompt": "Por que <meta charset=\"utf-8\"> deve ser um dos primeiros elementos do <head>?",
  "review": "Estrutura do documento: charset e codificação",
  "tech": "html",
  "topic": "Charset"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "As anotações hreflang recíprocas informam aos buscadores as variantes de idioma/região de cada URL.",
  "id": "html-029",
  "level": "avancado",
  "options": [
   "Com <link rel=\"alternate\" hreflang=\"en\" href=\"...\"> recíproco em cada versão",
   "Com o atributo lang diferente no <body> de cada página, apenas",
   "Com meta keywords listando os dois idiomas",
   "Com links comuns no rodapé apontando para a outra versão"
  ],
  "prompt": "Um site tem versões em português e inglês da mesma página. Como indicar essa relação aos buscadores?",
  "review": "Internacionalização e SEO: hreflang",
  "tech": "html",
  "topic": "Hreflang"
 },
 {
  "code": "<form>\n  <button id=\"limpar\">Limpar filtros</button>\n</form>",
  "correct": 1,
  "explanation": "O type padrão de <button> é submit; ações que não enviam o formulário devem declarar type=\"button\" explicitamente.",
  "id": "html-030",
  "level": "avancado",
  "options": [
   "Falta o atributo formaction no botão",
   "<button> sem type dentro de form assume type=\"submit\"; o correto é type=\"button\"",
   "Botões sempre enviam formulários, mesmo com type=\"button\"",
   "O problema é o id duplicado com o nome do formulário"
  ],
  "prompt": "Um botão \"Limpar filtros\" dentro de um formulário está enviando o formulário ao ser clicado. Qual é a causa provável?",
  "review": "Formulários: tipos de botão e envio",
  "tech": "html",
  "topic": "Botões em formulário"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "fieldset/legend associam programaticamente o título do grupo às opções, que o leitor de tela anuncia ao entrar no grupo.",
  "id": "html-031",
  "level": "avancado",
  "options": [
   "Uma <div> com um <p> em negrito acima dos radios",
   "Um <label> único envolvendo todos os radio buttons",
   "<fieldset> com <legend>Forma de pagamento</legend> envolvendo as opções, cada uma com seu label",
   "aria-label em cada radio repetindo \"Forma de pagamento\""
  ],
  "prompt": "Para um grupo de radio buttons \"Forma de pagamento\", qual estrutura é a acessível?",
  "review": "Formulários acessíveis: fieldset e legend",
  "tech": "html",
  "topic": "Fieldset e legend"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "A ordem de foco deve seguir a ordem lógica do DOM; tabindex positivo a fragmenta. Use 0 para tornar focável e -1 para foco programático.",
  "id": "html-032",
  "level": "avancado",
  "options": [
   "Porque tabindex positivo desativa o foco por teclado nos demais elementos",
   "Porque navegadores ignoram valores de tabindex maiores que 1",
   "Porque tabindex só pode ser usado em links e botões",
   "Porque valores positivos criam uma ordem de tabulação artificial, diferente da ordem visual e do DOM, confundindo a navegação"
  ],
  "prompt": "Por que tabindex=\"5\" em vários elementos é considerado má prática?",
  "review": "Acessibilidade: tabindex e ordem de foco",
  "tech": "html",
  "topic": "Ordem de foco"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "inert torna a subárvore não interativa: sem cliques, sem foco e fora da árvore de acessibilidade, ideal para fundos de modais e menus.",
  "id": "html-033",
  "level": "avancado",
  "options": [
   "Aplicar o atributo inert ao conteúdo de fundo enquanto o menu estiver aberto",
   "Adicionar aria-hidden=\"true\" ao fundo, o que também bloqueia o teclado",
   "Definir tabindex=\"-1\" apenas no primeiro elemento do fundo",
   "Usar visibility: hidden no fundo, mantendo-o focável"
  ],
  "prompt": "Com um menu lateral aberto sobre a página, como impedir foco e cliques no conteúdo de fundo de forma nativa?",
  "review": "Atributos globais: inert e foco",
  "tech": "html",
  "topic": "Atributo inert"
 },
 {
  "code": "<iframe src=\"https://video.exemplo.com/embed/1\" title=\"Vídeo da aula\"></iframe>",
  "correct": 1,
  "explanation": "O atributo allow define quais recursos poderosos o iframe pode usar; conceda apenas o mínimo necessário ao conteúdo incorporado.",
  "id": "html-034",
  "level": "avancado",
  "options": [
   "Adicionar sandbox sem valores, o que mantém todas as permissões",
   "Controlar o atributo allow (Permissions Policy), concedendo só o necessário, como allowfullscreen",
   "Usar loading=\"lazy\", que bloqueia permissões de mídia",
   "Definir referrerpolicy=\"no-referrer\", que revoga câmera e microfone"
  ],
  "prompt": "Um iframe de vídeo incorporado pede acesso a câmera e microfone sem necessidade. Como restringir isso?",
  "review": "Iframes: allow, sandbox e permissões",
  "tech": "html",
  "topic": "Iframe e permissões"
 },
 {
  "code": "<video controls poster=\"capa.jpg\">\n  <source src=\"aula.webm\" type=\"video/webm\">\n  <source src=\"aula.mp4\" type=\"video/mp4\">\n  Seu navegador não suporta vídeo HTML5.\n</video>",
  "correct": 2,
  "explanation": "O navegador percorre os sources em ordem e usa o primeiro tipo suportado; o conteúdo interno só aparece sem suporte ao elemento.",
  "id": "html-035",
  "level": "avancado",
  "options": [
   "Baixa todos os formatos e escolhe o de maior qualidade",
   "Reproduz os dois arquivos em sequência",
   "Usa o primeiro formato que suporta; o texto interno é fallback para navegadores sem suporte a vídeo",
   "Exige JavaScript para alternar entre os formatos"
  ],
  "prompt": "Qual é o comportamento do navegador diante de vários <source> dentro de <video>?",
  "review": "Mídia: video, source e fallback",
  "tech": "html",
  "topic": "Fontes de vídeo"
 },
 {
  "code": "<a href=\"#conteudo\" class=\"skip-link\">Pular para o conteúdo</a>\n<main id=\"conteudo\">...</main>",
  "correct": 3,
  "explanation": "O skip link é um atalho de acessibilidade: sem ele, quem navega por teclado precisa tabular por todo o menu em cada página.",
  "id": "html-036",
  "level": "avancado",
  "options": [
   "Melhorar o posicionamento da página nos buscadores",
   "Esconder o menu principal de usuários de mouse",
   "Acelerar o carregamento do conteúdo principal",
   "Permitir que usuários de teclado e leitor de tela ignorem a navegação repetida e vão direto ao conteúdo"
  ],
  "prompt": "Qual é a função de um link \"Pular para o conteúdo\" como primeiro elemento focável da página?",
  "review": "Acessibilidade: skip link e navegação por teclado",
  "tech": "html",
  "topic": "Link de salto"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "article marca conteúdo independente e reutilizável; aside marca conteúdo tangencialmente relacionado ao principal.",
  "id": "html-037",
  "level": "avancado",
  "options": [
   "<article> para o post, por ser conteúdo autossuficiente, e <aside> para os relacionados",
   "<section> para os dois, pois section é o elemento genérico de agrupamento",
   "<div> para os dois, pois article é só para notícias de jornal",
   "<aside> para o post e <article> para os relacionados, por serem links"
  ],
  "prompt": "Um card de post de blog, que faz sentido isolado em um feed, e uma caixa de \"posts relacionados\" ao lado. Quais elementos usar?",
  "review": "Semântica: article, section, aside e div",
  "tech": "html",
  "topic": "Article, section e aside"
 },
 {
  "code": "<form method=\"post\" action=\"/perfil\">\n  <input type=\"file\" name=\"foto\" accept=\"image/*\">\n</form>",
  "correct": 1,
  "explanation": "Sem multipart/form-data, o navegador envia apenas o nome do arquivo; esse enctype é obrigatório para upload.",
  "id": "html-038",
  "level": "avancado",
  "options": [
   "Falta o atributo multiple no input de arquivo",
   "Falta enctype=\"multipart/form-data\" no form para enviar o conteúdo binário",
   "O accept=\"image/*\" impede o envio de arquivos grandes",
   "Formulários com arquivo exigem method=\"get\""
  ],
  "prompt": "Um formulário com campo de foto de perfil não envia o arquivo, só o nome dele. Qual é a causa provável?",
  "review": "Formulários: upload, enctype e accept",
  "tech": "html",
  "topic": "Upload de arquivos"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "Regiões live polite anunciam mudanças quando o usuário está livre; role=\"alert\" é para urgências. A região deve existir antes de o conteúdo mudar.",
  "id": "html-039",
  "level": "profissional",
  "options": [
   "Mover o foco para a mensagem com tabindex=\"0\" a cada salvamento",
   "Usar role=\"alert\" para garantir anúncio imediato de qualquer confirmação",
   "Uma região com aria-live=\"polite\" (ou role=\"status\") presente no DOM antes da atualização",
   "Adicionar title à mensagem para que ela seja lida ao passar o mouse"
  ],
  "prompt": "Após salvar, uma mensagem \"Alterações salvas\" aparece sem recarregar a página. Como anunciá-la a leitores de tela sem interromper o usuário?",
  "review": "ARIA avançado: aria-live, status e alert",
  "tech": "html",
  "topic": "Regiões live"
 },
 {
  "code": "<button aria-label=\"Enviar formulário\" title=\"Clique para enviar\">Enviar</button>",
  "correct": 3,
  "explanation": "Na computação do nome acessível, aria-labelledby e aria-label vencem o conteúdo do elemento; title é último recurso. Idealmente, o nome deve conter o texto visível.",
  "id": "html-040",
  "level": "profissional",
  "options": [
   "\"Enviar\", pois o texto visível sempre vence",
   "\"Clique para enviar\", pois title tem prioridade máxima",
   "Os três textos concatenados",
   "\"Enviar formulário\", pois aria-label tem precedência sobre o conteúdo e o title"
  ],
  "prompt": "Um botão tem texto visível \"Enviar\", aria-label=\"Enviar formulário\" e title=\"Clique para enviar\". Qual é o nome acessível dele?",
  "review": "ARIA avançado: cálculo do nome acessível",
  "tech": "html",
  "topic": "Nome acessível"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "Ao fechar um modal, o foco deve voltar ao elemento acionador para o usuário continuar de onde estava; o dialog nativo faz isso automaticamente.",
  "id": "html-041",
  "level": "profissional",
  "options": [
   "O foco retorna ao elemento que abriu o diálogo",
   "O foco vai para o início da página, no primeiro link",
   "O foco permanece no botão de fechar, mesmo invisível",
   "O foco é removido e só volta com clique do mouse"
  ],
  "prompt": "Em um diálogo modal de exclusão feito com <dialog>, qual comportamento de foco é o esperado ao fechar?",
  "review": "Acessibilidade avançada: foco em diálogos modais",
  "tech": "html",
  "topic": "Diálogo de confirmação"
 },
 {
  "code": null,
  "correct": 1,
  "explanation": "A Popover API oferece abertura declarativa, fechamento leve (Esc/clique fora) e camada superior sem a modalidade do dialog.",
  "id": "html-042",
  "level": "profissional",
  "options": [
   "<dialog> aberto com show(), que fecha ao clicar fora automaticamente",
   "O atributo popover com popovertarget no botão, que abre, fecha com Esc e ao clicar fora",
   "<details> com role=\"menu\", que gerencia foco entre itens",
   "aria-haspopup em um <div>, que cria o comportamento de menu"
  ],
  "prompt": "Para um menu suspenso leve, sem bloquear a página, qual recurso nativo recente dispensa JavaScript de abertura e fechamento?",
  "review": "Elementos interativos: popover e popovertarget",
  "tech": "html",
  "topic": "Popover"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "preconnect aquece a conexão com origens que serão usadas em seguida; preload é para recursos específicos e prefetch para navegações futuras.",
  "id": "html-043",
  "level": "profissional",
  "options": [
   "rel=\"preload\" para a página inteira de cada origem",
   "rel=\"prefetch\" dos arquivos de fonte ainda não conhecidos",
   "rel=\"preconnect\" para cada origem crítica, antecipando DNS, TCP e TLS",
   "rel=\"canonical\" apontando para as origens externas"
  ],
  "prompt": "A página usa fontes de fonts.exemplo.com e imagens de cdn.exemplo.com. Qual dica acelera a primeira conexão com essas origens?",
  "review": "Performance: preconnect, preload e prefetch",
  "tech": "html",
  "topic": "Resource hints"
 },
 {
  "code": "<iframe src=\"/conteudo-do-usuario.html\" sandbox=\"allow-scripts allow-same-origin\"></iframe>",
  "correct": 3,
  "explanation": "Com scripts e mesma origem liberados, o conteúdo incorporado pode manipular o pai e se livrar do sandbox, anulando a proteção.",
  "id": "html-044",
  "level": "profissional",
  "options": [
   "Porque os dois valores se anulam e o iframe deixa de carregar",
   "Porque allow-same-origin desativa o HTTPS do iframe",
   "Porque scripts da mesma origem sempre têm acesso ao servidor",
   "Porque o script dentro do iframe pode acessar o documento pai e remover o próprio atributo sandbox"
  ],
  "prompt": "Por que sandbox=\"allow-scripts allow-same-origin\" em um iframe com conteúdo da mesma origem é perigoso?",
  "review": "Segurança: iframe sandbox e mesma origem",
  "tech": "html",
  "topic": "Sandbox de iframe"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "<bdi> isola o trecho bidirecional de conteúdo desconhecido, evitando que sua direção afete a ordem da frase ao redor.",
  "id": "html-045",
  "level": "profissional",
  "options": [
   "<bdi>, que isola a direção do conteúdo inserido do texto ao redor",
   "<bdo dir=\"ltr\">, forçando a leitura da esquerda para a direita",
   "<span dir=\"auto\"> sem lang, que traduz o nome automaticamente",
   "<wbr>, que marca onde a linha pode quebrar"
  ],
  "prompt": "Um nome de usuário em árabe é inserido no meio de uma frase em português e a pontuação \"pula\" de lugar. Qual elemento isola esse trecho?",
  "review": "Internacionalização avançada: bdi, bdo e direção de texto",
  "tech": "html",
  "topic": "Texto bidirecional"
 },
 {
  "code": "<input id=\"email\" type=\"email\">\n<p class=\"erro\">E-mail inválido</p>",
  "correct": 1,
  "explanation": "A relação campo-erro precisa ser programática: aria-describedby liga a mensagem e aria-invalid expõe o estado inválido a tecnologias assistivas.",
  "id": "html-046",
  "level": "profissional",
  "options": [
   "Apenas aumentar o contraste do texto vermelho",
   "Associar o erro ao campo com aria-describedby e marcar aria-invalid=\"true\" no input",
   "Adicionar role=\"alert\" permanente ao parágrafo de erro",
   "Trocar o type para text para o navegador não interferir"
  ],
  "prompt": "Um formulário com validação personalizada mostra o erro em texto vermelho abaixo do campo. O que falta para ser acessível?",
  "review": "Formulários acessíveis: aria-invalid e aria-describedby",
  "tech": "html",
  "topic": "Erros de formulário"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "O navegador usa o primeiro source cujo type suporta; por isso os formatos mais eficientes vêm antes e o JPEG fica no <img> de fallback.",
  "id": "html-047",
  "level": "profissional",
  "options": [
   "JPEG primeiro, pois é o formato mais compatível e deve ter prioridade",
   "Tanto faz: o navegador escolhe o menor arquivo entre os sources",
   "<source type=\"image/avif\">, depois WebP, e o <img> com JPEG como base",
   "Apenas <img> com os três formatos separados por vírgula no src"
  ],
  "prompt": "Para servir AVIF com fallback WebP e JPEG, qual é a ordem correta dentro de <picture>?",
  "review": "Performance de mídia: picture e formatos modernos",
  "tech": "html",
  "topic": "Formatos de imagem"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "A tag canonical consolida sinais de URLs duplicadas ou parametrizadas na versão preferida, sem bloquear o acesso às demais.",
  "id": "html-048",
  "level": "profissional",
  "options": [
   "Bloquear as variantes no robots.txt para forçar a principal",
   "Usar meta refresh redirecionando todas para /curso",
   "Adicionar noindex em todas as variantes da página",
   "Declarar <link rel=\"canonical\" href=\"https://exemplo.com/curso\"> nas variantes"
  ],
  "prompt": "A mesma página responde em /curso, /curso?utm_source=anuncio e /curso/. Como indicar a URL preferida aos buscadores?",
  "review": "SEO técnico: canonical e URLs duplicadas",
  "tech": "html",
  "topic": "Canonical e duplicação"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "A dupla id/headers permite associar explicitamente cada célula a múltiplos cabeçalhos em tabelas complexas.",
  "id": "html-049",
  "level": "profissional",
  "options": [
   "Dar id a cada <th> e listar esses ids no atributo headers de cada célula",
   "Repetir o texto dos cabeçalhos dentro de cada célula",
   "Usar aria-label em cada célula com o nome da coluna",
   "Transformar a tabela em lista com role=\"table\""
  ],
  "prompt": "Em uma tabela com cabeçalhos em dois níveis (grupo e subgrupo), quando scope não basta, qual técnica associa células a vários cabeçalhos?",
  "review": "Tabelas acessíveis avançadas: id e headers",
  "tech": "html",
  "topic": "Tabelas complexas"
 },
 {
  "code": "<base href=\"https://exemplo.com/app/\">\n<a href=\"#precos\">Ver preços</a>",
  "correct": 1,
  "explanation": "<base> muda a resolução de todas as URLs relativas, inclusive fragmentos, o que pode quebrar âncoras e links de salto.",
  "id": "html-050",
  "level": "profissional",
  "options": [
   "Âncoras passam a abrir em nova aba automaticamente",
   "O link #precos é resolvido contra a base, podendo navegar para outra URL em vez de rolar na página atual",
   "Âncoras internas deixam de funcionar em qualquer navegador",
   "O base afeta apenas imagens e scripts, nunca links"
  ],
  "prompt": "Uma página declara <base href=\"https://exemplo.com/app/\">. Qual efeito colateral isso tem nos links de âncora internos?",
  "review": "Estrutura do documento: base e URLs relativas",
  "tech": "html",
  "topic": "Base e URLs relativas"
 },
 {
  "id": "css-001",
  "tech": "css",
  "level": "intermediario",
  "topic": "Box model e box-sizing",
  "prompt": "Considerando o código abaixo, qual será a largura da área de conteúdo do elemento?",
  "code": ".card {\n  width: 300px;\n  padding: 20px;\n  border: 5px solid #333;\n  box-sizing: border-box;\n}",
  "options": [
   "300px, pois width sempre define apenas o conteúdo",
   "260px, pois só o padding é descontado",
   "250px, pois padding e bordas dos dois lados são descontados dos 300px",
   "240px, pois também é descontada uma margem padrão"
  ],
  "correct": 2,
  "explanation": "Com border-box, os 300px incluem conteúdo, padding e borda: 300 − 40 de padding − 10 de bordas = 250px de conteúdo.",
  "review": "Box model e box-sizing"
 },
 {
  "id": "css-002",
  "tech": "css",
  "level": "intermediario",
  "topic": "Colapso de margens",
  "prompt": "Dois parágrafos irmãos estão em fluxo normal, sem bordas nem padding entre eles. O primeiro tem margin-bottom: 30px e o segundo, margin-top: 20px. Qual será o espaço vertical entre eles?",
  "code": "p:first-child { margin-bottom: 30px; }\np:last-child { margin-top: 20px; }",
  "options": [
   "30px, pois as margens verticais adjacentes colapsam e prevalece a maior",
   "50px, pois as margens sempre se somam",
   "20px, pois a última margem declarada vence",
   "10px, pois o navegador usa a diferença entre elas"
  ],
  "correct": 0,
  "explanation": "Margens verticais adjacentes de elementos em fluxo normal colapsam, resultando no maior valor, 30px, e não na soma.",
  "review": "Margens e colapso de margens"
 },
 {
  "id": "css-003",
  "tech": "css",
  "level": "avancado",
  "topic": "Flexbox: flex-grow e flex-basis",
  "prompt": "Em um contêiner flex de 600px de largura, sem gap, há dois itens: um com flex: 1 1 0 e outro com flex: 2 1 0. Ignorando bordas e padding, quais serão as larguras finais?",
  "code": ".a { flex: 1 1 0; }\n.b { flex: 2 1 0; }",
  "options": [
   "300px e 300px, pois flex-grow apenas habilita o crescimento",
   "200px e 200px, deixando 200px livres",
   "400px e 200px, pois o primeiro item tem prioridade",
   "200px e 400px, pois o espaço é dividido na proporção 1 para 2"
  ],
  "correct": 3,
  "explanation": "Com flex-basis 0, todo o espaço é distribuído proporcionalmente ao flex-grow: um terço para o primeiro item e dois terços para o segundo.",
  "review": "Flexbox: flex-grow, flex-shrink e flex-basis"
 },
 {
  "id": "css-004",
  "tech": "css",
  "level": "intermediario",
  "topic": "Grid: minmax e trilhas",
  "prompt": "Um grid tem largura de 500px e a declaração abaixo, sem gap. Quantas colunas serão criadas e qual a largura aproximada de cada uma?",
  "code": ".galeria {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));\n}",
  "options": [
   "Três colunas de aproximadamente 166px",
   "Duas colunas de 250px cada",
   "Duas colunas de 200px, com 100px vazios à direita",
   "Uma coluna de 500px, pois 1fr ocupa tudo"
  ],
  "correct": 1,
  "explanation": "Cabem duas trilhas de no mínimo 200px em 500px; o 1fr faz cada uma crescer até 250px, preenchendo o contêiner.",
  "review": "Grid responsivo com repeat, auto-fit e minmax"
 },
 {
  "id": "css-005",
  "tech": "css",
  "level": "avancado",
  "topic": "Especificidade",
  "prompt": "Um elemento é <p id=\"aviso\" class=\"texto destaque\">. Qual cor será aplicada, considerando apenas as regras abaixo?",
  "code": "#aviso { color: red; }\n.texto.destaque { color: blue; }\np.texto { color: green; }",
  "options": [
   "Azul, pois duas classes somam mais que um id",
   "Vermelho, pois um seletor de id tem especificidade maior que classes e elementos",
   "Verde, pois a regra mais específica em elementos vence",
   "A última regra na ordem do arquivo, verde"
  ],
  "correct": 1,
  "explanation": "Na especificidade, um id (1,0,0) supera qualquer combinação de classes (0,2,0) e de classe com elemento (0,1,1).",
  "review": "Cascata e especificidade de seletores"
 },
 {
  "id": "css-006",
  "tech": "css",
  "level": "profissional",
  "topic": "Stacking context e z-index",
  "prompt": "Um filho tem z-index: 9999, mas continua atrás de um elemento vizinho do pai que tem z-index: 1. O pai do primeiro elemento possui transform: translateX(0). Qual é a explicação correta?",
  "code": ".pai { transform: translateX(0); }\n.filho { position: relative; z-index: 9999; }\n.vizinho { position: relative; z-index: 1; }",
  "options": [
   "z-index só funciona com position: absolute",
   "O valor 9999 ultrapassa o limite permitido pelo navegador",
   "O transform é ignorado quando o valor é zero, causando o erro",
   "O transform cria um stacking context no pai, então o z-index do filho só compete dentro dele"
  ],
  "correct": 3,
  "explanation": "Um transform diferente de none cria um novo stacking context; o filho fica confinado à ordem de empilhamento do pai em relação aos vizinhos.",
  "review": "Posicionamento, stacking context e z-index"
 },
 {
  "id": "css-007",
  "tech": "css",
  "level": "intermediario",
  "topic": "Position sticky",
  "prompt": "Um cabeçalho com position: sticky; top: 0 não fixa ao rolar a página. Qual causa é a mais provável entre as opções?",
  "code": ".cabecalho { position: sticky; top: 0; }",
  "options": [
   "Um ancestral tem overflow: hidden, criando uma caixa de rolagem que impede o efeito esperado",
   "Sticky exige também z-index para funcionar",
   "Sticky só funciona em elementos com display: flex",
   "É obrigatório declarar left: 0 junto com top: 0"
  ],
  "correct": 0,
  "explanation": "Ancestrais com overflow diferente de visible criam uma caixa de rolagem própria, e o elemento sticky passa a se prender a ela, não à janela.",
  "review": "Posicionamento: sticky e seus pré-requisitos"
 },
 {
  "id": "css-008",
  "tech": "css",
  "level": "avancado",
  "topic": "Unidades relativas em e rem",
  "prompt": "A fonte raiz tem 16px. Um contêiner tem font-size: 20px e dentro dele um botão com font-size: 0.8em e padding: 1em. Qual será o padding do botão?",
  "code": ".caixa { font-size: 20px; }\n.botao { font-size: 0.8em; padding: 1em; }",
  "options": [
   "20px, pois em sempre referencia o pai",
   "32px, pois o padding soma os dois lados horizontais",
   "16px, pois 1em no padding equivale ao font-size do próprio elemento, que é 0.8 × 20px",
   "12,8px, pois o em é aplicado duas vezes em cascata"
  ],
  "correct": 2,
  "explanation": "Em propriedades que não são font-size, 1em equivale ao font-size computado do próprio elemento: 0.8 × 20px = 16px.",
  "review": "Unidades relativas: em, rem e porcentagem"
 },
 {
  "id": "css-009",
  "tech": "css",
  "level": "avancado",
  "topic": "Função clamp",
  "prompt": "Com fonte raiz de 16px e a declaração abaixo, qual será o font-size quando 4vw corresponder a 24px?",
  "code": "h1 { font-size: clamp(1.5rem, 4vw, 3rem); }",
  "options": [
   "16px, o valor mínimo convertido",
   "48px, pois clamp sempre escolhe o maior valor",
   "32px, a média entre mínimo e máximo",
   "24px, pois o valor preferido está entre o mínimo de 24px e o máximo de 48px"
  ],
  "correct": 3,
  "explanation": "clamp(mínimo, preferido, máximo) usa o valor preferido quando ele está dentro do intervalo; 4vw = 24px, igual ao mínimo de 1.5rem.",
  "review": "Funções clamp, min e max em tipografia fluida"
 },
 {
  "id": "css-010",
  "tech": "css",
  "level": "intermediario",
  "topic": "Variáveis CSS e fallback",
  "prompt": "A variável --cor-destaque não foi definida em nenhum ancestral. Qual cor o título receberá?",
  "code": "h2 { color: var(--cor-destaque, #0057b8); }",
  "options": [
   "Preto, pois variável indefinida invalida a declaração",
   "#0057b8, pois o segundo argumento de var() é o valor de reserva",
   "Transparente, pois a variável vazia gera valor nulo",
   "A cor herdada do body, ignorando o fallback"
  ],
  "correct": 1,
  "explanation": "Quando a custom property não está definida, var() usa o valor de fallback informado após a vírgula.",
  "review": "Variáveis CSS (custom properties) e fallback"
 },
 {
  "id": "css-011",
  "tech": "css",
  "level": "avancado",
  "topic": "Seletor :is e especificidade",
  "prompt": "Qual é a especificidade do seletor abaixo, segundo a especificação atual?",
  "code": ":is(#menu, .nav) a { color: navy; }",
  "options": [
   "A do seletor mais fraco da lista, ou seja, uma classe e um elemento",
   "Zero, pois :is() não conta para especificidade",
   "A do argumento mais específico da lista, ou seja, um id e um elemento",
   "A soma de todos os argumentos da lista"
  ],
  "correct": 2,
  "explanation": ":is() adota a especificidade do seu argumento mais específico, mesmo que o elemento tenha casado com outro argumento da lista.",
  "review": "Seletores avançados: :is(), :where() e :not()"
 },
 {
  "id": "css-012",
  "tech": "css",
  "level": "intermediario",
  "topic": "Pseudo-classe nth-child",
  "prompt": "Em uma lista com itens alternando entre <li> e <div> como filhos do mesmo pai, o que seleciona li:nth-child(2)?",
  "code": "<ul>\n  <div>...</div>\n  <li>Item A</li>\n  <li>Item B</li>\n</ul>",
  "options": [
   "O Item A, pois ele é o segundo filho e também é um li",
   "O Item B, pois é o segundo li da lista",
   "Nenhum elemento, pois nth-child só conta elementos do mesmo tipo",
   "Os dois itens, pois a contagem recomeça a cada li"
  ],
  "correct": 0,
  "explanation": ":nth-child conta a posição entre todos os irmãos; o Item A é o segundo filho. Para contar só entre li, usa-se :nth-of-type.",
  "review": "Pseudo-classes estruturais: nth-child e nth-of-type"
 },
 {
  "id": "css-013",
  "tech": "css",
  "level": "profissional",
  "topic": "Seletor :has",
  "prompt": "Qual efeito a regra abaixo produz em um formulário?",
  "code": ".campo:has(> input:invalid) {\n  border-color: red;\n}",
  "options": [
   "Destaca o contêiner .campo quando ele contém um input filho direto em estado inválido",
   "Destaca o input inválido que vem depois de .campo",
   "Impede o envio do formulário enquanto houver erro",
   "Aplica a borda apenas quando o input recebe foco"
  ],
  "correct": 0,
  "explanation": ":has() seleciona o elemento com base em seus descendentes; aqui, o .campo que possui um input filho direto inválido.",
  "review": "Seletor relacional :has() e validação de formulários"
 },
 {
  "id": "css-014",
  "tech": "css",
  "level": "avancado",
  "topic": "Pseudo-elementos",
  "prompt": "Um ícone decorativo é inserido com ::before e content: \"★\". Qual afirmação sobre esse conteúdo está correta?",
  "code": ".item::before { content: \"★\"; }",
  "options": [
   "Ele entra no DOM como um elemento filho selecionável por JavaScript",
   "Ele é sempre lido por leitores de tela como texto comum",
   "Ele não existe no DOM e não deve carregar informação essencial, pois o suporte de tecnologias assistivas é inconsistente",
   "Ele só aparece se o elemento tiver position: relative"
  ],
  "correct": 2,
  "explanation": "Conteúdo gerado por pseudo-elementos não faz parte do DOM; informação essencial deve estar no HTML para ser acessível de forma confiável.",
  "review": "Pseudo-elementos ::before e ::after e acessibilidade"
 },
 {
  "id": "css-015",
  "tech": "css",
  "level": "intermediario",
  "topic": "Transições e performance",
  "prompt": "Para animar um card ao passar o mouse com o menor custo de renderização, qual abordagem é a mais indicada?",
  "code": null,
  "options": [
   "Animar width e height, pois são as propriedades mais leves",
   "Animar transform e opacity, que podem ser compostas sem recalcular o layout",
   "Animar margin e padding para empurrar os vizinhos suavemente",
   "Animar top e left com position: absolute em todos os casos"
  ],
  "correct": 1,
  "explanation": "Transform e opacity normalmente evitam as etapas de layout e pintura, sendo processadas na composição, o que tende a ser mais fluido.",
  "review": "Transições, transform e performance de renderização"
 },
 {
  "id": "css-016",
  "tech": "css",
  "level": "avancado",
  "topic": "Animação e animation-fill-mode",
  "prompt": "Uma animação tem delay de 1s e o elemento só deve assumir o estado inicial do keyframe durante esse atraso. Qual valor resolve isso?",
  "code": ".banner {\n  animation: surgir 0.6s ease 1s;\n}",
  "options": [
   "animation-fill-mode: forwards",
   "animation-direction: reverse",
   "animation-iteration-count: 1",
   "animation-fill-mode: backwards"
  ],
  "correct": 3,
  "explanation": "O valor backwards aplica o primeiro keyframe durante o período de delay, antes de a animação começar.",
  "review": "Animações CSS: keyframes, delay e fill-mode"
 },
 {
  "id": "css-017",
  "tech": "css",
  "level": "profissional",
  "topic": "Container queries",
  "prompt": "Um componente de card é usado tanto em uma barra lateral estreita quanto na área principal larga, na mesma tela. Qual técnica adapta o card ao espaço que ele ocupa, e não ao tamanho da janela?",
  "code": null,
  "options": [
   "Media queries com max-width em px",
   "JavaScript medindo a janela a cada redimensionamento",
   "Unidades vw em todos os tamanhos do card",
   "Container queries, com container-type no ancestral e @container nas regras do card"
  ],
  "correct": 3,
  "explanation": "Container queries respondem ao tamanho do contêiner ancestral, permitindo que o mesmo componente se adapte em contextos diferentes da mesma página.",
  "review": "Container queries e design de componentes responsivos"
 },
 {
  "id": "css-018",
  "tech": "css",
  "level": "intermediario",
  "topic": "Media queries mobile-first",
  "prompt": "Em uma folha mobile-first, a regra base define uma coluna e depois vem @media (min-width: 768px) com duas colunas. Em uma tela de 1024px, o que acontece?",
  "code": ".grade { grid-template-columns: 1fr; }\n@media (min-width: 768px) {\n  .grade { grid-template-columns: 1fr 1fr; }\n}",
  "options": [
   "As duas colunas são aplicadas, pois 1024px satisfaz min-width: 768px e a regra vem depois na cascata",
   "Uma coluna, pois min-width só vale até 768px",
   "Nenhuma regra, pois media queries exigem max-width",
   "As duas regras se somam, gerando três colunas"
  ],
  "correct": 0,
  "explanation": "min-width: 768px vale para telas de 768px ou mais; com especificidade igual, a regra posterior vence.",
  "review": "Responsividade e media queries mobile-first"
 },
 {
  "id": "css-019",
  "tech": "css",
  "level": "avancado",
  "topic": "Imagens responsivas e object-fit",
  "prompt": "Uma imagem deve preencher um quadro de 400×300px sem distorcer, cortando o excesso. Qual combinação produz esse resultado?",
  "code": null,
  "options": [
   "width: 100%; height: auto; object-fit: fill",
   "object-fit: contain, que preenche cortando as bordas",
   "background-size: cover aplicado diretamente na tag img",
   "width: 100%; height: 100%; object-fit: cover"
  ],
  "correct": 3,
  "explanation": "object-fit: cover escala a imagem mantendo a proporção até cobrir todo o quadro, cortando o que sobra, sem distorção.",
  "review": "Imagens responsivas, aspect-ratio e object-fit"
 },
 {
  "id": "css-020",
  "tech": "css",
  "level": "intermediario",
  "topic": "Overflow e reticências",
  "prompt": "O texto de um título longo não está sendo cortado com reticências. Qual conjunto de declarações é necessário para o efeito em uma única linha?",
  "code": ".titulo {\n  text-overflow: ellipsis;\n}",
  "options": [
   "Apenas text-overflow: ellipsis é suficiente",
   "overflow: hidden, white-space: nowrap e text-overflow: ellipsis, com largura limitada",
   "word-break: break-all e text-overflow: ellipsis",
   "overflow: scroll e white-space: normal"
  ],
  "correct": 1,
  "explanation": "As reticências exigem conteúdo transbordando oculto e sem quebra de linha: overflow hidden, white-space nowrap e text-overflow ellipsis.",
  "review": "Overflow, quebra de texto e reticências"
 },
 {
  "id": "css-021",
  "tech": "css",
  "level": "avancado",
  "topic": "Flexbox: alinhamento cruzado",
  "prompt": "Em um contêiner flex em linha com altura definida, um item filho está esticando verticalmente, mas deveria ter apenas a altura do conteúdo, alinhado ao topo. Qual ajuste resolve sem afetar os irmãos?",
  "code": ".linha { display: flex; height: 200px; }",
  "options": [
   "align-self: flex-start no próprio item",
   "justify-content: flex-start no contêiner",
   "align-items: stretch no item",
   "flex-grow: 0 no item"
  ],
  "correct": 0,
  "explanation": "O padrão align-items: stretch estica os itens; align-self: flex-start sobrescreve isso apenas para aquele item, no eixo cruzado.",
  "review": "Flexbox: align-items e align-self"
 },
 {
  "id": "css-022",
  "tech": "css",
  "level": "profissional",
  "topic": "Grid template areas",
  "prompt": "O que acontece com a declaração de áreas abaixo, em que a área \"menu\" forma um L?",
  "code": ".layout {\n  display: grid;\n  grid-template-areas:\n    \"menu topo\"\n    \"menu menu\";\n}",
  "options": [
   "O navegador aceita áreas em L normalmente",
   "Apenas a segunda linha é ignorada",
   "Toda a declaração grid-template-areas é inválida, pois cada área nomeada precisa formar um retângulo",
   "O menu ocupa só a primeira célula encontrada"
  ],
  "correct": 2,
  "explanation": "Áreas nomeadas devem ser retangulares; se uma área não forma um retângulo, a declaração inteira é descartada como inválida.",
  "review": "Grid: grid-template-areas e posicionamento por áreas"
 },
 {
  "id": "css-023",
  "tech": "css",
  "level": "avancado",
  "topic": "Grid auto-flow dense e acessibilidade",
  "prompt": "Qual é o risco de usar grid-auto-flow: dense para preencher buracos em uma galeria de links?",
  "code": ".galeria { display: grid; grid-auto-flow: dense; }",
  "options": [
   "Os itens perdem o foco por teclado",
   "O grid deixa de ser responsivo",
   "A ordem visual pode divergir da ordem do DOM, prejudicando quem navega por teclado ou leitor de tela",
   "Os itens passam a se sobrepor uns aos outros"
  ],
  "correct": 2,
  "explanation": "O modo dense reposiciona itens visualmente fora da ordem do documento, mas a navegação por teclado e leitores de tela seguem o DOM, gerando confusão.",
  "review": "Grid auto-flow, ordem visual e acessibilidade"
 },
 {
  "id": "css-024",
  "tech": "css",
  "level": "intermediario",
  "topic": "Tipografia e line-height",
  "prompt": "Por que declarar line-height: 1.5 (sem unidade) no body é preferível a line-height: 24px para textos com tamanhos variados?",
  "code": "body { line-height: 1.5; }",
  "options": [
   "Porque valores sem unidade são ignorados por navegadores antigos",
   "Porque 1.5 é convertido para rem automaticamente",
   "Porque px em line-height causa rolagem horizontal",
   "Porque o fator sem unidade é herdado e recalculado para cada tamanho de fonte, enquanto o valor em px é herdado já computado"
  ],
  "correct": 3,
  "explanation": "Um line-height sem unidade herda o fator multiplicador, adaptando-se a cada font-size; um valor fixo herdado pode ficar apertado em títulos grandes.",
  "review": "Tipografia: line-height e herança"
 },
 {
  "id": "css-025",
  "tech": "css",
  "level": "avancado",
  "topic": "Fontes web e font-display",
  "prompt": "Uma fonte web demora a carregar e o texto fica invisível por alguns instantes. Qual valor de font-display mostra uma fonte de reserva imediatamente e troca quando a fonte chega?",
  "code": "@font-face {\n  font-family: \"Marca\";\n  src: url(\"marca.woff2\") format(\"woff2\");\n}",
  "options": [
   "font-display: block",
   "font-display: optional",
   "font-display: swap",
   "font-display: fallback com período de bloqueio longo"
  ],
  "correct": 2,
  "explanation": "O valor swap usa a fonte de reserva quase de imediato e substitui pela fonte web assim que ela carrega, evitando texto invisível.",
  "review": "Fontes web, @font-face e font-display"
 },
 {
  "id": "css-026",
  "tech": "css",
  "level": "intermediario",
  "topic": "Cores e currentColor",
  "prompt": "Um ícone SVG inline dentro de um botão deve acompanhar automaticamente a cor do texto do botão, inclusive no hover. Qual valor usar no fill do ícone?",
  "code": ".botao { color: #0057b8; }\n.botao:hover { color: #003d80; }",
  "options": [
   "fill: inherit, que copia o fill do pai",
   "fill: currentColor, que usa o valor computado de color do elemento",
   "fill: var(--color), que lê a propriedade color",
   "fill: auto, que segue o tema do sistema"
  ],
  "correct": 1,
  "explanation": "currentColor resolve para o valor atual da propriedade color, então o ícone muda junto com o texto, inclusive no hover.",
  "review": "Cores, currentColor e ícones SVG"
 },
 {
  "id": "css-027",
  "tech": "css",
  "level": "profissional",
  "topic": "Função color-mix",
  "prompt": "Qual é o resultado da declaração abaixo, assumindo suporte do navegador?",
  "code": ".botao {\n  background: color-mix(in srgb, #0057b8 70%, white);\n}",
  "options": [
   "Uma cor derivada da mistura de 70% do azul com 30% de branco no espaço sRGB",
   "Um gradiente do azul para o branco",
   "O azul com 70% de opacidade sobre fundo branco",
   "Erro de sintaxe, pois cores não podem ser misturadas em CSS"
  ],
  "correct": 0,
  "explanation": "color-mix() mistura duas cores em um espaço de cor definido; os percentuais somam 100%, gerando um tom mais claro do azul.",
  "review": "Cores modernas: color-mix e espaços de cor"
 },
 {
  "id": "css-028",
  "tech": "css",
  "level": "avancado",
  "topic": "Acessibilidade: foco visível",
  "prompt": "Um design pede para remover o contorno de foco dos botões ao clicar com o mouse, mas mantê-lo para quem navega por teclado. Qual abordagem atende a isso?",
  "code": null,
  "options": [
   "button:focus { outline: none; } para todos os casos",
   "Usar :focus-visible para estilizar o foco apenas quando o navegador julga necessário mostrá-lo, como na navegação por teclado",
   "Remover o foco com tabindex=\"-1\" em todos os botões",
   "Usar apenas :hover como indicador de foco"
  ],
  "correct": 1,
  "explanation": ":focus-visible aplica o estilo de foco nas situações em que ele é necessário, tipicamente teclado, sem exibir o contorno a cada clique do mouse.",
  "review": "Acessibilidade visual: foco, :focus-visible e contraste"
 },
 {
  "id": "css-029",
  "tech": "css",
  "level": "intermediario",
  "topic": "Prefers-reduced-motion",
  "prompt": "Como respeitar usuários que configuraram o sistema para reduzir animações, sem remover as animações para todos?",
  "code": null,
  "options": [
   "Usar @media (prefers-reduced-motion: reduce) para atenuar ou desativar animações e transições nesse contexto",
   "Remover todas as animações do site definitivamente",
   "Detectar o sistema operacional pelo user-agent",
   "Adicionar um botão que recarrega a página sem CSS"
  ],
  "correct": 0,
  "explanation": "A media query prefers-reduced-motion permite reduzir movimentos apenas para quem solicitou isso nas preferências do sistema.",
  "review": "Acessibilidade: prefers-reduced-motion e movimento seguro"
 },
 {
  "id": "css-030",
  "tech": "css",
  "level": "avancado",
  "topic": "Organização com BEM",
  "prompt": "Seguindo a convenção BEM, qual uso de classes está correto para um botão primário dentro de um card?",
  "code": null,
  "options": [
   "class=\"card__botao--primario\" sozinho, sem a classe do elemento",
   "class=\"botaoPrimarioCard\" em camelCase",
   "class=\"card botao primario\" com classes genéricas combinadas",
   "class=\"card__botao card__botao--primario\", com a classe base do elemento acompanhando o modificador"
  ],
  "correct": 3,
  "explanation": "No BEM, o modificador (--primario) complementa a classe base do elemento (card__botao), que carrega os estilos fundamentais.",
  "review": "Organização de CSS: BEM e nomenclatura de classes"
 },
 {
  "id": "css-031",
  "tech": "css",
  "level": "profissional",
  "topic": "Cascade layers",
  "prompt": "Duas regras têm a mesma especificidade, mas estão em camadas diferentes declaradas como @layer base, componentes;. Qual regra vence para um mesmo elemento?",
  "code": "@layer base, componentes;\n@layer base { .titulo { color: black; } }\n@layer componentes { .titulo { color: navy; } }",
  "options": [
   "A da camada componentes, pois camadas declaradas depois têm prioridade sobre as anteriores",
   "A da camada base, pois foi declarada primeiro na lista",
   "A que tiver o seletor mais longo",
   "Nenhuma; camadas empatadas geram erro e o valor herdado é usado"
  ],
  "correct": 0,
  "explanation": "Em cascade layers, a ordem de declaração das camadas define a prioridade: camadas posteriores vencem as anteriores, antes de comparar especificidade.",
  "review": "Cascata moderna: @layer e organização de estilos"
 },
 {
  "id": "css-032",
  "tech": "css",
  "level": "intermediario",
  "topic": "Herança de propriedades",
  "prompt": "Um contêiner define color: navy e border: 2px solid navy. O que os filhos herdam automaticamente?",
  "code": ".caixa { color: navy; border: 2px solid navy; }",
  "options": [
   "Cor e borda, pois tudo é herdado",
   "Apenas a cor; a borda não é uma propriedade herdada por padrão",
   "Apenas a borda, pois color precisa de inherit explícito",
   "Nada, pois herança só ocorre com variáveis"
  ],
  "correct": 1,
  "explanation": "Propriedades de texto como color são herdadas por padrão; propriedades de caixa como border, margin e padding não são.",
  "review": "Herança, valores iniciais e a palavra-chave inherit"
 },
 {
  "id": "css-033",
  "tech": "css",
  "level": "avancado",
  "topic": "Display contents",
  "prompt": "Um <ul> com display: contents faz os <li> virarem itens diretos de um grid. Qual cuidado essa técnica exige?",
  "code": "ul { display: contents; }",
  "options": [
   "Os itens perdem todos os estilos próprios",
   "Em alguns navegadores, o elemento com display: contents pode sair da árvore de acessibilidade, prejudicando a semântica da lista",
   "O grid passa a ignorar o gap",
   "É preciso declarar position: relative nos itens"
  ],
  "correct": 1,
  "explanation": "display: contents remove a caixa do elemento e historicamente também sua semântica na árvore de acessibilidade, o que pode afetar listas e outros elementos semânticos.",
  "review": "Display: contents, layout e acessibilidade"
 },
 {
  "id": "css-034",
  "tech": "css",
  "level": "avancado",
  "topic": "Containing block e transform",
  "prompt": "Um elemento com position: fixed dentro de um ancestral com transform passa a se comportar de forma inesperada. O que acontece?",
  "code": ".modal { transform: translate(-50%, -50%); }\n.fixo { position: fixed; top: 0; }",
  "options": [
   "O elemento fixed é removido do layout",
   "O transform do ancestral é desativado",
   "Nada muda; fixed sempre referencia a janela",
   "O ancestral com transform vira o bloco de contenção do fixed, que passa a se posicionar em relação a ele, e não à janela"
  ],
  "correct": 3,
  "explanation": "Um ancestral com transform (ou filter, will-change etc.) cria um bloco de contenção para descendentes fixed, alterando sua referência de posicionamento.",
  "review": "Posicionamento fixed e blocos de contenção"
 },
 {
  "id": "css-035",
  "tech": "css",
  "level": "profissional",
  "topic": "Flexbox: min-width auto e overflow",
  "prompt": "Em um layout flex, um bloco de texto com uma palavra muito longa estoura o contêiner em vez de encolher. Qual é a correção clássica?",
  "code": ".linha { display: flex; }\n.texto { flex: 1; }",
  "options": [
   "Adicionar flex-shrink: 0 ao texto",
   "Adicionar overflow: visible ao contêiner",
   "Adicionar min-width: 0 ao item flex, pois o padrão min-width: auto impede encolher abaixo do conteúdo",
   "Trocar display: flex por display: block no contêiner"
  ],
  "correct": 2,
  "explanation": "Itens flex têm min-width: auto, que os impede de ficar menores que o conteúdo; min-width: 0 permite o encolhimento e o corte ou quebra do texto.",
  "review": "Flexbox: overflow, min-width auto e texto longo"
 },
 {
  "id": "css-036",
  "tech": "css",
  "level": "intermediario",
  "topic": "Grid: 1fr e conteúdo mínimo",
  "prompt": "Uma coluna definida como 1fr está estourando o grid por causa de um conteúdo largo sem quebra. Por que isso acontece?",
  "code": ".grade { display: grid; grid-template-columns: 1fr 200px; }",
  "options": [
   "Porque 1fr equivale a minmax(auto, 1fr), e o mínimo automático é o tamanho mínimo do conteúdo",
   "Porque fr não pode ser combinado com px",
   "Porque o grid ignora a largura do contêiner",
   "Porque falta declarar grid-auto-rows"
  ],
  "correct": 0,
  "explanation": "1fr é atalho para minmax(auto, 1fr); o mínimo auto respeita o conteúdo, podendo estourar. Usar minmax(0, 1fr) permite encolher abaixo do conteúdo.",
  "review": "Grid: unidade fr, minmax e overflow de trilhas"
 },
 {
  "id": "css-037",
  "tech": "css",
  "level": "avancado",
  "topic": "Variáveis em media queries",
  "prompt": "O código abaixo não funciona como o autor esperava. Qual é o motivo?",
  "code": ":root { --bp: 768px; }\n@media (min-width: var(--bp)) {\n  .menu { display: flex; }\n}",
  "options": [
   "Variáveis não podem guardar valores em px",
   "min-width em media query exige unidade em",
   "Falta declarar a variável dentro da media query",
   "Custom properties não podem ser usadas nas condições de media queries; elas só valem em valores de propriedades"
  ],
  "correct": 3,
  "explanation": "var() não é resolvido em condições de @media; breakpoints precisam ser escritos literalmente ou gerados por pré-processadores.",
  "review": "Variáveis CSS: escopo e limitações"
 },
 {
  "id": "css-038",
  "tech": "css",
  "level": "profissional",
  "topic": "Função calc e sintaxe",
  "prompt": "Qual das declarações está sintaticamente correta e calcula a largura total menos 40px?",
  "code": null,
  "options": [
   "width: calc(100%-40px);",
   "width: calc(100% - 40px);",
   "width: calc(100 % - 40 px);",
   "width: calc(100% -40px);"
  ],
  "correct": 1,
  "explanation": "Em calc(), os operadores + e − exigem espaços ao redor para não serem interpretados como parte dos valores com sinal.",
  "review": "Funções calc e operações com unidades mistas"
 },
 {
  "id": "css-039",
  "tech": "css",
  "level": "intermediario",
  "topic": "Transições: transition all",
  "prompt": "Qual é o problema prático de declarar transition: all 0.3s em um componente complexo?",
  "code": ".card { transition: all 0.3s ease; }",
  "options": [
   "Propriedades inesperadas também animam, podendo causar efeitos indesejados e custo extra de renderização",
   "A transição deixa de funcionar em navegadores modernos",
   "O elemento perde a capacidade de receber hover",
   "Todas as animações da página ficam sincronizadas"
  ],
  "correct": 0,
  "explanation": "transition: all anima qualquer propriedade que mudar, incluindo as que não deveriam animar; listar as propriedades explicitamente é mais previsível e eficiente.",
  "review": "Transições: propriedades animáveis e boas práticas"
 },
 {
  "id": "css-040",
  "tech": "css",
  "level": "avancado",
  "topic": "Transform e porcentagem",
  "prompt": "Um elemento de 200px de largura recebe transform: translateX(50%). Quantos pixels ele se desloca?",
  "code": ".caixa { width: 200px; transform: translateX(50%); }",
  "options": [
   "50% da largura do pai",
   "50px fixos",
   "100px, pois a porcentagem em translate referencia o tamanho do próprio elemento",
   "Nada, pois translate não aceita porcentagem"
  ],
  "correct": 2,
  "explanation": "Em translate, porcentagens são calculadas sobre a caixa do próprio elemento: 50% de 200px são 100px.",
  "review": "Transform: translate, escala, rotação e transform-origin"
 },
 {
  "id": "css-041",
  "tech": "css",
  "level": "avancado",
  "topic": "Gradientes",
  "prompt": "Qual declaração cria uma faixa com metade azul e metade branca, com corte seco no meio, da esquerda para a direita?",
  "code": null,
  "options": [
   "background: linear-gradient(to right, blue, white);",
   "background: radial-gradient(blue 50%, white 50%);",
   "background: linear-gradient(to right, blue 50%, white 50%);",
   "background: conic-gradient(blue, white);"
  ],
  "correct": 2,
  "explanation": "Quando duas paradas de cor ocupam a mesma posição (50%), a transição é abrupta, formando um corte seco entre as cores.",
  "review": "Cores e gradientes: paradas e transições abruptas"
 },
 {
  "id": "css-042",
  "tech": "css",
  "level": "profissional",
  "topic": "Performance: content-visibility",
  "prompt": "Uma página longa tem muitas seções fora da tela. Qual recurso permite ao navegador adiar a renderização dessas seções até que se aproximem da área visível?",
  "code": null,
  "options": [
   "content-visibility: auto, combinado com contain-intrinsic-size para reservar espaço e evitar saltos de rolagem",
   "visibility: hidden nas seções distantes",
   "display: none até o usuário rolar, via JavaScript",
   "overflow: hidden no body"
  ],
  "correct": 0,
  "explanation": "content-visibility: auto pula a renderização do conteúdo fora da tela; contain-intrinsic-size reserva uma altura estimada para manter a barra de rolagem estável.",
  "review": "Performance de renderização: content-visibility e contenção"
 },
 {
  "id": "css-043",
  "tech": "css",
  "level": "intermediario",
  "topic": "Will-change",
  "prompt": "Por que aplicar will-change: transform em dezenas de elementos da página é uma má prática?",
  "code": "* { will-change: transform; }",
  "options": [
   "Porque will-change desativa as transições",
   "Porque cada elemento pode ganhar uma camada própria na GPU, consumindo memória e podendo piorar a performance",
   "Porque will-change só funciona em elementos fixed",
   "Porque o navegador ignora a página inteira se houver excesso"
  ],
  "correct": 1,
  "explanation": "will-change é uma dica para preparar camadas de composição; abusar dele consome memória e pode degradar o desempenho em vez de melhorar.",
  "review": "Performance de renderização: camadas e will-change"
 },
 {
  "id": "css-044",
  "tech": "css",
  "level": "avancado",
  "topic": "Cascata e !important",
  "prompt": "Um elemento tem style=\"color: green\" e a folha de estilos traz .aviso { color: red !important; }. Qual cor é aplicada?",
  "code": "<p class=\"aviso\" style=\"color: green\">Texto</p>",
  "options": [
   "Verde, pois estilo inline sempre vence",
   "A cor herdada, pois há conflito",
   "Preto, pois as duas declarações se anulam",
   "Vermelho, pois uma declaração de autor com !important supera o estilo inline normal"
  ],
  "correct": 3,
  "explanation": "Na cascata, declarações !important do autor têm prioridade sobre estilos inline sem !important.",
  "review": "Cascata, origem dos estilos e !important"
 },
 {
  "id": "css-045",
  "tech": "css",
  "level": "profissional",
  "topic": "Pseudo-classe focus-within",
  "prompt": "Um card de busca deve ganhar destaque visual sempre que qualquer campo dentro dele estiver focado. Qual seletor resolve isso só com CSS?",
  "code": null,
  "options": [
   ".busca:focus-within { box-shadow: 0 0 0 3px #0057b8; }",
   ".busca:focus { box-shadow: 0 0 0 3px #0057b8; }",
   ".busca:hover { box-shadow: 0 0 0 3px #0057b8; }",
   ".busca:active { box-shadow: 0 0 0 3px #0057b8; }"
  ],
  "correct": 0,
  "explanation": ":focus-within casa com um elemento quando ele ou qualquer descendente está focado, ideal para destacar o contêiner do campo ativo.",
  "review": "Pseudo-classes de interação: focus, focus-visible e focus-within"
 },
 {
  "id": "css-046",
  "tech": "css",
  "level": "avancado",
  "topic": "Âncoras e cabeçalho fixo",
  "prompt": "Ao clicar em um link âncora, a seção alvo fica escondida atrás do cabeçalho fixo de 80px. Qual é a correção mais simples e robusta?",
  "code": "header { position: fixed; height: 80px; }",
  "options": [
   "Adicionar margin-top: 80px em todas as seções",
   "Usar z-index negativo no cabeçalho",
   "Declarar scroll-margin-top: 80px (ou um pouco mais) nas seções alvo",
   "Trocar o cabeçalho para position: absolute"
  ],
  "correct": 2,
  "explanation": "scroll-margin-top define uma margem de rolagem para o alvo da âncora, compensando a altura do cabeçalho fixo sem alterar o layout.",
  "review": "Rolagem, âncoras e scroll-margin"
 },
 {
  "id": "css-047",
  "tech": "css",
  "level": "intermediario",
  "topic": "Tipografia: text-wrap balance",
  "prompt": "Um título de duas linhas fica com uma palavra sozinha na segunda linha. Qual declaração moderna ajuda a equilibrar as linhas do título?",
  "code": "h1 { max-width: 20ch; }",
  "options": [
   "white-space: nowrap no título",
   "text-wrap: balance no título",
   "word-spacing: 1em no título",
   "text-align: justify no título"
  ],
  "correct": 1,
  "explanation": "text-wrap: balance distribui o texto de forma mais equilibrada entre as linhas, pensado justamente para títulos curtos.",
  "review": "Tipografia moderna: text-wrap balance e pretty"
 },
 {
  "id": "css-048",
  "tech": "css",
  "level": "profissional",
  "topic": "Subgrid",
  "prompt": "Cards dentro de um grid externo têm título, texto e botão, e os botões devem alinhar entre cards vizinhos. Qual recurso permite que o conteúdo interno do card use as trilhas do grid pai?",
  "code": ".cards {\n  display: grid;\n  grid-template-columns: repeat(3, 1fr);\n  grid-template-rows: auto 1fr auto;\n}",
  "options": [
   "display: flex com flex-direction: column em cada card",
   "grid-auto-flow: column no contêiner",
   "position: absolute nos botões",
   "display: grid com grid-template-rows: subgrid no card, herdando as trilhas de linha do pai"
  ],
  "correct": 3,
  "explanation": "O subgrid faz o item participar das trilhas do grid pai, alinhando título, texto e botão entre os cards da mesma linha.",
  "review": "Grid avançado: subgrid e alinhamento entre cards"
 },
 {
  "id": "css-049",
  "tech": "css",
  "level": "profissional",
  "topic": "Propriedades lógicas e RTL",
  "prompt": "Um site será traduzido para um idioma da direita para a esquerda (RTL). Qual declaração posiciona o espaçamento no início do texto nos dois sentidos de leitura?",
  "code": null,
  "options": [
   "margin-left: 16px",
   "padding-right: 16px",
   "margin-inline-start: 16px",
   "text-indent: 16px"
  ],
  "correct": 2,
  "explanation": "Propriedades lógicas como margin-inline-start seguem a direção de escrita: à esquerda em LTR e à direita em RTL, sem precisar de regras separadas.",
  "review": "Propriedades lógicas e internacionalização (RTL)"
 },
 {
  "id": "css-050",
  "tech": "css",
  "level": "intermediario",
  "topic": "Aspect-ratio e reserva de espaço",
  "prompt": "Para evitar que o layout salte enquanto uma imagem carrega (CLS), qual combinação reserva o espaço na proporção correta?",
  "code": null,
  "options": [
   "Apenas max-width: 100% na imagem",
   "aspect-ratio: 16 / 9 com width: 100% e height: auto, ou os atributos width e height no HTML",
   "position: absolute na imagem dentro de um pai sem altura",
   "visibility: hidden até a imagem carregar"
  ],
  "correct": 1,
  "explanation": "Declarar a proporção com aspect-ratio (ou width/height no HTML) permite ao navegador reservar a altura antes do carregamento, evitando deslocamentos de layout.",
  "review": "Aspect-ratio, CLS e estabilidade de layout"
 },
 {
  "code": "console.log(\"5\" + 3);\nconsole.log(\"5\" - 3);",
  "correct": 2,
  "explanation": "Com o operador +, a string \"5\" faz o número 3 ser convertido para string, gerando \"53\". Com o operador -, não há concatenação, então a string é convertida para número e o resultado é 2.",
  "id": "js-001",
  "level": "intermediario",
  "options": [
   "8 e 2",
   "53 e 53",
   "53 e 2",
   "8 e 53"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Tipos de dados e coerção de tipos",
  "tech": "javascript",
  "topic": "Tipos e coerção"
 },
 {
  "code": "const precos = [10, 25, 40];\nconst comDesconto = precos.filter(p => p > 20).map(p => p * 0.9);\nconsole.log(comDesconto);",
  "correct": 0,
  "explanation": "O filter mantém apenas 25 e 40, e o map aplica 10% de desconto a cada um, resultando em [22.5, 36].",
  "id": "js-002",
  "level": "intermediario",
  "options": [
   "[22.5, 36]",
   "[9, 22.5, 36]",
   "[25, 40]",
   "[22, 36]"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Métodos de array: map, filter e encadeamento",
  "tech": "javascript",
  "topic": "Arrays: filter e map"
 },
 {
  "code": "const usuario = { nome: \"Ana\" };\nconst { nome, cidade = \"São Paulo\" } = usuario;\nconsole.log(nome, cidade);",
  "correct": 1,
  "explanation": "No destructuring, o valor padrão é usado quando a propriedade não existe (é undefined), então cidade recebe \"São Paulo\".",
  "id": "js-003",
  "level": "intermediario",
  "options": [
   "Ana undefined",
   "Ana São Paulo",
   "undefined São Paulo",
   "Um erro, pois cidade não existe no objeto"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Objetos e destructuring",
  "tech": "javascript",
  "topic": "Destructuring com valor padrão"
 },
 {
  "code": "const config = { tema: \"claro\", fonte: 16 };\nconst nova = { ...config, tema: \"escuro\" };\nconsole.log(nova);",
  "correct": 3,
  "explanation": "O spread copia as propriedades de config e, como tema aparece depois, o novo valor sobrescreve o copiado, mantendo fonte igual a 16.",
  "id": "js-004",
  "level": "intermediario",
  "options": [
   "{ tema: \"claro\", fonte: 16 }",
   "{ tema: \"escuro\" }",
   "Um erro, pois tema foi declarado duas vezes",
   "{ tema: \"escuro\", fonte: 16 }"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Objetos, spread e cópia de objetos",
  "tech": "javascript",
  "topic": "Spread em objetos"
 },
 {
  "code": "const texto = \"  JavaScript moderno  \";\nconsole.log(texto.trim().slice(0, 4));",
  "correct": 1,
  "explanation": "O trim remove os espaços das extremidades e o slice(0, 4) extrai os quatro primeiros caracteres, formando \"Java\".",
  "id": "js-005",
  "level": "intermediario",
  "options": [
   "JavaScript",
   "Java",
   "  Ja",
   "Scri"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Strings: trim, slice e outros métodos",
  "tech": "javascript",
  "topic": "Métodos de string"
 },
 {
  "code": "const itens = [\n  { preco: 10, qtd: 2 },\n  { preco: 5, qtd: 3 }\n];\nconst total = itens.reduce((soma, item) => soma + item.preco * item.qtd, 0);\nconsole.log(total);",
  "correct": 2,
  "explanation": "O reduce acumula preço vezes quantidade de cada item: 10 × 2 + 5 × 3 = 20 + 15 = 35.",
  "id": "js-006",
  "level": "intermediario",
  "options": [
   "15",
   "30",
   "35",
   "50"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Métodos de array: reduce",
  "tech": "javascript",
  "topic": "Arrays: reduce"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "O classList.toggle adiciona a classe se ela não existir e remove se já existir, que é exatamente o comportamento de abrir e fechar. Atribuir className apagaria as outras classes e não alternaria.",
  "id": "js-007",
  "level": "intermediario",
  "options": [
   "document.querySelector(\"#menu\").classList.toggle(\"aberto\");",
   "document.querySelector(\"#menu\").className = \"aberto\";",
   "document.querySelector(\"menu\").style.class = \"aberto\";",
   "document.getElementById(\"#menu\").classList.add(\"aberto\");"
  ],
  "prompt": "Um botão deve abrir e fechar um menu a cada clique, alternando a classe CSS \"aberto\" no elemento de id \"menu\". Qual código faz isso da forma mais adequada?",
  "review": "DOM: querySelector, classList e manipulação de classes",
  "tech": "javascript",
  "topic": "DOM: seleção e classes"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "O comportamento padrão do submit é enviar o formulário e recarregar a página; o preventDefault cancela esse comportamento para o JavaScript assumir o envio.",
  "id": "js-008",
  "level": "intermediario",
  "options": [
   "Trocar o evento submit pelo evento click no botão",
   "Adicionar type=\"button\" ao formulário",
   "Chamar event.stopPropagation() no início do ouvinte",
   "Chamar event.preventDefault() no início do ouvinte de submit"
  ],
  "prompt": "Um formulário tem um ouvinte do evento submit que valida os campos e envia os dados com fetch, mas a página recarrega a cada envio, interrompendo o processo. Qual é a correção?",
  "review": "Eventos: preventDefault e formulários via JavaScript",
  "tech": "javascript",
  "topic": "Eventos e formulários"
 },
 {
  "code": "localStorage.setItem(\"carrinho\", JSON.stringify([{ id: 1 }]));\nconst dados = JSON.parse(localStorage.getItem(\"carrinho\"));\nconsole.log(Array.isArray(dados), dados[0].id);",
  "correct": 2,
  "explanation": "O JSON.stringify converte o array em string para guardar, e o JSON.parse reconstrói o array original, então Array.isArray retorna true e dados[0].id é 1.",
  "id": "js-009",
  "level": "intermediario",
  "options": [
   "false e 1",
   "true e undefined",
   "true e 1",
   "Um erro, pois o localStorage só guarda strings"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo no navegador?",
  "review": "localStorage e JSON: stringify e parse",
  "tech": "javascript",
  "topic": "localStorage e JSON"
 },
 {
  "code": "const valores = [0, \"\", [], \"0\", null];\nconsole.log(valores.filter(Boolean).length);",
  "correct": 1,
  "explanation": "Apenas o array vazio [] e a string \"0\" são truthy; 0, a string vazia e null são falsy, então restam 2 valores.",
  "id": "js-010",
  "level": "intermediario",
  "options": [
   "1",
   "2",
   "3",
   "4"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Condicionais, valores truthy e falsy",
  "tech": "javascript",
  "topic": "Valores truthy e falsy"
 },
 {
  "code": "console.log(somar(2, 3));\nfunction somar(a, b) { return a + b; }\n\nconsole.log(multiplicar(2, 3));\nconst multiplicar = (a, b) => a * b;",
  "correct": 3,
  "explanation": "A declaração de função somar sofre hoisting completo e pode ser chamada antes. Já a const multiplicar está na zona morta temporal até sua linha ser executada, gerando ReferenceError.",
  "id": "js-011",
  "level": "intermediario",
  "options": [
   "Exibe 5 e depois 6",
   "Lança um erro já na primeira chamada",
   "Exibe undefined e depois 6",
   "Exibe 5 e depois lança um ReferenceError"
  ],
  "prompt": "O que acontece ao executar o código abaixo?",
  "review": "Escopo, hoisting e zona morta temporal (TDZ)",
  "tech": "javascript",
  "topic": "Hoisting e zona morta temporal"
 },
 {
  "code": "const contador = {\n  valor: 10,\n  iniciar() {\n    const mostrar = () => console.log(this.valor);\n    mostrar();\n  }\n};\ncontador.iniciar();",
  "correct": 0,
  "explanation": "A arrow function não cria um this próprio: ela usa o this do contexto onde foi criada, que é o método iniciar chamado a partir de contador, logo this.valor é 10.",
  "id": "js-012",
  "level": "intermediario",
  "options": [
   "10",
   "undefined",
   "NaN",
   "Um erro, pois arrow functions não têm this"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Funções, arrow functions e o this",
  "tech": "javascript",
  "topic": "Arrow functions e this"
 },
 {
  "code": "const produtos = [\n  { nome: \"Mouse\", preco: 80 },\n  { nome: \"Teclado\", preco: 150 },\n  { nome: \"Monitor\", preco: 900 }\n];\nconsole.log(produtos.find(p => p.preco > 100).nome);",
  "correct": 2,
  "explanation": "O find retorna o primeiro elemento que satisfaz a condição, que é o Teclado (150). Diferente do filter, ele retorna um único elemento, não um array.",
  "id": "js-013",
  "level": "intermediario",
  "options": [
   "Mouse",
   "Monitor",
   "Teclado",
   "undefined"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Métodos de array: find, filter e some",
  "tech": "javascript",
  "topic": "Arrays: find"
 },
 {
  "code": "console.log([10, 9, 80, 100].sort());",
  "correct": 1,
  "explanation": "Sem função de comparação, o sort converte os elementos para string e ordena alfabeticamente: \"10\", \"100\", \"80\", \"9\". Para números, é preciso passar (a, b) => a - b.",
  "id": "js-014",
  "level": "intermediario",
  "options": [
   "[9, 10, 80, 100]",
   "[10, 100, 80, 9]",
   "[100, 80, 10, 9]",
   "Um erro, pois sort só funciona com strings"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Arrays: sort e função de comparação",
  "tech": "javascript",
  "topic": "Ordenação de números"
 },
 {
  "code": "console.log(null == undefined, null === undefined, NaN === NaN);",
  "correct": 0,
  "explanation": "Com ==, null e undefined são considerados iguais, mas com === os tipos diferentes os tornam desiguais. E NaN é o único valor que não é igual nem a si mesmo; para testá-lo, usa-se Number.isNaN.",
  "id": "js-015",
  "level": "intermediario",
  "options": [
   "true, false, false",
   "true, true, true",
   "false, false, false",
   "true, false, true"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Tipos, igualdade == e === e NaN",
  "tech": "javascript",
  "topic": "Igualdade estrita e solta"
 },
 {
  "code": "const quantidade = 0;\nconsole.log(quantidade || 10, quantidade ?? 10);",
  "correct": 3,
  "explanation": "O operador || usa o valor da direita para qualquer valor falsy, inclusive 0. Já o ?? só usa o padrão quando o valor é null ou undefined, preservando o 0.",
  "id": "js-016",
  "level": "intermediario",
  "options": [
   "0 e 0",
   "10 e 10",
   "0 e 10",
   "10 e 0"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Operadores lógicos, || e coalescência nula (??)",
  "tech": "javascript",
  "topic": "Operadores || e ??"
 },
 {
  "code": "const preco = 19.9;\nconst formatado = preco.toFixed(2);\nconsole.log(formatado, typeof formatado);",
  "correct": 1,
  "explanation": "O toFixed formata o número com a quantidade de casas decimais pedida e retorna uma string, por isso o resultado é \"19.90\" do tipo string.",
  "id": "js-017",
  "level": "intermediario",
  "options": [
   "19.9 e number",
   "19.90 e string",
   "19.90 e number",
   "20 e number"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Números: toFixed, arredondamento e formatação",
  "tech": "javascript",
  "topic": "Números e toFixed"
 },
 {
  "code": "const botao = document.querySelector(\"#comprar\");\nconsole.log(botao.dataset.produtoId, typeof botao.dataset.produtoId);",
  "correct": 2,
  "explanation": "Atributos data-* são acessados pelo dataset convertendo o nome para camelCase (data-produto-id vira produtoId) e o valor é sempre uma string, mesmo quando parece um número.",
  "id": "js-018",
  "level": "intermediario",
  "options": [
   "42 e number",
   "undefined e undefined",
   "\"42\" e string",
   "Um erro, pois atributos com hífen não podem ser lidos"
  ],
  "prompt": "Considere o HTML <button id=\"comprar\" data-produto-id=\"42\">Comprar</button> e o código abaixo. O que será exibido no console?",
  "review": "DOM: atributos data-* e dataset",
  "tech": "javascript",
  "topic": "DOM: dataset"
 },
 {
  "code": "function criarContador() {\n  let total = 0;\n  return () => ++total;\n}\nconst a = criarContador();\nconst b = criarContador();\nconsole.log(a(), a(), b());",
  "correct": 0,
  "explanation": "Cada chamada de criarContador cria um total independente, preservado pela closure da função retornada. Assim, a conta 1 e 2, enquanto b começa do zero e retorna 1.",
  "id": "js-019",
  "level": "avancado",
  "options": [
   "1, 2, 1",
   "1, 2, 3",
   "1, 1, 1",
   "3, 3, 3"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Escopo e closures",
  "tech": "javascript",
  "topic": "Closures"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "Na delegação de eventos, o clique borbulha até o pai, que trata todos os itens com um só ouvinte, inclusive os adicionados depois. O closest encontra o <li> correspondente ao alvo do clique.",
  "id": "js-020",
  "level": "avancado",
  "options": [
   "Registrar um ouvinte de clique em cada <li> e repetir o registro a cada item novo",
   "Usar o atributo onclick em cada <li> gerado",
   "Registrar o ouvinte no document e verificar event.key",
   "Registrar um único ouvinte no elemento pai da lista e identificar o item com event.target.closest(\"li\")"
  ],
  "prompt": "Uma lista de produtos é montada dinamicamente e novos itens <li> são adicionados o tempo todo. Qual abordagem trata os cliques nos itens de forma mais eficiente e sem precisar registrar ouvintes nos itens novos?",
  "review": "Eventos: delegação, bubbling e closest",
  "tech": "javascript",
  "topic": "Delegação de eventos"
 },
 {
  "code": null,
  "correct": 1,
  "explanation": "Por padrão, o evento sobe (bubbling) do elemento clicado até os ancestrais. O stopPropagation no botão impede que o clique chegue ao cartão, sem bloquear o comportamento padrão do botão.",
  "id": "js-021",
  "level": "avancado",
  "options": [
   "O botão está capturando o clique do cartão; a correção é usar preventDefault no cartão",
   "O clique borbulha do botão até o cartão; a correção é chamar event.stopPropagation() no ouvinte do botão",
   "Os dois ouvintes têm o mesmo nome; a correção é renomear um deles",
   "O navegador dispara o clique duas vezes; a correção é remover o ouvinte do cartão após o primeiro clique"
  ],
  "prompt": "Um cartão <div> tem um ouvinte de clique que abre os detalhes, e dentro dele há um botão \"Excluir\" também com ouvinte de clique. Ao clicar no botão, os detalhes abrem junto com a exclusão. Qual é a causa e a correção?",
  "review": "Eventos: bubbling, captura e stopPropagation",
  "tech": "javascript",
  "topic": "Bubbling e stopPropagation"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "O fetch só rejeita a Promise em falhas de rede; respostas HTTP de erro, como 404 e 500, são consideradas sucesso. Por isso é preciso checar resposta.ok (ou o status) e tratar o erro.",
  "id": "js-022",
  "level": "avancado",
  "options": [
   "Envolver o fetch em um setTimeout para aguardar a resposta",
   "Trocar o try/catch por .then() e .catch() encadeados",
   "Verificar resposta.ok e lançar um erro manualmente quando ele for false",
   "Adicionar o cabeçalho Content-Type à requisição"
  ],
  "prompt": "Um código busca um produto com fetch dentro de um try/catch, mas quando a API responde 404, o catch não é executado e o código tenta usar os dados do erro como se fossem o produto. Qual é a correção?",
  "review": "fetch, async/await e tratamento de erros",
  "tech": "javascript",
  "topic": "fetch e erros HTTP"
 },
 {
  "code": "Promise.all([\n  Promise.resolve(1),\n  Promise.reject(new Error(\"falha\")),\n  Promise.resolve(3)\n])\n  .then(valores => console.log(\"sucesso\", valores))\n  .catch(erro => console.log(\"erro\", erro.message));",
  "correct": 0,
  "explanation": "O Promise.all rejeita assim que qualquer Promise da lista rejeita, entregando esse erro ao catch. Para receber o resultado de todas, mesmo com falhas, usa-se Promise.allSettled.",
  "id": "js-023",
  "level": "avancado",
  "options": [
   "Exibe \"erro falha\"",
   "Exibe \"sucesso [1, 3]\", ignorando a Promise rejeitada",
   "Exibe \"sucesso [1, undefined, 3]\"",
   "Não exibe nada, pois as Promises se cancelam"
  ],
  "prompt": "O que acontece ao executar o código abaixo?",
  "review": "Promises: Promise.all, race e allSettled",
  "tech": "javascript",
  "topic": "Promises: Promise.all"
 },
 {
  "code": "console.log(\"A\");\nsetTimeout(() => console.log(\"B\"), 0);\nPromise.resolve().then(() => console.log(\"C\"));\nconsole.log(\"D\");",
  "correct": 3,
  "explanation": "O código síncrono roda primeiro (A e D). Depois vêm as microtarefas das Promises (C) e só então as macrotarefas dos timers (B), mesmo com atraso zero.",
  "id": "js-024",
  "level": "avancado",
  "options": [
   "A, B, C, D",
   "A, D, B, C",
   "A, C, D, B",
   "A, D, C, B"
  ],
  "prompt": "Em que ordem as letras serão exibidas no console?",
  "review": "Timers, Promises e o event loop",
  "tech": "javascript",
  "topic": "Ordem de execução assíncrona"
 },
 {
  "code": "const pessoa = {\n  nome: \"Lia\",\n  saudar() { return `Olá, ${this.nome}`; }\n};\nconst fn = pessoa.saudar;\nconsole.log(fn.bind(pessoa)());",
  "correct": 2,
  "explanation": "Ao separar o método do objeto, o this se perde; o bind cria uma nova função com o this fixado em pessoa, então a saudação usa o nome \"Lia\".",
  "id": "js-025",
  "level": "avancado",
  "options": [
   "Olá, undefined",
   "Um erro, pois o método foi separado do objeto",
   "Olá, Lia",
   "Olá, [object Object]"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Funções: this, call, apply e bind",
  "tech": "javascript",
  "topic": "this e bind"
 },
 {
  "code": "const numeros = [1, 2, 3];\nconst resultado = numeros.forEach(n => n * 2);\nconsole.log(resultado, numeros);",
  "correct": 1,
  "explanation": "O forEach apenas executa a função para cada item e retorna undefined, descartando os valores retornados. Para transformar e obter um novo array, usa-se o map.",
  "id": "js-026",
  "level": "avancado",
  "options": [
   "[2, 4, 6] e [1, 2, 3]",
   "undefined e [1, 2, 3]",
   "undefined e [2, 4, 6]",
   "[2, 4, 6] e [2, 4, 6]"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Métodos de array: map e forEach",
  "tech": "javascript",
  "topic": "map versus forEach"
 },
 {
  "code": "const original = { nome: \"Ana\", endereco: { cidade: \"Recife\" } };\nconst copia = { ...original };\ncopia.endereco.cidade = \"Olinda\";\ncopia.nome = \"Bia\";\nconsole.log(original.nome, original.endereco.cidade);",
  "correct": 0,
  "explanation": "O spread faz uma cópia rasa: propriedades simples são copiadas, mas objetos aninhados continuam compartilhados por referência. Por isso mudar copia.endereco.cidade altera também o original.",
  "id": "js-027",
  "level": "avancado",
  "options": [
   "Ana e Olinda",
   "Bia e Olinda",
   "Ana e Recife",
   "Bia e Recife"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Objetos: cópia rasa, spread e referências",
  "tech": "javascript",
  "topic": "Cópia rasa de objetos"
 },
 {
  "code": "const pedidos = [{ status: \"pago\" }, { status: \"pendente\" }, { status: \"pago\" }];\nconst contagem = pedidos.reduce((acc, pedido) => {\n  acc[pedido.status] = (acc[pedido.status] || 0) + 1;\n  return acc;\n}, {});\nconsole.log(contagem);",
  "correct": 2,
  "explanation": "O reduce acumula em um objeto a contagem de cada status: \"pago\" aparece duas vezes e \"pendente\" uma, gerando { pago: 2, pendente: 1 }.",
  "id": "js-028",
  "level": "avancado",
  "options": [
   "{ pago: 1, pendente: 1 }",
   "3",
   "{ pago: 2, pendente: 1 }",
   "{ status: 3 }"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Métodos de array: reduce aplicado a objetos",
  "tech": "javascript",
  "topic": "reduce para agrupar"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "Essa é a técnica de debounce: cada tecla cancela o timer anterior e agenda um novo, de modo que a busca só roda depois de 300 ms sem digitação.",
  "id": "js-029",
  "level": "avancado",
  "options": [
   "Envolver a busca em um while que aguarda 300 ms",
   "Usar setInterval para repetir a busca a cada 300 ms",
   "Desabilitar o campo de busca após a primeira tecla",
   "Guardar o id do timer, cancelar com clearTimeout a cada tecla e agendar a busca com setTimeout de 300 ms"
  ],
  "prompt": "Um campo de busca dispara uma requisição a cada tecla digitada, sobrecarregando a API. Qual técnica resolve o problema buscando apenas quando o usuário para de digitar por 300 ms?",
  "review": "Timers: setTimeout, clearTimeout e debounce",
  "tech": "javascript",
  "topic": "Timers e debounce"
 },
 {
  "code": null,
  "correct": 1,
  "explanation": "O checkValidity verifica as regras dos campos (required, type, pattern) e o reportValidity exibe as mensagens nativas junto aos campos inválidos, permitindo interromper o envio.",
  "id": "js-030",
  "level": "avancado",
  "options": [
   "if (formulario.required) { return; }",
   "if (!formulario.checkValidity()) { formulario.reportValidity(); return; }",
   "if (formulario.value === \"\") { alert(\"Preencha\"); return; }",
   "formulario.preventDefault();"
  ],
  "prompt": "Um formulário usa campos com required e type=\"email\", mas o envio é tratado no evento submit com preventDefault. Qual código impede o envio e mostra as mensagens nativas de validação do navegador?",
  "review": "Formulários via JavaScript e validação nativa",
  "tech": "javascript",
  "topic": "Validação de formulários"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "O innerHTML interpreta o texto como HTML, permitindo injetar elementos e scripts na página de outros usuários. O textContent insere o texto de forma segura, sem interpretá-lo.",
  "id": "js-031",
  "level": "avancado",
  "options": [
   "Um comentário com HTML ou scripts maliciosos seria interpretado pelo navegador (XSS); a correção é usar textContent",
   "O innerHTML é lento; a correção é usar document.write",
   "O innerHTML apaga os estilos da página; a correção é usar classList",
   "Não há problema, pois o navegador bloqueia qualquer HTML vindo de usuários"
  ],
  "prompt": "Um site exibe comentários de usuários inserindo o texto digitado com elemento.innerHTML = comentario. Qual é o problema dessa abordagem e a correção adequada?",
  "review": "Segurança básica: XSS, innerHTML e textContent",
  "tech": "javascript",
  "topic": "Segurança: XSS e innerHTML"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "A exportação padrão (default) é importada sem chaves e as exportações nomeadas vão entre chaves, na mesma instrução: import calculadora, { somar }.",
  "id": "js-032",
  "level": "avancado",
  "options": [
   "import { calculadora, somar } from \"./matematica.js\";",
   "const { somar } = require(\"./matematica.js\");",
   "import calculadora, { somar } from \"./matematica.js\";",
   "import somar, { calculadora } from \"./matematica.js\";"
  ],
  "prompt": "O arquivo matematica.js contém export function somar(a, b) { return a + b; } e também export default function calculadora() {}. Qual importação está correta em outro arquivo?",
  "review": "Módulos: import, export e export default",
  "tech": "javascript",
  "topic": "Módulos ES"
 },
 {
  "code": "function testar() {\n  try {\n    return \"try\";\n  } finally {\n    console.log(\"finally\");\n  }\n}\nconsole.log(testar());",
  "correct": 3,
  "explanation": "O bloco finally sempre executa, mesmo quando há return no try, e executa antes de a função devolver o valor. Por isso \"finally\" aparece antes de \"try\".",
  "id": "js-033",
  "level": "avancado",
  "options": [
   "\"try\" e depois \"finally\"",
   "Apenas \"try\", pois o return encerra a função",
   "Apenas \"finally\", pois o return é cancelado",
   "\"finally\" e depois \"try\""
  ],
  "prompt": "Em que ordem as mensagens serão exibidas no console?",
  "review": "Tratamento de erros: try, catch e finally",
  "tech": "javascript",
  "topic": "try, catch e finally"
 },
 {
  "code": "const letras = [\"a\", \"b\", \"c\", \"d\"];\nconst removidas = letras.splice(1, 2);\nconsole.log(letras, removidas);",
  "correct": 1,
  "explanation": "O splice remove elementos do array original a partir do índice 1, removendo 2 itens, e retorna os removidos. Já o slice apenas copia um trecho sem alterar o original.",
  "id": "js-034",
  "level": "avancado",
  "options": [
   "[\"a\", \"b\", \"c\", \"d\"] e [\"b\", \"c\"]",
   "[\"a\", \"d\"] e [\"b\", \"c\"]",
   "[\"b\", \"c\"] e [\"a\", \"d\"]",
   "[\"a\", \"d\"] e [\"a\", \"d\"]"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Métodos de array: slice e splice",
  "tech": "javascript",
  "topic": "Arrays: splice"
 },
 {
  "code": "const config = Object.freeze({ tema: \"claro\", opcoes: { fonte: 16 } });\nconfig.opcoes.fonte = 20;\nconsole.log(config.opcoes.fonte);",
  "correct": 0,
  "explanation": "O Object.freeze é raso: ele impede alterar as propriedades diretas do objeto, mas objetos aninhados continuam modificáveis, então fonte passa a valer 20.",
  "id": "js-035",
  "level": "avancado",
  "options": [
   "20",
   "16",
   "undefined",
   "Um erro, pois o objeto está congelado"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Objetos: Object.freeze e imutabilidade",
  "tech": "javascript",
  "topic": "Object.freeze"
 },
 {
  "code": "const cpf = \"123.456.789-00\";\nconsole.log(cpf.replace(/\\D/g, \"\"));",
  "correct": 2,
  "explanation": "A expressão /\\D/g encontra todos os caracteres que não são dígitos, e o replace os remove, deixando apenas os números do CPF.",
  "id": "js-036",
  "level": "avancado",
  "options": [
   "\"123.456.789-00\"",
   "\"123456789-00\"",
   "\"12345678900\"",
   "Um erro de sintaxe na expressão regular"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Strings: replace e expressões regulares básicas",
  "tech": "javascript",
  "topic": "Strings e expressões regulares"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "O removeEventListener compara a referência da função: como cada () => salvar() cria uma função nova, nada é removido. A solução é guardar a função em uma variável e usar a mesma referência nos dois lugares.",
  "id": "js-037",
  "level": "avancado",
  "options": [
   "O removeEventListener só funciona para eventos de teclado",
   "É preciso chamar preventDefault antes de remover o ouvinte",
   "O ouvinte só pode ser removido recarregando a página",
   "Cada arrow function criada é uma função diferente; a remoção exige a mesma referência registrada"
  ],
  "prompt": "Um botão recebeu botao.addEventListener(\"click\", () => salvar()). Depois, o código chama botao.removeEventListener(\"click\", () => salvar()), mas o clique continua salvando. Por quê?",
  "review": "Eventos: addEventListener e removeEventListener",
  "tech": "javascript",
  "topic": "Remoção de ouvintes de evento"
 },
 {
  "code": "console.log(JSON.stringify({ nome: \"Ana\", idade: undefined, saudar() {} }));",
  "correct": 1,
  "explanation": "Ao converter um objeto para JSON, propriedades com valor undefined ou função são simplesmente omitidas, restando apenas nome. Em arrays, esses valores virariam null.",
  "id": "js-038",
  "level": "avancado",
  "options": [
   "{\"nome\":\"Ana\",\"idade\":null}",
   "{\"nome\":\"Ana\"}",
   "{\"nome\":\"Ana\",\"idade\":undefined}",
   "Um erro, pois funções não podem ser convertidas"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "JSON: stringify, parse e limitações",
  "tech": "javascript",
  "topic": "JSON.stringify e valores omitidos"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "Como as buscas são independentes, elas podem rodar em paralelo: o Promise.all aguarda todas e o tempo total passa a ser o da mais lenta, não a soma das três.",
  "id": "js-039",
  "level": "profissional",
  "options": [
   "Usar setInterval para disparar as buscas ao mesmo tempo",
   "Colocar os três fetch dentro de um único try/catch sequencial",
   "Disparar os três fetch e aguardar todos com await Promise.all([...])",
   "Remover o await de todos os fetch e usar os dados imediatamente"
  ],
  "prompt": "Uma página precisa buscar dados de três APIs independentes. Hoje o código usa await em cada fetch, um após o outro, e a página demora a soma dos três tempos. Qual é a melhor solução?",
  "review": "async/await, Promises e requisições em paralelo",
  "tech": "javascript",
  "topic": "Requisições em paralelo"
 },
 {
  "code": "for (var i = 0; i < 3; i++) {\n  setTimeout(() => console.log(i), 0);\n}",
  "correct": 0,
  "explanation": "O var tem escopo de função, então existe um único i compartilhado por todas as closures. Quando os timers executam, o laço já terminou e i vale 3. Com let, cada volta teria seu próprio i e o resultado seria 0, 1, 2.",
  "id": "js-040",
  "level": "profissional",
  "options": [
   "3, 3, 3",
   "0, 1, 2",
   "0, 0, 0",
   "2, 2, 2"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Escopo de var e let, closures e timers",
  "tech": "javascript",
  "topic": "Closures em laços com var"
 },
 {
  "code": "class Animal {\n  constructor(nome) { this.nome = nome; }\n  falar() { return `${this.nome} faz um som`; }\n}\nclass Cachorro extends Animal {\n  falar() { return `${this.nome} late`; }\n}\nconsole.log(new Cachorro(\"Rex\").falar());",
  "correct": 3,
  "explanation": "A classe Cachorro herda o constructor de Animal, que define this.nome, e sobrescreve o método falar. Por isso o resultado é \"Rex late\".",
  "id": "js-041",
  "level": "profissional",
  "options": [
   "Rex faz um som",
   "undefined late",
   "Um erro, pois Cachorro não tem constructor",
   "Rex late"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Classes, herança com extends e sobrescrita de métodos",
  "tech": "javascript",
  "topic": "Classes e herança"
 },
 {
  "code": "const conjunto = new Set();\nconst item = { id: 1 };\nconjunto.add(item);\nconjunto.add(item);\nconjunto.add({ id: 1 });\nconsole.log(conjunto.size);",
  "correct": 1,
  "explanation": "O Set elimina duplicados por identidade: adicionar a mesma referência item duas vezes conta uma só, mas o novo objeto { id: 1 } é outra referência, então o tamanho final é 2.",
  "id": "js-042",
  "level": "profissional",
  "options": [
   "1",
   "2",
   "3",
   "Um erro, pois Set só aceita valores primitivos"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Set, Map e igualdade por referência",
  "tech": "javascript",
  "topic": "Set e referências de objetos"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "O AbortController gera um signal que é passado ao fetch; ao chamar abort(), a requisição é cancelada e a Promise rejeita com um erro do tipo AbortError, que deve ser tratado no catch.",
  "id": "js-043",
  "level": "profissional",
  "options": [
   "Passar { method: \"CANCEL\" } para o fetch",
   "Chamar fetch.abort() após cada digitação",
   "Usar um AbortController, passar seu signal ao fetch e chamar controller.abort()",
   "Definir um timeout com setTimeout dentro do fetch"
  ],
  "prompt": "Em uma busca com autocompletar, requisições antigas e lentas às vezes respondem depois das novas e sobrescrevem os resultados. Além de ignorar respostas antigas, qual recurso permite cancelar de fato a requisição anterior?",
  "review": "fetch avançado: AbortController e cancelamento",
  "tech": "javascript",
  "topic": "Cancelamento de fetch"
 },
 {
  "code": null,
  "correct": 0,
  "explanation": "O structuredClone faz uma cópia profunda de verdade e preserva tipos como Date e Map. Spread e Object.assign são cópias rasas, e a técnica com JSON transforma datas em strings e descarta funções e undefined.",
  "id": "js-044",
  "level": "profissional",
  "options": [
   "Usar structuredClone(objeto), que faz cópia profunda e preserva tipos como Date",
   "Usar { ...objeto }, que copia todos os níveis do objeto",
   "Usar Object.assign({}, objeto), que copia todos os níveis do objeto",
   "Usar JSON.parse(JSON.stringify(objeto)), que preserva datas e funções"
  ],
  "prompt": "É preciso duplicar um objeto com objetos aninhados, arrays e uma data (Date), de forma que alterar a cópia nunca afete o original. Qual é a solução mais adequada no JavaScript moderno?",
  "review": "Objetos: cópia rasa e profunda, structuredClone",
  "tech": "javascript",
  "topic": "Cópia profunda"
 },
 {
  "code": null,
  "correct": 3,
  "explanation": "O DocumentFragment existe fora da página, então montar os itens nele não provoca recálculos de layout. Ao inseri-lo, todos os itens entram no DOM de uma só vez.",
  "id": "js-045",
  "level": "profissional",
  "options": [
   "Inserir cada item com appendChild diretamente na lista, um por vez",
   "Recriar a lista inteira com innerHTML a cada item adicionado",
   "Usar document.write para escrever os itens de uma só vez",
   "Montar os itens em um DocumentFragment e inseri-lo na lista uma única vez"
  ],
  "prompt": "Uma tela precisa inserir 500 itens criados com createElement em uma lista já exibida na página. Qual abordagem evita que o navegador recalcule o layout repetidas vezes durante a inserção?",
  "review": "DOM: criação de elementos, DocumentFragment e desempenho",
  "tech": "javascript",
  "topic": "DOM: desempenho na inserção"
 },
 {
  "code": "ids.forEach(async (id) => {\n  await salvar(id);\n});\nconsole.log(\"fim\");",
  "correct": 1,
  "explanation": "O forEach ignora o retorno da função de callback, então não espera nenhuma Promise. Para aguardar em sequência usa-se for...of com await; para aguardar em paralelo, Promise.all com map.",
  "id": "js-046",
  "level": "profissional",
  "options": [
   "O await não funciona dentro de arrow functions; a correção é usar function comum",
   "O forEach não aguarda as Promises retornadas; a correção é usar for...of com await ou Promise.all(ids.map(...))",
   "O console.log é executado com prioridade; a correção é colocá-lo dentro de um setTimeout",
   "A função salvar deveria ser síncrona; a correção é remover o async dela"
  ],
  "prompt": "No código abaixo, a mensagem \"fim\" aparece antes de os salvamentos terminarem. Qual é a causa e a correção?",
  "review": "async/await, laços e depuração de código assíncrono",
  "tech": "javascript",
  "topic": "async/await com forEach"
 },
 {
  "code": null,
  "correct": 2,
  "explanation": "O localStorage é acessível a qualquer JavaScript da página, então uma falha de XSS expõe o token. Um cookie httpOnly não pode ser lido por scripts, e os atributos Secure e SameSite reduzem outros riscos.",
  "id": "js-047",
  "level": "profissional",
  "options": [
   "O localStorage tem limite de tamanho; a alternativa é guardar o token em uma variável global",
   "O localStorage apaga os dados ao fechar a aba; a alternativa é usar sessionStorage",
   "Qualquer script executado na página (por exemplo via XSS) pode ler o token; a alternativa é um cookie httpOnly, Secure e SameSite definido pelo servidor",
   "O localStorage é lento; a alternativa é guardar o token no próprio HTML da página"
  ],
  "prompt": "Uma aplicação guarda o token de autenticação no localStorage. Qual é o risco principal dessa escolha e qual alternativa é geralmente recomendada?",
  "review": "Segurança: XSS, localStorage e cookies httpOnly",
  "tech": "javascript",
  "topic": "Segurança: armazenamento de token"
 },
 {
  "code": "const precos = [30, 10, 20];\nconst ordenados = [...precos].sort((a, b) => a - b);\nconsole.log(precos, ordenados);",
  "correct": 0,
  "explanation": "O sort altera o array no próprio lugar; ao ordenar uma cópia feita com spread, o array original precos permanece intacto e ordenados recebe [10, 20, 30]. Preservar o original evita efeitos colaterais inesperados.",
  "id": "js-048",
  "level": "profissional",
  "options": [
   "[30, 10, 20] e [10, 20, 30]",
   "[10, 20, 30] e [10, 20, 30]",
   "[30, 10, 20] e [30, 10, 20]",
   "Um erro, pois sort não pode ser usado em cópias"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Boas práticas: imutabilidade e métodos que alteram arrays",
  "tech": "javascript",
  "topic": "Imutabilidade ao ordenar"
 },
 {
  "code": "const usuario = new Proxy({ idade: 20 }, {\n  set(alvo, propriedade, valor) {\n    if (propriedade === \"idade\" && valor < 0) {\n      throw new Error(\"idade inválida\");\n    }\n    alvo[propriedade] = valor;\n    return true;\n  }\n});\ntry {\n  usuario.idade = -1;\n} catch (erro) {\n  console.log(erro.message);\n}\nconsole.log(usuario.idade);",
  "correct": 3,
  "explanation": "A armadilha set do Proxy intercepta a atribuição e lança um erro para idade negativa, que é capturado pelo catch. Como a atribuição foi bloqueada, a idade continua 20.",
  "id": "js-049",
  "level": "profissional",
  "options": [
   "-1 e -1",
   "\"idade inválida\" e -1",
   "20 e 20, sem nenhuma mensagem de erro",
   "\"idade inválida\" e 20"
  ],
  "prompt": "O que será exibido no console ao executar o código abaixo?",
  "review": "Objetos avançados: Proxy e validação de dados",
  "tech": "javascript",
  "topic": "Proxy e validação"
 },
 {
  "code": null,
  "correct": 1,
  "explanation": "Requisições simultâneas não têm ordem de chegada garantida: uma busca antiga e lenta pode responder depois da nova e sobrescrever a tela. Cancelar a anterior com AbortController ou descartar respostas desatualizadas resolve a condição de corrida.",
  "id": "js-050",
  "level": "profissional",
  "options": [
   "O navegador guarda as respostas em cache; a correção é recarregar a página a cada busca",
   "As respostas podem chegar fora de ordem; a correção é cancelar a requisição anterior ou ignorar respostas que não sejam da busca mais recente",
   "O fetch executa as requisições em ordem inversa; a correção é inverter a lista de resultados",
   "O campo de busca perde o foco; a correção é chamar focus() após cada requisição"
  ],
  "prompt": "Em uma busca que dispara um fetch a cada digitação, às vezes o resultado exibido corresponde a um termo antigo, mesmo digitando o termo novo depois. Qual é a explicação e a correção mais confiável?",
  "review": "fetch, condições de corrida e depuração assíncrona",
  "tech": "javascript",
  "topic": "Condição de corrida em buscas"
 }
];

export const examChallenges = [
 {
  "criteria": [
   {
    "label": "Usa <article> como contêiner semântico",
    "pattern": "<article[\\s>]"
   },
   {
    "label": "Tem título <h3>",
    "pattern": "<h3[\\s>]"
   },
   {
    "label": "Tem imagem com alt significativo (8+ caracteres)",
    "pattern": "<img[^>]+alt=\"[^\"]{8,}\""
   },
   {
    "label": "Lista com pelo menos 3 itens",
    "pattern": "(<li[\\s>][\\s\\S]*?){3}"
   },
   {
    "label": "Link com href e texto descritivo",
    "pattern": "<a[^>]+href=\"[^\"]+\"[^>]*>\\s*[^<]{10,}</a>"
   }
  ],
  "id": "pratica-html-1",
  "prompt": "Monte o HTML de um card de curso: use um elemento semântico de conteúdo independente, título de nível 3, parágrafo de descrição, lista com 3 tópicos do curso e um link para a página do curso com texto descritivo (nada de \"clique aqui\"). Inclua uma imagem com texto alternativo significativo.",
  "solution": "<article class=\"curso-card\">\n  <img src=\"curso-html.jpg\" alt=\"Tela de código HTML em um editor\">\n  <h3>HTML do zero ao profissional</h3>\n  <p>Aprenda a estruturar páginas modernas e acessíveis.</p>\n  <ul>\n    <li>Semântica e landmarks</li>\n    <li>Formulários acessíveis</li>\n    <li>SEO e metadados</li>\n  </ul>\n  <a href=\"curso-html.html\">Ver detalhes do curso de HTML</a>\n</article>",
  "starter": "<!-- Monte aqui o card do curso -->\n",
  "tech": "html",
  "title": "Card de curso acessível"
 },
 {
  "criteria": [
   {
    "label": "Tem <form>",
    "pattern": "<form[\\s>]"
   },
   {
    "label": "Campo de e-mail com type=\"email\" e required",
    "pattern": "<input[^>]*type=\"email\"[^>]*required|<input[^>]*required[^>]*type=\"email\""
   },
   {
    "label": "Pelo menos 3 labels associados com for",
    "pattern": "(<label[^>]+for=\"[^\"]+\"[\\s\\S]*?){3}"
   },
   {
    "label": "Select com pelo menos 2 opções",
    "pattern": "<select[\\s\\S]*?(<option[\\s>][\\s\\S]*?){2}[\\s\\S]*?</select>"
   },
   {
    "label": "Botão de envio type=\"submit\"",
    "pattern": "<button[^>]*type=\"submit\"|<input[^>]*type=\"submit\""
   }
  ],
  "id": "pratica-html-2",
  "prompt": "Monte um formulário de inscrição com: nome (texto, obrigatório), e-mail (tipo correto, obrigatório), plano (select com pelo menos 2 opções) e botão de envio. Cada campo precisa de <label> associado pelo atributo for/id.",
  "solution": "<form action=\"/inscricao\" method=\"post\">\n  <label for=\"nome\">Nome completo</label>\n  <input id=\"nome\" name=\"nome\" type=\"text\" required>\n  <label for=\"email\">E-mail</label>\n  <input id=\"email\" name=\"email\" type=\"email\" required>\n  <label for=\"plano\">Plano</label>\n  <select id=\"plano\" name=\"plano\">\n    <option value=\"beta\">Beta</option>\n    <option value=\"pro\">Pro</option>\n  </select>\n  <button type=\"submit\">Inscrever-se</button>\n</form>",
  "starter": "<!-- Monte aqui o formulário -->\n",
  "tech": "html",
  "title": "Formulário de inscrição acessível"
 },
 {
  "criteria": [
   {
    "label": "Tem <header> com <nav> dentro",
    "pattern": "<header[\\s\\S]*?<nav[\\s>]"
   },
   {
    "label": "Navegação com lista de pelo menos 3 links",
    "pattern": "(<a[^>]+href=\"[^\"]+\"[\\s\\S]*?){3}"
   },
   {
    "label": "Tem <main> com exatamente um <h1>",
    "pattern": "<main[\\s\\S]*?<h1[\\s>]"
   },
   {
    "label": "Seção com título <h2>",
    "pattern": "<section[\\s\\S]*?<h2[\\s>]"
   },
   {
    "label": "Tem <footer>",
    "pattern": "<footer[\\s>]"
   }
  ],
  "id": "pratica-html-3",
  "prompt": "Monte a estrutura de uma página: cabeçalho com navegação (lista de links), conteúdo principal com um título h1 e uma seção com h2, e rodapé. Use os landmarks semânticos corretos e apenas um h1.",
  "solution": "<header>\n  <nav aria-label=\"Navegação principal\">\n    <ul>\n      <li><a href=\"index.html\">Início</a></li>\n      <li><a href=\"cursos.html\">Cursos</a></li>\n      <li><a href=\"contato.html\">Contato</a></li>\n    </ul>\n  </nav>\n</header>\n<main>\n  <h1>Cursos de front-end</h1>\n  <section>\n    <h2>Trilha profissional</h2>\n    <p>HTML, CSS e JavaScript em 3 meses.</p>\n  </section>\n</main>\n<footer>\n  <p>© 2026 JL Code</p>\n</footer>",
  "starter": "<!-- Monte aqui a estrutura da página -->\n",
  "tech": "html",
  "title": "Página com landmarks e navegação"
 },
 {
  "criteria": [
   {
    "label": "display: flex em coluna",
    "pattern": "display\\s*:\\s*flex[\\s\\S]*?flex-direction\\s*:\\s*column|flex-direction\\s*:\\s*column[\\s\\S]*?display\\s*:\\s*flex"
   },
   {
    "label": "align-items: center",
    "pattern": "align-items\\s*:\\s*center"
   },
   {
    "label": "gap de 16px (ou 1rem)",
    "pattern": "gap\\s*:\\s*(16px|1rem)"
   },
   {
    "label": "max-width e padding definidos",
    "pattern": "max-width\\s*:[\\s\\S]*?padding\\s*:|padding\\s*:[\\s\\S]*?max-width\\s*:"
   },
   {
    "label": "border-radius e box-shadow",
    "pattern": "border-radius\\s*:[\\s\\S]*?box-shadow\\s*:|box-shadow\\s*:[\\s\\S]*?border-radius\\s*:"
   }
  ],
  "id": "pratica-css-1",
  "prompt": "Escreva o CSS de .card: contêiner flex em coluna, itens centralizados no eixo cruzado, espaçamento de 16px entre itens, largura máxima de 420px, padding de 24px, cantos arredondados de 16px e sombra suave.",
  "solution": ".card {\n  display: flex;\n  flex-direction: column;\n  align-items: center;\n  gap: 16px;\n  max-width: 420px;\n  padding: 24px;\n  border-radius: 16px;\n  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.25);\n}",
  "starter": ".card {\n  /* seu CSS aqui */\n}\n",
  "tech": "css",
  "title": "Card flexível centralizado"
 },
 {
  "criteria": [
   {
    "label": "display: grid",
    "pattern": "display\\s*:\\s*grid"
   },
   {
    "label": "repeat(auto-fit/auto-fill, minmax(...))",
    "pattern": "repeat\\(\\s*auto-(fit|fill)\\s*,\\s*minmax\\("
   },
   {
    "label": "gap definido",
    "pattern": "gap\\s*:"
   },
   {
    "label": "Media query max-width: 600px",
    "pattern": "@media[^{]*max-width\\s*:\\s*600px"
   },
   {
    "label": "Uma coluna dentro da media query",
    "pattern": "@media[\\s\\S]*?grid-template-columns\\s*:\\s*1fr"
   }
  ],
  "id": "pratica-css-2",
  "prompt": "Escreva o CSS de .grade: grade com colunas automáticas que se adaptam (repeat com auto-fit/auto-fill e minmax), espaçamento de 20px, e uma media query para telas de até 600px forçando uma única coluna.",
  "solution": ".grade {\n  display: grid;\n  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));\n  gap: 20px;\n}\n\n@media (max-width: 600px) {\n  .grade {\n    grid-template-columns: 1fr;\n  }\n}",
  "starter": ".grade {\n  /* seu CSS aqui */\n}\n",
  "tech": "css",
  "title": "Grade de cursos responsiva"
 },
 {
  "criteria": [
   {
    "label": "Usa var(--cor-primaria, reserva)",
    "pattern": "var\\(\\s*--cor-primaria\\s*,"
   },
   {
    "label": "padding definido",
    "pattern": "padding\\s*:"
   },
   {
    "label": "transition suave",
    "pattern": "transition\\s*:[^;]*(background|transform|all)"
   },
   {
    "label": ":hover com translateY negativo",
    "pattern": ":hover[\\s\\S]*?translateY\\(\\s*-"
   },
   {
    "label": ":focus-visible com outline",
    "pattern": ":focus-visible[\\s\\S]*?outline\\s*:"
   }
  ],
  "id": "pratica-css-3",
  "prompt": "Escreva o CSS de .botao: fundo com variável CSS (--cor-primaria com valor reserva), texto branco, padding confortável, transição suave de background/transform, estado :hover com leve elevação (translateY negativo) e :focus-visible com outline visível para acessibilidade.",
  "solution": ".botao {\n  background: var(--cor-primaria, #2563eb);\n  color: #ffffff;\n  padding: 12px 24px;\n  border: none;\n  border-radius: 999px;\n  cursor: pointer;\n  transition: background 0.25s ease, transform 0.25s ease;\n}\n\n.botao:hover {\n  background: #1d4ed8;\n  transform: translateY(-2px);\n}\n\n.botao:focus-visible {\n  outline: 3px solid #f59e0b;\n  outline-offset: 2px;\n}",
  "starter": ".botao {\n  /* seu CSS aqui */\n}\n",
  "tech": "css",
  "title": "Botão com estados e foco visível"
 },
 {
  "criteria": [
   {
    "label": "Declara a função produtosEmPromocao",
    "pattern": "function\\s+produtosEmPromocao\\s*\\(|produtosEmPromocao\\s*=\\s*(\\(|function)"
   },
   {
    "label": "Usa filter com desconto > 0",
    "pattern": "\\.filter\\([\\s\\S]*?desconto\\s*>\\s*0"
   },
   {
    "label": "Ordena por desconto decrescente",
    "pattern": "\\.sort\\([\\s\\S]*?desconto\\s*-"
   },
   {
    "label": "Usa map para extrair o nome",
    "pattern": "\\.map\\([\\s\\S]*?\\.nome"
   },
   {
    "label": "Não altera o original (cópia com spread/slice)",
    "pattern": "\\[\\.\\.\\.produtos\\]|produtos\\.slice\\(\\)|Array\\.from\\(produtos\\)"
   }
  ],
  "id": "pratica-js-1",
  "prompt": "Escreva a função produtosEmPromocao(produtos) que recebe um array de objetos {nome, preco, desconto} e retorna apenas os nomes dos produtos com desconto maior que 0, ordenados do maior para o menor desconto. Use métodos de array (filter/map/sort) sem alterar o array original.",
  "solution": "function produtosEmPromocao(produtos) {\n  return [...produtos]\n    .filter((produto) => produto.desconto > 0)\n    .sort((a, b) => b.desconto - a.desconto)\n    .map((produto) => produto.nome);\n}",
  "starter": "function produtosEmPromocao(produtos) {\n  // seu código aqui\n}\n",
  "tech": "javascript",
  "title": "Filtrar produtos em promoção"
 },
 {
  "criteria": [
   {
    "label": "Declara a função totalCarrinho",
    "pattern": "function\\s+totalCarrinho\\s*\\(|totalCarrinho\\s*=\\s*(\\(|function)"
   },
   {
    "label": "Usa reduce somando preco * quantidade",
    "pattern": "\\.reduce\\([\\s\\S]*?preco\\s*\\*[\\s\\S]*?quantidade"
   },
   {
    "label": "Valida o cupom (tipo e faixa)",
    "pattern": "typeof\\s+cupom|cupom\\s*>=\\s*1|cupom\\s*<=\\s*90"
   },
   {
    "label": "Aplica desconto percentual",
    "pattern": "cupom\\s*/\\s*100"
   },
   {
    "label": "Retorna Number com duas casas",
    "pattern": "Number\\([\\s\\S]*?toFixed\\(2\\)"
   }
  ],
  "id": "pratica-js-2",
  "prompt": "Escreva a função totalCarrinho(itens, cupom) que soma preco * quantidade de cada item {preco, quantidade} usando reduce, aplica o desconto percentual do cupom (ex.: 10 = 10%) apenas se o cupom for um número entre 1 e 90, e retorna o total arredondado com duas casas (Number).",
  "solution": "function totalCarrinho(itens, cupom) {\n  const subtotal = itens.reduce((soma, item) => soma + item.preco * item.quantidade, 0);\n  const descontoValido = typeof cupom === 'number' && cupom >= 1 && cupom <= 90;\n  const total = descontoValido ? subtotal * (1 - cupom / 100) : subtotal;\n  return Number(total.toFixed(2));\n}",
  "starter": "function totalCarrinho(itens, cupom) {\n  // seu código aqui\n}\n",
  "tech": "javascript",
  "title": "Total do carrinho com cupom"
 },
 {
  "criteria": [
   {
    "label": "Seleciona formulário, e-mail e erro",
    "pattern": "querySelector\\(\\s*['\"]#inscricao['\"]\\)[\\s\\S]*?querySelector\\(\\s*['\"]#email['\"]\\)[\\s\\S]*?querySelector\\(\\s*['\"]#erro['\"]\\)"
   },
   {
    "label": "Escuta o evento submit",
    "pattern": "addEventListener\\(\\s*['\"]submit['\"]"
   },
   {
    "label": "Impede o envio padrão",
    "pattern": "preventDefault\\(\\)"
   },
   {
    "label": "Valida @ e ponto no e-mail",
    "pattern": "includes\\(\\s*['\"]@['\"]\\)[\\s\\S]*?includes\\(\\s*['\"]\\.['\"]\\)"
   },
   {
    "label": "Mostra erro e alterna a classe invalido",
    "pattern": "textContent\\s*=\\s*['\"]E-mail inválido['\"][\\s\\S]*?classList\\.add\\(\\s*['\"]invalido['\"]\\)[\\s\\S]*?classList\\.remove\\(\\s*['\"]invalido['\"]\\)"
   }
  ],
  "id": "pratica-js-3",
  "prompt": "Escreva o JavaScript que: seleciona o formulário #inscricao e o campo #email; ao enviar (submit), impede o envio padrão; se o e-mail não incluir \"@\" e \".\", exibe a mensagem \"E-mail inválido\" no elemento #erro e marca o campo com a classe \"invalido\"; caso contrário, limpa a mensagem e remove a classe.",
  "solution": "const formulario = document.querySelector('#inscricao');\nconst email = document.querySelector('#email');\nconst erro = document.querySelector('#erro');\n\nformulario.addEventListener('submit', (evento) => {\n  evento.preventDefault();\n  const valor = email.value.trim();\n  if (!valor.includes('@') || !valor.includes('.')) {\n    erro.textContent = 'E-mail inválido';\n    email.classList.add('invalido');\n    return;\n  }\n  erro.textContent = '';\n  email.classList.remove('invalido');\n});",
  "starter": "// seu código aqui\n",
  "tech": "javascript",
  "title": "Validação de formulário no DOM"
 }
];
