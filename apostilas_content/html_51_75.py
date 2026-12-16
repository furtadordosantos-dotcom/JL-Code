LESSONS = [
{
"number": 51,
"title": "Link para pular ao conteúdo (skip link)",
"objective": "Ao final desta aula, você saberá criar um link para pular ao conteúdo principal, posicioná-lo como primeiro elemento focável da página e garantir que ele apareça ao receber foco pelo teclado. Também saberá testar esse atalho sem usar o mouse.",
"explanation": [
"Imagine entrar em um site de notícias usando apenas o teclado: antes de chegar à matéria, você precisaria pressionar Tab dezenas de vezes, passando por logotipo, menu, busca e anúncios. O skip link, ou link para pular ao conteúdo, resolve esse problema oferecendo, logo no início da página, um atalho direto para o conteúdo principal. Ele é um link comum, com href apontando para o id do elemento main, mas pensado especialmente para quem navega por teclado ou usa leitor de tela e não quer repetir o mesmo caminho em todas as páginas.",
"O detalhe que torna esse recurso especial é a sua visibilidade. Na maioria dos sites, o skip link fica visualmente escondido até receber foco; quando a pessoa pressiona Tab pela primeira vez, ele surge no topo da tela, bem visível, com texto claro como Pular para o conteúdo principal. Escondê-lo com display: none seria um erro grave, porque elementos com display: none saem da ordem de tabulação e o atalho deixaria de existir para quem mais precisa dele. A técnica correta mantém o link no documento e na ordem de foco, apenas deslocando-o visualmente para fora da área visível até o momento do foco.",
"Para o salto funcionar, o destino precisa estar bem escolhido. O alvo mais comum é o elemento main, identificado com um id único, por exemplo id=conteudo. Como o main nem sempre é focável por natureza, muitos projetos acrescentam tabindex=-1 a ele: assim, ao ativar o link, o foco vai de fato para o conteúdo, e a próxima tecla Tab continua a partir dali, em vez de voltar ao menu. Sem esse cuidado, alguns navegadores apenas rolam a página, mas mantêm o foco no topo, obrigando a pessoa a atravessar a navegação de novo.",
"Um bom skip link também respeita o texto e a posição. Ele deve ser o primeiro elemento focável do body, antes do cabeçalho, e o texto deve descrever o destino, não dizer apenas clique aqui. Em páginas longas, pode haver mais de um atalho, como pular para a busca ou para o rodapé, mas o principal é sempre o conteúdo. Pense nele como a rampa de entrada do prédio: discreta para quem não precisa, indispensável para quem precisa, e presente em todas as páginas do site, não só na inicial."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Biblioteca Municipal — Início</title>
  <style>
    .skip-link {
      position: absolute;
      left: -9999px;
      top: 0;
      background: #111;
      color: #fff;
      padding: 12px 16px;
    }
    .skip-link:focus {
      left: 0;
    }
  </style>
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <nav aria-label="Navegação principal">
      <a href="/">Início</a>
      <a href="/acervo.html">Acervo</a>
      <a href="/horarios.html">Horários</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Novidades da biblioteca</h1>
    <p>Confira os livros que chegaram esta semana.</p>
  </main>
</body>
</html>""",
"code_explanation": [
"`<a class=\"skip-link\" href=\"#conteudo\">` — é um link âncora comum; o href aponta para o id do main e o texto descreve o destino.",
"`left: -9999px` — desloca o link para fora da tela sem removê-lo da ordem de tabulação, ao contrário de display: none.",
"`.skip-link:focus { left: 0; }` — quando o link recebe foco pelo teclado, ele volta para a tela e fica visível no canto superior.",
"`<main id=\"conteudo\" tabindex=\"-1\">` — o id recebe o salto e o tabindex=-1 permite que o main receba o foco programaticamente.",
"`<nav aria-label=\"Navegação principal\">` — identifica a região que está sendo pulada, ajudando leitores de tela a se orientarem."],
"example2_title": "Aplicando numa loja virtual com menu enorme",
"example2_context": "Uma loja de eletrônicos tem menu com categorias, busca, conta e carrinho antes da vitrine. Quem navega por teclado quer chegar logo aos produtos, então a página ganha dois atalhos: um para o conteúdo e outro para a busca.",
"code2": """<body>
  <a class="skip-link" href="#produtos">Pular para os produtos</a>
  <a class="skip-link" href="#busca">Pular para a busca</a>
  <header>
    <nav aria-label="Categorias da loja">
      <a href="/tvs.html">TVs</a>
      <a href="/celulares.html">Celulares</a>
      <a href="/audio.html">Áudio</a>
    </nav>
    <form role="search">
      <label for="busca">Buscar produto</label>
      <input id="busca" type="search" name="q">
      <button type="submit">Buscar</button>
    </form>
  </header>
  <main id="produtos" tabindex="-1">
    <h1>Ofertas da semana</h1>
    <p>TVs, celulares e fones com desconto.</p>
  </main>
</body>""",
"example2_explanation": "Aqui há dois skip links porque a loja tem dois destinos frequentes: a vitrine e a busca. Note que o segundo link aponta para o campo de busca, que já é focável naturalmente, dispensando tabindex. A ordem dos atalhos segue a importância: primeiro os produtos, depois a busca. Em um site real, esses links ficariam em todas as páginas, sempre na mesma posição, para a pessoa criar o hábito de usá-los.",
"hands_on": [
"Crie o arquivo skip-link.html com a estrutura básica, um header com três links de menu e um main com um título e um parágrafo.",
"Adicione, como primeiro elemento do body, um link com o texto Pular para o conteúdo principal e href apontando para o id do main.",
"Coloque id=conteudo e tabindex=-1 no main e salve o arquivo.",
"Abra a página no navegador, clique na barra de endereços e pressione Tab repetidamente, observando que o primeiro foco cai no skip link.",
"Pressione Enter com o skip link focado e confirme que a página salta para o main; pressione Tab de novo e veja que o foco continua a partir do conteúdo, sem voltar ao menu.",
"Agora esconda o link com a técnica de posicionamento fora da tela e repita o teste: ele deve sumir visualmente, mas reaparecer ao receber foco."],
"exercise": "Crie uma página de uma escola de música com cabeçalho, menu com quatro links e conteúdo principal. Adicione um skip link funcional como primeiro elemento focável, escondido visualmente até receber foco, apontando para o main com tabindex=-1. Teste usando apenas o teclado e anote quantas teclas Tab você economizou em comparação com a navegação sem o atalho.",
"solution_code": """<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p>Escola de Música Harmonia</p>
    <nav aria-label="Navegação principal">
      <a href="/cursos.html">Cursos</a>
      <a href="/professores.html">Professores</a>
      <a href="/precos.html">Preços</a>
      <a href="/contato.html">Contato</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Aprenda um instrumento</h1>
    <p>Aulas de piano, violão e canto para todas as idades.</p>
  </main>
</body>""",
"solution_explanation": "A solução coloca o skip link antes do header, com texto descritivo e destino no main identificado e focável via tabindex=-1. O critério de acerto é prático: ao abrir a página e pressionar Tab uma única vez, o link aparece; ao pressionar Enter, o foco vai para o conteúdo e o próximo Tab não retorna ao menu. Se o link estiver depois do menu ou escondido com display: none, o exercício não cumpre o objetivo, mesmo que o visual pareça correto.",
"challenge": "Adicione um segundo skip link para o rodapé da página da escola, onde ficam telefone e endereço, e garanta que os dois atalhos apareçam lado a lado quando focados, sem se sobrepor. Depois, teste a página com o zoom do navegador em 200% e confirme que os links continuam legíveis.",
"common_error": "O erro mais comum é esconder o skip link com display: none ou visibility: hidden achando que ele só precisa existir no código. Com essas propriedades, o link sai da ordem de tabulação e nunca recebe foco, ou seja, o atalho simplesmente não funciona. Para diagnosticar, pressione Tab a partir do início da página: se o primeiro foco cair direto no menu, o link está escondido do jeito errado. A correção é usar posicionamento fora da tela, como left: -9999px, e trazê-lo de volta na regra :focus.",
"quiz": [
{"question": "Por que o skip link não deve ser escondido com display: none?", "answer": "Porque display: none remove o elemento da ordem de tabulação, e ele nunca recebe foco pelo teclado.", "explanation": "A técnica correta desloca o link visualmente para fora da tela, mantendo-o focável, e o exibe na regra :focus."},
{"question": "Qual é a função do tabindex=-1 no elemento main de destino?", "answer": "Permitir que o main receba o foco quando o skip link é ativado, sem entrar na ordem natural de Tab.", "explanation": "Sem isso, alguns navegadores só rolam a página e o foco continua no topo, anulando o benefício do atalho."},
{"question": "Onde o skip link deve ficar no documento?", "answer": "Como primeiro elemento focável do body, antes do cabeçalho e da navegação.", "explanation": "Se ele vier depois do menu, a pessoa já terá atravessado os links que o atalho deveria evitar."}],
"summary": "Você aprendeu que o skip link é um atalho no início da página que leva direto ao conteúdo principal, economizando dezenas de teclas Tab. Ele fica escondido visualmente, mas focável, e aparece ao receber foco. O destino é o main com id e tabindex=-1, garantindo que o foco realmente se desloque. Esse recurso simples é uma das marcas de um site acessível e profissional.",
"next_bridge": "Na próxima aula, continuamos em acessibilidade, agora com tabelas complexas: como usar cabeçalhos, escopo e descrições para que leitores de tela anunciem cada célula no contexto certo."
},
{
"number": 52,
"title": "Acessibilidade em tabelas complexas",
"objective": "Ao final desta aula, você saberá estruturar tabelas complexas com caption, cabeçalhos de linha e coluna, atributo scope e associação explícita entre células e cabeçalhos com headers e id. Também saberá quando uma tabela deixa de ser a melhor escolha.",
"explanation": [
"Nas aulas anteriores, você aprendeu tabelas simples, com uma linha de cabeçalho no topo. Tabelas complexas são aquelas em que cada célula precisa de dois contextos ao mesmo tempo: por exemplo, uma grade de horários em que o valor só faz sentido sabendo o dia da semana e o horário, ou um relatório de vendas cruzando meses e regiões. Para quem enxerga, basta olhar para cima e para a esquerda; para quem usa leitor de tela, o navegador precisa anunciar esses dois cabeçalhos junto de cada número, e isso só acontece se o HTML declarar a relação corretamente.",
"A primeira ferramenta é o atributo scope. Em um th de coluna, scope=col indica que ele descreve todas as células abaixo; em um th de linha, scope=row indica que ele descreve as células ao lado. Quando há cabeçalhos agrupados, como um título que cobre três colunas de trimestres, entram scope=colgroup e o atributo colspan, e o leitor de tela passa a anunciar também o grupo. Organizar a tabela com thead, tbody e tfoot ajuda ainda mais, porque separa cabeçalho, corpo e totais de forma semântica.",
"Quando a estrutura fica irregular, com células mescladas ou cabeçalhos em posições incomuns, o scope pode não bastar. Nesses casos, usa-se a associação explícita: cada th recebe um id único e cada td lista, no atributo headers, os ids dos cabeçalhos que o descrevem. É mais trabalhoso, mas é a forma mais precisa de dizer ao leitor de tela exatamente como anunciar aquela célula. A regra prática é: comece com scope, que resolve a maioria dos casos, e recorra a headers e id quando a tabela tiver mesclas ou mais de um nível de cabeçalho.",
"Dois cuidados completam o trabalho. O elemento caption, logo após a abertura da tabela, funciona como título e deve resumir o que os dados mostram, pois é a primeira coisa anunciada. E nunca use tabela para montar layout da página: leitores de tela anunciam linhas e colunas, e uma tabela de layout vira uma leitura confusa e cansativa. Se a informação não é uma relação entre linhas e colunas, provavelmente ela pede uma lista ou seções, não uma tabela."],
"code": """<table>
  <caption>Horários de atendimento da clínica por dia da semana</caption>
  <thead>
    <tr>
      <th scope="col">Turno</th>
      <th scope="col">Segunda a sexta</th>
      <th scope="col">Sábado</th>
      <th scope="col">Domingo</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Manhã</th>
      <td>8h às 12h</td>
      <td>8h às 12h</td>
      <td>Fechado</td>
    </tr>
    <tr>
      <th scope="row">Tarde</th>
      <td>13h às 18h</td>
      <td>Fechado</td>
      <td>Fechado</td>
    </tr>
  </tbody>
</table>""",
"code_explanation": [
"`<caption>` — título da tabela, anunciado primeiro pelo leitor de tela; deve resumir o conteúdo dos dados.",
"`<th scope=\"col\">Segunda a sexta</th>` — declara que este cabeçalho descreve todas as células da coluna abaixo dele.",
"`<th scope=\"row\">Manhã</th>` — declara que Manhã descreve as células da sua linha, permitindo o anúncio combinado.",
"`<thead>` e `<tbody>` — separam cabeçalho e corpo, ajudando navegação e também a repetição do cabeçalho na impressão.",
"`<td>Fechado</td>` — célula de dado comum; o contexto vem dos cabeçalhos de linha e coluna associados."],
"example2_title": "Aplicando num relatório de vendas com cabeçalhos agrupados",
"example2_context": "Uma papelaria quer publicar as vendas por semestre e por categoria, com um cabeçalho agrupando os dois semestres. Como há dois níveis de cabeçalho de coluna, a associação explícita com headers e id deixa o anúncio inequívoco.",
"code2": """<table>
  <caption>Vendas da papelaria em 2026, em reais</caption>
  <thead>
    <tr>
      <th id="categoria" rowspan="2" scope="col">Categoria</th>
      <th id="ano" colspan="2" scope="colgroup">Ano de 2026</th>
    </tr>
    <tr>
      <th id="sem1" scope="col">1º semestre</th>
      <th id="sem2" scope="col">2º semestre</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th id="cadernos" scope="row">Cadernos</th>
      <td headers="cadernos ano sem1">R$ 12.400</td>
      <td headers="cadernos ano sem2">R$ 15.900</td>
    </tr>
    <tr>
      <th id="canetas" scope="row">Canetas</th>
      <td headers="canetas ano sem1">R$ 6.200</td>
      <td headers="canetas ano sem2">R$ 7.850</td>
    </tr>
  </tbody>
</table>""",
"example2_explanation": "O cabeçalho Ano de 2026 agrupa as duas colunas de semestre com colspan e scope=colgroup, enquanto Categoria ocupa duas linhas com rowspan. Cada célula de valor lista em headers os três cabeçalhos que a descrevem: a categoria, o ano e o semestre. Assim, ao chegar em R$ 15.900, o leitor de tela pode anunciar Cadernos, Ano de 2026, 2º semestre, em vez de um número solto sem contexto.",
"hands_on": [
"Crie o arquivo tabela-acessivel.html com uma tabela de notas de três alunos em três matérias, usando caption descritivo.",
"Marque os nomes das matérias como th com scope=col e os nomes dos alunos como th com scope=row.",
"Abra a página e inspecione a tabela nas ferramentas do navegador, conferindo se cada th está na linha ou coluna certa.",
"Adicione uma linha de média no tfoot, com th scope=row chamado Média da turma e os valores calculados.",
"Transforme a tabela em uma versão com dois semestres agrupados, usando colspan, scope=colgroup e headers com id em cada célula de nota.",
"Compare as duas versões e anote em qual delas um leitor de tela anunciaria a nota com contexto completo."],
"exercise": "Monte uma tabela de preços de uma academia com planos mensal, trimestral e anual nas colunas e modalidades musculação, natação e yoga nas linhas. Inclua caption, scope correto em todos os cabeçalhos e uma linha de observação no tfoot. Depois, crie uma segunda versão agrupando os preços por ano de 2026 e 2027, usando headers e id nas células de valor.",
"solution_code": """<table>
  <caption>Preços dos planos da Academia Corpo Livre</caption>
  <thead>
    <tr>
      <th scope="col">Modalidade</th>
      <th scope="col">Mensal</th>
      <th scope="col">Trimestral</th>
      <th scope="col">Anual</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Musculação</th>
      <td>R$ 119</td>
      <td>R$ 299</td>
      <td>R$ 999</td>
    </tr>
    <tr>
      <th scope="row">Natação</th>
      <td>R$ 149</td>
      <td>R$ 399</td>
      <td>R$ 1.299</td>
    </tr>
    <tr>
      <th scope="row">Yoga</th>
      <td>R$ 99</td>
      <td>R$ 249</td>
      <td>R$ 849</td>
    </tr>
  </tbody>
  <tfoot>
    <tr>
      <th scope="row">Observação</th>
      <td colspan="3">Valores sem taxa de matrícula em janeiro.</td>
    </tr>
  </tfoot>
</table>""",
"solution_explanation": "A solução usa caption como título, scope=col nos planos e scope=row nas modalidades, de modo que cada preço seja anunciado com os dois contextos, por exemplo Natação, Trimestral, R$ 399. O tfoot guarda a observação sem misturá-la aos dados. Na versão agrupada por ano, o critério de acerto é cada td listar em headers os ids da modalidade, do ano e do período, sem repetir ids nem apontar para cabeçalhos inexistentes.",
"challenge": "Pegue uma tabela real de um site que você usa, como uma grade de horários de ônibus, e recrie-a de forma acessível. Se ela tiver células mescladas, resolva com headers e id; se a informação couber melhor em listas, justifique por escrito por que você abandonou a tabela.",
"common_error": "Um erro frequente é usar td em negrito no lugar de th para os cabeçalhos, só porque o visual ficou parecido. Para o leitor de tela, um td em negrito é apenas mais um dado, e os valores são anunciados sem contexto nenhum. Outro deslize é esquecer o caption ou escrever um caption genérico como Tabela 1. Para diagnosticar, navegue pela tabela com um leitor de tela ou inspecione o código procurando th com scope; se não houver, a tabela está visualmente bonita, mas semanticamente muda.",
"quiz": [
{"question": "Qual a diferença entre scope=col e scope=row?", "answer": "scope=col indica que o cabeçalho descreve as células da coluna abaixo dele; scope=row, as células da linha ao lado.", "explanation": "Juntos, eles permitem que o leitor de tela anuncie cada valor com os dois contextos, linha e coluna."},
{"question": "Quando vale a pena usar headers e id em vez de apenas scope?", "answer": "Quando a tabela é irregular, com células mescladas ou vários níveis de cabeçalho que o scope não descreve com precisão.", "explanation": "A associação explícita diz exatamente quais cabeçalhos descrevem cada célula, ao custo de mais código."},
{"question": "Para que serve o elemento caption?", "answer": "É o título da tabela, anunciado primeiro pelo leitor de tela, resumindo o que os dados apresentam.", "explanation": "Um bom caption ajuda a pessoa a decidir se quer explorar a tabela ou pular para o conteúdo seguinte."}],
"summary": "Tabelas complexas exigem que cada célula carregue seu contexto: caption como título, th com scope de linha e coluna e, nos casos irregulares, associação explícita com headers e id. Cabeçalhos agrupados usam colspan e scope=colgroup. E tabela é para dados tabulares, nunca para layout. Com isso, quem usa leitor de tela ouve números com significado, não valores soltos.",
"next_bridge": "Na próxima aula, o foco sai das tabelas e vai para os formulários: como comunicar erros de preenchimento de forma acessível, para que ninguém fique preso sem saber o que corrigir."
},
{
"number": 53,
"title": "Erros de formulário acessíveis",
"objective": "Ao final desta aula, você saberá comunicar erros de formulário de forma acessível usando aria-invalid, aria-describedby, mensagens claras junto ao campo e um resumo de erros no topo. Também saberá preservar os dados digitados quando algo dá errado.",
"explanation": [
"Poucas coisas frustram mais do que enviar um formulário e receber apenas um campo pintado de vermelho, sem nenhuma explicação. Para quem enxerga mal ou usa leitor de tela, a cor sozinha não comunica nada: a pessoa não sabe qual campo falhou, nem por quê, nem como corrigir. Erros acessíveis seguem três princípios: dizer o que está errado em texto, ligar essa mensagem ao campo correspondente no código e levar o foco da pessoa até o problema, em vez de deixá-la caçando pela página.",
"A ligação entre campo e mensagem é feita com aria-describedby. O campo recebe aria-describedby apontando para o id do parágrafo que contém a explicação do erro, e aria-invalid=true para declarar que o valor atual não é válido. Quando o leitor de tela chega ao campo, ele anuncia o rótulo, o estado inválido e a descrição do erro, nessa ordem. A mensagem em si precisa ser específica e útil: em vez de campo inválido, escreva informe um e-mail válido, como nome@exemplo.com. E nunca apague o que a pessoa digitou; corrigir um caractere é muito mais fácil do que redigitar tudo.",
"Quando há vários erros, um resumo no topo do formulário ajuda enormemente. Ao tentar enviar, a página exibe uma caixa com a lista dos problemas, cada item sendo um link que leva direto ao campo com erro, e move o foco para esse resumo, por exemplo com tabindex=-1 e foco programático via JavaScript ou, em páginas recarregadas pelo servidor, posicionando o resumo antes do formulário. Assim, a pessoa entende o tamanho do problema de uma vez e navega direto a cada correção, sem percorrer o formulário inteiro de novo.",
"Também é importante não depender só da validação do navegador. As mensagens nativas de required e type=email são um bom começo, mas variam entre navegadores e nem sempre são anunciadas de forma consistente. Em formulários importantes, combine validação nativa com mensagens próprias, claras e ligadas aos campos. E lembre: erro não é culpa do usuário. Textos como você digitou errado afastam; textos como confira o CPF, ele deve ter 11 números orientam. Acessibilidade, aqui, é também gentileza."],
"code": """<form action="/cadastro" method="post" novalidate>
  <div class="resumo-erros" tabindex="-1" id="resumo">
    <h2>Há 1 problema neste formulário</h2>
    <ul>
      <li><a href="#email">Informe um e-mail válido</a></li>
    </ul>
  </div>

  <label for="nome">Nome completo</label>
  <input id="nome" name="nome" type="text" value="Maria Silva" required>

  <label for="email">E-mail</label>
  <input id="email" name="email" type="email" value="maria@"
         aria-invalid="true" aria-describedby="erro-email" required>
  <p class="erro" id="erro-email">Informe um e-mail válido, como nome@exemplo.com.</p>

  <button type="submit">Cadastrar</button>
</form>""",
"code_explanation": [
"`<div class=\"resumo-erros\" tabindex=\"-1\">` — caixa no topo listando os problemas; o tabindex permite receber foco ao exibir os erros.",
"`<a href=\"#email\">` — cada item do resumo é um link que leva direto ao campo que precisa de correção.",
"`aria-invalid=\"true\"` — declara ao leitor de tela que o valor atual do campo não é válido.",
"`aria-describedby=\"erro-email\"` — liga o campo ao parágrafo com a explicação do erro, que será anunciado junto do rótulo.",
"`value=\"maria@\"` — o que a pessoa digitou é preservado, para ela corrigir em vez de redigitar tudo."],
"example2_title": "Aplicando num formulário de reserva de hotel",
"example2_context": "Um hotel recebe reservas pelo site e percebe que muitos hóspedes abandonam o formulário quando a data de saída é anterior à de entrada. A equipe reescreve o erro de forma acessível, com mensagem junto ao campo e resumo no topo.",
"code2": """<form action="/reserva" method="post" novalidate>
  <div class="resumo-erros" tabindex="-1">
    <h2>Confira a reserva</h2>
    <ul>
      <li><a href="#saida">A data de saída deve ser depois da entrada</a></li>
    </ul>
  </div>

  <label for="entrada">Data de entrada</label>
  <input id="entrada" name="entrada" type="date" value="2026-12-20" required>

  <label for="saida">Data de saída</label>
  <input id="saida" name="saida" type="date" value="2026-12-18"
         aria-invalid="true" aria-describedby="erro-saida" required>
  <p class="erro" id="erro-saida">
    A data de saída (18/12) é anterior à entrada (20/12). Escolha uma data depois de 20/12.
  </p>

  <button type="submit">Reservar</button>
</form>""",
"example2_explanation": "A mensagem de erro repete as datas envolvidas e diz exatamente o que fazer, em vez de um genérico data inválida. O campo de saída carrega aria-invalid e aria-describedby, e o resumo no topo aponta direto para ele. As duas datas digitadas permanecem preenchidas, então o hóspede só ajusta a saída e reenvia, sem refazer a reserva inteira.",
"hands_on": [
"Crie o arquivo erros-acessiveis.html com um formulário de cadastro contendo nome, e-mail e senha, todos com label ligado por for e id.",
"Simule um envio com erro: preencha o e-mail com um valor incompleto e escreva a mensagem de erro em um parágrafo com id próprio, logo abaixo do campo.",
"Adicione aria-invalid=true e aria-describedby apontando para a mensagem no campo de e-mail.",
"Crie no topo do formulário um resumo de erros com tabindex=-1 e um link para o campo problemático.",
"Abra a página, navegue só com Tab e Enter a partir do resumo e confirme que você chega ao campo e entende o que corrigir sem depender da cor.",
"Remova temporariamente a mensagem de texto, deixando só a borda vermelha, e reflita sobre quanta informação se perde; depois restaure a mensagem."],
"exercise": "Crie um formulário de inscrição em um curso com nome, CPF e telefone. Simule erros nos três campos ao mesmo tempo: exiba um resumo no topo com três links, mensagens específicas junto a cada campo ligadas por aria-describedby, aria-invalid nos campos errados e os valores digitados preservados. As mensagens devem dizer o formato esperado, sem culpar o usuário.",
"solution_code": """<form action="/inscricao" method="post" novalidate>
  <div class="resumo-erros" tabindex="-1">
    <h2>Há 3 problemas neste formulário</h2>
    <ul>
      <li><a href="#nome">Informe seu nome completo</a></li>
      <li><a href="#cpf">Confira o CPF: são 11 números</a></li>
      <li><a href="#telefone">Confira o telefone com DDD</a></li>
    </ul>
  </div>

  <label for="nome">Nome completo</label>
  <input id="nome" name="nome" type="text" value="Ana"
         aria-invalid="true" aria-describedby="erro-nome">
  <p class="erro" id="erro-nome">Informe nome e sobrenome, como Ana Souza.</p>

  <label for="cpf">CPF</label>
  <input id="cpf" name="cpf" type="text" value="123.456"
         aria-invalid="true" aria-describedby="erro-cpf">
  <p class="erro" id="erro-cpf">Confira o CPF: ele deve ter 11 números.</p>

  <label for="telefone">Telefone com DDD</label>
  <input id="telefone" name="telefone" type="tel" value="9999-0000"
         aria-invalid="true" aria-describedby="erro-telefone">
  <p class="erro" id="erro-telefone">Inclua o DDD, como (11) 99999-0000.</p>

  <button type="submit">Inscrever-se</button>
</form>""",
"solution_explanation": "Cada campo errado tem três coisas: aria-invalid=true, mensagem própria ligada por aria-describedby e o valor digitado preservado. O resumo no topo lista os três problemas com links diretos e pode receber foco graças ao tabindex=-1. O critério de acerto é que uma pessoa usando leitor de tela consiga, a partir do resumo, chegar a cada campo e ouvir o que está errado e qual formato é esperado, sem depender de cor nem de adivinhação.",
"challenge": "Adicione ao formulário um campo de data de nascimento com erro de idade mínima e escreva a mensagem de forma gentil e específica. Depois, pense em como o resumo de erros deveria se comportar quando só um campo está errado: ele continua necessário? Justifique sua decisão em um comentário no código.",
"common_error": "O erro clássico é sinalizar o problema apenas com cor, por exemplo borda vermelha e um ícone de exclamação sem texto. Quem não distingue cores, usa leitor de tela ou está com a tela no sol simplesmente não percebe o erro. Outro deslize é mostrar a mensagem longe do campo, como um aviso genérico no topo dizendo formulário inválido. Para diagnosticar, desligue as cores mentalmente e navegue só com teclado: se você não souber qual campo corrigir e como, faltam texto, aria-describedby e resumo com links.",
"quiz": [
{"question": "Para que serve o atributo aria-describedby em um campo com erro?", "answer": "Para ligar o campo ao elemento que contém a explicação do erro, fazendo o leitor de tela anunciar essa mensagem junto do campo.", "explanation": "Sem essa ligação, a mensagem é só um texto solto na página, sem relação programática com o campo."},
{"question": "Por que preservar o valor digitado quando há erro?", "answer": "Para a pessoa corrigir apenas o trecho errado, em vez de redigitar o campo inteiro.", "explanation": "Apagar os dados aumenta o esforço e o risco de novos erros, especialmente em campos longos."},
{"question": "Qual a função do resumo de erros no topo do formulário?", "answer": "Listar todos os problemas de uma vez, com links diretos para cada campo, e receber o foco após o envio falho.", "explanation": "Assim a pessoa entende o tamanho do problema e navega direto a cada correção."}],
"summary": "Erros acessíveis combinam mensagem de texto específica junto ao campo, aria-invalid e aria-describedby ligando campo e explicação, resumo de erros com links no topo e preservação dos dados digitados. Cor sozinha nunca basta. Com esses cuidados, qualquer pessoa entende o que corrigir e consegue concluir o formulário sem frustração.",
"next_bridge": "Na próxima aula, vamos ampliar a visão: landmarks e a forma como leitores de tela enxergam a estrutura da página, para você organizar header, nav, main e footer como um mapa navegável."
},
{
"number": 54,
"title": "Landmarks e leitura por leitores de tela",
"objective": "Ao final desta aula, você saberá identificar as landmarks de uma página, usar header, nav, main, aside e footer de forma que leitores de tela ofereçam navegação rápida por regiões, e rotular landmarks repetidas com aria-label.",
"explanation": [
"Quem enxerga uma página percebe sua estrutura de relance: o cabeçalho no topo, o menu, o conteúdo no meio, o rodapé embaixo. Quem usa leitor de tela não tem esse relance, mas tem algo equivalente quando o HTML é bem feito: as landmarks, ou regiões de referência. Elementos como header, nav, main, aside e footer são anunciados como regiões nomeadas, e o leitor de tela oferece atalhos para pular direto de uma região para outra, como quem folheia um livro pelos capítulos. Sem landmarks, a página vira um bloco único de texto que só pode ser percorrido do início ao fim.",
"Cada elemento semântico corresponde a uma landmark com papel próprio. O header da página vira a região de banner, o footer vira contentinfo, o nav vira navigation, o main vira main e o aside vira complementary. Um detalhe importante: header e footer dentro de um article ou section não viram banner e contentinfo, porque nesses contextos eles são apenas cabeçalho e rodapé daquele trecho. Já o main deve ser único por página: é ele que marca onde mora o conteúdo principal, e é para ele que o skip link da aula 51 aponta.",
"Quando há mais de uma landmark do mesmo tipo, é preciso distingui-las com rótulos. Um site pode ter a navegação principal no topo e uma navegação de rodapé com links institucionais; sem rótulo, o leitor de tela anuncia apenas navegação, navegação, e a pessoa não sabe qual é qual. Com aria-label, elas viram navegação principal e navegação do rodapé, claras e distinguíveis. O mesmo vale para vários aside ou section: uma section só vira landmark de região se tiver um nome acessível, dado por aria-label ou aria-labelledby apontando para seu título.",
"Landmarks funcionam em conjunto com a hierarquia de títulos. Leitores de tela também permitem navegar de título em título, então uma página bem estruturada oferece dois mapas complementares: as regiões grandes e os títulos dentro delas. A regra prática é simples: use os elementos semânticos pelo significado, um único main, nav apenas para blocos importantes de links e rótulos quando houver repetição. Evite transformar tudo em landmark com role em divs; o elemento nativo já carrega o papel correto e dispensa remendos."],
"code": """<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo">Clínica Vida Plena</p>
    <nav aria-label="Navegação principal">
      <a href="/">Início</a>
      <a href="/especialidades.html">Especialidades</a>
      <a href="/agendar.html">Agendar consulta</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Especialidades</h1>
    <section aria-labelledby="titulo-cardio">
      <h2 id="titulo-cardio">Cardiologia</h2>
      <p>Consultas e exames do coração.</p>
    </section>
  </main>
  <aside aria-label="Informações rápidas">
    <h2>Horário de funcionamento</h2>
    <p>Segunda a sexta, das 7h às 19h.</p>
  </aside>
  <footer>
    <nav aria-label="Navegação do rodapé">
      <a href="/privacidade.html">Privacidade</a>
      <a href="/trabalhe-conosco.html">Trabalhe conosco</a>
    </nav>
    <p>© 2026 Clínica Vida Plena</p>
  </footer>
</body>""",
"code_explanation": [
"`<header>` — no topo do body, vira a landmark banner, onde ficam identidade do site e navegação principal.",
"`<nav aria-label=\"Navegação principal\">` — landmark de navegação rotulada, distinguível da navegação do rodapé.",
"`<main id=\"conteudo\">` — landmark única do conteúdo principal e destino do skip link.",
"`<section aria-labelledby=\"titulo-cardio\">` — com nome acessível vindo do título, a section vira uma região navegável.",
"`<aside aria-label=\"Informações rápidas\">` — conteúdo complementar anunciado como região complementary rotulada.",
"`<footer>` — landmark contentinfo, com a navegação institucional rotulada à parte."],
"example2_title": "Aplicando numa página de jornal com várias regiões",
"example2_context": "Um portal de notícias tem menu de editorias, matéria principal, lista de mais lidas e rodapé institucional. Com landmarks rotuladas, quem usa leitor de tela salta direto para a matéria ou para as mais lidas, sem atravessar o menu inteiro.",
"code2": """<body>
  <header>
    <p class="logo">Jornal da Cidade</p>
    <nav aria-label="Editorias">
      <a href="/politica.html">Política</a>
      <a href="/esportes.html">Esportes</a>
      <a href="/cultura.html">Cultura</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <article>
      <h1>Parque central reabre após reforma</h1>
      <p>A prefeitura entregou nesta segunda-feira...</p>
    </article>
  </main>
  <aside aria-label="Mais lidas">
    <h2>Mais lidas</h2>
    <ol>
      <li><a href="/noticia-1.html">Feira de artesanato muda de endereço</a></li>
      <li><a href="/noticia-2.html">Time local vence o clássico</a></li>
    </ol>
  </aside>
  <footer>
    <p>© 2026 Jornal da Cidade</p>
  </footer>
</body>""",
"example2_explanation": "O nav rotulado como Editorias se diferencia de qualquer outra navegação, o article dentro do main concentra a matéria e o aside Mais lidas vira uma região complementar fácil de alcançar ou de ignorar. Repare que não foi preciso nenhum role manual: os elementos semânticos já criam as landmarks, e os rótulos só entram onde há ambiguidade.",
"hands_on": [
"Crie o arquivo landmarks.html com header, nav, main, aside e footer representando a página de uma padaria.",
"Rotule o nav do topo como Navegação principal e adicione um segundo nav no rodapé rotulado como Navegação do rodapé.",
"Dentro do main, crie duas sections com títulos e aria-labelledby apontando para cada título.",
"Abra a página no navegador e use as ferramentas de acessibilidade para listar as landmarks detectadas, conferindo nomes e tipos.",
"Remova temporariamente os aria-label dos navs e observe como as duas navegações ficam indistinguíveis na lista de regiões.",
"Verifique se há exatamente um main na página e se o skip link aponta para ele."],
"exercise": "Estruture a página inicial de uma biblioteca comunitária usando landmarks: banner com navegação principal rotulada, main único com duas sections nomeadas pelos títulos, aside de avisos rotulado e rodapé com navegação institucional. Inclua o skip link da aula 51 e confira, nas ferramentas do navegador, a lista de regiões gerada.",
"solution_code": """<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo">Biblioteca Comunitária Ler é Viver</p>
    <nav aria-label="Navegação principal">
      <a href="/">Início</a>
      <a href="/acervo.html">Acervo</a>
      <a href="/eventos.html">Eventos</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Bem-vindo à biblioteca</h1>
    <section aria-labelledby="titulo-novidades">
      <h2 id="titulo-novidades">Novidades do acervo</h2>
      <p>Chegaram 120 livros de literatura brasileira.</p>
    </section>
    <section aria-labelledby="titulo-clube">
      <h2 id="titulo-clube">Clube de leitura</h2>
      <p>Encontros às quartas, às 19h.</p>
    </section>
  </main>
  <aside aria-label="Avisos">
    <h2>Avisos</h2>
    <p>Fecharemos no feriado de 25 de dezembro.</p>
  </aside>
  <footer>
    <nav aria-label="Navegação do rodapé">
      <a href="/sobre.html">Sobre</a>
      <a href="/contato.html">Contato</a>
    </nav>
    <p>© 2026 Biblioteca Ler é Viver</p>
  </footer>
</body>""",
"solution_explanation": "A página tem um único main, duas navegações rotuladas de forma distinta, sections nomeadas pelos próprios títulos via aria-labelledby e aside rotulado como Avisos. O critério de acerto é a lista de landmarks mostrar regiões claras e sem duplicidade ambígua: banner, navegação principal, main com suas regiões, complementary de avisos, contentinfo com navegação do rodapé. Se alguma section não aparecer como região, provavelmente falta o nome acessível.",
"challenge": "Pegue uma página antiga feita só com divs e reescreva sua estrutura com landmarks, sem mudar o visual. Liste quais divs viraram header, nav, main, aside e footer e quais continuaram div por serem apenas agrupamentos visuais, justificando cada escolha.",
"common_error": "O erro mais comum é exagerar: transformar cada bloco em nav, usar vários main ou colocar role de landmark em dezenas de divs. O resultado é uma lista de regiões tão longa que perde a utilidade, como um mapa com ruas demais. Outro deslize é repetir navs sem rótulo. Para diagnosticar, liste as landmarks nas ferramentas de acessibilidade: se houver regiões duplicadas sem nome ou mais de um main, simplifique até restarem apenas as regiões que uma pessoa realmente usaria para se orientar.",
"quiz": [
{"question": "O que são landmarks?", "answer": "Regiões de referência da página, como banner, navegação, main e rodapé, que leitores de tela anunciam e permitem alcançar por atalhos.", "explanation": "Elas funcionam como capítulos, permitindo pular direto para a parte desejada sem percorrer tudo."},
{"question": "Por que rotular navs quando há mais de um na página?", "answer": "Para distingui-los, já que sem rótulo o leitor de tela anuncia apenas navegação repetidas vezes.", "explanation": "Com aria-label, surgem nomes claros como Navegação principal e Navegação do rodapé."},
{"question": "Quantos elementos main uma página deve ter?", "answer": "Apenas um, contendo o conteúdo principal daquela página.", "explanation": "O main único é a referência para onde o skip link aponta e onde o leitor de tela espera o conteúdo central."}],
"summary": "Landmarks transformam a estrutura visual da página em um mapa navegável por leitores de tela: header, nav, main, aside e footer criam regiões com papéis próprios. Um único main, navs rotulados quando repetidos e sections nomeadas pelos títulos completam o mapa. Junto da hierarquia de títulos, isso permite chegar a qualquer parte da página em poucos comandos.",
"next_bridge": "Na próxima aula, você vai juntar tudo o que viu de acessibilidade em uma auditoria prática: um roteiro para examinar uma página, encontrar barreiras e corrigi-las em ordem de impacto."
},
{
"number": 55,
"title": "Auditoria de acessibilidade HTML",
"objective": "Ao final desta aula, você saberá auditar uma página HTML em busca de barreiras de acessibilidade, usando um roteiro de verificação manual e ferramentas do navegador, e registrar os problemas por ordem de impacto com a correção correspondente.",
"explanation": [
"Auditar acessibilidade é examinar uma página com os olhos de quem a usa de formas diferentes: só com teclado, com leitor de tela, com zoom alto ou sem distinguir cores. Não é uma caça a erros por esporte; é um método para encontrar barreiras reais, aquelas que impedem alguém de ler, navegar ou concluir uma tarefa. A boa notícia é que a maior parte das barreiras nasce de poucos problemas repetidos: imagens sem texto alternativo, campos sem rótulo, títulos fora de ordem, foco invisível e contraste baixo. Um roteiro fixo ajuda a não esquecer nenhum deles.",
"O primeiro teste é o do teclado. Desconecte o mouse mentalmente e percorra a página com Tab: o foco aparece sempre, em ordem lógica, sem ficar preso em algum componente? Existe skip link? Todos os botões e links podem ser acionados com Enter ou Espaço? Em seguida vem o teste de estrutura: a página tem um único h1, títulos em hierarquia sem saltos, landmarks presentes e rotuladas, e o idioma declarado no atributo lang? Esses itens, que você estudou nas aulas anteriores, formam a espinha dorsal da leitura por tecnologias assistivas.",
"O terceiro bloco é o de conteúdo e formulários. Cada imagem informativa tem alt que transmite a informação, e imagens decorativas têm alt vazio? Cada campo tem label ligado, erros são descritos em texto e ligados com aria-describedby? Links dizem para onde vão, sem clique aqui repetido? Por fim, o teste visual: o texto mantém contraste suficiente sobre o fundo, a página continua utilizável com zoom de 200% e nada depende só de cor para transmitir significado, como um gráfico em que as séries só se distinguem pela cor.",
"Ferramentas automáticas, como o painel de acessibilidade do navegador e validadores, aceleram a auditoria apontando problemas óbvios, mas elas não julgam qualidade: um alt presente pode ser inútil, e uma ordem de Tab tecnicamente válida pode ser confusa. Por isso, o registro final combina achados automáticos e manuais, classificados por impacto: primeiro o que impede a tarefa, depois o que dificulta, por último o que apenas incomoda. Auditoria boa termina em correção e reteste, não em uma lista guardada na gaveta."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Página auditada — exemplo corrigido</title>
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <nav aria-label="Navegação principal">
      <a href="/">Início</a>
      <a href="/cursos.html">Cursos</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Cursos de informática</h1>
    <img src="turma.jpg" alt="Turma de alunos praticando em computadores da sala 2">
    <h2>Inscrição</h2>
    <form action="/inscrever" method="post">
      <label for="nome">Nome completo</label>
      <input id="nome" name="nome" type="text" required>
      <label for="email">E-mail</label>
      <input id="email" name="email" type="email" required>
      <button type="submit">Enviar inscrição</button>
    </form>
  </main>
  <footer><p>© 2026 Escola Conecta</p></footer>
</body>
</html>""",
"code_explanation": [
"`<html lang=\"pt-BR\">` — declara o idioma, para o leitor de tela usar a pronúncia correta.",
"`class=\"skip-link\"` — atalho para o conteúdo, primeiro item focável da página auditada.",
"`<h1>` único e `<h2>` em seguida — hierarquia de títulos sem saltos, navegável por atalhos do leitor de tela.",
"`alt=\"Turma de alunos...\"` — texto alternativo que transmite a informação da foto, não apenas foto ou imagem.",
"`<label for=\"nome\">` — cada campo tem rótulo ligado por for e id, anunciado ao receber foco.",
"`<button type=\"submit\">Enviar inscrição</button>` — botão real, focável e acionável pelo teclado, com texto que descreve a ação."],
"example2_title": "Aplicando numa página de pizzaria com problemas",
"example2_context": "Uma pizzaria pede uma auditoria da página de pedidos. O código original usa divs clicáveis, imagem sem alt e campo sem rótulo; a versão corrigida mostra o antes e o depois de cada barreira encontrada.",
"code2": """<!-- Antes: barreiras encontradas -->
<div class="menu">
  <div onclick="abrirCardapio()">Cardápio</div>
</div>
<img src="pizza.jpg">
<input type="text" placeholder="Seu endereço">
<div class="botao" onclick="pedir()">Pedir</div>

<!-- Depois: correções aplicadas -->
<nav aria-label="Navegação principal">
  <a href="/cardapio.html">Cardápio</a>
</nav>
<img src="pizza.jpg" alt="Pizza de calabresa com bordas douradas sobre tábua de madeira">
<label for="endereco">Endereço de entrega</label>
<input id="endereco" name="endereco" type="text" autocomplete="street-address">
<button type="button">Fazer pedido</button>""",
"example2_explanation": "Cada correção troca um remendo visual por um elemento com significado: a div clicável vira link dentro de nav, a imagem ganha alt descritivo, o placeholder deixa de ser o único rótulo e surge um label de verdade, e a div botão vira button focável pelo teclado. A auditoria registra cada item com impacto: sem essas correções, quem usa teclado ou leitor de tela simplesmente não consegue pedir a pizza.",
"hands_on": [
"Escolha uma página simples que você já criou e abra-a no navegador sem usar o mouse, percorrendo tudo com Tab e Shift+Tab.",
"Anote se o foco está sempre visível, se a ordem faz sentido e se existe skip link funcionando.",
"Inspecione a estrutura: conte os h1, verifique a ordem dos títulos e liste as landmarks nas ferramentas de acessibilidade.",
"Confira imagens e formulários: toda imagem informativa tem alt útil? Todo campo tem label ligado?",
"Aplique zoom de 200% e verifique se o conteúdo continua legível e sem rolagem horizontal forçada.",
"Monte uma tabela de achados com problema, impacto e correção, ordenada do mais grave para o menos grave, e corrija os dois primeiros itens."],
"exercise": "Audite uma página de formulário de contato criada por você ou fornecida pelo instrutor. Entregue a página corrigida e uma lista de pelo menos cinco achados, cada um com descrição do problema, impacto para o usuário e correção aplicada. Os achados devem cobrir teclado, estrutura, imagens ou links e formulários.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Contato — Padaria Trigo Real</title>
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <nav aria-label="Navegação principal">
      <a href="/">Início</a>
      <a href="/cardapio.html">Cardápio</a>
      <a href="/contato.html" aria-current="page">Contato</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Fale com a padaria</h1>
    <p>Respondemos em até um dia útil.</p>
    <form action="/contato" method="post">
      <label for="nome">Nome</label>
      <input id="nome" name="nome" type="text" required>
      <label for="mensagem">Mensagem</label>
      <textarea id="mensagem" name="mensagem" rows="5" required></textarea>
      <button type="submit">Enviar mensagem</button>
    </form>
  </main>
  <footer><p>© 2026 Padaria Trigo Real</p></footer>
</body>
</html>""",
"solution_explanation": "A página corrigida reúne os itens do roteiro: lang declarado, skip link, landmark de navegação rotulada com aria-current na página atual, h1 único, labels ligados aos campos e botão real com texto descritivo. A lista de achados deve conectar cada problema ao impacto, por exemplo campo sem label impede saber o que digitar com leitor de tela, e indicar a correção feita. Achados genéricos sem impacto não contam como auditoria.",
"challenge": "Audite a página inicial de um site real que você usa com frequência, apenas observando e testando pelo teclado, sem alterar nada. Registre três barreiras e três acertos, e escreva como você corrigiria a barreira mais grave se fosse o responsável pelo site.",
"common_error": "O erro mais comum é confiar só na ferramenta automática e declarar a página acessível porque o relatório veio sem erros. Ferramentas detectam ausência de alt, mas não percebem alt inútil como imagem123.jpg, nem ordem de foco confusa, nem link clique aqui repetido dez vezes. O diagnóstico correto combina o relatório automático com os testes manuais de teclado, estrutura e leitura. Se você não percorreu a página com Tab, a auditoria está incompleta, por mais verde que o relatório esteja.",
"quiz": [
{"question": "Qual é o primeiro teste de uma auditoria de acessibilidade e por quê?", "answer": "O teste de teclado, percorrendo a página com Tab para verificar foco visível, ordem lógica e ausência de armadilhas de foco.", "explanation": "Se a página não funciona pelo teclado, ela exclui quem não usa mouse e muitos usuários de tecnologias assistivas."},
{"question": "Por que ferramentas automáticas não bastam para auditar?", "answer": "Porque elas detectam presença ou ausência de atributos, mas não julgam qualidade, como um alt inútil ou uma ordem de foco confusa.", "explanation": "A auditoria completa combina relatório automático com testes manuais de teclado, estrutura e conteúdo."},
{"question": "Como os achados de uma auditoria devem ser organizados?", "answer": "Por impacto: primeiro o que impede a tarefa, depois o que dificulta e por último o que apenas incomoda.", "explanation": "Priorizar pelo impacto garante que as barreiras mais graves sejam corrigidas antes dos detalhes."}],
"summary": "Auditar acessibilidade é seguir um roteiro: teclado, estrutura e landmarks, imagens, links e formulários, e por fim contraste e zoom. Ferramentas automáticas ajudam, mas o julgamento é manual. Os achados são registrados por impacto e terminam em correção e reteste. Com esse método, acessibilidade deixa de ser sorte e vira processo.",
"next_bridge": "Encerramos o bloco de acessibilidade. Nas próximas dez aulas, você vai aplicar tudo em projetos completos, começando pela página de artigo, com estrutura editorial profissional."
},
{
"number": 56,
"title": "Projeto: página de artigo",
"objective": "Neste projeto, você construirá uma página de artigo completa e semântica, com cabeçalho, navegação, artigo com título, autor, data, imagem com legenda, citações, conteúdo complementar e rodapé, aplicando acessibilidade e boas práticas de SEO.",
"explanation": [
"Uma página de artigo é o coração de blogs, jornais e revistas digitais. O desafio dela não é visual, é estrutural: o texto principal precisa estar claramente separado da navegação, dos anúncios e das sugestões de leitura, para que buscadores entendam o conteúdo e leitores de tela cheguem direto à matéria. Por isso, o artigo mora dentro de um elemento article, que por sua vez fica dentro do main, e tudo o que é complementar, como artigos relacionados, vai para um aside claramente rotulado.",
"Dentro do article, a ordem conta uma história. O título principal é o h1 da página; logo abaixo vêm as informações de autoria e data, marcadas com address para o autor e time com datetime para a data legível por máquina. A imagem de abertura usa figure e figcaption, com alt que descreve a cena. O corpo do texto alterna parágrafos, subtítulos h2 e h3 em hierarquia, listas quando há enumeração e blockquote para citações, sempre com a fonte indicada. Essa estrutura é o que permite a alguém navegar só pelos títulos e entender o esqueleto do texto.",
"Ao redor do artigo, a página precisa de contexto sem roubar a cena. O header traz a identidade da publicação e a navegação principal; uma trilha de migalhas de pão, com nav rotulado e aria-current, mostra onde o artigo está dentro do site. O aside pode trazer o perfil do autor e links para textos relacionados, e o footer fecha com informações institucionais. O skip link, como sempre, é o primeiro elemento focável, levando direto ao main e poupando o leitor de atravessar o menu a cada matéria.",
"Por fim, a página de artigo é uma vitrine de metadados: title específico, meta description que resume a matéria e tags Open Graph para o compartilhamento em redes sociais. Esses detalhes, estudados nas aulas 28 e 29, decidem como o artigo aparece no Google e no WhatsApp de quem compartilha. Construir essa página com calma, elemento por elemento, é o melhor treino de semântica que existe, porque cada escolha tem um motivo claro ligado à leitura."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Como a feira livre virou ponto de encontro do bairro — Jornal da Cidade</title>
  <meta name="description" content="A feira de sábado completa 40 anos e segue reunindo produtores e moradores do bairro Central.">
  <meta property="og:title" content="Como a feira livre virou ponto de encontro do bairro">
  <meta property="og:type" content="article">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo"><a href="/">Jornal da Cidade</a></p>
    <nav aria-label="Navegação principal">
      <a href="/cidade.html">Cidade</a>
      <a href="/cultura.html">Cultura</a>
      <a href="/esportes.html">Esportes</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <nav aria-label="Trilha de navegação">
      <ol>
        <li><a href="/">Início</a></li>
        <li><a href="/cidade.html">Cidade</a></li>
        <li aria-current="page">Feira livre</li>
      </ol>
    </nav>
    <article>
      <h1>Como a feira livre virou ponto de encontro do bairro</h1>
      <p>Por <address class="autor"><a href="/autores/ana.html">Ana Ribeiro</a></address>
      em <time datetime="2026-12-12">12 de dezembro de 2026</time></p>
      <figure>
        <img src="feira.jpg" alt="Barracas coloridas da feira com moradores escolhendo frutas">
        <figcaption>Feira de sábado na praça Central, que completa 40 anos.</figcaption>
      </figure>
      <p>Há quatro décadas, o sábado no bairro Central começa com o cheiro de pastel...</p>
      <h2>Produtores que atravessam gerações</h2>
      <p>Seu Jorge herdou a barraca de verduras do pai...</p>
      <blockquote>
        <p>A feira é o lugar onde o bairro se reconhece.</p>
        <footer>— <cite>Marta Lima, presidente da associação de moradores</cite></footer>
      </blockquote>
      <h2>Serviço</h2>
      <ul>
        <li>Quando: sábados, das 6h às 13h</li>
        <li>Onde: praça Central</li>
      </ul>
    </article>
  </main>
  <aside aria-label="Artigos relacionados">
    <h2>Leia também</h2>
    <ul>
      <li><a href="/mercado.html">Mercado municipal ganha nova cobertura</a></li>
      <li><a href="/horta.html">Horta comunitária abre inscrições</a></li>
    </ul>
  </aside>
  <footer>
    <p>© 2026 Jornal da Cidade</p>
  </footer>
</body>
</html>""",
"code_explanation": [
"`<title>` e `<meta name=\"description\">` — título e resumo específicos da matéria, usados por buscadores e compartilhamentos.",
"`<nav aria-label=\"Trilha de navegação\">` — migalhas de pão em lista ordenada, com aria-current na página atual.",
"`<article>` — concentra a matéria completa, separando-a da navegação e do conteúdo complementar.",
"`<time datetime=\"2026-12-12\">` — data legível por máquina e por pessoas ao mesmo tempo.",
"`<figure>` e `<figcaption>` — imagem de abertura com legenda associada e alt descritivo.",
"`<blockquote>` com `<cite>` — citação marcada semanticamente, com a fonte identificada.",
"`<aside aria-label=\"Artigos relacionados\">` — sugestões de leitura fora do artigo, como região complementar rotulada."],
"example2_title": "Aplicando num artigo de blog de receitas",
"example2_context": "Um blog de culinária publica uma receita de bolo de cenoura. A estrutura é a mesma de um jornal, mas o conteúdo pede lista de ingredientes, passos numerados e tempo de preparo marcado com time.",
"code2": """<main id="conteudo" tabindex="-1">
  <article>
    <h1>Bolo de cenoura com cobertura de chocolate</h1>
    <p>Por <a href="/sobre.html">Equipe Cozinha da Vó</a> ·
       Tempo total: <time datetime="PT50M">50 minutos</time></p>
    <figure>
      <img src="bolo-cenoura.jpg" alt="Fatia de bolo de cenoura com cobertura brilhante de chocolate">
      <figcaption>O clássico bolo de cenoura, fofinho e com cobertura craquelada.</figcaption>
    </figure>
    <h2>Ingredientes</h2>
    <ul>
      <li>3 cenouras médias</li>
      <li>4 ovos</li>
      <li>2 xícaras de açúcar</li>
      <li>2 e 1/2 xícaras de farinha de trigo</li>
    </ul>
    <h2>Modo de preparo</h2>
    <ol>
      <li>Bata cenouras, ovos, óleo e açúcar no liquidificador.</li>
      <li>Misture a farinha e o fermento à mão.</li>
      <li>Asse a 180 °C por <time datetime="PT40M">40 minutos</time>.</li>
    </ol>
    <h2>Dica da vó</h2>
    <p>Não abra o forno nos primeiros 30 minutos para o bolo não murchar.</p>
  </article>
</main>""",
"example2_explanation": "A receita usa lista não ordenada para ingredientes, porque a ordem não importa, e lista ordenada para o preparo, porque a sequência é essencial. Os tempos usam time com duração em formato de máquina, PT50M, e texto amigável para leitura. É a mesma semântica do artigo jornalístico, adaptada ao conteúdo: quem navega pelos títulos encontra ingredientes, preparo e dica em segundos.",
"hands_on": [
"Crie o arquivo artigo.html com a estrutura completa: head com title, description e Open Graph, e body com skip link, header, main, aside e footer.",
"Escolha um tema que você domina e escreva o h1, a linha de autoria com address e a data com time e datetime.",
"Adicione uma imagem de abertura dentro de figure, com alt descritivo e figcaption que acrescente informação.",
"Escreva pelo menos três seções com h2, parágrafos reais e uma lista ou citação marcada com blockquote e cite.",
"Crie o aside de artigos relacionados com três links de textos descritivos e rotule a região com aria-label.",
"Audite a página com o roteiro da aula 55: teclado, títulos, landmarks e alt, corrigindo o que encontrar."],
"exercise": "Construa a página de artigo de um blog de viagens sobre uma cidade que você conhece. Inclua metadados completos, trilha de navegação, autoria e data semânticas, imagem com legenda, pelo menos três subtítulos, uma citação e um aside de relacionados. A página deve passar no teste de teclado e ter um único h1.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Um fim de semana em Ouro Preto — Mochila Leve</title>
  <meta name="description" content="Roteiro de dois dias por Ouro Preto: igrejas, museus e onde comer bem gastando pouco.">
  <meta property="og:title" content="Um fim de semana em Ouro Preto">
  <meta property="og:type" content="article">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo"><a href="/">Mochila Leve</a></p>
    <nav aria-label="Navegação principal">
      <a href="/destinos.html">Destinos</a>
      <a href="/dicas.html">Dicas</a>
      <a href="/sobre.html">Sobre</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <article>
      <h1>Um fim de semana em Ouro Preto</h1>
      <p>Por <address class="autor"><a href="/autores/luiza.html">Luiza Prado</a></address>
      em <time datetime="2026-11-28">28 de novembro de 2026</time></p>
      <figure>
        <img src="ouro-preto.jpg" alt="Ladeira de pedra com casarões coloniais e igreja ao fundo">
        <figcaption>Centro histórico de Ouro Preto ao entardecer.</figcaption>
      </figure>
      <p>Dois dias bastam para conhecer o essencial da cidade...</p>
      <h2>Sábado: igrejas e museus</h2>
      <p>Comece pela Praça Tiradentes e desça a ladeira...</p>
      <h2>Domingo: feira e comida mineira</h2>
      <p>A feira de pedra-sabão funciona até o meio-dia...</p>
      <blockquote>
        <p>Quem sobe as ladeiras devagar enxerga outra cidade.</p>
        <footer>— <cite>Guia local entrevistado</cite></footer>
      </blockquote>
    </article>
  </main>
  <aside aria-label="Artigos relacionados">
    <h2>Continue viajando</h2>
    <ul>
      <li><a href="/mariana.html">Mariana em um dia</a></li>
      <li><a href="/trem.html">Passeio de trem até Mariana</a></li>
    </ul>
  </aside>
  <footer><p>© 2026 Mochila Leve</p></footer>
</body>
</html>""",
"solution_explanation": "A solução reúne metadados de artigo, autoria e data semânticas, imagem com legenda, subtítulos em hierarquia, citação com fonte e aside rotulado. O critério de acerto é estrutural: um único h1, article dentro do main, relacionados fora do article e skip link funcional. Se o texto puder ser entendido navegando só pelos títulos, a estrutura está correta.",
"challenge": "Adicione ao seu artigo uma seção de comentários usando article aninhado para cada comentário, com autor e data, e um formulário de comentário acessível com labels e mensagens de erro no padrão da aula 53.",
"common_error": "O erro mais comum em página de artigo é usar vários h1, um para o nome do site, outro para o título da matéria e outro para chamadas laterais. Isso quebra a hierarquia e confunde quem navega por títulos. Outro deslize é colocar os artigos relacionados dentro do article principal. Para diagnosticar, liste os títulos da página em ordem: deve haver um h1, o da matéria, e os demais títulos devem descer de nível sem saltos, como um sumário bem feito.",
"quiz": [
{"question": "Por que o texto da matéria fica dentro de um article?", "answer": "Porque o article marca um conteúdo completo e independente, separando a matéria da navegação e do conteúdo complementar.", "explanation": "Isso ajuda buscadores, leitores de tela e ferramentas de leitura a identificar onde está o conteúdo principal."},
{"question": "Qual a função do atributo datetime no elemento time?", "answer": "Fornecer a data em formato legível por máquina, enquanto o texto visível pode estar em formato amigável.", "explanation": "Assim, buscadores e tecnologias assistivas interpretam a data sem ambiguidade."},
{"question": "Onde devem ficar os links de artigos relacionados?", "answer": "Fora do article, em um aside rotulado como conteúdo complementar.", "explanation": "Eles não fazem parte da matéria; separá-los mantém o artigo limpo e a navegação previsível."}],
"summary": "A página de artigo combina metadados de SEO e compartilhamento, trilha de navegação, article com autoria, data, imagem legendada, subtítulos hierárquicos e citações marcadas, além de aside de relacionados e skip link. É o projeto que melhor treina semântica, porque cada elemento tem função clara na leitura.",
"next_bridge": "Na próxima aula, o projeto é uma página de portfólio: como apresentar trabalhos, habilidades e depoimentos com estrutura que impressiona pessoas e buscadores."
},
{
"number": 57,
"title": "Projeto: página de portfólio",
"objective": "Neste projeto, você construirá uma página de portfólio completa, com apresentação pessoal, grade de projetos, habilidades, depoimentos e chamada para contato, usando semântica, imagens acessíveis e links descritivos.",
"explanation": [
"O portfólio é a página em que um profissional mostra o que sabe fazer. Quem visita quer responder três perguntas em poucos segundos: quem é essa pessoa, o que ela já fez e como falo com ela. A estrutura HTML precisa entregar essas respostas nessa ordem: uma apresentação curta no topo, com nome como h1 e uma frase sobre a especialidade; depois os projetos; depois habilidades e depoimentos; e, por fim, um convite claro para contato. Se a estrutura mistura tudo, o visitante desiste antes de entender o valor do trabalho.",
"Cada projeto do portfólio é um conteúdo independente, então cada um merece um article próprio, com título h3, imagem com alt que descreva o resultado, um parágrafo curto sobre o problema resolvido e links para ver o projeto e, quando fizer sentido, para o código. Agrupar esses articles dentro de uma section com h2 Projetos cria um mapa claro. Evite cartões clicáveis inteiros feitos com div: links devem ser links, com texto que diga para onde vão, como Ver o site da padaria Trigo Real, e não um genérico clique aqui repetido em todos os projetos.",
"Habilidades e depoimentos pedem marcações próprias. Habilidades funcionam bem como lista, porque são uma enumeração simples; se quiser mostrar nível, o elemento meter pode representar proficiência, mas sempre acompanhado de texto, nunca só com barrinhas coloridas. Depoimentos são citações: blockquote com o texto e footer ou cite indicando quem falou e de qual empresa. Essa marcação dá credibilidade e ainda ajuda buscadores a entender que ali há avaliações de clientes reais.",
"Por fim, o portfólio precisa facilitar o contato e o compartilhamento. Um section de contato com e-mail, redes profissionais e link para a página de contato fecha a página com uma ação clara. Metadados Open Graph com foto e descrição fazem o link ficar bonito quando compartilhado. E lembre da acessibilidade: alt em todas as imagens de projeto, contraste no texto sobre fotos e navegação completa pelo teclado. Um portfólio acessível já é, por si só, uma demonstração de competência."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Marina Duarte — Desenvolvedora front-end</title>
  <meta name="description" content="Portfólio de Marina Duarte, desenvolvedora front-end especializada em sites rápidos e acessíveis para pequenos negócios.">
  <meta property="og:title" content="Marina Duarte — Desenvolvedora front-end">
  <meta property="og:type" content="website">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <nav aria-label="Navegação principal">
      <a href="#projetos">Projetos</a>
      <a href="#habilidades">Habilidades</a>
      <a href="#contato">Contato</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <section aria-labelledby="titulo-apresentacao">
      <h1 id="titulo-apresentacao">Marina Duarte</h1>
      <p>Desenvolvedora front-end. Crio sites rápidos e acessíveis para pequenos negócios.</p>
      <img src="marina.jpg" alt="Retrato de Marina Duarte sorrindo em seu escritório">
    </section>
    <section id="projetos" aria-labelledby="titulo-projetos">
      <h2 id="titulo-projetos">Projetos</h2>
      <article>
        <h3>Site da Padaria Trigo Real</h3>
        <img src="padaria.jpg" alt="Página inicial do site da padaria com foto de pães artesanais">
        <p>Cardápio online e pedidos pelo WhatsApp; as encomendas de fim de semana dobraram.</p>
        <p><a href="https://exemplo.com/padaria">Ver o site da Padaria Trigo Real</a></p>
      </article>
      <article>
        <h3>Loja da Papelaria Colorida</h3>
        <img src="papelaria.jpg" alt="Vitrine virtual da papelaria com cadernos coloridos">
        <p>Catálogo com busca e filtros, pensado para compras pelo celular.</p>
        <p><a href="https://exemplo.com/papelaria">Ver a loja da Papelaria Colorida</a></p>
      </article>
    </section>
    <section id="habilidades" aria-labelledby="titulo-habilidades">
      <h2 id="titulo-habilidades">Habilidades</h2>
      <ul>
        <li>HTML semântico e acessibilidade</li>
        <li>CSS responsivo</li>
        <li>JavaScript para interfaces</li>
      </ul>
    </section>
    <section aria-labelledby="titulo-depoimentos">
      <h2 id="titulo-depoimentos">Depoimentos</h2>
      <blockquote>
        <p>A Marina refez nosso site e os pedidos online cresceram no primeiro mês.</p>
        <footer>— <cite>Paulo Santos, dono da Padaria Trigo Real</cite></footer>
      </blockquote>
    </section>
    <section id="contato" aria-labelledby="titulo-contato">
      <h2 id="titulo-contato">Vamos conversar?</h2>
      <p>Escreva para <a href="mailto:marina@exemplo.com">marina@exemplo.com</a>
      ou veja meu <a href="https://exemplo.com/linkedin">perfil no LinkedIn</a>.</p>
    </section>
  </main>
  <footer><p>© 2026 Marina Duarte</p></footer>
</body>
</html>""",
"code_explanation": [
"`<h1>Marina Duarte</h1>` — o nome é o título principal; a especialidade vem logo abaixo em parágrafo.",
"`<section id=\"projetos\">` — agrupa os trabalhos sob um h2, com id para o link do menu apontar direto para cá.",
"`<article>` por projeto — cada trabalho é independente, com h3, imagem com alt e link descritivo.",
"`<ul>` de habilidades — enumeração simples marcada como lista, fácil de ler e de anunciar.",
"`<blockquote>` com `<cite>` — depoimento como citação, com autor e empresa identificados.",
"`<a href=\"mailto:...\">` — contato direto por e-mail, sem obrigar o visitante a preencher formulário."],
"example2_title": "Aplicando no portfólio de uma fotógrafa",
"example2_context": "Uma fotógrafa de casamentos quer mostrar ensaios recentes e facilitar pedidos de orçamento. O portfólio dela usa figure para cada ensaio, com legenda indicando local e tipo de evento.",
"code2": """<main id="conteudo" tabindex="-1">
  <section aria-labelledby="titulo-ensaios">
    <h1>Clara Nogueira — Fotografia de casamentos</h1>
    <p>Registro casamentos com luz natural em todo o estado de São Paulo.</p>
    <h2 id="titulo-ensaios">Ensaios recentes</h2>
    <figure>
      <img src="casamento-campo.jpg" alt="Noivos abraçados em campo ao pôr do sol">
      <figcaption>Casamento no campo, Fazenda Santa Rita — março de 2026</figcaption>
    </figure>
    <figure>
      <img src="casamento-praia.jpg" alt="Cerimônia na areia com arco de flores brancas">
      <figcaption>Cerimônia na praia, Ilhabela — novembro de 2025</figcaption>
    </figure>
  </section>
  <section aria-labelledby="titulo-orcamento">
    <h2 id="titulo-orcamento">Peça um orçamento</h2>
    <p>Conte a data e o local pelo e-mail
    <a href="mailto:clara@exemplo.com">clara@exemplo.com</a>.</p>
  </section>
</main>""",
"example2_explanation": "Para uma fotógrafa, a imagem é o produto, então cada ensaio usa figure e figcaption com contexto de local e data, e o alt descreve a cena para quem não a vê. A chamada para orçamento fica em section própria, separada da galeria. A estrutura é a mesma do portfólio de desenvolvedora; muda o conteúdo, não a lógica semântica.",
"hands_on": [
"Crie o arquivo portfolio.html com head completo, skip link, header com navegação por âncoras e main.",
"Escreva a apresentação com seu nome ou nome fictício como h1, uma frase de especialidade e uma foto com alt descritivo.",
"Adicione a section de projetos com pelo menos três articles, cada um com h3, imagem, descrição do resultado e link com texto descritivo.",
"Crie as sections de habilidades em lista e de depoimentos com blockquote e cite.",
"Feche com uma section de contato contendo e-mail e rede profissional, e o footer com seu nome e ano.",
"Teste a navegação pelo teclado e confira se os links do menu levam às sections certas."],
"exercise": "Construa o portfólio de um profissional fictício de outra área, como um arquiteto ou uma ilustradora. Inclua apresentação, pelo menos três projetos em article, habilidades em lista, um depoimento citado corretamente e seção de contato. Todos os links devem ter texto descritivo e todas as imagens, alt significativo.",
"solution_code": """<main id="conteudo" tabindex="-1">
  <section aria-labelledby="titulo-apresentacao">
    <h1 id="titulo-apresentacao">Rafael Costa — Ilustrador</h1>
    <p>Crio ilustrações editoriais e personagens para livros infantis.</p>
    <img src="rafael.jpg" alt="Rafael Costa desenhando em sua mesa de trabalho">
  </section>
  <section id="projetos" aria-labelledby="titulo-projetos">
    <h2 id="titulo-projetos">Projetos</h2>
    <article>
      <h3>Livro O Peixe Voador</h3>
      <img src="peixe-voador.jpg" alt="Capa ilustrada de um peixe azul voando sobre o mar">
      <p>32 ilustrações para livro infantil publicado em 2025.</p>
      <p><a href="https://exemplo.com/peixe-voador">Ver as ilustrações de O Peixe Voador</a></p>
    </article>
    <article>
      <h3>Campanha da Biblioteca Municipal</h3>
      <img src="campanha.jpg" alt="Cartaz ilustrado com crianças lendo sob uma árvore">
      <p>Cartazes para a semana de incentivo à leitura.</p>
      <p><a href="https://exemplo.com/campanha">Ver a campanha da biblioteca</a></p>
    </article>
    <article>
      <h3>Personagens do jogo Trilha Verde</h3>
      <img src="trilha-verde.jpg" alt="Três personagens de desenho em uma floresta">
      <p>Design de personagens para jogo educativo.</p>
      <p><a href="https://exemplo.com/trilha-verde">Ver os personagens de Trilha Verde</a></p>
    </article>
  </section>
  <section aria-labelledby="titulo-habilidades">
    <h2 id="titulo-habilidades">Habilidades</h2>
    <ul>
      <li>Ilustração digital e aquarela</li>
      <li>Design de personagens</li>
      <li>Diagramação de livros infantis</li>
    </ul>
  </section>
  <section aria-labelledby="titulo-depoimento">
    <h2 id="titulo-depoimento">Depoimento</h2>
    <blockquote>
      <p>As ilustrações do Rafael deram vida ao nosso livro.</p>
      <footer>— <cite>Editora Horizonte</cite></footer>
    </blockquote>
  </section>
  <section id="contato" aria-labelledby="titulo-contato">
    <h2 id="titulo-contato">Contato</h2>
    <p><a href="mailto:rafael@exemplo.com">rafael@exemplo.com</a></p>
  </section>
</main>""",
"solution_explanation": "O portfólio segue a ordem que o visitante espera: apresentação, projetos em articles independentes, habilidades em lista, depoimento citado e contato. O critério de acerto é cada projeto poder ser entendido isoladamente, com título, imagem descrita e link que diz o destino. Se todos os links dissessem saiba mais, a página falharia no teste de leitura por links do leitor de tela.",
"challenge": "Adicione ao portfólio uma section de serviços com preços usando uma tabela acessível no padrão da aula 52, e um link para baixar o currículo em PDF indicando formato e tamanho no texto do link.",
"common_error": "O erro mais comum é transformar o cartão inteiro do projeto em um link gigante com div e onclick, ou usar links repetidos de clique aqui. Quem navega por teclado não alcança a div, e quem usa leitor de tela ouve uma lista de links idênticos sem saber para onde vão. Outro deslize é imagem de projeto com alt vazio ou genérico. Para diagnosticar, liste os links da página: cada um deve fazer sentido sozinho, fora de contexto.",
"quiz": [
{"question": "Por que cada projeto do portfólio fica em um article?", "answer": "Porque cada projeto é um conteúdo independente e completo, com título, imagem, descrição e link próprios.", "explanation": "O article comunica essa independência para buscadores e tecnologias assistivas."},
{"question": "Como um depoimento deve ser marcado?", "answer": "Com blockquote para o texto e cite ou footer indicando quem falou.", "explanation": "A marcação de citação dá credibilidade e estrutura ao depoimento."},
{"question": "Por que evitar links com texto clique aqui no portfólio?", "answer": "Porque quem navega pela lista de links do leitor de tela não sabe para onde cada um leva.", "explanation": "Textos descritivos, como Ver o site da padaria, funcionam fora de contexto."}],
"summary": "O portfólio organiza apresentação, projetos em articles, habilidades em lista, depoimentos citados e contato claro, nessa ordem. Links descritivos, alt significativo e metadados de compartilhamento completam a página. Bem estruturado, ele convence em segundos e ainda demonstra, na prática, o cuidado do profissional.",
"next_bridge": "Na próxima aula, o projeto é a página de contato: formulário acessível, canais alternativos e informações de localização bem marcadas."
},
{
"number": 58,
"title": "Projeto: página de contato",
"objective": "Neste projeto, você construirá uma página de contato completa, com formulário acessível, canais alternativos de atendimento, endereço marcado semanticamente e horários de funcionamento.",
"explanation": [
"A página de contato existe para uma única coisa: permitir que a pessoa fale com a empresa sem esforço. Isso significa oferecer mais de um caminho, porque nem todo mundo quer ou pode preencher formulário. E-mail clicável, telefone com link tel:, WhatsApp e endereço físico são alternativas que atendem preferências e situações diferentes. Quem está no celular quer tocar e ligar; quem usa leitor de tela quer um formulário bem rotulado; quem prefere ir pessoalmente quer endereço e horário. A página boa atende todos sem esconder nenhum canal.",
"O formulário é a peça central e precisa ser impecável. Cada campo tem label visível ligado por for e id, tipos corretos de input para o teclado certo aparecer no celular, autocomplete para o navegador preencher nome e e-mail, e required apenas no que é realmente obrigatório. O campo de assunto pode ser um select com opções claras, que ainda ajuda a empresa a direcionar a mensagem. E o botão de envio diz o que faz: Enviar mensagem, não um genérico OK. Erros, quando acontecem, seguem o padrão acessível da aula 53.",
"As informações de localização também têm marcação própria. O endereço fica dentro de address, que indica informações de contato do autor ou da empresa. Horários de funcionamento podem usar time para cada horário, e uma lista de descrição combina bem dias e períodos. Se houver mapa incorporado por iframe, ele precisa de title descritivo, e o endereço em texto continua presente para quem não carrega o mapa. Nunca deixe a localização existir só dentro da imagem do mapa.",
"Por fim, a página de contato deve gerenciar expectativas: em quanto tempo a empresa responde, em quais dias e horários há atendimento e o que fazer em caso de urgência. Um parágrafo curto com essas informações reduz ansiedade e mensagens duplicadas. Estruturalmente, tudo isso mora em sections rotuladas dentro do main, com o formulário em destaque e os canais alternativos em aside ou section própria, para que qualquer pessoa encontre o caminho mais rápido para falar com a empresa."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Contato — Clínica Vida Plena</title>
  <meta name="description" content="Fale com a Clínica Vida Plena: formulário, telefone, WhatsApp, endereço e horários de atendimento.">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo"><a href="/">Clínica Vida Plena</a></p>
    <nav aria-label="Navegação principal">
      <a href="/">Início</a>
      <a href="/especialidades.html">Especialidades</a>
      <a href="/contato.html" aria-current="page">Contato</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Fale conosco</h1>
    <p>Respondemos em até um dia útil, de segunda a sexta.</p>
    <section aria-labelledby="titulo-formulario">
      <h2 id="titulo-formulario">Envie uma mensagem</h2>
      <form action="/contato" method="post">
        <label for="nome">Nome completo</label>
        <input id="nome" name="nome" type="text" autocomplete="name" required>
        <label for="email">E-mail</label>
        <input id="email" name="email" type="email" autocomplete="email" required>
        <label for="assunto">Assunto</label>
        <select id="assunto" name="assunto">
          <option>Agendamento</option>
          <option>Resultados de exames</option>
          <option>Convênios</option>
          <option>Outro assunto</option>
        </select>
        <label for="mensagem">Mensagem</label>
        <textarea id="mensagem" name="mensagem" rows="6" required></textarea>
        <button type="submit">Enviar mensagem</button>
      </form>
    </section>
    <aside aria-label="Outros canais de atendimento">
      <h2>Outros canais</h2>
      <address>
        Clínica Vida Plena<br>
        Rua das Flores, 123 — Centro<br>
        São Paulo, SP
      </address>
      <p>Telefone: <a href="tel:+551133334444">(11) 3333-4444</a></p>
      <p>E-mail: <a href="mailto:contato@vidaplena.exemplo.com">contato@vidaplena.exemplo.com</a></p>
      <h3>Horários</h3>
      <dl>
        <dt>Segunda a sexta</dt>
        <dd><time>7h</time> às <time>19h</time></dd>
        <dt>Sábado</dt>
        <dd><time>8h</time> às <time>12h</time></dd>
      </dl>
    </aside>
  </main>
  <footer><p>© 2026 Clínica Vida Plena</p></footer>
</body>
</html>""",
"code_explanation": [
"`<h1>Fale conosco</h1>` com prazo de resposta logo abaixo — gerencia a expectativa de quem envia a mensagem.",
"`autocomplete=\"name\"` e `autocomplete=\"email\"` — permitem ao navegador preencher os dados e reduzem erros de digitação.",
"`<select id=\"assunto\">` — opções claras que ajudam a direcionar a mensagem dentro da empresa.",
"`<address>` — marca o endereço como informação de contato da clínica, não como texto comum.",
"`<a href=\"tel:+551133334444\">` — telefone clicável, essencial para quem acessa pelo celular.",
"`<dl>` com `<dt>` e `<dd>` — lista de descrição combinando dias e horários de funcionamento."],
"example2_title": "Aplicando na página de contato de uma escola de idiomas",
"example2_context": "Uma escola de idiomas recebe muitas perguntas sobre turmas e preços. A página de contato dela separa o formulário por interesse e oferece atendimento presencial com endereço e horários da secretaria.",
"code2": """<main id="conteudo" tabindex="-1">
  <h1>Contato — Escola de Idiomas Ponte</h1>
  <section aria-labelledby="titulo-mensagem">
    <h2 id="titulo-mensagem">Peça informações</h2>
    <form action="/contato" method="post">
      <label for="nome">Nome</label>
      <input id="nome" name="nome" type="text" autocomplete="name" required>
      <label for="telefone">Telefone ou WhatsApp</label>
      <input id="telefone" name="telefone" type="tel" autocomplete="tel" required>
      <fieldset>
        <legend>Idioma de interesse</legend>
        <label><input type="radio" name="idioma" value="ingles"> Inglês</label>
        <label><input type="radio" name="idioma" value="espanhol"> Espanhol</label>
        <label><input type="radio" name="idioma" value="frances"> Francês</label>
      </fieldset>
      <label for="mensagem">Mensagem</label>
      <textarea id="mensagem" name="mensagem" rows="4"></textarea>
      <button type="submit">Solicitar contato</button>
    </form>
  </section>
  <aside aria-label="Atendimento presencial">
    <h2>Secretaria</h2>
    <address>Avenida Central, 890 — sala 12, Belo Horizonte, MG</address>
    <p>Segunda a sexta, das <time>9h</time> às <time>18h</time>.</p>
  </aside>
</main>""",
"example2_explanation": "O fieldset com legend agrupa os idiomas de interesse, para o leitor de tela anunciar a pergunta junto de cada opção. O campo de telefone usa type=tel e autocomplete=tel, facilitando o preenchimento no celular. A secretaria aparece em aside rotulado, como caminho alternativo ao formulário para quem prefere atendimento presencial.",
"hands_on": [
"Crie o arquivo contato.html com head, skip link, header, main e footer, escolhendo uma empresa fictícia.",
"Escreva o h1 e um parágrafo com o prazo de resposta e os dias de atendimento.",
"Monte o formulário com nome, e-mail, assunto em select e mensagem, todos com label, tipos corretos e autocomplete onde fizer sentido.",
"Adicione um aside de outros canais com address, telefone em link tel: e e-mail em link mailto:.",
"Inclua os horários de funcionamento em lista de descrição com time.",
"Teste o formulário só com teclado e confira se cada campo anuncia seu rótulo ao receber foco."],
"exercise": "Construa a página de contato de uma oficina mecânica fictícia. Inclua formulário com nome, telefone, tipo de serviço em select e descrição do problema, além de endereço em address, telefone clicável e horários. Indique o prazo de retorno e o que fazer em caso de emergência com o carro.",
"solution_code": """<main id="conteudo" tabindex="-1">
  <h1>Contato — Oficina do Carlos</h1>
  <p>Retornamos em até 2 horas em dias úteis. Em emergência, ligue para nós.</p>
  <section aria-labelledby="titulo-orcamento">
    <h2 id="titulo-orcamento">Peça um orçamento</h2>
    <form action="/contato" method="post">
      <label for="nome">Nome</label>
      <input id="nome" name="nome" type="text" autocomplete="name" required>
      <label for="telefone">Telefone ou WhatsApp</label>
      <input id="telefone" name="telefone" type="tel" autocomplete="tel" required>
      <label for="servico">Tipo de serviço</label>
      <select id="servico" name="servico">
        <option>Revisão</option>
        <option>Freios</option>
        <option>Suspensão</option>
        <option>Outro serviço</option>
      </select>
      <label for="problema">Descreva o problema</label>
      <textarea id="problema" name="problema" rows="5" required></textarea>
      <button type="submit">Enviar pedido de orçamento</button>
    </form>
  </section>
  <aside aria-label="Endereço e horários">
    <h2>Onde estamos</h2>
    <address>Rua dos Mecânicos, 45 — Distrito Industrial, Curitiba, PR</address>
    <p>Telefone: <a href="tel:+554133332222">(41) 3333-2222</a></p>
    <dl>
      <dt>Segunda a sexta</dt>
      <dd><time>8h</time> às <time>18h</time></dd>
      <dt>Sábado</dt>
      <dd><time>8h</time> às <time>12h</time></dd>
    </dl>
  </aside>
</main>""",
"solution_explanation": "A página oferece formulário completo e canais alternativos, com prazo de retorno e orientação de emergência logo no topo. Labels, tipos de campo e autocomplete reduzem o esforço de preenchimento, e address com horários em lista de descrição marca a localização semanticamente. O critério de acerto é a pessoa conseguir falar com a oficina por pelo menos três caminhos diferentes sem caçar informações.",
"challenge": "Adicione à página um mapa incorporado com iframe e title descritivo, mantendo o endereço em texto. Depois, simule um erro de envio e mostre como o formulário apresentaria o resumo de erros acessível da aula 53.",
"common_error": "O erro mais comum é oferecer só o formulário, sem telefone nem e-mail, obrigando todo mundo pelo mesmo caminho, e usar placeholder como único rótulo dos campos. O placeholder some ao digitar e não é anunciado de forma confiável, deixando a pessoa sem saber o que cada campo pede. Para diagnosticar, tente preencher o formulário depois de já ter digitado algo: se você não souber mais o que cada campo significa, faltam labels de verdade.",
"quiz": [
{"question": "Por que oferecer vários canais além do formulário?", "answer": "Porque pessoas diferentes preferem caminhos diferentes: ligar, escrever e-mail ou ir pessoalmente.", "explanation": "Limitar o contato a um único canal exclui quem não pode ou não quer usá-lo."},
{"question": "Para que serve o atributo autocomplete nos campos?", "answer": "Para o navegador preencher automaticamente dados como nome, e-mail e telefone, reduzindo esforço e erros.", "explanation": "Além de comodidade, é um requisito de acessibilidade para campos de dados pessoais."},
{"question": "Qual elemento marca o endereço de contato da empresa?", "answer": "O elemento address.", "explanation": "Ele indica informações de contato, e não deve ser usado para endereços quaisquer citados no texto."}],
"summary": "A página de contato combina formulário acessível com labels, tipos corretos e autocomplete, canais alternativos com links tel: e mailto:, endereço em address, horários marcados e prazo de resposta claro. O objetivo é um só: ninguém deve desistir de falar com a empresa por falta de caminho.",
"next_bridge": "Na próxima aula, o projeto é a página de um curso: como apresentar conteúdo programático, carga horária, preço e inscrição de forma clara e convincente."
},
{
"number": 59,
"title": "Projeto: página de curso",
"objective": "Neste projeto, você construirá a página de um curso completo, com apresentação, conteúdo programático expansível, carga horária, preço, depoimentos e formulário de inscrição acessível.",
"explanation": [
"A página de um curso precisa responder às dúvidas de quem está decidindo se matricular: o que vou aprender, em quanto tempo, quanto custa, quem ensina e como me inscrevo. A estrutura segue essa ordem de decisão. No topo, o nome do curso como h1 e uma frase que resume o resultado prometido. Em seguida, os dados rápidos que todo mundo procura: carga horária, formato, nível e preço, bem visíveis e marcados semanticamente, sem obrigar a pessoa a caçar essas informações no meio de parágrafos longos.",
"O conteúdo programático é a parte mais longa da página e pede uma solução elegante: os módulos podem usar details e summary, que expandem e recolhem sem JavaScript e já nascem acessíveis pelo teclado. Cada módulo vira um details com o título no summary e a lista de aulas dentro. Assim, a página não fica gigante, quem quer detalhes abre módulo a módulo e quem usa leitor de tela navega pelos títulos dos módulos como por um sumário. É um caso perfeito de elemento nativo resolvendo um problema real.",
"Preço e condições exigem transparência e marcação cuidadosa. O valor pode ser apresentado em uma section própria, com as formas de pagamento em lista e eventuais garantias em destaque. Se houver planos diferentes, uma tabela acessível compara os benefícios, no padrão da aula 52. Depoimentos de alunos entram como blockquote citado, como no portfólio, e as perguntas frequentes podem usar details novamente ou uma lista de descrição, preparando o terreno para a aula 64.",
"O fechamento é a inscrição: um formulário curto, pedindo só o necessário para o primeiro passo, como nome, e-mail e turma desejada, ou um botão que leva à página de matrícula. Pedir dados demais logo de cara afasta interessados; o formulário completo vem depois do compromisso. Como em todo projeto, skip link, landmarks rotuladas, hierarquia de títulos e alt nas imagens fazem parte do pacote, porque um curso que ensina tecnologia precisa dar o exemplo na própria página."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Curso de HTML do Zero — Escola Conecta</title>
  <meta name="description" content="Aprenda HTML semântico e acessível em 6 semanas, com projetos práticos e certificado.">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo"><a href="/">Escola Conecta</a></p>
    <nav aria-label="Navegação principal">
      <a href="/cursos.html">Cursos</a>
      <a href="/sobre.html">Sobre</a>
      <a href="/contato.html">Contato</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Curso de HTML do Zero</h1>
    <p>Construa páginas semânticas, acessíveis e prontas para o mercado, mesmo sem experiência prévia.</p>
    <ul>
      <li>Carga horária: 30 horas</li>
      <li>Formato: online, com aulas gravadas e encontros ao vivo</li>
      <li>Nível: iniciante</li>
      <li>Certificado de conclusão incluído</li>
    </ul>
    <section aria-labelledby="titulo-programa">
      <h2 id="titulo-programa">Conteúdo programático</h2>
      <details>
        <summary>Módulo 1 — Fundamentos do HTML</summary>
        <ul>
          <li>Estrutura de um documento</li>
          <li>Títulos, parágrafos e listas</li>
          <li>Links e imagens</li>
        </ul>
      </details>
      <details>
        <summary>Módulo 2 — Semântica e acessibilidade</summary>
        <ul>
          <li>Landmarks e hierarquia de títulos</li>
          <li>Formulários acessíveis</li>
          <li>Skip link e navegação por teclado</li>
        </ul>
      </details>
      <details>
        <summary>Módulo 3 — Projeto final</summary>
        <ul>
          <li>Planejamento de um site completo</li>
          <li>Auditoria de acessibilidade</li>
          <li>Publicação do projeto</li>
        </ul>
      </details>
    </section>
    <section aria-labelledby="titulo-investimento">
      <h2 id="titulo-investimento">Investimento</h2>
      <p><strong>R$ 497</strong> à vista ou em até 6 vezes de R$ 89 no cartão.</p>
      <ul>
        <li>Acesso por 12 meses</li>
        <li>Certificado digital</li>
        <li>Garantia de 7 dias</li>
      </ul>
    </section>
    <section aria-labelledby="titulo-inscricao">
      <h2 id="titulo-inscricao">Inscreva-se</h2>
      <form action="/inscricao" method="post">
        <label for="nome">Nome completo</label>
        <input id="nome" name="nome" type="text" autocomplete="name" required>
        <label for="email">E-mail</label>
        <input id="email" name="email" type="email" autocomplete="email" required>
        <label for="turma">Turma</label>
        <select id="turma" name="turma">
          <option>Janeiro de 2027 — manhã</option>
          <option>Janeiro de 2027 — noite</option>
          <option>Fevereiro de 2027 — noite</option>
        </select>
        <button type="submit">Garantir minha vaga</button>
      </form>
    </section>
  </main>
  <footer><p>© 2026 Escola Conecta</p></footer>
</body>
</html>""",
"code_explanation": [
"`<h1>Curso de HTML do Zero</h1>` seguido da promessa — nome e resultado do curso logo no topo da página.",
"`<ul>` de dados rápidos — carga horária, formato, nível e certificado em lista fácil de escanear.",
"`<details>` e `<summary>` por módulo — conteúdo programático expansível sem JavaScript e acessível pelo teclado.",
"`<strong>R$ 497</strong>` — preço em destaque semântico, com condições de pagamento ao lado.",
"`<form>` curto de inscrição — pede só nome, e-mail e turma, reduzindo o atrito do primeiro passo.",
"`<select id=\"turma\">` — escolha de turma com opções claras de mês e turno."],
"example2_title": "Aplicando na página de um curso de confeitaria presencial",
"example2_context": "Uma escola de culinária vende um curso presencial de confeitaria com turmas pequenas. A página destaca datas, local, vagas limitadas e o que está incluído no valor.",
"code2": """<main id="conteudo" tabindex="-1">
  <h1>Confeitaria Básica Presencial</h1>
  <p>Quatro sábados de prática para dominar bolos, recheios e coberturas.</p>
  <ul>
    <li>Quando: sábados de fevereiro de 2027, das <time>9h</time> às <time>13h</time></li>
    <li>Onde: Rua do Forno, 210 — Centro</li>
    <li>Turma: no máximo 12 alunos</li>
    <li>Inclui: ingredientes, apostila e certificado</li>
  </ul>
  <section aria-labelledby="titulo-aulas">
    <h2 id="titulo-aulas">O que você vai aprender</h2>
    <details>
      <summary>Aula 1 — Massas e bolos clássicos</summary>
      <p>Pão de ló, bolo de chocolate e técnicas de mistura.</p>
    </details>
    <details>
      <summary>Aula 2 — Recheios e coberturas</summary>
      <p>Brigadeiro gourmet, chantininho e ganache.</p>
    </details>
  </section>
  <section aria-labelledby="titulo-valor">
    <h2 id="titulo-valor">Valor</h2>
    <p><strong>R$ 690</strong> em até 3 vezes sem juros.</p>
    <p><a href="/matricula.html">Matricular-se no curso de confeitaria</a></p>
  </section>
</main>""",
"example2_explanation": "No curso presencial, os dados rápidos mudam: datas com time, endereço, tamanho da turma e o que está incluído. Os details continuam organizando o programa aula a aula. Repare que, em vez de formulário, há um link descritivo para a matrícula, porque o processo completo acontece em outra página; a escolha depende do fluxo de venda de cada escola.",
"hands_on": [
"Crie o arquivo curso.html com head completo, skip link, header, main e footer para um curso fictício.",
"Escreva o h1, a frase de promessa e a lista de dados rápidos com carga horária, formato e nível.",
"Monte o conteúdo programático com pelo menos três módulos em details e summary, cada um com lista de aulas.",
"Adicione a section de investimento com preço em destaque, parcelamento e garantia.",
"Crie o formulário curto de inscrição com nome, e-mail e escolha de turma.",
"Teste os details pelo teclado: Tab até o summary, Enter para abrir e fechar, conferindo o comportamento nativo."],
"exercise": "Construa a página de um curso de inglês para viagens. Inclua promessa, dados rápidos, programa em módulos expansíveis, preço com condições, um depoimento de aluno citado corretamente e formulário de inscrição curto. A página deve ter hierarquia de títulos correta e landmarks rotuladas.",
"solution_code": """<main id="conteudo" tabindex="-1">
  <h1>Inglês para Viagens</h1>
  <p>Em 8 semanas, você se vira em aeroporto, hotel, restaurante e passeios.</p>
  <ul>
    <li>Carga horária: 24 horas</li>
    <li>Formato: online ao vivo, turmas de até 8 alunos</li>
    <li>Nível: básico</li>
  </ul>
  <section aria-labelledby="titulo-programa">
    <h2 id="titulo-programa">Conteúdo programático</h2>
    <details>
      <summary>Módulo 1 — Chegando ao destino</summary>
      <ul>
        <li>Aeroporto e imigração</li>
        <li>Transporte e direções</li>
      </ul>
    </details>
    <details>
      <summary>Módulo 2 — Hospedagem e comida</summary>
      <ul>
        <li>Check-in e pedidos no hotel</li>
        <li>Cardápios e restaurantes</li>
      </ul>
    </details>
    <details>
      <summary>Módulo 3 — Passeios e emergências</summary>
      <ul>
        <li>Comprando ingressos</li>
        <li>Pedindo ajuda e farmácia</li>
      </ul>
    </details>
  </section>
  <section aria-labelledby="titulo-preco">
    <h2 id="titulo-preco">Investimento</h2>
    <p><strong>R$ 397</strong> ou 4 vezes de R$ 105.</p>
  </section>
  <section aria-labelledby="titulo-depoimento">
    <h2 id="titulo-depoimento">Quem já fez</h2>
    <blockquote>
      <p>Viajei sozinha e resolvi tudo em inglês, do hotel ao passeio.</p>
      <footer>— <cite>Fernanda Lopes, aluna da turma de 2026</cite></footer>
    </blockquote>
  </section>
  <section aria-labelledby="titulo-inscricao">
    <h2 id="titulo-inscricao">Inscreva-se</h2>
    <form action="/inscricao" method="post">
      <label for="nome">Nome completo</label>
      <input id="nome" name="nome" type="text" autocomplete="name" required>
      <label for="email">E-mail</label>
      <input id="email" name="email" type="email" autocomplete="email" required>
      <button type="submit">Quero me inscrever</button>
    </form>
  </section>
</main>""",
"solution_explanation": "A página responde às perguntas de decisão na ordem certa: promessa, dados rápidos, programa expansível, preço, depoimento e inscrição curta. O critério de acerto é a pessoa encontrar carga horária, conteúdo e preço sem rolar a página inteira, e conseguir abrir cada módulo pelo teclado. Se o programa estiver todo aberto em texto corrido, perde-se a vantagem dos details.",
"challenge": "Adicione uma tabela comparativa de planos do curso, como básico e completo, usando a marcação acessível da aula 52, e uma section de perguntas frequentes com details.",
"common_error": "O erro mais comum é esconder preço e carga horária no fim de textos longos, obrigando o interessado a caçar o básico, e pedir um formulário enorme já na primeira etapa. Outro deslize é montar os módulos expansíveis com divs e JavaScript quando details resolve nativamente. Para diagnosticar, mostre a página por cinco segundos a alguém e pergunte o que o curso ensina, quanto dura e quanto custa; se a pessoa não souber responder, a estrutura falhou.",
"quiz": [
{"question": "Por que usar details e summary no conteúdo programático?", "answer": "Porque eles expandem e recolhem cada módulo sem JavaScript e já são acessíveis pelo teclado.", "explanation": "A página fica curta, e quem quer detalhes abre módulo a módulo."},
{"question": "Quais informações devem aparecer logo no topo da página do curso?", "answer": "Nome, promessa de resultado e dados rápidos como carga horária, formato, nível e preço acessível.", "explanation": "São as respostas que a pessoa procura para decidir se continua lendo."},
{"question": "Por que o formulário de inscrição deve ser curto?", "answer": "Porque pedir dados demais no primeiro passo afasta interessados; o cadastro completo vem depois.", "explanation": "Nome, e-mail e turma bastam para iniciar a matrícula."}],
"summary": "A página de curso organiza a decisão do aluno: promessa e dados rápidos no topo, programa em módulos expansíveis com details, preço transparente, depoimentos citados e inscrição curta. Com landmarks, títulos e acessibilidade em dia, ela vende sem esconder nada e ainda dá o exemplo.",
"next_bridge": "Na próxima aula, o projeto é uma landing page: página de campanha focada em uma única conversão, onde cada elemento precisa justificar sua presença."
},
{
"number": 60,
"title": "Projeto: landing page",
"objective": "Neste projeto, você construirá uma landing page completa e focada em conversão, com proposta de valor, benefícios, prova social, chamada para ação e formulário curto, mantendo semântica e acessibilidade.",
"explanation": [
"A landing page é a página de uma campanha: a pessoa chega por um anúncio ou link e a página tem um único objetivo, como captar um cadastro, vender um produto ou agendar uma demonstração. Diferente de um site comum, ela reduz distrações: menu enxuto ou inexistente, nenhuma saída desnecessária e uma chamada para ação repetida nos pontos certos. Mas atenção: reduzir distração não significa abandonar acessibilidade nem semântica. Uma landing page que exclui quem usa teclado está jogando fora parte do público que o anúncio pagou para alcançar.",
"A estrutura clássica começa com a proposta de valor: um h1 que diz o benefício principal em uma frase, um parágrafo de apoio e a chamada para ação logo visível, sem rolar. Depois vêm os benefícios, geralmente em lista ou em articles curtos, cada um com título e descrição do ganho concreto, não da característica técnica. Em seguida, a prova social: depoimentos citados, números de clientes e logos, marcados com blockquote e listas. Por fim, o formulário ou botão final, com o mínimo de campos possível e uma frase que reduza o medo, como sem compromisso ou cancele quando quiser.",
"Os detalhes de marcação importam porque a landing page vive de ser compartilhada e medida. O title e a meta description precisam ser específicos da campanha, e as tags Open Graph garantem que o link compartilhado mostre título e imagem corretos. O formulário usa labels de verdade, tipos certos de campo e autocomplete, e os botões dizem a ação com clareza: Quero testar grátis comunica muito mais do que Enviar. Links de política de privacidade e termos ficam no rodapé, discretos mas presentes, porque confiança também converte.",
"Um erro de conceito comum é tratar a landing page como um pôster, com todo o texto dentro de imagens. Texto em imagem não é lido por buscadores nem por leitores de tela, não se adapta ao celular e não pode ser selecionado nem traduzido. Todo o conteúdo essencial deve ser texto HTML de verdade, com imagens ilustrando, não substituindo. Estruturada assim, a landing page carrega rápido, aparece bem em qualquer tela e cumpre seu papel: transformar visita em ação sem excluir ninguém."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>AgendaFácil — Agendamento online para salões de beleza</title>
  <meta name="description" content="Receba agendamentos online 24 horas, reduza faltas com lembretes automáticos e teste grátis por 14 dias.">
  <meta property="og:title" content="AgendaFácil — Agendamento online para salões">
  <meta property="og:type" content="website">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo">AgendaFácil</p>
  </header>
  <main id="conteudo" tabindex="-1">
    <section aria-labelledby="titulo-proposta">
      <h1 id="titulo-proposta">Sua agenda cheia, sem telefonemas</h1>
      <p>Clientes agendam online a qualquer hora, e você recebe lembretes automáticos que reduzem as faltas.</p>
      <p><a href="#teste">Testar grátis por 14 dias</a></p>
      <img src="agenda.jpg" alt="Tela do AgendaFácil mostrando horários do dia preenchidos">
    </section>
    <section aria-labelledby="titulo-beneficios">
      <h2 id="titulo-beneficios">Por que salões usam o AgendaFácil</h2>
      <article>
        <h3>Agendamento 24 horas</h3>
        <p>Sua cliente marca horário à meia-noite, sem depender do telefone do salão.</p>
      </article>
      <article>
        <h3>Menos faltas</h3>
        <p>Lembretes automáticos por mensagem reduzem esquecimentos e horários vagos.</p>
      </article>
      <article>
        <h3>Controle financeiro simples</h3>
        <p>Veja quanto entrou no dia, na semana e no mês, sem planilhas.</p>
      </article>
    </section>
    <section aria-labelledby="titulo-depoimentos">
      <h2 id="titulo-depoimentos">Quem já usa</h2>
      <blockquote>
        <p>As faltas caíram pela metade no primeiro mês de uso.</p>
        <footer>— <cite>Juliana Prado, Salão Bela Forma</cite></footer>
      </blockquote>
      <p>Mais de 2.000 salões atendem com o AgendaFácil.</p>
    </section>
    <section id="teste" aria-labelledby="titulo-teste">
      <h2 id="titulo-teste">Comece o teste gratuito</h2>
      <form action="/teste" method="post">
        <label for="nome">Seu nome</label>
        <input id="nome" name="nome" type="text" autocomplete="name" required>
        <label for="email">E-mail de trabalho</label>
        <input id="email" name="email" type="email" autocomplete="email" required>
        <button type="submit">Criar minha conta grátis</button>
      </form>
      <p>Sem cartão de crédito. Cancele quando quiser.</p>
    </section>
  </main>
  <footer>
    <p>© 2026 AgendaFácil ·
    <a href="/privacidade.html">Política de privacidade</a> ·
    <a href="/termos.html">Termos de uso</a></p>
  </footer>
</body>
</html>""",
"code_explanation": [
"`<h1>Sua agenda cheia, sem telefonemas</h1>` — proposta de valor em benefício, não em característica técnica.",
"`<a href=\"#teste\">Testar grátis por 14 dias</a>` — chamada para ação visível logo no topo, levando ao formulário.",
"`<article>` por benefício — cada ganho é um bloco independente com título próprio.",
"`<blockquote>` com `<cite>` — prova social citada com nome e negócio de quem depôs.",
"`<form>` com dois campos — o mínimo para começar o teste, reduzindo o atrito da conversão.",
"`<footer>` com privacidade e termos — links de confiança presentes sem distrair do objetivo."],
"example2_title": "Aplicando na landing page de um e-book gratuito",
"example2_context": "Uma consultora financeira oferece um e-book gratuito sobre orçamento doméstico em troca do e-mail. A página promete o conteúdo, mostra o que há dentro e pede só o essencial.",
"code2": """<main id="conteudo" tabindex="-1">
  <section aria-labelledby="titulo-ebook">
    <h1>Orçamento doméstico sem planilha complicada</h1>
    <p>Baixe o e-book gratuito e organize as contas da casa em uma tarde.</p>
    <img src="capa-ebook.jpg" alt="Capa do e-book Orçamento doméstico sem planilha complicada">
    <h2>O que você vai encontrar</h2>
    <ul>
      <li>Como mapear gastos fixos e variáveis</li>
      <li>O método dos três envelopes, adaptado ao Pix</li>
      <li>Modelo pronto de controle mensal</li>
    </ul>
  </section>
  <section id="baixar" aria-labelledby="titulo-baixar">
    <h2 id="titulo-baixar">Receba o e-book</h2>
    <form action="/ebook" method="post">
      <label for="email">Seu melhor e-mail</label>
      <input id="email" name="email" type="email" autocomplete="email" required>
      <button type="submit">Enviar o e-book para meu e-mail</button>
    </form>
    <p>Sem spam. Você pode cancelar o recebimento quando quiser.</p>
  </section>
</main>""",
"example2_explanation": "Aqui a conversão é a troca do e-book pelo e-mail, então o formulário tem um único campo e o botão diz exatamente o que acontece ao clicar. A lista do conteúdo reduz a incerteza sobre o material, e a frase sem spam ataca a objeção principal. É a mesma estrutura da landing page de produto, enxugada para um objetivo ainda mais simples.",
"hands_on": [
"Crie o arquivo landing.html para um produto ou serviço fictício, com head completo incluindo Open Graph.",
"Escreva a proposta de valor como h1 em linguagem de benefício e um parágrafo de apoio de duas frases.",
"Adicione a chamada para ação no topo, como link âncora para a section do formulário.",
"Monte a section de benefícios com três articles, cada um com título e ganho concreto.",
"Inclua prova social com um depoimento citado e um número de clientes ou resultados.",
"Feche com o formulário curto, frase que reduza objeções e rodapé com privacidade e termos; teste tudo pelo teclado."],
"exercise": "Construa a landing page de um aplicativo fictício de lista de compras para famílias. Inclua proposta de valor, três benefícios, um depoimento, formulário de teste gratuito com no máximo três campos e rodapé com links legais. Todo o texto essencial deve ser HTML, nunca texto dentro de imagem.",
"solution_code": """<main id="conteudo" tabindex="-1">
  <section aria-labelledby="titulo-proposta">
    <h1 id="titulo-proposta">A lista de compras da família, sempre atualizada</h1>
    <p>Todos adicionam itens do celular e ninguém volta do mercado sem o que faltava.</p>
    <p><a href="#teste">Testar grátis por 30 dias</a></p>
    <img src="app-lista.jpg" alt="Celular mostrando lista de compras compartilhada da família">
  </section>
  <section aria-labelledby="titulo-beneficios">
    <h2 id="titulo-beneficios">Benefícios</h2>
    <article>
      <h3>Lista compartilhada em tempo real</h3>
      <p>Item adicionado em casa aparece na hora no celular de quem está no mercado.</p>
    </article>
    <article>
      <h3>Lembrete do que está acabando</h3>
      <p>O aplicativo avisa quando itens frequentes somem da lista por muito tempo.</p>
    </article>
    <article>
      <h3>Histórico de preços</h3>
      <p>Compare quanto você pagou no mesmo produto em mercados diferentes.</p>
    </article>
  </section>
  <section aria-labelledby="titulo-depoimento">
    <h2 id="titulo-depoimento">Quem já usa</h2>
    <blockquote>
      <p>Acabaram as ligações do mercado perguntando o que faltava.</p>
      <footer>— <cite>Família Ribeiro, usuária desde 2025</cite></footer>
    </blockquote>
  </section>
  <section id="teste" aria-labelledby="titulo-teste">
    <h2 id="titulo-teste">Comece agora</h2>
    <form action="/teste" method="post">
      <label for="nome">Seu nome</label>
      <input id="nome" name="nome" type="text" autocomplete="name" required>
      <label for="email">E-mail</label>
      <input id="email" name="email" type="email" autocomplete="email" required>
      <button type="submit">Criar conta gratuita</button>
    </form>
    <p>Sem cartão de crédito para testar.</p>
  </section>
</main>""",
"solution_explanation": "A página tem um único objetivo e todos os blocos apontam para ele: proposta de valor em benefício, benefícios concretos, prova social e formulário mínimo com objeção respondida. O critério de acerto é um visitante entender em cinco segundos o que o produto faz e qual é o próximo passo, e conseguir concluir o cadastro só pelo teclado.",
"challenge": "Adicione uma section de perguntas frequentes com details respondendo às três objeções mais prováveis do seu produto, e uma segunda chamada para ação após os benefícios, sem duplicar ids.",
"common_error": "O erro mais comum é encher a landing page de saídas: menu completo, links para o blog, redes sociais em destaque e três objetivos disputando atenção. Outro deslize grave é colocar o texto principal dentro de imagens e usar botão genérico como Enviar. Para diagnosticar, pergunte qual é a única ação que a página quer provocar; se houver mais de uma resposta, ou se o texto essencial sumir ao desligar as imagens, a página precisa ser enxugada.",
"quiz": [
{"question": "Qual é a principal diferença entre uma landing page e uma página comum do site?", "answer": "Ela tem um único objetivo de conversão e reduz distrações e saídas desnecessárias.", "explanation": "Tudo na página, do título ao formulário, aponta para uma única ação."},
{"question": "Por que o texto essencial não deve ficar dentro de imagens?", "answer": "Porque texto em imagem não é lido por buscadores nem leitores de tela e não se adapta às telas.", "explanation": "Imagens ilustram; o conteúdo precisa ser texto HTML de verdade."},
{"question": "Como deve ser o texto do botão de conversão?", "answer": "Deve dizer a ação e o benefício, como Criar minha conta grátis, e não um genérico Enviar.", "explanation": "Botões claros reduzem incerteza e aumentam a confiança para clicar."}],
"summary": "A landing page concentra proposta de valor, benefícios, prova social e formulário curto em torno de uma única conversão, com chamadas para ação claras e metadados de compartilhamento. Semântica e acessibilidade continuam obrigatórias: converter bem e excluir ninguém são objetivos compatíveis.",
"next_bridge": "Na próxima aula, o projeto é a página inicial de um blog: como listar artigos recentes, destacar o principal e organizar categorias sem virar uma bagunça."
},
{
"number": 61,
"title": "Projeto: página inicial de blog",
"objective": "Neste projeto, você construirá a página inicial de um blog, com artigo em destaque, lista de artigos recentes, categorias, busca e paginação, usando semântica adequada para listagens.",
"explanation": [
"A página inicial de um blog é uma vitrine de conteúdos: ela precisa mostrar o que há de novo, ajudar a encontrar temas de interesse e convidar à leitura, sem despejar textos inteiros. Cada artigo aparece como um resumo, com título, imagem, data, categoria e um trecho curto, e o título funciona como link para a matéria completa. Estruturalmente, cada resumo é um article, porque representa um conteúdo independente, mesmo aparecendo resumido na listagem.",
"O artigo mais recente ou mais importante costuma ganhar destaque, com imagem maior e resumo mais longo, logo abaixo do cabeçalho. Depois vem a grade ou lista de artigos recentes, em ordem cronológica inversa, cada um com time marcando a data de publicação. Ao lado ou abaixo, um aside pode reunir categorias, artigos mais lidos e um formulário de assinatura de newsletter. A navegação principal traz as editorias ou categorias do blog, e a busca, quando existe, usa o elemento search ou um formulário com role de busca, como você verá na aula 79.",
"Detalhes de marcação fazem diferença na leitura por tecnologias assistivas. O título de cada resumo é um h2 ou h3 ligado ao artigo, e o link cobre o título, não um leia mais genérico repetido dez vezes. Se houver link de continuar lendo, ele deve indicar de qual artigo se trata, por exemplo com texto visível específico ou aria-label complementar. As imagens dos resumos têm alt descritivo ou, quando são puramente decorativas ao lado do título, alt vazio para não duplicar informação.",
"A paginação fecha a listagem com um nav rotulado como Paginação, indicando a página atual com aria-current. Também é comum oferecer carregamento de mais artigos, mas a paginação clássica continua sendo a forma mais previsível e acessível de navegar por arquivos grandes. Com essa estrutura, a home do blog funciona como um sumário vivo: quem chega entende os temas, escolhe uma leitura em segundos e encontra o caminho de volta para explorar mais."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Blog Cozinha Simples — Receitas para o dia a dia</title>
  <meta name="description" content="Receitas práticas, econômicas e testadas para a comida de todo dia.">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo"><a href="/">Cozinha Simples</a></p>
    <nav aria-label="Categorias do blog">
      <a href="/categoria/jantar.html">Jantar</a>
      <a href="/categoria/doces.html">Doces</a>
      <a href="/categoria/economicas.html">Econômicas</a>
      <a href="/sobre.html">Sobre</a>
    </nav>
    <form role="search" action="/busca" method="get">
      <label for="busca">Buscar receita</label>
      <input id="busca" name="q" type="search">
      <button type="submit">Buscar</button>
    </form>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Receitas recentes</h1>
    <article>
      <h2><a href="/frango-de-panela.html">Frango de panela com molho de tomate</a></h2>
      <p><time datetime="2026-12-14">14 de dezembro de 2026</time> · Categoria: Jantar</p>
      <img src="frango.jpg" alt="Panela com frango ao molho de tomate e cheiro-verde">
      <p>Um clássico de domingo que fica pronto em 40 minutos e suja uma panela só.</p>
    </article>
    <article>
      <h2><a href="/bolo-de-banana.html">Bolo de banana sem açúcar refinado</a></h2>
      <p><time datetime="2026-12-11">11 de dezembro de 2026</time> · Categoria: Doces</p>
      <img src="bolo-banana.jpg" alt="Fatias de bolo de banana sobre prato de cerâmica">
      <p>Aproveite as bananas maduras da fruteira neste bolo fofinho para o café da tarde.</p>
    </article>
    <article>
      <h2><a href="/sopa-de-legumes.html">Sopa de legumes econômica</a></h2>
      <p><time datetime="2026-12-08">8 de dezembro de 2026</time> · Categoria: Econômicas</p>
      <img src="sopa.jpg" alt="Tigela de sopa de legumes com colher de madeira ao lado">
      <p>Com o que sobrou na geladeira, você faz uma sopa completa para a semana.</p>
    </article>
    <nav aria-label="Paginação">
      <ul>
        <li aria-current="page">1</li>
        <li><a href="/pagina-2.html">2</a></li>
        <li><a href="/pagina-3.html">3</a></li>
        <li><a href="/pagina-2.html">Próxima página</a></li>
      </ul>
    </nav>
  </main>
  <aside aria-label="Mais lidas e newsletter">
    <h2>Mais lidas</h2>
    <ol>
      <li><a href="/arroz-soltinho.html">Arroz soltinho sem erro</a></li>
      <li><a href="/feijao-temperado.html">Feijão temperado da vovó</a></li>
    </ol>
    <h2>Receba as receitas</h2>
    <form action="/newsletter" method="post">
      <label for="email-news">Seu e-mail</label>
      <input id="email-news" name="email" type="email" autocomplete="email" required>
      <button type="submit">Assinar a newsletter</button>
    </form>
  </aside>
  <footer><p>© 2026 Blog Cozinha Simples</p></footer>
</body>
</html>""",
"code_explanation": [
"`<nav aria-label=\"Categorias do blog\">` — navegação principal organizada pelos temas do blog.",
"`<form role=\"search\">` — busca identificada como região de pesquisa para tecnologias assistivas.",
"`<article>` por resumo — cada receita listada é um conteúdo independente, com título ligado à matéria.",
"`<time datetime=\"2026-12-14\">` — data de publicação legível por máquina e por pessoas.",
"`<nav aria-label=\"Paginação\">` com `aria-current=\"page\"` — navegação entre páginas indicando onde a pessoa está.",
"`<aside aria-label=\"Mais lidas e newsletter\">` — conteúdo complementar rotulado, fora da lista principal."],
"example2_title": "Aplicando na home de um blog de tecnologia para iniciantes",
"example2_context": "Um blog que ensina tecnologia para iniciantes destaca um tutorial principal e lista os demais por nível de dificuldade, ajudando o leitor a escolher por onde começar.",
"code2": """<main id="conteudo" tabindex="-1">
  <h1>Aprenda tecnologia sem medo</h1>
  <article>
    <h2><a href="/primeiro-site.html">Seu primeiro site em uma tarde</a></h2>
    <p><time datetime="2026-12-15">15 de dezembro de 2026</time> · Nível: iniciante</p>
    <img src="primeiro-site.jpg" alt="Pessoa digitando código em um notebook">
    <p>Passo a passo completo para publicar sua primeira página, sem instalar nada.</p>
  </article>
  <section aria-labelledby="titulo-recentes">
    <h2 id="titulo-recentes">Tutoriais recentes</h2>
    <article>
      <h3><a href="/senhas.html">Como criar senhas fortes e lembrar delas</a></h3>
      <p><time datetime="2026-12-10">10 de dezembro de 2026</time> · Nível: iniciante</p>
      <p>Um método simples para proteger suas contas sem decorar códigos malucos.</p>
    </article>
    <article>
      <h3><a href="/backup.html">Backup do celular em 10 minutos</a></h3>
      <p><time datetime="2026-12-05">5 de dezembro de 2026</time> · Nível: intermediário</p>
      <p>Proteja fotos e contatos antes que o aparelho dê problema.</p>
    </article>
  </section>
</main>""",
"example2_explanation": "O tutorial em destaque usa h2 e os demais, dentro da section de recentes, usam h3, mantendo a hierarquia coerente com a importância visual. Cada resumo informa data e nível, dados que ajudam a decisão de leitura. A estrutura de article por resumo se repete, mostrando que o padrão serve para qualquer tema de blog.",
"hands_on": [
"Crie o arquivo blog.html com head, skip link, header com navegação de categorias e busca, main, aside e footer.",
"Escreva o h1 da página e um artigo em destaque com título ligado, data com time, imagem com alt e resumo.",
"Adicione pelo menos três artigos recentes no mesmo padrão, em ordem da data mais nova para a mais antiga.",
"Crie o aside com lista ordenada de mais lidas e formulário de newsletter com label.",
"Monte a paginação em nav rotulado, com aria-current na página atual e link de próxima página.",
"Confira a lista de links da página e garanta que nenhum seja um leia mais genérico."],
"exercise": "Construa a página inicial de um blog de jardinagem doméstica. Inclua navegação por categorias, busca, artigo em destaque, três artigos recentes com data e categoria, aside com mais lidas e newsletter, e paginação acessível. Os títulos dos resumos devem ser os links para os artigos.",
"solution_code": """<main id="conteudo" tabindex="-1">
  <h1>Jardim em Casa</h1>
  <article>
    <h2><a href="/horta-varanda.html">Horta na varanda: por onde começar</a></h2>
    <p><time datetime="2026-12-13">13 de dezembro de 2026</time> · Categoria: Hortas</p>
    <img src="horta.jpg" alt="Vasos com temperos verdes em uma varanda ensolarada">
    <p>Temperos frescos em pouco espaço, mesmo para quem nunca plantou nada.</p>
  </article>
  <article>
    <h2><a href="/rega.html">Rega sem exagero: sinais da planta</a></h2>
    <p><time datetime="2026-12-09">9 de dezembro de 2026</time> · Categoria: Cuidados</p>
    <img src="rega.jpg" alt="Regador molhando a terra de um vaso de manjericão">
    <p>Aprenda a ler a terra e as folhas antes de pegar o regador.</p>
  </article>
  <article>
    <h2><a href="/pragas.html">Pragas comuns e soluções caseiras</a></h2>
    <p><time datetime="2026-12-04">4 de dezembro de 2026</time> · Categoria: Cuidados</p>
    <img src="pragas.jpg" alt="Folha verde com pequenos pulgões na parte inferior">
    <p>Pulgões e cochonilhas têm controle simples, sem veneno forte.</p>
  </article>
  <nav aria-label="Paginação">
    <ul>
      <li aria-current="page">1</li>
      <li><a href="/pagina-2.html">2</a></li>
      <li><a href="/pagina-2.html">Próxima página</a></li>
    </ul>
  </nav>
</main>""",
"solution_explanation": "Cada resumo é um article com título ligado ao texto completo, data marcada com time, categoria e imagem descrita. A paginação é um nav rotulado com a página atual indicada. O critério de acerto é a home funcionar como sumário: navegando só pelos títulos e links, a pessoa entende os temas e escolhe o que ler.",
"challenge": "Adicione ao blog uma section de categorias com a quantidade de artigos em cada uma, usando lista, e um artigo fixado no topo identificado como Destaque da redação, sem quebrar a ordem cronológica dos demais.",
"common_error": "O erro mais comum é repetir links leia mais idênticos em todos os resumos e usar divs no lugar de article, perdendo a estrutura da listagem. Outro deslize é esquecer a data ou escrevê-la sem o elemento time. Para diagnosticar, peça ao leitor de tela a lista de links: se aparecerem dez leia mais seguidos, troque-os pelos títulos dos artigos como links.",
"quiz": [
{"question": "Por que cada resumo de artigo fica em um article?", "answer": "Porque cada resumo representa um conteúdo independente e completo em sua própria página.", "explanation": "O article comunica essa independência mesmo na listagem resumida."},
{"question": "Como deve ser o link para o artigo completo?", "answer": "O próprio título do artigo deve ser o link, com texto descritivo.", "explanation": "Links genéricos repetidos, como leia mais, não dizem para onde levam fora de contexto."},
{"question": "Como a paginação deve ser marcada?", "answer": "Como um nav rotulado Paginação, com aria-current indicando a página atual.", "explanation": "Assim, quem usa leitor de tela sabe onde está e para onde pode ir."}],
"summary": "A home de blog organiza destaque, artigos recentes em articles com título ligado, data e categoria, aside de mais lidas e newsletter, busca e paginação acessível. É um sumário vivo que ajuda o leitor a escolher a próxima leitura em segundos.",
"next_bridge": "Na próxima aula, o projeto é a página de produto de uma loja: preço, variações, avaliações e botão de compra com marcação que vende e informa."
},
{
"number": 62,
"title": "Projeto: página de produto",
"objective": "Neste projeto, você construirá uma página de produto completa, com galeria de imagens, preço, variações selecionáveis, avaliações, informações de entrega e botão de compra acessível.",
"explanation": [
"A página de produto é onde a loja ganha ou perde a venda. Quem chega quer ver o produto, entender o preço, escolher variações como tamanho e cor, saber o prazo de entrega e confiar na loja, tudo sem esforço. A estrutura coloca o nome do produto como h1, a galeria em figure com imagens descritas e, ao lado ou abaixo, o bloco de compra: preço em destaque, opções de variação, quantidade e botão de adicionar ao carrinho. Descrição detalhada, especificações e avaliações vêm em sections próprias, para quem quer se aprofundar antes de decidir.",
"As variações são um ponto crítico de acessibilidade. Tamanho e cor devem ser escolhas reais de formulário, com fieldset e legend nomeando o grupo e radio buttons para cada opção, de modo que o teclado e o leitor de tela consigam selecionar e anunciar a escolha. Botões visuais feitos com divs clicáveis excluem quem não usa mouse. O mesmo vale para a quantidade, que pede um input numérico rotulado, e para o botão de compra, que deve ser um button ou submit de verdade, com texto claro como Adicionar ao carrinho.",
"Preço e condições precisam de transparência e marcação que ajude máquinas. O valor principal pode usar data ou apenas texto bem destacado, acompanhado de parcelamento e desconto no Pix em lista. Avaliações de clientes funcionam como articles ou blockquotes com autor e nota; a nota em estrelas deve ter texto equivalente, como avaliação 4 de 5, porque estrelas desenhadas com caracteres ou imagens não são anunciadas de forma confiável. Informações de entrega e troca ficam em section própria, sem letra miúda escondida.",
"Por fim, produtos relacionados e perguntas frequentes fecham a página, em aside ou section rotulada, mantendo o foco no produto principal. Metadados Open Graph com foto e preço fazem o link ficar atraente quando compartilhado. E a galeria merece cuidado: cada imagem com alt que descreva ângulo e detalhe, e miniaturas como botões rotulados, não como imagens clicáveis sem nome. Uma página de produto bem marcada vende para todo mundo, inclusive para quem compra só com o teclado."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Tênis Corrida Leve — Loja Passo Certo</title>
  <meta name="description" content="Tênis de corrida leve e respirável, do 34 ao 44, com troca grátis em 30 dias.">
  <meta property="og:title" content="Tênis Corrida Leve">
  <meta property="og:type" content="product">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo"><a href="/">Loja Passo Certo</a></p>
    <nav aria-label="Navegação principal">
      <a href="/calcados.html">Calçados</a>
      <a href="/roupas.html">Roupas</a>
      <a href="/carrinho.html">Carrinho</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <article>
      <h1>Tênis Corrida Leve</h1>
      <figure>
        <img src="tenis-azul.jpg" alt="Tênis de corrida azul visto de lado, com solado branco">
        <figcaption>Tênis Corrida Leve na cor azul-marinho</figcaption>
      </figure>
      <p><strong>R$ 349,90</strong> no Pix ou 3 vezes de R$ 116,63 no cartão.</p>
      <form action="/carrinho" method="post">
        <fieldset>
          <legend>Cor</legend>
          <label><input type="radio" name="cor" value="azul" checked> Azul-marinho</label>
          <label><input type="radio" name="cor" value="preto"> Preto</label>
          <label><input type="radio" name="cor" value="cinza"> Cinza</label>
        </fieldset>
        <fieldset>
          <legend>Tamanho</legend>
          <label><input type="radio" name="tamanho" value="38"> 38</label>
          <label><input type="radio" name="tamanho" value="39"> 39</label>
          <label><input type="radio" name="tamanho" value="40"> 40</label>
          <label><input type="radio" name="tamanho" value="41"> 41</label>
        </fieldset>
        <label for="quantidade">Quantidade</label>
        <input id="quantidade" name="quantidade" type="number" value="1" min="1" max="5">
        <button type="submit">Adicionar ao carrinho</button>
      </form>
      <section aria-labelledby="titulo-descricao">
        <h2 id="titulo-descricao">Descrição</h2>
        <p>Cabedal em tecido respirável e solado de espuma leve, ideal para treinos diários de até 10 km.</p>
        <ul>
          <li>Peso: 240 gramas no tamanho 40</li>
          <li>Drop: 8 milímetros</li>
          <li>Indicado para pisada neutra</li>
        </ul>
      </section>
      <section aria-labelledby="titulo-entrega">
        <h2 id="titulo-entrega">Entrega e troca</h2>
        <p>Envio em 24 horas úteis. Troca grátis em até 30 dias, sem uso.</p>
      </section>
      <section aria-labelledby="titulo-avaliacoes">
        <h2 id="titulo-avaliacoes">Avaliações</h2>
        <article>
          <h3>Confortável desde o primeiro treino</h3>
          <p>Avaliação: <meter value="5" min="0" max="5">5 de 5</meter></p>
          <p>Usei em três corridas e não tive bolhas. — <cite>Marcos T.</cite></p>
        </article>
        <article>
          <h3>Bom custo-benefício</h3>
          <p>Avaliação: <meter value="4" min="0" max="5">4 de 5</meter></p>
          <p>Leve e bonito; só achei a forma um pouco estreita. — <cite>Paula R.</cite></p>
        </article>
      </section>
    </article>
  </main>
  <aside aria-label="Produtos relacionados">
    <h2>Você também pode gostar</h2>
    <ul>
      <li><a href="/meia-corrida.html">Meia de corrida cano curto</a></li>
      <li><a href="/garrafa.html">Garrafa térmica esportiva</a></li>
    </ul>
  </aside>
  <footer><p>© 2026 Loja Passo Certo</p></footer>
</body>
</html>""",
"code_explanation": [
"`<h1>Tênis Corrida Leve</h1>` dentro de article — o produto é o conteúdo principal e independente da página.",
"`<figure>` com alt descritivo — a foto principal descreve cor, ângulo e detalhe do produto.",
"`<fieldset>` e `<legend>Cor</legend>` — agrupam as variações para o leitor de tela anunciar a pergunta com cada opção.",
"`<input type=\"radio\" name=\"tamanho\">` — tamanhos como escolhas reais de formulário, operáveis pelo teclado.",
"`<input type=\"number\" min=\"1\" max=\"5\">` — quantidade rotulada e com limites declarados.",
"`<meter value=\"5\" max=\"5\">5 de 5</meter>` — nota da avaliação com texto equivalente, não só estrelas visuais."],
"example2_title": "Aplicando na página de uma cafeteira elétrica",
"example2_context": "Uma loja de eletrodomésticos vende uma cafeteira com duas voltagens e garantia estendida opcional. A página usa select para a voltagem e checkbox para o serviço extra.",
"code2": """<main id="conteudo" tabindex="-1">
  <article>
    <h1>Cafeteira Elétrica Aroma 15 Xícaras</h1>
    <figure>
      <img src="cafeteira.jpg" alt="Cafeteira elétrica preta com jarra de vidro cheia de café">
      <figcaption>Cafeteira Aroma com jarra de vidro de 1,5 litro</figcaption>
    </figure>
    <p><strong>R$ 289,90</strong> ou 4 vezes de R$ 72,47 sem juros.</p>
    <form action="/carrinho" method="post">
      <label for="voltagem">Voltagem</label>
      <select id="voltagem" name="voltagem" required>
        <option value="">Selecione a voltagem</option>
        <option value="110">110 V</option>
        <option value="220">220 V</option>
      </select>
      <label>
        <input type="checkbox" name="garantia" value="estendida">
        Adicionar garantia estendida de 2 anos por R$ 49,90
      </label>
      <button type="submit">Comprar agora</button>
    </form>
    <section aria-labelledby="titulo-especificacoes">
      <h2 id="titulo-especificacoes">Especificações</h2>
      <dl>
        <dt>Capacidade</dt>
        <dd>1,5 litro, cerca de 15 xícaras</dd>
        <dt>Potência</dt>
        <dd>800 watts</dd>
        <dt>Filtro</dt>
        <dd>Permanente, lavável</dd>
      </dl>
    </section>
  </article>
</main>""",
"example2_explanation": "A voltagem usa select obrigatório com opção inicial de instrução, evitando que a pessoa compre a versão errada por descuido. A garantia estendida é um checkbox com o preço no próprio rótulo, decisão transparente. As especificações usam lista de descrição, combinando termo e valor de forma semântica e fácil de escanear.",
"hands_on": [
"Crie o arquivo produto.html com head, skip link, header, main com article do produto, aside de relacionados e footer.",
"Escreva o h1 com o nome do produto, a figure principal com alt descritivo e o preço em destaque com parcelamento.",
"Monte o formulário de compra com variações em fieldset e radio, quantidade numérica rotulada e botão de adicionar ao carrinho.",
"Adicione sections de descrição com lista de características e de entrega e troca.",
"Crie duas avaliações em article, com nota usando meter e texto equivalente.",
"Teste a compra inteira só com teclado: escolher cor, tamanho, quantidade e acionar o botão."],
"exercise": "Construa a página de produto de uma mochila para notebook. Inclua galeria com pelo menos duas imagens descritas, preço com condições, escolha de cor com radio, quantidade, botão de compra, descrição, especificações em lista de descrição e duas avaliações com nota em texto.",
"solution_code": """<main id="conteudo" tabindex="-1">
  <article>
    <h1>Mochila Urbana para Notebook 15 polegadas</h1>
    <figure>
      <img src="mochila-frente.jpg" alt="Mochila cinza vista de frente, com bolso externo e alças acolchoadas">
      <figcaption>Mochila Urbana na cor cinza</figcaption>
    </figure>
    <figure>
      <img src="mochila-interna.jpg" alt="Interior da mochila com compartimento acolchoado para notebook">
      <figcaption>Compartimento interno acolchoado</figcaption>
    </figure>
    <p><strong>R$ 229,90</strong> no Pix ou 3 vezes de R$ 76,63.</p>
    <form action="/carrinho" method="post">
      <fieldset>
        <legend>Cor</legend>
        <label><input type="radio" name="cor" value="cinza" checked> Cinza</label>
        <label><input type="radio" name="cor" value="preta"> Preta</label>
        <label><input type="radio" name="cor" value="verde"> Verde-musgo</label>
      </fieldset>
      <label for="quantidade">Quantidade</label>
      <input id="quantidade" name="quantidade" type="number" value="1" min="1" max="3">
      <button type="submit">Adicionar ao carrinho</button>
    </form>
    <section aria-labelledby="titulo-descricao">
      <h2 id="titulo-descricao">Descrição</h2>
      <p>Tecido repelente à água, bolso antifurto nas costas e alças ergonômicas.</p>
    </section>
    <section aria-labelledby="titulo-especificacoes">
      <h2 id="titulo-especificacoes">Especificações</h2>
      <dl>
        <dt>Capacidade</dt>
        <dd>20 litros</dd>
        <dt>Notebook</dt>
        <dd>Até 15,6 polegadas</dd>
        <dt>Peso</dt>
        <dd>780 gramas</dd>
      </dl>
    </section>
    <section aria-labelledby="titulo-avaliacoes">
      <h2 id="titulo-avaliacoes">Avaliações</h2>
      <article>
        <h3>Cabe tudo e sobra espaço</h3>
        <p>Avaliação: <meter value="5" min="0" max="5">5 de 5</meter></p>
        <p>Uso todo dia para a faculdade. — <cite>Beatriz M.</cite></p>
      </article>
      <article>
        <h3>Boa, mas o zíper é duro no começo</h3>
        <p>Avaliação: <meter value="4" min="0" max="5">4 de 5</meter></p>
        <p>Depois de uma semana, amaciou. — <cite>Diego S.</cite></p>
      </article>
    </section>
  </article>
</main>""",
"solution_explanation": "A página reúne galeria descrita, preço transparente, variações como escolhas reais de formulário, especificações em lista de descrição e avaliações com nota em texto. O critério de acerto é concluir a seleção do produto só pelo teclado e entender preço, opções e avaliações apenas ouvindo a página em um leitor de tela.",
"challenge": "Adicione uma tabela de medidas do produto com marcação acessível e uma section de perguntas frequentes com details, mantendo o bloco de compra fácil de alcançar com uma âncora no topo.",
"common_error": "O erro mais comum é montar variações de cor e tamanho com divs clicáveis coloridas, sem nome nem foco de teclado, e mostrar a avaliação só com estrelas desenhadas. Quem usa teclado não escolhe o tamanho, e quem usa leitor de tela não sabe a nota. Para diagnosticar, tente comprar o produto sem mouse: se alguma escolha for impossível ou silenciosa, troque divs por radio buttons com label e estrelas por meter com texto.",
"quiz": [
{"question": "Como as variações de cor e tamanho devem ser marcadas?", "answer": "Como radio buttons agrupados em fieldset com legend, cada opção com label.", "explanation": "Assim, teclado e leitor de tela conseguem selecionar e anunciar a escolha."},
{"question": "Por que a nota da avaliação precisa de texto equivalente?", "answer": "Porque estrelas visuais não são anunciadas de forma confiável por leitores de tela.", "explanation": "O meter com texto 4 de 5 comunica a nota para todo mundo."},
{"question": "Qual elemento combina bem com especificações técnicas?", "answer": "A lista de descrição, com dt para o termo e dd para o valor.", "explanation": "Ela associa cada característica ao seu valor de forma semântica."}],
"summary": "A página de produto combina galeria descrita, preço transparente, variações como formulário real, descrição, especificações, entrega e avaliações com nota em texto. Bem marcada, ela permite comprar com mouse, teclado ou leitor de tela, sem deixar ninguém de fora da loja.",
"next_bridge": "Na próxima aula, o projeto muda de cenário: a estrutura de um painel administrativo, com navegação lateral, cartões de indicadores e tabela de dados."
},
{
"number": 63,
"title": "Projeto: estrutura de um painel (dashboard)",
"objective": "Neste projeto, você construirá a estrutura HTML de um painel administrativo, com navegação lateral, cartões de indicadores, tabela de dados recentes e ações acessíveis pelo teclado.",
"explanation": [
"O painel administrativo, ou dashboard, é a tela de trabalho de quem gerencia um sistema: pedidos de uma loja, alunos de uma escola, pacientes de uma clínica. Diferente de uma página pública, ele é usado todos os dias, por horas, e precisa ser eficiente para quem navega com mouse, teclado ou leitor de tela. A estrutura típica tem um cabeçalho com o nome do sistema e o usuário logado, uma navegação lateral com as áreas do sistema e a área principal com indicadores e dados. Cada uma dessas regiões é uma landmark, e rotulá-las bem é o que permite saltar entre elas sem atravessar a tela inteira.",
"Os cartões de indicadores resumem números importantes: vendas do dia, pedidos pendentes, novos clientes. Cada cartão pode ser um article ou section com título e valor em destaque, e o valor deve fazer sentido fora do contexto visual, porque um número solto como 128 não diz nada para quem ouve a página. Título e valor juntos, como Pedidos pendentes: 128, comunicam a informação completa. Quando o indicador é um link para a listagem detalhada, o texto do link deve dizer o destino, e não apenas o número.",
"A tabela de dados recentes é o coração de muitos painéis. Ela segue as regras da aula 52: caption descrevendo o conteúdo, cabeçalhos com scope e, quando há ações por linha, botões ou links com texto que identifique o registro, como Editar pedido 1042, em vez de vários Editar idênticos. Filtros e busca ficam em um formulário antes da tabela, com labels claros. E a paginação, quando existe, é um nav rotulado, como na home do blog.",
"Por fim, painéis precisam de estados bem comunicados: mensagens de sucesso após salvar, alertas de erro e confirmações de exclusão devem ser texto de verdade, não só cores ou ícones. Regiões de status com role=status ajudam leitores de tela a anunciar atualizações sem interromper o trabalho. Construir essa estrutura com semântica desde o início evita que o painel vire uma coleção de divs impossíveis de operar sem mouse, problema comum em sistemas internos feitos às pressas."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Painel — Loja Passo Certo</title>
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo">Loja Passo Certo — Administração</p>
    <p>Usuária: Marina Duarte · <a href="/sair.html">Sair</a></p>
  </header>
  <nav aria-label="Áreas do sistema">
    <ul>
      <li><a href="/painel.html" aria-current="page">Visão geral</a></li>
      <li><a href="/pedidos.html">Pedidos</a></li>
      <li><a href="/produtos.html">Produtos</a></li>
      <li><a href="/clientes.html">Clientes</a></li>
      <li><a href="/relatorios.html">Relatórios</a></li>
    </ul>
  </nav>
  <main id="conteudo" tabindex="-1">
    <h1>Visão geral</h1>
    <section aria-labelledby="titulo-indicadores">
      <h2 id="titulo-indicadores">Indicadores de hoje</h2>
      <article>
        <h3>Vendas de hoje</h3>
        <p><strong>R$ 4.280</strong> em 36 pedidos</p>
      </article>
      <article>
        <h3>Pedidos pendentes</h3>
        <p><strong>12 pedidos</strong> aguardando envio</p>
        <p><a href="/pedidos.html?status=pendente">Ver pedidos pendentes</a></p>
      </article>
      <article>
        <h3>Produtos com estoque baixo</h3>
        <p><strong>5 produtos</strong> com menos de 10 unidades</p>
        <p><a href="/produtos.html?estoque=baixo">Ver produtos com estoque baixo</a></p>
      </article>
    </section>
    <section aria-labelledby="titulo-recentes">
      <h2 id="titulo-recentes">Pedidos recentes</h2>
      <form role="search" action="/pedidos" method="get">
        <label for="busca-pedido">Buscar por número ou cliente</label>
        <input id="busca-pedido" name="q" type="search">
        <button type="submit">Buscar</button>
      </form>
      <table>
        <caption>Últimos pedidos recebidos pela loja</caption>
        <thead>
          <tr>
            <th scope="col">Pedido</th>
            <th scope="col">Cliente</th>
            <th scope="col">Data</th>
            <th scope="col">Total</th>
            <th scope="col">Status</th>
            <th scope="col">Ações</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">1042</th>
            <td>Ana Ribeiro</td>
            <td><time datetime="2026-12-16">16/12/2026</time></td>
            <td>R$ 349,90</td>
            <td>Pendente</td>
            <td><a href="/pedidos/1042.html">Ver pedido 1042</a></td>
          </tr>
          <tr>
            <th scope="row">1041</th>
            <td>Carlos Mendes</td>
            <td><time datetime="2026-12-16">16/12/2026</time></td>
            <td>R$ 129,90</td>
            <td>Enviado</td>
            <td><a href="/pedidos/1041.html">Ver pedido 1041</a></td>
          </tr>
          <tr>
            <th scope="row">1040</th>
            <td>Beatriz Lima</td>
            <td><time datetime="2026-12-15">15/12/2026</time></td>
            <td>R$ 529,80</td>
            <td>Entregue</td>
            <td><a href="/pedidos/1040.html">Ver pedido 1040</a></td>
          </tr>
        </tbody>
      </table>
      <nav aria-label="Paginação de pedidos">
        <ul>
          <li aria-current="page">1</li>
          <li><a href="/pedidos.html?pagina=2">2</a></li>
          <li><a href="/pedidos.html?pagina=2">Próxima página</a></li>
        </ul>
      </nav>
    </section>
  </main>
  <footer><p>Loja Passo Certo — painel interno</p></footer>
</body>
</html>""",
"code_explanation": [
"`<nav aria-label=\"Áreas do sistema\">` — navegação lateral rotulada, com aria-current na área aberta.",
"`<article>` por indicador — cada número importante tem título e valor que fazem sentido juntos.",
"`<a href=\"/pedidos.html?status=pendente\">Ver pedidos pendentes</a>` — link do cartão diz o destino, não só o número.",
"`<form role=\"search\">` antes da tabela — busca identificada e rotulada para filtrar os pedidos.",
"`<caption>` e `<th scope=\"col\">` — tabela de pedidos com contexto completo para leitores de tela.",
"`<a href=\"/pedidos/1042.html\">Ver pedido 1042</a>` — ação identificada pelo número do registro, sem links repetidos."],
"example2_title": "Aplicando no painel de uma escola",
"example2_context": "A secretaria de uma escola usa um painel para acompanhar matrículas, faltas e mensalidades. Os indicadores e a tabela mudam de tema, mas a estrutura se mantém.",
"code2": """<main id="conteudo" tabindex="-1">
  <h1>Visão geral da escola</h1>
  <section aria-labelledby="titulo-indicadores">
    <h2 id="titulo-indicadores">Indicadores do mês</h2>
    <article>
      <h3>Matrículas novas</h3>
      <p><strong>48 alunos</strong> matriculados em dezembro</p>
    </article>
    <article>
      <h3>Mensalidades em atraso</h3>
      <p><strong>9 mensalidades</strong> vencidas há mais de 5 dias</p>
      <p><a href="/financeiro.html?status=atraso">Ver mensalidades em atraso</a></p>
    </article>
  </section>
  <section aria-labelledby="titulo-turmas">
    <h2 id="titulo-turmas">Turmas com vagas</h2>
    <table>
      <caption>Turmas de 2027 com vagas disponíveis</caption>
      <thead>
        <tr>
          <th scope="col">Turma</th>
          <th scope="col">Turno</th>
          <th scope="col">Vagas</th>
          <th scope="col">Ações</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <th scope="row">6º ano A</th>
          <td>Manhã</td>
          <td>7 vagas</td>
          <td><a href="/turmas/6a.html">Ver turma 6º ano A</a></td>
        </tr>
        <tr>
          <th scope="row">7º ano B</th>
          <td>Tarde</td>
          <td>3 vagas</td>
          <td><a href="/turmas/7b.html">Ver turma 7º ano B</a></td>
        </tr>
      </tbody>
    </table>
  </section>
</main>""",
"example2_explanation": "Os indicadores da escola seguem o mesmo padrão: título, valor com contexto e link descritivo para o detalhe. A tabela de turmas usa caption e scope, e cada ação identifica a turma pelo nome. Quem aprende a estrutura em um painel reconhece o padrão em qualquer outro sistema.",
"hands_on": [
"Crie o arquivo painel.html com head, skip link, header com usuário logado, nav lateral rotulado, main e footer.",
"Monte a section de indicadores com três articles, cada um com título, valor contextualizado e link quando houver detalhe.",
"Adicione a section de dados recentes com formulário de busca rotulado antes da tabela.",
"Construa a tabela com caption, cabeçalhos com scope e ações identificadas pelo registro em cada linha.",
"Inclua a paginação em nav rotulado com aria-current.",
"Percorra o painel só com Tab e confira se a ordem de foco segue a lógica: navegação, indicadores, busca, tabela e paginação."],
"exercise": "Construa a estrutura do painel de uma clínica veterinária: navegação lateral com áreas do sistema, três indicadores do dia, tabela de consultas recentes com ações identificadas e busca por nome do tutor. Marque a página atual na navegação e rotule todas as regiões.",
"solution_code": """<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo">Clínica Veterinária Bicho Solto</p>
    <p>Usuário: Dr. Felipe Ramos · <a href="/sair.html">Sair</a></p>
  </header>
  <nav aria-label="Áreas do sistema">
    <ul>
      <li><a href="/painel.html" aria-current="page">Visão geral</a></li>
      <li><a href="/agenda.html">Agenda</a></li>
      <li><a href="/pacientes.html">Pacientes</a></li>
      <li><a href="/estoque.html">Estoque</a></li>
    </ul>
  </nav>
  <main id="conteudo" tabindex="-1">
    <h1>Visão geral</h1>
    <section aria-labelledby="titulo-indicadores">
      <h2 id="titulo-indicadores">Indicadores de hoje</h2>
      <article>
        <h3>Consultas de hoje</h3>
        <p><strong>14 consultas</strong> agendadas</p>
      </article>
      <article>
        <h3>Vacinas vencendo</h3>
        <p><strong>6 animais</strong> com vacina vencendo esta semana</p>
        <p><a href="/pacientes.html?vacina=vencendo">Ver animais com vacina vencendo</a></p>
      </article>
      <article>
        <h3>Internações</h3>
        <p><strong>3 animais</strong> internados agora</p>
      </article>
    </section>
    <section aria-labelledby="titulo-consultas">
      <h2 id="titulo-consultas">Consultas recentes</h2>
      <form role="search" action="/consultas" method="get">
        <label for="busca-tutor">Buscar por nome do tutor</label>
        <input id="busca-tutor" name="q" type="search">
        <button type="submit">Buscar</button>
      </form>
      <table>
        <caption>Consultas mais recentes da clínica</caption>
        <thead>
          <tr>
            <th scope="col">Animal</th>
            <th scope="col">Tutor</th>
            <th scope="col">Data</th>
            <th scope="col">Motivo</th>
            <th scope="col">Ações</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row">Thor</th>
            <td>Maria Silva</td>
            <td><time datetime="2026-12-16">16/12/2026</time></td>
            <td>Vacina anual</td>
            <td><a href="/consultas/thor.html">Ver consulta do Thor</a></td>
          </tr>
          <tr>
            <th scope="row">Mel</th>
            <td>João Pereira</td>
            <td><time datetime="2026-12-15">15/12/2026</time></td>
            <td>Retorno</td>
            <td><a href="/consultas/mel.html">Ver consulta da Mel</a></td>
          </tr>
        </tbody>
      </table>
    </section>
  </main>
  <footer><p>Clínica Bicho Solto — painel interno</p></footer>
</body>""",
"solution_explanation": "O painel reúne navegação lateral rotulada com página atual, indicadores contextualizados, busca identificada e tabela acessível com ações nomeadas por registro. O critério de acerto é operar o painel inteiro pelo teclado e entender cada número e cada linha apenas ouvindo a página, sem depender de posição ou cor.",
"challenge": "Adicione ao painel uma região de avisos com role=status para anunciar, por exemplo, que um pedido foi atualizado, e uma section de gráfico descrita em texto com os dados principais em lista, para quem não enxerga o gráfico.",
"common_error": "O erro mais comum em painéis é construir tudo com divs: menu sem nav, cartões sem título, tabela feita de divs e ações como ícones sem texto. O resultado é um sistema impossível de usar sem mouse e incompreensível para leitores de tela. Para diagnosticar, navegue só com Tab e liste os links: se aparecerem vários Editar ou ícones sem nome, identifique cada ação pelo registro e troque as divs por elementos semânticos.",
"quiz": [
{"question": "Por que o valor de um indicador precisa de título e contexto?", "answer": "Porque um número solto não diz nada para quem ouve a página; título e valor juntos comunicam a informação completa.", "explanation": "Pedidos pendentes: 12 é compreensível fora do contexto visual; apenas 12, não."},
{"question": "Como devem ser os links de ação em cada linha da tabela?", "answer": "Devem identificar o registro, como Ver pedido 1042, em vez de repetir um genérico Ver.", "explanation": "Na lista de links do leitor de tela, cada ação precisa fazer sentido sozinha."},
{"question": "Qual a função do aria-current na navegação lateral?", "answer": "Indicar qual área do sistema está aberta no momento.", "explanation": "Ele comunica programaticamente o que o destaque visual mostra para quem enxerga."}],
"summary": "O painel combina cabeçalho com usuário, navegação lateral rotulada, indicadores contextualizados, busca e tabela acessível com ações identificadas. Semântica e landmarks transformam uma tela de trabalho diária em uma ferramenta operável por teclado e compreensível por leitores de tela.",
"next_bridge": "Na próxima aula, o projeto é a página de perguntas frequentes: como organizar dúvidas e respostas de forma expansível, pesquisável e fácil de compartilhar."
},
{
"number": 64,
"title": "Projeto: página de perguntas frequentes",
"objective": "Neste projeto, você construirá uma página de perguntas frequentes completa, com categorias, perguntas expansíveis usando details e summary, busca e caminho para contato quando a resposta não estiver lá.",
"explanation": [
"A página de perguntas frequentes, conhecida pela sigla FAQ, existe para responder às dúvidas mais comuns sem que a pessoa precise falar com o suporte. Ela funciona bem quando as perguntas estão escritas do jeito que o usuário perguntaria, agrupadas por tema e fáceis de escanear. Quem chega a um FAQ geralmente está com um problema específico e quer a resposta em segundos; uma lista enorme de textos abertos obriga a rolar e caçar, enquanto perguntas expansíveis permitem varrer os títulos e abrir só o que interessa.",
"O elemento details, com summary como pergunta, é a ferramenta nativa perfeita para isso: expande e recolhe sem JavaScript, funciona pelo teclado e anuncia seu estado para leitores de tela. Cada pergunta vira um details dentro de uma section de categoria, com h2 nomeando o grupo, como Pedidos e entregas ou Pagamentos. Dentro da resposta, parágrafos, listas e links para páginas relacionadas completam a explicação. Se uma resposta for muito importante, ela pode começar aberta com o atributo open.",
"Quando o FAQ cresce, duas ajudas se tornam essenciais. A primeira é uma busca no topo, para filtrar ou encontrar a pergunta certa, marcada como formulário de busca com label claro. A segunda é um índice de categorias com links âncora, permitindo pular direto ao grupo desejado. E nenhuma página de FAQ está completa sem a saída de emergência: uma section final dizendo que, se a dúvida persistir, a pessoa pode falar com o suporte, com link para a página de contato construída na aula 58.",
"Um cuidado de conteúdo: perguntas frequentes devem ser frequentes de verdade, coletadas de dúvidas reais de clientes, e as respostas devem ser diretas, sem rodeios de marketing. Também vale dar a cada pergunta um id, para que o suporte possa enviar o link direto da resposta em um atendimento. Estruturada assim, a página reduz chamados, ajuda buscadores a exibir respostas e ainda serve como documento vivo do que os usuários mais precisam saber."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Perguntas frequentes — Loja Passo Certo</title>
  <meta name="description" content="Tire dúvidas sobre pedidos, entregas, trocas e pagamentos da Loja Passo Certo.">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo"><a href="/">Loja Passo Certo</a></p>
    <nav aria-label="Navegação principal">
      <a href="/calcados.html">Calçados</a>
      <a href="/ajuda.html" aria-current="page">Ajuda</a>
      <a href="/contato.html">Contato</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Perguntas frequentes</h1>
    <form role="search" action="/ajuda/busca" method="get">
      <label for="busca-faq">Buscar nas perguntas</label>
      <input id="busca-faq" name="q" type="search">
      <button type="submit">Buscar</button>
    </form>
    <nav aria-label="Categorias de perguntas">
      <ul>
        <li><a href="#pedidos">Pedidos e entregas</a></li>
        <li><a href="#trocas">Trocas e devoluções</a></li>
        <li><a href="#pagamentos">Pagamentos</a></li>
      </ul>
    </nav>
    <section id="pedidos" aria-labelledby="titulo-pedidos">
      <h2 id="titulo-pedidos">Pedidos e entregas</h2>
      <details id="prazo-entrega">
        <summary>Qual é o prazo de entrega?</summary>
        <p>Postamos em até 24 horas úteis. O prazo total varia de 2 a 7 dias úteis, conforme a região.</p>
      </details>
      <details id="rastrear-pedido">
        <summary>Como rastreio meu pedido?</summary>
        <p>Você recebe o código de rastreio por e-mail assim que o pedido é postado. Também pode consultar em <a href="/meus-pedidos.html">Meus pedidos</a>.</p>
      </details>
    </section>
    <section id="trocas" aria-labelledby="titulo-trocas">
      <h2 id="titulo-trocas">Trocas e devoluções</h2>
      <details id="trocar-tamanho" open>
        <summary>Posso trocar o tamanho?</summary>
        <p>Sim. A primeira troca de tamanho é grátis em até 30 dias, desde que o produto não tenha sido usado.</p>
        <ul>
          <li>Solicite pelo site em Meus pedidos</li>
          <li>Imprima a etiqueta de postagem</li>
          <li>Entregue em qualquer agência dos Correios</li>
        </ul>
      </details>
      <details id="devolucao">
        <summary>Como funciona a devolução?</summary>
        <p>Você tem 7 dias corridos após o recebimento para desistir da compra, com reembolso total.</p>
      </details>
    </section>
    <section id="pagamentos" aria-labelledby="titulo-pagamentos">
      <h2 id="titulo-pagamentos">Pagamentos</h2>
      <details id="formas-pagamento">
        <summary>Quais formas de pagamento vocês aceitam?</summary>
        <p>Pix com 5% de desconto, cartão de crédito em até 6 vezes e boleto bancário.</p>
      </details>
    </section>
    <section aria-labelledby="titulo-suporte">
      <h2 id="titulo-suporte">Não achou sua dúvida?</h2>
      <p>Fale com a gente pela <a href="/contato.html">página de contato</a>. Respondemos em até um dia útil.</p>
    </section>
  </main>
  <footer><p>© 2026 Loja Passo Certo</p></footer>
</body>
</html>""",
"code_explanation": [
"`<form role=\"search\">` no topo — permite buscar a dúvida sem varrer a página inteira.",
"`<nav aria-label=\"Categorias de perguntas\">` — índice com âncoras para cada grupo de perguntas.",
"`<section id=\"pedidos\">` com h2 — agrupa perguntas por tema, com id para link direto à categoria.",
"`<details id=\"prazo-entrega\">` e `<summary>` — pergunta expansível nativa, com id para compartilhar a resposta.",
"`open` em um details — a pergunta mais importante já começa expandida.",
"`<section>` final de suporte — saída para contato quando a resposta não está no FAQ."],
"example2_title": "Aplicando no FAQ de uma escola de música",
"example2_context": "Uma escola de música recebe sempre as mesmas perguntas sobre matrícula, reposição de aulas e instrumentos. O FAQ dela organiza as respostas por tema e indica o próximo passo em cada uma.",
"code2": """<main id="conteudo" tabindex="-1">
  <h1>Perguntas frequentes</h1>
  <section aria-labelledby="titulo-matricula">
    <h2 id="titulo-matricula">Matrícula e aulas</h2>
    <details id="aula-experimental">
      <summary>Posso fazer uma aula experimental?</summary>
      <p>Sim, a primeira aula é gratuita e sem compromisso. Agende pela <a href="/contato.html">página de contato</a>.</p>
    </details>
    <details id="repor-aula">
      <summary>Se eu faltar, posso repor a aula?</summary>
      <p>Sim, com aviso de pelo menos 24 horas, você repõe em outro horário da mesma semana.</p>
    </details>
  </section>
  <section aria-labelledby="titulo-instrumentos">
    <h2 id="titulo-instrumentos">Instrumentos</h2>
    <details id="preciso-instrumento">
      <summary>Preciso ter instrumento para começar?</summary>
      <p>Não. A escola empresta instrumentos nas aulas presenciais e orienta a compra quando você estiver pronto.</p>
    </details>
  </section>
</main>""",
"example2_explanation": "As perguntas estão escritas na voz do aluno, como ele realmente perguntaria, e cada resposta termina com o próximo passo quando existe. Os ids em cada details permitem que a secretaria envie o link direto da resposta pelo WhatsApp, em vez de explicar tudo de novo a cada atendimento.",
"hands_on": [
"Crie o arquivo faq.html com head, skip link, header, main e footer para uma empresa fictícia.",
"Adicione o formulário de busca no topo do main, com label claro.",
"Crie o índice de categorias com links âncora para cada section.",
"Monte três sections de categoria, cada uma com pelo menos duas perguntas em details e summary, com id em cada pergunta.",
"Deixe a pergunta mais importante aberta com o atributo open e inclua uma lista de passos em uma das respostas.",
"Feche com a section de suporte ligando para a página de contato e teste abrir e fechar perguntas pelo teclado."],
"exercise": "Construa a página de perguntas frequentes de uma academia de ginástica, com categorias de planos, aulas e cancelamento. Inclua busca, índice de categorias, pelo menos seis perguntas expansíveis com id e a section final de contato. Escreva as perguntas na voz do aluno.",
"solution_code": """<main id="conteudo" tabindex="-1">
  <h1>Perguntas frequentes</h1>
  <form role="search" action="/ajuda/busca" method="get">
    <label for="busca-faq">Buscar nas perguntas</label>
    <input id="busca-faq" name="q" type="search">
    <button type="submit">Buscar</button>
  </form>
  <nav aria-label="Categorias de perguntas">
    <ul>
      <li><a href="#planos">Planos</a></li>
      <li><a href="#aulas">Aulas</a></li>
      <li><a href="#cancelamento">Cancelamento</a></li>
    </ul>
  </nav>
  <section id="planos" aria-labelledby="titulo-planos">
    <h2 id="titulo-planos">Planos</h2>
    <details id="plano-familia">
      <summary>Existe plano para a família?</summary>
      <p>Sim. A partir de três pessoas da mesma família, cada mensalidade tem 20% de desconto.</p>
    </details>
    <details id="trancar-plano">
      <summary>Posso trancar meu plano nas férias?</summary>
      <p>Pode, por até 30 dias por ano, avisando na recepção ou pelo aplicativo.</p>
    </details>
  </section>
  <section id="aulas" aria-labelledby="titulo-aulas">
    <h2 id="titulo-aulas">Aulas</h2>
    <details id="agendar-aula">
      <summary>Preciso agendar as aulas coletivas?</summary>
      <p>Sim, pelo aplicativo, a partir de 24 horas antes. A vaga fica garantida até 5 minutos antes do início.</p>
    </details>
    <details id="aula-experimental">
      <summary>Posso conhecer a academia antes de me matricular?</summary>
      <p>Pode. Oferecemos um dia de treino gratuito com avaliação física incluída.</p>
    </details>
  </section>
  <section id="cancelamento" aria-labelledby="titulo-cancelamento">
    <h2 id="titulo-cancelamento">Cancelamento</h2>
    <details id="como-cancelar" open>
      <summary>Como cancelo meu plano?</summary>
      <p>Na recepção ou pela página de contato, sem multa nos planos mensais. O acesso continua até o fim do período pago.</p>
    </details>
    <details id="reembolso">
      <summary>Tenho direito a reembolso?</summary>
      <p>Nos planos anuais, devolvemos os meses não utilizados, descontada a taxa administrativa prevista em contrato.</p>
    </details>
  </section>
  <section aria-labelledby="titulo-suporte">
    <h2 id="titulo-suporte">Ainda com dúvida?</h2>
    <p>Fale com a gente pela <a href="/contato.html">página de contato</a>.</p>
  </section>
</main>""",
"solution_explanation": "O FAQ combina busca, índice de categorias, perguntas expansíveis com id e saída para contato. As perguntas estão na voz do aluno e as respostas são diretas. O critério de acerto é encontrar uma resposta específica em segundos, só varrendo os summaries, e conseguir compartilhar o link direto de uma pergunta.",
"challenge": "Adicione ao FAQ uma pergunta com resposta em tabela acessível, como horários das aulas por dia da semana, e outra com vídeo incorporado com title descritivo, mantendo o padrão de details.",
"common_error": "O erro mais comum é montar o acordeão de perguntas com divs e JavaScript, esquecendo foco de teclado e anúncio de estado, quando details resolve tudo nativamente. Outro deslize é escrever perguntas em linguagem da empresa, como Política de devolução, em vez da voz do usuário, como Posso devolver? Para diagnosticar, tente operar o FAQ só com Tab e Enter e veja se as perguntas soam como dúvidas reais de clientes.",
"quiz": [
{"question": "Por que details e summary são ideais para o FAQ?", "answer": "Porque expandem e recolhem sem JavaScript, funcionam pelo teclado e anunciam seu estado para leitores de tela.", "explanation": "É o comportamento de acordeão pronto, sem remendos."},
{"question": "Para que serve o id em cada pergunta?", "answer": "Para permitir link direto àquela resposta, que o suporte pode enviar em um atendimento.", "explanation": "A pessoa cai exatamente na dúvida dela, sem procurar na página."},
{"question": "O que não pode faltar no fim de uma página de FAQ?", "answer": "Um caminho para falar com o suporte, caso a dúvida não esteja respondida.", "explanation": "Sem essa saída, quem não achou a resposta fica preso."}],
"summary": "A página de FAQ organiza perguntas na voz do usuário, agrupadas por categoria, expansíveis com details e summary, com busca, índice de âncoras, ids compartilháveis e saída para contato. Bem feita, ela responde em segundos e reduz o trabalho do suporte.",
"next_bridge": "Na próxima aula, o último projeto deste bloco: a página de um evento, com programação, palestrantes, local e inscrição."
},
{
"number": 65,
"title": "Projeto: página de evento",
"objective": "Neste projeto, você construirá a página de um evento completa, com data e local marcados semanticamente, programação em tabela ou lista, palestrantes, ingressos e formulário de inscrição.",
"explanation": [
"A página de um evento precisa transformar interesse em inscrição. Quem chega quer saber o quê, quando, onde, quanto custa e quem vai estar lá, e quer decidir rápido, muitas vezes pelo celular, a partir de um link compartilhado. A estrutura coloca nome do evento como h1, uma frase de apresentação e, logo em destaque, data, horário e local, marcados com time e address. Essas informações são o coração da página: se a pessoa precisar caçá-las, ela fecha a aba e o evento perde um participante.",
"A programação é a parte mais consultada e pede marcação que suporte varredura rápida. Uma tabela acessível com horários, atividades e responsáveis funciona bem para eventos de um dia; para vários dias, sections por dia com listas de horários são mais claras. Cada horário usa time com datetime completo, incluindo a data, para que calendários e buscadores interpretem corretamente. Intervalos e credenciamento também entram na grade, porque quem participa planeja o dia inteiro em torno dela.",
"Palestrantes ou atrações aparecem como articles ou itens de lista com foto descrita, nome em título e uma frase sobre o tema. Ingressos e valores ficam em section própria, com tipos de entrada, o que cada um inclui e prazos de lote, em lista ou tabela comparativa acessível. Se houver meia-entrada ou gratuidade, as regras devem estar explícitas, sem letra miúda. O formulário de inscrição pede o mínimo necessário e confirma os dados do evento antes do envio.",
"Por fim, informações práticas fecham a página: como chegar, estacionamento, acessibilidade do local e contato da organização. Metadados Open Graph com imagem do evento fazem o compartilhamento ficar atraente, e dados estruturados, que você verá na aula 70, podem fazer o evento aparecer em destaque nos buscadores. Como em todos os projetos, skip link, landmarks e teclado funcionando são parte do convite: um evento que se diz aberto a todos precisa de uma página aberta a todos."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Feira de Tecnologia do Bairro — 24 de janeiro de 2027</title>
  <meta name="description" content="Um dia de oficinas, palestras e demonstrações de tecnologia para toda a comunidade, com entrada gratuita.">
  <meta property="og:title" content="Feira de Tecnologia do Bairro">
  <meta property="og:type" content="website">
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo principal</a>
  <header>
    <p class="logo"><a href="/">Associação Comunitária Central</a></p>
    <nav aria-label="Navegação principal">
      <a href="#programacao">Programação</a>
      <a href="#palestrantes">Palestrantes</a>
      <a href="#inscricao">Inscrição</a>
    </nav>
  </header>
  <main id="conteudo" tabindex="-1">
    <h1>Feira de Tecnologia do Bairro</h1>
    <p>Oficinas, palestras e demonstrações para quem quer perder o medo da tecnologia.</p>
    <ul>
      <li>Data: <time datetime="2027-01-24">24 de janeiro de 2027</time></li>
      <li>Horário: das <time datetime="2027-01-24T09:00">9h</time> às <time datetime="2027-01-24T17:00">17h</time></li>
      <li>Local: <address>Centro Comunitário Central, Rua das Palmeiras, 500</address></li>
      <li>Entrada gratuita, com inscrição antecipada</li>
    </ul>
    <section id="programacao" aria-labelledby="titulo-programacao">
      <h2 id="titulo-programacao">Programação</h2>
      <table>
        <caption>Programação da feira, 24 de janeiro de 2027</caption>
        <thead>
          <tr>
            <th scope="col">Horário</th>
            <th scope="col">Atividade</th>
            <th scope="col">Responsável</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <th scope="row"><time datetime="2027-01-24T09:00">9h</time></th>
            <td>Credenciamento e café de boas-vindas</td>
            <td>Equipe da associação</td>
          </tr>
          <tr>
            <th scope="row"><time datetime="2027-01-24T10:00">10h</time></th>
            <td>Palestra: Tecnologia no dia a dia</td>
            <td>Marina Duarte</td>
          </tr>
          <tr>
            <th scope="row"><time datetime="2027-01-24T14:00">14h</time></th>
            <td>Oficina: Seu primeiro site</td>
            <td>Rafael Costa</td>
          </tr>
          <tr>
            <th scope="row"><time datetime="2027-01-24T16:30">16h30</time></th>
            <td>Encerramento e sorteio de cursos</td>
            <td>Equipe da associação</td>
          </tr>
        </tbody>
      </table>
    </section>
    <section id="palestrantes" aria-labelledby="titulo-palestrantes">
      <h2 id="titulo-palestrantes">Palestrantes</h2>
      <article>
        <h3>Marina Duarte</h3>
        <img src="marina.jpg" alt="Retrato de Marina Duarte">
        <p>Desenvolvedora front-end, fala sobre tecnologia acessível para pequenos negócios.</p>
      </article>
      <article>
        <h3>Rafael Costa</h3>
        <img src="rafael.jpg" alt="Retrato de Rafael Costa">
        <p>Ilustrador e professor, conduz a oficina de primeiro site para iniciantes.</p>
      </article>
    </section>
    <section id="inscricao" aria-labelledby="titulo-inscricao">
      <h2 id="titulo-inscricao">Inscreva-se gratuitamente</h2>
      <form action="/inscricao-evento" method="post">
        <label for="nome">Nome completo</label>
        <input id="nome" name="nome" type="text" autocomplete="name" required>
        <label for="email">E-mail</label>
        <input id="email" name="email" type="email" autocomplete="email" required>
        <fieldset>
          <legend>Você precisa de algum recurso de acessibilidade?</legend>
          <label><input type="checkbox" name="acessibilidade" value="libras"> Intérprete de Libras</label>
          <label><input type="checkbox" name="acessibilidade" value="audiodescricao"> Audiodescrição</label>
          <label><input type="checkbox" name="acessibilidade" value="mobilidade"> Acesso para cadeira de rodas</label>
        </fieldset>
        <button type="submit">Confirmar inscrição</button>
      </form>
    </section>
    <section aria-labelledby="titulo-como-chegar">
      <h2 id="titulo-como-chegar">Como chegar</h2>
      <p>O centro comunitário fica a 5 minutos a pé da estação Central do metrô. Há rampa de acesso e banheiros adaptados.</p>
    </section>
  </main>
  <footer><p>© 2026 Associação Comunitária Central</p></footer>
</body>
</html>""",
"code_explanation": [
"`<time datetime=\"2027-01-24\">` — data do evento em formato legível por máquina logo no topo da página.",
"`<address>` dentro da lista de informações — local do evento marcado como endereço de contato e referência.",
"`<table>` de programação com caption e scope — grade de horários varrível e acessível a leitores de tela.",
"`<article>` por palestrante — cada pessoa com nome, foto descrita e tema da apresentação.",
"`<fieldset>` de acessibilidade na inscrição — pergunta sobre recursos necessários, agrupada com legend.",
"`<nav>` com âncoras — menu direto para programação, palestrantes e inscrição."],
"example2_title": "Aplicando na página de um festival de música com ingressos",
"example2_context": "Um festival de música de dois dias vende ingressos por lote e precisa deixar preços e regras claros. A página separa a programação por dia e apresenta os tipos de ingresso em lista.",
"code2": """<main id="conteudo" tabindex="-1">
  <h1>Festival Som do Rio 2027</h1>
  <p>Dois dias de música brasileira às margens do rio.</p>
  <ul>
    <li>Datas: <time datetime="2027-03-13">13</time> e <time datetime="2027-03-14">14 de março de 2027</time></li>
    <li>Local: <address>Parque das Águas, Avenida Beira-Rio, 1000</address></li>
  </ul>
  <section aria-labelledby="titulo-ingressos">
    <h2 id="titulo-ingressos">Ingressos</h2>
    <ul>
      <li><strong>Passaporte 2 dias:</strong> R$ 240, acesso aos dois dias</li>
      <li><strong>Ingresso diário:</strong> R$ 140 por dia</li>
      <li><strong>Meia-entrada:</strong> 50% de desconto para estudantes e idosos, com documento</li>
    </ul>
    <p><a href="/comprar.html">Comprar ingressos do Festival Som do Rio</a></p>
  </section>
  <section aria-labelledby="titulo-sabado">
    <h2 id="titulo-sabado">Sábado, 13 de março</h2>
    <ul>
      <li><time datetime="2027-03-13T16:00">16h</time> — Banda Margem</li>
      <li><time datetime="2027-03-13T19:00">19h</time> — Trio Correnteza</li>
      <li><time datetime="2027-03-13T21:30">21h30</time> — Orquestra do Rio</li>
    </ul>
  </section>
</main>""",
"example2_explanation": "Em eventos de vários dias, sections por dia com listas de horários são mais claras do que uma tabela gigante. Os ingressos aparecem em lista com preço e condições, incluindo a regra da meia-entrada sem letra miúda. O link de compra é descritivo e leva ao fluxo de pagamento, em vez de um formulário na própria página.",
"hands_on": [
"Crie o arquivo evento.html com head completo, skip link, header com âncoras, main e footer para um evento fictício.",
"Escreva o h1, a apresentação e a lista de informações essenciais com time para data e horários e address para o local.",
"Monte a programação em tabela acessível com caption, scope e horários com datetime completo.",
"Adicione a section de palestrantes ou atrações com articles, fotos descritas e temas.",
"Crie o formulário de inscrição curto, incluindo pergunta sobre recursos de acessibilidade em fieldset.",
"Feche com informações práticas de como chegar e teste a página pelo teclado e em largura de celular."],
"exercise": "Construa a página de uma corrida de rua beneficente. Inclua data, horário de largada e local marcados semanticamente, percursos de 5 e 10 quilômetros, valores de inscrição com o que está incluído, programação do dia em tabela e formulário de inscrição com escolha de percurso e tamanho de camiseta.",
"solution_code": """<main id="conteudo" tabindex="-1">
  <h1>Corrida Solidária do Parque</h1>
  <p>Corra ou caminhe e ajude a reformar a biblioteca do bairro.</p>
  <ul>
    <li>Data: <time datetime="2027-04-11">11 de abril de 2027</time></li>
    <li>Largada: <time datetime="2027-04-11T07:00">7h</time></li>
    <li>Local: <address>Parque Central, portão principal, Avenida das Árvores, 200</address></li>
  </ul>
  <section aria-labelledby="titulo-percursos">
    <h2 id="titulo-percursos">Percursos e valores</h2>
    <ul>
      <li><strong>5 km:</strong> R$ 60, inclui camiseta, número de peito e medalha</li>
      <li><strong>10 km:</strong> R$ 80, inclui camiseta, número de peito, medalha e chip de cronometragem</li>
      <li><strong>Caminhada 3 km:</strong> R$ 40, inclui camiseta e medalha</li>
    </ul>
  </section>
  <section aria-labelledby="titulo-programacao">
    <h2 id="titulo-programacao">Programação</h2>
    <table>
      <caption>Programação da Corrida Solidária, 11 de abril de 2027</caption>
      <thead>
        <tr>
          <th scope="col">Horário</th>
          <th scope="col">Atividade</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <th scope="row"><time datetime="2027-04-11T06:00">6h</time></th>
          <td>Retirada de kits e aquecimento</td>
        </tr>
        <tr>
          <th scope="row"><time datetime="2027-04-11T07:00">7h</time></th>
          <td>Largada dos 10 km</td>
        </tr>
        <tr>
          <th scope="row"><time datetime="2027-04-11T07:15">7h15</time></th>
          <td>Largada dos 5 km e da caminhada</td>
        </tr>
        <tr>
          <th scope="row"><time datetime="2027-04-11T09:30">9h30</time></th>
          <td>Premiação e encerramento</td>
        </tr>
      </tbody>
    </table>
  </section>
  <section aria-labelledby="titulo-inscricao">
    <h2 id="titulo-inscricao">Inscreva-se</h2>
    <form action="/inscricao-corrida" method="post">
      <label for="nome">Nome completo</label>
      <input id="nome" name="nome" type="text" autocomplete="name" required>
      <label for="email">E-mail</label>
      <input id="email" name="email" type="email" autocomplete="email" required>
      <fieldset>
        <legend>Percurso</legend>
        <label><input type="radio" name="percurso" value="5km"> 5 km</label>
        <label><input type="radio" name="percurso" value="10km"> 10 km</label>
        <label><input type="radio" name="percurso" value="caminhada"> Caminhada 3 km</label>
      </fieldset>
      <label for="camiseta">Tamanho da camiseta</label>
      <select id="camiseta" name="camiseta">
        <option>P</option>
        <option>M</option>
        <option>G</option>
        <option>GG</option>
      </select>
      <button type="submit">Confirmar inscrição na corrida</button>
    </form>
  </section>
</main>""",
"solution_explanation": "A página coloca data, largada e local em destaque com marcação semântica, percursos e valores em lista transparente, programação em tabela acessível e inscrição com escolhas reais de formulário. O critério de acerto é a pessoa decidir e se inscrever em poucos minutos, pelo celular ou pelo teclado, sem precisar perguntar nada à organização.",
"challenge": "Adicione à página do evento uma section de patrocinadores com logotipos descritos e uma contagem regressiva apenas em texto, atualizada manualmente, refletindo sobre por que uma contagem que muda a cada segundo pode atrapalhar leitores de tela.",
"common_error": "O erro mais comum é publicar o cartaz do evento como imagem única, com data, local e programação presos dentro da foto. Quem usa leitor de tela não sabe nem quando é o evento, e buscadores não indexam nada. Outro deslize é esconder preço e regras de meia-entrada. Para diagnosticar, desligue as imagens da página: se as informações essenciais sumirem, elas precisam virar texto HTML marcado semanticamente.",
"quiz": [
{"question": "Quais informações devem estar em destaque no topo da página do evento?", "answer": "Nome, data, horário e local, marcados com time e address.", "explanation": "São os dados que decidem a participação e precisam ser encontrados em segundos."},
{"question": "Como a programação de um evento de um dia deve ser marcada?", "answer": "Em tabela acessível com caption, cabeçalhos com scope e horários com time e datetime completo.", "explanation": "A tabela permite varrer horários e atividades com contexto para leitores de tela."},
{"question": "Por que perguntar sobre recursos de acessibilidade na inscrição?", "answer": "Para a organização preparar intérprete, audiodescrição ou acesso físico com antecedência.", "explanation": "A pergunta transforma acessibilidade em planejamento, não em improviso no dia."}],
"summary": "A página de evento destaca data, horário e local com marcação semântica, apresenta programação em tabela acessível, palestrantes em articles, ingressos transparentes e inscrição curta com pergunta de acessibilidade. Informação essencial sempre em texto, nunca presa em imagem.",
"next_bridge": "Encerramos o bloco de projetos. Na próxima aula, você vai entender como HTML e CSS trabalham juntos por meio das classes, preparando o terreno para a trilha de estilos."
},
{
"number": 66,
"title": "HTML e CSS trabalhando juntos: classes",
"objective": "Ao final desta aula, você saberá usar classes para ligar HTML e CSS, nomear classes pelo papel do elemento, reutilizar estilos em vários elementos e combinar múltiplas classes sem perder a semântica.",
"explanation": [
"HTML e CSS têm trabalhos diferentes e complementares: o HTML diz o que cada coisa é, um título, um parágrafo, um botão; o CSS diz como cada coisa se apresenta, cor, tamanho, espaçamento. A ponte entre os dois é, na maioria das vezes, o atributo class. Você marca elementos com nomes de classe no HTML e, na folha de estilos, escreve regras para esses nomes. Essa separação é o que permite trocar todo o visual de um site sem tocar no conteúdo, e manter o conteúdo legível mesmo sem estilo nenhum.",
"A classe pode ser reutilizada em quantos elementos forem necessários, e um mesmo elemento pode carregar várias classes ao mesmo tempo, separadas por espaço. Isso permite compor estilos como peças de montar: uma classe define o botão básico, outra define a variação de destaque, outra o tamanho grande. O segredo está na nomeação: classes devem descrever o papel ou o componente, como cartao, botao-primario ou aviso, e não a aparência momentânea, como texto-vermelho ou caixa-grande. Se amanhã o design mudar a cor, a classe botao-primario continua fazendo sentido; texto-vermelho vira mentira.",
"Também é importante não transformar classes em substituto da semântica. Um botão continua sendo button, um título continua sendo h2, mesmo com classes de estilo aplicadas. Usar div com classe titulo no lugar de h2 quebra a hierarquia de títulos e a navegação por leitores de tela, como você viu nas auditorias. A regra é simples: escolha primeiro o elemento pelo significado, depois adicione classes para o visual. Classe é roupa, elemento é corpo; trocar a roupa não deve mudar quem a pessoa é.",
"Na prática de projetos, equipes adotam convenções de nomeação para manter o CSS organizado, como nomes em minúsculas separados por hífen e prefixos por componente. Você não precisa decorar metodologias agora, mas vale criar o hábito de nomear com clareza e consistência desde o primeiro projeto. Quando o HTML está bem marcado e as classes têm nomes honestos, o CSS fica curto, previsível e fácil de manter, e outra pessoa consegue ler seu código e entender a página sem esforço."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Cards de cursos</title>
  <style>
    .cartao {
      border: 1px solid #ccc;
      border-radius: 8px;
      padding: 16px;
    }
    .cartao-destaque {
      border-color: #1a73e8;
      background: #eef4ff;
    }
    .botao {
      display: inline-block;
      padding: 10px 16px;
      border-radius: 6px;
      background: #eee;
      color: #111;
      text-decoration: none;
    }
    .botao-primario {
      background: #1a73e8;
      color: #fff;
    }
  </style>
</head>
<body>
  <main>
    <h1>Nossos cursos</h1>
    <article class="cartao cartao-destaque">
      <h2>HTML do Zero</h2>
      <p>Para quem está começando na web.</p>
      <a class="botao botao-primario" href="/cursos/html.html">Ver o curso de HTML</a>
    </article>
    <article class="cartao">
      <h2>CSS Essencial</h2>
      <p>Estilos, layout e responsividade.</p>
      <a class="botao" href="/cursos/css.html">Ver o curso de CSS</a>
    </article>
  </main>
</body>
</html>""",
"code_explanation": [
"`class=\"cartao\"` — marca os dois articles como cartões, reutilizando a mesma regra de borda e espaçamento.",
"`class=\"cartao cartao-destaque\"` — combina a base do cartão com a variação de destaque no primeiro curso.",
"`class=\"botao botao-primario\"` — compõe o botão básico com a cor principal apenas onde há ação de destaque.",
"`.cartao { ... }` no CSS — o ponto antes do nome indica que a regra vale para elementos com aquela classe.",
"`<article>` e `<h2>` mantidos — a semântica continua no elemento; a classe cuida só da apresentação."],
"example2_title": "Aplicando nos avisos de um sistema de biblioteca",
"example2_context": "Um sistema de biblioteca mostra avisos de sucesso, atenção e erro ao registrar devoluções. As classes compõem a base do aviso com a variação de cada tipo, sem depender só da cor.",
"code2": """<style>
  .aviso {
    border: 1px solid;
    border-radius: 6px;
    padding: 12px 16px;
  }
  .aviso-sucesso { background: #e6f4ea; border-color: #137333; }
  .aviso-atencao { background: #fef7e0; border-color: #b06000; }
  .aviso-erro { background: #fce8e6; border-color: #a50e0e; }
</style>

<p class="aviso aviso-sucesso">Devolução registrada. Obrigado!</p>
<p class="aviso aviso-atencao">Este livro vence em 2 dias.</p>
<p class="aviso aviso-erro">Não foi possível registrar: livro já devolvido.</p>""",
"example2_explanation": "Cada aviso combina a classe base, que define forma e espaçamento, com a variação do tipo, que define as cores. O texto continua dizendo claramente o que aconteceu, porque cor sozinha não comunica para todo mundo, como você aprendeu nos erros de formulário. Se o design mudar as cores amanhã, os nomes aviso-sucesso e aviso-erro continuam verdadeiros.",
"hands_on": [
"Crie o arquivo classes.html com três articles de produtos e um bloco style no head.",
"Defina a classe cartao com borda, cantos arredondados e espaçamento interno, e aplique nos três articles.",
"Crie a classe cartao-destaque e combine com cartao apenas no produto em promoção.",
"Defina botao e botao-primario e aplique nos links de compra, destacando só o principal.",
"Renomeie mentalmente uma classe para um nome de aparência, como caixa-azul, e perceba como ele envelhece mal; volte ao nome pelo papel.",
"Desative o CSS nas ferramentas do navegador e confirme que o conteúdo continua legível e estruturado sem estilo."],
"exercise": "Crie uma lista de três planos de assinatura usando articles com classe plano, destacando o plano recomendado com uma classe adicional. Cada plano tem nome em h2, preço e link de assinatura com classes de botão. Nomeie todas as classes pelo papel, nunca pela aparência.",
"solution_code": """<style>
  .plano {
    border: 1px solid #ccc;
    border-radius: 8px;
    padding: 16px;
  }
  .plano-recomendado {
    border-color: #1a73e8;
    background: #eef4ff;
  }
  .botao {
    display: inline-block;
    padding: 10px 16px;
    border-radius: 6px;
    background: #eee;
    color: #111;
    text-decoration: none;
  }
  .botao-primario { background: #1a73e8; color: #fff; }
</style>

<main>
  <h1>Planos de assinatura</h1>
  <article class="plano">
    <h2>Básico</h2>
    <p>R$ 19 por mês. Acesso aos cursos gravados.</p>
    <a class="botao" href="/assinar/basico.html">Assinar o plano Básico</a>
  </article>
  <article class="plano plano-recomendado">
    <h2>Completo</h2>
    <p>R$ 39 por mês. Cursos gravados, encontros ao vivo e certificado.</p>
    <p><strong>Recomendado</strong></p>
    <a class="botao botao-primario" href="/assinar/completo.html">Assinar o plano Completo</a>
  </article>
  <article class="plano">
    <h2>Equipes</h2>
    <p>R$ 99 por mês para até 5 pessoas.</p>
    <a class="botao" href="/assinar/equipes.html">Assinar o plano Equipes</a>
  </article>
</main>""",
"solution_explanation": "Os três planos compartilham a classe plano e o recomendado soma plano-recomendado, sem duplicar regras. O destaque também está em texto, com a palavra Recomendado, e não só na cor de fundo. O critério de acerto é mudar o visual de todos os cartões alterando uma única regra, e entender cada classe pelo nome sem abrir o CSS.",
"challenge": "Refatore uma página antiga sua trocando classes com nome de aparência por nomes de papel e agrupando regras repetidas em classes base combináveis. Anote quantas linhas de CSS você economizou.",
"common_error": "O erro mais comum é nomear classes pela aparência, como texto-vermelho, caixa-grande ou margem-20, e depois mudar o design e ficar com nomes mentirosos espalhados pelo código. Outro deslize é usar div com classe no lugar do elemento semântico correto. Para diagnosticar, leia só o HTML, sem o CSS: se os nomes das classes contam o que cada bloco é, e os elementos contam o significado, a separação está saudável.",
"quiz": [
{"question": "Qual é o papel do atributo class na relação entre HTML e CSS?", "answer": "Ele marca elementos com nomes que o CSS usa para aplicar regras de apresentação, sem alterar o significado do HTML.", "explanation": "HTML diz o que a coisa é; a classe liga esse elemento ao seu estilo."},
{"question": "Por que nomear classes pelo papel e não pela aparência?", "answer": "Porque a aparência muda com o design, e nomes como texto-vermelho viram mentira, enquanto botao-primario continua válido.", "explanation": "Nomes de papel envelhecem bem e tornam o código legível."},
{"question": "Um elemento pode ter várias classes? Para quê?", "answer": "Sim, separadas por espaço, para compor estilos como base mais variação, por exemplo cartao e cartao-destaque.", "explanation": "A composição evita duplicar regras e facilita a manutenção."}],
"summary": "Classes são a ponte entre HTML e CSS: reutilizáveis, combináveis e nomeadas pelo papel do elemento. A semântica continua nos elementos, e o visual fica nas regras de estilo. Com nomes honestos e consistentes, o código fica legível e fácil de evoluir.",
"next_bridge": "Na próxima aula, a ponte é com o JavaScript: como ids e atributos data-* permitem que scripts encontrem elementos e leiam informações guardadas no HTML."
},
{
"number": 67,
"title": "HTML e JavaScript: ids e data-* como ponte",
"objective": "Ao final desta aula, você saberá usar ids únicos para o JavaScript localizar elementos, guardar informações em atributos data-* e ler esses dados com dataset, mantendo o HTML válido e acessível.",
"explanation": [
"Se as classes ligam o HTML ao CSS, os ids e os atributos data-* ligam o HTML ao JavaScript. O id identifica um elemento único na página, como um CPF do elemento: não pode se repetir. É com ele que o script encontra, por exemplo, o botão que abre um menu ou o contador que precisa ser atualizado. Como o id também serve para âncoras, labels de formulário e aria-describedby, escolher nomes claros e únicos é uma responsabilidade compartilhada entre acessibilidade, navegação e programação.",
"Os atributos data-* permitem guardar informações extras no próprio elemento, sem inventar atributos inválidos. Você escreve data-produto-id, data-preco ou data-acao no HTML, e o JavaScript lê esses valores pela propriedade dataset, convertendo os hífens para o formato camelCase: data-produto-id vira dataset.produtoId. Isso é muito útil em listas de produtos, botões de ação em tabelas e componentes repetidos, porque cada elemento carrega os dados de que o script precisa, sem depender de textos visíveis que podem mudar.",
"Há limites importantes. Data-* guarda apenas textos, então números e booleanos precisam de conversão no script, e informações sensíveis nunca devem morar no HTML, porque qualquer pessoa pode ver o código-fonte. Também não vale esconder conteúdo essencial em data-*: se a informação importa para quem lê a página, ela deve estar visível ou acessível de forma semântica, não escondida em atributo para o script montar depois. O HTML deve funcionar como documento completo, e o JavaScript entra como melhoria, não como muleta.",
"Uma boa prática é pensar nos ganchos de JavaScript separadamente das classes de estilo. Classes cuidam do visual; ids e data-* cuidam do comportamento. Quando um botão precisa ser encontrado pelo script, um id descritivo ou um data-acao bem nomeado deixa a intenção clara para quem lê o código. Com essa separação, mudar o design não quebra o comportamento, e mudar o comportamento não exige reescrever o visual. É a mesma filosofia da aula anterior, aplicada à terceira camada da web."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Loja — produtos</title>
</head>
<body>
  <main>
    <h1>Produtos</h1>
    <p>Itens no carrinho: <span id="contador-carrinho">0</span></p>
    <article>
      <h2>Tênis Corrida Leve</h2>
      <p>R$ 349,90</p>
      <button type="button" data-acao="adicionar"
              data-produto-id="tenis-corrida" data-preco="349.90">
        Adicionar Tênis Corrida Leve ao carrinho
      </button>
    </article>
    <article>
      <h2>Meia de Corrida</h2>
      <p>R$ 39,90</p>
      <button type="button" data-acao="adicionar"
              data-produto-id="meia-corrida" data-preco="39.90">
        Adicionar Meia de Corrida ao carrinho
      </button>
    </article>
  </main>
  <script>
    const contador = document.getElementById('contador-carrinho');
    let totalItens = 0;

    document.querySelectorAll('[data-acao="adicionar"]').forEach(function (botao) {
      botao.addEventListener('click', function () {
        totalItens = totalItens + 1;
        contador.textContent = totalItens;
        console.log('Adicionado:', botao.dataset.produtoId, botao.dataset.preco);
      });
    });
  </script>
</body>
</html>""",
"code_explanation": [
"`id=\"contador-carrinho\"` — identifica de forma única o elemento que o script atualiza a cada clique.",
"`data-acao=\"adicionar\"` — marca todos os botões com o mesmo comportamento, para o script encontrá-los de uma vez.",
"`data-produto-id=\"tenis-corrida\"` — guarda a identidade do produto no próprio botão.",
"`botao.dataset.produtoId` — lê o atributo data-produto-id, com o hífen convertido para camelCase.",
"`document.getElementById('contador-carrinho')` — localiza o elemento pelo id único.",
"`querySelectorAll('[data-acao=\"adicionar\"]')` — seleciona todos os elementos com aquele atributo e valor."],
"example2_title": "Aplicando em abas de uma página de curso",
"example2_context": "A página de um curso tem abas de conteúdo, depoimentos e preço. Cada botão de aba guarda em data-* qual painel deve mostrar, e o script usa essa informação para alternar a exibição.",
"code2": """<div class="abas">
  <button type="button" data-aba="conteudo">Conteúdo</button>
  <button type="button" data-aba="depoimentos">Depoimentos</button>
  <button type="button" data-aba="preco">Preço</button>
</div>

<section id="painel-conteudo">
  <h2>Conteúdo do curso</h2>
  <p>Três módulos com projetos práticos.</p>
</section>
<section id="painel-depoimentos" hidden>
  <h2>Depoimentos</h2>
  <p>O que os alunos dizem sobre o curso.</p>
</section>
<section id="painel-preco" hidden>
  <h2>Preço</h2>
  <p>R$ 497 ou 6 vezes de R$ 89.</p>
</section>

<script>
  document.querySelectorAll('[data-aba]').forEach(function (botao) {
    botao.addEventListener('click', function () {
      document.querySelectorAll('section[id^="painel-"]').forEach(function (painel) {
        painel.hidden = true;
      });
      const alvo = document.getElementById('painel-' + botao.dataset.aba);
      alvo.hidden = false;
    });
  });
</script>""",
"example2_explanation": "Cada botão declara em data-aba o nome do painel correspondente, e o script monta o id do alvo a partir desse valor. Os painéis começam com hidden, exceto o primeiro, e o script alterna a visibilidade. Repare que o conteúdo existe no HTML desde o início; o JavaScript apenas controla o que aparece, sem precisar inventar o texto.",
"hands_on": [
"Crie o arquivo ponte-js.html com uma lista de três produtos, cada um com botão de adicionar e um contador no topo.",
"Dê ao contador um id único e descritivo e confira que ele não se repete na página.",
"Adicione data-acao, data-produto-id e data-preco em cada botão, com valores diferentes por produto.",
"Escreva o script que seleciona os botões pelo data-acao e, a cada clique, soma o contador e mostra os dados no console.",
"Abra a página, clique nos botões e confira o contador e as mensagens do console com produtoId e preco.",
"Altere o preço visível de um produto sem mudar o data-preco e reflita sobre o risco de os dois valores divergirem."],
"exercise": "Crie uma galeria de três fotos em que cada miniatura é um botão com data-foto e data-legenda. Ao clicar, um parágrafo identificado por id mostra a legenda da foto escolhida e uma imagem principal troca o src conforme o data-foto. O conteúdo inicial deve fazer sentido mesmo sem JavaScript.",
"solution_code": """<main>
  <h1>Galeria da viagem</h1>
  <figure>
    <img id="foto-principal" src="praia.jpg" alt="Praia de areia branca com mar azul">
    <figcaption id="legenda-principal">Praia do Farol, no primeiro dia de viagem.</figcaption>
  </figure>
  <div>
    <button type="button" data-foto="praia.jpg"
            data-legenda="Praia do Farol, no primeiro dia de viagem."
            data-alt="Praia de areia branca com mar azul">Foto da praia</button>
    <button type="button" data-foto="montanha.jpg"
            data-legenda="Vista do mirante ao entardecer."
            data-alt="Montanhas verdes sob céu alaranjado">Foto da montanha</button>
    <button type="button" data-foto="cidade.jpg"
            data-legenda="Centro histórico à noite."
            data-alt="Rua de pedra com casarões iluminados">Foto da cidade</button>
  </div>
</main>
<script>
  const foto = document.getElementById('foto-principal');
  const legenda = document.getElementById('legenda-principal');

  document.querySelectorAll('[data-foto]').forEach(function (botao) {
    botao.addEventListener('click', function () {
      foto.src = botao.dataset.foto;
      foto.alt = botao.dataset.alt;
      legenda.textContent = botao.dataset.legenda;
    });
  });
</script>""",
"solution_explanation": "Cada botão carrega nos data-* tudo o que o script precisa: arquivo, legenda e texto alternativo da foto. Os ids identificam a imagem e a legenda que serão atualizadas. O critério de acerto é trocar foto, alt e legenda juntos a cada clique, mantendo a página coerente para quem enxerga e para quem usa leitor de tela, e exibir a primeira foto mesmo sem JavaScript.",
"challenge": "Adicione aos botões da loja um data-estoque e faça o script desativar o botão e mudar seu texto quando o estoque for zero, refletindo sobre por que essa informação também deveria estar visível no HTML desde o carregamento.",
"common_error": "O erro mais comum é repetir o mesmo id em vários elementos, esperando que o script encontre todos, quando na verdade ele encontra só o primeiro e o restante fica sem comportamento. Outro deslize é guardar informação sensível ou conteúdo essencial apenas em data-*. Para diagnosticar, procure ids duplicados no código e pergunte se a página continua fazendo sentido com o JavaScript desligado; se não fizer, o HTML está incompleto.",
"quiz": [
{"question": "Qual a diferença entre id e class quanto à repetição?", "answer": "O id deve ser único na página; a class pode se repetir em muitos elementos.", "explanation": "Por isso o id serve para localizar um elemento específico e a class, para grupos."},
{"question": "Como o JavaScript lê o atributo data-produto-id?", "answer": "Pela propriedade dataset.produtoId, com o hífen convertido para camelCase.", "explanation": "Todos os atributos data-* ficam disponíveis em dataset com essa conversão de nome."},
{"question": "O que nunca deve ser guardado em atributos data-*?", "answer": "Informações sensíveis, porque qualquer pessoa pode ver o código-fonte da página.", "explanation": "Data-* é visível no HTML; segredos pertencem ao servidor, nunca ao documento."}],
"summary": "Ids únicos localizam elementos para o JavaScript, e atributos data-* guardam informações que o script lê via dataset. Separar ganchos de comportamento das classes de estilo mantém as camadas independentes. E o HTML deve continuar completo e compreensível mesmo sem script.",
"next_bridge": "Na próxima aula, você conhecerá o elemento template: como guardar trechos de HTML prontos para serem clonados pelo JavaScript quando necessário."
},
{
"number": 68,
"title": "O elemento template",
"objective": "Ao final desta aula, você saberá usar o elemento template para guardar trechos de HTML inertes, cloná-los com JavaScript e preenchê-los com dados, entendendo quando essa técnica vale a pena.",
"explanation": [
"Imagine uma lista de produtos que cresce conforme os dados chegam de um servidor: cada item tem a mesma estrutura, imagem, nome, preço e botão. Escrever essa estrutura em JavaScript, montando elementos um a um ou concatenando textos, é trabalhoso e propenso a erros. O elemento template resolve isso permitindo escrever o modelo do item em HTML de verdade, dentro da página, mas de forma inerte: o navegador não exibe seu conteúdo, não carrega suas imagens e não executa seus scripts até que o JavaScript o clone e o insira no documento.",
"O uso segue três passos. Primeiro, você declara o template com um id e o HTML modelo dentro, usando textos de exemplo ou espaços marcados por classes e data-*. Segundo, o script acessa o conteúdo do template e faz uma cópia profunda com cloneNode. Terceiro, preenche os dados reais nos lugares certos e adiciona a cópia à página. Cada item da lista nasce do mesmo molde, garantindo estrutura consistente e semântica correta em todos eles, o que também ajuda a acessibilidade.",
"O template brilha quando há muitos itens repetidos gerados por dados: resultados de busca, comentários, notificações, linhas de uma tabela. Ele mantém o HTML legível no documento, em vez de escondido em textos dentro do script, e facilita a manutenção, porque mudar a estrutura do item é editar HTML, não caçar concatenação em JavaScript. Também é a base de componentes reutilizáveis e prepara o terreno para os Web Components da próxima aula, que empacotam template, estilo e comportamento juntos.",
"Há cuidados importantes. Conteúdo dentro de template não é exibido nem anunciado por leitores de tela enquanto não for clonado, então nada essencial deve morar só ali se a página precisar funcionar sem JavaScript. Também é preciso preencher os dados com textContent, e não com innerHTML usando textos vindos do usuário, para evitar injeção de código malicioso. E lembre que ids dentro do template serão duplicados a cada clone; por isso, dentro do molde, prefira classes e data-* para localizar os pontos de preenchimento."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Comentários</title>
</head>
<body>
  <main>
    <h1>Comentários do artigo</h1>
    <ul id="lista-comentarios"></ul>
  </main>

  <template id="modelo-comentario">
    <li class="comentario">
      <p><strong class="autor"></strong> ·
      <time class="data"></time></p>
      <p class="texto"></p>
    </li>
  </template>

  <script>
    const comentarios = [
      { autor: 'Ana Ribeiro', data: '16/12/2026', texto: 'Ótimo artigo, ajudou muito!' },
      { autor: 'Carlos Mendes', data: '16/12/2026', texto: 'Testei aqui e funcionou.' }
    ];

    const modelo = document.getElementById('modelo-comentario');
    const lista = document.getElementById('lista-comentarios');

    comentarios.forEach(function (comentario) {
      const item = modelo.content.cloneNode(true);
      item.querySelector('.autor').textContent = comentario.autor;
      item.querySelector('.data').textContent = comentario.data;
      item.querySelector('.texto').textContent = comentario.texto;
      lista.appendChild(item);
    });
  </script>
</body>
</html>""",
"code_explanation": [
"`<template id=\"modelo-comentario\">` — guarda o molde do comentário de forma inerte, sem aparecer na página.",
"`<li class=\"comentario\">` dentro do template — estrutura semântica do item, com classes marcando os pontos de preenchimento.",
"`modelo.content.cloneNode(true)` — faz uma cópia profunda do molde para cada comentário real.",
"`item.querySelector('.autor').textContent = ...` — preenche os dados com textContent, de forma segura contra injeção.",
"`lista.appendChild(item)` — insere o clone preenchido na lista visível da página."],
"example2_title": "Aplicando numa lista de produtos de uma papelaria",
"example2_context": "Uma papelaria exibe produtos vindos de um catálogo. Cada cartão tem nome, preço e botão de compra com data-*; o template garante que todos os cartões nasçam iguais.",
"code2": """<section aria-labelledby="titulo-produtos">
  <h2 id="titulo-produtos">Produtos em destaque</h2>
  <div id="grade-produtos"></div>
</section>

<template id="modelo-produto">
  <article class="cartao">
    <h3 class="nome"></h3>
    <p class="preco"></p>
    <button type="button" class="comprar">Adicionar ao carrinho</button>
  </article>
</template>

<script>
  const produtos = [
    { id: 'caderno-pautado', nome: 'Caderno pautado 200 folhas', preco: 'R$ 24,90' },
    { id: 'caneta-azul', nome: 'Caneta esferográfica azul', preco: 'R$ 4,50' }
  ];

  const modeloProduto = document.getElementById('modelo-produto');
  const grade = document.getElementById('grade-produtos');

  produtos.forEach(function (produto) {
    const cartao = modeloProduto.content.cloneNode(true);
    cartao.querySelector('.nome').textContent = produto.nome;
    cartao.querySelector('.preco').textContent = produto.preco;
    const botao = cartao.querySelector('.comprar');
    botao.dataset.produtoId = produto.id;
    botao.textContent = 'Adicionar ' + produto.nome + ' ao carrinho';
    grade.appendChild(cartao);
  });
</script>""",
"example2_explanation": "O cartão nasce do template e recebe nome, preço e identificação do produto. Repare que o texto do botão é personalizado com o nome do produto, para fazer sentido fora de contexto, e o data-produto-id conecta o botão ao comportamento de compra da aula anterior. Sem template, essa estrutura teria de ser montada em JavaScript, mais longa e difícil de revisar.",
"hands_on": [
"Crie o arquivo template.html com uma lista vazia identificada por id e um template com o molde de um item de tarefa.",
"No molde, use classes para marcar título e descrição, sem nenhum id interno.",
"Escreva um array com três tarefas e o script que clona o template, preenche os dados e adiciona cada item à lista.",
"Abra a página e confira os três itens exibidos; inspecione o código e observe que o template continua inerte no documento.",
"Adicione uma quarta tarefa apenas no array de dados e recarregue, confirmando que o novo item surge sem tocar no HTML.",
"Desligue o JavaScript nas ferramentas do navegador e observe que a lista fica vazia, refletindo sobre quando isso é aceitável."],
"exercise": "Crie uma página de avisos de uma escola usando template: cada aviso tem título, data e texto. Alimente a lista com pelo menos quatro avisos vindos de um array em JavaScript, preenchendo os campos com textContent e mantendo a estrutura semântica de lista.",
"solution_code": """<main>
  <h1>Avisos da escola</h1>
  <ul id="lista-avisos"></ul>
</main>

<template id="modelo-aviso">
  <li class="aviso">
    <h2 class="titulo"></h2>
    <p><time class="data"></time></p>
    <p class="texto"></p>
  </li>
</template>

<script>
  const avisos = [
    { titulo: 'Reunião de pais', data: '20/12/2026', texto: 'Às 19h, no auditório.' },
    { titulo: 'Férias de verão', data: '23/12/2026', texto: 'Retornamos em 2 de fevereiro.' },
    { titulo: 'Biblioteca aberta', data: '05/01/2027', texto: 'Empréstimos durante as férias, das 9h às 12h.' },
    { titulo: 'Matrículas 2027', data: '12/01/2027', texto: 'Documentos necessários na secretaria.' }
  ];

  const modelo = document.getElementById('modelo-aviso');
  const lista = document.getElementById('lista-avisos');

  avisos.forEach(function (aviso) {
    const item = modelo.content.cloneNode(true);
    item.querySelector('.titulo').textContent = aviso.titulo;
    item.querySelector('.data').textContent = aviso.data;
    item.querySelector('.texto').textContent = aviso.texto;
    lista.appendChild(item);
  });
</script>""",
"solution_explanation": "O molde define a estrutura de cada aviso uma única vez, e o script clona e preenche para cada item do array. Classes marcam os pontos de preenchimento, sem ids duplicados. O critério de acerto é adicionar um quinto aviso mexendo só nos dados, e todos os itens manterem exatamente a mesma estrutura semântica.",
"challenge": "Combine template com data-* para criar uma lista de cursos em que cada cartão tem botão de inscrição identificado pelo curso, e mostre no console qual curso foi clicado, reutilizando a técnica da aula 67.",
"common_error": "O erro mais comum é colocar ids dentro do template e, após vários clones, ter ids duplicados pela página, quebrando âncoras e seleções. Outro deslize é preencher dados do usuário com innerHTML, abrindo brecha para injeção de código. Para diagnosticar, inspecione os itens gerados procurando ids repetidos e revise o script: preenchimento de texto deve usar textContent, e pontos de localização dentro do molde devem ser classes.",
"quiz": [
{"question": "O que acontece com o conteúdo de um template antes de ser clonado?", "answer": "Ele fica inerte: não é exibido, não carrega imagens e não é anunciado por leitores de tela.", "explanation": "O conteúdo só ganha vida quando o JavaScript clona e insere a cópia no documento."},
{"question": "Por que usar classes, e não ids, dentro do molde do template?", "answer": "Porque cada clone duplicaria os ids, e ids devem ser únicos na página.", "explanation": "Classes localizam os pontos de preenchimento sem quebrar a unicidade dos ids."},
{"question": "Por que preencher os dados com textContent em vez de innerHTML?", "answer": "Porque textContent trata o valor como texto puro, evitando injeção de código malicioso vindo dos dados.", "explanation": "É a forma segura de exibir conteúdo que pode vir de usuários."}],
"summary": "O template guarda moldes de HTML inertes que o JavaScript clona, preenche com textContent e insere na página. Ele mantém estruturas repetidas consistentes e legíveis, sem montar HTML em textos no script. É a base para listas dinâmicas e para os componentes da próxima aula.",
"next_bridge": "Na próxima aula, você dará o passo seguinte: Web Components, que empacotam template, estilo e comportamento em elementos personalizados reutilizáveis."
},
{
"number": 69,
"title": "Web Components: uma introdução",
"objective": "Ao final desta aula, você saberá o que são Web Components, criará um elemento personalizado simples com template e Shadow DOM e entenderá quando essa tecnologia vale a pena em um projeto.",
"explanation": [
"À medida que um site cresce, certos blocos se repetem em muitas páginas: o cartão de produto, o aviso, o cabeçalho. Copiar e colar o HTML de cada um gera inconsistência e manutenção difícil. Web Components são a resposta nativa do navegador para esse problema: um conjunto de tecnologias que permite criar elementos HTML personalizados, com nome próprio, que encapsulam estrutura, estilo e comportamento. Em vez de repetir dez linhas de marcação, você escreve uma tag sua, como cartao-curso, e o navegador sabe como ela deve se apresentar.",
"Três peças formam um Web Component. A primeira é o elemento personalizado, registrado com customElements.define, sempre com hífen no nome para não colidir com elementos futuros do HTML. A segunda é o template, que você conheceu na aula anterior, guardando a estrutura interna. A terceira é o Shadow DOM, uma árvore interna isolada: os estilos de fora não vazam para dentro do componente, e os estilos de dentro não vazam para a página. Esse encapsulamento é o que permite reutilizar o componente em qualquer página sem medo de conflitos de CSS.",
"Na prática, você define uma classe JavaScript que estende HTMLElement, monta o conteúdo interno no construtor ou no método connectedCallback e registra a tag. Atributos do elemento, como titulo ou preco, podem ser lidos para personalizar cada instância, e o elemento slot permite que conteúdo escrito dentro da tag apareça em um lugar definido do molde. O resultado é um componente que se usa como qualquer elemento HTML, mas carrega sua própria lógica de apresentação.",
"Nem tudo precisa virar Web Component. Para blocos simples e únicos, HTML comum com classes resolve com menos código. O ganho aparece quando o mesmo componente se repete muito, precisa de comportamento próprio ou será compartilhado entre páginas e equipes. Também é preciso cuidar da acessibilidade: o conteúdo dentro do Shadow DOM continua precisando de semântica, foco visível e textos alternativos. Componente bem feito é invisível como tecnologia e óbvio como interface; quem usa a página nem percebe que aquela tag foi inventada por você."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Componente de aviso</title>
</head>
<body>
  <main>
    <h1>Avisos da escola</h1>
    <aviso-escola tipo="sucesso" titulo="Matrículas abertas">
      As matrículas para 2027 já começaram na secretaria.
    </aviso-escola>
    <aviso-escola tipo="atencao" titulo="Reunião de pais">
      Sexta-feira, às 19h, no auditório.
    </aviso-escola>
  </main>

  <template id="modelo-aviso">
    <style>
      .caixa {
        border: 1px solid #888;
        border-radius: 8px;
        padding: 12px 16px;
        margin-bottom: 12px;
        font-family: sans-serif;
      }
      .sucesso { background: #e6f4ea; }
      .atencao { background: #fef7e0; }
      h2 { margin: 0 0 8px; font-size: 1.1rem; }
    </style>
    <div class="caixa">
      <h2></h2>
      <p><slot></slot></p>
    </div>
  </template>

  <script>
    class AvisoEscola extends HTMLElement {
      connectedCallback() {
        const modelo = document.getElementById('modelo-aviso');
        const conteudo = modelo.content.cloneNode(true);
        const caixa = conteudo.querySelector('.caixa');
        caixa.classList.add(this.getAttribute('tipo') || 'sucesso');
        conteudo.querySelector('h2').textContent = this.getAttribute('titulo');
        this.attachShadow({ mode: 'open' }).appendChild(conteudo);
      }
    }
    customElements.define('aviso-escola', AvisoEscola);
  </script>
</body>
</html>""",
"code_explanation": [
"`<aviso-escola tipo=\"sucesso\" titulo=\"...\">` — elemento personalizado usado como tag comum, com atributos que personalizam cada instância.",
"`<template id=\"modelo-aviso\">` — molde com estrutura e estilo internos do componente.",
"`<slot></slot>` — ponto onde o conteúdo escrito dentro da tag aparece na apresentação final.",
"`class AvisoEscola extends HTMLElement` — classe que define o comportamento do novo elemento.",
"`attachShadow({ mode: 'open' })` — cria o Shadow DOM que isola estrutura e estilos do componente.",
"`customElements.define('aviso-escola', AvisoEscola)` — registra a tag no navegador; o hífen no nome é obrigatório."],
"example2_title": "Aplicando num cartão de produto reutilizável",
"example2_context": "Uma loja repete o cartão de produto em dezenas de páginas. Transformar o cartão em componente permite escrever uma tag curta com nome e preço, e mudar o visual em um único lugar.",
"code2": """<cartao-produto nome="Caderno pautado" preco="R$ 24,90"></cartao-produto>
<cartao-produto nome="Caneta azul" preco="R$ 4,50"></cartao-produto>

<template id="modelo-cartao">
  <style>
    .cartao {
      border: 1px solid #ccc;
      border-radius: 8px;
      padding: 16px;
      font-family: sans-serif;
    }
    .preco { font-weight: bold; }
  </style>
  <article class="cartao">
    <h3 class="nome"></h3>
    <p class="preco"></p>
    <button type="button">Adicionar ao carrinho</button>
  </article>
</template>

<script>
  class CartaoProduto extends HTMLElement {
    connectedCallback() {
      const modelo = document.getElementById('modelo-cartao');
      const conteudo = modelo.content.cloneNode(true);
      conteudo.querySelector('.nome').textContent = this.getAttribute('nome');
      conteudo.querySelector('.preco').textContent = this.getAttribute('preco');
      const botao = conteudo.querySelector('button');
      botao.textContent = 'Adicionar ' + this.getAttribute('nome') + ' ao carrinho';
      this.attachShadow({ mode: 'open' }).appendChild(conteudo);
    }
  }
  customElements.define('cartao-produto', CartaoProduto);
</script>""",
"example2_explanation": "Cada produto vira uma única tag com atributos, e a estrutura completa mora no template do componente. O botão ganha texto personalizado com o nome do produto, mantendo a acessibilidade. Se a loja mudar o visual do cartão, altera um template só, e todas as páginas que usam a tag são atualizadas de uma vez.",
"hands_on": [
"Crie o arquivo componente.html com um template de aviso contendo estilo interno, título e slot.",
"Defina a classe do componente estendendo HTMLElement e registre a tag com hífen usando customElements.define.",
"Use o componente três vezes na página, com tipos e títulos diferentes, e confira a apresentação de cada um.",
"Altere uma cor no estilo interno do template e observe que todos os avisos mudam juntos.",
"Tente aplicar um CSS da página tentando mudar o título interno do componente e perceba o isolamento do Shadow DOM.",
"Inspecione o elemento nas ferramentas do navegador e localize a árvore interna do componente."],
"exercise": "Crie um componente chamado cartao-curso que receba os atributos nome, carga e preco e exiba essas informações em um cartão com link de inscrição. Use o componente para três cursos diferentes na mesma página, mantendo semântica e texto de link descritivo.",
"solution_code": """<cartao-curso nome="HTML do Zero" carga="30 horas" preco="R$ 497"></cartao-curso>
<cartao-curso nome="CSS Essencial" carga="40 horas" preco="R$ 597"></cartao-curso>
<cartao-curso nome="JavaScript na Prática" carga="50 horas" preco="R$ 697"></cartao-curso>

<template id="modelo-curso">
  <style>
    .cartao {
      border: 1px solid #ccc;
      border-radius: 8px;
      padding: 16px;
      margin-bottom: 12px;
      font-family: sans-serif;
    }
  </style>
  <article class="cartao">
    <h3 class="nome"></h3>
    <p>Carga horária: <span class="carga"></span></p>
    <p>Investimento: <strong class="preco"></strong></p>
    <a class="inscrever" href="/inscricao.html">Inscrever-se</a>
  </article>
</template>

<script>
  class CartaoCurso extends HTMLElement {
    connectedCallback() {
      const modelo = document.getElementById('modelo-curso');
      const conteudo = modelo.content.cloneNode(true);
      const nome = this.getAttribute('nome');
      conteudo.querySelector('.nome').textContent = nome;
      conteudo.querySelector('.carga').textContent = this.getAttribute('carga');
      conteudo.querySelector('.preco').textContent = this.getAttribute('preco');
      conteudo.querySelector('.inscrever').textContent = 'Inscrever-se em ' + nome;
      this.attachShadow({ mode: 'open' }).appendChild(conteudo);
    }
  }
  customElements.define('cartao-curso', CartaoCurso);
</script>""",
"solution_explanation": "O componente encapsula estrutura e estilo, recebe os dados por atributos e personaliza até o texto do link de inscrição. O critério de acerto é usar a tag três vezes com dados diferentes e ver três cartões consistentes, alterando o visual de todos a partir do template único.",
"challenge": "Adicione ao componente de aviso um botão de fechar que esconde o aviso ao ser clicado, com texto acessível, e reflita sobre como o foco deve se comportar depois que o aviso some.",
"common_error": "O erro mais comum é esquecer o hífen no nome da tag personalizada, o que faz o registro falhar silenciosamente e o componente nunca aparecer. Outro deslize é tentar estilizar o interior do componente com CSS da página, ignorando o isolamento do Shadow DOM. Para diagnosticar, confira o console em busca de erros de registro e inspecione se a árvore interna foi criada; se a tag aparece vazia, provavelmente o define não executou ou o nome está inválido.",
"quiz": [
{"question": "Quais são as três peças de um Web Component?", "answer": "Elemento personalizado registrado, template com a estrutura e Shadow DOM que isola estilo e marcação.", "explanation": "Juntas, elas permitem criar tags próprias reutilizáveis e encapsuladas."},
{"question": "Por que o nome da tag personalizada precisa ter hífen?", "answer": "Para não colidir com elementos atuais ou futuros do HTML padrão.", "explanation": "O hífen é a marca que distingue elementos personalizados dos nativos."},
{"question": "Para que serve o elemento slot dentro do template?", "answer": "Para indicar onde o conteúdo escrito dentro da tag personalizada deve aparecer.", "explanation": "Ele conecta o conteúdo de quem usa o componente com o molde interno."}],
"summary": "Web Components permitem criar tags próprias que encapsulam template, estilo e comportamento, com Shadow DOM isolando o interior. São ideais para blocos repetidos em muitas páginas, mas não substituem HTML simples onde ele basta. Acessibilidade continua obrigatória dentro do componente.",
"next_bridge": "Na próxima aula, o foco muda para os buscadores: dados estruturados com JSON-LD, que ajudam o Google a entender eventos, produtos e receitas da sua página."
},
{
"number": 70,
"title": "Dados estruturados com JSON-LD",
"objective": "Ao final desta aula, você saberá adicionar dados estruturados em JSON-LD a uma página, descrevendo eventos, produtos e artigos no vocabulário do schema.org, sem alterar o conteúdo visível.",
"explanation": [
"Buscadores leem o texto da página, mas nem sempre entendem o que cada informação significa: uma data pode ser de publicação, de um evento ou de validade de uma promoção. Dados estruturados são uma forma de declarar essas informações de maneira explícita e padronizada, para que máquinas interpretem sem adivinhar. O formato mais recomendado hoje é o JSON-LD: um bloco de dados em JSON, dentro de uma tag script especial, que descreve o conteúdo da página usando o vocabulário do schema.org, um dicionário comum aceito pelos principais buscadores.",
"O bloco JSON-LD fica no head ou no body e não aparece visualmente para o visitante. Nele, você declara o tipo da coisa descrita, como Event, Product, Article ou Recipe, e suas propriedades: nome, data de início, local, preço, autor. Com essas informações, buscadores podem exibir resultados enriquecidos, como a data e o local do evento direto na busca, estrelas de avaliação do produto ou o tempo de preparo da receita. Não é garantia de destaque, mas é a condição para concorrer a ele.",
"A regra de ouro é que os dados estruturados devem refletir fielmente o conteúdo visível da página. Declarar um preço no JSON-LD diferente do preço exibido, ou avaliações que não existem na página, é considerado manipulação e pode gerar punição nos resultados. Pense no JSON-LD como uma legenda oficial do que já está na página: ele traduz para máquinas o que pessoas já veem. Se a informação não está visível, ela não deve estar no bloco de dados.",
"Na prática, você escolhe o tipo adequado, preenche as propriedades obrigatórias e recomendadas e valida o resultado com as ferramentas de teste dos buscadores, que apontam erros de sintaxe e campos faltantes. Comece pelos tipos mais comuns dos seus projetos: Article para o artigo da aula 56, Product para a página de produto da aula 62 e Event para a página de evento da aula 65. Com esse cuidado, suas páginas passam a falar duas línguas: a das pessoas e a das máquinas."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Feira de Tecnologia do Bairro — 24 de janeiro de 2027</title>
  <meta name="description" content="Um dia de oficinas e palestras de tecnologia para a comunidade, com entrada gratuita.">
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Event",
    "name": "Feira de Tecnologia do Bairro",
    "startDate": "2027-01-24T09:00-03:00",
    "endDate": "2027-01-24T17:00-03:00",
    "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
    "location": {
      "@type": "Place",
      "name": "Centro Comunitário Central",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "Rua das Palmeiras, 500",
        "addressLocality": "São Paulo",
        "addressRegion": "SP",
        "addressCountry": "BR"
      }
    },
    "description": "Oficinas, palestras e demonstrações de tecnologia para toda a comunidade.",
    "offers": {
      "@type": "Offer",
      "price": "0",
      "priceCurrency": "BRL",
      "availability": "https://schema.org/InStock"
    },
    "organizer": {
      "@type": "Organization",
      "name": "Associação Comunitária Central"
    }
  }
  </script>
</head>
<body>
  <main>
    <h1>Feira de Tecnologia do Bairro</h1>
    <p>Data: <time datetime="2027-01-24">24 de janeiro de 2027</time>,
    das 9h às 17h, no Centro Comunitário Central. Entrada gratuita.</p>
  </main>
</body>
</html>""",
"code_explanation": [
"`<script type=\"application/ld+json\">` — bloco de dados estruturados; o type indica que não é JavaScript executável.",
"`\"@context\": \"https://schema.org\"` — declara o vocabulário usado para descrever o conteúdo.",
"`\"@type\": \"Event\"` — informa que a página descreve um evento.",
"`\"startDate\": \"2027-01-24T09:00-03:00\"` — data e hora de início com fuso, no formato que as máquinas esperam.",
"`\"location\"` com Place e PostalAddress — local e endereço estruturados, espelhando o texto visível.",
"`\"offers\"` com preço 0 e moeda BRL — declara a gratuidade de forma explícita para os buscadores."],
"example2_title": "Aplicando na página de um produto com avaliações",
"example2_context": "A loja quer que o tênis apareça na busca com preço e estrelas de avaliação. O JSON-LD de Product declara preço, disponibilidade e a nota média que já está visível na página.",
"code2": """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Tênis Corrida Leve",
  "description": "Tênis de corrida leve e respirável, do 34 ao 44.",
  "image": "https://exemplo.com/imagens/tenis-azul.jpg",
  "offers": {
    "@type": "Offer",
    "priceCurrency": "BRL",
    "price": "349.90",
    "availability": "https://schema.org/InStock",
    "url": "https://exemplo.com/tenis-corrida-leve.html"
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.5",
    "reviewCount": "128"
  }
}
</script>""",
"example2_explanation": "O bloco declara nome, descrição, imagem, oferta com preço e disponibilidade e a avaliação média com quantidade de opiniões. Todos esses dados precisam existir visíveis na página do produto, como você construiu na aula 62. Com isso, o buscador pode mostrar preço e estrelas já no resultado da busca, aumentando a chance de clique.",
"hands_on": [
"Pegue a página de evento da aula 65 e adicione no head um bloco JSON-LD do tipo Event.",
"Preencha nome, datas de início e fim com fuso, local com endereço estruturado e organizador.",
"Confira se cada dado do bloco corresponde exatamente ao texto visível da página.",
"Valide o JSON colando o bloco em um validador de JSON ou na ferramenta de teste de resultados avançados do buscador.",
"Adicione um segundo bloco, agora do tipo Article, à página de artigo da aula 56, com título, autor e data de publicação.",
"Quebre propositalmente uma vírgula do JSON, valide de novo e observe como a ferramenta aponta o erro; depois corrija."],
"exercise": "Adicione dados estruturados à página de produto que você criou na aula 62, usando o tipo Product com oferta e avaliação média. Garanta que preço, disponibilidade e nota sejam idênticos aos exibidos na página e valide a sintaxe do JSON.",
"solution_code": """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Mochila Urbana para Notebook 15 polegadas",
  "description": "Mochila de 20 litros com compartimento acolchoado para notebook e tecido repelente à água.",
  "image": "https://exemplo.com/imagens/mochila-cinza.jpg",
  "offers": {
    "@type": "Offer",
    "priceCurrency": "BRL",
    "price": "229.90",
    "availability": "https://schema.org/InStock",
    "url": "https://exemplo.com/mochila-urbana.html"
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.5",
    "reviewCount": "86"
  }
}
</script>""",
"solution_explanation": "O bloco descreve o produto com os mesmos nome, preço e avaliação exibidos na página, usando os tipos Product, Offer e AggregateRating do schema.org. O critério de acerto é o JSON ser válido, sem vírgulas sobrando, e nenhum dado divergir do conteúdo visível. Divergência entre bloco e página é o erro que mais gera problema com buscadores.",
"challenge": "Adicione dados estruturados de Recipe à página da receita de bolo de cenoura da aula 56, com tempo de preparo, ingredientes e instruções resumidas, espelhando o conteúdo visível.",
"common_error": "O erro mais comum é declarar no JSON-LD informações que não estão na página, como avaliações inventadas ou preço menor que o exibido, na esperança de aparecer melhor na busca. Buscadores comparam os dados com o conteúdo visível e podem ignorar o bloco ou penalizar o site. Outro deslize é JSON inválido por vírgula sobrando. Para diagnosticar, valide a sintaxe e confira campo a campo se tudo o que está no bloco pode ser lido por um visitante da página.",
"quiz": [
{"question": "O que é JSON-LD?", "answer": "Um formato de dados estruturados em JSON, dentro de uma tag script especial, que descreve o conteúdo da página para máquinas.", "explanation": "Ele usa o vocabulário do schema.org e não aparece visualmente para o visitante."},
{"question": "Qual é a regra de ouro dos dados estruturados?", "answer": "Eles devem refletir fielmente o conteúdo visível da página.", "explanation": "Declarar preços ou avaliações que não existem na página é manipulação e pode gerar punição."},
{"question": "Para que servem os dados estruturados na busca?", "answer": "Para permitir resultados enriquecidos, como preço, estrelas, data e local exibidos já no resultado.", "explanation": "Não garantem destaque, mas são a condição para concorrer a ele."}],
"summary": "Dados estruturados em JSON-LD traduzem o conteúdo da página para a linguagem dos buscadores, usando tipos do schema.org como Event, Product e Article. O bloco deve espelhar o que está visível e ter sintaxe válida. Bem feito, ele abre a porta para resultados enriquecidos na busca.",
"next_bridge": "Na próxima aula, você verá a forma alternativa de dados estruturados: os microdados, que marcam as informações direto nos elementos visíveis da página."
},
{
"number": 71,
"title": "Microdados e schema.org",
"objective": "Ao final desta aula, você saberá marcar dados estruturados com microdados usando itemscope, itemtype e itemprop, e comparará essa abordagem com o JSON-LD para escolher a melhor em cada projeto.",
"explanation": [
"Na aula anterior, os dados estruturados moravam em um bloco JSON-LD separado do conteúdo. Os microdados fazem o caminho inverso: eles anotam os próprios elementos visíveis da página com atributos especiais, dizendo aos buscadores o que cada trecho significa. O vocabulário é o mesmo, o schema.org, mas a marcação fica espalhada pelo HTML, colada ao conteúdo que ela descreve. É como etiquetar cada item da prateleira em vez de entregar uma lista separada ao conferente.",
"Três atributos fazem o trabalho. O itemscope marca o início de um item, um bloco que descreve uma coisa. O itemtype diz que tipo de coisa é, apontando para o endereço do tipo no schema.org, como Product ou Person. E o itemprop nomeia cada propriedade dentro do item: o nome do produto, o preço, a imagem. Itens podem conter outros itens: um produto tem uma oferta, que tem preço e moeda, cada nível marcado com seu próprio itemscope. O valor da propriedade vem do conteúdo do elemento ou de atributos como content, href, src e datetime, conforme a tag usada.",
"A grande vantagem dos microdados é a proximidade com o conteúdo: como a anotação está no elemento visível, é mais difícil o dado estruturado divergir da página, problema que você viu no JSON-LD. A desvantagem é a manutenção: a marcação se mistura com a apresentação, e mudar o layout pode quebrar os dados sem ninguém perceber. Por isso, a recomendação atual dos buscadores costuma favorecer o JSON-LD, mais fácil de gerar e validar separadamente, embora os microdados continuem válidos e amplamente suportados.",
"Na prática, você encontrará microdados em sites mais antigos e em sistemas que geram a marcação junto do conteúdo. Saber lê-los e escrevê-los ajuda a manter esses projetos e a entender o vocabulário do schema.org de forma concreta. A escolha entre os formatos depende do contexto: se o sistema gera o bloco de dados com facilidade, JSON-LD; se a anotação precisa acompanhar o conteúdo elemento a elemento, microdados cumprem bem o papel. O importante é descrever a página com honestidade, em qualquer formato."],
"code": """<article itemscope itemtype="https://schema.org/Product">
  <h1 itemprop="name">Tênis Corrida Leve</h1>
  <img itemprop="image" src="tenis-azul.jpg"
       alt="Tênis de corrida azul visto de lado">
  <p itemprop="description">Tênis de corrida leve e respirável, do 34 ao 44.</p>

  <div itemprop="offers" itemscope itemtype="https://schema.org/Offer">
    <p>
      <span itemprop="priceCurrency" content="BRL">R$</span>
      <span itemprop="price" content="349.90">349,90</span>
    </p>
    <link itemprop="availability" href="https://schema.org/InStock">
    <p>Em estoque, envio em 24 horas úteis.</p>
  </div>

  <div itemprop="aggregateRating" itemscope
       itemtype="https://schema.org/AggregateRating">
    <p>Avaliação média:
      <span itemprop="ratingValue">4,5</span> de 5,
      com base em <span itemprop="reviewCount">128</span> opiniões.
    </p>
  </div>
</article>""",
"code_explanation": [
"`itemscope` no article — marca o início do item que descreve o produto.",
"`itemtype=\"https://schema.org/Product\"` — declara o tipo do item no vocabulário do schema.org.",
"`itemprop=\"name\"` no h1 — o título visível é, ao mesmo tempo, o nome do produto para os buscadores.",
"`itemprop=\"offers\"` com novo itemscope — a oferta é um item dentro do produto, com suas próprias propriedades.",
"`itemprop=\"price\" content=\"349.90\"` — o valor para máquinas usa ponto decimal, enquanto o texto visível usa vírgula.",
"`<link itemprop=\"availability\">` — disponibilidade declarada com o endereço padronizado do schema.org."],
"example2_title": "Aplicando nos dados de uma pessoa em página de equipe",
"example2_context": "A página de equipe de uma clínica apresenta os profissionais. Marcar cada pessoa com microdados ajuda buscadores a entender nome, cargo e contato de cada um.",
"code2": """<article itemscope itemtype="https://schema.org/Person">
  <h2 itemprop="name">Dra. Camila Torres</h2>
  <img itemprop="image" src="camila.jpg" alt="Retrato da Dra. Camila Torres">
  <p itemprop="jobTitle">Cardiologista</p>
  <p>Atende de segunda a quinta, com hora marcada.</p>
  <p>E-mail:
    <a itemprop="email" href="mailto:camila@vidaplena.exemplo.com">
      camila@vidaplena.exemplo.com
    </a>
  </p>
  <p itemprop="worksFor" itemscope itemtype="https://schema.org/Organization">
    <span itemprop="name">Clínica Vida Plena</span>
  </p>
</article>""",
"example2_explanation": "Cada profissional vira um item do tipo Person, com nome, foto, cargo e e-mail anotados nos próprios elementos visíveis. A organização onde ela trabalha é um item aninhado. Se a página tiver dez profissionais, cada article repete o padrão, e os buscadores conseguem montar a lista da equipe sem adivinhar o que cada texto significa.",
"hands_on": [
"Pegue a página de produto da aula 62 e adicione itemscope e itemtype de Product no article principal.",
"Anote nome, imagem e descrição com itemprop nos elementos que já exibem essas informações.",
"Crie o item aninhado de Offer com preço, moeda e disponibilidade, usando content para os valores de máquina.",
"Adicione o item de AggregateRating com nota e quantidade de opiniões visíveis na página.",
"Compare o resultado com o bloco JSON-LD da aula 70 e anote vantagens e desvantagens de cada abordagem no seu caso.",
"Valide a página em uma ferramenta de teste de dados estruturados e corrija os avisos apontados."],
"exercise": "Marque com microdados a página de evento da aula 65: o evento como item principal, com nome, data de início, local como item aninhado e organizador. Use o elemento time com datetime para a data e confira se todos os dados anotados estão visíveis na página.",
"solution_code": """<main itemscope itemtype="https://schema.org/Event">
  <h1 itemprop="name">Feira de Tecnologia do Bairro</h1>
  <p itemprop="description">Oficinas e palestras de tecnologia para a comunidade.</p>
  <p>Data:
    <time itemprop="startDate" datetime="2027-01-24T09:00-03:00">
      24 de janeiro de 2027, às 9h
    </time>
  </p>
  <div itemprop="location" itemscope itemtype="https://schema.org/Place">
    <p>Local: <span itemprop="name">Centro Comunitário Central</span></p>
    <address itemprop="address" itemscope
             itemtype="https://schema.org/PostalAddress">
      <span itemprop="streetAddress">Rua das Palmeiras, 500</span> —
      <span itemprop="addressLocality">São Paulo</span>,
      <span itemprop="addressRegion">SP</span>
    </address>
  </div>
  <p itemprop="organizer" itemscope
     itemtype="https://schema.org/Organization">
    Organização: <span itemprop="name">Associação Comunitária Central</span>
  </p>
</main>""",
"solution_explanation": "O evento é o item principal e local, endereço e organizador são itens aninhados, cada um com seu tipo. A data usa time com datetime completo, servindo pessoas e máquinas ao mesmo tempo. O critério de acerto é cada itemprop estar colado ao conteúdo visível correspondente, sem dados escondidos que o visitante não possa ler.",
"challenge": "Converta os microdados do produto para JSON-LD e vice-versa, mantendo exatamente as mesmas informações, e escreva em um comentário qual formato você escolheria para um site gerado por um sistema de loja e por quê.",
"common_error": "O erro mais comum é esquecer o itemscope no item aninhado, fazendo as propriedades da oferta vazarem para o produto e confundindo a leitura dos buscadores. Outro deslize é anotar com itemprop elementos sem relação com o item, só para tentar aparecer melhor na busca. Para diagnosticar, use a ferramenta de teste de dados estruturados e confira a árvore de itens gerada: cada propriedade deve estar dentro do item certo e corresponder ao conteúdo visível.",
"quiz": [
{"question": "Quais são os três atributos dos microdados e suas funções?", "answer": "itemscope inicia um item, itemtype declara o tipo no schema.org e itemprop nomeia cada propriedade.", "explanation": "Juntos, eles anotam os elementos visíveis com significado para máquinas."},
{"question": "Qual a principal vantagem dos microdados sobre o JSON-LD?", "answer": "A anotação fica colada ao conteúdo visível, dificultando divergência entre dado estruturado e página.", "explanation": "Em compensação, a manutenção é mais delicada, pois marcação e apresentação se misturam."},
{"question": "Como declarar o preço para máquinas quando o texto visível usa vírgula?", "answer": "Com o atributo content no elemento, por exemplo content=349.90, mantendo o texto visível formatado.", "explanation": "Assim, pessoas leem 349,90 e máquinas leem o número no formato esperado."}],
"summary": "Microdados anotam os elementos visíveis com itemscope, itemtype e itemprop, usando o vocabulário do schema.org. Itens podem se aninhar, como oferta dentro de produto. Comparados ao JSON-LD, ficam mais perto do conteúdo, mas exigem mais cuidado na manutenção.",
"next_bridge": "Na próxima aula, você conhecerá dois arquivos que orientam os buscadores fora das páginas: o sitemap, que lista os endereços do site, e o robots.txt, que indica o que pode ser rastreado."
},
{
"number": 72,
"title": "Sitemap e robots.txt: o que são",
"objective": "Ao final desta aula, você saberá o que são o sitemap.xml e o robots.txt, escreverá exemplos simples dos dois e entenderá como eles ajudam buscadores a encontrar e rastrear as páginas do site.",
"explanation": [
"Para aparecer nos resultados de busca, um site precisa primeiro ser descoberto e rastreado pelos robôs dos buscadores. Eles chegam por links de outras páginas e navegam de endereço em endereço, mas em sites grandes ou novos, algumas páginas podem demorar a ser encontradas. Dois arquivos simples, colocados na raiz do site, ajudam nesse processo: o sitemap, que lista os endereços importantes, e o robots.txt, que dá instruções sobre o que os robôs podem ou não acessar. Nenhum dos dois é uma página para pessoas; são recados para máquinas.",
"O sitemap.xml é um arquivo em formato XML que lista as URLs do site, podendo indicar data da última modificação, frequência de atualização e prioridade relativa. Ele funciona como um mapa entregue ao buscador: aqui estão as páginas que importam. Em sites pequenos, o sitemap é quase um luxo, porque os robôs encontram tudo pelos links; em sites com centenas de páginas, produtos ou artigos, ele acelera a descoberta de conteúdo novo e ajuda a garantir que nada importante fique de fora do índice.",
"O robots.txt é um arquivo de texto simples, também na raiz, com regras para os robôs: quais áreas podem ser rastreadas e quais devem ser evitadas, como páginas de administração, carrinhos de compra ou resultados de busca interna. Ele também pode indicar onde está o sitemap. Um cuidado essencial: o robots.txt não é uma ferramenta de segurança nem de privacidade. Ele é um pedido educado que robôs bem-comportados respeitam, mas qualquer pessoa pode ler o arquivo e ver exatamente quais áreas você tentou esconder. Páginas realmente privadas precisam de senha, não de robots.txt.",
"Outro ponto que confunde iniciantes: bloquear uma página no robots.txt não garante que ela suma dos resultados de busca, porque o buscador pode conhecer o endereço por links externos e exibi-lo sem rastrear o conteúdo. Para impedir a indexação de uma página, o caminho é a meta tag robots com noindex dentro do próprio HTML. Entender a diferença entre rastrear, indexar e exibir evita decisões erradas: sitemap ajuda a encontrar, robots.txt orienta o rastreamento e noindex controla a presença nos resultados."],
"code": """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://exemplo.com/</loc>
    <lastmod>2026-12-16</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://exemplo.com/cursos/html.html</loc>
    <lastmod>2026-12-10</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://exemplo.com/blog/primeiro-site.html</loc>
    <lastmod>2026-12-14</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.6</priority>
  </url>
  <url>
    <loc>https://exemplo.com/contato.html</loc>
    <lastmod>2026-11-20</lastmod>
    <changefreq>yearly</changefreq>
    <priority>0.5</priority>
  </url>
</urlset>""",
"code_explanation": [
"`<urlset>` com o endereço do padrão — declara que o arquivo segue o protocolo oficial de sitemaps.",
"`<loc>` — o endereço completo e absoluto de cada página importante do site.",
"`<lastmod>` — data da última modificação, ajudando o buscador a priorizar o que mudou.",
"`<changefreq>` — estimativa de frequência de atualização, apenas uma dica para o robô.",
"`<priority>` — importância relativa da página dentro do próprio site, de 0.0 a 1.0."],
"example2_title": "Aplicando o robots.txt de uma loja virtual",
"example2_context": "Uma loja quer que os buscadores rastreiem produtos e categorias, mas não a área administrativa, o carrinho nem a busca interna. O robots.txt declara essas regras e aponta para o sitemap.",
"code2": """# robots.txt da Loja Passo Certo
User-agent: *
Disallow: /admin/
Disallow: /carrinho.html
Disallow: /busca
Allow: /

Sitemap: https://exemplo.com/sitemap.xml""",
"example2_explanation": "A regra vale para todos os robôs, indicados pelo asterisco. As áreas de administração, carrinho e busca interna ficam fora do rastreamento, economizando o tempo dos robôs para as páginas que importam. A última linha indica o endereço do sitemap, para o buscador encontrar o mapa do site sem precisar adivinhar.",
"hands_on": [
"Crie o arquivo sitemap.xml listando as páginas dos projetos que você construiu neste bloco, com endereços absolutos fictícios.",
"Adicione lastmod com datas recentes e priority maior para a página inicial.",
"Crie o arquivo robots.txt permitindo o rastreamento geral e bloqueando uma área administrativa fictícia.",
"Inclua no robots.txt a linha que aponta para o sitemap.",
"Valide o XML do sitemap abrindo o arquivo no navegador e conferindo se não há erros de sintaxe.",
"Escreva em um comentário no robots.txt por que ele não deve ser usado para esconder páginas privadas."],
"exercise": "Monte o sitemap.xml e o robots.txt de um blog de receitas com página inicial, três artigos e página sobre. O robots.txt deve bloquear a área de administração e a busca interna, permitir o restante e indicar o sitemap. Explique em um parágrafo a diferença entre bloquear no robots.txt e usar noindex.",
"solution_code": """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://cozinhasimples.exemplo.com/</loc>
    <lastmod>2026-12-16</lastmod>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>https://cozinhasimples.exemplo.com/frango-de-panela.html</loc>
    <lastmod>2026-12-14</lastmod>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://cozinhasimples.exemplo.com/bolo-de-banana.html</loc>
    <lastmod>2026-12-11</lastmod>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://cozinhasimples.exemplo.com/sopa-de-legumes.html</loc>
    <lastmod>2026-12-08</lastmod>
    <priority>0.8</priority>
  </url>
  <url>
    <loc>https://cozinhasimples.exemplo.com/sobre.html</loc>
    <lastmod>2026-11-01</lastmod>
    <priority>0.5</priority>
  </url>
</urlset>

# robots.txt do Blog Cozinha Simples
User-agent: *
Disallow: /admin/
Disallow: /busca
Allow: /

Sitemap: https://cozinhasimples.exemplo.com/sitemap.xml""",
"solution_explanation": "O sitemap lista as páginas públicas com endereços absolutos, datas de modificação e prioridades coerentes, e o robots.txt protege do rastreamento apenas áreas internas, indicando o sitemap ao final. O critério de acerto inclui a explicação: robots.txt orienta o rastreamento, mas quem impede a página de aparecer nos resultados é a meta noindex no HTML.",
"challenge": "Pesquise como um site com milhares de produtos organiza vários sitemaps em um índice de sitemaps e escreva um exemplo de arquivo de índice apontando para sitemaps de produtos, categorias e blog.",
"common_error": "O erro mais comum é usar o robots.txt como se fosse uma tranca, bloqueando páginas privadas e achando que elas ficaram secretas, quando o arquivo é público e apenas um pedido aos robôs. Outro deslize grave é bloquear o site inteiro com Disallow: / por engano, sumindo das buscas. Para diagnosticar, leia o robots.txt como um visitante qualquer e confira se nenhuma regra bloqueia páginas que deveriam aparecer nos resultados.",
"quiz": [
{"question": "Para que serve o sitemap.xml?", "answer": "Para listar os endereços importantes do site e ajudar os buscadores a descobrir e rastrear as páginas.", "explanation": "Ele é um mapa entregue aos robôs, especialmente útil em sites grandes ou novos."},
{"question": "Por que o robots.txt não é uma ferramenta de segurança?", "answer": "Porque ele é um arquivo público e apenas um pedido que robôs bem-comportados respeitam.", "explanation": "Páginas privadas precisam de autenticação, não de instruções para robôs."},
{"question": "Como impedir uma página de aparecer nos resultados de busca?", "answer": "Com a meta tag robots contendo noindex no HTML da própria página.", "explanation": "Bloquear no robots.txt impede o rastreamento, mas não garante a remoção do índice."}],
"summary": "O sitemap lista as páginas importantes para os buscadores e o robots.txt orienta quais áreas rastrear, indicando também o sitemap. Nenhum dos dois substitui segurança de verdade nem controla sozinho a indexação, papel da meta noindex. Juntos, eles organizam a relação do site com os robôs de busca.",
"next_bridge": "Na próxima aula, o tema é velocidade: como o carregamento preguiçoso de imagens e vídeos, o lazy loading, deixa as páginas mais leves sem prejudicar a experiência."
},
{
"number": 73,
"title": "Performance: lazy loading de imagens e vídeos",
"objective": "Ao final desta aula, você saberá aplicar lazy loading nativo em imagens e vídeos com o atributo loading, decidir o que carregar imediatamente e evitar saltos de layout reservando espaço para a mídia.",
"explanation": [
"Uma página com muitas imagens pode demorar a abrir se o navegador baixar todas de uma vez, inclusive as que estão no fim da página e talvez nunca sejam vistas. O lazy loading, ou carregamento preguiçoso, resolve isso adiando o download de imagens e vídeos até que estejam perto de aparecer na tela, conforme a pessoa rola a página. O resultado é uma abertura mais rápida, menos dados consumidos no celular e a mesma experiência visual para quem lê até o fim.",
"A forma moderna de aplicar é nativa e simples: o atributo loading com valor lazy na tag img e também em iframes, como vídeos incorporados. O navegador cuida de observar a rolagem e iniciar o download no momento certo, sem JavaScript. O valor eager, que é o comportamento padrão, indica carregamento imediato. A decisão importante é quais imagens merecem eager: a imagem principal do topo, aquela que aparece sem rolar, deve carregar imediatamente, porque adiá-la atrasa justamente o que a pessoa vê primeiro e prejudica a percepção de velocidade.",
"Adiar o download não pode custar estabilidade visual. Se a página não reserva espaço para a imagem, o texto pula quando ela finalmente carrega, empurrando o que a pessoa estava lendo. Para evitar esse salto, declare width e height na imagem, ou a proporção no CSS, para o navegador reservar a caixa certa desde o início. Essa combinação, lazy loading com dimensões declaradas, é o padrão profissional: rapidez sem tremores na página.",
"Vídeos merecem o mesmo cuidado, e até mais, porque são pesados. Vídeos incorporados por iframe, como os do YouTube, podem usar loading lazy para só carregar o reprodutor quando a pessoa chegar perto dele. Já vídeos com a tag video podem usar preload com valor none ou metadata, para não baixar o arquivo inteiro antes do play, e uma imagem de capa com poster para mostrar algo enquanto isso. Em todos os casos, a pergunta guia é a mesma: este arquivo precisa estar aqui agora, ou pode esperar até ser necessário?"],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Galeria da feira de tecnologia</title>
</head>
<body>
  <main>
    <h1>Fotos da feira</h1>
    <figure>
      <img src="abertura.jpg" width="1200" height="675" loading="eager"
           alt="Palco principal da feira com público sentado">
      <figcaption>Abertura da feira, foto principal da página.</figcaption>
    </figure>

    <p>Veja os registros das oficinas ao longo do dia.</p>

    <figure>
      <img src="oficina-site.jpg" width="800" height="600" loading="lazy"
           alt="Participantes da oficina de primeiro site em computadores">
      <figcaption>Oficina Seu primeiro site, à tarde.</figcaption>
    </figure>
    <figure>
      <img src="oficina-robotica.jpg" width="800" height="600" loading="lazy"
           alt="Crianças montando um robô de peças coloridas">
      <figcaption>Oficina de robótica para crianças.</figcaption>
    </figure>
    <figure>
      <img src="encerramento.jpg" width="800" height="600" loading="lazy"
           alt="Equipe organizadora reunida no palco no encerramento">
      <figcaption>Encerramento e sorteio de cursos.</figcaption>
    </figure>

    <h2>Vídeo do evento</h2>
    <iframe src="https://exemplo.com/video/feira" width="800" height="450"
            loading="lazy" title="Vídeo com os melhores momentos da feira"
            allowfullscreen></iframe>
  </main>
</body>
</html>""",
"code_explanation": [
"`loading=\"eager\"` na foto principal — a imagem do topo carrega imediatamente, sem atrasar a primeira impressão.",
"`loading=\"lazy\"` nas demais fotos — o download espera até a imagem se aproximar da área visível.",
"`width` e `height` declarados — reservam o espaço da imagem e evitam saltos de layout durante a rolagem.",
"`<iframe loading=\"lazy\">` — o reprodutor de vídeo só carrega quando a pessoa chega perto dele.",
"`title` no iframe — descreve o vídeo incorporado para tecnologias assistivas."],
"example2_title": "Aplicando numa página de produto com muitas fotos",
"example2_context": "Uma loja mostra o produto principal e uma galeria de detalhes mais abaixo. A foto principal carrega na hora; os detalhes e o vídeo de demonstração esperam a rolagem.",
"code2": """<article>
  <h1>Mochila Urbana para Notebook</h1>
  <img src="mochila-principal.jpg" width="1000" height="1000" loading="eager"
       alt="Mochila cinza vista de frente">
  <p><strong>R$ 229,90</strong> no Pix.</p>

  <h2>Detalhes do produto</h2>
  <img src="mochila-interna.jpg" width="800" height="800" loading="lazy"
       alt="Compartimento interno acolchoado para notebook">
  <img src="mochila-bolso.jpg" width="800" height="800" loading="lazy"
       alt="Bolso antifurto nas costas da mochila">
  <img src="mochila-alcas.jpg" width="800" height="800" loading="lazy"
       alt="Alças acolchoadas e ajustáveis da mochila">

  <h2>Demonstração em vídeo</h2>
  <video controls preload="none" poster="mochila-capa-video.jpg"
         width="800" height="450">
    <source src="demonstracao-mochila.mp4" type="video/mp4">
    Seu navegador não suporta vídeo. <a href="demonstracao-mochila.mp4">Baixe o vídeo</a>.
  </video>
</article>""",
"example2_explanation": "A foto principal usa eager porque é o que vende o produto nos primeiros segundos. As fotos de detalhe usam lazy, pois só interessam a quem rola a página. O vídeo usa preload none com poster: nada é baixado até o play, mas a capa mostra do que se trata. Cada mídia carrega no momento em que passa a ser necessária.",
"hands_on": [
"Crie o arquivo lazy.html com uma imagem principal e pelo menos quatro imagens abaixo, com textos entre elas.",
"Aplique loading eager na imagem principal e lazy nas demais, declarando width e height em todas.",
"Abra as ferramentas do navegador na aba de rede, recarregue a página e observe quais imagens foram baixadas de imediato.",
"Role a página devagar e veja as imagens restantes sendo baixadas conforme se aproximam da tela.",
"Remova o width e height de uma imagem e observe o salto de layout quando ela carrega; depois restaure as dimensões.",
"Adicione um vídeo incorporado com loading lazy e title descritivo no fim da página."],
"exercise": "Monte a página de um álbum de viagem com foto de capa, seis fotos da viagem e um vídeo incorporado. Aplique lazy loading onde fizer sentido, mantenha a capa com carregamento imediato, declare as dimensões de todas as imagens e garanta alt descritivo em cada foto.",
"solution_code": """<main>
  <h1>Álbum: fim de semana na serra</h1>
  <figure>
    <img src="serra-capa.jpg" width="1200" height="675" loading="eager"
         alt="Vista panorâmica das montanhas ao amanhecer">
    <figcaption>Chegada à serra, no sábado de manhã.</figcaption>
  </figure>
  <figure>
    <img src="trilha.jpg" width="800" height="600" loading="lazy"
         alt="Trilha de terra entre árvores altas">
    <figcaption>Trilha até a cachoeira.</figcaption>
  </figure>
  <figure>
    <img src="cachoeira.jpg" width="800" height="600" loading="lazy"
         alt="Cachoeira caindo sobre pedras com piscina natural">
    <figcaption>A cachoeira no fim da trilha.</figcaption>
  </figure>
  <figure>
    <img src="pousada.jpg" width="800" height="600" loading="lazy"
         alt="Varanda da pousada com redes e vista para o vale">
    <figcaption>Descanso na varanda da pousada.</figcaption>
  </figure>
  <figure>
    <img src="cafe.jpg" width="800" height="600" loading="lazy"
         alt="Mesa de café da manhã com pães, frutas e queijo">
    <figcaption>Café da manhã de domingo.</figcaption>
  </figure>
  <figure>
    <img src="mirante.jpg" width="800" height="600" loading="lazy"
         alt="Mirante de madeira sobre o vale ao entardecer">
    <figcaption>Pôr do sol no mirante.</figcaption>
  </figure>
  <figure>
    <img src="volta.jpg" width="800" height="600" loading="lazy"
         alt="Estrada sinuosa descendo a serra">
    <figcaption>A estrada da volta para casa.</figcaption>
  </figure>
  <h2>Vídeo da viagem</h2>
  <iframe src="https://exemplo.com/video/serra" width="800" height="450"
          loading="lazy" title="Vídeo com os melhores momentos da viagem à serra"
          allowfullscreen></iframe>
</main>""",
"solution_explanation": "A capa carrega imediatamente e todas as demais mídias esperam a rolagem, com dimensões declaradas para não haver saltos. O critério de acerto é a aba de rede mostrar poucos downloads na abertura e os demais acontecendo conforme a rolagem, sem que o texto pule quando cada foto aparece.",
"challenge": "Meça o peso total das imagens de uma página sua e proponha um plano de redução combinando lazy loading, tamanhos adequados com srcset da aula 45 e formatos modernos, estimando a economia para quem acessa pelo celular.",
"common_error": "O erro mais comum é aplicar lazy loading em tudo, inclusive na imagem principal do topo, atrasando justamente o conteúdo que a pessoa vê primeiro e piorando a sensação de velocidade. Outro deslize é esquecer width e height, causando saltos de layout a cada imagem que carrega. Para diagnosticar, abra a página com a aba de rede visível: a imagem principal deve baixar de imediato e o texto não deve pular durante a rolagem.",
"quiz": [
{"question": "O que o atributo loading lazy faz?", "answer": "Adia o download da imagem ou iframe até que ele se aproxime da área visível da tela.", "explanation": "Assim, a página abre mais rápido e economiza dados de quem não rola até o fim."},
{"question": "Qual imagem não deve usar lazy loading?", "answer": "A imagem principal do topo, visível sem rolar, que deve carregar imediatamente.", "explanation": "Adiá-la atrasa a primeira impressão e piora a percepção de velocidade."},
{"question": "Por que declarar width e height nas imagens?", "answer": "Para o navegador reservar o espaço certo e evitar saltos de layout quando a imagem carrega.", "explanation": "Sem as dimensões, o texto pula a cada imagem que aparece durante a rolagem."}],
"summary": "Lazy loading nativo adia imagens e vídeos fora da tela com um único atributo, acelerando a abertura e economizando dados. A imagem principal carrega na hora, e dimensões declaradas evitam saltos de layout. Vídeos usam preload contido e poster para só baixar quando necessário.",
"next_bridge": "Na próxima aula, você verá o outro lado da performance: preload e preconnect, técnicas para antecipar o carregamento do que é realmente importante."
},
{
"number": 74,
"title": "Preload e preconnect",
"objective": "Ao final desta aula, você saberá usar preload para antecipar recursos críticos e preconnect para preparar conexões com outros domínios, entendendo os riscos de exagerar nessas otimizações.",
"explanation": [
"Se o lazy loading adia o que pode esperar, o preload faz o oposto: avisa o navegador para baixar imediatamente um recurso importante que ele só descobriria mais tarde. Isso acontece, por exemplo, com a imagem principal definida no CSS como fundo, ou com a fonte tipográfica usada nos títulos. Sem o aviso, o navegador só encontra esses arquivos depois de ler e interpretar o CSS, e a página fica alguns instantes sem a imagem ou com a fonte trocada. O preload coloca o recurso na frente da fila, encurtando esse caminho.",
"A declaração é feita com um elemento link no head, com rel igual a preload, o endereço do arquivo, o atributo as indicando o tipo de recurso, como image, font ou style, e, para fontes, o atributo crossorigin. Esse as é obrigatório na prática: sem ele, o navegador pode baixar o arquivo duas vezes ou ignorar a prioridade. Também é possível indicar mídia e tipo de arquivo para só antecipar o que será usado naquele tamanho de tela, evitando desperdício em celulares com imagens de desktop, por exemplo.",
"O preconnect ataca outro atraso: antes de baixar qualquer arquivo de um domínio diferente, o navegador precisa descobrir o endereço, abrir a conexão e negociar a segurança, o que leva tempo. Com rel igual a preconnect, você pede que essa preparação aconteça cedo, em paralelo com o restante da página. É muito usado para domínios de fontes, de imagens e de vídeos incorporados. Um primo mais leve, o dns-prefetch, resolve apenas o nome do domínio, custando menos e servindo como reserva para navegadores antigos.",
"Essas técnicas têm um custo: cada preload disputa banda e atenção com os outros recursos da página. Antecipar dez arquivos é o mesmo que não priorizar nenhum, e antecipar algo que a página nem usa desperdiça dados do visitante. A regra é cirúrgica: preload apenas para o recurso crítico que atrasa a primeira impressão, como a imagem principal ou a fonte dos títulos, e preconnect apenas para domínios que certamente serão usados. Performance de verdade é escolher o que importa, não acelerar tudo ao mesmo tempo."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Padaria Trigo Real — Pães artesanais</title>
  <meta name="description" content="Pães artesanais assados todos os dias no centro da cidade.">

  <!-- Prepara a conexão com o domínio das fontes -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

  <!-- Antecipa a imagem principal e a fonte dos títulos -->
  <link rel="preload" as="image" href="imagens/paes-hero.jpg">
  <link rel="preload" as="font" type="font/woff2"
        href="fontes/titulo.woff2" crossorigin>

  <link rel="stylesheet" href="estilos.css">
</head>
<body>
  <header>
    <h1>Padaria Trigo Real</h1>
    <img src="imagens/paes-hero.jpg" width="1200" height="600"
         alt="Pães artesanais dourados sobre balcão de madeira">
  </header>
  <main>
    <p>Assamos fornadas às 6h, às 12h e às 17h, todos os dias.</p>
  </main>
</body>
</html>""",
"code_explanation": [
"`<link rel=\"preconnect\" href=\"https://fonts.googleapis.com\">` — prepara a conexão com o domínio das fontes antes de precisar dela.",
"`crossorigin` no segundo preconnect — necessário porque os arquivos de fonte são pedidos de forma anônima.",
"`<link rel=\"preload\" as=\"image\" href=\"imagens/paes-hero.jpg\">` — antecipa a imagem principal, descoberta cedo pelo navegador.",
"`as=\"font\"` com `type=\"font/woff2\"` e `crossorigin` — declara o tipo do recurso para o navegador priorizar sem baixar duas vezes.",
"Ordem no head — preconnect e preload vêm antes da folha de estilos, para o navegador agir o quanto antes."],
"example2_title": "Aplicando numa página com vídeo incorporado e imagens de outro domínio",
"example2_context": "Uma escola hospeda as imagens em um domínio de arquivos e incorpora vídeos de uma plataforma externa. Preconnect prepara as duas conexões, e o preload antecipa só a imagem de capa do curso.",
"code2": """<head>
  <meta charset="UTF-8">
  <title>Curso de HTML do Zero — Escola Conecta</title>

  <link rel="preconnect" href="https://arquivos.exemplo.com">
  <link rel="preconnect" href="https://www.youtube.com">
  <link rel="dns-prefetch" href="https://www.youtube.com">

  <link rel="preload" as="image"
        href="https://arquivos.exemplo.com/capa-curso-html.jpg">

  <link rel="stylesheet" href="estilos.css">
</head>""",
"example2_explanation": "Os dois domínios externos que a página certamente usa ganham preconnect, e o dns-prefetch funciona como reserva leve. O preload é reservado à imagem de capa, o recurso visual mais importante da primeira tela. As demais imagens do curso continuam com lazy loading, como você aprendeu na aula anterior: antecipar o essencial, adiar o resto.",
"hands_on": [
"Pegue uma página sua com imagem principal e adicione no head um preload dessa imagem com as igual a image.",
"Abra a aba de rede das ferramentas do navegador e compare a ordem de download antes e depois do preload.",
"Adicione preconnect para um domínio externo que a página realmente usa, como o de fontes.",
"Remova propositalmente o atributo as do preload e observe o aviso que o navegador mostra no console; depois restaure.",
"Liste todos os recursos da página e marque quais são críticos para a primeira impressão e quais podem esperar com lazy loading.",
"Confira se nenhum preload aponta para arquivo que a página não usa, removendo o que for desperdício."],
"exercise": "Otimize o head da página inicial de um blog fictício que usa fontes externas e tem uma foto principal de destaque. Aplique preconnect para o domínio das fontes, preload para a foto principal e para a fonte dos títulos, e justifique cada escolha em comentários no código.",
"solution_code": """<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Blog Cozinha Simples — Receitas para o dia a dia</title>
  <meta name="description" content="Receitas práticas e econômicas para a comida de todo dia.">

  <!-- Fontes vêm de domínio externo: preparar a conexão cedo -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>

  <!-- Foto principal do artigo em destaque: recurso crítico da primeira tela -->
  <link rel="preload" as="image" href="imagens/frango-de-panela.jpg">

  <!-- Fonte dos títulos: evita a troca visual de fonte durante a leitura -->
  <link rel="preload" as="font" type="font/woff2"
        href="fontes/titulos.woff2" crossorigin>

  <link rel="stylesheet" href="estilos.css">
</head>""",
"solution_explanation": "Cada otimização tem um motivo declarado: preconnect para os domínios de fontes, preload apenas para a foto principal e a fonte dos títulos, os dois recursos que afetam a primeira impressão. O critério de acerto é a lista ser curta e justificável; se tudo é prioridade, nada é prioridade, e o navegador volta a disputar banda sem critério.",
"challenge": "Analise o head de um site real que você usa e identifique usos de preload e preconnect, avaliando se cada um parece justificado ou se há exageros que disputam banda sem necessidade.",
"common_error": "O erro mais comum é encher o head de preloads, antecipando imagens, fontes e scripts que não são críticos, o que congestiona a rede e atrasa justamente o essencial. Outro deslize é esquecer o as ou o crossorigin nas fontes, causando download duplicado. Para diagnosticar, leia os avisos do console sobre recursos pré-carregados e não usados e pergunte, para cada preload, se ele realmente atrasa a primeira impressão da página.",
"quiz": [
{"question": "Para que serve o preload?", "answer": "Para avisar o navegador a baixar imediatamente um recurso crítico que ele só descobriria mais tarde.", "explanation": "É o caso da imagem principal ou da fonte dos títulos, que afetam a primeira impressão."},
{"question": "Qual a diferença entre preconnect e preload?", "answer": "Preconnect prepara a conexão com um domínio; preload antecipa o download de um arquivo específico.", "explanation": "Um aquece o caminho, o outro traz o recurso para a frente da fila."},
{"question": "Por que exagerar nos preloads prejudica a performance?", "answer": "Porque todos disputam banda e atenção, anulando a priorização e desperdiçando dados com o que não é crítico.", "explanation": "Performance é escolher o que importa, não acelerar tudo ao mesmo tempo."}],
"summary": "Preload antecipa recursos críticos, como imagem principal e fonte dos títulos, e preconnect prepara conexões com domínios externos certos. Ambos exigem critério: poucos, justificados e com atributos corretos. Combinados ao lazy loading, eles equilibram o que vem agora e o que pode esperar.",
"next_bridge": "Na próxima aula, você fechará o bloco aprendendo a validar o documento HTML e a reconhecer os erros mais comuns que quebram páginas silenciosamente."
},
{
"number": 75,
"title": "Validação do documento e erros comuns",
"objective": "Ao final desta aula, você saberá validar um documento HTML com ferramentas oficiais, interpretar as mensagens de erro mais comuns e corrigir problemas de estrutura, atributos e aninhamento.",
"explanation": [
"O navegador é tolerante: diante de HTML com erros, ele tenta adivinhar a intenção e exibe alguma coisa. Essa tolerância é ótima para o visitante, mas perigosa para quem desenvolve, porque erros silenciosos podem quebrar o layout em outro navegador, confundir leitores de tela e prejudicar a indexação, sem nenhum aviso visível. Validar o documento é conferir se o HTML segue as regras da linguagem, usando um validador oficial, como o serviço do W3C, que lê o código e lista cada problema com linha e explicação.",
"Os erros mais frequentes formam uma lista conhecida. Tags abertas e não fechadas, ou fechadas na ordem errada, bagunçam a estrutura inteira. Elementos aninhados de forma inválida, como um div dentro de um p ou um item de lista fora de ul e ol, fazem o navegador reorganizar o documento por conta própria. Atributos duplicados, ids repetidos e valores sem aspas quando necessários também aparecem muito. E há os esquecimentos clássicos: alt ausente em imagem, lang não declarado, title faltando e charset esquecido, que pode transformar acentos em caracteres estranhos.",
"Interpretar o relatório do validador é uma habilidade em si. As mensagens são em inglês e, às vezes, uma única causa gera uma cascata de erros: uma tag não fechada no início pode produzir dez reclamações depois. A estratégia é corrigir de cima para baixo, começando pelo primeiro erro, e validar de novo, porque muitos dos seguintes desaparecem sozinhos. Também é importante distinguir erro de aviso: avisos indicam práticas desaconselhadas, mas nem sempre exigem correção imediata; erros indicam documento fora das regras e devem ser resolvidos.",
"Validar deve virar hábito de fim de tarefa, como revisar um texto antes de entregar. Antes de publicar qualquer página dos projetos anteriores, passe pelo validador, corrija os erros e só então considere o trabalho pronto. Com o tempo, você passa a escrever HTML válido de primeira, porque internaliza as regras de aninhamento e os atributos obrigatórios. Documento válido não garante página bonita nem acessível, mas é a fundação sobre a qual todo o resto se apoia sem surpresas."],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Página válida de exemplo</title>
</head>
<body>
  <header>
    <nav aria-label="Navegação principal">
      <a href="/">Início</a>
      <a href="/cursos.html">Cursos</a>
    </nav>
  </header>
  <main>
    <h1>Exemplo de documento válido</h1>
    <p>Este parágrafo contém apenas texto e
    <a href="/sobre.html">um link</a>, sem blocos dentro dele.</p>
    <ul>
      <li>Primeiro item da lista</li>
      <li>Segundo item da lista</li>
    </ul>
    <img src="equipe.jpg" width="800" height="600"
         alt="Equipe reunida em volta de uma mesa de trabalho">
    <form action="/contato" method="post">
      <label for="email">E-mail</label>
      <input id="email" name="email" type="email" required>
      <button type="submit">Enviar</button>
    </form>
  </main>
  <footer>
    <p>© 2026 Escola Conecta</p>
  </footer>
</body>
</html>""",
"code_explanation": [
"`<!DOCTYPE html>` na primeira linha — declara o tipo do documento e evita o modo de compatibilidade dos navegadores.",
"`<html lang=\"pt-BR\">` — idioma declarado, exigido para leitura correta por tecnologias assistivas.",
"`<meta charset=\"UTF-8\">` logo no início do head — garante acentos e caracteres especiais corretos.",
"`<p>` apenas com texto e link — nenhum bloco dentro do parágrafo, respeitando as regras de aninhamento.",
"`<li>` dentro de `<ul>` — itens de lista sempre filhos de uma lista, nunca soltos no documento.",
"`<img>` com alt, width e height — imagem descrita e com espaço reservado, sem atributos faltando."],
"example2_title": "Aplicando na correção de uma página com erros típicos",
"example2_context": "Um aluno entrega uma página que até abre no navegador, mas o validador aponta vários problemas. A versão corrigida mostra cada erro e sua solução lado a lado.",
"code2": """<!-- Antes: erros que o validador aponta -->
<html>
<head>
  <title>Minha página</title>
</head>
<body>
  <h1>Bem-vindo
  <p>Texto de apresentação
  <div>Bloco dentro do parágrafo</div>
  </p>
  <li>Item solto fora da lista</li>
  <img src="foto.jpg">
  <p id="aviso">Primeiro aviso</p>
  <p id="aviso">Segundo aviso com o mesmo id</p>
</body>
</html>

<!-- Depois: documento corrigido -->
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>Minha página</title>
</head>
<body>
  <h1>Bem-vindo</h1>
  <p>Texto de apresentação</p>
  <div>Bloco fora do parágrafo</div>
  <ul>
    <li>Item dentro da lista</li>
  </ul>
  <img src="foto.jpg" alt="Foto da equipe no escritório">
  <p id="aviso-1">Primeiro aviso</p>
  <p id="aviso-2">Segundo aviso com id próprio</p>
</body>
</html>""",
"example2_explanation": "A versão original acumulava doctype ausente, idioma não declarado, charset esquecido, título e parágrafo não fechados, bloco dentro de parágrafo, item de lista solto, imagem sem alt e id duplicado. O navegador exibia algo parecido com o esperado, mas cada navegador poderia reorganizar os erros de um jeito. A versão corrigida resolve um a um, e o validador passa a aprovar o documento sem reclamações.",
"hands_on": [
"Pegue uma página de projeto anterior e copie seu código para o validador oficial de HTML do W3C.",
"Leia o primeiro erro apontado, localize a linha indicada e corrija apenas esse problema.",
"Valide novamente e observe quantos erros desapareceram junto com a primeira correção.",
"Repita o processo de cima para baixo até zerar os erros, anotando os tipos mais frequentes que você comete.",
"Crie propositalmente um id duplicado e um li fora de lista em uma página de teste e veja como o validador descreve cada caso.",
"Valide a página corrigida uma última vez e guarde o relatório limpo como parte da entrega do projeto."],
"exercise": "Receba ou crie uma página com pelo menos seis erros de validação diferentes, incluindo aninhamento inválido, id duplicado e imagem sem alt. Entregue a versão corrigida e uma lista explicando cada erro encontrado e como foi resolvido, até o validador aprovar o documento.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Turmas de 2027 — Escola Conecta</title>
</head>
<body>
  <header>
    <nav aria-label="Navegação principal">
      <a href="/">Início</a>
      <a href="/cursos.html">Cursos</a>
    </nav>
  </header>
  <main>
    <h1>Turmas de 2027</h1>
    <p>As inscrições para as turmas de janeiro estão abertas.</p>
    <ul>
      <li>HTML do Zero — manhã</li>
      <li>CSS Essencial — tarde</li>
      <li>JavaScript na Prática — noite</li>
    </ul>
    <img src="sala-de-aula.jpg" width="800" height="600"
         alt="Sala de aula com alunos em computadores">
    <p id="aviso-matricula">Vagas limitadas a 20 alunos por turma.</p>
    <p id="aviso-bolsa">Bolsas integrais para alunos da rede pública.</p>
  </main>
  <footer>
    <p>© 2026 Escola Conecta</p>
  </footer>
</body>
</html>""",
"solution_explanation": "A versão corrigida tem doctype, idioma e charset declarados, tags fechadas na ordem certa, lista bem formada, imagem com alt e ids únicos. A lista de erros deve explicar causa e correção de cada um, não apenas dizer que foi arrumado. O critério de acerto é o validador aprovar o documento sem erros e você conseguir explicar por que cada correção era necessária.",
"challenge": "Valide a página inicial de um site real que você admira e analise os erros encontrados: quais são problemas reais de estrutura e quais são detalhes sem impacto prático? Escreva sua conclusão sobre a relação entre código válido e qualidade percebida.",
"common_error": "O erro mais comum é confiar que, se a página abre no navegador, o HTML está correto. O navegador corrige silenciosamente, mas cada um corrige de um jeito, e leitores de tela e buscadores podem interpretar a estrutura bagunçada de forma imprevisível. Outro deslize é tentar corrigir todos os erros do relatório de uma vez, sem perceber a cascata. Para diagnosticar, valide sempre antes de publicar e corrija do primeiro erro para baixo, revalidando a cada rodada.",
"quiz": [
{"question": "Por que uma página com erros ainda abre no navegador?", "answer": "Porque os navegadores são tolerantes e tentam adivinhar a intenção de quem escreveu o código.", "explanation": "Essa tolerância esconde erros que podem quebrar o layout em outro navegador ou confundir tecnologias assistivas."},
{"question": "Qual a melhor estratégia para corrigir um relatório cheio de erros?", "answer": "Corrigir o primeiro erro, validar de novo e repetir, porque um erro inicial gera uma cascata de reclamações.", "explanation": "Muitos erros seguintes desaparecem quando a causa principal é resolvida."},
{"question": "Cite três erros clássicos que o validador encontra.", "answer": "Tags não fechadas, aninhamento inválido como bloco dentro de parágrafo e ids duplicados.", "explanation": "Também são frequentes imagem sem alt, lang não declarado e charset esquecido."}],
"summary": "Validar o documento revela erros que o navegador esconde: tags abertas, aninhamento inválido, ids duplicados e atributos esquecidos. Corrigir de cima para baixo, revalidando a cada rodada, limpa o relatório com eficiência. HTML válido é a fundação de páginas previsíveis em qualquer navegador.",
"next_bridge": "Na próxima aula, você volta aos formulários em um nível mais avançado: formulários longos e em etapas, que pedem muitas informações sem assustar quem preenche."
},
]
