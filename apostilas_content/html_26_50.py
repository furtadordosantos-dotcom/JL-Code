# -*- coding: utf-8 -*-
"""Aulas 26 a 50 de HTML do JL Code."""

LESSONS = [
{
"number": 26,
"title": "Áudio e vídeo nativos",
"objective": "Ao final desta aula, você saberá inserir áudio e vídeo diretamente numa página HTML usando as tags audio e video, oferecer mais de um formato de arquivo e incluir legenda e texto alternativo para quem não pode ouvir ou assistir ao conteúdo.",
"explanation": [
"Durante muito tempo, reproduzir som e imagem em movimento na web exigia programas externos, como o antigo Flash. Hoje o próprio navegador sabe tocar mídia, graças às tags audio e video, que funcionam de forma parecida com a tag img: você indica onde está o arquivo e o navegador cuida da reprodução. A diferença é que mídia tem duração, volume e andamento, por isso essas tags aceitam o atributo controls, que exibe os botões de play, pausa, barra de progresso e volume já prontos, acessíveis por teclado e traduzidos para o idioma do navegador.",
"Nem todo navegador aceita todos os formatos de arquivo. Para vídeo, os formatos mais seguros são MP4, com codificação H.264, e WebM; para áudio, MP3 e Ogg costumam bastar. Em vez de colocar um único src na tag, você pode listar várias tags source dentro dela, cada uma com seu type. O navegador percorre a lista de cima para baixo e usa o primeiro formato que consegue reproduzir. Isso não significa baixar todos os arquivos: ele escolhe um só. Se nenhum formato servir, ele mostra o texto que você deixar dentro da tag como reserva.",
"Alguns atributos merecem atenção especial. O poster mostra uma imagem de capa enquanto o vídeo não começa, o que deixa a página mais bonita e informativa. O preload sugere quanto carregar antes do clique: none economiza dados, metadata baixa só duração e dimensões, e auto deixa o navegador decidir. Já autoplay e loop devem ser usados com muita cautela: vídeo que começa sozinho, principalmente com som, irrita, consome dados e pode ser bloqueado pelo navegador, que normalmente só permite reprodução automática sem som, com muted.",
"Acessibilidade faz parte da mídia bem feita. A tag track, com kind igual a captions, liga um arquivo de legendas no formato WebVTT, com tempos de entrada e saída de cada fala. Legenda ajuda pessoas surdas, quem está num ambiente barulhento e quem aprende outro idioma. Além disso, ofereça uma transcrição em texto logo abaixo do player, descrevendo falas e sons importantes. Assim, o conteúdo continua disponível mesmo se o arquivo falhar, se a conexão estiver lenta ou se a pessoa usar um leitor de tela.",
],
"code": """<figure>
  <video controls width="640" poster="capa-aula.jpg" preload="metadata">
    <source src="aula-introducao.webm" type="video/webm">
    <source src="aula-introducao.mp4" type="video/mp4">
    <track kind="captions" src="legendas-pt.vtt" srclang="pt-BR" label="Português">
    Seu navegador não reproduz vídeo. <a href="aula-introducao.mp4">Baixe o arquivo</a>.
  </video>
  <figcaption>Aula de introdução ao curso (4 min).</figcaption>
</figure>

<audio controls preload="none">
  <source src="entrevista.mp3" type="audio/mpeg">
  <source src="entrevista.ogg" type="audio/ogg">
  Seu navegador não reproduz áudio.
</audio>""",
"code_explanation": [
"`<video controls width=\"640\" poster=\"capa-aula.jpg\">` — cria o player de vídeo com botões visíveis, largura inicial e imagem de capa exibida antes do play.",
"`<source src=\"aula-introducao.webm\" type=\"video/webm\">` — oferece o primeiro formato; o type avisa o formato para o navegador decidir sem baixar o arquivo inteiro.",
"`<track kind=\"captions\" src=\"legendas-pt.vtt\" srclang=\"pt-BR\">` — anexa as legendas em português, que o usuário pode ativar no menu do player.",
"`Seu navegador não reproduz vídeo` — texto de reserva, exibido apenas quando nenhum formato é aceito, com link para baixar o arquivo.",
"`<audio controls preload=\"none\">` — cria o player de áudio e pede para não baixar nada antes de a pessoa apertar o play, economizando dados.",
"`<figcaption>` — legenda visível da figura, que informa o assunto e a duração antes mesmo de o vídeo começar.",
],
"example2_title": "Aplicando numa página de uma escola de música",
"example2_context": "Uma escola de música quer mostrar uma apresentação dos alunos e, logo abaixo, permitir ouvir a gravação de um ensaio. A página precisa funcionar no celular, sem gastar o pacote de dados de quem só está passando para ver os horários.",
"code2": """<section>
  <h2>Mostra de fim de ano</h2>
  <video controls playsinline preload="none" poster="palco.jpg" width="100%">
    <source src="mostra-2026.mp4" type="video/mp4">
    <p>Veja a apresentação no <a href="mostra-2026.mp4">arquivo de vídeo</a>.</p>
  </video>
  <h3>Ensaio do coral</h3>
  <audio controls preload="metadata" src="ensaio-coral.mp3"></audio>
  <p><a href="transcricao-ensaio.html">Ler a transcrição do ensaio</a></p>
</section>""",
"example2_explanation": "Aqui o vídeo usa preload igual a none porque é um arquivo pesado numa página de divulgação: nada é baixado até o clique, e o poster já comunica o clima da apresentação. O playsinline evita que o celular abra o vídeo em tela cheia automaticamente. No áudio, como é um arquivo único em MP3, o src pode ir direto na tag audio, sem precisar de source. O link de transcrição logo abaixo garante acesso ao conteúdo do ensaio para quem não pode ouvir.",
"hands_on": [
"Crie o arquivo midia.html com a estrutura básica e um título de nível um escrito Minha primeira mídia.",
"Grave um áudio curto no celular ou baixe um MP3 livre e salve-o na mesma pasta com o nome som.mp3.",
"Insira a tag audio com controls e src apontando para som.mp3, salve e abra a página no navegador para testar play, pausa e volume.",
"Adicione um vídeo qualquer em MP4 com controls, width de 480 e um poster usando uma imagem que você já tenha.",
"Troque o preload do vídeo para none, recarregue a página com as ferramentas de desenvolvedor abertas na aba de rede e observe que o arquivo só é baixado após o clique.",
"Escreva um parágrafo de transcrição resumindo o que se ouve no áudio e confira se a página continua compreensível sem tocar nenhum arquivo.",
],
"exercise": "Crie uma página de episódio de podcast com: título do episódio, um player de áudio com controls e dois formatos via source (MP3 e Ogg), um parágrafo com a descrição do episódio, a duração informada em texto e um link para a transcrição completa. O áudio não deve baixar antes do clique.",
"solution_code": """<article>
  <h1>Episódio 12: Como organizar seus estudos</h1>
  <p>Neste episódio, conversamos sobre rotinas de estudo realistas
     para quem trabalha durante o dia. Duração: 28 minutos.</p>
  <audio controls preload="none">
    <source src="episodio-12.mp3" type="audio/mpeg">
    <source src="episodio-12.ogg" type="audio/ogg">
    <p>Ouça pelo <a href="episodio-12.mp3">arquivo MP3</a>.</p>
  </audio>
  <p><a href="transcricao-12.html">Transcrição completa do episódio</a></p>
</article>""",
"solution_explanation": "A solução usa article porque o episódio é um conteúdo independente, informa a duração antes do play para a pessoa decidir se tem tempo, e lista dois formatos com type correto para maximizar a compatibilidade. O preload igual a none cumpre o requisito de não baixar antes do clique. O texto de reserva dentro do audio mantém um caminho de acesso mesmo em navegadores antigos, e o link de transcrição fecha o cuidado com acessibilidade.",
"challenge": "Adicione ao exercício um vídeo de bastidores com legendas: crie um arquivo legendas.vtt com pelo menos três falas marcadas com tempos no formato 00:00:01.000 --> 00:00:04.000 e ligue-o com a tag track. Teste ativando as legendas no player.",
"common_error": "Um erro muito comum é esquecer o atributo controls: sem ele, o player fica invisível ou sem botões, e a pessoa não tem como dar play, a menos que exista JavaScript controlando a mídia. Outro erro frequente é apontar o src para um caminho errado ou usar um formato que o navegador não aceita, como um vídeo em MKV, resultando numa caixa vazia. Para diagnosticar, abra as ferramentas de desenvolvedor, veja se o arquivo retornou erro 404 na aba de rede e confira a extensão e o type declarados.",
"quiz": [
{"question": "Para que serve o atributo controls nas tags audio e video?", "answer": "Ele exibe os botões nativos de reprodução, como play, pausa, progresso e volume.", "explanation": "Sem controls, a mídia não oferece interface própria e só pode ser controlada por JavaScript."},
{"question": "Por que listar vários elementos source dentro de um video?", "answer": "Para oferecer formatos diferentes; o navegador usa o primeiro que consegue reproduzir.", "explanation": "Nem todo navegador aceita todos os formatos, e a lista aumenta a compatibilidade sem baixar todos os arquivos."},
{"question": "Qual é a função da tag track com kind igual a captions?", "answer": "Anexar um arquivo de legendas sincronizadas ao vídeo.", "explanation": "As legendas em WebVTT aparecem no player e tornam o conteúdo acessível a mais pessoas."},
],
"summary": "Você aprendeu a inserir áudio e vídeo nativos com controls, a oferecer formatos alternativos com source e type, e a controlar o carregamento com preload e poster. Também viu que legenda com track e transcrição em texto fazem parte de uma mídia acessível. Evite autoplay com som e sempre deixe um texto de reserva dentro da tag.",
"next_bridge": "Nem todo conteúdo precisa estar no seu servidor: vídeos de outras plataformas e mapas costumam ser incorporados de fora. Na próxima aula, você verá como fazer isso com a tag iframe e quais cuidados de segurança ela exige.",
},
{
"number": 27,
"title": "Incorporando conteúdo: iframe",
"objective": "Ao final desta aula, você saberá incorporar páginas e serviços externos com a tag iframe, como vídeos e mapas, definindo título acessível, tamanho, carregamento preguiçoso e permissões seguras com os atributos sandbox e allow.",
"explanation": [
"A tag iframe cria uma janela dentro da sua página onde outra página é exibida, com seu próprio documento, estilos e scripts. É assim que vídeos do YouTube, mapas, formulários de terceiros e postagens de redes sociais aparecem embutidos em sites. O atributo src indica o endereço do conteúdo incorporado, e width e height definem o tamanho da janela. Como o conteúdo vem de outro domínio, o seu CSS não alcança o que está dentro do iframe, e o JavaScript da sua página também não pode ler o interior dele; essa separação é uma proteção importante.",
"Todo iframe precisa do atributo title, com uma descrição curta do conteúdo, porque leitores de tela anunciam esse título ao chegar na janela; sem ele, a pessoa ouve apenas algo genérico como quadro, sem saber o que há ali. Também é boa prática usar loading igual a lazy em incorporações que ficam abaixo da dobra da página, para o navegador só carregar o conteúdo externo quando ele estiver perto de aparecer na tela. Isso acelera a abertura da página e economiza dados, já que players e mapas costumam ser pesados.",
"Segurança é o ponto mais delicado do iframe. Ao incorporar conteúdo de terceiros, você está executando código de outra empresa dentro da sua página. O atributo sandbox restringe o que o conteúdo incorporado pode fazer: sem nenhum valor, ele bloqueia scripts, formulários e janelas novas; valores como allow-scripts e allow-same-origin liberam capacidades específicas, uma a uma. Já o atributo allow controla recursos do aparelho, como câmera, microfone, tela cheia e reprodução automática, e o referrerpolicy limita quanta informação sobre a sua página é enviada ao serviço externo.",
"Também vale saber quando não usar iframe. Se o conteúdo é seu e simples, como um texto ou uma imagem, coloque-o direto na página: será mais rápido, acessível e fácil de estilizar. Iframe faz sentido para serviços prontos e complexos, como um player de vídeo com legendas e qualidade adaptativa ou um mapa interativo. Antes de incorporar, verifique se o serviço oferece um código oficial de incorporação e se os termos dele permitem esse uso, pois alguns sites bloqueiam a exibição em iframes por meio de cabeçalhos de segurança.",
],
"code": """<figure>
  <iframe
    src="https://www.youtube.com/embed/VIDEO_ID"
    title="Vídeo: apresentação da escola de programação"
    width="560" height="315"
    loading="lazy"
    allow="accelerometer; encrypted-media; picture-in-picture"
    allowfullscreen
    referrerpolicy="strict-origin-when-cross-origin">
  </iframe>
  <figcaption>Assista à apresentação do curso (3 min).</figcaption>
</figure>""",
"code_explanation": [
"`src=\"https://www.youtube.com/embed/VIDEO_ID\"` — endereço próprio para incorporação; note que é o endereço /embed/, e não o da página normal do vídeo.",
"`title=\"Vídeo: apresentação...\"` — descrição anunciada por leitores de tela, indispensável para a pessoa saber o que a janela contém.",
"`width=\"560\" height=\"315\"` — tamanho da janela em proporção de tela larga, evitando que a página pule enquanto o player carrega.",
"`loading=\"lazy\"` — adia o carregamento do player até ele se aproximar da área visível, deixando a página mais leve.",
"`allow=\"accelerometer; encrypted-media; picture-in-picture\"` — libera apenas os recursos que o player precisa, sem dar acesso a câmera ou microfone.",
"`allowfullscreen` — permite que a pessoa amplie o vídeo para a tela cheia pelo botão do próprio player.",
],
"example2_title": "Aplicando numa página de uma clínica",
"example2_context": "A página de contato de uma clínica quer mostrar um mapa interativo com a localização, para a pessoa traçar a rota. Ao mesmo tempo, a clínica não quer que o mapa atrase a abertura da página nem colete dados desnecessários dos visitantes.",
"code2": """<section>
  <h2>Como chegar</h2>
  <p>Estamos na Avenida Central, 500, próximo ao metrô.</p>
  <iframe
    src="https://www.openstreetmap.org/export/embed.html?bbox=-46.64%2C-23.55%2C-46.62%2C-23.54"
    title="Mapa da região da Avenida Central, 500"
    width="100%" height="350"
    loading="lazy"
    sandbox="allow-scripts allow-same-origin">
  </iframe>
  <p><a href="https://www.openstreetmap.org/">Abrir o mapa em tela cheia</a></p>
</section>""",
"example2_explanation": "O endereço escrito em texto vem antes do mapa, porque nem todo mundo consegue usar o mapa interativo e a informação essencial não pode depender dele. O iframe usa largura de cem por cento para se adaptar ao celular, loading preguiçoso para não pesar a página e sandbox liberando só scripts e mesma origem, que é o mínimo para o mapa funcionar. O link abaixo oferece o caminho alternativo de abrir o serviço diretamente.",
"hands_on": [
"Crie o arquivo incorporando.html com um título e um parágrafo explicando o que será incorporado.",
"Abra um vídeo qualquer no YouTube, clique em Compartilhar e depois em Incorporar, e copie o código oferecido.",
"Cole o código na sua página, salve e abra no navegador para confirmar que o player aparece e toca.",
"Adicione ou ajuste o atributo title do iframe com uma descrição clara do vídeo e teste navegar até ele usando apenas a tecla Tab.",
"Acrescente loading igual a lazy, recarregue a página e observe na aba de rede das ferramentas de desenvolvedor que o player só carrega ao rolar até ele.",
"Troque o src por um endereço comum de página, como a página inicial de um jornal, e observe que alguns sites recusam a incorporação e mostram uma área em branco.",
],
"exercise": "Monte uma seção de página de evento contendo: endereço do local em texto, um iframe de mapa com title descritivo, loading preguiçoso e altura de 300, e um link alternativo para abrir o mapa fora da página. Explique em um comentário HTML por que você escolheu essas configurações.",
"solution_code": """<section>
  <h2>Local do encontro</h2>
  <p>Centro de Convenções, Rua das Flores, 1200.</p>
  <!-- title descreve o mapa; lazy evita pesar a página -->
  <iframe
    src="https://www.openstreetmap.org/export/embed.html?bbox=-46.64%2C-23.55%2C-46.62%2C-23.54"
    title="Mapa com a localização do Centro de Convenções"
    width="100%" height="300" loading="lazy">
  </iframe>
  <p><a href="https://www.openstreetmap.org/">Ver rotas no mapa completo</a></p>
</section>""",
"solution_explanation": "A solução coloca a informação essencial, o endereço, em texto antes do iframe, de modo que ninguém depende do mapa para saber onde é o evento. O title descreve o conteúdo da janela para leitores de tela, o loading preguiçoso protege o desempenho e o link alternativo cobre o caso de o serviço externo falhar ou ser bloqueado. O comentário registra a intenção das escolhas para quem mantiver o código depois.",
"challenge": "Incorpore um formulário externo fictício usando sandbox sem nenhum valor e observe o que deixa de funcionar. Depois libere apenas allow-forms e allow-scripts e descreva, em comentários no código, o que cada permissão destravou.",
"common_error": "O erro mais comum é colar no src o endereço normal da página do vídeo, em vez do endereço de incorporação: o resultado é uma janela em branco ou uma mensagem de recusa, porque muitos serviços só permitem exibição embutida pela rota própria para isso. Outro erro frequente é esquecer o title, deixando o iframe inacessível. Para diagnosticar a janela em branco, abra o console do navegador: mensagens sobre X-Frame-Options ou frame-ancestors indicam que o site de destino bloqueou a incorporação.",
"quiz": [
{"question": "Por que todo iframe deve ter o atributo title?", "answer": "Para leitores de tela anunciarem o que a janela incorporada contém.", "explanation": "Sem title, a pessoa que usa leitor de tela encontra uma janela sem descrição e não sabe se vale a pena entrar nela."},
{"question": "O que o atributo sandbox faz?", "answer": "Restringe o que o conteúdo incorporado pode fazer, liberando capacidades uma a uma.", "explanation": "Com sandbox vazio, scripts e formulários são bloqueados; valores como allow-scripts liberam só o necessário."},
{"question": "Qual é a vantagem de loading igual a lazy num iframe?", "answer": "O conteúdo externo só carrega quando se aproxima da área visível, acelerando a página.", "explanation": "Players e mapas são pesados; adiar o carregamento melhora o tempo de abertura e economiza dados."},
],
"summary": "Você aprendeu que o iframe abre uma janela para outra página, isolada do seu CSS e do seu JavaScript. Viu a importância do title para acessibilidade, do loading preguiçoso para desempenho e dos atributos sandbox, allow e referrerpolicy para segurança. Também entendeu que conteúdo simples e próprio não precisa de iframe.",
"next_bridge": "Até aqui cuidamos do que aparece na página; agora vamos cuidar de como ela é apresentada fora dela, nos resultados de busca. A próxima aula trata da meta description e do SEO básico no head do documento.",
},
{
"number": 28,
"title": "Meta description e SEO básico",
"objective": "Ao final desta aula, você saberá escrever um título de página e uma meta description eficazes, usar meta robots e endereço canônico com critério e organizar o head para que buscadores entendam e apresentem bem o seu conteúdo.",
"explanation": [
"SEO é o conjunto de práticas que ajuda buscadores a entender uma página e a mostrá-la para as pessoas certas. No HTML, grande parte desse trabalho acontece no head, que não aparece na área visível, mas influencia fortemente como a página é listada. Os dois elementos mais conhecidos são a tag title, que vira o título clicável no resultado de busca e o nome da aba do navegador, e a meta description, um resumo curto que frequentemente aparece logo abaixo do título no resultado. Nenhum dos dois é garantia de posição, mas ambos influenciam se a pessoa clica ou não.",
"Um bom title é único por página, descritivo e direto: ele diz o assunto principal e, quando faz sentido, o nome do site, algo como Cursos de HTML para iniciantes | JL Code. Evite repetir o mesmo título em todas as páginas, encher de palavras-chave separadas por vírgulas ou escrever frases vagas como Página inicial. A meta description deve resumir em uma ou duas frases o que a pessoa encontrará, com linguagem natural e um convite honesto à leitura. Se ela estiver ausente ou fraca, o buscador monta o resumo sozinho a partir do texto da página, nem sempre com o trecho que você escolheria.",
"Outras metas têm funções específicas. A meta robots orienta os robôs de busca: index e follow são o comportamento padrão, enquanto noindex pede para a página não aparecer nos resultados, útil em páginas de agradecimento, áreas internas ou versões de teste. O link rel igual a canonical indica qual é o endereço oficial quando o mesmo conteúdo pode ser acessado por vários endereços, por exemplo com e sem parâmetros de campanha, evitando que o buscador trate as cópias como páginas concorrentes. Usar canonical ou noindex sem entender pode esconder páginas importantes, por isso são ferramentas de precisão, não de rotina.",
"Por fim, lembre que SEO básico de verdade começa no conteúdo: um único h1 claro, hierarquia de títulos coerente, texto que responde à dúvida de quem busca, imagens com alt descritivo e links internos com texto significativo. As metas organizam a apresentação desse conteúdo; elas não compensam uma página vazia ou confusa. Também não tente enganar o buscador com texto escondido ou repetições artificiais: além de não funcionar a longo prazo, isso pode gerar penalidades. Pense no head como a vitrine e no corpo da página como a loja: os dois precisam dizer a mesma verdade.",
],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Cursos de HTML para iniciantes | JL Code</title>
  <meta name="description" content="Aprenda HTML do zero com aulas práticas, exercícios e projetos. Comece hoje a construir suas primeiras páginas para a web.">
  <link rel="canonical" href="https://exemplo.com/cursos/html">
</head>
<body>
  <h1>Cursos de HTML para iniciantes</h1>
  <p>...</p>
</body>
</html>""",
"code_explanation": [
"`<title>Cursos de HTML para iniciantes | JL Code</title>` — título único e descritivo, que aparece na aba e como título clicável na busca.",
"`<meta name=\"description\" content=\"Aprenda HTML do zero...\">` — resumo de uma ou duas frases que costuma aparecer sob o título no resultado.",
"`<link rel=\"canonical\" href=\"https://exemplo.com/cursos/html\">` — declara o endereço oficial da página, reunindo variações do mesmo conteúdo.",
"`<meta name=\"viewport\" ...>` — garante que a página se adapte ao celular, fator que também influencia a experiência de quem chega pela busca.",
"`<h1>Cursos de HTML para iniciantes</h1>` — o título visível confirma o mesmo assunto prometido no title, sem contradição.",
],
"example2_title": "Aplicando numa página de uma confeitaria",
"example2_context": "Uma confeitaria artesanal tem uma página de encomendas que aparece na busca, mas com um resumo automático confuso, tirado do rodapé. A dona quer que o resultado mostre o que ela vende, a cidade atendida e como pedir.",
"code2": """<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Bolos artesanais sob encomenda em Campinas | Doce Lar</title>
  <meta name="description" content="Bolos artesanais sob encomenda em Campinas: aniversários, casamentos e cafés da tarde. Peça pelo formulário e receba em até 48 horas.">
  <link rel="canonical" href="https://docelar.exemplo.com/encomendas">
</head>""",
"example2_explanation": "O title combina o serviço, a cidade e o nome do negócio, que é exatamente como as pessoas costumam buscar. A description responde às três perguntas de quem lê o resultado: o que é, onde atende e qual é o próximo passo, com prazo concreto. O canonical fixa o endereço oficial da página de encomendas, mesmo que alguém compartilhe o link com parâmetros extras de divulgação.",
"hands_on": [
"Abra uma página que você já tenha feito e leia o title atual; reescreva-o para ser único, descritivo e com o nome do site no final.",
"Escreva uma meta description de até duas frases resumindo o conteúdo real da página, sem repetir o título palavra por palavra.",
"Confira se a página tem um único h1 e se ele combina com o assunto prometido no title; ajuste o que estiver divergente.",
"Pesquise no buscador um tema parecido com o da sua página e compare como os primeiros resultados apresentam título e resumo.",
"Crie uma página obrigado.html de confirmação de envio e adicione a meta robots com noindex, entendendo por que ela não deve aparecer na busca.",
"Adicione o link canonical com o endereço oficial da página principal e anote, num comentário, para que ele serve.",
],
"exercise": "Escreva o head completo de uma página de um curso de fotografia para iniciantes, contendo charset, viewport, title único com nome da escola, meta description de uma ou duas frases com benefício e chamada para ação, e canonical. O corpo deve ter um h1 coerente com o title.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Curso de fotografia para iniciantes | Escola Luz</title>
  <meta name="description" content="Aprenda fotografia do zero: exposição, composição e luz natural em aulas práticas. Inscreva-se e faça suas primeiras fotos com intenção.">
  <link rel="canonical" href="https://escolaluz.exemplo.com/curso-fotografia">
</head>
<body>
  <h1>Curso de fotografia para iniciantes</h1>
  <p>...</p>
</body>
</html>""",
"solution_explanation": "O title nomeia o curso e a escola, a description promete um benefício concreto e termina com uma chamada para ação, e o canonical fixa o endereço oficial. O h1 repete o assunto principal sem copiar o title inteiro, o que mantém coerência entre o que o buscador mostra e o que a pessoa encontra ao clicar. Nenhuma palavra é repetida artificialmente para tentar manipular o resultado.",
"challenge": "Pegue três páginas de um mesmo site fictício (início, cursos e contato) e escreva title e description únicos para cada uma, sem reutilizar frases. Depois, justifique em comentários como cada texto atende a uma intenção de busca diferente.",
"common_error": "Um erro clássico é usar o mesmo title e a mesma description em todas as páginas do site, geralmente copiando o head inteiro sem ajustar. O buscador passa a ver páginas indistinguíveis e a pessoa não sabe qual resultado abrir. Outro erro grave é colocar noindex ou um canonical apontando para outra página por engano, escondendo conteúdo importante da busca. Para diagnosticar, liste os títulos de todas as páginas e confira se cada um descreve aquela página específica.",
"quiz": [
{"question": "Qual é a função da meta description?", "answer": "Resumir a página em uma ou duas frases, texto que frequentemente aparece sob o título no resultado de busca.", "explanation": "Ela influencia o clique de quem lê o resultado, embora o buscador possa montar outro resumo em alguns casos."},
{"question": "Quando usar meta robots com noindex?", "answer": "Em páginas que não devem aparecer nos resultados, como confirmações de envio e áreas internas.", "explanation": "O noindex pede ao buscador que retire a página do índice, sem impedir o acesso direto pelo endereço."},
{"question": "Para que serve o link rel igual a canonical?", "answer": "Indicar o endereço oficial quando o mesmo conteúdo pode ser acessado por vários endereços.", "explanation": "Isso evita que cópias do mesmo conteúdo concorram entre si nos resultados."},
],
"summary": "Você aprendeu a escrever title e meta description únicos e honestos, a usar noindex apenas onde a página não deve aparecer e a declarar o endereço canônico. Também viu que SEO básico se apoia em conteúdo claro, com h1 coerente e texto que responde à busca. O head apresenta a página; o corpo precisa cumprir a promessa.",
"next_bridge": "Buscadores não são o único lugar onde sua página é apresentada: quando alguém compartilha o link numa rede social, quem monta o cartão de prévia são as metas Open Graph, tema da próxima aula.",
},
{
"number": 29,
"title": "Open Graph e compartilhamento social",
"objective": "Ao final desta aula, você saberá configurar as metas Open Graph e de cartão do Twitter/X para que, ao compartilhar um link, a prévia mostre título, descrição e imagem escolhidos por você, e não um recorte aleatório da página.",
"explanation": [
"Quando alguém cola o endereço da sua página numa rede social ou num aplicativo de mensagens, o serviço visita a página e monta um cartão de prévia com imagem, título e resumo. Quem controla esse cartão é o protocolo Open Graph, criado pelo Facebook e hoje adotado por praticamente todas as plataformas. Ele usa tags meta com o atributo property, como og:title, og:description, og:image e og:url, colocadas no head. Sem essas metas, a plataforma improvisa: pode pegar o primeiro título que encontrar, uma imagem qualquer do meio do texto ou nenhuma imagem, e o compartilhamento perde força.",
"As quatro metas essenciais são og:title, og:description, og:image e og:url, acompanhadas de og:type, que classifica o conteúdo como website, article, product e outros tipos. O og:title pode ser um pouco mais chamativo que o title da aba, mas deve continuar honesto sobre o conteúdo. A og:description resume em uma ou duas frases. A og:image precisa ser um endereço absoluto e completo, começando com https, porque a plataforma busca a imagem fora do contexto da sua página; caminho relativo costuma resultar em prévia sem imagem. Um tamanho comum e seguro é 1200 por 630 pixels, em JPG ou PNG.",
"O Twitter, hoje X, usa suas próprias metas com name começando por twitter:, como twitter:card, twitter:title e twitter:image. O valor summary_large_image no twitter:card pede o cartão com imagem grande. Na prática, muitas plataformas leem as metas Open Graph como reserva, mas declarar as do Twitter garante a apresentação desejada também lá. Vale ainda incluir og:image:alt, descrevendo a imagem de prévia para quem usa leitor de tela nas plataformas que repassam essa informação, e og:locale, indicando o idioma e a região, como pt_BR.",
"Um detalhe que pega muita gente: as plataformas guardam a prévia em cache. Se você corrigir a imagem ou o título depois de compartilhar, o cartão antigo pode continuar aparecendo por um tempo, e cada serviço tem sua ferramenta de depuração para forçar a releitura. Por isso, configure as metas antes de divulgar o link e teste a prévia colando o endereço num rascunho de postagem. Também mantenha coerência entre og:title, title e h1: prometer uma coisa no cartão e entregar outra na página quebra a confiança de quem clicou.",
],
"code": """<head>
  <meta charset="UTF-8">
  <title>Guia de HTML semântico | JL Code</title>
  <meta name="description" content="Entenda as tags semânticas do HTML e monte páginas mais claras para pessoas e buscadores.">
  <meta property="og:type" content="article">
  <meta property="og:title" content="Guia de HTML semântico: organize suas páginas">
  <meta property="og:description" content="Header, nav, main e article sem mistério: um guia prático com exemplos para quem está começando.">
  <meta property="og:image" content="https://exemplo.com/imagens/guia-html.jpg">
  <meta property="og:image:alt" content="Ilustração de uma página dividida em cabeçalho, menu e conteúdo">
  <meta property="og:url" content="https://exemplo.com/guia-html-semantico">
  <meta property="og:locale" content="pt_BR">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Guia de HTML semântico: organize suas páginas">
  <meta name="twitter:image" content="https://exemplo.com/imagens/guia-html.jpg">
</head>""",
"code_explanation": [
"`<meta property=\"og:type\" content=\"article\">` — classifica a página como artigo, ajudando a plataforma a tratar o cartão adequadamente.",
"`<meta property=\"og:title\" content=\"Guia de HTML semântico...\">` — título do cartão de compartilhamento, um pouco mais convidativo que o title da aba.",
"`<meta property=\"og:image\" content=\"https://exemplo.com/...\">` — imagem da prévia com endereço absoluto completo, requisito para a plataforma encontrá-la.",
"`<meta property=\"og:image:alt\" ...>` — descrição da imagem de prévia, repassada a tecnologias assistivas quando a plataforma oferece esse suporte.",
"`<meta property=\"og:url\" ...>` — endereço oficial da página, reunindo compartilhamentos feitos a partir de variações do link.",
"`<meta name=\"twitter:card\" content=\"summary_large_image\">` — pede o cartão com imagem grande no X, usando name em vez de property.",
],
"example2_title": "Aplicando numa página de uma feira de artesanato",
"example2_context": "A organização de uma feira de artesanato divulga a página do evento principalmente por mensagens e redes sociais. Sem metas de compartilhamento, a prévia mostrava o logotipo cortado e um trecho do rodapé; agora eles querem data, local e uma foto bonita da edição anterior.",
"code2": """<head>
  <title>Feira de Artesanato da Praça — 14 de junho</title>
  <meta property="og:type" content="website">
  <meta property="og:title" content="Feira de Artesanato da Praça: 14 de junho, das 9h às 17h">
  <meta property="og:description" content="Mais de 60 artesãos, comida de rua e música ao vivo na Praça Central. Entrada gratuita.">
  <meta property="og:image" content="https://feiradapraca.exemplo.com/fotos/edicao-passada.jpg">
  <meta property="og:url" content="https://feiradapraca.exemplo.com/">
  <meta name="twitter:card" content="summary_large_image">
</head>""",
"example2_explanation": "O og:title coloca data e horário logo no cartão, que é a informação que decide se a pessoa se interessa, enquanto a descrição resume atrações e gratuidade. A imagem é uma foto real da edição passada, em endereço absoluto, bem mais convidativa que um logotipo. Como é a página principal do evento, o og:type é website, e não article.",
"hands_on": [
"Crie a página compartilhar.html com title, meta description e um h1 sobre um tema à sua escolha.",
"Adicione og:type, og:title e og:description com textos pensados para quem vê o cartão fora de contexto.",
"Escolha uma imagem de 1200 por 630 pixels, hospede-a ou use um endereço público e declare og:image com o endereço completo.",
"Acrescente og:url, og:locale pt_BR e as metas twitter:card, twitter:title e twitter:image.",
"Publique a página ou use uma ferramenta de prévia de compartilhamento para conferir como o cartão aparece antes de divulgar.",
"Altere o og:title, compartilhe novamente num rascunho e observe o efeito do cache da plataforma sobre a prévia antiga.",
],
"exercise": "Configure o head de uma página de receita de bolo de cenoura para compartilhamento: title, description, metas Open Graph completas com imagem absoluta e texto alternativo da imagem, e cartão do Twitter com imagem grande. Os textos devem mencionar o tempo de preparo.",
"solution_code": """<head>
  <meta charset="UTF-8">
  <title>Bolo de cenoura com cobertura | Receitas da Vó</title>
  <meta name="description" content="Bolo de cenoura fofinho com cobertura de chocolate, pronto em 50 minutos.">
  <meta property="og:type" content="article">
  <meta property="og:title" content="Bolo de cenoura com cobertura em 50 minutos">
  <meta property="og:description" content="Receita simples, com ingredientes de casa e cobertura brilhante de chocolate.">
  <meta property="og:image" content="https://receitasdavo.exemplo.com/fotos/bolo-cenoura.jpg">
  <meta property="og:image:alt" content="Fatia de bolo de cenoura com cobertura de chocolate escorrendo">
  <meta property="og:url" content="https://receitasdavo.exemplo.com/bolo-de-cenoura">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="Bolo de cenoura com cobertura em 50 minutos">
  <meta name="twitter:image" content="https://receitasdavo.exemplo.com/fotos/bolo-cenoura.jpg">
</head>""",
"solution_explanation": "A solução mantém coerência entre title, description e metas sociais, mas adapta cada texto ao seu contexto: o cartão destaca o tempo de preparo, que é o argumento de clique. A imagem usa endereço absoluto e traz og:image:alt descritivo. O twitter:card com summary_large_image garante a foto em destaque também no X, reaproveitando o mesmo título e a mesma imagem.",
"challenge": "Crie duas páginas, uma de artigo e uma de produto, e ajuste o og:type de cada uma, pesquisando quais propriedades extras cada tipo aceita, como article:published_time para artigos. Documente as escolhas em comentários no head.",
"common_error": "O erro mais comum é declarar og:image com caminho relativo, como imagens/foto.jpg: a plataforma não sabe a partir de onde resolver esse caminho e a prévia sai sem imagem. Outro erro frequente é usar imagem muito pequena ou em formato não aceito, fazendo a plataforma descartá-la. Para diagnosticar, confira se o endereço da imagem abre sozinho no navegador e use a ferramenta de depuração de compartilhamento da plataforma para ver o que ela leu da sua página.",
"quiz": [
{"question": "Por que og:image deve ter endereço absoluto?", "answer": "Porque a plataforma busca a imagem fora do contexto da página e precisa do endereço completo.", "explanation": "Caminhos relativos costumam resultar em cartão sem imagem."},
{"question": "Qual a diferença entre as metas Open Graph e as do Twitter?", "answer": "Open Graph usa property começando com og:; o Twitter usa name começando com twitter:.", "explanation": "Declarar as duas garante boa apresentação nas diferentes plataformas."},
{"question": "Por que a prévia antiga pode continuar aparecendo após corrigir as metas?", "answer": "Porque as plataformas guardam o cartão em cache por um tempo.", "explanation": "Ferramentas de depuração de cada serviço permitem forçar a releitura da página."},
],
"summary": "Você aprendeu a controlar o cartão de compartilhamento com og:title, og:description, og:image absoluta, og:url e og:type, além das metas twitter: para o X. Viu também a importância do og:image:alt, do tamanho adequado da imagem e do cache das plataformas. Configurar antes de divulgar evita prévias improvisadas.",
"next_bridge": "Outro detalhe pequeno que aparece em todo lugar é o ícone do site na aba do navegador e nos favoritos. Na próxima aula, você criará o favicon e os ícones para diferentes dispositivos.",
},
{
"number": 30,
"title": "Favicon e ícones do site",
"objective": "Ao final desta aula, você saberá adicionar um favicon ao site com link rel igual a icon, oferecer tamanhos e formatos diferentes, incluindo SVG e ícone para tela inicial do celular, e declarar a cor do tema do navegador.",
"explanation": [
"O favicon é o pequeno ícone que aparece na aba do navegador, nos favoritos, no histórico e, às vezes, ao lado do site nos resultados de busca. Ele parece um detalhe, mas cumpre uma função prática: quando a pessoa tem muitas abas abertas, é pelo ícone que ela encontra a sua página. Um site sem favicon mostra um ícone genérico do navegador, o que passa impressão de descuido. A declaração é feita no head com a tag link, usando rel igual a icon, o endereço do arquivo no href e, opcionalmente, o tipo no atributo type.",
"Historicamente, o formato padrão era o ICO, um arquivo que guarda vários tamanhos dentro dele. Hoje os navegadores aceitam PNG e, cada vez mais, SVG, que tem a vantagem de ser um desenho vetorial leve e nítido em qualquer tamanho. Uma combinação segura é declarar um SVG para navegadores modernos, um PNG de 32 por 32 ou 48 por 48 pixels como reserva e, se quiser compatibilidade máxima, um favicon.ico na raiz do site, que alguns navegadores e serviços procuram automaticamente mesmo sem declaração.",
"Celulares e tablets pedem um ícone maior para quando a pessoa adiciona o site à tela inicial. Para aparelhos da Apple, usa-se rel igual a apple-touch-icon, geralmente com uma imagem PNG de 180 por 180 pixels, sem transparência, porque o sistema aplica cantos arredondados sobre ela. Para o ecossistema Android e para sites instaláveis, os ícones maiores, como 192 e 512 pixels, são declarados num arquivo de manifesto, tema que você verá mais adiante; mesmo assim, já vale preparar a arte nesses tamanhos desde o início.",
"Ao desenhar o ícone, pense pequeno: formas simples, contraste forte e, no máximo, uma ou duas letras funcionam bem em 16 pixels; detalhes finos viram uma mancha. Teste o ícone reduzido antes de aprovar a arte. Por fim, a meta theme-color permite pintar a barra do navegador móvel com a cor da sua marca, combinando com o ícone. Como o favicon fica guardado em cache com teimosia, ao trocar o ícone pode ser preciso mudar o nome do arquivo ou acrescentar uma versão no endereço para forçar a atualização.",
],
"code": """<head>
  <meta charset="UTF-8">
  <title>JL Code — Cursos de programação</title>
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="apple-touch-icon" href="/icone-180.png">
  <meta name="theme-color" content="#1d4ed8">
</head>""",
"code_explanation": [
"`<link rel=\"icon\" href=\"/favicon.svg\" type=\"image/svg+xml\">` — ícone vetorial para navegadores modernos, nítido em qualquer tamanho e geralmente bem leve.",
"`<link rel=\"icon\" href=\"/favicon-32.png\" sizes=\"32x32\" type=\"image/png\">` — versão em PNG para quem não aceita SVG, com o tamanho declarado no sizes.",
"`<link rel=\"icon\" href=\"/favicon.ico\" sizes=\"any\">` — o formato clássico, mantido como reserva ampla de compatibilidade.",
"`<link rel=\"apple-touch-icon\" href=\"/icone-180.png\">` — ícone maior usado quando o site é salvo na tela inicial de iPhone e iPad.",
"`<meta name=\"theme-color\" content=\"#1d4ed8\">` — cor da barra do navegador móvel, combinando a interface com a identidade do site.",
],
"example2_title": "Aplicando numa página de uma floricultura",
"example2_context": "Uma floricultura quer que suas abas sejam reconhecidas entre as muitas que as clientes abrem pesquisando arranjos. A marca é uma tulipa simples, que funciona bem mesmo bem pequena, e a cor principal é um verde-folha.",
"code2": """<head>
  <title>Floricultura Tulipa — Arranjos e buquês</title>
  <link rel="icon" href="/icones/tulipa.svg" type="image/svg+xml">
  <link rel="icon" href="/icones/tulipa-48.png" sizes="48x48" type="image/png">
  <link rel="apple-touch-icon" href="/icones/tulipa-180.png">
  <meta name="theme-color" content="#2e7d32">
</head>""",
"example2_explanation": "A tulipa é uma forma única e reconhecível, ideal para tamanhos pequenos, e o SVG garante nitidez em telas de alta resolução. O PNG de 48 pixels cobre navegadores sem suporte a SVG e também serve para atalhos. O apple-touch-icon prepara a loja para clientes que salvam o site na tela inicial, e o theme-color verde amarra a experiência no celular.",
"hands_on": [
"Crie um desenho simples num editor de imagens ou escreva um SVG com uma letra grande dentro de um círculo colorido.",
"Salve o arquivo como favicon.svg na mesma pasta da sua página e declare-o com link rel igual a icon.",
"Abra a página no navegador e confira o ícone na aba; se não aparecer, recarregue forçando a atualização e confira o caminho do arquivo.",
"Exporte ou crie uma versão PNG de 32 por 32 pixels e adicione a segunda declaração com sizes e type corretos.",
"Reduza a janela e abra várias abas para testar se o ícone continua reconhecível em tamanho pequeno.",
"Adicione a meta theme-color com a cor principal do seu desenho e, se possível, abra a página no celular para ver o efeito.",
],
"exercise": "Monte o head de uma página de uma padaria chamada Pão Dourado, com favicon em SVG, reserva em PNG de 32 pixels, apple-touch-icon e theme-color em tom dourado. Em comentários, explique a função de cada linha.",
"solution_code": """<head>
  <meta charset="UTF-8">
  <title>Padaria Pão Dourado — Fornadas toda manhã</title>
  <!-- Ícone vetorial, nítido em qualquer tamanho -->
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <!-- Reserva em PNG para navegadores sem suporte a SVG -->
  <link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
  <!-- Ícone da tela inicial em aparelhos Apple -->
  <link rel="apple-touch-icon" href="/icone-180.png">
  <!-- Cor da barra do navegador móvel -->
  <meta name="theme-color" content="#b45309">
</head>""",
"solution_explanation": "A solução cobre as três frentes: navegadores modernos com SVG, compatibilidade com PNG e tela inicial da Apple com o ícone de 180 pixels. O theme-color dourado reforça a identidade no celular. Os comentários registram a função de cada declaração, o que ajuda quem for manter o site e evita que alguém apague uma linha achando que é repetição.",
"challenge": "Crie uma versão do favicon que muda conforme o tema claro ou escuro do sistema, usando media queries dentro do próprio SVG, e teste alternando o tema do seu aparelho ou navegador.",
"common_error": "O erro mais comum é declarar o favicon com caminho errado ou esquecer de enviar o arquivo para o servidor, gerando um erro 404 silencioso e o ícone genérico na aba. Outro problema frequente é trocar o ícone e ele não atualizar por causa do cache: o navegador guarda o favicon antigo por muito tempo. Para diagnosticar, abra o endereço do ícone diretamente numa aba; para forçar a troca, renomeie o arquivo ou acrescente uma versão, como favicon.svg?v=2.",
"quiz": [
{"question": "Qual tag declara o favicon de um site?", "answer": "A tag link com rel igual a icon, colocada no head.", "explanation": "O href aponta para o arquivo e o type indica o formato, como image/svg+xml ou image/png."},
{"question": "Por que oferecer SVG e PNG ao mesmo tempo?", "answer": "O SVG é leve e nítido nos navegadores modernos; o PNG garante compatibilidade com os demais.", "explanation": "Cada navegador escolhe o formato que entende, a partir das declarações no head."},
{"question": "Para que serve o apple-touch-icon?", "answer": "É o ícone usado quando o site é adicionado à tela inicial de iPhone e iPad.", "explanation": "Ele costuma ser um PNG de 180 por 180 pixels, sem transparência."},
],
"summary": "Você aprendeu a declarar o favicon com link rel igual a icon, combinando SVG, PNG e ICO para cobrir todos os navegadores. Viu o papel do apple-touch-icon na tela inicial e da meta theme-color na barra do navegador móvel. Ícone simples e contrastante funciona melhor nos tamanhos pequenos das abas.",
"next_bridge": "Continuando nos detalhes do documento que afetam a experiência sem aparecer na tela, a próxima aula trata do atributo lang: declarar o idioma da página ajuda leitores de tela, buscadores e tradutores automáticos.",
},
{
"number": 31,
"title": "Idioma da página e atributo lang",
"objective": "Ao final desta aula, você saberá declarar o idioma principal da página com o atributo lang, marcar trechos em outros idiomas, escolher códigos de idioma corretos como pt-BR e entender o impacto disso em acessibilidade e busca.",
"explanation": [
"O atributo lang declara em que idioma um conteúdo está escrito. Na prática, ele aparece primeiro na tag html, indicando o idioma principal da página, como lang igual a pt-BR para português do Brasil. Essa declaração parece burocrática, mas tem efeito direto: leitores de tela usam o idioma para escolher a voz e a pronúncia corretas. Uma página em português lida com voz em inglês vira uma sequência de sons incompreensíveis para quem depende do leitor de tela, mesmo que todo o restante da acessibilidade esteja perfeito.",
"Os valores do lang seguem um padrão internacional de códigos de idioma. A primeira parte é o idioma, com duas letras, como pt para português, en para inglês e es para espanhol. A segunda parte, opcional e separada por hífen, indica a região: pt-BR para Brasil, pt-PT para Portugal, en-US para Estados Unidos e en-GB para Reino Unido. Usar a região quando ela importa ajuda buscadores a mostrar a página para o público certo e permite ajustes de pronúncia e de convenções. Evite inventar códigos ou usar nomes por extenso, como portugues, que os programas não reconhecem.",
"Quando um trecho da página está em outro idioma, marque esse trecho com o lang no elemento correspondente: uma citação em inglês dentro de um texto em português, por exemplo, deve ficar num blockquote com lang igual a en. O mesmo vale para nomes de obras, termos técnicos longos e menus de troca de idioma, onde cada opção deve declarar o próprio idioma. Já palavras estrangeiras já incorporadas ao uso comum, como site ou mouse, não precisam de marcação. A regra prática é: se a pronúncia correta depende de saber o idioma, declare.",
"Além dos leitores de tela, o lang influencia a hifenização automática de palavras no fim da linha, a escolha de fontes para certos caracteres, a correção ortográfica nos campos de formulário e as sugestões de tradução do navegador, que decidem oferecer tradução com base no idioma declarado. Declarar errado é pior do que não declarar em alguns casos, porque induz as ferramentas ao erro com confiança. Por isso, ao reaproveitar um modelo pronto em inglês, um dos primeiros ajustes deve ser trocar o lang para o idioma real do seu conteúdo.",
],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Provérbios em vários idiomas</title>
</head>
<body>
  <h1>Provérbios pelo mundo</h1>
  <p>Em português, dizemos que quem espera sempre alcança.</p>
  <blockquote lang="en">
    <p>Good things come to those who wait.</p>
  </blockquote>
  <blockquote lang="es">
    <p>La paciencia es la madre de la ciencia.</p>
  </blockquote>
  <nav aria-label="Idiomas">
    <a href="/pt/" lang="pt-BR" hreflang="pt-BR">Português</a>
    <a href="/en/" lang="en" hreflang="en">English</a>
    <a href="/es/" lang="es" hreflang="es">Español</a>
  </nav>
</body>
</html>""",
"code_explanation": [
"`<html lang=\"pt-BR\">` — declara português do Brasil como idioma principal de todo o documento.",
"`<blockquote lang=\"en\">` — marca a citação em inglês, para o leitor de tela trocar a pronúncia só naquele trecho.",
"`<blockquote lang=\"es\">` — o mesmo cuidado para a citação em espanhol, com o código de duas letras do idioma.",
"`<a href=\"/en/\" lang=\"en\" hreflang=\"en\">English</a>` — o lang descreve o texto do link e o hreflang indica o idioma da página de destino.",
"`<nav aria-label=\"Idiomas\">` — identifica a navegação de idiomas para quem navega por regiões da página.",
],
"example2_title": "Aplicando numa página de uma pousada",
"example2_context": "Uma pousada recebe hóspedes brasileiros e estrangeiros e mantém a página principal em português, com um resumo em inglês para visitantes. A equipe quer que leitores de tela e tradutores automáticos tratem cada parte no idioma certo.",
"code2": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Pousada Serra Verde — Hospedagem na montanha</title>
</head>
<body>
  <h1>Bem-vindo à Pousada Serra Verde</h1>
  <p>Quartos aconchegantes, café da manhã caseiro e trilhas guiadas.</p>
  <section lang="en">
    <h2>Welcome</h2>
    <p>Cozy rooms, homemade breakfast and guided hiking trails.</p>
  </section>
</body>
</html>""",
"example2_explanation": "O documento declara pt-BR como idioma principal, e apenas a seção em inglês recebe lang igual a en, sem precisar repetir a marcação em cada parágrafo. Assim, o leitor de tela muda a voz ao entrar na seção e volta ao português ao sair. O navegador também entende que a página é majoritariamente em português e só oferece tradução para quem usa outro idioma.",
"hands_on": [
"Abra uma página sua e confira se a tag html tem o atributo lang; se estiver em inglês ou ausente, corrija para pt-BR.",
"Adicione um parágrafo com uma frase famosa em inglês e envolva-o num elemento com lang igual a en.",
"Se tiver um leitor de tela disponível, ouça a diferença de pronúncia com e sem a marcação de idioma no trecho.",
"Crie um pequeno menu de idiomas com links para versões fictícias, marcando lang e hreflang em cada link.",
"Verifique no código-fonte de um site que você admira qual lang ele declara e se a região está especificada.",
"Troque temporariamente o lang da página para en, recarregue e observe se o navegador oferece tradução do seu texto em português.",
],
"exercise": "Crie uma página em português sobre um filme, contendo o título original em inglês marcado corretamente, uma citação de crítica em espanhol e um menu de idiomas com três opções marcadas com lang e hreflang. O idioma principal deve ser português do Brasil.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Resenha: A Viagem de Chihiro</title>
</head>
<body>
  <h1>A Viagem de Chihiro</h1>
  <p>O título em inglês é <span lang="en">Spirited Away</span>,
     lançado em 2001.</p>
  <blockquote lang="es">
    <p>Una obra maestra de la animación.</p>
  </blockquote>
  <nav aria-label="Idiomas">
    <a href="/pt/" lang="pt-BR" hreflang="pt-BR">Português</a>
    <a href="/en/" lang="en" hreflang="en">English</a>
    <a href="/es/" lang="es" hreflang="es">Español</a>
  </nav>
</body>
</html>""",
"solution_explanation": "O documento declara pt-BR e cada trecho estrangeiro carrega o próprio lang: o span para o título em inglês dentro da frase e o blockquote para a citação em espanhol. No menu, cada link declara o idioma do seu texto e o hreflang da página de destino, o que ajuda tanto pessoas quanto buscadores a escolher a versão certa.",
"challenge": "Pesquise os códigos de idioma para francês do Canadá, chinês simplificado e árabe, monte uma lista de saudações nesses idiomas com o lang correto em cada item e anote como se escreve a direção do texto árabe, que você estudará mais adiante.",
"common_error": "O erro mais comum é copiar um modelo pronto e deixar lang igual a en numa página inteira em português. O resultado é leitor de tela pronunciando tudo com voz inglesa, navegador oferecendo tradução desnecessária e buscador confuso sobre o público da página. Outro erro é escrever o código com underline, como pt_BR, em vez de hífen: o formato correto é pt-BR. Para diagnosticar, basta olhar a primeira tag do documento e conferir idioma e separador.",
"quiz": [
{"question": "Onde o idioma principal da página deve ser declarado?", "answer": "No atributo lang da tag html, por exemplo lang igual a pt-BR.", "explanation": "Essa declaração vale para todo o documento e orienta leitores de tela, buscadores e tradutores."},
{"question": "Como marcar uma citação em inglês dentro de uma página em português?", "answer": "Colocando lang igual a en no elemento que contém a citação.", "explanation": "Assim o leitor de tela troca a pronúncia apenas naquele trecho."},
{"question": "Qual é o formato correto do código para português do Brasil?", "answer": "pt-BR, com hífen separando idioma e região.", "explanation": "O padrão usa hífen; pt_BR com underline não é reconhecido corretamente."},
],
"summary": "Você aprendeu a declarar o idioma principal com lang na tag html, a usar códigos como pt-BR e en, e a marcar trechos em outros idiomas no próprio elemento. Também viu a diferença entre lang e hreflang nos links de troca de idioma. Essa declaração simples tem impacto grande em acessibilidade e descoberta da página.",
"next_bridge": "Falando de texto bem representado, a próxima aula mostra como escrever caracteres especiais, como símbolos, moedas e sinais que têm significado no próprio HTML, usando entidades.",
},
{
"number": 32,
"title": "Entidades HTML e caracteres especiais",
"objective": "Ao final desta aula, você saberá escrever caracteres que têm significado especial no HTML, como menor que, maior que e o E comercial, usando entidades nomeadas e numéricas, além de símbolos úteis como ©, ®, moedas e espaços que não quebram.",
"explanation": [
"Alguns caracteres são a própria matéria-prima do HTML: o sinal de menor que abre tags, o de maior que fecha, e o E comercial inicia referências especiais. Se você escrever esses sinais diretamente no texto, o navegador pode interpretá-los como código e o resultado sai quebrado ou some da página. A solução são as entidades, sequências que representam um caractere de forma segura, começando com E comercial e terminando com ponto e vírgula, como &lt; para o sinal de menor que, &gt; para o maior que e &amp; para o próprio E comercial.",
"Existem entidades com nome, fáceis de lembrar, e entidades numéricas, que usam o código do caractere no padrão Unicode, como &#169; para o símbolo de direitos autorais. As nomeadas mais úteis no dia a dia incluem &copy; para ©, &reg; para ®, &trade; para ™, &hellip; para reticências, &mdash; para o travessão e &nbsp; para o espaço que não quebra. Este último impede que duas palavras se separem no fim da linha, o que é útil entre um número e sua unidade, como 10&nbsp;kg, mas não deve ser usado para forçar espaçamentos de layout, função que pertence ao CSS.",
"Com o documento declarado em UTF-8, que é o padrão atual, você pode digitar diretamente quase todos os caracteres acentuados e símbolos comuns, como ç, ã, € e ★, sem precisar de entidades. As entidades continuam indispensáveis para os caracteres reservados da sintaxe e úteis quando o caractere é difícil de digitar ou de reconhecer no código-fonte. Dentro de atributos, as aspas também merecem cuidado: se o valor do atributo usa aspas duplas, uma aspa dupla no meio do texto deve virar &quot; para não encerrar o atributo antes da hora.",
"Um cuidado prático é não escapar duas vezes. Se o texto já contém &amp; e você o processa de novo, o resultado vira &amp;amp;, que aparece na página como o texto literal &amp;, feio e confuso. Isso acontece muito ao copiar trechos de tutoriais ou ao colar código dentro de código. Ao mostrar exemplos de HTML dentro da própria página, como num blog de programação, escape todos os sinais de menor e maior do exemplo; caso contrário, o navegador tentará executar o exemplo em vez de mostrá-lo.",
],
"code": """<p>Para criar um parágrafo, use a tag &lt;p&gt; e feche com &lt;/p&gt;.</p>
<p>A condição é verdadeira quando a idade é &gt;= 18 &amp;&amp; tem documento.</p>
<p>Preço: R$&nbsp;49,90 — ou 3x de R$&nbsp;16,63 sem juros&hellip;</p>
<footer>
  <p>&copy; 2026 JL Code. Todos os direitos reservados.</p>
  <p>Marca registrada &reg; e símbolo de marca &trade; aparecem assim.</p>
</footer>""",
"code_explanation": [
"`&lt;p&gt;` — mostra o texto da tag parágrafo na página, em vez de criar um parágrafo de verdade.",
"`&gt;= 18 &amp;&amp;` — representa maior ou igual e o operador lógico E, sem confundir o navegador.",
"`R$&nbsp;49,90` — o espaço que não quebra mantém o símbolo da moeda colado ao valor, mesmo no fim da linha.",
"`&hellip;` — reticências num único caractere, com espaçamento tipográfico correto.",
"`&copy; 2026` — símbolo de direitos autorais, muito usado em rodapés.",
"`&reg;` e `&trade;` — símbolos de marca registrada e de marca comercial, escritos por entidade nomeada.",
],
"example2_title": "Aplicando numa página de uma papelaria",
"example2_context": "A página de promoções de uma papelaria precisa mostrar preços com moeda, medidas de papel e uma observação sobre tamanhos menores e maiores, sem que os sinais quebrem o código nem separem número e unidade.",
"code2": """<section>
  <h2>Promoções da semana</h2>
  <ul>
    <li>Caderno pautado 200&nbsp;folhas — R$&nbsp;24,90</li>
    <li>Papel sulfite A4, pacote com 500&nbsp;folhas — R$&nbsp;31,50</li>
    <li>Pastas para documentos &lt; 30&nbsp;cm — a partir de R$&nbsp;9,90</li>
  </ul>
  <p>Valores válidos enquanto durarem os estoques&hellip;</p>
</section>""",
"example2_explanation": "O espaço que não quebra aparece entre número e unidade e entre moeda e valor, garantindo que nenhum preço se parta no fim da linha em telas estreitas. O sinal de menor que, na descrição das pastas, é escrito como entidade para o navegador não tentar abrir uma tag. As reticências fecham o aviso com um único caractere tipográfico.",
"hands_on": [
"Crie a página entidades.html e escreva um parágrafo explicando como se usa a tag de título, mostrando as tags como texto com entidades.",
"Adicione uma linha com uma comparação matemática usando os sinais de menor e maior escapados.",
"Escreva um preço com R$ e espaço que não quebra, depois estreite a janela do navegador e observe que moeda e valor não se separam.",
"Coloque no rodapé o símbolo de direitos autorais com o ano atual usando a entidade correspondente.",
"Teste escrever o E comercial solto no texto e depois escapado, comparando o que o navegador mostra e o que o validador reclama.",
"Experimente uma entidade numérica, como a do coração, e confira o símbolo exibido na página.",
],
"exercise": "Crie um bloco de informações de uma loja contendo: preço de um produto com moeda e espaço que não quebra, uma frase com o sinal de menor que indicando peso, o símbolo de marca registrada após o nome da loja e um rodapé com direitos autorais e o ano.",
"solution_code": """<section>
  <h2>Loja Central&reg;</h2>
  <p>Mochila escolar por apenas R$&nbsp;119,90.</p>
  <p>Pesa menos de &lt; 1&nbsp;kg, ideal para o dia a dia.</p>
</section>
<footer>
  <p>&copy; 2026 Loja Central. Todos os direitos reservados.</p>
</footer>""",
"solution_explanation": "A solução usa &reg; junto ao nome da loja, &nbsp; para manter moeda, valor, número e unidade sempre juntos, e &lt; para o sinal de menor que não ser interpretado como abertura de tag. O rodapé fecha com &copy; e o ano. Todos os caracteres especiais estão escapados de forma legível no código-fonte.",
"challenge": "Monte uma pequena tabela de referência com dez entidades úteis para textos em português, incluindo aspas tipográficas, travessão e símbolos de moeda, mostrando o código e o resultado lado a lado. Lembre de escapar o E comercial ao mostrar o código das entidades.",
"common_error": "O erro mais comum é escrever o sinal de menor que diretamente no texto, como em promoção para menores de 18 anos usando o símbolo, fazendo o navegador tentar interpretar o que vem depois como uma tag e engolir parte da frase. Outro erro é escapar duas vezes ao copiar exemplos, gerando textos como &amp;lt; visíveis na página. Para diagnosticar, compare o código-fonte com o que aparece na tela: se sumiu um trecho após um sinal, provavelmente faltou escapar.",
"quiz": [
{"question": "Como escrever o sinal de menor que num texto HTML?", "answer": "Usando a entidade &lt;.", "explanation": "O sinal direto inicia uma tag; a entidade o exibe como caractere comum."},
{"question": "Para que serve a entidade &nbsp;?", "answer": "Criar um espaço que não quebra, mantendo palavras ou número e unidade na mesma linha.", "explanation": "Ela não deve ser usada para criar espaçamentos de layout, que são função do CSS."},
{"question": "Com UTF-8 declarado, ainda precisamos de entidades?", "answer": "Sim, para os caracteres reservados da sintaxe, como menor que, maior que e E comercial.", "explanation": "Acentos e símbolos comuns podem ser digitados diretamente, mas os reservados precisam de escape."},
],
"summary": "Você aprendeu a escapar os caracteres reservados com &lt;, &gt; e &amp;, a usar entidades nomeadas como &copy; e &nbsp; e a reconhecer entidades numéricas. Também viu que UTF-8 dispensa entidades para acentos, mas não para a sintaxe. Escapar uma única vez, no lugar certo, mantém texto e código em harmonia.",
"next_bridge": "Código legível também se faz com anotações para quem mantém a página. Na próxima aula, você aprenderá a usar comentários HTML e a organizar o código para facilitar a manutenção.",
},
{
"number": 33,
"title": "Comentários e organização do código",
"objective": "Ao final desta aula, você saberá escrever comentários HTML para documentar trechos da página, organizar o código com indentação e seções claras, e decidir o que comentar sem expor informações sensíveis nem poluir o arquivo.",
"explanation": [
"Comentários em HTML são anotações que ficam no código-fonte, mas não aparecem na página exibida. Eles começam com menor que, exclamação e dois hífens, e terminam com dois hífens e maior que. Servem para explicar por que um trecho existe, marcar onde começa e termina uma seção longa, deixar lembretes de tarefas e registrar decisões que não são óbvias olhando só as tags. Um bom comentário responde à pergunta por quê, e não repete o que o código já diz: escrever comentário de fechamento de div ao lado de uma div não ajuda ninguém.",
"Organização visual do código é a outra metade da manutenção. Indentar os elementos filhos com dois ou quatro espaços mostra a hierarquia de relance: quem está dentro de quem. Quebrar linhas longas de atributos, manter uma ordem consistente nos atributos e separar as grandes seções da página com linhas em branco transforma um arquivo assustador num documento navegável. Ferramentas de formatação automática fazem esse trabalho por você, mas entender o padrão ajuda a ler código de outras pessoas e a perceber quando uma tag foi fechada no lugar errado.",
"Comentar código para desativá-lo temporariamente é um recurso útil durante testes: você envolve um trecho em comentário, recarrega a página e vê o efeito sem apagar nada. Mas isso deve ser temporário. Código comentado esquecido no arquivo confunde quem vem depois, aumenta o tamanho da página enviada ao navegador e pode revelar trechos antigos que já não deveriam existir. Se um trecho não é mais necessário, apague: o histórico de versões, como o Git, guarda o passado melhor do que comentários.",
"Por fim, um alerta de segurança e de privacidade: comentários são enviados ao navegador de qualquer visitante, e basta ver o código-fonte para lê-los. Nunca coloque senhas, chaves de acesso, dados pessoais, endereços internos ou comentários depreciativos sobre clientes e colegas dentro de comentários HTML. Trate o código-fonte como um documento público, porque ele é. Comentários bons falam do código e das decisões técnicas, com linguagem profissional, pensando em quem vai manter a página daqui a seis meses, que muitas vezes é você mesmo.",
],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Página organizada</title>
</head>
<body>
  <!-- Cabeçalho principal: aparece em todas as páginas do site -->
  <header>
    <p class="logo">Minha Loja</p>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/">Início</a></li>
        <li><a href="/produtos">Produtos</a></li>
      </ul>
    </nav>
  </header>

  <!-- Conteúdo desta página: vitrine de produtos em destaque -->
  <main>
    <h1>Produtos em destaque</h1>
    <!-- TODO: trocar os produtos fixos pela lista vinda do cadastro -->
    <p>Em breve, novidades aqui.</p>
  </main>
</body>
</html>""",
"code_explanation": [
"`<!-- Cabeçalho principal: aparece em todas as páginas do site -->` — comentário que explica a função e o alcance da seção, informação que as tags sozinhas não dão.",
"`<nav aria-label=\"Principal\">` — a indentação mostra que a navegação está dentro do header, e a lista dentro da navegação.",
"`<!-- Conteúdo desta página: vitrine de produtos em destaque -->` — marca o início do conteúdo específico, separando-o do cabeçalho repetido.",
"`<!-- TODO: trocar os produtos fixos pela lista vinda do cadastro -->` — lembrete de tarefa futura, fácil de encontrar com uma busca por TODO no arquivo.",
"A linha em branco entre header e main — respiro visual que separa as grandes seções e facilita a leitura do arquivo.",
],
"example2_title": "Aplicando numa página de um restaurante",
"example2_context": "O site de um restaurante muda o cardápio toda semana, e quem atualiza a página nem sempre é a mesma pessoa. Comentários bem colocados indicam onde mexer, o que não apagar e quais preços precisam de revisão.",
"code2": """<main>
  <h1>Cardápio da semana</h1>

  <!-- ATUALIZAR toda segunda: pratos e preços abaixo -->
  <section>
    <h2>Pratos principais</h2>
    <ul>
      <li>Moqueca de peixe — R$ 68</li>
      <li>Risoto de cogumelos — R$ 54</li>
    </ul>
  </section>

  <!-- Não remover: exigência de informação ao consumidor -->
  <p>Informamos sobre alergênicos no balcão. Pergunte à nossa equipe.</p>
</main>""",
"example2_explanation": "O comentário de atualização diz quando e o que mexer, transformando a manutenção semanal numa tarefa guiada. Já o aviso sobre o parágrafo de alergênicos explica por que aquele texto existe e não deve ser apagado numa limpeza apressada. São comentários sobre decisões e rotinas, não sobre o óbvio, e é isso que os torna valiosos.",
"hands_on": [
"Abra uma página sua com várias seções e adicione um comentário antes de cada grande bloco, explicando sua função.",
"Reindente o código manualmente, alinhando os filhos dois espaços à direita dos pais, e compare a leitura antes e depois.",
"Comente temporariamente um trecho da página, recarregue no navegador e confirme que ele sumiu da tela, mas continua no arquivo.",
"Descomente o trecho e, em vez de deixar código morto, apague de vez um elemento que você não usa mais.",
"Adicione um comentário TODO com uma melhoria que você quer fazer e depois busque por TODO no editor para encontrá-lo.",
"Leia todos os comentários do arquivo e remova os que apenas repetem o que as tags já dizem.",
],
"exercise": "Reescreva um trecho desorganizado de página de contato, com indentação correta, comentários de seção que expliquem decisões e um TODO realista. O trecho deve ter header, main com formulário simples e footer.",
"solution_code": """<body>
  <!-- Cabeçalho padrão do site -->
  <header>
    <p class="logo">Clínica Vida</p>
  </header>

  <!-- Conteúdo: formulário de contato -->
  <main>
    <h1>Fale conosco</h1>
    <!-- TODO: ligar o formulário ao serviço de e-mail -->
    <form>
      <label for="nome">Nome</label>
      <input id="nome" name="nome" type="text">
      <button type="submit">Enviar</button>
    </form>
  </main>

  <!-- Rodapé padrão do site -->
  <footer>
    <p>Clínica Vida — atendimento de segunda a sábado.</p>
  </footer>
</body>""",
"solution_explanation": "A indentação revela a hierarquia: formulário dentro de main, campos dentro do formulário. Os comentários marcam as seções padrão e a específica, e o TODO registra a pendência real de ligar o envio. Nenhum comentário repete o óbvio nem expõe informação sensível, e o arquivo pode ser entendido por outra pessoa em poucos segundos.",
"challenge": "Pegue uma página antiga sua, sem comentários e mal indentada, e faça uma faxina completa: formate, comente as decisões, apague código morto e liste num comentário inicial do arquivo o que mudou e por quê, como um mini histórico.",
"common_error": "Um erro comum é aninhar comentários ou deixar um comentário sem fechamento: tudo o que vem depois dele some da página, porque o navegador continua esperando o fim do comentário. Outro erro é usar dois hífens seguidos dentro do texto do comentário, o que pode encerrá-lo antes da hora. Para diagnosticar uma página que sumiu pela metade, procure no código-fonte o último comentário aberto e confira se ele foi fechado corretamente.",
"quiz": [
{"question": "Como se escreve um comentário em HTML?", "answer": "Entre menor que, exclamação e dois hífens, no início, e dois hífens e maior que, no fim.", "explanation": "O conteúdo do comentário não aparece na página, mas fica visível no código-fonte."},
{"question": "O que um bom comentário deve explicar?", "answer": "O porquê de um trecho existir ou de uma decisão ter sido tomada.", "explanation": "Repetir o que as tags já dizem não ajuda quem mantém o código."},
{"question": "Por que não colocar senhas em comentários HTML?", "answer": "Porque qualquer visitante pode ler os comentários ao ver o código-fonte da página.", "explanation": "Comentários são enviados ao navegador junto com o restante do documento."},
],
"summary": "Você aprendeu a comentar decisões e rotinas, a indentar o código para revelar a hierarquia e a usar comentários temporários com responsabilidade. Também viu que código morto deve ser apagado e que comentários são públicos, então nada de segredos neles. Código organizado é um presente para o seu eu do futuro.",
"next_bridge": "Organizado o arquivo, é hora de conhecer os atributos que qualquer elemento pode receber. A próxima aula apresenta os atributos globais id, class, title e hidden.",
},
{
"number": 34,
"title": "Atributos globais: id, class, title e hidden",
"objective": "Ao final desta aula, você saberá usar os atributos globais id e class para identificar e agrupar elementos, o title para dicas complementares e o hidden para ocultar conteúdo, entendendo as regras e os cuidados de cada um.",
"explanation": [
"Atributos globais são aqueles que podem aparecer em praticamente qualquer elemento HTML. Os dois mais usados são id e class. O id é um identificador único na página: cada valor só pode existir uma vez, como um número de documento. Ele serve para ligar um label ao seu campo, para criar âncoras de navegação interna e para o JavaScript encontrar um elemento específico. Já a class é um rótulo compartilhável: muitos elementos podem ter a mesma classe, e um elemento pode ter várias classes separadas por espaço, o que a torna a principal ferramenta para aplicar estilos a grupos.",
"Escolher bons nomes faz diferença na manutenção. Prefira nomes que descrevem o papel do elemento, como menu-principal, cartao-produto ou botao-enviar, em vez de nomes ligados à aparência, como texto-azul ou caixa-grande, porque a aparência muda e o papel costuma ficar. Use letras minúsculas e hífens para separar palavras, evite acentos e espaços nos valores e seja consistente no padrão adotado. Um id bem nomeado também melhora a leitura do código, pois anuncia a intenção antes mesmo de você ler o conteúdo do elemento.",
"O atributo title oferece uma informação complementar sobre o elemento, que os navegadores costumam mostrar como uma dica ao passar o mouse. Ele pode ajudar em abreviações e ícones, mas tem limitações sérias: não aparece em telas de toque, nem sempre é lido por leitores de tela e some rápido demais para textos longos. Por isso, nunca coloque informação essencial apenas no title; se algo é importante, escreva-o visível na página. Use o title, no máximo, como um complemento dispensável, e prefira alternativas acessíveis quando a dica for necessária.",
"O atributo hidden indica que o elemento ainda não é relevante ou não deve ser exibido no momento, como um painel de filtros fechado ou uma mensagem que só aparece após uma ação. Por padrão, o navegador não mostra elementos com hidden, nem para leitores de tela. Ele é diferente de apenas esconder visualmente com CSS, porque comunica a intenção no próprio HTML e pode ser removido pelo JavaScript quando o conteúdo se torna relevante. Cuidado para não usar hidden em conteúdo que deveria estar acessível: esconder texto de todo mundo, inclusive de buscadores, raramente é a solução certa.",
],
"code": """<section id="ofertas" class="secao secao-destaque">
  <h2 class="secao-titulo">Ofertas da semana</h2>

  <article class="cartao-produto" id="produto-1">
    <h3 class="cartao-titulo">Teclado mecânico</h3>
    <p class="preco" title="Preço à vista, sem frete">R$ 299</p>
    <button class="botao botao-comprar" type="button">Comprar</button>
  </article>

  <article class="cartao-produto" id="produto-2">
    <h3 class="cartao-titulo">Mouse sem fio</h3>
    <p class="preco" title="Preço à vista, sem frete">R$ 149</p>
    <button class="botao botao-comprar" type="button">Comprar</button>
  </article>

  <p id="aviso-cupom" hidden>Você ganhou um cupom de 10% de desconto.</p>
</section>""",
"code_explanation": [
"`id=\"ofertas\"` — identificador único da seção, que pode ser alvo de um link interno direto para as ofertas.",
"`class=\"secao secao-destaque\"` — duas classes no mesmo elemento: uma geral e uma de variação, combinadas pelo CSS.",
"`class=\"cartao-produto\"` repetida nos dois artigos — a classe agrupa os cartões para receberem o mesmo estilo.",
"`id=\"produto-1\"` e `id=\"produto-2\"` — ids diferentes para elementos parecidos, respeitando a regra da unicidade.",
"`title=\"Preço à vista, sem frete\"` — dica complementar ao passar o mouse, sem esconder informação essencial.",
"`hidden` no parágrafo do cupom — conteúdo que existe na página, mas só deve aparecer quando se tornar relevante.",
],
"example2_title": "Aplicando numa página de uma biblioteca",
"example2_context": "A página de um clube de leitura lista vários livros com o mesmo visual de cartão e precisa de um aviso de vagas que só aparece quando há inscrições abertas. A equipe também quer um link direto para a seção de próximos encontros.",
"code2": """<section id="encontros" class="secao">
  <h2>Próximos encontros</h2>
  <article class="livro">
    <h3 class="livro-titulo">Dom Casmurro</h3>
    <p class="livro-data">Encontro em 12 de abril</p>
  </article>
  <article class="livro">
    <h3 class="livro-titulo">Grande Sertão: Veredas</h3>
    <p class="livro-data">Encontro em 26 de abril</p>
  </article>
  <p id="aviso-vagas" hidden>Inscrições abertas para novos membros.</p>
</section>""",
"example2_explanation": "A classe livro se repete nos cartões, garantindo o mesmo estilo para todos, enquanto o id encontros permite que outras páginas linkem direto para essa seção. O aviso de vagas fica com hidden até as inscrições abrirem, quando um script ou uma edição manual remove o atributo. Os nomes descrevem o papel de cada elemento, não a sua aparência.",
"hands_on": [
"Crie uma página com três cartões de produto usando a mesma classe e ids únicos para cada cartão.",
"Adicione uma segunda classe de destaque apenas ao primeiro cartão e observe, no código, como as classes se combinam.",
"Crie um link no topo apontando para o id da seção de produtos e teste o salto ao clicar.",
"Coloque um title complementar num preço e passe o mouse para ver a dica; depois tente acessá-la só com o teclado e note a limitação.",
"Adicione um parágrafo com hidden, confirme que ele não aparece e depois remova o atributo para vê-lo surgir.",
"Repita propositalmente um id em dois elementos e observe como o link interno e o validador reagem ao erro.",
],
"exercise": "Monte uma seção de depoimentos com id próprio, três depoimentos usando a mesma classe, um deles com classe extra de destaque, e um aviso com hidden sobre novas avaliações. Use nomes de classes que descrevam o papel dos elementos.",
"solution_code": """<section id="depoimentos" class="secao">
  <h2>O que dizem os clientes</h2>
  <blockquote class="depoimento depoimento-destaque">
    <p>Atendimento rápido e produto de qualidade.</p>
  </blockquote>
  <blockquote class="depoimento">
    <p>Chegou antes do prazo, recomendo.</p>
  </blockquote>
  <blockquote class="depoimento">
    <p>Preço justo e suporte atencioso.</p>
  </blockquote>
  <p id="aviso-avaliacoes" hidden>Novas avaliações chegando em breve.</p>
</section>""",
"solution_explanation": "A seção tem id único para navegação direta, os três depoimentos compartilham a classe depoimento e o primeiro soma a classe de destaque, mostrando como classes se combinam. O aviso usa hidden porque ainda não é relevante. Todos os nomes descrevem o papel do conteúdo, o que mantém o código compreensível mesmo se o visual mudar.",
"challenge": "Reorganize uma página sua trocando nomes de classes ligados à aparência, como caixa-azul, por nomes ligados ao papel, como aviso-importante, e anote num comentário o padrão de nomenclatura que você adotou para o projeto.",
"common_error": "O erro clássico é repetir o mesmo id em vários elementos, geralmente ao copiar e colar um cartão. O navegador não quebra a página, mas links internos, labels e scripts passam a encontrar só o primeiro elemento, gerando comportamentos confusos. Outro erro é confiar no title para informação essencial, que some em telas de toque. Para diagnosticar ids repetidos, use o validador de HTML ou busque o valor no arquivo e conte as ocorrências.",
"quiz": [
{"question": "Qual é a diferença principal entre id e class?", "answer": "O id é único na página; a class pode se repetir em muitos elementos e um elemento pode ter várias.", "explanation": "Por isso o id identifica um elemento específico e a class agrupa elementos semelhantes."},
{"question": "Por que não colocar informação essencial apenas no title?", "answer": "Porque ele não aparece em telas de toque e nem sempre é acessível a leitores de tela.", "explanation": "Informação importante deve estar visível no conteúdo da página."},
{"question": "O que o atributo hidden comunica?", "answer": "Que o elemento não deve ser exibido por enquanto, por ainda não ser relevante.", "explanation": "O navegador o oculta também de leitores de tela, até que o atributo seja removido."},
],
"summary": "Você aprendeu que id identifica um único elemento, class agrupa e se combina, title é apenas dica complementar e hidden oculta o que ainda não é relevante. Nomes que descrevem o papel, e não a aparência, tornam o código durável. Esses quatro atributos aparecem em praticamente toda página profissional.",
"next_bridge": "Além dos atributos globais padrão, você pode guardar informações próprias nos elementos com atributos data-*. A próxima aula mostra como eles funcionam e quando valem a pena.",
},
{
"number": 35,
"title": "Atributos data-* para guardar informações",
"objective": "Ao final desta aula, você saberá criar atributos personalizados data-* para guardar informações nos elementos, ler esses valores com JavaScript usando dataset e decidir quando esse recurso é adequado e quando vira abuso.",
"explanation": [
"Às vezes, um elemento precisa carregar uma informação que não é texto visível nem um atributo padrão: o código de um produto num botão de comprar, a categoria de um cartão para filtrar, o identificador de um item numa lista. Para isso existem os atributos data-*, em que você inventa o nome depois do prefixo data-, como data-produto-id ou data-categoria. Eles são válidos em qualquer elemento, não afetam a exibição e foram criados exatamente para guardar dados da aplicação junto ao elemento a que pertencem.",
"O nome depois de data- deve usar letras minúsculas e hífens para separar palavras, sem espaços. O valor é sempre texto, mesmo quando parece número: data-preco igual a 49.90 continua sendo uma sequência de caracteres, e cabe ao JavaScript convertê-lo quando precisar calcular. Também é possível ter vários atributos data-* no mesmo elemento, cada um com uma informação. Pense neles como etiquetas coladas no elemento: discretas, organizadas e fáceis de encontrar depois.",
"No JavaScript, a leitura é feita pela propriedade dataset, que transforma os hífens em nomes no estilo camelCase: data-produto-id vira dataset.produtoId, e data-categoria continua dataset.categoria. Também dá para ler e alterar com getAttribute e setAttribute usando o nome completo. Essa ponte é muito usada em botões que precisam saber sobre qual item agir, em filtros que mostram e escondem cartões conforme a categoria e em componentes que recebem configurações escritas no HTML.",
"Nem tudo deve ir para data-*. Se a informação já tem um atributo padrão, como href, src, alt ou title, use o padrão, porque ele tem significado conhecido por navegadores e tecnologias assistivas. Dados sensíveis, como senhas ou informações pessoais, nunca devem ficar nesses atributos, pois qualquer visitante pode lê-los no código-fonte. E se a quantidade de dados crescer muito, o lugar certo deixa de ser o HTML e passa a ser uma estrutura de dados no JavaScript ou no servidor. Data-* é ideal para poucas informações, ligadas diretamente ao elemento.",
],
"code": """<section id="vitrine">
  <article class="produto" data-produto-id="101" data-categoria="papelaria">
    <h3>Caderno pautado</h3>
    <p>R$ 24,90</p>
    <button type="button" data-acao="adicionar" data-produto-id="101">
      Adicionar ao carrinho
    </button>
  </article>

  <article class="produto" data-produto-id="102" data-categoria="escritorio">
    <h3>Caneta esferográfica</h3>
    <p>R$ 6,50</p>
    <button type="button" data-acao="adicionar" data-produto-id="102">
      Adicionar ao carrinho
    </button>
  </article>
</section>

<script>
  document.querySelectorAll('[data-acao="adicionar"]').forEach(function (botao) {
    botao.addEventListener('click', function () {
      console.log('Produto escolhido:', botao.dataset.produtoId);
    });
  });
</script>""",
"code_explanation": [
"`data-produto-id=\"101\"` — guarda o código do produto no cartão, sem aparecer na tela.",
"`data-categoria=\"papelaria\"` — etiqueta a categoria, pronta para um filtro mostrar só itens de papelaria.",
"`data-acao=\"adicionar\"` — marca a função do botão, permitindo selecionar todos os botões de adicionar de uma vez.",
"`document.querySelectorAll('[data-acao=\"adicionar\"]')` — encontra os botões pelo atributo, sem depender de classes de estilo.",
"`botao.dataset.produtoId` — lê o data-produto-id já convertido para camelCase, pronto para usar no clique.",
],
"example2_title": "Aplicando numa página de uma agenda de aulas",
"example2_context": "Uma escola de idiomas mostra a grade de turmas e quer permitir filtrar por nível e por dia da semana. Cada cartão de turma carrega essas informações em atributos data-*, e os botões de filtro leem os valores para mostrar ou esconder cartões.",
"code2": """<div class="filtros">
  <button type="button" data-filtro-nivel="iniciante">Iniciante</button>
  <button type="button" data-filtro-nivel="intermediario">Intermediário</button>
  <button type="button" data-filtro-nivel="todos">Todos</button>
</div>

<article class="turma" data-nivel="iniciante" data-dia="segunda">
  <h3>Inglês básico — segunda, 19h</h3>
</article>
<article class="turma" data-nivel="intermediario" data-dia="quarta">
  <h3>Inglês intermediário — quarta, 20h</h3>
</article>""",
"example2_explanation": "Os botões declaram qual nível cada um filtra, e os cartões declaram o nível e o dia de cada turma. Com isso, um script curto compara o filtro clicado com o data-nivel de cada cartão e esconde os que não combinam. O HTML continua legível para pessoas, e as informações de filtragem ficam junto aos elementos a que pertencem.",
"hands_on": [
"Crie uma página com três cartões de produto, cada um com data-produto-id e data-categoria diferentes.",
"Adicione botões de comprar com data-acao e o mesmo data-produto-id do cartão correspondente.",
"Abra o console do navegador e leia o dataset de um cartão, observando como os nomes com hífen viram camelCase.",
"Altere um valor data-* pelo console e confirme a mudança inspecionando o elemento nas ferramentas de desenvolvedor.",
"Crie botões de filtro por categoria e, mesmo sem programar o filtro completo, anote em comentários como a comparação seria feita.",
"Revise seus atributos e remova qualquer data-* que duplique informação já existente num atributo padrão.",
],
"exercise": "Monte uma lista de tarefas em que cada item tenha data-tarefa-id e data-status com valores pendente ou concluida, e um botão por item com data-acao igual a concluir. Inclua um script que, ao clicar, mostre no console o id da tarefa escolhida.",
"solution_code": """<ul id="tarefas">
  <li data-tarefa-id="1" data-status="pendente">
    Estudar HTML
    <button type="button" data-acao="concluir" data-tarefa-id="1">Concluir</button>
  </li>
  <li data-tarefa-id="2" data-status="concluida">
    Revisar formulários
    <button type="button" data-acao="concluir" data-tarefa-id="2">Concluir</button>
  </li>
</ul>

<script>
  document.querySelectorAll('[data-acao="concluir"]').forEach(function (botao) {
    botao.addEventListener('click', function () {
      console.log('Concluir tarefa:', botao.dataset.tarefaId);
    });
  });
</script>""",
"solution_explanation": "Cada item guarda seu identificador e seu status em atributos data-*, e o botão repete o id para saber sobre qual tarefa agir sem depender da posição na lista. O script seleciona os botões pelo data-acao e lê o id via dataset, já convertido para camelCase. É o padrão clássico de ponte entre HTML e JavaScript.",
"challenge": "Adicione aos cartões de produto um data-preco e escreva um script que some os preços de todos os cartões, lembrando de converter o texto para número antes de somar. Mostre o total num parágrafo da página.",
"common_error": "O erro mais comum é tentar ler data-produto-id como dataset.produto-id ou dataset.produtoid: a conversão correta remove os hífens e capitaliza a letra seguinte, gerando dataset.produtoId. Outro erro é tratar o valor como número sem converter, fazendo somas virarem concatenação de textos, como 10 mais 5 resultando em 105. Para diagnosticar, mostre o dataset inteiro no console e confira os nomes e tipos reais.",
"quiz": [
{"question": "Para que servem os atributos data-*?", "answer": "Guardar informações personalizadas da aplicação junto ao elemento, sem afetar a exibição.", "explanation": "Eles são etiquetas de dados que o JavaScript pode ler depois, como códigos e categorias."},
{"question": "Como ler data-produto-id no JavaScript?", "answer": "Pela propriedade dataset.produtoId, com os hífens convertidos para camelCase.", "explanation": "Cada hífen some e a letra seguinte vira maiúscula na propriedade do dataset."},
{"question": "Que tipo de valor um atributo data-* guarda?", "answer": "Sempre texto, mesmo quando o conteúdo parece número.", "explanation": "Para calcular, é preciso converter o texto para número no JavaScript."},
],
"summary": "Você aprendeu a criar atributos data-* com nomes em minúsculas e hífens, a lê-los com dataset em camelCase e a usá-los como ponte entre HTML e JavaScript. Também viu os limites: nada de dados sensíveis, nada de duplicar atributos padrão e nada de transformar o HTML em banco de dados. Pouca informação, bem colocada, é o uso ideal.",
"next_bridge": "Dados guardados, hora de dominar os endereços que ligam arquivos e páginas. A próxima aula compara URLs relativas e absolutas e mostra quando usar cada uma.",
},
{
"number": 36,
"title": "URLs relativas e absolutas",
"objective": "Ao final desta aula, você saberá diferenciar URLs absolutas, relativas à página, relativas à raiz e de protocolo relativo, escolher a forma certa para links, imagens e estilos e evitar os erros de caminho que quebram sites ao mudar de pasta ou de domínio.",
"explanation": [
"Toda vez que você escreve um href ou um src, está indicando um endereço, e esse endereço pode ser absoluto ou relativo. A URL absoluta é completa: traz o protocolo, o domínio e o caminho, como https://exemplo.com/cursos/html.html. Ela funciona de qualquer lugar, mas amarra o código àquele domínio. A URL relativa, ao contrário, é interpretada a partir de um ponto de referência, geralmente a página atual, e por isso continua funcionando se o site mudar de domínio ou for testado localmente, desde que a estrutura de pastas seja mantida.",
"Entre as formas relativas, três são essenciais. A relativa à página atual escreve só o nome ou a subpasta, como foto.jpg ou imagens/foto.jpg, e dois pontos com barra, ../, sobem um nível de pasta. A relativa à raiz começa com barra, como /imagens/foto.jpg, e parte sempre da raiz do domínio, ignorando a pasta da página atual; é muito útil em sites com muitas páginas em profundidades diferentes, mas não funciona ao abrir o arquivo direto do disco, sem servidor. Já a forma que começa com //, sem protocolo, herda o protocolo da página, recurso hoje pouco necessário, pois o padrão é usar https explicitamente.",
"A escolha depende do destino. Para arquivos do próprio site, como páginas internas, imagens e folhas de estilo, prefira caminhos relativos, que sobrevivem a mudanças de domínio e a ambientes de teste. Para destinos externos, o endereço absoluto completo é obrigatório, incluindo o https. Em metas de compartilhamento e no endereço canônico, também se usa a forma absoluta, porque quem lê essas informações está fora do contexto da página. E em links para a página inicial, a barra sozinha, /, aponta para a raiz do site de forma simples e robusta.",
"Os erros de caminho estão entre os mais comuns de quem começa: imagem que não aparece, estilo que não carrega, link que leva a página não encontrada. Quase sempre o problema é a referência: a página está numa subpasta e o caminho foi escrito como se ela estivesse na raiz, ou o nome do arquivo difere em maiúsculas, o que importa em muitos servidores. A forma de diagnosticar é abrir o endereço montado pelo navegador, visível ao passar o mouse sobre o link ou na aba de rede das ferramentas de desenvolvedor, e comparar com o local real do arquivo.",
],
"code": """<!-- Endereço absoluto: outro site -->
<a href="https://www.wikipedia.org/">Wikipédia</a>

<!-- Relativo à página atual: mesma pasta -->
<a href="sobre.html">Sobre nós</a>
<img src="imagens/equipe.jpg" alt="Foto da equipe reunida">

<!-- Subindo um nível de pasta -->
<a href="../index.html">Voltar ao início</a>

<!-- Relativo à raiz do domínio -->
<link rel="stylesheet" href="/css/estilo.css">
<a href="/">Página inicial</a>

<!-- Absoluto para compartilhamento -->
<meta property="og:image" content="https://exemplo.com/imagens/capa.jpg">""",
"code_explanation": [
"`href=\"https://www.wikipedia.org/\"` — endereço absoluto completo, necessário para sair do seu site.",
"`href=\"sobre.html\"` — caminho relativo à página atual, procurando o arquivo na mesma pasta.",
"`src=\"imagens/equipe.jpg\"` — desce para a subpasta imagens a partir da pasta da página.",
"`href=\"../index.html\"` — os dois pontos com barra sobem um nível antes de procurar o arquivo.",
"`href=\"/css/estilo.css\"` — caminho relativo à raiz: começa sempre do topo do domínio, esteja a página onde estiver.",
"`content=\"https://exemplo.com/imagens/capa.jpg\"` — na meta de compartilhamento, só o endereço absoluto funciona.",
],
"example2_title": "Aplicando na estrutura de um blog",
"example2_context": "Um blog tem a página inicial na raiz, artigos dentro da pasta artigos e imagens dentro da pasta imagens. Um artigo precisa mostrar uma foto, voltar para a lista de artigos e linkar para a página inicial, sem quebrar se o blog mudar de domínio.",
"code2": """<!-- Dentro de artigos/meu-primeiro-post.html -->
<article>
  <h1>Meu primeiro post</h1>
  <img src="../imagens/capa-post.jpg" alt="Mesa de trabalho com caderno e café">
  <p>Texto do artigo...</p>
  <nav>
    <a href="index.html">Todos os artigos</a>
    <a href="../index.html">Página inicial</a>
    <a href="/">Início pela raiz</a>
  </nav>
</article>""",
"example2_explanation": "Como o artigo está dentro da pasta artigos, a imagem exige subir um nível com ../ antes de entrar em imagens. O link para todos os artigos fica na mesma pasta, então basta o nome do arquivo. Já a página inicial pode ser alcançada subindo um nível ou usando a barra da raiz; a segunda forma continua certa mesmo se o artigo for movido para uma pasta mais profunda.",
"hands_on": [
"Crie a estrutura de pastas site, site/imagens e site/paginas, com uma página inicial e uma página interna.",
"Na página interna, linke de volta para a inicial usando ../ e confirme o funcionamento no navegador.",
"Coloque uma imagem na pasta imagens e exiba-a na página interna com o caminho relativo correto.",
"Troque temporariamente o caminho da imagem para um nome errado, observe o ícone de imagem quebrada e o erro na aba de rede.",
"Adicione um link externo com endereço absoluto completo e um link para a raiz usando apenas a barra.",
"Desenhe no papel a árvore de pastas do seu site e, para cada link, escreva como o caminho é montado a partir da página atual.",
],
"exercise": "Dada a estrutura: raiz com index.html, pasta cursos com html.html, e pasta imagens com logo.png na raiz. Escreva, a partir de cursos/html.html, os caminhos para: a página inicial, a imagem do logotipo, a própria página de cursos e um site externo de referência.",
"solution_code": """<!-- A partir de cursos/html.html -->
<a href="../index.html">Página inicial</a>
<img src="../imagens/logo.png" alt="Logotipo do site">
<a href="html.html">Curso de HTML</a>
<a href="https://developer.mozilla.org/">Referência MDN</a>""",
"solution_explanation": "Para sair da pasta cursos é preciso subir um nível com ../, tanto para alcançar o index quanto para entrar na pasta imagens. A própria página está na mesma pasta, então o nome do arquivo basta. O site externo exige o endereço absoluto com https. Cada caminho foi pensado a partir da localização da página atual, que é a referência dos caminhos relativos.",
"challenge": "Reescreva os caminhos do exercício usando a forma relativa à raiz, começando com barra, e explique em comentários em que situação essa forma é melhor e em qual ela deixa de funcionar.",
"common_error": "O erro mais comum é escrever o caminho como se a página estivesse na raiz, esquecendo que ela está numa subpasta: a imagem some e o link dá página não encontrada. Outro erro frequente é usar barra invertida, típica do Windows, em vez da barra normal dos endereços web, e confundir maiúsculas no nome do arquivo, como Foto.JPG em vez de foto.jpg. Para diagnosticar, copie o endereço que o navegador montou e compare, pasta por pasta, com o local real do arquivo.",
"quiz": [
{"question": "Qual é a diferença entre URL absoluta e relativa?", "answer": "A absoluta é completa, com protocolo e domínio; a relativa é interpretada a partir de um ponto de referência.", "explanation": "Caminhos relativos sobrevivem a mudanças de domínio, desde que a estrutura de pastas seja mantida."},
{"question": "O que significa ../ num caminho?", "answer": "Subir um nível de pasta a partir da página atual.", "explanation": "Cada ../ sobe um nível; dois deles sobem dois níveis."},
{"question": "Quando o caminho relativo à raiz, começando com barra, é útil?", "answer": "Em sites com páginas em várias profundidades, pois parte sempre da raiz do domínio.", "explanation": "Ele não funciona ao abrir o arquivo direto do disco, sem servidor."},
],
"summary": "Você aprendeu a diferenciar endereços absolutos, relativos à página e relativos à raiz, a subir pastas com ../ e a escolher a forma certa para cada destino. Arquivos do próprio site pedem caminhos relativos; destinos externos e metas de compartilhamento pedem o endereço completo. Entender a referência do caminho elimina a maioria dos links quebrados.",
"next_bridge": "Além de ligar páginas e arquivos, os links podem levar a um ponto específico dentro da própria página. A próxima aula trata das âncoras e dos links internos.",
},
{
"number": 37,
"title": "Âncoras e links internos",
"objective": "Ao final desta aula, você saberá criar links que saltam para seções da mesma página usando ids, montar sumários de navegação interna, linkar para uma seção de outra página e cuidar da acessibilidade e da experiência desse salto.",
"explanation": [
"Um link interno, também chamado de âncora, leva a pessoa a um ponto específico da página, em vez de trocar de documento. O mecanismo é simples: o elemento de destino recebe um id único, e o link aponta para esse id precedido de cerquilha, como href igual a #ofertas. Ao clicar, o navegador rola a página até o elemento e acrescenta o fragmento ao endereço, o que permite copiar e compartilhar o link já posicionado na seção certa. É o recurso por trás dos sumários de artigos longos, das páginas de perguntas frequentes e do botão voltar ao topo.",
"Os nomes dos ids devem ser curtos, descritivos e sem espaços, usando minúsculas e hífens, como #como-funciona ou #precos. Evite acentos nos fragmentos, que podem virar códigos estranhos ao serem copiados. Também é possível linkar para uma seção de outra página combinando o caminho com o fragmento, como cursos.html#html, o que é muito útil em menus que levam direto ao trecho relevante. Se o id não existir, o navegador simplesmente não rola, sem mostrar erro, por isso vale conferir a grafia dos dois lados.",
"Para a experiência ser boa, alguns cuidados ajudam. O texto do link deve dizer para onde ele leva, como Ver preços, e não clique aqui. Em páginas longas, um sumário no início, com lista de links internos, funciona como mapa do conteúdo. Quando há um cabeçalho fixo no topo, o destino pode ficar escondido atrás dele após o salto; o CSS resolve isso com scroll-margin-top no elemento de destino, reservando um respiro acima da seção. A rolagem suave também é CSS, com scroll-behavior, e deve respeitar quem prefere movimento reduzido.",
"Na acessibilidade, o salto por âncora move a posição visual, mas o foco do teclado nem sempre acompanha, o que pode deixar quem navega por Tab perdido no meio da página. Em links de pular para o conteúdo, tema de uma aula futura, esse detalhe é tratado com cuidado. Para sumários comuns, garanta que os títulos das seções sejam claros, pois é neles que a pessoa se orienta ao chegar. E nunca use um link com href igual a apenas cerquilha como botão falso: se a ação não navega, o elemento certo é button.",
],
"code": """<nav aria-label="Nesta página">
  <h2>Nesta página</h2>
  <ul>
    <li><a href="#como-funciona">Como funciona</a></li>
    <li><a href="#precos">Preços</a></li>
    <li><a href="#perguntas">Perguntas frequentes</a></li>
  </ul>
</nav>

<section id="como-funciona">
  <h2>Como funciona</h2>
  <p>...</p>
</section>

<section id="precos">
  <h2>Preços</h2>
  <p>...</p>
  <p><a href="#como-funciona">Voltar para como funciona</a></p>
</section>

<section id="perguntas">
  <h2>Perguntas frequentes</h2>
  <p>...</p>
  <p><a href="cursos.html#html">Ver o curso de HTML</a></p>
</section>""",
"code_explanation": [
"`<a href=\"#como-funciona\">Como funciona</a>` — link interno que salta para o elemento com esse id, com texto descritivo do destino.",
"`<section id=\"como-funciona\">` — o destino do salto, com id curto, sem acentos e com hífen separando as palavras.",
"`<nav aria-label=\"Nesta página\">` — o sumário é uma navegação própria, identificada para leitores de tela.",
"`<a href=\"#como-funciona\">Voltar para como funciona</a>` — âncoras também servem para voltar a seções anteriores sem rolar manualmente.",
"`<a href=\"cursos.html#html\">` — combina página e fragmento, abrindo outra página já na seção desejada.",
],
"example2_title": "Aplicando numa página de perguntas frequentes",
"example2_context": "Uma loja virtual tem uma página longa de ajuda, com dúvidas sobre entrega, trocas e pagamento. As clientes chegam pelo rodapé e precisam cair direto na resposta certa, sem rolar a página inteira no celular.",
"code2": """<main>
  <h1>Ajuda</h1>
  <ul>
    <li><a href="#entrega">Prazos de entrega</a></li>
    <li><a href="#trocas">Trocas e devoluções</a></li>
    <li><a href="#pagamento">Formas de pagamento</a></li>
  </ul>

  <section id="entrega">
    <h2>Prazos de entrega</h2>
    <p>Enviamos em até dois dias úteis...</p>
  </section>
  <section id="trocas">
    <h2>Trocas e devoluções</h2>
    <p>Você tem até 30 dias para trocar...</p>
  </section>
  <section id="pagamento">
    <h2>Formas de pagamento</h2>
    <p>Aceitamos cartão, Pix e boleto...</p>
  </section>
</main>""",
"example2_explanation": "O sumário no topo funciona como índice da página de ajuda, e cada item salta para a seção correspondente. Como os ids são palavras simples e estáveis, o atendimento pode enviar links diretos, como ajuda.html#trocas, levando a cliente exatamente à resposta. Os títulos das seções repetem o texto dos links, confirmando a chegada ao lugar certo.",
"hands_on": [
"Crie uma página longa com pelo menos quatro seções, cada uma com título e alguns parágrafos de texto de preenchimento.",
"Dê um id curto e sem acentos a cada seção e monte um sumário no topo com links internos para todas elas.",
"Clique em cada link do sumário e observe o endereço na barra do navegador ganhando o fragmento correspondente.",
"Copie um endereço com fragmento, abra numa nova aba e confirme que a página já abre posicionada na seção.",
"Adicione ao fim da página um link voltar ao topo apontando para o id do cabeçalho ou do título principal.",
"Quebre propositalmente a grafia de um id e observe que o link deixa de rolar, sem mostrar nenhum erro.",
],
"exercise": "Crie a página de um evento com sumário interno para as seções programação, palestrantes, local e inscrições. Cada seção deve ter id adequado e título claro, e a seção de inscrições deve conter um link para a seção de programação de outra página chamada agenda.html.",
"solution_code": """<main>
  <h1>Encontro de Tecnologia</h1>
  <nav aria-label="Nesta página">
    <ul>
      <li><a href="#programacao">Programação</a></li>
      <li><a href="#palestrantes">Palestrantes</a></li>
      <li><a href="#local">Local</a></li>
      <li><a href="#inscricoes">Inscrições</a></li>
    </ul>
  </nav>

  <section id="programacao"><h2>Programação</h2><p>...</p></section>
  <section id="palestrantes"><h2>Palestrantes</h2><p>...</p></section>
  <section id="local"><h2>Local</h2><p>...</p></section>
  <section id="inscricoes">
    <h2>Inscrições</h2>
    <p>Antes de se inscrever, confira a
       <a href="agenda.html#programacao">programação completa</a>.</p>
  </section>
</main>""",
"solution_explanation": "O sumário usa uma nav identificada e links com texto igual aos títulos das seções, o que orienta qualquer pessoa ao chegar ao destino. Os ids são curtos, sem acentos e com grafia estável, prontos para serem compartilhados. O link para agenda.html#programacao mostra como combinar página e fragmento para cair direto no trecho certo de outro documento.",
"challenge": "Adicione à página do exercício um cabeçalho fixo simples com CSS e corrija o salto escondido atrás dele usando scroll-margin-top nas seções. Teste também a rolagem suave e pense em como respeitar a preferência de movimento reduzido.",
"common_error": "O erro mais comum é a grafia diferente entre o href e o id, como linkar para #programação com acento e nomear a seção programacao sem acento: o clique não faz nada e nenhum erro aparece. Outro erro é repetir o mesmo id em duas seções, fazendo o salto parar sempre na primeira. Para diagnosticar, compare caractere por caractere o fragmento do link com o id do destino e confira se cada id aparece uma única vez no arquivo.",
"quiz": [
{"question": "Como um link interno aponta para uma seção da página?", "answer": "Com href igual a cerquilha seguida do id do elemento de destino, como #precos.", "explanation": "O navegador rola até o elemento com aquele id e registra o fragmento no endereço."},
{"question": "Como linkar para uma seção de outra página?", "answer": "Combinando o caminho da página com o fragmento, como cursos.html#html.", "explanation": "A página de destino abre já posicionada na seção indicada."},
{"question": "Por que evitar acentos nos ids de âncoras?", "answer": "Porque eles podem virar códigos estranhos ao copiar e compartilhar o endereço.", "explanation": "Ids curtos, em minúsculas e com hífens, são mais estáveis e legíveis."},
],
"summary": "Você aprendeu a criar âncoras com id e cerquilha, a montar sumários internos e a linkar para seções de outras páginas. Também viu cuidados de experiência, como texto descritivo do link, respiro para cabeçalho fixo e atenção ao foco do teclado. Links internos bem feitos transformam páginas longas em documentos navegáveis.",
"next_bridge": "Nem todo conteúdo precisa estar visível o tempo todo: às vezes, o ideal é mostrar um resumo e expandir os detalhes sob demanda. A próxima aula apresenta as tags details e summary.",
},
{
"number": 38,
"title": "Detalhes expansíveis: details e summary",
"objective": "Ao final desta aula, você saberá criar blocos expansíveis com details e summary sem JavaScript, controlar o estado inicial com o atributo open, agrupar itens como acordeão e usar o recurso em perguntas frequentes e conteúdos complementares.",
"explanation": [
"A tag details cria um bloco que pode ser expandido e recolhido pela própria pessoa, sem nenhum JavaScript. Dentro dela, a tag summary é o título clicável, sempre visível, e todo o restante do conteúdo fica escondido até o clique. O navegador desenha uma setinha indicando que há mais conteúdo, trata o clique, o teclado e a comunicação com leitores de tela automaticamente. É o componente ideal para perguntas frequentes, explicações complementares, listas longas de especificações e qualquer conteúdo que é útil, mas não precisa ocupar a tela de imediato.",
"O atributo open, quando presente, faz o bloco já nascer expandido. Ele também reflete o estado atual: quando a pessoa abre o bloco, o navegador acrescenta o open ao elemento, e quando fecha, remove. Isso significa que o CSS pode estilizar o bloco aberto de forma diferente, e o JavaScript pode observar o evento toggle para reagir à abertura e ao fechamento. Para um acordeão em que abrir um item fecha os outros, os navegadores modernos aceitam o atributo name igual nos vários details do grupo, dispensando scripts para esse comportamento clássico.",
"Escrever bons summaries é metade do trabalho: o texto deve resumir o que será revelado, como uma pergunta completa numa página de ajuda, e não genéricos como clique aqui ou saiba mais. Dentro do bloco pode ir praticamente qualquer conteúdo: parágrafos, listas, imagens e até outros details aninhados, embora aninhar demais confunda. Também é possível colocar elementos interativos dentro do summary, mas isso costuma atrapalhar o clique de abrir e fechar, então prefira texto simples e claro no título.",
"Vale conhecer os limites do recurso. O conteúdo escondido continua no documento, então buscadores o leem e a busca interna do navegador pode encontrá-lo, em alguns casos abrindo o bloco automaticamente. Para informações essenciais que ninguém pode perder, como preço final ou aviso de segurança, não esconda dentro de um details fechado. E quando o desenho exige animações elaboradas ou controle fino de estado, pode ser necessário complementar com CSS e JavaScript, mas comece sempre pelo comportamento nativo, que já nasce acessível.",
],
"code": """<section>
  <h2>Perguntas frequentes</h2>

  <details open>
    <summary>Como faço minha inscrição?</summary>
    <p>Preencha o formulário de inscrição e confirme pelo e-mail
       que enviaremos em seguida.</p>
  </details>

  <details>
    <summary>Posso pagar em parcelas?</summary>
    <p>Sim. Aceitamos cartão de crédito em até três vezes sem juros
       e Pix à vista com desconto.</p>
  </details>

  <details>
    <summary>Recebo certificado?</summary>
    <p>Sim, ao concluir todas as aulas e o projeto final,
       o certificado fica disponível para download.</p>
    <ul>
      <li>Formato PDF</li>
      <li>Código de verificação</li>
    </ul>
  </details>
</section>""",
"code_explanation": [
"`<details open>` — o primeiro bloco já nasce expandido por causa do atributo open, mostrando a resposta mais procurada.",
"`<summary>Como faço minha inscrição?</summary>` — o título clicável é a pergunta completa, sempre visível mesmo com o bloco fechado.",
"`<details>` sem open — os demais blocos nascem recolhidos, economizando espaço na página.",
"`<ul>` dentro do terceiro bloco — o conteúdo expandido pode ter listas e outros elementos, não apenas parágrafos.",
"A setinha ao lado de cada pergunta é desenhada pelo navegador, sem imagem nem CSS, e muda ao abrir e fechar.",
],
"example2_title": "Aplicando numa página de produto",
"example2_context": "A página de uma bicicleta elétrica precisa mostrar especificações técnicas completas sem empurrar o preço e o botão de compra para longe. A solução é recolher os detalhes técnicos e as condições de garantia em blocos expansíveis.",
"code2": """<article>
  <h2>Bicicleta elétrica Urbana</h2>
  <p class="preco">R$ 4.899</p>

  <details name="produto">
    <summary>Especificações técnicas</summary>
    <ul>
      <li>Motor de 250 W</li>
      <li>Autonomia de até 60 km</li>
      <li>Peso de 21 kg</li>
    </ul>
  </details>

  <details name="produto">
    <summary>Garantia e assistência</summary>
    <p>Dois anos de garantia no motor e na bateria,
       com assistência técnica na própria loja.</p>
  </details>
</article>""",
"example2_explanation": "Preço e nome ficam visíveis de imediato, enquanto especificações e garantia esperam o interesse da pessoa. Os dois blocos compartilham o mesmo name, formando um acordeão: abrir um fecha o outro, o que mantém a página compacta no celular. Nenhuma linha de JavaScript foi necessária para esse comportamento.",
"hands_on": [
"Crie uma página de perguntas frequentes com três blocos details, cada um com a pergunta no summary e a resposta em parágrafo.",
"Abra a página e teste clicar nos títulos, observando a setinha mudar de direção.",
"Navegue até um summary usando a tecla Tab e abra e feche o bloco com Enter ou Espaço.",
"Adicione o atributo open ao primeiro bloco e recarregue para vê-lo nascer expandido.",
"Coloque o mesmo name nos três blocos e teste o comportamento de acordeão ao abrir um de cada vez.",
"Use a busca interna do navegador para encontrar uma palavra dentro de um bloco fechado e observe o que acontece.",
],
"exercise": "Crie a seção de ajuda de uma academia com quatro perguntas em blocos expansíveis, a primeira aberta por padrão, formando um acordeão com name igual. Uma das respostas deve conter uma lista de horários.",
"solution_code": """<section>
  <h2>Dúvidas frequentes</h2>

  <details name="ajuda" open>
    <summary>Quais são os horários de funcionamento?</summary>
    <ul>
      <li>Segunda a sexta: 6h às 22h</li>
      <li>Sábado: 8h às 14h</li>
      <li>Domingo: fechado</li>
    </ul>
  </details>

  <details name="ajuda">
    <summary>Posso trancar minha matrícula?</summary>
    <p>Sim, por até 30 dias por ano, avisando na recepção.</p>
  </details>

  <details name="ajuda">
    <summary>A academia oferece avaliação física?</summary>
    <p>Sim, gratuita na matrícula e a cada três meses.</p>
  </details>

  <details name="ajuda">
    <summary>Posso levar um acompanhante?</summary>
    <p>Uma vez por mês, com agendamento prévio.</p>
  </details>
</section>""",
"solution_explanation": "Os quatro blocos compartilham o name ajuda, formando um acordeão em que só uma resposta fica aberta por vez. O primeiro nasce expandido com open, pois horários são a dúvida mais comum, e sua resposta usa uma lista para facilitar a leitura. Cada summary é a pergunta completa, então a página continua compreensível mesmo com tudo fechado.",
"challenge": "Estilize os blocos com CSS: troque a setinha padrão por um sinal de mais e menos usando o estado open, adicione bordas e espaçamentos, e garanta um foco visível para quem navega por teclado.",
"common_error": "O erro mais comum é colocar o summary fora do details ou não ser o primeiro elemento dentro dele: o navegador então cria um título genérico, geralmente Detalhes, e o seu texto vira conteúdo comum. Outro erro é esconder informação essencial num bloco fechado, que muita gente nunca abrirá. Para diagnosticar, confira se cada details começa imediatamente com seu summary e se o texto do título resume bem o conteúdo escondido.",
"quiz": [
{"question": "Qual é o papel da tag summary?", "answer": "É o título clicável e sempre visível do bloco expansível criado pelo details.", "explanation": "O restante do conteúdo fica escondido até a pessoa ativar o summary."},
{"question": "O que o atributo open faz num details?", "answer": "Faz o bloco nascer expandido e reflete seu estado atual de aberto ou fechado.", "explanation": "O navegador acrescenta e remove o open conforme a pessoa interage."},
{"question": "Como formar um acordeão sem JavaScript?", "answer": "Dando o mesmo atributo name a todos os details do grupo.", "explanation": "Assim, abrir um bloco fecha automaticamente os outros do mesmo grupo."},
],
"summary": "Você aprendeu a criar blocos expansíveis nativos com details e summary, a controlar o estado inicial com open e a formar acordeões com o atributo name. Bons summaries resumem o conteúdo escondido, e informações essenciais nunca devem ficar recolhidas. É um componente completo, acessível e sem JavaScript.",
"next_bridge": "Outro componente nativo que antes exigia bibliotecas inteiras é a janela de diálogo. A próxima aula apresenta a tag dialog e suas formas de abertura.",
},
{
"number": 39,
"title": "Janelas de diálogo: dialog",
"objective": "Ao final desta aula, você saberá criar janelas de diálogo com a tag dialog, abri-las de forma modal e não modal com JavaScript, fechá-las com formulário e tecla Esc e cuidar do foco e da acessibilidade da interação.",
"explanation": [
"A tag dialog representa uma janela que aparece sobre a página, como uma confirmação de exclusão, um formulário rápido ou um aviso importante. Durante anos, esse componente foi construído com divs, posicionamento manual e muito JavaScript para prender o foco e fechar com a tecla Esc. O dialog nativo entrega esse comportamento pronto: ele fica escondido até ser aberto, pode ser exibido como modal, bloqueando o restante da página, e o navegador cuida de camadas, foco inicial e fechamento pelo teclado.",
"A abertura é feita por JavaScript, com dois métodos diferentes. O showModal abre o diálogo como modal: o fundo fica inerte, a pessoa não consegue clicar nem tabular para fora, e um fundo escurecido aparece atrás, que pode ser estilizado com o pseudo-elemento ::backdrop. Já o método show abre de forma não modal, permitindo continuar interagindo com a página, útil para painéis e dicas persistentes. O fechamento pode ser feito pelo método close, pela tecla Esc no modo modal ou por um formulário com method igual a dialog, em que o botão fecha a janela sem enviar nada ao servidor.",
"Acessibilidade é o grande ganho do dialog nativo, mas ainda exige cuidado de quem escreve. O diálogo deve ter um título claro, ligado com aria-labelledby, para o leitor de tela anunciar do que se trata ao abrir. O foco deve ir para um elemento sensato dentro da janela, geralmente o primeiro botão ou o campo principal, e ao fechar deve voltar para o botão que abriu o diálogo, para a pessoa não se perder. Em confirmações destrutivas, o botão seguro, como Cancelar, costuma receber o foco inicial, evitando exclusões por um Enter distraído.",
"Use diálogos com moderação. Eles interrompem o fluxo e devem ser reservados para decisões que realmente exigem atenção imediata ou para tarefas curtas e focadas. Avisos que podem esperar devem ser mensagens na própria página, e formulários longos merecem uma página própria. Também evite abrir um diálogo assim que a página carrega, especialmente para propaganda: além de irritar, isso prejudica quem usa leitor de tela, que é arrancado do início do conteúdo sem contexto.",
],
"code": """<button type="button" id="abrir-exclusao">Excluir conta</button>

<dialog id="confirmar-exclusao" aria-labelledby="titulo-exclusao">
  <h2 id="titulo-exclusao">Excluir sua conta?</h2>
  <p>Esta ação é permanente e apaga todos os seus dados.</p>
  <form method="dialog">
    <button type="submit" value="cancelar" autofocus>Cancelar</button>
    <button type="submit" value="excluir">Sim, excluir</button>
  </form>
</dialog>

<script>
  const dialogo = document.getElementById('confirmar-exclusao');
  document.getElementById('abrir-exclusao').addEventListener('click', function () {
    dialogo.showModal();
  });
  dialogo.addEventListener('close', function () {
    console.log('Escolha:', dialogo.returnValue);
  });
</script>""",
"code_explanation": [
"`<dialog id=\"confirmar-exclusao\" aria-labelledby=\"titulo-exclusao\">` — a janela nasce escondida e anuncia seu título aos leitores de tela.",
"`<form method=\"dialog\">` — formulário especial: seus botões fecham o diálogo sem enviar dados ao servidor.",
"`<button type=\"submit\" value=\"cancelar\" autofocus>` — o botão seguro recebe o foco inicial e seu valor fica guardado ao fechar.",
"`dialogo.showModal()` — abre como modal, bloqueando o fundo e prendendo a navegação dentro da janela.",
"`dialogo.returnValue` — guarda o valor do botão que fechou o diálogo, permitindo saber a escolha da pessoa.",
"O evento close — dispara ao fechar por botão ou pela tecla Esc, ponto ideal para reagir à decisão.",
],
"example2_title": "Aplicando numa página de uma livraria",
"example2_context": "Uma livraria quer mostrar os detalhes de um livro sem tirar a pessoa da lista de resultados. Ao clicar em Ver detalhes, um diálogo modal apresenta sinopse e preço, e ao fechar, a pessoa continua exatamente onde estava na lista.",
"code2": """<article>
  <h3>Dom Casmurro</h3>
  <p>Machado de Assis — R$ 39,90</p>
  <button type="button" id="detalhes-dom">Ver detalhes</button>
</article>

<dialog id="dialogo-dom" aria-labelledby="titulo-dom">
  <h2 id="titulo-dom">Dom Casmurro</h2>
  <p>Romance de Machado de Assis sobre ciúme e memória,
     narrado por Bentinho.</p>
  <p><strong>Preço:</strong> R$ 39,90</p>
  <form method="dialog">
    <button type="submit">Fechar</button>
  </form>
</dialog>

<script>
  const dialogoDom = document.getElementById('dialogo-dom');
  document.getElementById('detalhes-dom').addEventListener('click', function () {
    dialogoDom.showModal();
  });
</script>""",
"example2_explanation": "O diálogo concentra a sinopse sem exigir uma nova página, e o modo modal garante que a atenção fique na janela até o fechamento. Como o foco volta ao botão Ver detalhes ao fechar, quem navega por teclado continua a leitura da lista do ponto certo. O formulário com method dialog fecha a janela sem nenhum script adicional.",
"hands_on": [
"Crie uma página com um botão Abrir aviso e um dialog contendo título, texto e botão Fechar dentro de um formulário method dialog.",
"Escreva o script que abre o diálogo com showModal ao clicar no botão e teste no navegador.",
"Com o diálogo aberto, tente clicar fora dele e tabular para a página atrás, observando o bloqueio do modo modal.",
"Feche o diálogo com a tecla Esc e depois reabra e feche pelo botão, comparando os dois caminhos.",
"Troque showModal por show e observe como a página continua utilizável com o diálogo aberto.",
"Adicione aria-labelledby ligando o diálogo ao seu título e confira a estrutura nas ferramentas de desenvolvedor.",
],
"exercise": "Crie um diálogo de confirmação para cancelar uma assinatura, aberto por um botão, com título acessível, texto explicando a consequência, botões de manter e de cancelar assinatura, foco inicial no botão seguro e registro da escolha no console.",
"solution_code": """<button type="button" id="abrir-cancelamento">Cancelar assinatura</button>

<dialog id="dialogo-cancelamento" aria-labelledby="titulo-cancelamento">
  <h2 id="titulo-cancelamento">Cancelar sua assinatura?</h2>
  <p>Você perderá o acesso aos cursos no fim do período já pago.</p>
  <form method="dialog">
    <button type="submit" value="manter" autofocus>Manter assinatura</button>
    <button type="submit" value="cancelar">Sim, cancelar</button>
  </form>
</dialog>

<script>
  const dialogo = document.getElementById('dialogo-cancelamento');
  document.getElementById('abrir-cancelamento').addEventListener('click', function () {
    dialogo.showModal();
  });
  dialogo.addEventListener('close', function () {
    console.log('Decisão:', dialogo.returnValue);
  });
</script>""",
"solution_explanation": "O diálogo é modal, tem título ligado por aria-labelledby e coloca o foco inicial no botão de manter a assinatura, protegendo contra cliques distraídos. O formulário method dialog fecha a janela e guarda a escolha em returnValue, que o evento close registra no console. A consequência do cancelamento está explicada antes da decisão, como deve ser.",
"challenge": "Estilize o diálogo e seu fundo com CSS usando ::backdrop, adicione uma animação suave de entrada e feche o diálogo ao clicar fora dele, detectando o clique no próprio elemento dialog. Respeite a preferência de movimento reduzido.",
"common_error": "O erro mais comum é tentar abrir o diálogo apenas com o atributo open no HTML e esperar comportamento modal: com open, ele aparece, mas sem bloquear o fundo, sem prender o foco e sem fechar com Esc. Outro erro é chamar showModal num diálogo já aberto, o que gera exceção no console. Para diagnosticar, confira se a abertura usa showModal via script e se o diálogo não estava aberto antes da chamada.",
"quiz": [
{"question": "Qual é a diferença entre showModal e show?", "answer": "showModal abre bloqueando o restante da página; show abre permitindo interagir com o fundo.", "explanation": "O modo modal prende o foco e fecha com Esc; o não modal é para painéis persistentes."},
{"question": "Para que serve um formulário com method igual a dialog?", "answer": "Seus botões fecham o diálogo sem enviar dados, guardando o valor escolhido.", "explanation": "O valor do botão fica disponível em returnValue após o fechamento."},
{"question": "Por que ligar o título do diálogo com aria-labelledby?", "answer": "Para o leitor de tela anunciar do que se trata a janela ao abri-la.", "explanation": "Sem título acessível, a pessoa ouve apenas que um diálogo abriu, sem contexto."},
],
"summary": "Você aprendeu a criar diálogos nativos, a abri-los com showModal e show, a fechá-los com formulário method dialog e tecla Esc, e a cuidar de título acessível e foco inicial seguro. Diálogos interrompem o fluxo, então reserve-os para decisões importantes e tarefas curtas.",
"next_bridge": "Saindo das janelas para os indicadores visuais, a próxima aula apresenta progress e meter, as tags para mostrar andamento e medidas dentro de uma faixa.",
},
{
"number": 40,
"title": "Progresso e medidas: progress e meter",
"objective": "Ao final desta aula, você saberá usar a tag progress para mostrar o andamento de uma tarefa e a tag meter para representar uma medida dentro de uma faixa conhecida, com valores, limites e texto de apoio acessíveis.",
"explanation": [
"As tags progress e meter desenham barras, mas comunicam coisas diferentes. O progress representa o andamento de uma tarefa em direção à conclusão: um download, o envio de um arquivo, o quanto do curso já foi feito. Ele tem os atributos value, com o ponto atual, e max, com o total, que por padrão é um. Se o value for omitido, a barra fica indeterminada, animada pelo navegador, indicando que algo está acontecendo sem previsão de término, como numa espera de rede sem tamanho conhecido.",
"O meter, por sua vez, representa uma medida dentro de uma faixa conhecida, como o nível de uma bateria, a ocupação de um disco ou a nota de uma avaliação. Além de value, min e max, ele aceita low, high e optimum, que definem as zonas consideradas baixas, altas e ideais. Com essas informações, o navegador pode colorir a barra de verde, amarelo ou vermelho conforme a posição do valor em relação ao ideal. Um medidor de espaço em disco, por exemplo, fica preocupante quando se aproxima do máximo, enquanto uma nota fica boa perto do topo.",
"Escolher a tag certa importa porque leitores de tela anunciam cada uma de um jeito: o progress é lido como porcentagem de conclusão de uma tarefa, e o meter como um valor dentro de uma escala. Usar progress para nota de prova ou meter para download confunde quem ouve a página. Em ambos os casos, acompanhe a barra com um rótulo visível, usando a tag label ligada pelo id, e com o valor também em texto, como 70 de 100, porque a barra sozinha é apenas uma representação visual aproximada.",
"Na prática, essas barras são atualizadas pelo JavaScript conforme a tarefa avança ou a medida muda: basta alterar o atributo value do elemento. Evite simular barras com divs e larguras em porcentagem quando as tags nativas resolvem, pois as divs não comunicam nada às tecnologias assistivas sem trabalho extra de ARIA. E lembre que a cor nunca deve ser o único sinal: quem não distingue verde de vermelho precisa do texto para entender se o valor está bom ou ruim.",
],
"code": """<div>
  <label for="envio">Enviando o arquivo:</label>
  <progress id="envio" value="70" max="100">70%</progress>
  <span>70 de 100 MB</span>
</div>

<div>
  <label for="curso">Progresso no curso:</label>
  <progress id="curso" value="0.35" max="1">35%</progress>
  <span>35% concluído</span>
</div>

<div>
  <label for="disco">Espaço em disco usado:</label>
  <meter id="disco" value="82" min="0" max="100" low="60" high="85" optimum="20">
    82 de 100 GB
  </meter>
  <span>82 de 100 GB</span>
</div>""",
"code_explanation": [
"`<label for=\"envio\">` — rótulo ligado à barra pelo id, anunciando o que ela mede.",
"`<progress id=\"envio\" value=\"70\" max=\"100\">70%</progress>` — andamento do envio, com o texto interno como reserva para navegadores antigos.",
"`value=\"0.35\" max=\"1\"` — o progress também aceita frações, úteis quando o total é um inteiro de referência.",
"`<meter id=\"disco\" value=\"82\" min=\"0\" max=\"100\" low=\"60\" high=\"85\" optimum=\"20\">` — medida de disco com zonas: ideal perto de 20, atenção acima de 60 e risco acima de 85.",
"`<span>82 de 100 GB</span>` — o valor em texto, para quem não interpreta a barra visualmente.",
],
"example2_title": "Aplicando num painel de estudos",
"example2_context": "O painel de uma aluna mostra quanto do curso ela concluiu e sua nota média nas avaliações. O andamento do curso é uma tarefa em progresso; a nota é uma medida numa escala de zero a dez, com zona ideal perto do topo.",
"code2": """<section>
  <h2>Seu desempenho</h2>

  <label for="andamento">Aulas concluídas:</label>
  <progress id="andamento" value="45" max="100">45%</progress>
  <span>45 de 100 aulas</span>

  <label for="nota">Nota média:</label>
  <meter id="nota" value="8.5" min="0" max="10" low="5" high="7" optimum="10">
    8,5 de 10
  </meter>
  <span>8,5 de 10</span>
</section>""",
"example2_explanation": "As aulas concluídas usam progress, porque há uma meta de conclusão e o valor só avança. A nota média usa meter, porque é uma medida numa escala conhecida, com optimum no topo: quanto mais perto de dez, melhor, e o navegador colore a barra de acordo. Rótulos e valores em texto acompanham as duas barras.",
"hands_on": [
"Crie uma página com um progress de value 30 e max 100, com rótulo e texto de apoio.",
"Altere o value para 80, recarregue e observe a barra avançar; depois remova o value e veja a barra indeterminada animada.",
"Adicione um meter de bateria com min 0, max 100, value 15, low 20 e optimum 100, e note a cor de alerta.",
"Mude o value da bateria para 90 e compare a cor e a leitura da barra.",
"Escreva um script simples que aumenta o value do progress de dez em dez a cada clique num botão.",
"Confira, inspecionando os elementos, como cada barra é identificada e por que o rótulo é indispensável.",
],
"exercise": "Monte um painel de uma biblioteca digital com: progress de leitura de um livro com 120 de 300 páginas, meter de avaliações dos leitores com média 4,2 numa escala de 0 a 5 e optimum no topo, ambos com rótulo e valor em texto.",
"solution_code": """<section>
  <h2>Sua leitura</h2>

  <label for="leitura">Páginas lidas:</label>
  <progress id="leitura" value="120" max="300">40%</progress>
  <span>120 de 300 páginas</span>

  <label for="avaliacao">Avaliação dos leitores:</label>
  <meter id="avaliacao" value="4.2" min="0" max="5" low="2.5" high="4" optimum="5">
    4,2 de 5
  </meter>
  <span>4,2 de 5</span>
</section>""",
"solution_explanation": "A leitura usa progress porque avança em direção ao fim do livro, com max igual ao total de páginas. A avaliação usa meter porque é uma média numa escala de zero a cinco, com optimum em cinco indicando que valores altos são os desejáveis. Rótulos ligados por id e valores em texto tornam as duas barras compreensíveis sem depender da cor ou do desenho.",
"challenge": "Simule um envio de arquivo: um botão inicia um temporizador que aumenta o value do progress até o máximo, atualizando também o texto de porcentagem, e ao concluir mostra uma mensagem de sucesso. Trate o estado indeterminado enquanto o envio não começa.",
"common_error": "O erro mais comum é trocar as tags: usar progress para notas e níveis, ou meter para downloads, o que faz leitores de tela anunciarem a informação de forma errada. Outro erro é esquecer o max e estranhar a barra quase cheia, pois o padrão do progress é max igual a um, e um value de 70 estoura a escala. Para diagnosticar, confira se value e max estão na mesma unidade e se a barra representa tarefa ou medida.",
"quiz": [
{"question": "Quando usar progress em vez de meter?", "answer": "Para o andamento de uma tarefa em direção à conclusão, como um download ou um curso.", "explanation": "O meter é para medidas numa faixa conhecida, como bateria, disco ou nota."},
{"question": "O que acontece se o progress não tiver value?", "answer": "A barra fica indeterminada, animada, indicando atividade sem previsão de término.", "explanation": "É o caso de esperas em que o total não é conhecido."},
{"question": "Para que servem low, high e optimum no meter?", "answer": "Definem as zonas baixa, alta e ideal da escala, orientando a cor da barra.", "explanation": "Com optimum no topo, valores altos são bons; com optimum embaixo, valores altos preocupam."},
],
"summary": "Você aprendeu a distinguir progress, para andamento de tarefas, de meter, para medidas numa escala com zonas de atenção e ideal. Viu os atributos value, max, min, low, high e optimum, e a importância de rótulo e valor em texto. Barras nativas comunicam significado que divs estilizadas não comunicam sozinhas.",
"next_bridge": "Continuando com elementos que dão significado preciso ao conteúdo, a próxima aula trata de datas e endereços com as tags time e address.",
},
{
"number": 41,
"title": "Datas e endereços: time e address",
"objective": "Ao final desta aula, você saberá marcar datas e horários com a tag time usando o atributo datetime em formato legível por máquinas, e apresentar informações de contato com a tag address de forma semanticamente correta.",
"explanation": [
"A tag time marca um momento no tempo: uma data, um horário ou uma duração. O texto visível pode estar no formato que as pessoas preferem, como 14 de junho de 2026 ou amanhã às 19h, enquanto o atributo datetime guarda a mesma informação num formato padronizado que máquinas entendem, como 2026-06-14. Essa dupla representação permite que buscadores mostrem a data do artigo corretamente, que calendários importem o evento e que scripts calculem prazos sem precisar interpretar texto livre em português.",
"O formato do datetime segue o padrão internacional: ano, mês e dia separados por hífen, e, quando há horário, a letra T separando a data da hora, como 2026-06-14T19:30. Também é possível marcar só o ano, só o mês e ano, um horário sozinho ou uma duração, como PT2H para duas horas. O importante é que o valor do atributo seja preciso e sem ambiguidade: datas escritas como 03/04 podem significar 3 de abril ou 4 de março dependendo do país, e é exatamente essa confusão que o formato padronizado elimina.",
"A tag address marca informações de contato do autor ou responsável pelo conteúdo mais próximo: um artigo, uma seção ou a página inteira. Dentro dela vão nome, endereço físico, e-mail, telefone e links de contato, geralmente com quebras de linha. Um mal-entendido comum é usar address para qualquer endereço postal mencionado no texto, como o endereço de um restaurante citado numa resenha: se não é o contato do responsável por aquele conteúdo, o correto é um parágrafo comum. O address do rodapé, com os contatos da empresa dona do site, é o uso clássico.",
"Juntas, as duas tags aparecem em páginas de eventos, artigos e rodapés profissionais. Num evento, o time com datetime permite que a pessoa salve a data no calendário com um clique em serviços que leem esse dado. Num artigo, a data de publicação marcada corretamente ajuda o buscador a mostrar a idade do conteúdo. E o address bem usado deixa claro, para pessoas e máquinas, quem responde por aquela página e como falar com essa pessoa ou empresa.",
],
"code": """<article>
  <h1>Encontro de programadores</h1>
  <p>Publicado em <time datetime="2026-06-01">1º de junho de 2026</time>.</p>
  <p>O encontro será no dia
     <time datetime="2026-06-14T19:30">14 de junho, às 19h30</time>,
     com duração de <time datetime="PT2H">duas horas</time>.</p>

  <footer>
    <address>
      Organizado por Ana Souza<br>
      <a href="mailto:ana@exemplo.com">ana@exemplo.com</a><br>
      Rua das Flores, 1200 — São Paulo, SP
    </address>
  </footer>
</article>""",
"code_explanation": [
"`<time datetime=\"2026-06-01\">1º de junho de 2026</time>` — texto amigável para pessoas e data padronizada para máquinas, no mesmo elemento.",
"`datetime=\"2026-06-14T19:30\"` — data e hora juntas, separadas pela letra T, sem ambiguidade de formato.",
"`<time datetime=\"PT2H\">duas horas</time>` — duração marcada no formato padronizado, começando com PT.",
"`<address>` dentro do rodapé do artigo — contato da organizadora, responsável por aquele conteúdo.",
"`<a href=\"mailto:ana@exemplo.com\">` — e-mail clicável dentro do address, junto ao endereço físico.",
],
"example2_title": "Aplicando numa página de uma clínica",
"example2_context": "A página de uma clínica mostra os horários de funcionamento, a data da última atualização da tabela de convênios e os contatos oficiais no rodapé. Tudo precisa estar claro para pacientes e para os serviços de busca que exibem horários.",
"code2": """<main>
  <h1>Clínica Vida</h1>
  <p>Atendemos de segunda a sexta, das
     <time datetime="08:00">8h</time> às
     <time datetime="18:00">18h</time>.</p>
  <p>Tabela de convênios atualizada em
     <time datetime="2026-05-20">20 de maio de 2026</time>.</p>
</main>

<footer>
  <address>
    Clínica Vida<br>
    Avenida Central, 500 — Campinas, SP<br>
    <a href="tel:+551932000000">(19) 3200-0000</a><br>
    <a href="mailto:contato@clinicavida.exemplo.com">contato@clinicavida.exemplo.com</a>
  </address>
</footer>""",
"example2_explanation": "Os horários usam time só com a hora no datetime, e a atualização da tabela traz a data completa padronizada, o que ajuda buscadores a avaliar a atualidade da informação. O address no rodapé reúne os contatos oficiais da clínica, dona da página, com telefone e e-mail clicáveis. Nenhum endereço de terceiros foi marcado como address.",
"hands_on": [
"Crie uma página de evento com título, descrição e a data escrita por extenso dentro de um time com datetime correto.",
"Adicione o horário de início combinando data e hora com a letra T no atributo.",
"Marque a duração do evento usando o formato de duração que começa com PT.",
"Crie um rodapé com address contendo seu nome fictício, e-mail clicável e cidade.",
"Escreva um parágrafo citando o endereço de um local qualquer sem usar address e anote por que ele não entra na tag.",
"Confira seus datetimes comparando com o padrão ano-mês-dia e corrija qualquer inversão de dia e mês.",
],
"exercise": "Crie o bloco de um artigo de blog com data de publicação marcada, data de uma oficina futura com horário, e rodapé do artigo com address do autor contendo nome, e-mail e cidade. Os textos visíveis devem estar em formato amigável em português.",
"solution_code": """<article>
  <h1>Oficina de fotografia com celular</h1>
  <p>Publicado em <time datetime="2026-06-02">2 de junho de 2026</time>.</p>
  <p>A oficina acontece em
     <time datetime="2026-06-20T09:00">20 de junho, às 9h</time>,
     no centro cultural da cidade.</p>
  <footer>
    <address>
      Por Marina Lima<br>
      <a href="mailto:marina@exemplo.com">marina@exemplo.com</a><br>
      Belo Horizonte, MG
    </address>
  </footer>
</article>""",
"solution_explanation": "A data de publicação e a da oficina usam datetime padronizado, com a segunda incluindo o horário após a letra T, enquanto o texto visível permanece natural em português. O address fica no rodapé do artigo e traz os contatos da autora, responsável pelo conteúdo. Cada informação está marcada com a tag que descreve seu significado.",
"challenge": "Monte uma agenda com cinco eventos, cada um com time e datetime completos, e ordene-os da data mais próxima para a mais distante apenas lendo os atributos. Depois, pesquise como buscadores usam a data marcada para exibir eventos nos resultados.",
"common_error": "O erro mais comum é escrever o datetime no formato brasileiro, como 14/06/2026, que as máquinas não reconhecem como data válida; o correto é 2026-06-14, do maior para o menor. Outro erro é usar address para qualquer endereço citado no texto, quando a tag é só para o contato do responsável pelo conteúdo. Para diagnosticar, confira se todo datetime começa pelo ano e pergunte se o address representa quem responde pela página ou seção.",
"quiz": [
{"question": "Qual é a função do atributo datetime na tag time?", "answer": "Guardar a data ou hora em formato padronizado, legível por máquinas, enquanto o texto visível é amigável.", "explanation": "Assim buscadores e calendários entendem o momento sem interpretar texto livre."},
{"question": "Como se escreve 14 de junho de 2026 às 19h30 no datetime?", "answer": "2026-06-14T19:30, com a letra T separando data e hora.", "explanation": "O padrão vai do maior para o menor: ano, mês, dia, hora e minuto."},
{"question": "Quando usar a tag address?", "answer": "Para as informações de contato do autor ou responsável pelo conteúdo mais próximo.", "explanation": "Endereços citados no texto, sem relação com a autoria, vão em parágrafos comuns."},
],
"summary": "Você aprendeu a marcar datas, horários e durações com time e datetime padronizado, mantendo o texto visível em português natural. Também entendeu que address é para o contato de quem responde pelo conteúdo, não para qualquer endereço citado. São marcas pequenas que ajudam buscadores, calendários e leitores a confiar na informação.",
"next_bridge": "Seguindo nas tags de significado fino, a próxima aula trata de citações: blockquote para trechos longos, q para citações curtas e cite para a fonte da obra.",
},
{
"number": 42,
"title": "Citações: blockquote, q e cite",
"objective": "Ao final desta aula, você saberá marcar citações longas com blockquote, citações curtas dentro da frase com q, indicar a fonte com o atributo cite e a tag cite, e atribuir a autoria de forma clara e acessível.",
"explanation": [
"Citar é trazer a voz de outra pessoa para dentro do seu texto, e o HTML tem tags específicas para isso. O blockquote marca uma citação em bloco, separada do fluxo do parágrafo, como um trecho de livro, uma declaração ou um depoimento longo. Dentro dele vão os parágrafos citados, e a atribuição de quem disse pode ficar num rodapé dentro do próprio bloco ou logo depois dele. Navegadores costumam recuar o blockquote com margem, mas o recuo é só apresentação: o significado é a citação, e usar a tag apenas para indentar texto é um erro clássico.",
"Para citações curtas, que fazem parte da frase, existe a tag q. Ela marca o trecho citado em linha, e o navegador acrescenta as aspas automaticamente, no estilo do idioma da página. Isso significa que você não deve digitar as aspas manualmente ao redor de um q, ou elas aparecerão duplicadas. O q é ideal para frases ditas por alguém dentro de uma reportagem ou para destacar uma expressão citada, mantendo a estrutura da frase intacta e o significado claro para máquinas.",
"A fonte da citação pode ser indicada de duas maneiras que se complementam. O atributo cite, colocado no blockquote ou no q, guarda o endereço da fonte original, invisível na página, mas útil para máquinas e para quem inspeciona o código. Já a tag cite marca o título da obra citada, como o nome de um livro, filme ou artigo, e costuma aparecer em itálico. Atenção à confusão frequente: a tag cite é para o título da obra, não para o nome da pessoa citada; o nome do autor vai em texto comum, geralmente acompanhado do título marcado.",
"Citar bem também é uma questão de honestidade e de direitos: trechos devem ser fiéis ao original, cortes devem ser indicados com reticências entre colchetes e a autoria deve estar clara. Depoimentos de clientes, muito usados em páginas comerciais, também são citações e podem usar blockquote com a atribuição de quem depôs. Com as tags certas, leitores de tela podem anunciar que aquele trecho é uma citação, e buscadores entendem melhor a relação entre o seu texto e as fontes.",
],
"code": """<article>
  <h1>O que dizem sobre estudar programação</h1>

  <blockquote cite="https://exemplo.com/entrevista-ana">
    <p>Aprender a programar mudou minha relação com o trabalho.
       Hoje resolvo em minutos tarefas que levavam horas.</p>
    <footer>— Ana Souza, aluna do curso de HTML</footer>
  </blockquote>

  <p>Como resume a professora, <q cite="https://exemplo.com/aula-1">programar
  é ensinar o computador a repetir o que você já sabe fazer</q>.</p>

  <p>A frase aparece no livro <cite>Programação para Todos</cite>,
     de Carlos Mendes.</p>
</article>""",
"code_explanation": [
"`<blockquote cite=\"https://exemplo.com/entrevista-ana\">` — citação em bloco, com o endereço da fonte guardado no atributo cite.",
"`<footer>— Ana Souza, aluna do curso de HTML</footer>` — atribuição de quem disse, dentro do bloco citado.",
"`<q cite=\"https://exemplo.com/aula-1\">programar é ensinar...</q>` — citação curta dentro da frase; as aspas são acrescentadas pelo navegador.",
"`<cite>Programação para Todos</cite>` — a tag cite marca o título da obra, não o nome do autor.",
"O nome Carlos Mendes fica em texto comum, pois a tag cite não serve para pessoas.",
],
"example2_title": "Aplicando numa página de uma editora",
"example2_context": "A página de lançamento de um livro reúne um trecho da obra, uma frase de resenha de jornal e a referência completa da publicação. Cada elemento pede uma marcação diferente para a citação ficar clara.",
"code2": """<article>
  <h1>Lançamento: Marés de Agosto</h1>

  <blockquote>
    <p>O mar devolve tudo, menos o tempo que a gente
       deixou na areia.</p>
    <footer>— Trecho de <cite>Marés de Agosto</cite>, de Lúcia Prado</footer>
  </blockquote>

  <p>A crítica chamou o romance de <q>uma estreia luminosa
     e madura</q> em sua resenha de domingo.</p>
</article>""",
"example2_explanation": "O trecho do livro é um blockquote, com atribuição no rodapé do bloco e o título da obra marcado com cite. A frase da resenha, curta e integrada à frase, usa q, ganhando aspas automáticas. Assim, quem lê distingue a voz da autora, a voz da crítica e a voz da editora sem nenhuma confusão.",
"hands_on": [
"Crie uma página com um depoimento longo marcado em blockquote e a atribuição num rodapé dentro do bloco.",
"Adicione o atributo cite ao blockquote apontando para um endereço fictício da fonte.",
"Escreva uma frase com uma citação curta usando q e observe as aspas que o navegador acrescenta sozinho.",
"Remova as aspas digitadas manualmente ao redor do q, se houver, e confirme que não ficam duplicadas.",
"Marque o título de um livro citado usando a tag cite e confira a apresentação em itálico.",
"Troque temporariamente o lang da página para inglês e observe a mudança no estilo das aspas do q.",
],
"exercise": "Crie um bloco de página de curso contendo: um depoimento de aluno em blockquote com atribuição, uma frase curta da coordenadora citada com q dentro de um parágrafo e a referência a um livro usado no curso com o título marcado em cite.",
"solution_code": """<section>
  <h2>Quem já estudou aqui</h2>

  <blockquote>
    <p>Em três meses saí do zero e publiquei meu primeiro site.
       As aulas práticas fizeram toda a diferença.</p>
    <footer>— Rafael Costa, aluno da turma de 2025</footer>
  </blockquote>

  <p>Nossa coordenadora resume a proposta: <q>aprender fazendo,
     um projeto de cada vez</q>.</p>

  <p>Leitura complementar: <cite>HTML e CSS: Projete e Construa
     Websites</cite>, de Jon Duckett.</p>
</section>""",
"solution_explanation": "O depoimento longo usa blockquote com atribuição no rodapé, a frase da coordenadora entra na frase com q e aspas automáticas, e o título do livro é marcado com cite, enquanto o nome do autor fica em texto comum. Cada voz está identificada pela marcação adequada ao seu tamanho e papel.",
"challenge": "Monte uma página de citações com cinco frases famosas, cada uma em blockquote com autor e obra marcados corretamente, e adicione o atributo cite com a fonte de cada uma. Verifique a fidelidade dos trechos antes de publicar.",
"common_error": "O erro mais comum é usar blockquote só para recuar um texto que não é citação, como um aviso ou um parágrafo de destaque: isso confunde leitores de tela e buscadores. Outro erro é colocar o nome da pessoa dentro da tag cite, quando ela serve para o título da obra. E há quem digite aspas ao redor do q, gerando aspas duplicadas. Para diagnosticar, pergunte se o trecho é voz de outra pessoa e confira quem está dentro de cada tag.",
"quiz": [
{"question": "Qual é a diferença entre blockquote e q?", "answer": "Blockquote é para citações em bloco, separadas do texto; q é para citações curtas dentro da frase.", "explanation": "O q ainda ganha aspas automáticas do navegador, no estilo do idioma da página."},
{"question": "O que a tag cite deve marcar?", "answer": "O título da obra citada, como um livro ou filme, e não o nome da pessoa.", "explanation": "O autor é indicado em texto comum, ao lado do título marcado."},
{"question": "Para que serve o atributo cite no blockquote?", "answer": "Guardar o endereço da fonte original da citação, de forma invisível na página.", "explanation": "Ele ajuda máquinas a relacionar o trecho citado com a sua origem."},
],
"summary": "Você aprendeu a usar blockquote para citações em bloco, q para citações curtas com aspas automáticas e cite para títulos de obras, além do atributo cite com o endereço da fonte. Atribuição clara e fidelidade ao original completam a citação bem feita. Cada voz no texto passa a estar devidamente identificada.",
"next_bridge": "Assim como citações têm tags próprias, trechos de código e teclas também. A próxima aula apresenta code, pre e kbd para mostrar código na página.",
},
{
"number": 43,
"title": "Código na página: code, pre e kbd",
"objective": "Ao final desta aula, você saberá exibir trechos de código com code e pre preservando espaços e quebras de linha, indicar teclas e comandos com kbd e samp, e escapar os sinais do código para ele aparecer como texto.",
"explanation": [
"Mostrar código dentro de uma página é uma necessidade comum em tutoriais, documentações e blogs de programação. A tag code marca um trecho de código em linha, como o nome de uma tag ou de uma função citada no meio da frase, e os navegadores o exibem em fonte monoespaçada. Quando o código tem várias linhas, com indentação e quebras que importam, ele vai dentro de um pre, que preserva espaços e quebras exatamente como escritos, geralmente com um code dentro dele combinando os dois significados.",
"O detalhe que mais confunde quem começa é o escape: dentro de code e pre, o navegador continua interpretando tags normalmente. Para mostrar o texto de uma tag HTML como exemplo, é preciso escapar os sinais de menor e maior com entidades, como você aprendeu na aula de caracteres especiais. Sem isso, o exemplo vira elemento de verdade ou some da página. O pre preserva a formatação, mas não desliga a interpretação do HTML, e essa distinção é a chave para exibir código sem surpresas.",
"Além do código, há tags para a interação com o computador. A tag kbd marca o que a pessoa digita ou pressiona, como teclas e combinações: Ctrl mais S para salvar, por exemplo, com cada tecla num kbd. A tag samp marca a saída de um programa, como a mensagem que aparece no terminal. E a tag var representa uma variável numa expressão. Usar essas marcas deixa as instruções mais claras para pessoas e permite que leitores de tela e estilos tratem cada parte de forma adequada.",
"Na apresentação, blocos de código costumam receber fundo diferenciado, rolagem horizontal quando as linhas são longas e, em sites maiores, coloração de sintaxe feita por JavaScript ou no servidor. Cuide para o bloco não estourar a largura em telas pequenas e para o texto continuar selecionável e copiável, pois copiar o exemplo é o uso mais comum. Também vale indicar a linguagem do trecho, por exemplo com uma classe como language-html, convenção que as ferramentas de coloração reconhecem.",
],
"code": """<p>Para criar um parágrafo, use a tag <code>&lt;p&gt;</code>
   e feche com <code>&lt;/p&gt;</code>.</p>

<pre><code class="language-html">&lt;ul&gt;
  &lt;li&gt;Primeiro item&lt;/li&gt;
  &lt;li&gt;Segundo item&lt;/li&gt;
&lt;/ul&gt;</code></pre>

<p>Salve o arquivo com <kbd>Ctrl</kbd> + <kbd>S</kbd> e
   recarregue a página com <kbd>F5</kbd>.</p>

<p>O terminal respondeu: <samp>Servidor iniciado na porta 3000</samp>.</p>""",
"code_explanation": [
"`<code>&lt;p&gt;</code>` — código em linha no meio da frase, com os sinais escapados para aparecerem como texto.",
"`<pre><code class=\"language-html\">` — bloco de código com formatação preservada e a linguagem indicada na classe.",
"`&lt;ul&gt;` e os itens indentados — as quebras e os espaços do exemplo são mantidos pelo pre, linha a linha.",
"`<kbd>Ctrl</kbd> + <kbd>S</kbd>` — cada tecla da combinação marcada separadamente com kbd.",
"`<samp>Servidor iniciado na porta 3000</samp>` — saída do programa marcada com samp, distinta do que foi digitado.",
],
"example2_title": "Aplicando numa página de ajuda de um editor",
"example2_context": "A página de ajuda de um editor de textos ensina atalhos de teclado e mostra um exemplo de configuração. As instruções precisam distinguir claramente o que a pessoa pressiona, o que ela escreve e o que o programa responde.",
"code2": """<article>
  <h1>Atalhos essenciais</h1>
  <p>Para buscar no documento, pressione
     <kbd>Ctrl</kbd> + <kbd>F</kbd> e digite o termo.</p>
  <p>Para desfazer, use <kbd>Ctrl</kbd> + <kbd>Z</kbd>.</p>

  <h2>Arquivo de configuração</h2>
  <pre><code>{
  "tema": "escuro",
  "fonte": 16
}</code></pre>
  <p>Ao salvar, o editor mostra: <samp>Configuração aplicada</samp>.</p>
</article>""",
"example2_explanation": "As combinações de teclas usam kbd para cada tecla, o bloco de configuração usa pre com code para preservar a indentação do JSON e a mensagem do editor usa samp. Quem lê sabe, só pela marcação, o que deve pressionar, o que deve escrever e o que deve esperar como resposta.",
"hands_on": [
"Crie uma página explicando uma tag HTML, citando o nome dela com code em linha e os sinais escapados.",
"Adicione um bloco pre com code mostrando uma lista HTML de três itens, escapando todos os sinais.",
"Abra a página e confira se a indentação do exemplo foi preservada exatamente como escrita.",
"Escreva instruções com combinações de teclas usando kbd para cada tecla.",
"Adicione uma saída de programa fictícia marcada com samp.",
"Retire o escape de uma linha do exemplo, recarregue e observe o trecho virar elemento ou desaparecer, para fixar o aprendizado.",
],
"exercise": "Crie um mini tutorial ensinando a criar um link: parágrafo citando a tag com code em linha, bloco pre com code mostrando o exemplo completo escapado, instrução de salvar com kbd e a mensagem de sucesso do navegador ou editor com samp.",
"solution_code": """<article>
  <h1>Como criar um link</h1>
  <p>Links são criados com a tag <code>&lt;a&gt;</code>,
     usando o atributo <code>href</code> para o destino.</p>

  <pre><code class="language-html">&lt;a href="https://exemplo.com"&gt;
  Visite o site
&lt;/a&gt;</code></pre>

  <p>Salve com <kbd>Ctrl</kbd> + <kbd>S</kbd> e abra o arquivo
     no navegador.</p>
  <p>Se estiver tudo certo, o link aparece sublinhado e clicável.</p>
</article>""",
"solution_explanation": "O tutorial cita a tag e o atributo com code em linha, mostra o exemplo completo em pre com code e todos os sinais escapados, e marca a combinação de teclas com kbd. A classe language-html prepara o bloco para uma eventual coloração de sintaxe. Quem lê pode copiar o exemplo e obter exatamente o código pretendido.",
"challenge": "Crie uma página de referência com três blocos de código em linguagens diferentes, indicando a linguagem na classe de cada um, e estilize os blocos com fundo escuro, rolagem horizontal e fonte monoespaçada legível no celular.",
"common_error": "O erro mais comum é esquecer de escapar os sinais do código de exemplo: a tag mostrada vira elemento de verdade, o exemplo some ou a página quebra de forma misteriosa. Outro erro é usar pre para qualquer texto que se quer com espaços, mesmo sem ser código pré-formatado, perdendo o significado. Para diagnosticar, compare o código-fonte com a tela: se o exemplo não aparece como texto, faltou escape.",
"quiz": [
{"question": "Qual é a diferença entre code e pre?", "answer": "Code marca código em linha; pre preserva espaços e quebras de um bloco pré-formatado.", "explanation": "Blocos de código combinam os dois: um code dentro de um pre."},
{"question": "Por que escapar os sinais num exemplo de HTML?", "answer": "Porque o navegador interpretaria as tags do exemplo como elementos de verdade.", "explanation": "Com entidades, os sinais aparecem como texto, que é o objetivo do exemplo."},
{"question": "Para que serve a tag kbd?", "answer": "Marcar o que a pessoa digita ou pressiona, como teclas e combinações.", "explanation": "Ela distingue a entrada da pessoa da saída do programa, marcada com samp."},
],
"summary": "Você aprendeu a mostrar código em linha com code, blocos formatados com pre e code, teclas com kbd e saídas com samp. O escape dos sinais é indispensável para o exemplo aparecer como texto. Com essas marcas, tutoriais e documentações ficam claros para pessoas e máquinas.",
"next_bridge": "Continuando nas tags de texto com significado, a próxima aula apresenta abbr para abreviações, dfn para termos definidos e mark para destaques relevantes.",
},
{
"number": 44,
"title": "Abreviações e destaques: abbr, dfn e mark",
"objective": "Ao final desta aula, você saberá marcar abreviações e siglas com abbr e seu significado expandido, definir termos com dfn em textos e glossários e destacar trechos relevantes com mark, como em resultados de busca.",
"explanation": [
"A tag abbr marca uma abreviação ou sigla, e o atributo title guarda a forma expandida: HTML com title igual a HyperText Markup Language, por exemplo. A boa prática editorial é apresentar a forma completa na primeira ocorrência, seguida da sigla entre parênteses, e depois usar a sigla marcada com abbr. Isso ajuda quem está chegando ao assunto e também leitores de tela, que podem soletrar siglas desconhecidas. Como o title tem limitações em telas de toque, a expansão não deve depender só dele: a primeira menção por extenso resolve para todo mundo.",
"A tag dfn marca o termo que está sendo definido naquele ponto do texto, como num glossário ou na primeira explicação de um conceito. A definição é o parágrafo ou item que contém o dfn, e o termo marcado é a palavra sendo definida. Num glossário bem feito, cada verbete combina dfn com a explicação, e outros pontos do texto podem linkar para a definição usando o id do dfn. Isso cria uma rede de referências internas muito útil em documentações e cursos, onde os termos se apoiam uns nos outros.",
"Já a tag mark destaca um trecho relevante num contexto específico, como o termo procurado dentro dos resultados de uma busca ou a parte de um texto que responde a uma pergunta. Os navegadores pintam o mark de amarelo por padrão, como um marca-texto. A diferença para o strong é importante: strong indica importância dentro do conteúdo, enquanto mark indica relevância para a situação atual de quem lê. O mesmo trecho pode ou não estar marcado dependendo da busca feita, e é exatamente esse caráter temporário e contextual que define o mark.",
"Essas três tags são exemplos de marcação de significado fino: não mudam quase nada visualmente, mas dizem às máquinas e às tecnologias assistivas o que cada trecho é. Usadas com critério, melhoram glossários, resultados de busca, textos técnicos e materiais de estudo. Usadas em excesso, marcando cada sigla repetida dezenas de vezes, viram ruído no código. Marque a primeira ocorrência e os pontos realmente relevantes, e deixe o restante do texto fluir naturalmente.",
],
"code": """<article>
  <h1>O que é HTML</h1>
  <p><dfn id="termo-html"><abbr title="HyperText Markup Language">HTML</abbr></dfn>
     é a linguagem de marcação usada para estruturar páginas da web.</p>
  <p>Com <abbr title="Cascading Style Sheets">CSS</abbr>, definimos
     a aparência; com JavaScript, o comportamento.</p>
  <p>Numa busca por <q>marcação</q>, o resultado destacaria
     a palavra <mark>marcação</mark> neste parágrafo.</p>
</article>""",
"code_explanation": [
"`<dfn id=\"termo-html\">` — marca o termo sendo definido e ganha um id para receber links de outros pontos do texto.",
"`<abbr title=\"HyperText Markup Language\">HTML</abbr>` — a sigla com sua forma expandida no title, dentro da definição.",
"`<abbr title=\"Cascading Style Sheets\">CSS</abbr>` — outra sigla marcada na primeira ocorrência, com expansão disponível.",
"`<mark>marcação</mark>` — destaque contextual do termo buscado, como num resultado de pesquisa.",
"A definição completa está no parágrafo que contém o dfn, que é como a tag foi pensada para funcionar.",
],
"example2_title": "Aplicando num glossário de um curso",
"example2_context": "Um curso de finanças pessoais mantém um glossário com termos como juros compostos e reserva de emergência. As aulas linkam para as definições, e a busca interna destaca o termo procurado nos resultados.",
"code2": """<section>
  <h1>Glossário</h1>
  <dl>
    <dt><dfn id="juros-compostos">Juros compostos</dfn></dt>
    <dd>Juros calculados sobre o valor inicial somado aos
        juros acumulados dos períodos anteriores.</dd>

    <dt><dfn id="reserva">Reserva de emergência</dfn></dt>
    <dd>Valor guardado para imprevistos, equivalente a alguns
        meses de despesas essenciais.</dd>
  </dl>

  <p>Resultado da busca por <q>juros</q>:
     <mark>Juros</mark> compostos fazem o dinheiro render
     sobre o próprio rendimento.</p>
</section>""",
"example2_explanation": "Cada verbete usa dfn com id, permitindo que as aulas linkem direto para a definição, como glossario.html#juros-compostos. A lista de descrição organiza termo e explicação com clareza. No resultado de busca, o mark destaca exatamente o termo procurado, sem afirmar que ele é mais importante que o restante do texto.",
"hands_on": [
"Crie um parágrafo definindo um termo técnico com dfn e id, seguido da explicação completa.",
"Marque duas siglas do texto com abbr e o significado expandido no title.",
"Passe o mouse sobre uma sigla para ver a expansão e depois tente acessá-la num celular, notando a limitação do title.",
"Reescreva a primeira ocorrência da sigla por extenso, com a sigla entre parênteses, para ninguém depender do title.",
"Simule um resultado de busca destacando o termo procurado com mark dentro de uma frase.",
"Crie um link de outro parágrafo apontando para o id da definição e teste o salto até o glossário.",
],
"exercise": "Crie um pequeno glossário com dois termos definidos usando dfn e id, um parágrafo que use uma sigla marcada com abbr e expansão, e um exemplo de resultado de busca com o termo destacado em mark.",
"solution_code": """<section>
  <h1>Glossário de culinária</h1>
  <dl>
    <dt><dfn id="refogar">Refogar</dfn></dt>
    <dd>Cozinhar rapidamente em pouca gordura, mexendo sempre.</dd>
    <dt><dfn id="banho-maria">Banho-maria</dfn></dt>
    <dd>Cozinhar com o calor indireto da água quente.</dd>
  </dl>

  <p>Receitas de <abbr title="Organização Mundial da Saúde">OMS</abbr>
     recomendam reduzir o sal; ao <a href="#refogar">refogar</a>,
     capriche nos temperos naturais.</p>

  <p>Busca por <q>refogar</q>: aprenda a <mark>refogar</mark>
     legumes sem perder a textura.</p>
</section>""",
"solution_explanation": "Os verbetes usam dfn com id dentro da lista de descrição, a sigla aparece marcada com abbr e sua expansão, e o link interno leva do parágrafo à definição de refogar. O resultado de busca usa mark apenas no termo procurado, mostrando o caráter contextual do destaque.",
"challenge": "Transforme um texto seu com muitas siglas numa versão acessível: expanda cada sigla na primeira ocorrência, marque com abbr e crie um glossário linkado para os termos técnicos. Conte quantas siglas um leitor novo encontraria sem explicação na versão original.",
"common_error": "O erro mais comum é usar mark como se fosse um destaque decorativo permanente, no lugar de strong: mark é para relevância contextual, como o termo de uma busca, e não para importância no conteúdo. Outro erro é depender só do title do abbr para explicar a sigla, deixando quem usa celular sem acesso à expansão. Para diagnosticar, pergunte se o destaque mudaria conforme a busca da pessoa e se a sigla foi apresentada por extenso ao menos uma vez.",
"quiz": [
{"question": "Para que serve a tag abbr?", "answer": "Marcar abreviações e siglas, com a forma expandida no atributo title.", "explanation": "A primeira ocorrência deve trazer a forma completa no texto, sem depender só do title."},
{"question": "O que a tag dfn marca?", "answer": "O termo que está sendo definido naquele ponto do texto.", "explanation": "A definição é o parágrafo ou item que contém o dfn, comum em glossários."},
{"question": "Qual é a diferença entre mark e strong?", "answer": "Mark indica relevância no contexto atual, como um termo buscado; strong indica importância no conteúdo.", "explanation": "O mesmo trecho pode estar marcado numa busca e não em outra."},
],
"summary": "Você aprendeu a marcar siglas com abbr e expansão, termos definidos com dfn em glossários linkáveis e destaques contextuais com mark. São marcas de significado fino que ajudam leitores, buscadores e tecnologias assistivas. Use com critério, na primeira ocorrência e nos pontos relevantes.",
"next_bridge": "Voltando ao conteúdo visual, a próxima aula trata de imagens responsivas com picture e srcset, servindo o arquivo certo para cada tela.",
},
{
"number": 45,
"title": "Imagens responsivas: picture e srcset",
"objective": "Ao final desta aula, você saberá oferecer imagens em vários tamanhos com srcset e sizes, trocar a imagem conforme a tela com a tag picture e economizar dados sem perder qualidade em celulares e monitores grandes.",
"explanation": [
"Uma mesma imagem precisa funcionar num celular pequeno e num monitor grande. Se você servir sempre o arquivo enorme, o celular gasta dados e tempo à toa; se servir sempre o pequeno, o monitor mostra uma imagem borrada. As imagens responsivas resolvem isso oferecendo várias versões do mesmo arquivo e deixando o navegador escolher a mais adequada para a tela e a densidade de pixels do aparelho. Quem decide é o navegador, que conhece a largura da janela, a resolução e até a qualidade da conexão.",
"A ferramenta mais comum é o atributo srcset na própria tag img, listando os arquivos com suas larguras reais, como foto-400.jpg 400w e foto-800.jpg 800w. Junto dele, o atributo sizes informa quanto espaço a imagem ocupará no layout em diferentes larguras de tela, por exemplo cem por cento da janela no celular e metade dela em telas maiores. Com essas duas informações, o navegador calcula qual arquivo basta e baixa só ele. O src comum continua presente como reserva para navegadores antigos.",
"Quando a troca não é só de tamanho, mas de conteúdo, entra a tag picture. Ela envolve uma ou mais tags source com condições no atributo media e uma img final obrigatória, que é quem realmente exibe a imagem e carrega o alt. Com picture, você pode mostrar um recorte vertical e focado no celular e a foto panorâmica completa no computador, algo que o srcset sozinho não faz, pois ele só varia a resolução da mesma imagem. O picture também serve para oferecer formatos modernos, como WebP ou AVIF, com reserva em JPG para navegadores sem suporte.",
"Na prática, prepare as versões da imagem em larguras que façam sentido para o seu layout, como 400, 800 e 1200 pixels, comprimidas adequadamente. Não adianta declarar srcset se todos os arquivos forem igualmente pesados. Também mantenha o alt descritivo na img, pois é ele que leitores de tela anunciam, qualquer que seja a versão escolhida. E lembre que imagens responsivas são uma otimização de entrega: o conteúdo e o significado continuam os mesmos, só muda o arquivo baixado.",
],
"code": """<img
  src="foto-800.jpg"
  srcset="foto-400.jpg 400w,
          foto-800.jpg 800w,
          foto-1200.jpg 1200w"
  sizes="(max-width: 600px) 100vw,
         (max-width: 1000px) 50vw,
         800px"
  alt="Praia ao entardecer com barcos de pesca"
  width="1200" height="675">

<picture>
  <source media="(max-width: 600px)" srcset="capa-vertical.jpg">
  <source media="(min-width: 601px)" srcset="capa-panoramica.jpg">
  <img src="capa-panoramica.jpg" alt="Vista panorâmica da cidade ao amanhecer">
</picture>""",
"code_explanation": [
"`srcset=\"foto-400.jpg 400w, foto-800.jpg 800w, foto-1200.jpg 1200w\"` — lista as versões disponíveis com a largura real de cada arquivo.",
"`sizes=\"(max-width: 600px) 100vw, (max-width: 1000px) 50vw, 800px\"` — informa o espaço que a imagem ocupará conforme a largura da tela.",
"`src=\"foto-800.jpg\"` — arquivo de reserva para navegadores que não entendem srcset.",
"`<picture>` com `<source media=\"(max-width: 600px)\" ...>` — no celular, mostra o recorte vertical; em telas maiores, o panorâmico.",
"`<img src=\"capa-panoramica.jpg\" alt=\"...\">` dentro do picture — a img é obrigatória e carrega o texto alternativo.",
"`width` e `height` declarados — reservam o espaço da imagem e evitam que a página pule durante o carregamento.",
],
"example2_title": "Aplicando numa loja de roupas",
"example2_context": "Uma loja de roupas mostra fotos de produtos em grade: no celular, cada foto ocupa quase a tela toda; no computador, ocupa um quarto da largura. Servir a foto gigante para todo mundo deixaria a página lenta justamente para quem compra pelo celular.",
"code2": """<article class="produto">
  <img
    src="camiseta-600.jpg"
    srcset="camiseta-300.jpg 300w,
            camiseta-600.jpg 600w,
            camiseta-900.jpg 900w"
    sizes="(max-width: 600px) 90vw, 300px"
    alt="Camiseta azul-marinho de algodão, vista de frente"
    width="600" height="750" loading="lazy">
  <h3>Camiseta azul-marinho</h3>
  <p>R$ 79,90</p>
</article>""",
"example2_explanation": "O sizes avisa que, no celular, a foto ocupa noventa por cento da largura da tela, e no computador apenas trezentos pixels. Com isso, o navegador do celular com tela de alta densidade pode escolher a versão de 600, enquanto o computador baixa a de 300, economizando dados sem perder nitidez. O loading preguiçoso ainda adia as fotos fora da tela.",
"hands_on": [
"Prepare três versões de uma foto sua, com larguras de 400, 800 e 1200 pixels, usando um editor de imagens.",
"Crie uma página com a imagem usando srcset com as três versões e o src de reserva.",
"Adicione o sizes indicando ocupação total no celular e metade da tela em janelas maiores.",
"Abra a página, redimensione a janela e observe na aba de rede qual arquivo é baixado em cada largura.",
"Monte um picture que mostre um recorte diferente em telas estreitas e teste estreitando a janela.",
"Confira que o alt continua presente e descreve a imagem, qualquer que seja a versão exibida.",
],
"exercise": "Crie a imagem principal de uma página de receita usando srcset com três larguras e sizes adequados para celular e computador. Depois, crie uma versão com picture que mostre um recorte vertical no celular. Ambas com alt descritivo e dimensões declaradas.",
"solution_code": """<img
  src="bolo-800.jpg"
  srcset="bolo-400.jpg 400w,
          bolo-800.jpg 800w,
          bolo-1200.jpg 1200w"
  sizes="(max-width: 700px) 100vw, 700px"
  alt="Bolo de cenoura fatiado com cobertura de chocolate"
  width="1200" height="800">

<picture>
  <source media="(max-width: 700px)" srcset="bolo-vertical.jpg">
  <img src="bolo-1200.jpg"
       alt="Bolo de cenoura fatiado com cobertura de chocolate"
       width="1200" height="800">
</picture>""",
"solution_explanation": "A primeira versão usa srcset e sizes para o navegador escolher a largura ideal conforme a tela, mantendo a mesma foto. A segunda usa picture para trocar o recorte no celular, onde a imagem vertical aproveita melhor o espaço. Nas duas, o alt descreve o conteúdo e as dimensões reservam o espaço, evitando saltos de layout.",
"challenge": "Adicione ao picture uma fonte em formato WebP com type declarado e reserva em JPG, e compare o peso dos arquivos. Pesquise também como declarar densidades com 1x e 2x para ícones e logotipos.",
"common_error": "O erro mais comum é declarar o srcset sem o sizes: sem saber o espaço que a imagem ocupará, o navegador supõe a largura total da tela e baixa arquivos maiores que o necessário. Outro erro é esquecer a img dentro do picture, deixando o bloco sem imagem e sem alt. Para diagnosticar, observe na aba de rede qual arquivo foi baixado em cada largura de janela e confira se ele combina com o espaço real da imagem.",
"quiz": [
{"question": "Qual é o papel do srcset?", "answer": "Listar versões da imagem com suas larguras, para o navegador escolher a mais adequada.", "explanation": "A escolha considera a tela, a densidade de pixels e até a conexão."},
{"question": "Para que serve o atributo sizes?", "answer": "Informar quanto espaço a imagem ocupará no layout em diferentes larguras de tela.", "explanation": "Sem ele, o navegador supõe a largura total e pode baixar arquivos grandes demais."},
{"question": "Quando usar picture em vez de só srcset?", "answer": "Quando a troca é de conteúdo ou recorte conforme a tela, ou para oferecer formatos modernos com reserva.", "explanation": "O srcset varia a resolução da mesma imagem; o picture troca a própria imagem."},
],
"summary": "Você aprendeu a oferecer imagens em vários tamanhos com srcset e sizes e a trocar recortes e formatos com picture, mantendo alt e dimensões. O navegador escolhe o arquivo certo para cada aparelho, economizando dados sem perder qualidade. Imagem responsiva é respeito pelo tempo e pelo plano de dados de quem visita.",
"next_bridge": "Além de fotos, a web usa desenhos vetoriais que escalam sem perder qualidade. A próxima aula apresenta o SVG inline, desenhado diretamente no HTML.",
},
{
"number": 46,
"title": "SVG inline",
"objective": "Ao final desta aula, você saberá inserir desenhos vetoriais SVG diretamente no HTML, desenhar formas básicas como círculos, retângulos e caminhos, controlar cores com CSS e tornar o gráfico acessível com título e descrição.",
"explanation": [
"SVG é um formato de desenho vetorial: em vez de guardar pixels, ele guarda instruções de formas, como círculos, linhas e curvas, que o navegador desenha em qualquer tamanho sem perder nitidez. Quando o SVG vai inline, ou seja, escrito diretamente dentro do HTML com a tag svg, ele vira parte do documento: pode ser estilizado com CSS, animado, e suas cores podem herdar do texto ao redor. É a técnica ideal para ícones, logotipos, ilustrações simples e gráficos que precisam ficar perfeitos em qualquer tela.",
"A estrutura começa com a tag svg e o atributo viewBox, que define o sistema de coordenadas do desenho, como uma folha quadriculada invisível: viewBox igual a 0 0 100 100 significa uma área de cem por cem unidades, que será esticada ou encolhida para caber no espaço da página. Dentro vão as formas: circle com centro e raio, rect com posição e tamanho, line, polyline, polygon e o poderoso path, que desenha qualquer contorno com comandos de mover, linha e curva. Os atributos fill e stroke controlam preenchimento e contorno.",
"Como o SVG inline é parte do documento, o CSS alcança suas formas: você pode mudar a cor de um ícone ao passar o mouse, fazer o logotipo herdar a cor do texto com currentColor e até animar partes do desenho. Isso não é possível quando o SVG é carregado como imagem comum pela tag img, caso em que ele é um arquivo fechado. A escolha depende do uso: ícones de interface e logotipos pedem inline; ilustrações grandes e reaproveitadas em muitas páginas podem ir como arquivo, para aproveitar o cache.",
"Acessibilidade em SVG pede atenção porque, para o leitor de tela, um desenho sem marcação é silêncio ou ruído. Se o gráfico transmite informação, dê a ele role igual a img e um título com a tag title dentro do svg, ligado por aria-labelledby, além de uma descrição quando necessário. Se o ícone é apenas decorativo, acompanhando um texto que já diz tudo, esconda-o das tecnologias assistivas com aria-hidden igual a true, para não duplicar a informação. Ícones que são botões precisam de nome acessível no próprio botão, tema que voltará na aula de ARIA.",
],
"code": """<svg viewBox="0 0 100 100" width="120" height="120" role="img"
     aria-labelledby="titulo-sol">
  <title id="titulo-sol">Sol nascendo sobre colinas</title>
  <circle cx="50" cy="45" r="18" fill="#f59e0b"></circle>
  <path d="M0 80 Q 25 60 50 80 T 100 80 L100 100 L0 100 Z" fill="#2e7d32"></path>
  <line x1="50" y1="10" x2="50" y2="20" stroke="#f59e0b" stroke-width="4"></line>
  <line x1="20" y1="25" x2="27" y2="32" stroke="#f59e0b" stroke-width="4"></line>
  <line x1="80" y1="25" x2="73" y2="32" stroke="#f59e0b" stroke-width="4"></line>
</svg>

<button type="button" aria-label="Buscar">
  <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
    <circle cx="10" cy="10" r="6" fill="none" stroke="currentColor" stroke-width="2"></circle>
    <line x1="15" y1="15" x2="21" y2="21" stroke="currentColor" stroke-width="2"></line>
  </svg>
</button>""",
"code_explanation": [
"`<svg viewBox=\"0 0 100 100\" width=\"120\" height=\"120\">` — define a folha de coordenadas de cem por cem, exibida em 120 pixels sem perder nitidez.",
"`<title id=\"titulo-sol\">` dentro do svg, ligado por aria-labelledby — dá nome acessível ao desenho informativo.",
"`<circle cx=\"50\" cy=\"45\" r=\"18\" fill=\"#f59e0b\">` — o sol, um círculo com centro, raio e cor de preenchimento.",
"`<path d=\"M0 80 Q 25 60 50 80 T 100 80 ...\">` — as colinas, desenhadas com curvas no comando path.",
"`stroke=\"currentColor\"` no ícone de busca — o desenho herda a cor do texto do botão, facilitando temas e estados.",
"`aria-hidden=\"true\"` no ícone decorativo e aria-label no botão — o nome acessível fica no botão, sem duplicar informação.",
],
"example2_title": "Aplicando num gráfico de barras simples",
"example2_context": "Um relatório de vendas quer um gráfico de barras leve, sem biblioteca externa, que fique nítido em qualquer tela e possa ser lido por quem usa leitor de tela. Três barras em SVG resolvem, com os valores também em texto.",
"code2": """<figure>
  <svg viewBox="0 0 300 160" width="300" height="160" role="img"
       aria-labelledby="titulo-grafico">
    <title id="titulo-grafico">Vendas por trimestre: 40, 65 e 90 unidades</title>
    <rect x="30" y="80" width="50" height="60" fill="#90caf9"></rect>
    <rect x="125" y="55" width="50" height="85" fill="#42a5f5"></rect>
    <rect x="220" y="30" width="50" height="110" fill="#1d4ed8"></rect>
  </svg>
  <figcaption>Vendas cresceram de 40 para 90 unidades no ano.</figcaption>
</figure>""",
"example2_explanation": "Cada barra é um rect cuja altura representa o valor, desenhado sobre a mesma base. O título dentro do svg resume os números para leitores de tela, e a legenda visível reforça a conclusão do gráfico. Como é vetor, o gráfico pode crescer na tela sem borrar, e as cores podem ser ajustadas pelo CSS da página.",
"hands_on": [
"Crie uma página com um svg de viewBox 0 0 100 100 e desenhe um círculo colorido no centro.",
"Adicione um retângulo e uma linha, ajustando posições e tamanhos até formar um desenho simples, como uma casa.",
"Mude a largura de exibição do svg para 300 pixels e observe que o desenho continua nítido.",
"Use currentColor num ícone e mude a cor do texto ao redor com CSS para ver o ícone acompanhar.",
"Adicione title e role igual a img ao desenho informativo e aria-hidden a um ícone decorativo.",
"Experimente um path com curvas para desenhar uma onda ou uma colina, ajustando os pontos aos poucos.",
],
"exercise": "Crie um ícone de coração em SVG inline para um botão de favoritar, com nome acessível no botão e ícone escondido das tecnologias assistivas. Depois, crie uma ilustração simples de uma estrela com título acessível próprio.",
"solution_code": """<button type="button" aria-label="Adicionar aos favoritos">
  <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
    <path d="M12 21s-7-4.5-9.5-9C1 8 3 5 6.5 5c2 0 3.5 1 5.5 3
             2-2 3.5-3 5.5-3C21 5 23 8 21.5 12 19 16.5 12 21 12 21z"
          fill="currentColor"></path>
  </svg>
</button>

<svg viewBox="0 0 100 100" width="80" height="80" role="img"
     aria-labelledby="titulo-estrela">
  <title id="titulo-estrela">Estrela dourada de avaliação máxima</title>
  <polygon points="50,5 61,38 98,38 68,60 79,95 50,73 21,95 32,60 2,38 39,38"
           fill="#f59e0b"></polygon>
</svg>""",
"solution_explanation": "O botão carrega o nome acessível e o ícone fica com aria-hidden, pois é decorativo diante do rótulo. O coração é um path preenchido com currentColor, herdando a cor do botão. Já a estrela, que transmite informação sozinha, usa role igual a img e título próprio ligado por aria-labelledby.",
"challenge": "Desenhe um logotipo simples em SVG com duas formas e texto, crie uma versão que muda de cor ao passar o mouse usando CSS e teste o resultado em tamanhos de 16 e de 200 pixels para conferir a legibilidade.",
"common_error": "O erro mais comum é esquecer o viewBox: sem ele, as coordenadas não escalam e o desenho aparece cortado ou minúsculo ao mudar o tamanho. Outro erro é deixar ícones informativos sem título acessível, ou, ao contrário, deixar ícones decorativos anunciados, duplicando o texto do botão. Para diagnosticar, redimensione o svg e confira o desenho, e revise cada gráfico perguntando se ele informa ou apenas decora.",
"quiz": [
{"question": "Para que serve o viewBox no SVG?", "answer": "Define o sistema de coordenadas do desenho, permitindo escalar sem perder nitidez.", "explanation": "As formas são desenhadas nessa grade invisível e ajustadas ao espaço da página."},
{"question": "Qual é a vantagem do SVG inline sobre o arquivo em img?", "answer": "O desenho vira parte do documento e pode ser estilizado e animado com CSS.", "explanation": "Cores podem herdar do texto com currentColor e reagir a estados como o passar do mouse."},
{"question": "Como tornar um SVG informativo acessível?", "answer": "Com role igual a img e um título dentro do svg, ligado por aria-labelledby.", "explanation": "Ícones decorativos, ao contrário, devem usar aria-hidden para não duplicar informação."},
],
"summary": "Você aprendeu a desenhar com SVG inline usando viewBox, formas básicas e path, a estilizar com CSS e currentColor e a cuidar da acessibilidade com título ou aria-hidden conforme o papel do gráfico. Vetor inline é a escolha certa para ícones e ilustrações que precisam de nitidez em qualquer tamanho.",
"next_bridge": "Se o SVG desenha formas descritas no HTML, o canvas oferece uma tela em branco para desenhar com JavaScript. A próxima aula apresenta essa tag e seus usos.",
},
{
"number": 47,
"title": "Canvas: desenhando com HTML",
"objective": "Ao final desta aula, você saberá criar uma área de desenho com a tag canvas, desenhar formas e textos com o contexto 2D do JavaScript, entender a diferença para o SVG e oferecer conteúdo alternativo acessível.",
"explanation": [
"A tag canvas cria uma área retangular em branco na página, uma tela onde o JavaScript desenha pixel a pixel. Diferente do SVG, em que cada forma é um elemento do documento, no canvas o desenho é apenas tinta sobre a tela: depois de desenhado, o navegador não sabe mais o que é um círculo ou uma linha, apenas vê os pixels resultantes. Essa liberdade torna o canvas ideal para jogos, animações, edição de imagens, gráficos dinâmicos e qualquer desenho que muda muitas vezes por segundo.",
"O desenho acontece pelo contexto, obtido com getContext usando o modo 2d. Com ele, você define cores de preenchimento e contorno, desenha retângulos, caminhos, arcos e textos, e pode apagar e redesenhar a cena inteira a cada quadro de uma animação. Os atributos width e height do canvas definem a resolução interna da tela, em pixels, enquanto o CSS controla o tamanho de exibição; confundir os dois gera desenhos borrados ou esticados, um erro clássico de quem começa.",
"A escolha entre canvas e SVG depende do problema. Ícones, logotipos e gráficos com poucos elementos e necessidade de acessibilidade pedem SVG, pois cada forma pode ter título e responder a cliques. Já milhares de partículas, um jogo ou o tratamento de uma foto pedem canvas, que desenha rápido sem criar milhares de elementos. Também é comum combinar os dois: a interface em HTML e SVG, e a área de jogo ou de gráfico complexo em canvas.",
"Acessibilidade exige cuidado redobrado, porque o canvas, sozinho, não comunica nada a leitores de tela: é uma imagem sem descrição. Coloque conteúdo alternativo dentro da tag, como um parágrafo explicando o que seria desenhado, que aparece em navegadores sem suporte e pode ser lido por tecnologias assistivas. Dê ao canvas role igual a img e um aria-label quando ele representar uma imagem, e garanta que informações importantes do desenho também existam em texto na página, como os valores de um gráfico numa tabela.",
],
"code": """<canvas id="tela" width="400" height="200" role="img"
        aria-label="Desenho de uma casa com telhado vermelho e sol">
  <p>Seu navegador não suporta canvas. O desenho mostraria
     uma casa com telhado vermelho sob um sol amarelo.</p>
</canvas>

<script>
  const tela = document.getElementById('tela');
  const ctx = tela.getContext('2d');

  // Céu
  ctx.fillStyle = '#e3f2fd';
  ctx.fillRect(0, 0, 400, 200);

  // Sol
  ctx.fillStyle = '#f59e0b';
  ctx.beginPath();
  ctx.arc(340, 45, 25, 0, Math.PI * 2);
  ctx.fill();

  // Casa
  ctx.fillStyle = '#fff8e1';
  ctx.fillRect(140, 110, 120, 80);
  ctx.fillStyle = '#c62828';
  ctx.beginPath();
  ctx.moveTo(130, 110);
  ctx.lineTo(200, 65);
  ctx.lineTo(270, 110);
  ctx.closePath();
  ctx.fill();

  // Porta
  ctx.fillStyle = '#6d4c41';
  ctx.fillRect(185, 145, 30, 45);
</script>""",
"code_explanation": [
"`<canvas id=\"tela\" width=\"400\" height=\"200\" role=\"img\" aria-label=\"...\">` — a tela de desenho com resolução interna e nome acessível.",
"O parágrafo dentro do canvas — conteúdo alternativo para navegadores sem suporte e para tecnologias assistivas.",
"`const ctx = tela.getContext('2d')` — obtém o contexto de desenho bidimensional, a caixa de ferramentas da pintura.",
"`ctx.fillRect(0, 0, 400, 200)` — pinta o fundo com um retângulo preenchido na cor definida em fillStyle.",
"`ctx.arc(340, 45, 25, 0, Math.PI * 2)` — desenha o círculo do sol com centro, raio e volta completa.",
"`moveTo`, `lineTo` e `closePath` — traçam o triângulo do telhado ponto a ponto antes de preencher.",
],
"example2_title": "Aplicando num gráfico de barras desenhado",
"example2_context": "Um painel financeiro desenha as vendas do mês em barras que mudam conforme novos dados chegam. Como o desenho é refeito a cada atualização e pode ter muitas barras, o canvas é a escolha natural, com os valores também numa tabela acessível.",
"code2": """<canvas id="vendas" width="360" height="180" role="img"
        aria-label="Gráfico de barras das vendas: 40, 65, 90 e 55 unidades">
  <p>Vendas do mês: semana 1, 40; semana 2, 65; semana 3, 90; semana 4, 55.</p>
</canvas>

<script>
  const ctx = document.getElementById('vendas').getContext('2d');
  const valores = [40, 65, 90, 55];
  ctx.fillStyle = '#1d4ed8';
  valores.forEach(function (valor, indice) {
    const altura = valor * 1.6;
    ctx.fillRect(30 + indice * 85, 170 - altura, 55, altura);
  });
</script>""",
"example2_explanation": "Cada barra é um retângulo cuja altura vem do valor da semana, desenhado a partir da base do gráfico. Se os dados mudarem, basta limpar a tela e redesenhar, sem tocar na estrutura da página. O aria-label e o texto interno garantem que os números estejam disponíveis mesmo para quem não vê o desenho.",
"hands_on": [
"Crie uma página com um canvas de 400 por 200 e conteúdo alternativo em texto dentro da tag.",
"Obtenha o contexto 2d num script e pinte o fundo inteiro com fillRect numa cor clara.",
"Desenhe um círculo com arc e um retângulo com fillRect, mudando as cores entre um e outro.",
"Desenhe um triângulo com moveTo, lineTo e closePath e preencha-o.",
"Escreva um texto no canvas com fillText e ajuste a fonte pelo contexto.",
"Altere o tamanho de exibição pelo CSS sem mudar width e height e observe o efeito na nitidez do desenho.",
],
"exercise": "Crie um canvas que desenhe um semáforo: fundo escuro arredondado como retângulo, três círculos nas cores vermelho, amarelo e verde, com aria-label descrevendo o desenho e texto alternativo dentro da tag.",
"solution_code": """<canvas id="semaforo" width="120" height="320" role="img"
        aria-label="Semáforo com as luzes vermelha, amarela e verde">
  <p>Desenho de um semáforo com três luzes: vermelha, amarela e verde.</p>
</canvas>

<script>
  const ctx = document.getElementById('semaforo').getContext('2d');
  ctx.fillStyle = '#212121';
  ctx.fillRect(20, 10, 80, 300);

  const cores = ['#e53935', '#fdd835', '#43a047'];
  cores.forEach(function (cor, indice) {
    ctx.fillStyle = cor;
    ctx.beginPath();
    ctx.arc(60, 60 + indice * 100, 32, 0, Math.PI * 2);
    ctx.fill();
  });
</script>""",
"solution_explanation": "O corpo do semáforo é um retângulo escuro e as luzes são três círculos desenhados em laço, cada um com sua cor e posição calculada a partir do índice. O canvas tem role de imagem, aria-label descritivo e texto alternativo interno, cobrindo quem não vê o desenho. A resolução interna combina com o tamanho pretendido, evitando borrões.",
"challenge": "Anime uma bola quicando dentro do canvas: a cada quadro, limpe a tela, atualize a posição e redesenhe o círculo, invertendo a direção ao tocar nas bordas. Pesquise a função requestAnimationFrame para o laço de animação.",
"common_error": "O erro mais comum é definir o tamanho do canvas só pelo CSS, deixando a resolução interna no padrão de 300 por 150: o desenho sai esticado e borrado. Outro erro é esquecer o beginPath antes de um novo caminho, fazendo formas anteriores serem redesenhadas junto. Para diagnosticar, confira se width e height do atributo combinam com o tamanho de exibição e se cada forma independente começa um caminho novo.",
"quiz": [
{"question": "Qual é a diferença essencial entre canvas e SVG?", "answer": "No canvas, o desenho é tinta em pixels; no SVG, cada forma é um elemento do documento.", "explanation": "Por isso o canvas serve a jogos e animações, e o SVG a ícones e gráficos acessíveis."},
{"question": "Como se obtém a ferramenta de desenho do canvas?", "answer": "Com getContext usando o modo 2d, que devolve o contexto de desenho.", "explanation": "É pelo contexto que se definem cores e se desenham formas e textos."},
{"question": "Por que o canvas precisa de texto alternativo?", "answer": "Porque, sozinho, ele não comunica nada a leitores de tela; é só uma área de pixels.", "explanation": "Conteúdo interno, role de imagem e aria-label suprem essa descrição."},
],
"summary": "Você aprendeu a criar um canvas, desenhar com o contexto 2D usando retângulos, arcos e caminhos, e a distinguir resolução interna de tamanho de exibição. Também entendeu quando preferir canvas ou SVG e como dar descrição acessível ao desenho. É a porta de entrada para jogos, gráficos dinâmicos e animações.",
"next_bridge": "A acessibilidade apareceu em várias aulas; agora ela vira tema central. A próxima aula aprofunda o texto alternativo de imagens, indo além do básico.",
},
{
"number": 48,
"title": "Acessibilidade: texto alternativo avançado",
"objective": "Ao final desta aula, você saberá escrever textos alternativos adequados para imagens informativas, decorativas, funcionais e complexas, decidir quando o alt deve ficar vazio e evitar os erros que atrapalham leitores de tela.",
"explanation": [
"O atributo alt é a descrição da imagem para quem não a vê: pessoas cegas usando leitor de tela, conexões que falharam ao carregar o arquivo e buscadores que indexam conteúdo visual. Escrever um bom alt é uma habilidade de escrita, não de preenchimento burocrático. A pergunta que guia a decisão é: se esta imagem sumisse e ficasse só o texto, o que a pessoa precisaria saber para não perder nada do conteúdo? A resposta, em uma ou duas frases, é o alt. Se a imagem não acrescenta informação, a resposta pode ser nada, e o alt fica vazio de propósito.",
"Imagens decorativas, que servem só para enfeitar, como divisórias, texturas de fundo e ícones ao lado de um texto que já diz tudo, devem ter alt vazio, escrito como alt igual a aspas sem nada dentro. Isso instrui o leitor de tela a ignorar a imagem em silêncio. Muito diferente é esquecer o atributo: sem alt, alguns leitores anunciam o nome do arquivo, como IMG_2043 ponto jpg, o que é ruído puro. Alt vazio é uma decisão; alt ausente é um descuido, e os dois são tratados de formas opostas pelas tecnologias assistivas.",
"Imagens funcionais são aquelas que fazem algo: um logotipo que leva à página inicial, um ícone de lupa que abre a busca, uma foto que é link para o produto. Nesses casos, o alt deve descrever a função ou o destino, e não a aparência: logotipo da empresa, página inicial, em vez de desenho de uma folha verde. Quem navega por links ouve uma lista de destinos, e é o destino que precisa estar claro. Quando a imagem funcional está dentro de um link com texto visível ao lado, o alt pode ficar vazio para não duplicar a leitura.",
"Imagens complexas, como gráficos, infográficos e mapas, não cabem num alt curto. A estratégia é um alt breve identificando o conteúdo, acompanhado da informação completa em texto próximo: a tabela de dados do gráfico, a lista dos pontos do mapa, o resumo das conclusões do infográfico. Também evite começar o alt com imagem de ou foto de, pois o leitor já anuncia que é uma imagem; evite repetir a legenda visível, que será lida em seguida; e nunca encha o alt de palavras-chave para buscadores, o que prejudica justamente quem depende dele.",
],
"code": """<!-- Informativa: descreve o conteúdo relevante -->
<img src="equipe.jpg"
     alt="Equipe de cinco pessoas trabalhando ao redor de uma mesa com laptops">

<!-- Decorativa: alt vazio de propósito -->
<img src="divisoria-ondulada.png" alt="">

<!-- Funcional: descreve o destino do link -->
<a href="/">
  <img src="logo.svg" alt="JL Code — página inicial">
</a>

<!-- Ícone ao lado de texto: alt vazio para não duplicar -->
<a href="/busca">
  <img src="lupa.svg" alt=""> Buscar cursos
</a>

<!-- Complexa: alt breve + dados completos em texto -->
<figure>
  <img src="grafico-vendas.png"
       alt="Gráfico de barras das vendas trimestrais, detalhadas na tabela a seguir">
  <figcaption>Vendas por trimestre</figcaption>
</figure>
<table>
  <caption>Vendas em unidades</caption>
  <tr><th>Trimestre</th><th>Vendas</th></tr>
  <tr><td>Primeiro</td><td>40</td></tr>
  <tr><td>Segundo</td><td>65</td></tr>
  <tr><td>Terceiro</td><td>90</td></tr>
</table>""",
"code_explanation": [
"`alt=\"Equipe de cinco pessoas trabalhando...\"` — imagem informativa descrita pelo conteúdo que importa para o texto.",
"`alt=\"\"` na divisória — alt vazio intencional: o leitor de tela ignora a imagem decorativa em silêncio.",
"`alt=\"JL Code — página inicial\"` no logotipo — imagem funcional descrita pelo destino, não pela aparência.",
"`alt=\"\"` no ícone de lupa com texto ao lado — evita que o leitor anuncie a imagem e depois repita o mesmo sentido no texto.",
"`alt=\"Gráfico de barras..., detalhadas na tabela a seguir\"` — imagem complexa com identificação breve e dados completos em tabela.",
],
"example2_title": "Aplicando numa página de uma imobiliária",
"example2_context": "A página de um imóvel tem foto da fachada, foto da sala, um ícone decorativo de separação, o logotipo clicável e um mapa da região. Cada imagem pede um tratamento diferente de texto alternativo.",
"code2": """<header>
  <a href="/">
    <img src="logo-imobiliaria.svg" alt="Imobiliária Lar Certo — página inicial">
  </a>
</header>

<main>
  <h1>Casa com três quartos no Jardim das Flores</h1>
  <img src="fachada.jpg"
       alt="Fachada da casa com jardim gramado e garagem para dois carros">
  <img src="sala.jpg"
       alt="Sala de estar ampla com piso de madeira e janela para o jardim">
  <img src="separador.png" alt="">
  <figure>
    <img src="mapa.png"
         alt="Mapa da região; pontos de interesse listados abaixo">
    <figcaption>Localização e arredores</figcaption>
  </figure>
  <ul>
    <li>Escola municipal a 400 metros</li>
    <li>Mercado a 600 metros</li>
    <li>Parque do bairro a 800 metros</li>
  </ul>
</main>""",
"example2_explanation": "As fotos do imóvel são informativas e descrevem o que um comprador avaliaria visualmente: garagem, jardim, piso e luz natural. O separador decorativo tem alt vazio, o logotipo descreve o destino do link e o mapa, imagem complexa, ganha uma lista textual dos pontos de interesse. Nenhum alt repete a legenda nem começa com foto de.",
"hands_on": [
"Liste cinco imagens de uma página sua e classifique cada uma como informativa, decorativa, funcional ou complexa.",
"Reescreva o alt das informativas respondendo ao que a pessoa perderia se a imagem sumisse.",
"Coloque alt vazio nas decorativas e confira se nenhuma imagem ficou sem o atributo.",
"Verifique imagens dentro de links e ajuste o alt para descrever o destino, ou esvazie se houver texto ao lado.",
"Para um gráfico ou mapa, escreva o alt breve e a informação completa em texto próximo.",
"Desligue as imagens no navegador ou use um leitor de tela e percorra a página só pelo texto resultante.",
],
"exercise": "Escreva o HTML de uma página de produto com: foto principal informativa, ícone decorativo ao lado do preço, logotipo funcional no topo, foto de detalhe que também é link para a galeria e um gráfico de avaliações com os dados em texto.",
"solution_code": """<header>
  <a href="/">
    <img src="logo-loja.svg" alt="Loja Central — página inicial">
  </a>
</header>

<main>
  <h1>Mochila escolar reforçada</h1>
  <img src="mochila.jpg"
       alt="Mochila azul com três compartimentos e alças acolchoadas">
  <p><img src="etiqueta.png" alt=""> R$ 119,90</p>

  <a href="/galeria-mochila">
    <img src="mochila-detalhe.jpg" alt="Ver galeria de fotos da mochila">
  </a>

  <figure>
    <img src="avaliacoes.png"
         alt="Gráfico de avaliações dos clientes, detalhado a seguir">
    <figcaption>Avaliações dos clientes</figcaption>
  </figure>
  <p>Nota média de 4,8 em 5, com base em 230 avaliações.</p>
</main>""",
"solution_explanation": "A foto principal descreve as características que importam na compra, o ícone de etiqueta é decorativo com alt vazio e o logotipo anuncia o destino. A foto de detalhe, por ser link, descreve a ação de ver a galeria. O gráfico tem alt breve e o dado essencial, a nota média, está em texto logo abaixo.",
"challenge": "Audite a página inicial de um site que você usa e classifique as imagens pelo alt que elas têm, anotando quais estão ausentes, quais repetem a legenda e quais descrevem a aparência em vez da função. Reescreva os três piores exemplos.",
"common_error": "O erro mais comum é deixar o alt ausente ou preenchido com o nome do arquivo, fazendo o leitor de tela anunciar ruído. Outro erro frequente é descrever imagens decorativas com textos como enfeite bonito, interrompendo a leitura sem acrescentar nada, e repetir a legenda no alt, causando leitura duplicada. Para diagnosticar, percorra a página com as imagens desligadas: o texto que sobrar deve fazer sentido completo.",
"quiz": [
{"question": "Quando o alt deve ficar vazio?", "answer": "Em imagens decorativas e em ícones cujo sentido já está no texto ao lado.", "explanation": "Alt vazio instrui o leitor de tela a ignorar a imagem; alt ausente pode gerar anúncio do nome do arquivo."},
{"question": "Como descrever uma imagem que é um link?", "answer": "Pela função ou destino, como página inicial ou ver galeria, e não pela aparência.", "explanation": "Quem navega por links precisa saber para onde cada um leva."},
{"question": "Como tratar um gráfico complexo?", "answer": "Com alt breve de identificação e os dados completos em texto próximo, como uma tabela.", "explanation": "A informação do gráfico não cabe num alt curto e precisa estar disponível em texto."},
],
"summary": "Você aprendeu a classificar imagens em informativas, decorativas, funcionais e complexas e a escrever o alt adequado para cada caso, incluindo o alt vazio intencional. Também viu os erros de repetir legenda, começar com foto de e encher de palavras-chave. Bom texto alternativo é escrita a serviço de quem não vê a imagem.",
"next_bridge": "Quando o HTML sozinho não comunica tudo, entra o ARIA, conjunto de atributos que complementa a semântica. A próxima aula mostra quando usar aria-label e roles, e quando eles atrapalham.",
},
{
"number": 49,
"title": "ARIA: aria-label e quando usar roles",
"objective": "Ao final desta aula, você saberá usar aria-label e aria-labelledby para nomear elementos, entender o papel dos roles, reconhecer quando o HTML semântico já resolve e evitar os abusos de ARIA que pioram a acessibilidade.",
"explanation": [
"ARIA é um conjunto de atributos que complementa o HTML para comunicar a tecnologias assistivas aquilo que a marcação sozinha não diz: o nome de um botão que só tem ícone, o estado de um menu aberto ou fechado, a função de um componente personalizado. A primeira regra do ARIA é famosa: se um elemento HTML nativo já faz o trabalho, use-o em vez de reinventar com ARIA. Um button de verdade já é focável, responde a Enter e Espaço e é anunciado como botão; uma div com role igual a button precisa que você recrie tudo isso manualmente, e quase sempre algo fica faltando.",
"O uso mais comum e seguro é nomear elementos. O aria-label fornece um nome acessível quando não há texto visível, como num botão só com ícone de lupa, que recebe aria-label igual a Buscar. O aria-labelledby, por sua vez, aponta para o id de um texto que já existe na página, como o título de uma seção ou de um diálogo, reaproveitando o conteúdo visível. Prefira o labelledby quando houver texto visível adequado, pois ele mantém nome e tela em sincronia, e lembre que o aria-label substitui o conteúdo na leitura: num botão com texto visível, ele pode esconder justamente o que a pessoa vê.",
"Os roles declaram a função de um elemento, como navigation, dialog, tab ou alert. Muitos roles já são implícitos nos elementos semânticos: nav já é navegação, main já é o conteúdo principal, button já é botão. Declarar esses roles de novo é redundante e pode gerar inconsistência. Roles fazem sentido em componentes personalizados que o HTML não oferece, como abas, árvores e grades interativas, e nesses casos vêm acompanhados de estados e propriedades, como aria-expanded para aberto e fechado, aria-selected para o item escolhido e aria-hidden para esconder o que é decorativo.",
"O abuso de ARIA é um problema real: estudos de acessibilidade mostram que páginas com muito ARIA mal aplicado costumam ser menos acessíveis que páginas simples e semânticas. Erros típicos incluem aria-label em elementos que não aceitam nome, como divs e parágrafos comuns, onde ele é simplesmente ignorado; aria-hidden em conteúdo focável, que cria elementos invisíveis para o leitor de tela mas alcançáveis pelo teclado; e roles sem o comportamento correspondente, anunciando um botão que não responde ao teclado. ARIA muda o que é anunciado, mas não muda o comportamento: quem promete, precisa entregar.",
],
"code": """<!-- Botão só com ícone: nome pelo aria-label -->
<button type="button" aria-label="Buscar cursos">
  <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
    <circle cx="10" cy="10" r="6" fill="none" stroke="currentColor" stroke-width="2"></circle>
    <line x1="15" y1="15" x2="21" y2="21" stroke="currentColor" stroke-width="2"></line>
  </svg>
</button>

<!-- Seção nomeada pelo próprio título visível -->
<section aria-labelledby="titulo-ofertas">
  <h2 id="titulo-ofertas">Ofertas da semana</h2>
  <p>...</p>
</section>

<!-- Menu com estado comunicado -->
<button type="button" aria-expanded="false" aria-controls="menu-principal">
  Menu
</button>
<nav id="menu-principal" aria-label="Principal" hidden>
  <ul>
    <li><a href="/">Início</a></li>
    <li><a href="/cursos">Cursos</a></li>
  </ul>
</nav>

<!-- Aviso importante anunciado ao aparecer -->
<p role="alert">Sua sessão expira em cinco minutos.</p>""",
"code_explanation": [
"`aria-label=\"Buscar cursos\"` no botão de ícone — fornece o nome acessível que o desenho sozinho não comunica.",
"`aria-hidden=\"true\"` no svg decorativo — impede que o ícone seja anunciado além do nome do botão.",
"`aria-labelledby=\"titulo-ofertas\"` na seção — o nome da região vem do título visível, mantendo tela e leitura em sincronia.",
"`aria-expanded=\"false\"` e `aria-controls=\"menu-principal\"` — comunicam que o botão controla um menu atualmente fechado.",
"`aria-label=\"Principal\"` na nav — distingue esta navegação de outras que a página possa ter, como a do rodapé.",
"`role=\"alert\"` no aviso — faz o leitor de tela anunciar a mensagem assim que ela aparece, sem esperar a navegação chegar nela.",
],
"example2_title": "Aplicando numa barra de ferramentas de um editor",
"example2_context": "Um editor de texto na web tem botões só com ícones para negrito, itálico e lista, além de um botão que mostra o estado de um painel lateral. Sem nomes acessíveis, quem usa leitor de tela ouve apenas botão, botão, botão.",
"code2": """<div role="toolbar" aria-label="Formatação">
  <button type="button" aria-label="Negrito" aria-pressed="false">
    <strong>B</strong>
  </button>
  <button type="button" aria-label="Itálico" aria-pressed="true">
    <em>I</em>
  </button>
  <button type="button" aria-expanded="true" aria-controls="painel-estilos">
    Estilos
  </button>
</div>
<aside id="painel-estilos" aria-label="Painel de estilos">
  <p>...</p>
</aside>""",
"example2_explanation": "Cada botão de ícone ganha nome pelo aria-label, e os botões de formatação comunicam se estão ativos com aria-pressed, como interruptores. O botão Estilos anuncia se o painel está aberto com aria-expanded e aponta para ele com aria-controls. O grupo inteiro é identificado como barra de ferramentas nomeada, dando contexto ao conjunto.",
"hands_on": [
"Crie três botões só com símbolos ou ícones e dê nome a cada um com aria-label.",
"Nomeie uma seção com aria-labelledby apontando para o id do seu título visível.",
"Crie um botão de menu com aria-expanded e aria-controls e alterne os valores manualmente no código para ver o estado mudar.",
"Adicione um aviso com role igual a alert e observe, se possível com um leitor de tela, o anúncio imediato.",
"Procure numa página sua lugares onde uma div faz papel de botão e troque pelo elemento button de verdade.",
"Remova roles redundantes, como role igual a navigation numa nav, e confirme que nada muda na leitura.",
],
"exercise": "Monte o cabeçalho de um site com: logotipo em link com nome acessível, botão de menu com aria-expanded e aria-controls, navegação principal nomeada e botão de busca só com ícone nomeado por aria-label.",
"solution_code": """<header>
  <a href="/" aria-label="JL Code — página inicial">
    <img src="logo.svg" alt="">
  </a>

  <button type="button" aria-expanded="false" aria-controls="menu">
    Menu
  </button>

  <nav id="menu" aria-label="Principal" hidden>
    <ul>
      <li><a href="/cursos">Cursos</a></li>
      <li><a href="/sobre">Sobre</a></li>
    </ul>
  </nav>

  <button type="button" aria-label="Buscar">
    <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
      <circle cx="10" cy="10" r="6" fill="none" stroke="currentColor" stroke-width="2"></circle>
      <line x1="15" y1="15" x2="21" y2="21" stroke="currentColor" stroke-width="2"></line>
    </svg>
  </button>
</header>""",
"solution_explanation": "O logotipo usa aria-label no link e alt vazio na imagem para não duplicar o anúncio. O botão de menu comunica estado e controle, a navegação é nomeada como Principal e o botão de busca, só com ícone, recebe nome pelo aria-label com o desenho escondido das tecnologias assistivas. Nenhum role redundante foi usado, pois os elementos semânticos já comunicam suas funções.",
"challenge": "Construa um componente de abas simples pesquisando os roles tablist, tab e tabpanel e os estados que os acompanham. Anote tudo o que precisou ser feito manualmente e compare com o que um elemento nativo entregaria pronto.",
"common_error": "O erro mais comum é usar ARIA para consertar o que o HTML semântico resolveria: divs com role de botão que não respondem ao teclado, aria-label em parágrafos onde ele é ignorado e roles repetindo o significado óbvio das tags. Outro erro grave é aria-hidden em conteúdo que continua focável, criando paradas invisíveis na navegação por Tab. Para diagnosticar, pergunte para cada atributo ARIA qual informação ele acrescenta que o HTML já não comunica.",
"quiz": [
{"question": "Qual é a primeira regra do ARIA?", "answer": "Se um elemento HTML nativo já faz o trabalho, use-o em vez de reinventar com ARIA.", "explanation": "Elementos nativos já trazem foco, teclado e anúncio corretos; a imitação manual costuma falhar."},
{"question": "Quando usar aria-label?", "answer": "Para dar nome acessível a elementos sem texto visível, como botões só com ícone.", "explanation": "Quando há texto visível adequado, prefira aria-labelledby apontando para ele."},
{"question": "O ARIA muda o comportamento de um elemento?", "answer": "Não; ele muda apenas o que é anunciado às tecnologias assistivas.", "explanation": "Um role de botão numa div não a torna focável nem acionável pelo teclado."},
],
"summary": "Você aprendeu a nomear elementos com aria-label e aria-labelledby, a comunicar estados como aria-expanded e aria-pressed e a usar roles apenas onde o HTML não alcança. A regra de ouro é preferir o elemento nativo e só complementar com ARIA o que falta. ARIA bem usado é pouco, preciso e invisível para quem não precisa dele.",
"next_bridge": "Acessibilidade também é conseguir usar a página inteira pelo teclado. A próxima aula trata de foco, tabindex e ordem de navegação.",
},
{
"number": 50,
"title": "Teclado e foco: tabindex e ordem de navegação",
"objective": "Ao final desta aula, você saberá como funciona a navegação por teclado, quando usar tabindex com valores zero e menos um, por que evitar valores positivos e como manter uma ordem de foco lógica e visível.",
"explanation": [
"Nem todo mundo usa mouse: pessoas com deficiência motora, usuários de leitores de tela e até quem está com o mouse quebrado navegam pela tecla Tab, saltando de elemento interativo em elemento interativo. Links, botões e campos de formulário já entram nessa ordem automaticamente, seguindo a sequência em que aparecem no HTML. Por isso, a ordem do código deve refletir a ordem lógica de leitura e de uso da página: se o visual reorganiza blocos com CSS, mas o HTML está fora de ordem, o foco vai pular de um canto a outro da tela de forma confusa.",
"O atributo tabindex controla a participação de um elemento nessa navegação. Com valor zero, um elemento que normalmente não seria focável, como uma div de um componente personalizado, entra na ordem natural do Tab, na posição em que aparece no código. Com valor menos um, o elemento pode receber foco por script ou por clique, mas fica fora da sequência do Tab; isso é útil para mover o foco programaticamente, como levar a pessoa ao título de um diálogo que acabou de abrir ou ao início do conteúdo após um salto.",
"Valores positivos de tabindex, como um, dois e três, forçam uma ordem manual de navegação que passa na frente de todos os outros elementos. Eles são considerados uma má prática porque criam uma ordem paralela difícil de manter: qualquer elemento novo inserido na página pode quebrar a sequência, e o foco passa a saltar de forma imprevisível. Se a ordem do Tab está errada, a correção certa é reorganizar o HTML, não numerar os elementos. Praticamente nenhum caso real precisa de tabindex positivo.",
"Por fim, o foco precisa ser visível: quem navega por teclado precisa enxergar onde está. O navegador desenha um contorno ao redor do elemento focado, e removê-lo com CSS sem oferecer alternativa é um dos erros de acessibilidade mais comuns e graves. Você pode estilizar esse contorno para combinar com o desenho, usando a pseudo-classe focus-visible, que aplica o estilo quando o foco veio do teclado. Teste sempre suas páginas navegando só com Tab, Shift mais Tab para voltar, Enter e Espaço para acionar, e confira se cada parada faz sentido e está visível.",
],
"code": """<header>
  <a href="/">JL Code</a>
  <nav aria-label="Principal">
    <ul>
      <li><a href="/cursos">Cursos</a></li>
      <li><a href="/sobre">Sobre</a></li>
    </ul>
  </nav>
</header>

<main>
  <h1 id="titulo-pagina" tabindex="-1">Cursos disponíveis</h1>

  <div class="cartao" tabindex="0" role="button"
       aria-label="Abrir detalhes do curso de HTML">
    <h2>Curso de HTML</h2>
    <p>Clique ou pressione Enter para ver detalhes.</p>
  </div>

  <form>
    <label for="busca">Buscar curso</label>
    <input id="busca" type="search">
    <button type="submit">Buscar</button>
  </form>
</main>""",
"code_explanation": [
"Links, campo e botão sem tabindex — elementos interativos nativos já entram na ordem do Tab seguindo o HTML.",
"`<h1 id=\"titulo-pagina\" tabindex=\"-1\">` — o título pode receber foco por script, sem entrar na sequência do Tab.",
"`tabindex=\"0\"` no cartão — coloca o componente personalizado na ordem natural de navegação, na posição do código.",
"`role=\"button\"` e `aria-label` no cartão — anunciam a função do componente, que ainda precisaria responder a Enter e Espaço via script.",
"A ordem do código acompanha a leitura: cabeçalho, título, cartão e formulário, sem saltos de foco.",
],
"example2_title": "Aplicando numa página de resultados com filtros",
"example2_context": "Uma página de busca tem filtros à esquerda e resultados à direita no visual, mas no HTML os filtros vêm antes dos resultados, como na leitura. A equipe quer garantir que o Tab percorra busca, filtros e resultados numa sequência que faça sentido.",
"code2": """<main>
  <h1>Resultados da busca</h1>

  <form role="search">
    <label for="termo">Termo buscado</label>
    <input id="termo" type="search" value="html">
    <button type="submit">Buscar novamente</button>
  </form>

  <aside aria-labelledby="titulo-filtros">
    <h2 id="titulo-filtros">Filtros</h2>
    <label><input type="checkbox" name="nivel" value="iniciante"> Iniciante</label>
    <label><input type="checkbox" name="nivel" value="avancado"> Avançado</label>
  </aside>

  <section aria-labelledby="titulo-resultados">
    <h2 id="titulo-resultados" tabindex="-1">12 cursos encontrados</h2>
    <ul>
      <li><a href="/cursos/html">Curso de HTML</a></li>
      <li><a href="/cursos/css">Curso de CSS</a></li>
    </ul>
  </section>
</main>""",
"example2_explanation": "A ordem do HTML segue a lógica de uso: primeiro refinar a busca, depois filtrar, depois percorrer os resultados, e o Tab acompanha essa sequência sem nenhum tabindex positivo. O título dos resultados tem tabindex menos um para poder receber o foco por script após uma nova busca, anunciando quantos cursos foram encontrados. Todos os controles são elementos nativos, focáveis por padrão.",
"hands_on": [
"Abra uma página sua e navegue por ela usando apenas Tab, anotando a sequência de paradas do foco.",
"Use Shift mais Tab para voltar e confirme que o caminho de retorno é o inverso do caminho de ida.",
"Confira se o contorno de foco está visível em todos os elementos; se algum sumir, investigue o CSS responsável.",
"Adicione tabindex igual a zero a um cartão personalizado e confirme que ele entra na ordem natural do Tab.",
"Adicione tabindex igual a menos um a um título e mova o foco para ele pelo console, observando o resultado.",
"Procure valores positivos de tabindex no seu código, remova-os e corrija a ordem reorganizando o HTML, se necessário.",
],
"exercise": "Monte uma página de inscrição com cabeçalho, navegação, título principal que pode receber foco por script, formulário com nome, e-mail e botão, e um cartão personalizado focável na ordem natural. Não use nenhum tabindex positivo e explique suas escolhas em comentários.",
"solution_code": """<header>
  <a href="/">Escola de Música</a>
  <nav aria-label="Principal">
    <a href="/cursos">Cursos</a>
    <a href="/contato">Contato</a>
  </nav>
</header>

<main>
  <!-- tabindex -1: foco por script, fora da ordem do Tab -->
  <h1 id="titulo" tabindex="-1">Inscrição para o curso de piano</h1>

  <form>
    <label for="nome">Nome</label>
    <input id="nome" name="nome" type="text">
    <label for="email">E-mail</label>
    <input id="email" name="email" type="email">
    <button type="submit">Enviar inscrição</button>
  </form>

  <!-- tabindex 0: componente na ordem natural de navegação -->
  <div class="cartao" tabindex="0" role="button"
       aria-label="Ver horários das turmas de piano">
    <h2>Horários das turmas</h2>
    <p>Turmas de manhã, tarde e noite.</p>
  </div>
</main>""",
"solution_explanation": "Links, campos e botão participam da navegação por serem nativos, na ordem em que aparecem no código. O título usa tabindex menos um para receber foco programático sem poluir a sequência do Tab, e o cartão usa tabindex zero para entrar na ordem natural, com role e nome acessível. Nenhum valor positivo foi necessário porque o HTML já está na ordem lógica.",
"challenge": "Faça o teste do teclado numa página real que você usa todos os dias: navegue só com Tab do início ao fim e anote onde o foco some, salta ou fica preso. Depois, corrija os mesmos problemas numa página sua e estilize o foco visível com focus-visible.",
"common_error": "O erro mais comum é remover o contorno de foco no CSS por estética, deixando quem usa teclado sem saber onde está. Outro erro é espalhar tabindex positivo para tentar consertar uma ordem de navegação quebrada, criando saltos imprevisíveis a cada alteração da página. Para diagnosticar, navegue só com Tab: se você se perder, o problema está na ordem do HTML ou no foco invisível, e é lá que a correção deve acontecer.",
"quiz": [
{"question": "O que tabindex igual a zero faz?", "answer": "Coloca o elemento na ordem natural do Tab, na posição em que aparece no código.", "explanation": "É o valor usado para componentes personalizados que precisam ser focáveis."},
{"question": "Para que serve tabindex igual a menos um?", "answer": "Permite focar o elemento por script ou clique, sem entrar na sequência do Tab.", "explanation": "Útil para mover o foco a títulos e diálogos recém-abertos."},
{"question": "Por que evitar tabindex positivo?", "answer": "Ele cria uma ordem manual paralela, difícil de manter e com saltos imprevisíveis.", "explanation": "A correção certa para a ordem do foco é reorganizar o HTML."},
],
"summary": "Você aprendeu que a ordem do Tab segue o HTML, que tabindex zero inclui componentes na navegação natural e menos um permite foco programático, e que valores positivos devem ser evitados. Também viu que foco visível é indispensável e pode ser estilizado com focus-visible. Testar só com o teclado revela problemas que o mouse esconde.",
"next_bridge": "Um atalho clássico para quem navega por teclado é o link para pular direto ao conteúdo, sem atravessar o menu a cada página. É exatamente o tema da próxima aula.",
},
]
