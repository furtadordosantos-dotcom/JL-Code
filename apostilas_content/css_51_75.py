LESSONS = [
{
"number": 51,
"title": "Pseudo-classes estruturais: nth-child e companhia",
"objective": "Ao final desta aula você saberá selecionar elementos pela posição que ocupam entre os irmãos, usando :first-child, :last-child, :nth-child(), :nth-of-type() e :only-child. Você conseguirá criar listras em tabelas e listas sem adicionar classes extras no HTML.",
"explanation": [
"Pseudo-classes estruturais olham para a árvore do documento: elas perguntam onde um elemento está em relação aos seus irmãos, isto é, aos outros elementos que têm o mesmo pai. :first-child seleciona o elemento que é o primeiro filho do pai e :last-child seleciona o último. Isso resolve tarefas muito comuns, como remover a borda do último item de um menu ou destacar o primeiro parágrafo de um artigo, sem precisar inventar uma classe especial só para esse caso. A contagem sempre começa em 1, e não em zero, o que combina com a forma como contamos itens numa lista no dia a dia.",
"A estrela da família é :nth-child(), que aceita uma fórmula no formato An+B. Em :nth-child(2n), o navegador testa n valendo 0, 1, 2, 3... e seleciona os filhos de posição 2, 4, 6, 8, ou seja, os pares; a palavra-chave even faz exatamente o mesmo, e odd seleciona os ímpares. Com :nth-child(3n+1) você pega os itens 1, 4, 7, 10, um a cada três começando do primeiro, padrão útil para grades de três colunas. Já :nth-child(-n+3) seleciona apenas os três primeiros, porque a partir de n igual a 3 o resultado fica zero ou negativo e nenhuma posição corresponde. Dominar essa fórmula é como aprender a contar pulando casas num tabuleiro.",
"Existe uma diferença sutil e muito importante entre :nth-child() e :nth-of-type(). A primeira conta todos os irmãos, sejam eles de que tipo forem; a segunda conta apenas irmãos do mesmo tipo de elemento. Se dentro de uma seção há um título h2 seguido de vários parágrafos, p:nth-child(2) seleciona o primeiro parágrafo, porque ele é o segundo filho no geral, enquanto p:nth-of-type(2) seleciona o segundo parágrafo. Confundir as duas é a causa clássica de o estilo cair no elemento errado ou em nenhum. Parentes próximos completam o conjunto: :nth-last-child() conta a partir do fim, :only-child seleciona quem é filho único e :empty seleciona elementos sem nenhum conteúdo, nem mesmo texto.",
"Na prática, essas pseudo-classes brilham quando o conteúdo é gerado por um sistema ou muda de tamanho: linhas alternadas de uma tabela, itens de uma lista de comentários, cartões de um catálogo. Como a seleção depende da posição, e não de uma classe escrita à mão, inserir ou remover um item reorganiza o padrão automaticamente. O cuidado é não exagerar: se o significado é importante, por exemplo um item em promoção, uma classe continua sendo mais clara do que depender da posição. Use a estrutura para padrões visuais repetitivos e classes para significado.",
],
"code": """<ul class="cardapio">
  <li>Espresso</li>
  <li>Cappuccino</li>
  <li>Mocha</li>
  <li>Chá gelado</li>
  <li>Suco de laranja</li>
  <li>Bolo do dia</li>
</ul>

<style>
.cardapio { list-style: none; padding: 0; max-width: 320px; font-family: sans-serif; }
.cardapio li { padding: 0.75rem 1rem; border-bottom: 1px solid #ddd; }
.cardapio li:first-child { font-weight: 700; color: #7a3b12; }
.cardapio li:nth-child(even) { background: #faf3ec; }
.cardapio li:nth-child(3n) { border-left: 4px solid #c97b3d; }
.cardapio li:last-child { border-bottom: none; }
</style>""",
"code_explanation": [
"`<ul class=\"cardapio\">` — a lista é o pai; todos os li são irmãos entre si, e é essa relação que as pseudo-classes estruturais enxergam.",
"`.cardapio li:first-child` — seleciona apenas o Espresso, o primeiro filho, e o deixa em negrito com cor de destaque.",
"`.cardapio li:nth-child(even)` — even significa pares: Cappuccino, Chá gelado e Bolo do dia ganham fundo creme, criando o efeito listrado.",
"`.cardapio li:nth-child(3n)` — a fórmula 3n atinge as posições 3 e 6, Mocha e Bolo do dia, que recebem a barrinha lateral laranja.",
"`.cardapio li:last-child` — remove a linha divisória do último item, detalhe que seria frágil se dependesse de uma classe manual.",
],
"example2_title": "Aplicando numa tabela de horários de uma academia",
"example2_context": "Uma academia publica a grade de aulas numa tabela simples. Para facilitar a leitura das linhas, a equipe quer listras alternadas e destaque para a primeira coluna, sem tocar no HTML gerado pelo sistema de agendamento.",
"code2": """<table class="grade">
  <tr><th>Horário</th><th>Aula</th><th>Instrutor</th></tr>
  <tr><td>07h</td><td>Yoga</td><td>Ana</td></tr>
  <tr><td>08h</td><td>Spinning</td><td>Bruno</td></tr>
  <tr><td>12h</td><td>Pilates</td><td>Carla</td></tr>
  <tr><td>18h</td><td>Cross</td><td>Diego</td></tr>
</table>

<style>
.grade { border-collapse: collapse; font-family: sans-serif; }
.grade th, .grade td { padding: 0.6rem 1rem; text-align: left; }
.grade tr:nth-child(even) { background: #eef4ff; }
.grade td:first-of-type { font-weight: 700; }
.grade tr:nth-last-child(-n+2) { border-top: 2px solid #3457d5; }
</style>""",
"example2_explanation": "Aqui o padrão listrado cai sobre as linhas tr pares, contando também a linha do cabeçalho, por isso a primeira linha de dados fica branca e a segunda azulada. A coluna de horário é destacada com td:first-of-type, que olha apenas para células td dentro de cada linha. Já :nth-last-child(-n+2) marca as duas últimas linhas a partir do fim, útil para separar visualmente as aulas da noite sem saber quantas linhas a tabela terá amanhã.",
"hands_on": [
"Crie o arquivo nth.html com a lista do cardápio do primeiro exemplo e abra no navegador para ver as listras.",
"Troque even por odd na regra das listras, salve e observe quais itens mudam de fundo.",
"Substitua 3n por 2n+1 e anote, antes de salvar, quais posições você espera ver com a barrinha; depois confira.",
"Adicione um novo li no início da lista e veja como negrito, listras e barrinhas se redistribuem sozinhos.",
"Teste :nth-child(-n+3) aplicando background amarelo e confirme que só os três primeiros itens são pintados.",
"No inspetor do navegador, clique num li e leia no painel de estilos qual seletor está aplicando cada cor.",
],
"exercise": "Monte uma lista com 8 tarefas de estudo. Usando apenas pseudo-classes estruturais, sem classes nos itens: pinte os itens ímpares com fundo cinza claro, deixe o primeiro item em negrito, remova a borda inferior do último e aplique uma borda esquerda verde a cada quarto item.",
"solution_code": """<ol class="tarefas">
  <li>Revisar seletores</li><li>Praticar Flexbox</li>
  <li>Estudar Grid</li><li>Fazer o simulado</li>
  <li>Revisar cores</li><li>Montar um cartão</li>
  <li>Testar no celular</li><li>Publicar o projeto</li>
</ol>
<style>
.tarefas { font-family: sans-serif; max-width: 340px; }
.tarefas li { padding: 0.6rem; border-bottom: 1px solid #ccc; }
.tarefas li:nth-child(odd) { background: #f2f2f2; }
.tarefas li:first-child { font-weight: 700; }
.tarefas li:last-child { border-bottom: none; }
.tarefas li:nth-child(4n) { border-left: 4px solid #2e9e5b; }
</style>""",
"solution_explanation": "A solução usa odd para os ímpares, first-child e last-child para as pontas e a fórmula 4n para atingir os itens 4 e 8. O critério de acerto é visual e estrutural: nenhum li tem classe, e ao inserir uma tarefa nova no meio da lista o padrão continua correto sem editar o CSS.",
"challenge": "Numa grade de 12 cartões, destaque apenas os cartões da primeira linha de uma grade de 4 colunas e, ao mesmo tempo, esmaece os três últimos. Dica: combine :nth-child(-n+4) com :nth-last-child(-n+3) e pense no que acontece quando um cartão é removido.",
"common_error": "O erro mais comum é escrever li:nth-child(2) esperando o segundo li, mas descobrir que nada foi pintado porque antes dele há um elemento de outro tipo contando na posição. Diagnóstico: inspecione o pai e conte todos os filhos, não só os do tipo desejado. Correção: troque para li:nth-of-type(2) quando a intenção é contar apenas itens do mesmo tipo, ou ajuste o número da fórmula.",
"quiz": [
{"question": "Quais posições :nth-child(3n+1) seleciona?", "answer": "As posições 1, 4, 7, 10 e assim por diante.", "explanation": "Substituindo n por 0, 1, 2, 3, obtemos 1, 4, 7, 10: um a cada três, começando do primeiro."},
{"question": "Qual a diferença entre p:nth-child(2) e p:nth-of-type(2)?", "answer": "A primeira exige que o parágrafo seja o segundo filho no geral; a segunda, que seja o segundo parágrafo entre os irmãos.", "explanation": "nth-child conta todos os irmãos; nth-of-type conta só os do mesmo tipo de elemento."},
{"question": "Como selecionar somente os três primeiros itens de uma lista?", "answer": "Com :nth-child(-n+3).", "explanation": "Para n igual a 0, 1 e 2 os resultados são 3, 2 e 1; depois disso ficam zero ou negativos e nada mais é selecionado."},
],
"summary": "Pseudo-classes estruturais selecionam pela posição entre irmãos: first-child e last-child cuidam das pontas, nth-child aceita fórmulas An+B e as palavras even e odd, e nth-of-type conta apenas elementos do mesmo tipo. Elas criam padrões como listras que se ajustam sozinhos quando o conteúdo muda. Para significado, continue preferindo classes.",
"next_bridge": "Agora que você seleciona pela posição, a próxima aula mostra como selecionar por exclusão e agrupar seletores com :not, :is e :where, economizando linhas e controlando a especificidade.",
},
{
"number": 52,
"title": ":not, :is e :where",
"objective": "Ao final desta aula você saberá usar :not() para excluir elementos de uma regra, :is() para agrupar seletores sem repetir prefixos e :where() para escrever estilos-base fáceis de sobrescrever. Você entenderá como cada um afeta a especificidade.",
"explanation": [
"Imagine estilizar todos os botões de uma página, exceto o botão principal. Antes, você escreveria a regra geral e depois uma segunda regra desfazendo o efeito no principal, ou criaria classes para cada variação. Com :not() a exclusão fica explícita no próprio seletor: button:not(.principal) atinge todos os botões que não têm a classe principal. Desde o CSS moderno, :not() aceita uma lista de seletores separados por vírgula, como :not(.principal, .perigo), e até seletores complexos, o que o torna uma ferramenta de precisão para dizer tudo, menos isto.",
"A pseudo-classe :is() resolve o problema oposto: o da repetição. Para estilizar títulos dentro de um artigo, o jeito antigo era escrever article h1, article h2, article h3, repetindo o prefixo. Com article :is(h1, h2, h3) você agrupa as alternativas entre parênteses e o navegador entende a mesma coisa, com leitura muito mais limpa. Isso aparece o tempo todo em sistemas reais: :is(header, footer) a para links das duas regiões, ou :is(input, select, textarea):focus para o foco de campos de formulário. O agrupamento também protege contra erros de digitação, porque o prefixo aparece uma única vez.",
"A diferença entre :is() e :where() está na especificidade, o peso que decide quem vence quando duas regras disputam. O :is() assume a especificidade do seletor mais específico da sua lista, mesmo que o elemento corresponda a outro item mais fraco. Já o :where() tem especificidade zero, sempre: qualquer outra regra, mesmo um seletor de elemento simples, consegue sobrescrevê-lo. Por isso :where() é perfeito para estilos-base de uma biblioteca ou de um reset gentil, pois quem usa pode ajustar sem precisar de seletores cada vez mais fortes nem de !important.",
"Quanto ao :not(), a especificidade dele é a do argumento mais específico dentro dos parênteses; a pseudo-classe em si não soma nada. Saber disso evita surpresas: a:not(.externo) pesa como um elemento mais uma classe. Uma boa prática é usar :not() para exceções pontuais e legíveis, :is() para agrupar e encurtar, e :where() para padrões que você quer que sejam facilmente substituíveis. Se um seletor com essas pseudo-classes ficar difícil de ler em voz alta, provavelmente ele está tentando fazer coisa demais e merece ser dividido.",
],
"code": """<nav class="menu">
  <a href="#">Início</a>
  <a href="#" class="atual">Cursos</a>
  <a href="#">Blog</a>
  <a href="https://exemplo.com" class="externo">Parceiro</a>
</nav>

<style>
.menu { display: flex; gap: 1rem; font-family: sans-serif; }
.menu a { color: #3457d5; text-decoration: none; padding: 0.4rem 0.8rem; }
.menu a:not(.atual, .externo):hover { background: #eef4ff; border-radius: 6px; }
.menu a.atual { font-weight: 700; border-bottom: 3px solid #3457d5; }
.menu a.externo::after { content: " ↗"; }
</style>""",
"code_explanation": [
"`.menu a:not(.atual, .externo):hover` — o efeito de passar o mouse vale para todos os links, menos o atual e o externo, graças à lista dentro de :not().",
"`.menu a.atual` — o link da página atual recebe negrito e sublinhado grosso, sem brigar com a regra de hover.",
"`.menu a.externo::after` — o link externo ganha uma setinha indicando que sai do site, reforçando por que ele foi excluído do hover comum.",
"`display: flex` com `gap: 1rem` — organiza os links em linha com espaçamento uniforme, sem margens individuais.",
],
"example2_title": "Aplicando num formulário de uma clínica",
"example2_context": "A página de agendamento de uma clínica tem campos de texto, seleção e área de texto. A equipe quer um estilo-base discreto para todos eles, foco bem visível e um campo de observação que não receba a borda padrão.",
"code2": """<form class="agendamento">
  <label>Nome <input type="text" name="nome"></label>
  <label>Especialidade
    <select name="area"><option>Clínica geral</option><option>Pediatria</option></select>
  </label>
  <label>Observações <textarea name="obs" class="livre"></textarea></label>
  <button>Agendar</button>
</form>

<style>
.agendamento { display: grid; gap: 1rem; font-family: sans-serif; max-width: 420px; }
:where(.agendamento input, .agendamento select, .agendamento textarea) {
  border: 1px solid #b9c2d0; border-radius: 8px; padding: 0.6rem;
}
.agendamento :is(input, select, textarea):not(.livre):focus {
  outline: 3px solid #9db8ff; border-color: #3457d5;
}
</style>""",
"example2_explanation": "O estilo-base usa :where() justamente para ter especificidade zero: se outra página da clínica quiser bordas diferentes, uma regra simples vence sem esforço. Já o foco usa :is() para agrupar os três tipos de campo num seletor só e :not(.livre) para deixar o campo de observações fora do destaque azul. Repare como o seletor conta a história da interface: todos os campos, exceto o livre, ganham foco visível.",
"hands_on": [
"Crie o arquivo not-is-where.html com o menu do primeiro exemplo e confirme o hover apenas nos links comuns.",
"Remova .externo da lista do :not() e observe o link Parceiro passar a receber o fundo ao passar o mouse.",
"Reescreva a regra de hover sem :not(), usando regras separadas, e compare a quantidade de linhas e a clareza.",
"No formulário da clínica, troque :where() por :is() no estilo-base e tente sobrescrever a borda com uma regra simples input { border-color: red; }.",
"Volte para :where() e repita o teste, anotando por que agora a regra simples vence.",
"Use o inspetor para ver, no painel de estilos, qual regra está riscada e qual venceu em cada campo.",
],
"exercise": "Numa lista de produtos com itens de classes comum, esgotado e promocao, pinte o fundo de todos os itens exceto os esgotados, deixe os esgotados com texto riscado e, usando :is(), aplique a mesma fonte e o mesmo espaçamento aos títulos h2 e h3 dentro da seção de produtos.",
"solution_code": """<section class="produtos">
  <h2>Catálogo</h2><h3>Destaques da semana</h3>
  <ul>
    <li class="comum">Teclado</li>
    <li class="esgotado">Mouse</li>
    <li class="promocao">Monitor</li>
  </ul>
</section>
<style>
.produtos :is(h2, h3) { font-family: sans-serif; margin: 0.5rem 0; }
.produtos li { padding: 0.6rem; list-style: none; }
.produtos li:not(.esgotado) { background: #f4f8ff; }
.produtos li.esgotado { text-decoration: line-through; color: #888; }
</style>""",
"solution_explanation": "O :is(h2, h3) evita repetir .produtos duas vezes, e o :not(.esgotado) expressa diretamente a exceção pedida. O acerto se confirma quando o Mouse aparece riscado e sem fundo, enquanto Teclado e Monitor têm fundo azulado, e ao trocar um item de classe o visual acompanha sem novas regras.",
"challenge": "Crie um estilo-base com :where() para todos os links de um rodapé e depois sobrescreva apenas os links de redes sociais com um seletor de classe simples. Explique, num comentário no CSS, por que a sobrescrita funciona sem !important.",
"common_error": "Um erro frequente é esperar que :where() vença uma regra anterior só porque aparece depois no arquivo. Como sua especificidade é zero, até um seletor de elemento escrito antes pode vencê-lo. Diagnóstico: no inspetor, veja qual regra está riscada. Correção: use :where() apenas para bases substituíveis e :is() quando quiser que o agrupamento tenha peso de verdade.",
"quiz": [
{"question": "O que button:not(.principal, .perigo) seleciona?", "answer": "Todos os botões que não têm nem a classe principal nem a classe perigo.", "explanation": "O :not() moderno aceita uma lista e exclui qualquer elemento que corresponda a um dos itens."},
{"question": "Qual a diferença de especificidade entre :is() e :where()?", "answer": ":is() assume a especificidade do argumento mais específico; :where() tem especificidade zero.", "explanation": "Por isso :where() é ideal para estilos-base fáceis de sobrescrever."},
{"question": "Como reescrever article h1, article h2, article h3 de forma curta?", "answer": "article :is(h1, h2, h3).", "explanation": "O :is() agrupa as alternativas e o prefixo article é escrito uma única vez."},
],
"summary": ":not() exclui exceções de forma explícita e aceita listas, :is() agrupa seletores evitando repetição e carrega a especificidade do item mais forte, e :where() agrupa com especificidade zero, perfeito para bases substituíveis. Juntos, eles deixam o CSS mais curto e a intenção mais clara.",
"next_bridge": "Na próxima aula você conhecerá o :has(), o seletor que finalmente permite estilizar um pai a partir do que existe dentro dele, algo que o CSS não conseguia fazer por décadas.",
},
{
"number": 53,
"title": ":has: o seletor de pai",
"objective": "Ao final desta aula você saberá usar :has() para estilizar um elemento com base nos seus filhos ou irmãos seguintes, como destacar um cartão que contém imagem ou um rótulo cujo campo está marcado. Você também aprenderá os cuidados de desempenho e legibilidade.",
"explanation": [
"Durante mais de vinte anos, o CSS só olhava para baixo: um seletor podia atingir filhos e descendentes, mas nunca voltar para o pai. Se um cartão tinha uma imagem, não havia como dar a ele um espaçamento diferente sem adicionar uma classe no HTML ou usar JavaScript. O :has() mudou isso: ele é uma pseudo-classe relacional que pergunta se, dentro ou perto do elemento, existe algo que corresponda ao seletor entre parênteses. Assim, .cartao:has(img) seleciona apenas os cartões que contêm uma imagem, e o estilo finalmente pode reagir ao conteúdo real da página.",
"O argumento do :has() é um seletor relativo, ou seja, ele é avaliado a partir do elemento em questão. Por padrão, :has(.preco) procura descendentes; com combinadores você refina: :has(> img) exige imagem como filha direta, :has(+ .aviso) olha para o irmão imediatamente seguinte e :has(~ .aviso) para qualquer irmão posterior. Isso abre portas para padrões antes impossíveis, como destacar um formulário que contém um campo inválido com form:has(:invalid), ou mudar o layout de uma seção quando ela contém um vídeo. É como dar olhos ao elemento pai.",
"Um uso especialmente elegante aparece em formulários: label:has(input:checked) estiliza o rótulo inteiro quando a caixa de seleção dentro dele está marcada, criando cartões de opção clicáveis sem JavaScript. Outro clássico é .campo:has(input:focus) para destacar o grupo inteiro do campo em foco, incluindo o rótulo e a dica. Combinado com :not(), dá para expressar ausências: .produto:not(:has(img)) seleciona produtos sem foto, que podem receber um fundo substituto. A leitura fica próxima da linguagem natural: o produto que não tem imagem.",
"Nem tudo são flores: seletores :has() muito genéricos, como div:has(p), obrigam o navegador a verificar grandes pedaços da página e podem custar desempenho em documentos enormes, além de ficarem difíceis de entender. A recomendação é ancorar o :has() numa classe específica e manter o argumento simples. Também vale lembrar que :has() não pode ser aninhado dentro de outro :has(), e que sua especificidade é a do argumento mais específico, como acontece com :is() e :not(). Usado com parcimônia, ele elimina classes de estado e pequenos scripts que só serviam para pintar o pai.",
],
"code": """<article class="cartao">
  <img src="bolo.jpg" alt="Bolo de cenoura com cobertura">
  <h3>Bolo de cenoura</h3><p>R$ 18,00</p>
</article>
<article class="cartao">
  <h3>Pão de queijo</h3><p>R$ 6,00</p>
</article>

<style>
.cartao { border: 1px solid #e2d5c8; border-radius: 12px; padding: 1rem; font-family: sans-serif; }
.cartao:has(img) { padding: 0 1rem 1rem; overflow: hidden; }
.cartao:has(img) img { width: calc(100% + 2rem); margin-left: -1rem; display: block; }
.cartao:not(:has(img)) { background: #faf3ec; border-style: dashed; }
.cartao:has(h3 + p) p { color: #7a3b12; font-weight: 700; }
</style>""",
"code_explanation": [
"`.cartao:has(img)` — só o cartão do bolo, que contém imagem, perde o padding superior para a foto encostar nas bordas.",
"`.cartao:has(img) img` — dentro desse cartão, a imagem é esticada para ocupar toda a largura, compensando o padding lateral.",
"`.cartao:not(:has(img))` — o cartão sem foto, o do pão de queijo, ganha fundo creme e borda tracejada, sinalizando a ausência de imagem.",
"`.cartao:has(h3 + p) p` — se há um parágrafo logo após o título, ele é tratado como preço e recebe destaque.",
],
"example2_title": "Aplicando nas opções de entrega de uma loja",
"example2_context": "Uma loja virtual oferece três formas de entrega como cartões clicáveis. Quando o cliente marca uma opção, o cartão inteiro deve acender, e não apenas a bolinha do radio, para deixar a escolha óbvia.",
"code2": """<form class="entrega">
  <label class="opcao">
    <input type="radio" name="envio" value="padrao" checked>
    <span>Entrega padrão</span><small>3 a 5 dias úteis</small>
  </label>
  <label class="opcao">
    <input type="radio" name="envio" value="expressa">
    <span>Entrega expressa</span><small>amanhã</small>
  </label>
  <label class="opcao">
    <input type="radio" name="envio" value="retirada">
    <span>Retirar na loja</span><small>hoje, sem custo</small>
  </label>
</form>

<style>
.entrega { display: grid; gap: 0.75rem; font-family: sans-serif; max-width: 380px; }
.opcao { display: grid; grid-template-columns: auto 1fr; gap: 0.25rem 0.75rem;
  border: 2px solid #d7dde8; border-radius: 12px; padding: 1rem; cursor: pointer; }
.opcao small { grid-column: 2; color: #5b6b82; }
.opcao:has(input:checked) { border-color: #3457d5; background: #eef4ff; }
.opcao:has(input:focus-visible) { outline: 3px solid #9db8ff; outline-offset: 2px; }
</style>""",
"example2_explanation": "O truque está em label:has(input:checked): o rótulo, que é o pai do radio, muda de borda e fundo quando o filho está marcado, sem nenhum JavaScript e sem classes de estado. O mesmo raciocínio com :focus-visible garante que quem navega pelo teclado veja qual cartão está em foco. Antes do :has(), esse efeito exigia script ouvindo mudanças ou uma estrutura de HTML invertida com seletores de irmão.",
"hands_on": [
"Crie o arquivo has.html com os dois cartões do primeiro exemplo, usando qualquer imagem local ou um bloco colorido no lugar dela.",
"Remova a imagem do primeiro cartão, salve e observe ele assumir o visual de cartão sem foto.",
"Monte as opções de entrega do segundo exemplo e clique em cada cartão, conferindo que só um fica aceso por vez.",
"Navegue pelas opções com a tecla Tab e as setas do teclado, verificando o contorno de foco no cartão inteiro.",
"Teste form:has(:invalid) num formulário com campo obrigatório vazio, pintando a borda do formulário de vermelho.",
"Inspecione um cartão aceso e localize, no painel de estilos, a regra com :has() responsável pelo fundo.",
],
"exercise": "Crie uma lista de tarefas em que cada item é um label com checkbox e texto. Quando a caixa estiver marcada, o item inteiro deve ficar com fundo verde claro e o texto riscado, usando apenas :has(). Adicione também um aviso que só aparece quando a lista contém pelo menos um item marcado.",
"solution_code": """<div class="lista">
  <label class="tarefa"><input type="checkbox"> <span>Ler o capítulo</span></label>
  <label class="tarefa"><input type="checkbox"> <span>Fazer os exercícios</span></label>
  <p class="aviso">Você já concluiu alguma tarefa. Continue assim!</p>
</div>
<style>
.lista { display: grid; gap: 0.5rem; font-family: sans-serif; max-width: 360px; }
.tarefa { padding: 0.7rem; border: 1px solid #d7dde8; border-radius: 8px; }
.tarefa:has(input:checked) { background: #e6f6ec; }
.tarefa:has(input:checked) span { text-decoration: line-through; }
.lista .aviso { display: none; }
.lista:has(input:checked) .aviso { display: block; color: #1e7a46; }
</style>""",
"solution_explanation": "Cada tarefa reage ao próprio checkbox com label:has(input:checked), e o contêiner usa .lista:has(input:checked) para revelar o aviso quando qualquer item está marcado. O critério de acerto é não haver JavaScript nem classes alternadas: marcar e desmarcar atualiza tudo só pelo CSS.",
"challenge": "Numa galeria, faça a grade mudar de 3 para 2 colunas quando ela contiver um vídeo, usando .galeria:has(video). Depois, destaque a figura cuja legenda contém um link, combinando :has() com um seletor de descendente.",
"common_error": "Um erro comum é escrever img:has(.cartao) esperando selecionar o cartão, quando na verdade o elemento selecionado é sempre quem está antes do :has(). Diagnóstico: leia o seletor em voz alta como o elemento que tem...; se a frase não faz sentido, está invertido. Correção: coloque o pai primeiro, .cartao:has(img), e lembre que o argumento descreve o que deve existir dentro dele.",
"quiz": [
{"question": "O que .campo:has(input:focus) seleciona?", "answer": "Os elementos .campo que contêm um input em foco.", "explanation": "O :has() avalia o argumento a partir do elemento e seleciona o próprio elemento quando a condição é verdadeira."},
{"question": "Como exigir que a imagem seja filha direta do cartão?", "answer": "Com .cartao:has(> img).", "explanation": "O combinador de filho dentro do :has() restringe a busca aos filhos diretos."},
{"question": "Por que evitar seletores como div:has(p) em páginas grandes?", "answer": "Porque são genéricos demais: custam desempenho e ficam difíceis de entender e manter.", "explanation": "Ancorar o :has() numa classe específica e manter o argumento simples é a prática recomendada."},
],
"summary": "O :has() permite estilizar um elemento a partir do que ele contém ou do que vem depois dele, resolvendo o antigo problema do seletor de pai. Ele brilha em cartões com ou sem imagem, opções marcáveis e formulários com erro. Use com classes específicas e argumentos simples para manter desempenho e clareza.",
"next_bridge": "Depois de selecionar pais pelo conteúdo, a próxima aula apresenta os pseudo-elementos ::before e ::after, que criam enfeites e detalhes visuais sem adicionar nada ao HTML.",
},
{
"number": 54,
"title": "Pseudo-elementos: before e after",
"objective": "Ao final desta aula você saberá criar conteúdo decorativo com ::before e ::after, posicionar esses pseudo-elementos, montar aspas, marcadores e selos, e reconhecer quando o conteúdo deve ficar no HTML por acessibilidade.",
"explanation": [
"Pseudo-elementos são partes fictícias de um elemento que o CSS consegue estilizar como se existissem no HTML. Os mais famosos, ::before e ::after, inserem uma caixa antes e depois do conteúdo do elemento. Para existirem, eles precisam da propriedade content, nem que seja com texto vazio: sem content, nada é gerado. Com content: \"★\" você coloca uma estrela antes de cada item favorito; com content: \"\" e dimensões próprias, cria uma barrinha colorida, um círculo ou um selo. É decoração pura, separada da estrutura, exatamente como o CSS promete.",
"Como são caixas de verdade, ::before e ::after aceitam praticamente qualquer propriedade: fundo, borda, sombra, transformação e posicionamento. O padrão mais usado é tornar o elemento pai position: relative e o pseudo-elemento position: absolute, permitindo pendurar um selo no canto de um cartão ou uma setinha numa dica flutuante. Outro clássico é o sublinhado animado de links, em que ::after é uma linha que cresce no hover. Também servem para limpar floats com o famoso clearfix, embora hoje Flexbox e Grid tenham reduzido essa necessidade.",
"Um cuidado essencial é a acessibilidade: conteúdo inserido por content pode ser lido por alguns leitores de tela, mas de forma inconsistente, e some se o CSS não carregar. Portanto, informação importante nunca deve viver só num pseudo-elemento: um selo escrito Novo que comunica uma promoção precisa estar no HTML, ou ao menos ter texto alternativo acessível. Use ::before e ::after para enfeite, separadores, aspas decorativas e ícones redundantes. Da mesma forma, eles não são selecionáveis nem clicáveis separadamente, o que reforça seu papel decorativo.",
"Além do par famoso, a família inclui ::first-line e ::first-letter, que estilizam a primeira linha e a primeira letra de um parágrafo, perfeitos para capitulares de revista; ::selection, que muda a cor do texto selecionado pelo mouse; ::placeholder, para o texto de dica dos campos; e ::marker, para o marcador das listas. A sintaxe moderna usa dois-pontos duplos para distinguir pseudo-elementos de pseudo-classes, embora os navegadores ainda aceitem a forma antiga com um só. Adote os dois-pontos e seu código comunica a intenção com clareza.",
],
"code": """<blockquote class="citacao">
  <p>Programar é transformar ideias em coisas que funcionam.</p>
</blockquote>
<ul class="beneficios">
  <li>Aulas passo a passo</li>
  <li>Exercícios com gabarito</li>
  <li>Projetos reais</li>
</ul>

<style>
.citacao { position: relative; font-family: Georgia, serif; font-size: 1.3rem;
  padding: 1.5rem 1.5rem 1.5rem 3.5rem; background: #faf3ec; border-radius: 12px; }
.citacao::before { content: "“"; position: absolute; left: 0.8rem; top: -0.4rem;
  font-size: 4rem; color: #c97b3d; }
.beneficios { list-style: none; padding: 0; font-family: sans-serif; }
.beneficios li { position: relative; padding-left: 1.8rem; margin: 0.5rem 0; }
.beneficios li::before { content: "✓"; position: absolute; left: 0;
  color: #2e9e5b; font-weight: 700; }
</style>""",
"code_explanation": [
"`.citacao::before` com `content: \"“\"` — gera a aspa gigante decorativa sem poluir o HTML da citação.",
"`position: relative` na citação e `position: absolute` no ::before — prendem a aspa no canto superior esquerdo do bloco.",
"`.beneficios li::before` com `content: \"✓\"` — cada item ganha um sinal de certo verde, substituindo o marcador padrão removido com list-style: none.",
"`padding-left: 1.8rem` nos itens — abre espaço para o sinal não ficar sobre o texto.",
],
"example2_title": "Aplicando num cartão de produto de uma papelaria",
"example2_context": "Uma papelaria quer destacar cadernos em promoção com uma fita no canto do cartão e um sublinhado animado no link de compra. A palavra Promoção já está no HTML para leitores de tela; a fita é só o enfeite.",
"code2": """<article class="produto">
  <span class="selo">Promoção</span>
  <h3>Caderno pautado</h3>
  <p>De <s>R$ 40,00</s> por <strong>R$ 29,90</strong></p>
  <a class="comprar" href="#">Comprar agora</a>
</article>

<style>
.produto { position: relative; overflow: hidden; max-width: 280px;
  border: 1px solid #e2d5c8; border-radius: 12px; padding: 1.2rem; font-family: sans-serif; }
.selo { position: absolute; top: 1rem; right: -2.2rem; transform: rotate(45deg);
  background: #d64545; color: #fff; padding: 0.25rem 2.5rem; font-size: 0.8rem; }
.comprar { position: relative; color: #3457d5; text-decoration: none; font-weight: 700; }
.comprar::after { content: ""; position: absolute; left: 0; bottom: -3px;
  width: 100%; height: 3px; background: #3457d5; transform: scaleX(0);
  transform-origin: left; transition: transform 0.3s ease; }
.comprar:hover::after, .comprar:focus-visible::after { transform: scaleX(1); }
</style>""",
"example2_explanation": "A fita usa um span real, porque a informação Promoção importa, girado com transform e cortado pelo overflow: hidden do cartão. Já o sublinhado do link é um ::after vazio que cresce de scaleX(0) para scaleX(1) no hover e também no foco pelo teclado, mostrando a divisão correta: significado no HTML, enfeite no pseudo-elemento. A transição suave será o tema da próxima aula.",
"hands_on": [
"Crie o arquivo pseudo.html com a citação e a lista de benefícios e confira as aspas e os sinais de certo.",
"Remova a propriedade content do ::before da citação e observe o pseudo-elemento desaparecer por completo.",
"Troque o sinal ✓ por uma bolinha feita só com CSS: content vazio, largura, altura, fundo e border-radius de 50%.",
"Monte o cartão da papelaria e ajuste o ângulo da fita de 45deg para 35deg, notando o efeito no canto.",
"Passe o mouse sobre o link Comprar agora e depois navegue até ele com Tab para ver o sublinhado nos dois casos.",
"Selecione um trecho de texto da página e, em seguida, adicione uma regra ::selection com fundo amarelo para comparar.",
],
"exercise": "Crie um título de seção com uma barrinha colorida antes do texto usando ::before, e uma lista de links externos em que cada link ganha uma seta ↗ depois do texto com ::after. O HTML não deve conter a barrinha nem as setas.",
"solution_code": """<h2 class="secao">Nossos cursos</h2>
<ul class="links">
  <li><a href="https://exemplo.com">Documentação</a></li>
  <li><a href="https://exemplo.org">Comunidade</a></li>
</ul>
<style>
.secao { display: flex; align-items: center; gap: 0.6rem; font-family: sans-serif; }
.secao::before { content: ""; width: 6px; height: 1.4em;
  background: #c97b3d; border-radius: 3px; }
.links a { color: #3457d5; font-family: sans-serif; }
.links a::after { content: " ↗"; font-size: 0.85em; }
</style>""",
"solution_explanation": "A barrinha é um ::before vazio com dimensões e fundo, alinhada ao título pelo Flexbox, e a seta é um ::after com texto decorativo. O acerto se vê no HTML limpo: só o título e os links, enquanto todo o enfeite vive no CSS e some sem quebrar o conteúdo se a folha de estilos falhar.",
"challenge": "Monte um balão de conversa com uma setinha feita de bordas num ::after: um quadrado girado a 45 graus com o mesmo fundo do balão, posicionado na parte inferior. Depois, crie uma capitular com ::first-letter num parágrafo de artigo.",
"common_error": "O erro clássico é estilizar ::before com cor e tamanho, mas esquecer a propriedade content, e então nada aparecer. Diagnóstico: no inspetor, o pseudo-elemento nem é listado quando falta content. Correção: adicione content: \"\" para enfeites sem texto, ou content com o símbolo desejado, e só então ajuste posição e dimensões.",
"quiz": [
{"question": "Qual propriedade é obrigatória para ::before e ::after existirem?", "answer": "A propriedade content, mesmo que vazia.", "explanation": "Sem content o navegador não gera a caixa do pseudo-elemento, e nenhum outro estilo tem efeito."},
{"question": "Por que um selo escrito Novo não deve ser só um ::after?", "answer": "Porque é informação importante e o conteúdo de pseudo-elementos pode não ser lido por leitores de tela nem aparecer sem CSS.", "explanation": "Pseudo-elementos são para decoração; significado deve estar no HTML."},
{"question": "Qual pseudo-elemento estiliza o marcador de uma lista?", "answer": "::marker.", "explanation": "Ele controla cor, tamanho e até o conteúdo do marcador dos itens de lista."},
],
"summary": "::before e ::after criam caixas decorativas antes e depois do conteúdo, sempre com a propriedade content, e podem ser posicionadas como selos, aspas, marcadores e sublinhados animados. A família inclui ainda ::first-letter, ::selection, ::placeholder e ::marker. Informação importante continua morando no HTML.",
"next_bridge": "Você já viu um sublinhado crescer suavemente no exemplo da papelaria. Na próxima aula, as transições serão o tema central: como animar mudanças de estado com duração, ritmo e atraso.",
},
{
"number": 55,
"title": "Transições suaves",
"objective": "Ao final desta aula você saberá animar mudanças de estado com transition, escolhendo propriedades, duração, função de ritmo e atraso. Você criará efeitos de hover e foco agradáveis sem prejudicar desempenho nem acessibilidade.",
"explanation": [
"Sem transição, quando o mouse passa sobre um botão, a cor troca de forma instantânea, num corte seco. A propriedade transition pede ao navegador para interpolar os valores entre o estado inicial e o final ao longo de um tempo, criando a sensação de movimento suave. A sintaxe reúne quatro informações: a propriedade a animar, a duração, a função de ritmo e o atraso, como em transition: background-color 0.3s ease 0s. Você pode listar várias propriedades separadas por vírgula, cada uma com seu próprio tempo, e o navegador cuida de todos os quadros intermediários.",
"A função de ritmo, ou timing function, descreve como a velocidade varia durante a transição. O ease começa devagar, acelera no meio e desacelera no fim, imitando movimentos naturais, e é o padrão. O linear mantém velocidade constante, útil para barras de progresso. O ease-in acelera aos poucos, bom para elementos que saem de cena, e o ease-out desacelera ao chegar, ideal para elementos que entram e precisam pousar com suavidade. Para controle fino existe cubic-bezier(), que define uma curva personalizada, mas na maioria dos casos os nomes prontos bastam e comunicam a intenção com clareza.",
"Nem toda propriedade pode ser animada: valores numéricos e cores interpolam bem, como opacity, transform, width e background-color. Já display não tem valores intermediários, por isso mostrar e esconder elementos com transição pede truques como combinar opacity com visibility, que atrasa a troca de visibilidade até o fim do desvanecimento. Também há um cuidado de desempenho: animar transform e opacity é barato porque o navegador resolve na placa gráfica, enquanto animar width, height, top ou margin força o recálculo do layout a cada quadro e pode travar em aparelhos fracos. Prefira mover com transform: translate e escalar com transform: scale.",
"Transição boa é transição discreta: durações entre 150 e 400 milissegundos funcionam para a maioria das interações, pois respondem rápido sem parecer bruscas. Efeitos longos demais fazem a interface parecer lenta e cansam quem usa o site todos os dias. Outro ponto essencial é respeitar quem prefere menos movimento, assunto que voltará na aula de prefers-reduced-motion: por ora, saiba que animações devem ser um tempero, nunca um obstáculo para ler ou clicar. E lembre que a transição deve ser declarada no estado base do elemento, para animar tanto a ida quanto a volta; declarada só no hover, a volta acontece num corte seco.",
],
"code": """<button class="botao">Assinar agora</button>
<a class="cartao-link" href="#">
  <strong>Curso de CSS</strong>
  <span>Do básico ao layout profissional</span>
</a>

<style>
.botao { background: #3457d5; color: #fff; border: none; cursor: pointer;
  padding: 0.8rem 1.6rem; border-radius: 999px; font-size: 1rem;
  transition: background-color 0.25s ease, transform 0.25s ease; }
.botao:hover { background: #27439f; transform: translateY(-2px); }
.botao:active { transform: translateY(0); }
.cartao-link { display: grid; gap: 0.3rem; max-width: 300px; margin-top: 1rem;
  padding: 1rem; border: 1px solid #d7dde8; border-radius: 12px;
  color: inherit; text-decoration: none; font-family: sans-serif;
  transition: box-shadow 0.3s ease-out, transform 0.3s ease-out; }
.cartao-link:hover, .cartao-link:focus-visible {
  box-shadow: 0 12px 24px rgb(0 0 0 / 0.14); transform: translateY(-4px); }
</style>""",
"code_explanation": [
"`transition: background-color 0.25s ease, transform 0.25s ease` — duas propriedades animadas ao mesmo tempo, cada uma com sua duração e ritmo, declaradas no estado base do botão.",
"`.botao:hover` com `transform: translateY(-2px)` — o botão sobe dois pixels e escurece suavemente ao passar o mouse.",
"`.botao:active` — ao clicar, o botão volta à posição original, dando a sensação física de ser pressionado.",
"`.cartao-link:hover, .cartao-link:focus-visible` — o cartão levanta com sombra tanto no mouse quanto no foco pelo teclado, sem excluir ninguém.",
],
"example2_title": "Aplicando no menu de um restaurante",
"example2_context": "O site de um restaurante tem itens de cardápio que revelam a descrição ao passar o mouse. A equipe quer um desvanecimento elegante, sem que o texto empurre o restante da página.",
"code2": """<article class="prato">
  <h3>Risoto de cogumelos</h3>
  <p class="descricao">Arroz arbóreo, cogumelos frescos e parmesão.</p>
  <strong>R$ 58,00</strong>
</article>

<style>
.prato { max-width: 320px; padding: 1rem; border: 1px solid #e2d5c8;
  border-radius: 12px; font-family: sans-serif; }
.prato .descricao { opacity: 0; visibility: hidden; transform: translateY(6px);
  transition: opacity 0.35s ease, transform 0.35s ease, visibility 0s linear 0.35s; }
.prato:hover .descricao, .prato:focus-within .descricao {
  opacity: 1; visibility: visible; transform: translateY(0);
  transition-delay: 0s; }
</style>""",
"example2_explanation": "A descrição começa invisível com opacity zero, deslocada seis pixels para baixo e com visibility hidden para não ser clicável nem lida fora de hora. Ao passar o mouse, ela sobe e aparece; o truque está em animar visibility com atraso de 0.35s na saída, para o desvanecimento terminar antes de o elemento sumir de vez. O :focus-within garante o mesmo efeito para quem navega pelo teclado. Note que o espaço da descrição já existe no layout, então nada pula na tela.",
"hands_on": [
"Crie o arquivo transicoes.html com o botão e o cartão do primeiro exemplo e passe o mouse devagar sobre cada um.",
"Mova a declaração transition para dentro da regra :hover do botão e observe a volta ficar seca ao tirar o mouse.",
"Troque ease por linear, ease-in e ease-out, comparando a sensação de cada ritmo no mesmo efeito.",
"Aumente a duração para 1.5s e perceba como a interface parece lenta; depois volte para algo entre 0.2s e 0.4s.",
"Monte o prato do restaurante e teste revelar a descrição com o mouse e com a tecla Tab.",
"No inspetor, ative a emulação de movimento reduzido nas ferramentas de renderização e anote o que você gostaria que mudasse.",
],
"exercise": "Crie um botão de favorito com um coração que, ao passar o mouse ou receber foco, cresce de tamanho e muda de cor suavemente em 0.3 segundos. Ao ser clicado, ele deve encolher levemente, como se fosse pressionado. Use transform em vez de alterar largura e altura.",
"solution_code": """<button class="favorito" aria-label="Favoritar">♥</button>
<style>
.favorito { font-size: 1.6rem; background: none; border: 2px solid #d7dde8;
  border-radius: 50%; width: 3.2rem; height: 3.2rem; cursor: pointer;
  color: #8a97a8; transition: transform 0.3s ease, color 0.3s ease,
    border-color 0.3s ease; }
.favorito:hover, .favorito:focus-visible {
  transform: scale(1.12); color: #d64545; border-color: #d64545; }
.favorito:active { transform: scale(0.94); }
</style>""",
"solution_explanation": "A solução anima transform e cores a partir do estado base, então a ida e a volta são suaves, e o :active encolhe o botão no clique. O acerto se confirma pelo movimento contínuo nos dois sentidos e pelo foco pelo teclado produzir o mesmo efeito do mouse, sem nenhum salto de layout.",
"challenge": "Crie uma galeria em que cada foto começa em preto e branco com filter: grayscale(1) e ganha cor e leve zoom no hover, com durações diferentes para cor e zoom. Depois, adicione um atraso escalonado usando transition-delay em três cartões lado a lado.",
"common_error": "O erro mais comum é declarar a transition apenas dentro do :hover, o que anima a entrada mas faz a saída acontecer num corte instantâneo. Diagnóstico: passe o mouse e tire devagar; se só um sentido é suave, achou o problema. Correção: mova a transition para a regra base do elemento, deixando no :hover apenas os valores finais.",
"quiz": [
{"question": "Onde a transition deve ser declarada para animar ida e volta?", "answer": "No estado base do elemento, fora do :hover.", "explanation": "Assim o navegador conhece a animação nos dois sentidos; no :hover ela só vale na entrada."},
{"question": "Por que animar transform é melhor do que animar width?", "answer": "Porque transform e opacity são resolvidos pela placa gráfica, sem recalcular o layout a cada quadro.", "explanation": "Animar width força recálculo de layout e pode travar em aparelhos mais fracos."},
{"question": "Qual função de ritmo desacelera ao chegar, ideal para elementos que entram?", "answer": "ease-out.", "explanation": "Ela começa rápida e pousa com suavidade, sensação natural para algo que aparece."},
],
"summary": "A transition interpola valores entre estados com duração, ritmo e atraso, e deve morar na regra base para animar ida e volta. Prefira transform e opacity pelo desempenho, durações curtas entre 150 e 400 milissegundos e o mesmo cuidado com foco pelo teclado que você tem com o mouse.",
"next_bridge": "As transições já usaram translate e scale sem cerimônia. Na próxima aula, as transformações 2D ganham o palco: girar, inclinar, mover e combinar funções com transform-origin.",
},
{
"number": 56,
"title": "Transformações 2D",
"objective": "Ao final desta aula você saberá mover, girar, escalar e inclinar elementos com transform, combinar várias funções numa só declaração e controlar o ponto de origem com transform-origin. Você entenderá por que transformações não afetam o layout dos vizinhos.",
"explanation": [
"A propriedade transform altera a apresentação visual de um elemento sem mudar o espaço que ele ocupa no layout: os vizinhos continuam se comportando como se ele estivesse no lugar original. As funções 2D principais são translate(x, y) para mover, rotate() para girar em graus, scale() para ampliar ou reduzir e skew() para inclinar. Um selo girado a 45 graus, um cartão que levanta no hover e uma foto que dá zoom dentro da moldura são todos transformações. Como o navegador resolve transform na placa gráfica, ele é a ferramenta preferida para movimento, junto com opacity.",
"Várias funções podem ser combinadas numa única declaração, separadas por espaço, e a ordem importa muito: transform: translateX(40px) rotate(45deg) primeiro move e depois gira em torno do novo centro, enquanto rotate(45deg) translateX(40px) gira primeiro e move na direção do eixo já girado, terminando num lugar diferente. Pense em instruções para um robô: vire e ande não é o mesmo que ande e vire. Quando um efeito sai do lugar esperado, quase sempre a causa é a ordem das funções ou o ponto de origem, e não um defeito do navegador.",
"O transform-origin define o ponto em torno do qual a transformação acontece, como o pino que prende um papel ao girar. O padrão é o centro do elemento, 50% 50%. Com transform-origin: left center, um sublinhado cresce a partir da esquerda; com top left, um menu suspenso pode desdobrar a partir do canto superior. Valores podem ser palavras-chave, porcentagens ou medidas, e mudar a origem muda completamente a sensação do movimento, mesmo com as mesmas funções. Experimentar origens diferentes é a forma mais rápida de entender transformações de verdade.",
"Alguns detalhes práticos completam o quadro. Porcentagens em translate referem-se ao tamanho do próprio elemento, truque clássico para centralizar algo com position absolute em 50% e translate(-50%, -50%). Elementos inline não aceitam transformações, então links e spans precisam de display inline-block ou block para girar ou escalar. E uma transformação cria um novo contexto de empilhamento, o que pode afetar z-index e elementos fixos dentro dele. Nada disso é motivo para evitar transform; é apenas o mapa do terreno para usar a ferramenta com confiança.",
],
"code": """<div class="palco">
  <div class="caixa mover">mover</div>
  <div class="caixa girar">girar</div>
  <div class="caixa escalar">escalar</div>
  <div class="caixa inclinar">inclinar</div>
</div>

<style>
.palco { display: flex; gap: 2.5rem; padding: 3rem 1rem; font-family: sans-serif; }
.caixa { width: 90px; height: 90px; display: grid; place-items: center;
  background: #3457d5; color: #fff; border-radius: 10px;
  transition: transform 0.4s ease; }
.mover:hover { transform: translate(14px, -14px); }
.girar:hover { transform: rotate(18deg); }
.escalar:hover { transform: scale(1.18); }
.inclinar:hover { transform: skewX(-12deg); }
</style>""",
"code_explanation": [
"`transform: translate(14px, -14px)` — move a caixa 14 pixels para a direita e 14 para cima, sem empurrar as vizinhas.",
"`transform: rotate(18deg)` — gira a caixa 18 graus no sentido horário em torno do centro, que é a origem padrão.",
"`transform: scale(1.18)` — amplia a caixa para 118% do tamanho, crescendo a partir do centro.",
"`transform: skewX(-12deg)` — inclina a caixa no eixo horizontal, como letras em itálico exagerado.",
"`transition: transform 0.4s ease` na regra base — faz as quatro transformações acontecerem suavemente na ida e na volta.",
],
"example2_title": "Aplicando nas fotos de um álbum de viagens",
"example2_context": "Um blog de viagens mostra fotos como polaroides levemente tortas sobre a mesa. Ao passar o mouse, a foto endireita, cresce um pouco e fica acima das outras, como se fosse pega na mão.",
"code2": """<div class="album">
  <figure class="foto foto-a"><img src="praia.jpg" alt="Praia ao entardecer"><figcaption>Praia do Forte</figcaption></figure>
  <figure class="foto foto-b"><img src="montanha.jpg" alt="Montanha com neblina"><figcaption>Serra Verde</figcaption></figure>
  <figure class="foto foto-c"><img src="cidade.jpg" alt="Rua antiga da cidade"><figcaption>Centro histórico</figcaption></figure>
</div>

<style>
.album { display: flex; gap: 1rem; padding: 2rem; background: #f3ede4; }
.foto { background: #fff; padding: 0.6rem 0.6rem 1.4rem; margin: 0;
  box-shadow: 0 6px 16px rgb(0 0 0 / 0.18); font-family: sans-serif;
  transition: transform 0.35s ease, box-shadow 0.35s ease; }
.foto img { display: block; width: 180px; height: 130px; object-fit: cover; }
.foto-a { transform: rotate(-4deg); }
.foto-b { transform: rotate(2deg) translateY(8px); }
.foto-c { transform: rotate(-2deg); }
.foto:hover { transform: rotate(0deg) scale(1.06); position: relative; z-index: 1;
  box-shadow: 0 16px 32px rgb(0 0 0 / 0.25); }
</style>""",
"example2_explanation": "Cada foto nasce com uma rotação diferente, e a do meio combina rotate com translateY para parecer jogada sobre a mesa. No hover, a transformação é substituída por rotate(0deg) scale(1.06): repare que é preciso declarar a lista completa de novo, porque transform não soma com a declaração anterior, ele a substitui. O z-index com position relative garante que a foto ampliada passe por cima das vizinhas.",
"hands_on": [
"Crie o arquivo transform2d.html com as quatro caixas e passe o mouse sobre cada uma, nomeando o efeito em voz alta.",
"Na caixa de girar, adicione transform-origin: top left e observe como o giro passa a acontecer em torno do canto.",
"Combine translate e rotate numa caixa só e depois inverta a ordem das funções, comparando o ponto final.",
"Monte o álbum de fotos com imagens suas ou blocos coloridos e ajuste os ângulos até parecer natural.",
"Centralize um aviso usando position absolute com top e left em 50% e translate(-50%, -50%).",
"Tente girar um link inline sem mudar o display e confirme que nada acontece; depois aplique inline-block.",
],
"exercise": "Crie um selo circular com o texto Novo posicionado no canto de um cartão, girado a -12 graus. No hover do cartão, o selo deve endireitar e crescer para 115% com transição suave, usando transform-origin no centro do selo.",
"solution_code": """<article class="cartao">
  <span class="selo">Novo</span>
  <h3>Curso de Grid</h3>
  <p>Layouts bidimensionais sem sofrimento.</p>
</article>
<style>
.cartao { position: relative; max-width: 280px; padding: 1.4rem;
  border: 1px solid #d7dde8; border-radius: 12px; font-family: sans-serif; }
.selo { position: absolute; top: -14px; right: -14px; width: 56px; height: 56px;
  display: grid; place-items: center; border-radius: 50%;
  background: #d64545; color: #fff; font-weight: 700;
  transform: rotate(-12deg); transform-origin: center;
  transition: transform 0.3s ease; }
.cartao:hover .selo { transform: rotate(0deg) scale(1.15); }
</style>""",
"solution_explanation": "O selo é posicionado no canto com absolute e nasce girado; no hover do cartão, a nova lista de funções substitui a anterior endireitando e ampliando. O acerto se vê no movimento contínuo e no fato de o cartão não mudar de tamanho nem empurrar o conteúdo vizinho.",
"challenge": "Crie um botão com uma seta que desliza para a direita no hover usando translateX, e um ícone de menu hambúrguer cujas três barrinhas se transformam num X com rotate e translate combinados.",
"common_error": "O erro mais comum é declarar transform duas vezes esperando que os efeitos se somem, como transform: rotate(10deg) numa regra e transform: scale(1.1) em outra: a segunda substitui a primeira. Diagnóstico: inspecione o elemento e veja qual declaração venceu na cascata. Correção: escreva todas as funções juntas na mesma declaração, na ordem desejada.",
"quiz": [
{"question": "Transformações afetam o espaço do elemento no layout?", "answer": "Não; os vizinhos se comportam como se o elemento estivesse no lugar e tamanho originais.", "explanation": "O transform é apenas visual, o que o torna ideal para movimento sem rearranjar a página."},
{"question": "Por que a ordem das funções em transform importa?", "answer": "Porque cada função é aplicada sobre o resultado da anterior, mudando eixos e posições.", "explanation": "Girar e depois mover leva a um ponto diferente de mover e depois girar."},
{"question": "Qual é o transform-origin padrão?", "answer": "O centro do elemento, equivalente a 50% 50%.", "explanation": "É em torno desse ponto que rotações e escalas acontecem se nada for declarado."},
],
"summary": "Com transform você move, gira, escala e inclina elementos sem afetar o layout, combinando funções numa só declaração em que a ordem importa. O transform-origin controla o ponto de giro ou crescimento, e porcentagens no translate se referem ao próprio elemento. É a base de quase todo movimento moderno em CSS.",
"next_bridge": "Na próxima aula, as transformações ganham profundidade: rotateX, rotateY, perspectiva e cartões que viram como cartas na mesa.",
},
{
"number": 57,
"title": "Transformações 3D e perspectiva",
"objective": "Ao final desta aula você saberá girar elementos nos eixos X e Y, aplicar perspectiva para criar profundidade, preservar o espaço 3D dos filhos com transform-style e esconder a face traseira com backface-visibility. Você construirá um cartão que vira.",
"explanation": [
"As transformações 3D acrescentam um eixo de profundidade, o Z, que aponta para fora da tela em direção aos seus olhos. Com rotateX() o elemento gira em torno do eixo horizontal, como uma placa tombando para frente; com rotateY(), gira em torno do eixo vertical, como uma porta ou uma carta virando. Sem perspectiva, porém, esses giros parecem apenas um achatamento, porque falta a sensação de distância: é a perspectiva que faz a parte mais perto parecer maior e a mais longe parecer menor, como na visão humana.",
"A perspectiva pode ser aplicada de duas maneiras. A propriedade perspective no elemento pai define a distância do observador para todos os filhos, criando um ponto de fuga compartilhado, ideal para uma cena com vários objetos. Já a função perspective() dentro do próprio transform aplica o efeito só àquele elemento, com ponto de fuga individual. Valores menores, como 400px, produzem distorção dramática, como olhar de muito perto; valores maiores, como 1200px, geram um efeito sutil e elegante. Para interfaces, algo entre 800px e 1200px costuma ser o ponto doce.",
"O cartão que vira, clássico das interfaces, combina três peças. Primeiro, um contêiner com perspective. Segundo, um elemento interno com transform-style: preserve-3d, que mantém os filhos no mesmo espaço tridimensional em vez de achatá-los, e uma transition para animar o giro. Terceiro, duas faces posicionadas uma sobre a outra, com a face de trás já girada a 180 graus e ambas com backface-visibility: hidden, para que a face virada de costas não apareça espelhada. Ao passar o mouse, o interno gira 180 graus em Y e a face de trás entra em cena.",
"Vale um cuidado de uso: efeitos 3D chamam muita atenção e podem causar desconforto em pessoas sensíveis a movimento, além de esconderem conteúdo atrás de uma interação que nem todos descobrem. Use o cartão que vira para informações complementares, nunca para o único caminho até uma ação importante, e garanta que o conteúdo também seja alcançável pelo teclado, por exemplo com :focus-within. Como nas transições, respeitar prefers-reduced-motion é parte do trabalho, e essa aula chegará em breve.",
],
"code": """<div class="cena">
  <div class="carta">
    <div class="face frente">Frente<br>HTML</div>
    <div class="face verso">Verso<br>Estrutura da página</div>
  </div>
</div>

<style>
.cena { width: 220px; height: 300px; perspective: 1000px; font-family: sans-serif; }
.carta { position: relative; width: 100%; height: 100%;
  transform-style: preserve-3d; transition: transform 0.7s ease; }
.cena:hover .carta, .cena:focus-within .carta { transform: rotateY(180deg); }
.face { position: absolute; inset: 0; display: grid; place-items: center;
  text-align: center; border-radius: 16px; color: #fff; font-size: 1.2rem;
  backface-visibility: hidden; }
.frente { background: #e4572e; }
.verso { background: #3457d5; transform: rotateY(180deg); }
</style>""",
"code_explanation": [
"`.cena` com `perspective: 1000px` — define a distância do observador, dando profundidade ao giro da carta.",
"`.carta` com `transform-style: preserve-3d` — mantém frente e verso no mesmo espaço 3D, em vez de achatar os filhos.",
"`.cena:hover .carta` com `transform: rotateY(180deg)` — gira o conjunto meia-volta em torno do eixo vertical, com transição de 0.7s.",
"`.face` com `backface-visibility: hidden` — esconde a face que está de costas, evitando o texto espelhado.",
"`.verso` com `transform: rotateY(180deg)` — a face de trás já nasce virada, pronta para aparecer quando a carta gira.",
],
"example2_title": "Aplicando numa vitrine de uma livraria",
"example2_context": "Uma livraria on-line quer que, ao passar o mouse sobre a capa de um livro, ela incline levemente como se estivesse sendo pega da prateleira, revelando uma sombra mais profunda.",
"code2": """<article class="livro">
  <img src="capa.jpg" alt="Capa do livro Marés do Sul">
  <h3>Marés do Sul</h3>
  <p>Romance · R$ 49,90</p>
</article>

<style>
.livro { max-width: 200px; font-family: sans-serif; perspective: 900px; }
.livro img { width: 100%; border-radius: 6px 14px 14px 6px; display: block;
  box-shadow: 0 8px 18px rgb(0 0 0 / 0.22);
  transition: transform 0.45s ease, box-shadow 0.45s ease; }
.livro:hover img { transform: rotateY(-16deg) rotateX(4deg) translateY(-6px);
  box-shadow: 18px 22px 32px rgb(0 0 0 / 0.28); }
</style>""",
"example2_explanation": "Aqui não há cartão que vira, apenas uma inclinação: rotateY negativo gira a capa como a lombada de um livro sendo puxado, rotateX dá uma leve tombada e translateY levanta o conjunto. A perspective no contêiner é o que transforma o achatamento em profundidade convincente, e a sombra deslocada reforça a ilusão de que o livro saiu da prateleira.",
"hands_on": [
"Crie o arquivo transform3d.html com a carta do primeiro exemplo e passe o mouse para vê-la virar.",
"Remova o backface-visibility e observe o texto espelhado da face de costas durante o giro.",
"Troque a perspective de 1000px para 300px e depois para 2000px, comparando a intensidade da distorção.",
"Remova o transform-style: preserve-3d e note como o efeito quebra, achatando as faces.",
"Monte a capa de livro do segundo exemplo e ajuste os ângulos até o movimento parecer natural.",
"Adicione um link dentro da carta e navegue com Tab para confirmar que :focus-within também vira a carta.",
],
"exercise": "Crie um cartão de memória de estudos com pergunta na frente e resposta no verso, que vira no hover e no foco pelo teclado. Use perspective no contêiner, preserve-3d no elemento interno e backface-visibility nas duas faces.",
"solution_code": """<div class="cena" tabindex="0">
  <div class="carta">
    <div class="face frente">O que faz o display: flex?</div>
    <div class="face verso">Transforma o contêiner num eixo flexível para alinhar os filhos.</div>
  </div>
</div>
<style>
.cena { width: 260px; height: 170px; perspective: 900px; font-family: sans-serif; }
.carta { position: relative; width: 100%; height: 100%;
  transform-style: preserve-3d; transition: transform 0.6s ease; }
.cena:hover .carta, .cena:focus .carta { transform: rotateY(180deg); }
.face { position: absolute; inset: 0; display: grid; place-items: center;
  padding: 1rem; text-align: center; border-radius: 14px;
  backface-visibility: hidden; }
.frente { background: #fff4e0; border: 2px solid #e0a458; }
.verso { background: #e6f6ec; border: 2px solid #2e9e5b; transform: rotateY(180deg); }
</style>""",
"solution_explanation": "A solução reúne as três peças obrigatórias: perspectiva no pai, preserve-3d no interno e faces com verso escondido e já girado. O tabindex torna a cena focável e o :focus vira a carta pelo teclado, critério importante de acerto junto com a ausência de texto espelhado durante o giro.",
"challenge": "Monte um cubo simples com três faces visíveis usando rotateX, rotateY e translateZ, dentro de uma cena com perspectiva. Depois, faça o cubo girar lentamente ao passar o mouse, combinando os dois eixos.",
"common_error": "O erro mais comum no cartão que vira é esquecer o transform-style: preserve-3d, e então a face de trás nunca aparece ou aparece achatada. Diagnóstico: se o giro parece um simples espelhamento, verifique o elemento interno no inspetor. Correção: adicione preserve-3d ao interno e confirme perspective no pai e backface-visibility nas faces.",
"quiz": [
{"question": "Para que serve a propriedade perspective no pai?", "answer": "Ela define a distância do observador e cria a sensação de profundidade para os filhos girados.", "explanation": "Sem perspectiva, rotateX e rotateY parecem apenas achatamento, sem parte perto maior e longe menor."},
{"question": "Qual o papel de backface-visibility: hidden?", "answer": "Esconder a face quando ela está de costas para o observador.", "explanation": "Isso evita ver o conteúdo espelhado da outra face durante o giro do cartão."},
{"question": "Por que a face de trás já nasce com rotateY(180deg)?", "answer": "Para ficar orientada corretamente quando o conjunto gira meia-volta.", "explanation": "Somando os dois giros de 180 graus, o verso termina de frente para o observador."},
],
"summary": "Transformações 3D giram nos eixos X e Y e ganham profundidade com perspective, seja no pai, seja como função. O cartão que vira combina perspectiva, preserve-3d, faces sobrepostas com backface-visibility e o verso pré-girado. Use com moderação e garanta acesso pelo teclado.",
"next_bridge": "Transições animam entre dois estados; mas e quando o movimento precisa ter vários passos e se repetir sozinho? Na próxima aula entram as animações com keyframes.",
},
{
"number": 58,
"title": "Animações com keyframes",
"objective": "Ao final desta aula você saberá definir animações com @keyframes, aplicá-las com a propriedade animation, controlar repetição e direção, e criar efeitos como pulsar, flutuar e girar um carregador.",
"explanation": [
"Uma transição anima a ida de um estado a outro quando algo muda, como o hover. Uma animação com keyframes vai além: você descreve uma linha do tempo com vários quadros-chave e o navegador interpola entre eles, podendo repetir para sempre, mesmo sem nenhuma interação. A definição usa a regra @keyframes com um nome escolhido por você e blocos de porcentagem: 0% é o início, 100% é o fim, e você pode inserir quantos passos intermediários quiser, como 50% para o ponto mais alto de um salto. As palavras from e to são atalhos para 0% e 100%.",
"Para aplicar, usa-se a propriedade animation, que reúne nome, duração, ritmo, atraso, número de repetições e direção: animation: flutuar 3s ease-in-out infinite alternate. O infinite faz repetir sem parar; um número, como 3, repete três vezes. A direção alternate faz a animação ir e voltar, perfeita para um elemento que flutua para cima e para baixo sem saltos. Já reverse toca de trás para frente, e alternate-reverse combina as duas ideias. Separar a definição dos keyframes da aplicação permite reutilizar a mesma animação em vários elementos com durações diferentes.",
"Os usos clássicos são o indicador de carregamento girando com rotate de 0 a 360 graus, o coração que pulsa com scale, o ponto de notificação que chama atenção e a entrada suave de elementos ao carregar a página, combinando opacity e translateY. Como nas transições, prefira animar transform e opacity pelo desempenho; animar width, top ou margin em loop pode travar a página inteira. Também é possível animar várias propriedades em cada quadro-chave e até trocar cores de fundo ao longo do caminho, criando efeitos ricos com pouco código.",
"Animação em loop exige responsabilidade: movimento constante distrai, consome bateria e pode incomodar pessoas sensíveis. Reserve loops para indicadores de estado, como carregando, e para detalhes discretos, nunca para texto que precisa ser lido. Quando a animação termina, o elemento volta ao estilo normal, a menos que você peça para ele manter o último quadro, assunto da próxima aula com fill mode. E, como sempre, quem prefere movimento reduzido deve receber uma versão calma da página.",
],
"code": """<div class="carregando" role="status" aria-label="Carregando"></div>
<p class="aviso">Sincronizando seus dados…</p>
<span class="coracao" aria-hidden="true">♥</span>

<style>
.carregando { width: 48px; height: 48px; border-radius: 50%;
  border: 6px solid #d7dde8; border-top-color: #3457d5;
  animation: girar 0.9s linear infinite; }
@keyframes girar {
  to { transform: rotate(360deg); }
}
.aviso { font-family: sans-serif; animation: piscar 1.6s ease-in-out infinite alternate; }
@keyframes piscar {
  from { opacity: 0.35; }
  to { opacity: 1; }
}
.coracao { display: inline-block; font-size: 2rem; color: #d64545;
  animation: pulsar 1.2s ease-in-out infinite; }
@keyframes pulsar {
  0%, 100% { transform: scale(1); }
  30% { transform: scale(1.25); }
  45% { transform: scale(1.05); }
  60% { transform: scale(1.18); }
}
</style>""",
"code_explanation": [
"`@keyframes girar` com apenas o quadro `to` — o navegador parte do estado atual, sem rotação, e gira até 360 graus.",
"`animation: girar 0.9s linear infinite` — o carregador gira em ritmo constante, sem parar, como um relógio.",
"`animation: piscar 1.6s ease-in-out infinite alternate` — o aviso desvanece e volta, porque alternate inverte a direção a cada repetição.",
"`@keyframes pulsar` com quadros em 0%, 30%, 45%, 60% e 100% — dois batimentos de tamanhos diferentes imitam um coração de verdade.",
"`role=\"status\"` e `aria-label` no carregador — comunicam o estado a leitores de tela, já que o giro é só visual.",
],
"example2_title": "Aplicando na entrada de uma página de curso",
"example2_context": "A página inicial de um curso quer que o título, o subtítulo e o botão entrem em cascata ao carregar, subindo suavemente um após o outro, para guiar o olhar de quem chega.",
"code2": """<section class="hero">
  <h1 class="entra d1">Aprenda CSS de verdade</h1>
  <p class="entra d2">Projetos reais, passo a passo, sem decoreba.</p>
  <a class="entra d3 botao" href="#">Começar agora</a>
</section>

<style>
.hero { font-family: sans-serif; padding: 3rem 1.5rem; }
.entra { opacity: 0; animation: subir 0.7s ease-out forwards; }
.d1 { animation-delay: 0.1s; }
.d2 { animation-delay: 0.3s; }
.d3 { animation-delay: 0.5s; }
@keyframes subir {
  from { opacity: 0; transform: translateY(24px); }
  to { opacity: 1; transform: translateY(0); }
}
.botao { display: inline-block; background: #3457d5; color: #fff;
  padding: 0.8rem 1.6rem; border-radius: 999px; text-decoration: none; }
</style>""",
"example2_explanation": "Os três elementos compartilham a mesma animação subir, mas cada um tem um animation-delay maior, criando a cascata. O opacity inicial zero evita o clarão do conteúdo antes da animação, e o forwards, que estudaremos a fundo na próxima aula, mantém o estado final visível. Repare como uma única definição de keyframes serve para a página inteira, mudando só o atraso.",
"hands_on": [
"Crie o arquivo keyframes.html com o carregador, o aviso e o coração, e observe os três ritmos diferentes.",
"Troque o linear do carregador por ease e perceba como o giro passa a acelerar e frear, parecendo quebrado.",
"Remova o alternate do aviso piscando e veja o salto brusco quando a animação recomeça.",
"Altere os quadros do pulsar para um único batimento e compare a sensação com a versão dupla.",
"Monte a entrada em cascata do segundo exemplo e ajuste os atrasos para 0s, 0.15s e 0.3s.",
"Pause uma animação no inspetor, na aba de animações do navegador, e arraste a linha do tempo quadro a quadro.",
],
"exercise": "Crie um ponto de notificação sobre um ícone de sino que balança como um sino de verdade: gira 12 graus para um lado, volta, gira 8 para o outro e assenta, repetindo a cada 2.5 segundos com uma pausa entre os balanços. Dica: concentre o movimento nos primeiros 40% dos keyframes e deixe o restante parado.",
"solution_code": """<span class="sino" aria-hidden="true">🔔</span>
<style>
.sino { display: inline-block; font-size: 2.2rem;
  transform-origin: top center;
  animation: balancar 2.5s ease-in-out infinite; }
@keyframes balancar {
  0%, 40%, 100% { transform: rotate(0deg); }
  10% { transform: rotate(12deg); }
  20% { transform: rotate(-9deg); }
  30% { transform: rotate(5deg); }
}
</style>""",
"solution_explanation": "O transform-origin no topo faz o sino pendurar e balançar como um pêndulo, e os quadros de 40% a 100% parados criam a pausa entre um balanço e outro sem precisar de atraso. O acerto se vê no movimento que nasce, diminui e descansa, em vez de balançar sem parar como um metrônomo.",
"challenge": "Crie uma barra de progresso indeterminada: um trilho com um segmento que desliza da esquerda para a direita e some, em loop, usando translateX e keyframes com três quadros. Depois, faça três pontinhos de digitando subirem em sequência com atrasos diferentes.",
"common_error": "Um erro comum é definir os @keyframes mas esquecer de aplicar a animation no elemento, ou errar o nome da animação na hora de aplicar, e nada se mover. Diagnóstico: confira se o nome depois de animation é idêntico ao nome após @keyframes, incluindo maiúsculas. Correção: padronize os nomes em minúsculas com hífen, como subir-suave, e verifique duração maior que zero.",
"quiz": [
{"question": "Qual a diferença entre transição e animação com keyframes?", "answer": "A transição anima entre dois estados quando algo muda; a animação segue uma linha do tempo com vários quadros e pode repetir sozinha.", "explanation": "Keyframes permitem passos intermediários, loops e direção alternada sem interação."},
{"question": "O que faz a direção alternate?", "answer": "Faz a animação ir e voltar, invertendo a direção a cada repetição.", "explanation": "É ideal para flutuar e piscar sem saltos bruscos no recomeço."},
{"question": "Por que o carregador usa linear e não ease?", "answer": "Porque o giro precisa de velocidade constante; ease aceleraria e frearia a cada volta.", "explanation": "Ritmo constante comunica progresso contínuo e não parece travado."},
],
"summary": "Com @keyframes você descreve quadros em porcentagens e com animation controla duração, ritmo, atraso, repetições e direção. Loops servem para carregadores, pulsos e entradas em cascata, sempre animando transform e opacity pelo desempenho e com moderação para não distrair.",
"next_bridge": "Na próxima aula você vai dominar o ritmo fino das animações: funções de tempo, atrasos negativos, fill mode para segurar o quadro final e como pausar no hover.",
},
{
"number": 59,
"title": "Ritmo da animação: timing, delay e fill mode",
"objective": "Ao final desta aula você saberá ajustar o ritmo de animações e transições com funções de tempo, usar atrasos positivos e negativos, controlar o antes e o depois com animation-fill-mode e pausar animações com animation-play-state.",
"explanation": [
"A função de ritmo decide como o tempo se distribui ao longo da animação: se o movimento começa rápido e pousa devagar, ou o contrário. Além de ease, linear, ease-in, ease-out e ease-in-out, existe o cubic-bezier(x1, y1, x2, y2), que desenha uma curva personalizada e permite até ultrapassar o destino e voltar, criando um efeito elástico quando os valores de y saem do intervalo entre 0 e 1. Para passos discretos, como um relógio de ponteiro ou um personagem em pixel art, a função steps() divide a animação em degraus, sem interpolação suave entre eles.",
"O atraso, animation-delay, espera antes de começar, e é a base dos efeitos em cascata. O que pouca gente sabe é que o atraso pode ser negativo: animation-delay: -1s faz a animação começar como se já tivesse decorrido um segundo, o que é perfeito para sincronizar vários elementos em loop sem esperar a primeira volta, como ondas ou pontinhos de digitando. Em transições, o atraso também existe e serve, por exemplo, para um menu suspenso não fechar instantaneamente quando o mouse escapa por um instante.",
"O animation-fill-mode controla quais estilos valem antes de a animação começar e depois que ela termina. Sem ele, durante o atraso o elemento mostra seu estilo normal e, ao terminar, volta a ele, o que pode causar clarões e saltos. Com backwards, o primeiro quadro já vale durante o atraso; com forwards, o último quadro permanece depois do fim; com both, os dois comportamentos se combinam. É o both que torna entradas em cascata confiáveis: o elemento nasce invisível no quadro inicial, espera sua vez e termina visível no quadro final, sem piscar.",
"Completam o kit o animation-play-state, que pausa e retoma a animação, muito usado para congelar um carrossel ou um letreiro quando o mouse passa por cima, e o animation-iteration-count, que aceita números fracionários como 2.5 para parar no meio de um ciclo. Também é possível declarar várias animações no mesmo elemento, separadas por vírgula, cada uma cuidando de uma propriedade, como flutuar e piscar ao mesmo tempo. O cuidado é não transformar a página num parque de diversões: ritmo bem escolhido é aquele que a pessoa percebe como natural, não como espetáculo.",
],
"code": """<div class="pontos" aria-hidden="true">
  <span></span><span></span><span></span>
</div>
<div class="letreiro"><p>Matrículas abertas · Turmas de HTML, CSS e JavaScript ·</p></div>

<style>
.pontos { display: flex; gap: 0.45rem; padding: 1rem; }
.pontos span { width: 14px; height: 14px; border-radius: 50%; background: #3457d5;
  animation: pular 1.2s ease-in-out infinite; }
.pontos span:nth-child(2) { animation-delay: -0.8s; }
.pontos span:nth-child(3) { animation-delay: -0.4s; }
@keyframes pular {
  0%, 100% { transform: translateY(0); opacity: 0.5; }
  50% { transform: translateY(-10px); opacity: 1; }
}
.letreiro { overflow: hidden; background: #10204d; color: #fff; font-family: sans-serif; }
.letreiro p { white-space: nowrap; margin: 0; padding: 0.6rem 0;
  animation: deslizar 14s linear infinite; }
.letreiro:hover p { animation-play-state: paused; }
@keyframes deslizar {
  from { transform: translateX(100%); }
  to { transform: translateX(-100%); }
}
</style>""",
"code_explanation": [
"`animation-delay: -0.8s` e `-0.4s` nos pontos — os atrasos negativos fazem cada ponto começar num ponto diferente do ciclo, já sincronizados desde o primeiro instante.",
"`@keyframes pular` com subida em 50% — cada ponto sobe e desce com ease-in-out, criando a onda dos pontinhos de digitando.",
"`animation: deslizar 14s linear infinite` — o letreiro atravessa a tela em velocidade constante, sem acelerar nem frear.",
"`.letreiro:hover p` com `animation-play-state: paused` — passar o mouse congela o letreiro para a pessoa conseguir ler.",
],
"example2_title": "Aplicando nos cartões de uma página de planos",
"example2_context": "Uma página de planos mostra três cartões que entram em cascata ao carregar. Sem cuidado, os cartões piscam visíveis antes da animação e somem ao final; a equipe quer a entrada limpa e o estado final permanente.",
"code2": """<section class="planos">
  <article class="plano p1"><h3>Essencial</h3><p>HTML completo</p></article>
  <article class="plano p2"><h3>Completo</h3><p>HTML, CSS e JavaScript</p></article>
  <article class="plano p3"><h3>Equipes</h3><p>Tudo, para o time inteiro</p></article>
</section>

<style>
.planos { display: flex; gap: 1rem; font-family: sans-serif; }
.plano { border: 1px solid #d7dde8; border-radius: 14px; padding: 1.2rem;
  animation: entrar 0.65s cubic-bezier(0.22, 1, 0.36, 1) both; }
.p1 { animation-delay: 0.05s; }
.p2 { animation-delay: 0.2s; }
.p3 { animation-delay: 0.35s; }
@keyframes entrar {
  from { opacity: 0; transform: translateY(28px) scale(0.97); }
  to { opacity: 1; transform: translateY(0) scale(1); }
}
</style>""",
"example2_explanation": "O segredo está no both do fill mode: durante o atraso de cada cartão, vale o quadro inicial invisível, e depois do fim permanece o quadro final, sem clarão nem desaparecimento. A curva cubic-bezier(0.22, 1, 0.36, 1) é um ease-out mais refinado, que chega rápido e pousa com muita suavidade, sensação de produto bem acabado. Os atrasos curtos criam a cascata sem fazer ninguém esperar.",
"hands_on": [
"Crie o arquivo ritmo.html com os pontinhos e o letreiro, e passe o mouse sobre o letreiro para pausá-lo.",
"Troque os atrasos negativos dos pontos por atrasos positivos e observe a espera inicial até a onda se formar.",
"Monte os cartões de planos e remova o both, recarregando a página para ver o clarão antes da entrada.",
"Teste fill-mode backwards, forwards e both separadamente, anotando o que acontece antes e depois.",
"Substitua a curva cubic-bezier por ease, linear e steps(4) nos cartões, comparando as sensações.",
"Crie um relógio simples com um ponteiro girando usando steps(12) em 12 segundos e veja os degraus.",
],
"exercise": "Crie três barras de habilidade que crescem da largura zero até 90%, 70% e 55% ao carregar, em cascata, permanecendo no tamanho final. Use fill mode both, atrasos diferentes e uma curva ease-out. As barras devem nascer invisíveis, sem clarão.",
"solution_code": """<div class="habilidades">
  <p>HTML</p><div class="trilho"><div class="barra b1"></div></div>
  <p>CSS</p><div class="trilho"><div class="barra b2"></div></div>
  <p>JavaScript</p><div class="trilho"><div class="barra b3"></div></div>
</div>
<style>
.habilidades { font-family: sans-serif; max-width: 420px; }
.trilho { background: #e8edf5; border-radius: 999px; height: 14px; overflow: hidden; }
.barra { height: 100%; background: #3457d5; border-radius: 999px;
  transform-origin: left; animation: crescer 0.9s ease-out both; }
.b1 { width: 90%; animation-delay: 0.1s; }
.b2 { width: 70%; animation-delay: 0.3s; }
.b3 { width: 55%; animation-delay: 0.5s; }
@keyframes crescer {
  from { transform: scaleX(0); }
  to { transform: scaleX(1); }
}
</style>""",
"solution_explanation": "Cada barra já tem sua largura final e a animação apenas escala de zero a um a partir da esquerda, o que é barato para o navegador e não mexe no layout. O both segura o estado inicial durante o atraso e o final depois do término. O acerto se confirma recarregando a página: nenhuma barra aparece cheia antes da hora nem encolhe ao final.",
"challenge": "Crie um selo que entra com efeito elástico usando cubic-bezier com valores de y acima de 1, como cubic-bezier(0.34, 1.56, 0.64, 1), e compare com o mesmo selo usando ease. Depois, combine duas animações no mesmo elemento: flutuar sem parar e piscar a borda.",
"common_error": "O erro clássico da entrada em cascata é o elemento piscar visível antes da animação ou sumir ao final, por falta de fill mode. Diagnóstico: recarregue a página observando o primeiro instante e o momento em que a animação termina. Correção: adicione both ao animation, para o quadro inicial valer durante o atraso e o final permanecer depois.",
"quiz": [
{"question": "Para que serve um animation-delay negativo?", "answer": "Para a animação começar como se parte dela já tivesse decorrido, sincronizando elementos em loop.", "explanation": "É o truque dos pontinhos de digitando já em onda desde o primeiro quadro."},
{"question": "O que o fill mode both faz?", "answer": "Aplica o primeiro quadro durante o atraso e mantém o último quadro após o fim.", "explanation": "Ele combina backwards e forwards, eliminando clarões e saltos nas entradas em cascata."},
{"question": "Quando usar a função steps()?", "answer": "Quando o movimento deve acontecer em degraus discretos, sem interpolação suave.", "explanation": "Relógios de ponteiro e animações em pixel art são os exemplos clássicos."},
],
"summary": "Funções de ritmo moldam a sensação do movimento, de ease a curvas cubic-bezier elásticas e degraus com steps(). Atrasos criam cascatas e, negativos, sincronizam loops; o fill mode both segura o antes e o depois; e play-state pausa quando necessário. Ritmo bom é o que parece natural.",
"next_bridge": "Movimento dominado, é hora de organizar os valores que se repetem pelo CSS. Na próxima aula, as variáveis CSS vão centralizar cores, espaçamentos e fontes num só lugar.",
},
{
"number": 60,
"title": "Variáveis CSS (custom properties)",
"objective": "Ao final desta aula você saberá declarar e usar variáveis CSS com var(), definir valores de reserva, sobrescrever variáveis em escopos menores e montar uma paleta reutilizável para o site inteiro.",
"explanation": [
"Variáveis CSS, oficialmente chamadas de custom properties, guardam valores reutilizáveis com nomes criados por você, sempre começando com dois hífens: --cor-principal: #3457d5. Para usar, escreve-se var(--cor-principal) no lugar do valor. Diferente das variáveis de pré-processadores, elas vivem no navegador, fazem parte da cascata e podem mudar em tempo real: se a variável muda, tudo que a usa muda junto. Declaradas em :root, que representa o elemento html, ficam disponíveis para a página inteira e viram a fonte única da verdade para cores, espaçamentos, fontes e raios de borda.",
"Como variáveis participam da cascata e da herança, você pode redefini-las num escopo menor para criar variações sem reescrever regras. Um cartão comum usa --fundo: branco; o cartão em destaque redefine --fundo: azul dentro da própria classe, e todos os filhos que usam var(--fundo) acompanham automaticamente. Esse é o mecanismo por trás de temas, componentes adaptáveis e da próxima aula, o tema escuro. Também é possível guardar valores compostos, como uma sombra inteira ou uma lista de fontes, e até montar valores com calc(), por exemplo calc(var(--espaco) * 2).",
"A função var() aceita um segundo argumento, o valor de reserva, usado se a variável não existir ou for inválida: color: var(--cor-texto, #222). Isso protege componentes reutilizáveis que podem ser colocados em páginas sem as variáveis definidas. Atenção a um detalhe: se a variável existe mas contém um valor inválido para aquela propriedade, a declaração inteira se torna inválida no momento do cálculo e a propriedade volta ao valor herdado ou inicial, sem usar a reserva. Nomes de variáveis diferenciam maiúsculas de minúsculas, então --Cor e --cor são variáveis diferentes, fonte clássica de confusão.",
"Boas práticas fazem a diferença: nomeie pela função, não pela aparência, preferindo --cor-fundo e --cor-texto a --azul-claro, porque no tema escuro o fundo pode deixar de ser claro. Agrupe as variáveis em :root com comentários por categoria, como cores, tipografia e espaçamento, e limite a quantidade ao que realmente se repete. Variável para cada pixel vira burocracia; variável para os valores do sistema de design vira superpoder, pois trocar a identidade visual do site passa a ser editar uma dúzia de linhas num só lugar.",
],
"code": """<article class="cartao">
  <h3>Curso de CSS</h3>
  <p>Do primeiro seletor ao layout profissional.</p>
  <a class="botao" href="#">Ver curso</a>
</article>
<article class="cartao destaque">
  <h3>Trilha completa</h3>
  <p>HTML, CSS e JavaScript em sequência.</p>
  <a class="botao" href="#">Ver trilha</a>
</article>

<style>
:root {
  --cor-principal: #3457d5;
  --cor-fundo: #ffffff;
  --cor-texto: #1c2733;
  --raio: 14px;
  --espaco: 1.25rem;
}
.cartao { background: var(--cor-fundo); color: var(--cor-texto);
  border: 1px solid #d7dde8; border-radius: var(--raio);
  padding: var(--espaco); max-width: 320px; margin-bottom: 1rem;
  font-family: sans-serif; }
.cartao.destaque { --cor-fundo: #10204d; --cor-texto: #ffffff; }
.botao { display: inline-block; background: var(--cor-principal); color: #fff;
  padding: calc(var(--espaco) / 2) var(--espaco);
  border-radius: calc(var(--raio) / 2); text-decoration: none; }
</style>""",
"code_explanation": [
"`:root` com `--cor-principal`, `--cor-fundo` e companhia — as variáveis globais ficam disponíveis para toda a página.",
"`background: var(--cor-fundo)` e `color: var(--cor-texto)` — o cartão lê os valores das variáveis em vez de valores fixos.",
"`.cartao.destaque` redefinindo `--cor-fundo` e `--cor-texto` — só esse cartão muda de aparência, sem reescrever nenhuma regra interna.",
"`padding: calc(var(--espaco) / 2) var(--espaco)` — variáveis funcionam dentro de calc(), gerando espaçamentos proporcionais a partir de um único valor.",
],
"example2_title": "Aplicando na identidade de uma padaria",
"example2_context": "A padaria Pão Dourado trocou a identidade visual e o site precisa acompanhar: nova cor principal, novo raio dos cartões e espaçamento um pouco maior. Com variáveis, a troca é cirúrgica.",
"code2": """<header class="topo">
  <strong>Pão Dourado</strong>
  <nav><a href="#">Cardápio</a> <a href="#">Encomendas</a></nav>
</header>
<section class="vitrine">
  <article class="item"><h3>Croissant</h3><p>R$ 9,00</p></article>
  <article class="item"><h3>Bolo de cenoura</h3><p>R$ 18,00</p></article>
</section>

<style>
:root {
  --marca: #b45a1b;
  --marca-suave: #faf0e6;
  --raio: 18px;
  --respiro: 1.5rem;
  --fonte: Georgia, serif;
}
.topo { display: flex; justify-content: space-between; align-items: center;
  padding: var(--respiro); background: var(--marca-suave);
  font-family: var(--fonte); color: var(--marca); }
.topo a { color: var(--marca); }
.vitrine { display: flex; gap: var(--respiro); padding: var(--respiro); }
.item { background: #fff; border: 2px solid var(--marca-suave);
  border-radius: var(--raio); padding: var(--respiro); font-family: var(--fonte); }
.item p { color: var(--marca); font-weight: 700; }
</style>""",
"example2_explanation": "Toda a identidade da padaria mora em cinco variáveis no :root: cor da marca, fundo suave, raio, respiro e fonte. Trocar a identidade significa editar só esse bloco, e topo, vitrine, itens e preços acompanham em conjunto, sem caçar valores espalhados pelo arquivo. É a diferença entre reformar uma casa trocando a tinta da lata e repintar parede por parede sem saber onde cada cor foi usada.",
"hands_on": [
"Crie o arquivo variaveis.html com os dois cartões e confirme que o destaque inverte as cores sozinho.",
"Mude --cor-principal no :root para um verde e veja os dois botões acompanharem ao mesmo tempo.",
"Adicione um terceiro cartão com uma classe que redefine apenas --raio para 4px e observe o escopo local.",
"Teste o valor de reserva escrevendo color: var(--cor-inexistente, purple) num parágrafo.",
"Use calc() para criar um espaçamento grande a partir de --espaco multiplicado por três.",
"No inspetor, clique numa variável no painel de estilos e altere o valor ao vivo, vendo a página inteira reagir.",
],
"exercise": "Crie um sistema mínimo de variáveis com cor principal, cor de fundo, cor de texto, espaçamento base e raio de borda. Aplique em um cabeçalho, um botão e um cartão. Depois, crie uma variação .alerta que redefine apenas a cor principal para vermelho e o fundo para um tom rosado.",
"solution_code": """<header class="topo"><strong>Minha loja</strong></header>
<article class="cartao">
  <h3>Produto</h3><a class="botao" href="#">Comprar</a>
</article>
<article class="cartao alerta">
  <h3>Estoque acabando</h3><a class="botao" href="#">Garantir o meu</a>
</article>
<style>
:root { --principal: #3457d5; --fundo: #ffffff; --texto: #1c2733;
  --espaco: 1rem; --raio: 12px; }
.topo { background: var(--principal); color: #fff; padding: var(--espaco);
  font-family: sans-serif; }
.cartao { background: var(--fundo); color: var(--texto);
  border: 1px solid #d7dde8; border-radius: var(--raio);
  padding: var(--espaco); margin-top: var(--espaco); font-family: sans-serif; }
.cartao.alerta { --principal: #c62f3b; --fundo: #fdecec; }
.botao { display: inline-block; background: var(--principal); color: #fff;
  padding: calc(var(--espaco) / 2) var(--espaco);
  border-radius: var(--raio); text-decoration: none; }
</style>""",
"solution_explanation": "O cabeçalho, os cartões e os botões leem todos das mesmas variáveis, e a classe .alerta só redefine duas delas no seu escopo, mudando fundo e botão sem tocar nas regras internas. O acerto se confirma trocando --principal no :root e vendo tudo acompanhar, exceto o alerta, que tem sua própria definição local.",
"challenge": "Monte uma escala de espaçamento com --espaco-1 até --espaco-4 calculados a partir de uma base com calc(), e uma sombra reutilizável guardada numa variável. Aplique em três componentes diferentes e depois mude só a base.",
"common_error": "Um erro comum é escrever var(cor-principal) sem os dois hífens, ou declarar a variável sem eles, e o estilo simplesmente não aplicar. Diagnóstico: no inspetor, a declaração aparece riscada ou com aviso de valor inválido. Correção: variáveis sempre começam com -- tanto na declaração quanto dentro de var(), e lembre que maiúsculas e minúsculas diferenciam nomes.",
"quiz": [
{"question": "Onde declarar variáveis para a página inteira?", "answer": "Em :root, que representa o elemento html.", "explanation": "Dali elas são herdadas por todos os elementos e podem ser redefinidas em escopos menores."},
{"question": "Para que serve o segundo argumento de var()?", "answer": "É o valor de reserva, usado se a variável não existir ou for inválida.", "explanation": "Exemplo: color: var(--cor-texto, #222) protege componentes reutilizáveis."},
{"question": "Por que nomear --cor-fundo em vez de --branco?", "answer": "Porque o nome deve descrever a função, não a aparência, que pode mudar num tema escuro.", "explanation": "Nomes funcionais continuam verdadeiros quando os valores mudam."},
],
"summary": "Variáveis CSS guardam valores com nomes começando por dois hífens, são lidas com var(), aceitam reserva e participam da cascata e da herança. Declaradas em :root e redefinidas em escopos menores, elas centralizam a identidade visual e preparam o terreno para temas.",
"next_bridge": "Com variáveis na mão, a próxima aula monta o tema claro e escuro completo, respondendo à preferência do sistema e a um botão de alternância.",
},
{
"number": 61,
"title": "Tema claro e escuro",
"objective": "Ao final desta aula você saberá criar um tema escuro com variáveis CSS, responder automaticamente à preferência do sistema com prefers-color-scheme e oferecer alternância manual com uma classe ou atributo no elemento raiz.",
"explanation": [
"Tema escuro bem feito não é simplesmente inverter as cores: fundos escuros pedem textos que não sejam branco puro, para não cansar a vista, e cores de destaque costumam precisar de um tom mais claro para manter o contraste. A estratégia profissional é desenhar o site sobre variáveis semânticas, como --fundo, --superficie, --texto e --destaque, e então definir dois conjuntos de valores: um para o tema claro e outro para o escuro. Como todos os componentes leem das variáveis, trocar o tema é trocar um bloco de valores, sem tocar em nenhuma regra de componente.",
"A preferência do sistema operacional ou do navegador chega ao CSS pela media query prefers-color-scheme. Dentro de @media (prefers-color-scheme: dark), você redefine as variáveis no :root com os valores escuros, e quem configurou o aparelho para o modo escuro recebe a página combinando, sem clicar em nada. Também existe a propriedade color-scheme, que avisa ao navegador quais temas a página suporta e faz barras de rolagem, campos de formulário e outros controles nativos acompanharem o tema, detalhe que separa um tema caprichado de um improvisado.",
"Além do automático, muita gente gosta de escolher manualmente. O padrão é um botão que alterna um atributo no elemento raiz, como data-tema=\"escuro\" no html, e o CSS redefine as variáveis em :root[data-tema=\"escuro\"]. Para a escolha manual vencer a preferência do sistema, a ordem e a especificidade precisam ser pensadas: uma abordagem comum é aplicar o automático apenas quando não há atributo definido, usando :root:not([data-tema]) dentro da media query. Guardar a preferência para a próxima visita pede um pouco de JavaScript com localStorage, que você verá na trilha de JavaScript; o CSS cuida da parte visual.",
"Dois cuidados finais: imagens e sombras também mudam de comportamento no escuro, pois sombras pretas sobre fundo escuro somem e fotos muito claras podem ofuscar; um leve filtro de brilho nas imagens do tema escuro costuma ajudar. E a troca de tema pode ser suavizada com uma transição nas cores do body, mas cuidado para não animar a página inteira a cada carregamento. Teste sempre o contraste dos dois temas, porque um texto que passa no claro pode reprovar no escuro se o destaque ficar escuro demais sobre o fundo novo.",
],
"code": """<main class="pagina">
  <h1>Blog da Marina</h1>
  <article class="post">
    <h2>Como organizo meus estudos</h2>
    <p>Um método simples para não perder o ritmo.</p>
    <a href="#">Ler o artigo</a>
  </article>
</main>

<style>
:root {
  color-scheme: light;
  --fundo: #f7f8fa;
  --superficie: #ffffff;
  --texto: #1c2733;
  --texto-suave: #5b6b82;
  --destaque: #3457d5;
  --borda: #d7dde8;
}
@media (prefers-color-scheme: dark) {
  :root {
    color-scheme: dark;
    --fundo: #0f1622;
    --superficie: #1a2436;
    --texto: #e8edf5;
    --texto-suave: #a7b4c8;
    --destaque: #8fb0ff;
    --borda: #2c3a52;
  }
}
body { background: var(--fundo); color: var(--texto);
  font-family: sans-serif; margin: 0; }
.pagina { max-width: 680px; margin: 0 auto; padding: 2rem 1rem; }
.post { background: var(--superficie); border: 1px solid var(--borda);
  border-radius: 14px; padding: 1.4rem; }
.post p { color: var(--texto-suave); }
.post a { color: var(--destaque); font-weight: 700; }
</style>""",
"code_explanation": [
"`:root` com variáveis semânticas como `--fundo`, `--superficie` e `--texto` — os componentes leem funções, não cores fixas.",
"`@media (prefers-color-scheme: dark)` redefinindo as variáveis — quem usa o sistema no escuro recebe o tema escuro automaticamente.",
"`color-scheme: dark` dentro da media query — avisa ao navegador para desenhar controles nativos e rolagem em versão escura.",
"`--destaque: #8fb0ff` no tema escuro — o azul fica mais claro para manter contraste sobre o fundo escuro.",
"`.post` usando apenas variáveis — nenhuma regra do componente muda entre os temas; só os valores trocam.",
],
"example2_title": "Aplicando num painel com alternância manual",
"example2_context": "Um painel de estudos quer respeitar o sistema, mas também oferecer um botão para a pessoa forçar o tema que preferir. O CSS precisa fazer a escolha manual vencer a automática.",
"code2": """<div class="painel">
  <header>
    <strong>Meus estudos</strong>
    <button id="alternar" type="button">Alternar tema</button>
  </header>
  <p>Você concluiu 12 de 20 aulas esta semana.</p>
</div>

<style>
:root { color-scheme: light; --fundo: #ffffff; --texto: #1c2733; --cartao: #eef4ff; }
@media (prefers-color-scheme: dark) {
  :root:not([data-tema]) { color-scheme: dark; --fundo: #0f1622; --texto: #e8edf5; --cartao: #1a2436; }
}
:root[data-tema="escuro"] { color-scheme: dark; --fundo: #0f1622; --texto: #e8edf5; --cartao: #1a2436; }
:root[data-tema="claro"] { color-scheme: light; --fundo: #ffffff; --texto: #1c2733; --cartao: #eef4ff; }
body { background: var(--fundo); color: var(--texto); font-family: sans-serif;
  transition: background-color 0.3s ease, color 0.3s ease; }
.painel { max-width: 560px; margin: 2rem auto; padding: 1.5rem;
  background: var(--cartao); border-radius: 16px; }
.painel header { display: flex; justify-content: space-between; align-items: center; }
</style>
<script>
  document.getElementById('alternar').addEventListener('click', () => {
    const raiz = document.documentElement;
    raiz.dataset.tema = raiz.dataset.tema === 'escuro' ? 'claro' : 'escuro';
  });
</script>""",
"example2_explanation": "A media query automática só se aplica quando não existe data-tema no html, graças ao :not([data-tema]); assim, assim que a pessoa clica no botão, a escolha manual assume e não é atropelada pelo sistema. Os blocos [data-tema=\"escuro\"] e [data-tema=\"claro\"] repetem os conjuntos de variáveis, e a transição no body suaviza a troca. O JavaScript aqui é mínimo, só alterna o atributo; guardar a preferência fica para a trilha de JavaScript.",
"hands_on": [
"Crie o arquivo tema.html com o blog do primeiro exemplo e alterne o tema do seu sistema ou do navegador para ver a troca.",
"No inspetor, emule prefers-color-scheme dark nas ferramentas de renderização e confira o resultado sem mudar o sistema.",
"Monte o painel do segundo exemplo e clique no botão várias vezes, confirmando que a escolha manual prevalece.",
"Remova o :not([data-tema]) da media query e teste o conflito quando o sistema está escuro e você força o claro.",
"Verifique campos de formulário e a barra de rolagem nos dois temas, com e sem a propriedade color-scheme.",
"Meça o contraste do texto suave nos dois temas com uma ferramenta de contraste e ajuste se ficar abaixo do recomendado.",
],
"exercise": "Transforme uma página simples de receita, com fundo, cartão, título, texto e link, para suportar tema claro e escuro automáticos usando variáveis semânticas e prefers-color-scheme. Inclua color-scheme nos dois temas e um destaque mais claro no escuro.",
"solution_code": """<main class="receita">
  <h1>Bolo de cenoura</h1>
  <p>Com cobertura de chocolate e café passado na hora.</p>
  <a href="#">Ver ingredientes</a>
</main>
<style>
:root { color-scheme: light; --fundo: #fffaf3; --cartao: #ffffff;
  --texto: #33241a; --destaque: #b45a1b; }
@media (prefers-color-scheme: dark) {
  :root { color-scheme: dark; --fundo: #1d140e; --cartao: #2a1e15;
    --texto: #f3e7da; --destaque: #f0a35e; }
}
body { background: var(--fundo); color: var(--texto); font-family: sans-serif; }
.receita { max-width: 560px; margin: 2rem auto; background: var(--cartao);
  border-radius: 16px; padding: 1.6rem; }
.receita a { color: var(--destaque); font-weight: 700; }
</style>""",
"solution_explanation": "A página inteira lê de quatro variáveis semânticas e a media query apenas troca os valores, com destaque clareado no escuro para preservar o contraste. O acerto se confirma emulando os dois esquemas no inspetor e vendo fundo, cartão, texto e link mudarem juntos, sem nenhuma regra de componente duplicada.",
"challenge": "Adicione um terceiro tema, sépia, acionado por data-tema=\"sepia\", e um seletor com três botões. Depois, faça as imagens ficarem levemente menos brilhantes no tema escuro com um filtro aplicado só nesse tema.",
"common_error": "O erro mais comum é espalhar cores fixas pelos componentes e depois tentar criar o tema escuro sobrescrevendo regra por regra, o que vira uma lista infinita e sempre esquece algum elemento. Diagnóstico: procure por códigos hexadecimais fora do bloco de variáveis. Correção: refatore para variáveis semânticas e defina os dois conjuntos de valores num só lugar.",
"quiz": [
{"question": "Qual media query detecta a preferência de tema do sistema?", "answer": "prefers-color-scheme, com os valores light e dark.", "explanation": "Dentro dela você redefine as variáveis e o tema acompanha o aparelho automaticamente."},
{"question": "Para que serve a propriedade color-scheme?", "answer": "Para avisar ao navegador quais temas a página suporta, ajustando controles nativos e rolagem.", "explanation": "Sem ela, campos e barras podem continuar claros sobre um fundo escuro."},
{"question": "Como fazer a escolha manual vencer a preferência do sistema?", "answer": "Aplicando o tema automático só quando não há atributo de tema definido, por exemplo com :root:not([data-tema]).", "explanation": "Assim, o clique da pessoa assume o controle e não é sobrescrito pela media query."},
],
"summary": "Tema claro e escuro se constrói sobre variáveis semânticas com dois conjuntos de valores: um padrão e outro dentro de prefers-color-scheme, sempre acompanhado de color-scheme. A alternância manual usa um atributo no html que desativa o automático. Contraste e imagens merecem revisão nos dois temas.",
"next_bridge": "Na próxima aula, a tipografia aprende a crescer e encolher sozinha com clamp(), unindo tamanho mínimo, ideal e máximo numa única declaração.",
},
{
"number": 62,
"title": "Tipografia fluida com clamp",
"objective": "Ao final desta aula você saberá usar clamp() para tamanhos de fonte que crescem com a tela entre um mínimo e um máximo, combinar unidades de viewport com rem e aplicar a mesma ideia a espaçamentos e larguras.",
"explanation": [
"Antes, ajustar o tamanho de um título para cada tela exigia várias media queries com saltos bruscos entre um tamanho e outro. A tipografia fluida faz o título crescer de forma contínua conforme a janela aumenta, como um elástico entre dois limites. A ferramenta é a função clamp(mínimo, ideal, máximo): o navegador calcula o valor ideal, geralmente baseado na largura da viewport, mas nunca deixa o resultado passar do máximo nem ficar abaixo do mínimo. Assim, o título é legível no celular, imponente no monitor grande e proporcional em tudo que existe no meio.",
"O valor ideal costuma misturar uma parcela fixa em rem com uma parcela de viewport, como clamp(1.75rem, 1.2rem + 2.5vw, 3rem). A parcela em vw faz crescer com a tela; a parcela em rem garante uma base respeitável e, muito importante, mantém a resposta ao zoom do navegador e ao tamanho de fonte configurado pela pessoa. Usar só vw puro quebra a acessibilidade, porque dar zoom não aumenta o texto como deveria. Essa fórmula mista é o padrão recomendado e aparece em praticamente todo sistema de design moderno.",
"O clamp() não serve só para fontes: ele limita larguras de contêiner, como width: clamp(320px, 90vw, 1100px), espaçamentos de seção com padding que respira mais em telas grandes, e até tamanhos de ícones e lacunas de grade. As funções irmãs min() e max() resolvem casos de um limite só: width: min(90vw, 1100px) significa o menor entre os dois, ou seja, nunca passa de 1100px. Juntas, essas funções aposentam boa parte das media queries que só existiam para ajustar tamanhos.",
"Para montar uma escala tipográfica fluida, defina cada nível com seu clamp: corpo de texto quase estável, títulos crescendo mais. Ferramentas calculadoras ajudam a gerar os valores a partir dos tamanhos desejados no celular e no desktop, mas entender a fórmula basta para ajustar à mão: aumente o coeficiente de vw para crescer mais rápido, suba o mínimo se o celular ficar pequeno e baixe o máximo se o monitor exagerar. Teste sempre nos extremos e no meio, e lembre que linha muito longa cansa a leitura mesmo com fonte perfeita.",
],
"code": """<article class="artigo">
  <h1>Design que se adapta</h1>
  <p class="resumo">Como tamanhos fluidos dispensam dezenas de media queries.</p>
  <p>Redimensione a janela e observe o título crescer e encolher sem saltos.</p>
</article>

<style>
.artigo { width: clamp(300px, 92vw, 720px); margin: 0 auto;
  padding: clamp(1rem, 4vw, 3rem); font-family: sans-serif; }
.artigo h1 { font-size: clamp(1.9rem, 1.3rem + 3vw, 3.4rem);
  line-height: 1.1; margin: 0 0 0.6em; }
.artigo .resumo { font-size: clamp(1.05rem, 1rem + 0.6vw, 1.35rem);
  color: #5b6b82; line-height: 1.5; }
.artigo p { font-size: clamp(1rem, 0.95rem + 0.3vw, 1.125rem); line-height: 1.65; }
</style>""",
"code_explanation": [
"`font-size: clamp(1.9rem, 1.3rem + 3vw, 3.4rem)` no título — nunca menor que 1.9rem, nunca maior que 3.4rem, crescendo com a janela no meio do caminho.",
"`1.3rem + 3vw` como valor ideal — a parcela em rem preserva o zoom e a preferência de fonte da pessoa; a de vw dá a fluidez.",
"`width: clamp(300px, 92vw, 720px)` no artigo — o contêiner acompanha a tela sem ficar largo demais para ler.",
"`padding: clamp(1rem, 4vw, 3rem)` — o respiro interno também é fluido, pequeno no celular e generoso no desktop.",
],
"example2_title": "Aplicando na página inicial de uma escola de música",
"example2_context": "A escola quer um título de impacto na seção principal que funcione do celular ao telão da recepção, sem uma pilha de media queries só para ajustar a fonte.",
"code2": """<section class="palco">
  <p class="chamada">Matrículas abertas</p>
  <h1>Toque seu primeiro instrumento</h1>
  <p class="apoio">Aulas para crianças, jovens e adultos, no seu ritmo.</p>
  <a class="botao" href="#">Agendar aula experimental</a>
</section>

<style>
.palco { text-align: center; font-family: sans-serif;
  padding: clamp(2.5rem, 8vw, 6rem) 1.25rem;
  background: linear-gradient(160deg, #10204d, #3457d5); color: #fff; }
.palco .chamada { letter-spacing: 0.18em; text-transform: uppercase;
  font-size: clamp(0.8rem, 0.75rem + 0.4vw, 1rem); opacity: 0.85; }
.palco h1 { font-size: clamp(2.1rem, 1.4rem + 4.5vw, 4.5rem);
  line-height: 1.05; margin: 0.4em auto; max-width: 16ch; }
.palco .apoio { font-size: clamp(1rem, 0.95rem + 0.5vw, 1.3rem); opacity: 0.92; }
.botao { display: inline-block; margin-top: 1.4rem; background: #ffb454;
  color: #40260a; font-weight: 700; text-decoration: none;
  padding: clamp(0.8rem, 0.7rem + 0.6vw, 1.1rem) clamp(1.4rem, 1.1rem + 1.4vw, 2.2rem);
  border-radius: 999px; }
</style>""",
"example2_explanation": "Cada texto tem seu clamp proporcional à importância: o título cresce muito, o apoio cresce pouco e a chamada quase não muda, preservando a hierarquia em qualquer tela. O padding da seção e até o do botão acompanham a fluidez, então o conjunto inteiro respira junto. O max-width de 16ch no título força quebras de linha elegantes mesmo quando a fonte fica gigante.",
"hands_on": [
"Crie o arquivo clamp.html com o artigo do primeiro exemplo e redimensione a janela devagar, observando o crescimento contínuo.",
"Anote em que largura o título para de crescer e confira se isso corresponde ao máximo de 3.4rem.",
"Troque o valor ideal do título por apenas 6vw, sem parcela em rem, e teste o zoom do navegador a 200%.",
"Volte à fórmula mista e compare o comportamento do zoom, entendendo por que ela é a recomendada.",
"Monte a seção da escola de música e teste em larguras de celular, tablet e monitor.",
"Aplique clamp() ao espaçamento entre cartões de uma grade usando gap e veja o respiro acompanhar a tela.",
],
"exercise": "Crie uma escala fluida para uma página de documentação: título principal entre 2rem e 3.5rem, subtítulo entre 1.4rem e 2rem e texto corrido entre 1rem e 1.125rem, todos com parcela em rem somada a vw. O contêiner deve ter largura fluida com máximo de 760px.",
"solution_code": """<main class="doc">
  <h1>Guia de estilos</h1>
  <h2>Como usar este documento</h2>
  <p>Este texto cresce discretamente conforme a janela aumenta,
     sem nunca ficar pequeno demais nem exagerado.</p>
</main>
<style>
.doc { width: clamp(300px, 92vw, 760px); margin: 0 auto;
  padding: clamp(1rem, 4vw, 2.5rem); font-family: sans-serif; }
.doc h1 { font-size: clamp(2rem, 1.5rem + 2.5vw, 3.5rem); line-height: 1.1; }
.doc h2 { font-size: clamp(1.4rem, 1.2rem + 1.2vw, 2rem); line-height: 1.2; }
.doc p { font-size: clamp(1rem, 0.96rem + 0.25vw, 1.125rem); line-height: 1.65; }
</style>""",
"solution_explanation": "Cada nível tem limites e ritmo próprios: o título cresce mais rápido, o texto corrido quase não muda, e todos mantêm parcela em rem para respeitar zoom e preferência de fonte. O acerto se verifica redimensionando a janela e dando zoom a 200%, com a hierarquia preservada nos dois testes.",
"challenge": "Recrie uma página antiga sua substituindo três media queries de fonte por clamp() e conte quantas linhas economizou. Depois, use min() e max() para limitar uma imagem e um espaçamento, explicando em comentários quando cada função basta.",
"common_error": "O erro mais comum é usar apenas vw no valor ideal, como clamp(1.5rem, 5vw, 3rem), o que faz o texto ignorar o zoom e a configuração de fonte da pessoa. Diagnóstico: dê zoom a 200% e veja se o título cresce como deveria. Correção: some uma parcela em rem ao vw, como 1.2rem + 2.5vw, mantendo fluidez e acessibilidade.",
"quiz": [
{"question": "O que clamp(1.9rem, 1.3rem + 3vw, 3.4rem) garante?", "answer": "Um tamanho que cresce com a janela, mas nunca abaixo de 1.9rem nem acima de 3.4rem.", "explanation": "O primeiro argumento é o mínimo, o segundo o ideal fluido e o terceiro o máximo."},
{"question": "Por que incluir uma parcela em rem no valor ideal?", "answer": "Para o tamanho responder ao zoom do navegador e à preferência de fonte da pessoa.", "explanation": "Só vw ignora essas configurações e prejudica a acessibilidade."},
{"question": "Quando min() basta em vez de clamp()?", "answer": "Quando só existe um limite, como width: min(90vw, 1100px) para nunca passar de 1100px.", "explanation": "min() escolhe o menor dos valores; clamp() impõe mínimo e máximo ao mesmo tempo."},
],
"summary": "O clamp() cria tamanhos fluidos entre mínimo e máximo, com valor ideal misturando rem e vw para preservar zoom e preferências. Ele serve para fontes, larguras e espaçamentos, e junto com min() e max() reduz drasticamente a necessidade de media queries de tamanho.",
"next_bridge": "Até aqui, o layout reagia ao tamanho da janela. Na próxima aula, as container queries fazem o componente reagir ao espaço que ele próprio ocupa, onde quer que esteja.",
},
{
"number": 63,
"title": "Container queries",
"objective": "Ao final desta aula você saberá declarar contêineres com container-type, escrever regras com @container, nomear contêineres e usar unidades de contêiner para componentes verdadeiramente reutilizáveis.",
"explanation": [
"Media queries enxergam a janela inteira, mas um componente pode viver em lugares muito diferentes da mesma página: um cartão de produto na vitrine larga e o mesmo cartão numa barra lateral estreita. Com media query, os dois receberiam o mesmo layout, porque a janela é a mesma. As container queries resolvem isso fazendo o componente reagir ao tamanho do seu contêiner, isto é, do espaço que ele realmente tem. É a peça que faltava para componentes reutilizáveis de verdade, que se adaptam onde forem colocados.",
"Para usar, primeiro você declara qual elemento é o contêiner, com container-type: inline-size, que observa a largura. Depois, escreve @container (min-width: 480px) com as regras que valem quando o contêiner tem pelo menos essa largura. Repare: as regras dentro de @container estilizam os descendentes do contêiner, não o contêiner em si, porque o tamanho dele é a condição, não o alvo. Também é possível dar nome ao contêiner com container-name, ou na forma curta container: cartao / inline-size, e consultar @container cartao (min-width: 480px), o que evita confusão quando há contêineres aninhados.",
"Junto vêm as unidades de contêiner: cqw, cqh, cqi e cqb medem porcentagens do tamanho do contêiner, como vw mede da janela. Assim, um título pode ter font-size: clamp(1rem, 6cqi, 1.6rem) e crescer conforme o cartão alarga, não conforme a tela. Isso combina lindamente com o clamp da aula anterior. Um cuidado: declarar container-type cria contenção de layout e de tamanho inline, o que significa que o contêiner não pode depender do conteúdo para definir a própria largura em alguns casos; na prática, contêineres costumam ser blocos que já têm largura definida pelo layout pai, como colunas de grade.",
"Na arquitetura de um site, o padrão é: media queries cuidam do layout geral da página, como número de colunas e menu; container queries cuidam dos componentes, como cartão, perfil e chamada. Um mesmo componente passa a funcionar na página inicial, na busca e na lateral sem classes modificadoras. O suporte dos navegadores modernos já é amplo, e onde não houver suporte, o layout base, pensado para o espaço estreito, continua funcionando como reserva elegante.",
],
"code": """<div class="grade">
  <div class="area-cartao">
    <article class="cartao">
      <img src="curso.jpg" alt="Pessoa estudando no notebook">
      <div>
        <h3>Curso de CSS moderno</h3>
        <p>Flexbox, Grid, animações e componentes reutilizáveis.</p>
        <a href="#">Ver detalhes</a>
      </div>
    </article>
  </div>
  <aside class="area-cartao estreita">
    <article class="cartao">
      <img src="curso.jpg" alt="Pessoa estudando no notebook">
      <div>
        <h3>Curso de CSS moderno</h3>
        <p>Flexbox, Grid, animações e componentes reutilizáveis.</p>
        <a href="#">Ver detalhes</a>
      </div>
    </article>
  </aside>
</div>

<style>
.grade { display: grid; grid-template-columns: 1fr 260px; gap: 1.5rem;
  font-family: sans-serif; }
.area-cartao { container-type: inline-size; container-name: cartao; }
.cartao { display: grid; gap: 1rem; border: 1px solid #d7dde8;
  border-radius: 14px; padding: 1rem; }
.cartao img { width: 100%; border-radius: 10px; display: block; }
.cartao h3 { font-size: clamp(1.05rem, 7cqi, 1.5rem); margin: 0 0 0.4rem; }
@container cartao (min-width: 480px) {
  .cartao { grid-template-columns: 220px 1fr; align-items: center; }
}
</style>""",
"code_explanation": [
"`.area-cartao` com `container-type: inline-size` e `container-name: cartao` — declara quem é o contêiner observado e dá um nome a ele.",
"`@container cartao (min-width: 480px)` — as regras valem quando o contêiner tem pelo menos 480px de largura, não quando a janela tem.",
"`.cartao` em grade de uma coluna por padrão — no espaço estreito da lateral, imagem e texto ficam empilhados.",
"`grid-template-columns: 220px 1fr` dentro da container query — no espaço largo, o mesmo cartão vira horizontal sem classe extra.",
"`font-size: clamp(1.05rem, 7cqi, 1.5rem)` — o título cresce conforme a largura do contêiner, graças à unidade cqi.",
],
"example2_title": "Aplicando num perfil de autor reutilizável",
"example2_context": "Um blog usa o mesmo bloco de autor no fim do artigo, em largura total, e numa barra lateral estreita de autores em destaque. O bloco precisa se reorganizar sozinho nos dois lugares.",
"code2": """<div class="area-autor">
  <section class="autor">
    <img src="marina.jpg" alt="Foto de Marina">
    <div>
      <h3>Marina Duarte</h3>
      <p>Escreve sobre tecnologia e educação há dez anos.</p>
    </div>
    <a class="seguir" href="#">Seguir</a>
  </section>
</div>

<style>
.area-autor { container: autor / inline-size; }
.autor { display: grid; gap: 0.8rem; text-align: center; justify-items: center;
  border: 1px solid #d7dde8; border-radius: 16px; padding: 1.2rem;
  font-family: sans-serif; }
.autor img { width: 84px; height: 84px; border-radius: 50%; object-fit: cover; }
.autor h3 { margin: 0; }
.autor p { margin: 0; color: #5b6b82; }
.seguir { background: #3457d5; color: #fff; padding: 0.55rem 1.3rem;
  border-radius: 999px; text-decoration: none; font-weight: 700; }
@container autor (min-width: 520px) {
  .autor { grid-template-columns: auto 1fr auto; text-align: left;
    justify-items: start; align-items: center; }
}
</style>""",
"example2_explanation": "A forma curta container: autor / inline-size declara nome e tipo de uma vez. No espaço estreito, foto, nome, descrição e botão empilham centralizados; a partir de 520px de contêiner, o mesmo bloco vira uma linha com foto à esquerda e botão à direita. Nenhuma classe muda entre os dois usos: quem decide é o espaço disponível, exatamente o que media queries não conseguiam fazer.",
"hands_on": [
"Crie o arquivo container.html com a grade do primeiro exemplo e veja o mesmo cartão em dois formatos na mesma tela.",
"Arraste a largura da janela e observe que o cartão da lateral só muda quando o contêiner dele muda de tamanho.",
"Mova o cartão largo para dentro da coluna estreita no HTML, sem tocar no CSS, e confirme a adaptação automática.",
"Troque o ponto de corte de 480px para 360px e veja os dois cartões virarem horizontais.",
"Monte o bloco de autor e coloque cópias em contêineres de 300px, 520px e 800px lado a lado.",
"No inspetor, selecione o contêiner e procure a indicação de container para depurar as regras aplicadas.",
],
"exercise": "Crie um componente de chamada com título, texto e botão que empilha no espaço estreito e, a partir de 560px de contêiner, coloca texto e botão lado a lado. Use container nomeado e faça o título usar unidade cqi dentro de um clamp().",
"solution_code": """<div class="area-chamada">
  <section class="chamada">
    <div>
      <h2>Comece hoje mesmo</h2>
      <p>Primeira semana gratuita, sem cartão de crédito.</p>
    </div>
    <a class="botao" href="#">Criar conta</a>
  </section>
</div>
<style>
.area-chamada { container: chamada / inline-size; }
.chamada { display: grid; gap: 1rem; background: #eef4ff;
  border-radius: 16px; padding: 1.5rem; font-family: sans-serif; }
.chamada h2 { font-size: clamp(1.3rem, 6cqi, 2rem); margin: 0 0 0.3rem; }
.chamada p { margin: 0; color: #41546e; }
.botao { justify-self: start; background: #3457d5; color: #fff;
  padding: 0.75rem 1.6rem; border-radius: 999px; text-decoration: none;
  font-weight: 700; }
@container chamada (min-width: 560px) {
  .chamada { grid-template-columns: 1fr auto; align-items: center; }
}
</style>""",
"solution_explanation": "O contêiner nomeado chamada observa a própria largura e, ao passar de 560px, a grade ganha duas colunas com o botão à direita. O título usa cqi dentro do clamp para acompanhar o espaço do componente. O acerto se testa colocando o componente em larguras diferentes sem alterar classes nem janela.",
"challenge": "Pegue um cartão de produto e faça três estágios por container query: empilhado até 380px, horizontal até 720px e com preço e botão em coluna própria acima disso. Depois, aninhe um contêiner dentro do outro e consulte cada um pelo nome.",
"common_error": "O erro mais comum é tentar estilizar o próprio contêiner dentro da @container dele, e nada acontecer. Diagnóstico: lembre que a condição é o tamanho do contêiner e os alvos são os descendentes. Correção: coloque um elemento interno como alvo das regras, ou declare o contêiner num pai e estilize o componente dentro dele.",
"quiz": [
{"question": "Qual a diferença entre media query e container query?", "answer": "A media query reage ao tamanho da janela; a container query, ao tamanho do contêiner do componente.", "explanation": "Por isso o mesmo componente se adapta em lugares diferentes da mesma página."},
{"question": "Como declarar um contêiner nomeado que observa a largura?", "answer": "Com container: nome / inline-size, ou container-name e container-type separados.", "explanation": "Depois, consulta-se com @container nome (min-width: ...)."},
{"question": "O que a unidade cqi mede?", "answer": "Uma porcentagem do tamanho inline, a largura, do contêiner mais próximo.", "explanation": "É o equivalente do vw, mas relativo ao contêiner em vez da janela."},
],
"summary": "Container queries fazem o componente reagir ao espaço que ele ocupa: declara-se o contêiner com container-type, consulta-se com @container e usam-se unidades como cqi para tamanhos proporcionais. Media queries cuidam da página; container queries cuidam dos componentes reutilizáveis.",
"next_bridge": "Com componentes adaptáveis, o próximo passo é organizar a cascata em camadas com @layer, para resets, base e componentes pararem de brigar por especificidade.",
},
{
"number": 64,
"title": "Camadas da cascata: @layer",
"objective": "Ao final desta aula você saberá organizar o CSS em camadas com @layer, controlar a ordem de prioridade entre resets, base, componentes e utilidades, e entender por que estilos sem camada vencem os com camada.",
"explanation": [
"Todo projeto que cresce enfrenta a guerra de especificidade: para sobrescrever um estilo, escreve-se um seletor mais forte, depois outro ainda mais forte, até o !important aparecer e bagunçar tudo. As camadas da cascata, com @layer, atacam o problema pela raiz: você declara uma ordem de camadas, como reset, base, componentes e utilidades, e as regras de uma camada posterior vencem as de uma camada anterior, independentemente da especificidade dos seletores. A prioridade passa a ser uma decisão de arquitetura, não um acidente de quem escreveu o seletor mais comprido.",
"A ordem é definida na primeira vez que os nomes aparecem, seja numa declaração isolada @layer reset, base, componentes, utilidades; seja na ordem em que os blocos surgem no arquivo. Depois, cada regra é colocada dentro da sua camada com @layer componentes { ... }. Também dá para importar uma folha inteira para dentro de uma camada com @import url(...) layer(biblioteca), o que é ouro ao usar CSS de terceiros: a biblioteca fica numa camada inicial e seus estilos vencem sem esforço. Dentro de uma mesma camada, as regras normais de especificidade e ordem continuam valendo.",
"Um detalhe surpreende quem chega: estilos fora de qualquer camada têm prioridade maior que estilos em camadas. Isso foi desenhado para compatibilidade, para que código antigo sem camadas continue vencendo, mas significa que um reset solto fora de camada pode atropelar seus componentes. A prática recomendada é colocar praticamente tudo em camadas, deixando fora apenas o que realmente deve vencer tudo, como um ajuste emergencial consciente. Outro ponto: !important inverte a ordem das camadas, ou seja, um !important numa camada inicial vence um !important numa camada posterior, proteção pensada para resets e acessibilidade.",
"Uma arquitetura típica para começar: reset zera margens e ajusta box-sizing; base define tipografia e cores do corpo; layout cuida das grandes regiões; componentes guarda botões, cartões e menus; utilidades traz classes pequenas de uso único, como .texto-centro, que devem vencer componentes; e sobrescritas, por último, para exceções pontuais. Com essa ordem declarada no topo do arquivo principal, qualquer pessoa da equipe sabe onde colocar uma regra nova e o que ela pode ou não vencer, sem precisar decorar especificidades.",
],
"code": """<button class="botao utilidade-destaque">Salvar alterações</button>
<p class="aviso">Este aviso usa as camadas base e componentes.</p>

<style>
@layer reset, base, componentes, utilidades;

@layer reset {
  * { box-sizing: border-box; margin: 0; }
}
@layer base {
  body { font-family: sans-serif; color: #1c2733; padding: 2rem; }
  button { font: inherit; }
}
@layer componentes {
  .botao { background: #3457d5; color: #fff; border: none;
    padding: 0.8rem 1.6rem; border-radius: 999px; cursor: pointer; }
  .aviso { background: #fff4e0; border: 1px solid #e0a458;
    padding: 1rem; border-radius: 12px; margin-top: 1rem; }
}
@layer utilidades {
  .utilidade-destaque { background: #2e9e5b; }
}
</style>""",
"code_explanation": [
"`@layer reset, base, componentes, utilidades;` — declara a ordem de prioridade: utilidades vencem componentes, que vencem base, que vence reset.",
"`@layer reset` com `box-sizing` e margem zerada — o reset fica na camada mais fraca e nunca atropela componentes.",
"`.botao` dentro de `@layer componentes` — o botão é azul pela regra do componente.",
"`.utilidade-destaque` dentro de `@layer utilidades` — mesmo com especificidade igual à do .botao, a utilidade vence por estar numa camada posterior, deixando o botão verde.",
],
"example2_title": "Aplicando ao CSS de uma biblioteca de terceiros",
"example2_context": "Um site usa uma biblioteca de calendário pronta, cujo CSS vive brigando com os estilos da casa. A equipe quer que os estilos próprios vençam sempre, sem seletores gigantes nem !important.",
"code2": """<div class="calendario">
  <button class="dia hoje">16</button>
  <button class="dia">17</button>
  <button class="dia">18</button>
</div>

<style>
@layer biblioteca, base, componentes;

@layer biblioteca {
  /* Na prática, viria de @import url("calendario.css") layer(biblioteca); */
  .calendario .dia { background: #eeeeee; color: #333333;
    border: 1px solid #cccccc; padding: 0.6rem 0.9rem; }
  .calendario .dia.hoje { background: #999999; color: #ffffff; }
}
@layer componentes {
  .dia { border-radius: 10px; cursor: pointer; font-family: sans-serif; }
  .hoje { background: #3457d5; color: #fff; font-weight: 700; }
}
</style>""",
"example2_explanation": "Repare no truque: na camada biblioteca, o seletor .calendario .dia.hoje é bem mais específico que o .hoje da camada componentes, e mesmo assim o azul da casa vence, porque componentes vem depois de biblioteca na ordem das camadas. Na vida real, a folha da biblioteca seria importada com @import ... layer(biblioteca) e todo o CSS de terceiros ficaria contido, sem guerra de especificidade.",
"hands_on": [
"Crie o arquivo camadas.html com o botão do primeiro exemplo e confirme que ele aparece verde, não azul.",
"Remova a classe utilidade-destaque do botão e veja o azul do componente voltar.",
"Inverta a ordem na declaração inicial, colocando utilidades antes de componentes, e observe o botão ficar azul.",
"Adicione uma regra .botao fora de qualquer camada, com fundo vermelho, e confirme que ela vence todas as camadas.",
"Monte o calendário do segundo exemplo e inspecione o dia de hoje para ver qual camada venceu.",
"Reorganize um CSS seu antigo em reset, base, componentes e utilidades, declarando a ordem no topo.",
],
"exercise": "Organize o CSS de uma página simples em quatro camadas: reset, base, componentes e utilidades. Um cartão deve ter fundo branco pela camada de componentes e fundo amarelo quando também tiver a classe utilitária .fundo-alerta, mesmo com especificidade igual.",
"solution_code": """<article class="cartao fundo-alerta">
  <h3>Aviso importante</h3>
  <p>A manutenção será no domingo de manhã.</p>
</article>
<style>
@layer reset, base, componentes, utilidades;
@layer reset { * { box-sizing: border-box; margin: 0; } }
@layer base { body { font-family: sans-serif; padding: 2rem; } }
@layer componentes {
  .cartao { background: #ffffff; border: 1px solid #d7dde8;
    border-radius: 14px; padding: 1.4rem; max-width: 360px; }
}
@layer utilidades {
  .fundo-alerta { background: #fff3b0; }
}
</style>""",
"solution_explanation": "As duas classes têm a mesma especificidade, mas .fundo-alerta está na camada utilidades, declarada depois de componentes, e por isso o fundo amarelo vence. O acerto se confirma invertendo a ordem das camadas no topo e vendo o resultado virar, provando que quem manda é a arquitetura, não o seletor.",
"challenge": "Importe uma folha de estilos qualquer para dentro de uma camada usando @import com layer() e sobrescreva um estilo dela com um seletor simples na sua camada de componentes. Depois, teste o comportamento de !important entre camadas e anote o que acontece.",
"common_error": "O erro mais comum é deixar regras antigas fora de camada e estranhar que elas vencem os componentes novos. Diagnóstico: estilos sem camada têm prioridade maior que qualquer camada; procure regras soltas no arquivo. Correção: envolva tudo nas camadas declaradas e deixe fora apenas exceções conscientes e documentadas.",
"quiz": [
{"question": "O que decide a prioridade entre camadas?", "answer": "A ordem em que os nomes das camadas são declarados pela primeira vez; camadas posteriores vencem as anteriores.", "explanation": "Isso vale independentemente da especificidade dos seletores dentro de cada camada."},
{"question": "Estilos fora de camada vencem ou perdem para estilos em camadas?", "answer": "Vencem: estilos sem camada têm a maior prioridade.", "explanation": "É uma decisão de compatibilidade, e o motivo de colocar quase tudo em camadas."},
{"question": "Como colocar o CSS de uma biblioteca numa camada?", "answer": "Com @import url(...) layer(nome-da-camada).", "explanation": "Assim seus estilos vencem os da biblioteca sem seletores fortes nem !important."},
],
"summary": "Com @layer você declara uma ordem de prioridade entre reset, base, componentes e utilidades, e camadas posteriores vencem as anteriores sem guerra de especificidade. Bibliotecas entram em camadas iniciais via @import, e estilos sem camada vencem todos, então quase tudo deve viver em camadas.",
"next_bridge": "Organização também é escrita: na próxima aula, o aninhamento de regras permite escrever o CSS dos filhos dentro do pai, como a estrutura do HTML sugere.",
},
{
"number": 65,
"title": "Aninhamento de regras (nesting)",
"objective": "Ao final desta aula você saberá aninhar regras CSS dentro de outras, usar o símbolo & para referenciar o seletor pai, combinar com pseudo-classes e media queries, e reconhecer os limites para manter o código legível.",
"explanation": [
"Durante anos, quem queria escrever CSS organizado por componente recorria a pré-processadores como Sass, em grande parte pelo aninhamento: escrever as regras dos filhos dentro da regra do pai, espelhando a estrutura do HTML. Hoje o CSS nativo faz isso. Dentro de .cartao { ... }, você pode escrever h3 { ... } e o navegador entende .cartao h3; pode escrever &:hover { ... } para o próprio cartão em hover, onde o & representa o seletor pai. O resultado é um bloco por componente, fácil de ler, mover e apagar inteiro quando o componente sai do site.",
"O símbolo & é a chave das combinações: &.destaque significa o pai com a classe destaque, &::before é o pseudo-elemento do pai, e & > img são as imagens filhas diretas. Também dá para inverter a relação e escrever .tema-escuro & para estilizar o componente quando um ancestral tem aquela classe, truque muito usado em temas. Quando o seletor aninhado começa com um elemento, como h3, ele é tratado como descendente; quando começa com símbolo ou classe colada, o & deixa a intenção explícita. Na dúvida, escrever o & deixa o código mais claro para quem lê.",
"Media queries e container queries também podem viver dentro da regra: em .menu { display: flex; @media (max-width: 640px) { flex-direction: column; } }, o ajuste responsivo fica junto do componente, em vez de espalhado no fim do arquivo. O mesmo vale para @supports e para camadas. Isso muda a manutenção: ao abrir o bloco de um componente, você vê o visual, os estados, os filhos e as adaptações num lugar só. Para projetos grandes, essa localidade vale ouro e reduz o medo de mexer no CSS alheio.",
"O cuidado é com a profundidade: aninhar três, quatro, cinco níveis cria seletores longos e específicos demais, difíceis de sobrescrever, e a leitura vira uma escada. A recomendação prática é no máximo dois ou três níveis, preferindo classes próprias nos elementos importantes em vez de cadeias de descendentes. Também vale saber que o aninhamento nativo não tem variáveis de pré-processador nem mixins; ele resolve a organização, e as variáveis CSS que você já conhece cuidam dos valores. Usado com disciplina, o nesting deixa o CSS com a cara do componente que ele descreve.",
],
"code": """<article class="cartao destaque">
  <h3>Trilha completa</h3>
  <p>HTML, CSS e JavaScript em sequência guiada.</p>
  <a class="botao" href="#">Começar</a>
</article>

<style>
.cartao {
  border: 1px solid #d7dde8;
  border-radius: 14px;
  padding: 1.4rem;
  max-width: 340px;
  font-family: sans-serif;
  transition: box-shadow 0.3s ease, transform 0.3s ease;

  & h3 { margin: 0 0 0.5rem; font-size: 1.3rem; }
  & p { color: #5b6b82; line-height: 1.55; }

  &.destaque { border-color: #3457d5; background: #eef4ff; }
  &:hover { transform: translateY(-4px);
    box-shadow: 0 14px 28px rgb(0 0 0 / 0.14); }

  & .botao {
    display: inline-block; background: #3457d5; color: #fff;
    padding: 0.7rem 1.4rem; border-radius: 999px; text-decoration: none;
    &:hover, &:focus-visible { background: #27439f; }
  }
}
</style>""",
"code_explanation": [
"`.cartao { ... }` como bloco único — visual, filhos, estados e botão do componente vivem juntos.",
"`& h3` e `& p` aninhados — equivalem a .cartao h3 e .cartao p, com o & representando o seletor pai.",
"`&.destaque` — o próprio cartão quando também tem a classe destaque, sem espaço entre as classes.",
"`&:hover` — o estado de passar o mouse do cartão, declarado dentro do bloco dele.",
"`& .botao` com `&:hover` dentro — aninhamento de dois níveis para o botão e seu estado, ainda legível.",
],
"example2_title": "Aplicando no menu de uma confeitaria",
"example2_context": "O menu da confeitaria é horizontal no computador e empilha no celular. A equipe quer o ajuste responsivo junto da regra do menu, não perdido no fim do arquivo.",
"code2": """<nav class="menu">
  <a href="#">Início</a>
  <a href="#" class="atual">Cardápio</a>
  <a href="#">Encomendas</a>
  <a href="#">Contato</a>
</nav>

<style>
.menu {
  display: flex;
  gap: 0.5rem;
  font-family: sans-serif;
  background: #fff7ee;
  padding: 0.8rem 1rem;
  border-radius: 14px;

  & a {
    color: #7a3b12;
    text-decoration: none;
    padding: 0.5rem 0.9rem;
    border-radius: 999px;

    &:hover { background: #f6e3cf; }
    &.atual { background: #b45a1b; color: #fff; font-weight: 700; }
  }

  @media (max-width: 640px) {
    flex-direction: column;
    & a { text-align: center; }
  }
}
</style>""",
"example2_explanation": "O bloco .menu concentra layout, links, estados e a media query que empilha tudo em telas estreitas. Quem for dar manutenção daqui a seis meses abre um bloco só e entende o componente inteiro, em vez de caçar pedaços pelo arquivo. Repare que dentro da media query aninhada as declarações valem para o próprio .menu, e o & a continua mirando os links.",
"hands_on": [
"Crie o arquivo nesting.html com o cartão do primeiro exemplo e confira hover, destaque e botão.",
"Reescreva o mesmo CSS sem aninhamento, num arquivo separado, e compare a leitura dos dois.",
"Adicione um &::before ao cartão com uma barrinha colorida no topo, usando o & colado.",
"Monte o menu da confeitaria e reduza a janela até a media query aninhada empilhar os links.",
"Teste a inversão .tema-escuro & num componente, alternando a classe no elemento pai pelo inspetor.",
"Aninhe propositalmente cinco níveis e depois refatore para dois, notando a diferença de clareza.",
],
"exercise": "Escreva o CSS de um componente de alerta usando aninhamento: o bloco .alerta com título e texto aninhados, variação &.erro com cores vermelhas, ícone com &::before e uma media query aninhada que reduz o padding em telas estreitas.",
"solution_code": """<div class="alerta erro">
  <h3>Pagamento recusado</h3>
  <p>Confira os dados do cartão e tente novamente.</p>
</div>
<style>
.alerta {
  position: relative;
  background: #fff4e0;
  border: 1px solid #e0a458;
  border-radius: 12px;
  padding: 1rem 1rem 1rem 3rem;
  font-family: sans-serif;
  max-width: 420px;

  &::before { content: "⚠"; position: absolute; left: 1rem; top: 1rem;
    font-size: 1.3rem; }
  & h3 { margin: 0 0 0.3rem; }
  & p { margin: 0; color: #5b4a33; }

  &.erro { background: #fdecec; border-color: #d64545; }

  @media (max-width: 480px) {
    padding: 0.8rem 0.8rem 0.8rem 2.6rem;
  }
}
</style>""",
"solution_explanation": "O bloco .alerta reúne ícone, título, texto, variação de erro e ajuste de tela estreita, tudo com o & deixando claro o que é o próprio componente e o que são filhos. O acerto se vê ao remover a classe erro e o alerta voltar ao amarelo, e ao estreitar a janela e o padding diminuir sem regras fora do bloco.",
"challenge": "Pegue o CSS de um componente antigo seu, com regras espalhadas, e refatore para aninhamento com no máximo três níveis. Depois, combine nesting com @layer, colocando o bloco do componente dentro da camada de componentes.",
"common_error": "Um erro comum é esquecer o & e escrever .destaque aninhado esperando a variação do próprio elemento, quando na verdade isso mira um descendente com a classe destaque. Diagnóstico: pergunte se o alvo é o pai ou um filho; se for o pai, falta o &. Correção: use &.destaque para o mesmo elemento e & .destaque, com espaço, para descendente.",
"quiz": [
{"question": "O que o símbolo & representa no aninhamento?", "answer": "O seletor pai dentro do qual a regra está aninhada.", "explanation": "Assim, &:hover é o pai em hover e &.destaque é o pai com a classe destaque."},
{"question": "Qual a diferença entre &.erro e & .erro?", "answer": "O primeiro é o próprio elemento com a classe erro; o segundo é um descendente com a classe erro.", "explanation": "O espaço depois do & muda completamente o alvo do seletor."},
{"question": "Por que evitar aninhar muitos níveis?", "answer": "Porque gera seletores longos e específicos demais, difíceis de ler e sobrescrever.", "explanation": "Dois ou três níveis costumam bastar para organizar um componente."},
],
"summary": "O aninhamento nativo escreve filhos, estados e media queries dentro do bloco do componente, com o & representando o seletor pai. Ele melhora a localidade e a manutenção, desde que a profundidade fique em dois ou três níveis e as classes façam o trabalho pesado.",
"next_bridge": "Na próxima aula, a rolagem ganha encaixe preciso com scroll-snap, ideal para carrosséis e galerias que param exatamente em cada item.",
},
{
"number": 66,
"title": "Rolagem com encaixe: scroll-snap",
"objective": "Ao final desta aula você saberá criar carrosséis e galerias com encaixe de rolagem usando scroll-snap-type e scroll-snap-align, controlar a rigidez do encaixe e cuidar da acessibilidade da rolagem horizontal.",
"explanation": [
"Quem já deslizou um carrossel no celular conhece a sensação: o dedo solta e o item se acomoda exatamente no lugar, sem ficar cortado no meio. Esse comportamento é o scroll-snap. Ele trabalha em dupla: o contêiner rolável declara scroll-snap-type, dizendo o eixo e a rigidez do encaixe, e cada item declara scroll-snap-align, dizendo onde deve se alinhar, no início, no centro ou no fim da área visível. O navegador cuida da física do deslize e do pouso, sem JavaScript e sem bibliotecas.",
"A rigidez tem dois sabores. Com mandatory, a rolagem sempre termina encaixada num item, custe o que custar; é ótimo para carrosséis de tela cheia, mas pode prender a pessoa se um item for maior que a área visível, porque ela nunca consegue ver o fim dele. Com proximity, o encaixe só acontece quando o deslize para perto de um item, de forma gentil, e é a escolha mais segura para galerias e listas. A regra prática: mandatory para apresentações de um item por vez, proximity para quase todo o resto.",
"Detalhes que refinam a experiência: scroll-padding no contêiner cria uma margem de respiro para o item encaixado não colar na borda ou ficar sob um cabeçalho fixo; scroll-margin no item faz o mesmo pelo lado dele. O scroll-snap-stop: always obriga a parada em cada item, impedindo que um deslize forte pule vários de uma vez, útil em histórias e tutoriais passo a passo. E a rolagem suave programática, com scroll-behavior: smooth, combina bem quando botões de anterior e próximo movem o carrossel por âncoras.",
"Acessibilidade merece atenção redobrada em rolagem horizontal: conteúdo escondido fora da tela pode passar despercebido, então deixe uma pista visual, como o próximo item aparecendo cortado, indicando que há mais para o lado. Garanta que todos os itens sejam alcançáveis pelo teclado, o que acontece naturalmente se contiverem links ou botões, e considere botões de navegação como alternativa ao deslize. Por fim, encaixe obrigatório em página inteira, prendendo a rolagem vertical em seções, costuma irritar e dificultar a leitura; use com muita parcimônia.",
],
"code": """<div class="carrossel" aria-label="Destaques da semana">
  <article class="slide"><h3>HTML</h3><p>Estrutura e semântica</p></article>
  <article class="slide"><h3>CSS</h3><p>Estilo e layout</p></article>
  <article class="slide"><h3>JavaScript</h3><p>Interação e lógica</p></article>
  <article class="slide"><h3>Projetos</h3><p>Portfólio de verdade</p></article>
</div>

<style>
.carrossel { display: flex; gap: 1rem; overflow-x: auto;
  scroll-snap-type: x mandatory; scroll-padding: 1rem;
  padding: 1rem; font-family: sans-serif; }
.slide { flex: 0 0 78%; scroll-snap-align: center;
  background: linear-gradient(150deg, #3457d5, #10204d); color: #fff;
  border-radius: 18px; padding: 2.2rem 1.6rem; min-height: 180px; }
.slide h3 { font-size: 1.8rem; margin: 0 0 0.4rem; }
.slide p { margin: 0; opacity: 0.9; }
</style>""",
"code_explanation": [
"`.carrossel` com `overflow-x: auto` e `display: flex` — cria a faixa horizontal rolável com os slides lado a lado.",
"`scroll-snap-type: x mandatory` — o encaixe é no eixo horizontal e obrigatório: a rolagem sempre pousa num slide.",
"`flex: 0 0 78%` em cada slide — o slide ocupa 78% da largura, deixando o próximo aparecendo cortado como pista de que há mais.",
"`scroll-snap-align: center` — cada slide se acomoda no centro da área visível ao fim do deslize.",
"`scroll-padding: 1rem` — garante respiro nas bordas quando o slide encaixa.",
],
"example2_title": "Aplicando numa galeria de fotos de uma pousada",
"example2_context": "A página de uma pousada mostra fotos dos quartos numa faixa horizontal. A equipe quer deslize suave com encaixe gentil, sem prender a pessoa que só quer dar uma olhada rápida.",
"code2": """<div class="galeria">
  <figure><img src="quarto1.jpg" alt="Quarto com vista para o jardim"><figcaption>Suíte jardim</figcaption></figure>
  <figure><img src="quarto2.jpg" alt="Quarto com varanda"><figcaption>Suíte varanda</figcaption></figure>
  <figure><img src="cafe.jpg" alt="Mesa de café da manhã"><figcaption>Café da manhã</figcaption></figure>
  <figure><img src="piscina.jpg" alt="Piscina ao entardecer"><figcaption>Piscina</figcaption></figure>
</div>

<style>
.galeria { display: flex; gap: 0.9rem; overflow-x: auto;
  scroll-snap-type: x proximity; padding: 0.5rem;
  font-family: sans-serif; scrollbar-width: thin; }
.galeria figure { flex: 0 0 240px; margin: 0; scroll-snap-align: start; }
.galeria img { width: 100%; height: 170px; object-fit: cover;
  border-radius: 14px; display: block; }
.galeria figcaption { padding: 0.45rem 0.2rem; color: #41546e; }
</style>""",
"example2_explanation": "Aqui o encaixe é proximity e o alinhamento é start: as fotos tendem a pousar alinhadas à esquerda, mas a pessoa pode parar entre elas se quiser, sem a sensação de prisão do mandatory. A barra de rolagem fina, com scrollbar-width, mantém a pista visual de que a faixa continua, assunto da aula sobre barras personalizadas. É o equilíbrio entre elegância e liberdade para uma galeria de consulta rápida.",
"hands_on": [
"Crie o arquivo snap.html com o carrossel do primeiro exemplo e deslize com o mouse, o toque ou a barra de rolagem.",
"Troque mandatory por proximity e compare a sensação ao soltar a rolagem no meio de um slide.",
"Mude o scroll-snap-align de center para start e observe onde cada slide passa a pousar.",
"Ajuste a largura do slide para 100% e perceba como some a pista visual do próximo item.",
"Monte a galeria da pousada com imagens suas e teste o encaixe gentil em larguras diferentes.",
"Navegue pelo carrossel só com o teclado, usando Tab, e confirme que todos os itens são alcançáveis.",
],
"exercise": "Crie um carrossel de depoimentos com três cartões que ocupam 85% da largura, encaixe obrigatório no centro e respiro nas bordas. O próximo depoimento deve aparecer cortado como pista visual, e cada cartão deve conter um link para ser alcançável pelo teclado.",
"solution_code": """<div class="depoimentos">
  <blockquote class="depo">
    <p>Saí do zero e publiquei meu primeiro site em um mês.</p>
    <footer>Ana, aluna de HTML</footer>
    <a href="#">Ler a história</a>
  </blockquote>
  <blockquote class="depo">
    <p>O CSS finalmente fez sentido com os projetos.</p>
    <footer>Bruno, aluno de CSS</footer>
    <a href="#">Ler a história</a>
  </blockquote>
  <blockquote class="depo">
    <p>Hoje trabalho como desenvolvedora júnior.</p>
    <footer>Carla, aluna da trilha</footer>
    <a href="#">Ler a história</a>
  </blockquote>
</div>
<style>
.depoimentos { display: flex; gap: 1rem; overflow-x: auto;
  scroll-snap-type: x mandatory; scroll-padding: 1rem;
  padding: 1rem; font-family: sans-serif; }
.depo { flex: 0 0 85%; scroll-snap-align: center; margin: 0;
  background: #eef4ff; border-radius: 16px; padding: 1.6rem; }
.depo p { font-size: 1.15rem; line-height: 1.5; }
.depo a { color: #3457d5; font-weight: 700; }
</style>""",
"solution_explanation": "O contêiner declara encaixe obrigatório no eixo x, cada depoimento se alinha ao centro ocupando 85% da largura e o scroll-padding mantém o respiro. O acerto se confirma deslizando e vendo o pouso exato em cada cartão, com o próximo sempre espiando na borda e os links alcançáveis pelo teclado.",
"challenge": "Adicione botões de anterior e próximo que rolam o carrossel usando âncoras para os ids dos slides e scroll-behavior: smooth. Depois, experimente scroll-snap-stop: always e compare um deslize forte com e sem ele.",
"common_error": "O erro mais comum é declarar scroll-snap-align nos itens mas esquecer o scroll-snap-type no contêiner, e nenhum encaixe acontecer. Diagnóstico: verifique se o elemento com overflow é o mesmo que recebeu o snap-type. Correção: o contêiner rolável declara o tipo e o eixo; os itens declaram apenas o alinhamento.",
"quiz": [
{"question": "Quais são as duas metades do scroll-snap?", "answer": "scroll-snap-type no contêiner rolável e scroll-snap-align em cada item.", "explanation": "O contêiner define eixo e rigidez; o item define onde se acomoda."},
{"question": "Quando preferir proximity a mandatory?", "answer": "Em galerias e listas, quando a pessoa deve poder parar entre itens sem ser puxada.", "explanation": "Mandatory é para um item por vez; proximity é o encaixe gentil do dia a dia."},
{"question": "Para que serve scroll-padding no contêiner?", "answer": "Para criar respiro entre o item encaixado e a borda, ou compensar um cabeçalho fixo.", "explanation": "Ele ajusta a posição final do encaixe sem mudar o tamanho dos itens."},
],
"summary": "O scroll-snap combina scroll-snap-type no contêiner com scroll-snap-align nos itens para pousos precisos em carrosséis e galerias. Mandatory prende num item; proximity apenas sugere. Pistas visuais e acesso pelo teclado completam uma rolagem horizontal responsável.",
"next_bridge": "Carrosséis e galerias vivem de proporções bem comportadas. Na próxima aula, aspect-ratio reserva o espaço certo para imagens e vídeos antes mesmo de carregarem.",
},
{
"number": 67,
"title": "Proporção automática: aspect-ratio",
"objective": "Ao final desta aula você saberá reservar proporções com aspect-ratio, evitar saltos de layout enquanto imagens carregam, criar miniaturas uniformes com object-fit e montar caixas de vídeo 16 por 9 responsivas.",
"explanation": [
"Todo mundo já sofreu com a página que pula enquanto as imagens carregam: você vai clicar num link e o conteúdo desce porque uma foto acabou de aparecer. Esse salto tem nome, mudança de layout acumulada, e prejudica tanto a experiência quanto a avaliação do site. A propriedade aspect-ratio resolve a causa: ela declara a proporção desejada entre largura e altura, como aspect-ratio: 16 / 9, e o navegador reserva o espaço exato antes de a imagem chegar, calculando a altura a partir da largura disponível. Quando a foto carrega, ela simplesmente ocupa o lugar que já era dela.",
"A sintaxe aceita a proporção como fração, 4 / 3, 1 / 1 para quadrado, 3 / 4 para retrato, e funciona em qualquer elemento, não só imagens: cartões, caixas de vídeo, mapas incorporados e espaços de anúncio. Combinada com width: 100%, a altura se ajusta sozinha em qualquer tela, aposentando o truque antigo do padding-top em porcentagem que os veteranos conheciam. Se você declarar largura e altura fixas ao mesmo tempo, a proporção é ignorada, porque não sobra liberdade para calculá-la; o aspect-ratio brilha quando uma das dimensões é fluida.",
"Com imagens de tamanhos variados, o par aspect-ratio e object-fit: cover produz grades perfeitamente uniformes: todas as miniaturas têm a mesma proporção e a foto preenche a caixa cortando o excesso, sem distorcer. O object-position escolhe qual parte da foto sobrevive ao corte, importante quando o assunto está no topo, como um rosto. Para vídeos incorporados, um contêiner com aspect-ratio: 16 / 9 e o iframe ocupando 100% de largura e altura mantém a proporção em qualquer tela, sem faixas pretas nem deformação.",
"Também dá para usar a palavra-chave auto junto da proporção, como aspect-ratio: auto 16 / 9, que significa: use a proporção natural do conteúdo quando ele existir e, enquanto não existir, reserve 16 por 9. Isso é perfeito para imagens cujas dimensões reais variam, mas você quer um espaço reservado aproximado. E lembre que declarar width e height no HTML da imagem continua sendo boa prática: o navegador usa esses atributos para calcular a proporção automaticamente, mesmo antes do CSS. As duas técnicas se somam.",
],
"code": """<div class="grade">
  <figure class="mini"><img src="foto1.jpg" alt="Montanhas ao amanhecer" width="800" height="600"></figure>
  <figure class="mini"><img src="foto2.jpg" alt="Rua antiga com bicicletas" width="800" height="600"></figure>
  <figure class="mini"><img src="foto3.jpg" alt="Café sobre a mesa" width="800" height="600"></figure>
  <figure class="mini"><img src="foto4.jpg" alt="Praia com guarda-sóis" width="800" height="600"></figure>
</div>
<div class="video">
  <iframe src="https://exemplo.com/video" title="Aula demonstrativa" allowfullscreen></iframe>
</div>

<style>
.grade { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: 1rem; }
.mini { margin: 0; }
.mini img { width: 100%; aspect-ratio: 4 / 3; object-fit: cover;
  border-radius: 12px; display: block; }
.video { aspect-ratio: 16 / 9; max-width: 720px; margin-top: 1.5rem; }
.video iframe { width: 100%; height: 100%; border: 0; border-radius: 12px; }
</style>""",
"code_explanation": [
"`aspect-ratio: 4 / 3` nas imagens com `width: 100%` — a altura é calculada da largura, reservando o espaço antes do carregamento.",
"`object-fit: cover` — a foto preenche a caixa de proporção fixa cortando o excesso, sem distorcer, e a grade fica uniforme.",
"`width` e `height` no HTML da imagem — o navegador conhece a proporção natural desde o primeiro instante.",
"`.video` com `aspect-ratio: 16 / 9` e o iframe a 100% — a caixa de vídeo mantém a proporção de cinema em qualquer largura de tela.",
],
"example2_title": "Aplicando nos produtos de uma loja de cerâmica",
"example2_context": "Uma loja de cerâmica recebe fotos dos produtos em formatos variados, algumas verticais, outras horizontais. A vitrine precisa de cartões uniformes e sem saltos enquanto as fotos carregam.",
"code2": """<section class="vitrine">
  <article class="produto">
    <img src="vaso.jpg" alt="Vaso de cerâmica azul">
    <h3>Vaso Maré</h3><p>R$ 120,00</p>
  </article>
  <article class="produto">
    <img src="prato.jpg" alt="Prato raso de cerâmica">
    <h3>Prato Terra</h3><p>R$ 64,00</p>
  </article>
  <article class="produto">
    <img src="caneca.jpg" alt="Caneca esmaltada">
    <h3>Caneca Brasa</h3><p>R$ 48,00</p>
  </article>
</section>

<style>
.vitrine { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.2rem; font-family: sans-serif; }
.produto { border: 1px solid #e8ddd2; border-radius: 16px; overflow: hidden; }
.produto img { width: 100%; aspect-ratio: 1 / 1; object-fit: cover;
  object-position: center 30%; display: block; background: #f3ede4; }
.produto h3, .produto p { margin: 0.6rem 1rem; }
.produto p { color: #b45a1b; font-weight: 700; margin-bottom: 1rem; }
</style>""",
"example2_explanation": "Todas as fotos viram quadrados perfeitos com aspect-ratio: 1 / 1 e object-fit: cover, mesmo tendo nascido em formatos diferentes. O object-position: center 30% desloca o corte um pouco para cima, preservando a boca dos vasos e canecas. O fundo bege na imagem ocupa o espaço reservado durante o carregamento, então a vitrine nasce estável e nenhum cartão pula de lugar.",
"hands_on": [
"Crie o arquivo proporcao.html com a grade do primeiro exemplo usando imagens de tamanhos variados.",
"Recarregue a página com a rede lenta simulada no inspetor e observe o espaço reservado antes das fotos chegarem.",
"Remova o aspect-ratio e recarregue na rede lenta para ver o salto de layout acontecer.",
"Troque a proporção para 1 / 1 e depois para 3 / 4, vendo a grade mudar de personalidade.",
"Monte a vitrine de cerâmica e ajuste o object-position até o assunto principal não ser cortado.",
"Crie uma caixa de vídeo 16 por 9 e redimensione a janela conferindo que a proporção se mantém.",
],
"exercise": "Crie uma grade de avatares circulares perfeitos a partir de fotos retangulares, usando aspect-ratio e object-fit, e um banner de artigo com proporção 21 por 9 em telas largas que vira 4 por 3 em telas estreitas com media query.",
"solution_code": """<div class="equipe">
  <img src="ana.jpg" alt="Ana">
  <img src="bruno.jpg" alt="Bruno">
  <img src="carla.jpg" alt="Carla">
</div>
<img class="banner" src="banner.jpg" alt="Equipe trabalhando junta">
<style>
.equipe { display: flex; gap: 1rem; }
.equipe img { width: 96px; aspect-ratio: 1 / 1; object-fit: cover;
  border-radius: 50%; }
.banner { width: 100%; aspect-ratio: 21 / 9; object-fit: cover;
  border-radius: 16px; margin-top: 1.5rem; display: block; }
@media (max-width: 640px) {
  .banner { aspect-ratio: 4 / 3; }
}
</style>""",
"solution_explanation": "Os avatares usam proporção quadrada com corte central e border-radius total para virar círculos sem distorção. O banner muda de proporção na media query, mostrando que aspect-ratio também é responsivo. O acerto se confirma com fotos de formatos diferentes ocupando espaços idênticos e sem saltos no carregamento.",
"challenge": "Monte um cartão de notícia com imagem 16 por 9, título e resumo, e depois uma versão compacta em que a imagem vira 1 por 1 ao lado do texto usando container query. Compare com a solução antiga de altura fixa e anote as vantagens.",
"common_error": "O erro mais comum é declarar width e height fixos junto do aspect-ratio e estranhar que a proporção não manda em nada. Diagnóstico: se as duas dimensões estão travadas, não há o que calcular. Correção: deixe uma dimensão fluida, como width: 100% e altura automática, para a proporção determinar a outra.",
"quiz": [
{"question": "O que aspect-ratio: 16 / 9 faz numa caixa com width: 100%?", "answer": "Calcula a altura como 9/16 da largura, mantendo a proporção em qualquer tela.", "explanation": "É assim que caixas de vídeo e imagens reservam espaço sem truques de padding."},
{"question": "Como aspect-ratio ajuda contra saltos de layout?", "answer": "Reservando o espaço exato da imagem antes de ela carregar.", "explanation": "Quando a foto chega, ocupa o lugar já reservado e nada pula na página."},
{"question": "Qual propriedade evita distorção ao preencher uma caixa de proporção fixa?", "answer": "object-fit: cover, que corta o excesso em vez de esticar a imagem.", "explanation": "E object-position escolhe qual parte da foto sobrevive ao corte."},
],
"summary": "O aspect-ratio declara a proporção entre largura e altura e reserva espaço antes do carregamento, eliminando saltos de layout. Com object-fit: cover, fotos de qualquer formato viram miniaturas uniformes, e caixas de vídeo mantêm 16 por 9 em qualquer tela.",
"next_bridge": "Na próxima aula, os controles nativos de formulário ganham a cor da sua marca com uma única propriedade: accent-color.",
},
{
"number": 68,
"title": "Controles nativos estilizados: accent-color",
"objective": "Ao final desta aula você saberá tingir checkboxes, radios, barras de progresso e controles deslizantes com accent-color, combiná-la com color-scheme e reconhecer quando vale construir um controle personalizado.",
"explanation": [
"Caixas de seleção, botões de rádio, barras de progresso e controles deslizantes nascem com a aparência do sistema operacional, geralmente num azul padrão que pode não combinar com a sua marca. Durante anos, tingir esses controles exigia escondê-los e reconstruí-los com divs e JavaScript, perdendo acessibilidade pelo caminho. A propriedade accent-color resolve com uma linha: accent-color: #b45a1b pinta a parte de destaque do controle nativo com a sua cor, mantendo comportamento, foco, teclado e leitores de tela exatamente como o navegador entrega.",
"Ela funciona nos controles que têm uma cor de destaque: input do tipo checkbox, radio e range, além dos elementos progress e meter em alguns navegadores. O valor pode ser uma cor qualquer ou a palavra-chave auto, que devolve a escolha ao navegador. Como accent-color é herdada, declarar uma vez no :root ou no formulário tinge todos os controles descendentes, e você pode variar por seção, por exemplo uma área de perigo com controles vermelhos. Combinada com color-scheme, a experiência fica coerente também no tema escuro, porque o navegador ajusta o restante do controle.",
"Vale conhecer os limites: accent-color tinge, mas não redesenha. Tamanho, forma e espaçamento interno do controle continuam os do sistema, embora width e height consigam ampliar checkbox e radio de forma razoável nos navegadores modernos. Se o desenho pede um interruptor deslizante ou um checkbox com ícone próprio, aí sim entra a construção personalizada com appearance: none, que a aula de formulários profissionais vai detalhar. A regra de bolso: se a cor resolve, use accent-color e fique com o controle nativo; só reconstrua quando o desenho realmente exigir.",
"Um cuidado de acessibilidade: a cor de destaque precisa de contraste suficiente contra o fundo, tanto no estado marcado quanto no foco. Teste o controle marcado sobre fundos claros e escuros e não dependa só da cor para comunicar estado, pois a marquinha e o preenchimento já fazem esse papel no controle nativo. É justamente por preservar esses sinais que accent-color é considerada a forma mais segura de personalizar formulários.",
],
"code": """<form class="preferencias">
  <fieldset>
    <legend>Como quer receber novidades?</legend>
    <label><input type="checkbox" checked> Por e-mail</label>
    <label><input type="checkbox"> Por mensagem</label>
    <label><input type="checkbox" checked> No aplicativo</label>
  </fieldset>
  <fieldset>
    <legend>Frequência</legend>
    <label><input type="radio" name="freq" checked> Semanal</label>
    <label><input type="radio" name="freq"> Mensal</label>
  </fieldset>
  <label>Volume das notificações
    <input type="range" min="0" max="100" value="60">
  </label>
  <label>Progresso do curso
    <progress value="70" max="100">70%</progress>
  </label>
</form>

<style>
.preferencias { accent-color: #b45a1b; font-family: sans-serif;
  display: grid; gap: 1.2rem; max-width: 420px; }
.preferencias fieldset { border: 1px solid #e2d5c8; border-radius: 12px;
  display: grid; gap: 0.5rem; padding: 1rem; }
.preferencias input[type="checkbox"],
.preferencias input[type="radio"] { width: 1.15rem; height: 1.15rem; }
.preferencias progress { width: 100%; height: 1rem; }
</style>""",
"code_explanation": [
"`.preferencias` com `accent-color: #b45a1b` — uma declaração no formulário tinge checkboxes, radios, o controle deslizante e a barra de progresso.",
"`input[type=\"checkbox\"]` com largura e altura de 1.15rem — amplia levemente os controles para facilitar o toque, sem reconstruí-los.",
"`<progress value=\"70\" max=\"100\">70%</progress>` — a barra de progresso nativa também recebe a cor de destaque e mantém o texto de reserva.",
"`fieldset` e `legend` no HTML — agrupam as opções com significado, que o CSS apenas embeleza.",
],
"example2_title": "Aplicando nas configurações de uma loja",
"example2_context": "A página de configurações de uma loja tem uma seção comum na cor da marca e uma zona de perigo, com opções de exclusão, que deve usar controles vermelhos para reforçar o alerta.",
"code2": """<form class="config">
  <section>
    <h2>Notificações</h2>
    <label><input type="checkbox" checked> Avisar sobre pedidos</label>
    <label><input type="checkbox"> Avisar sobre promoções</label>
  </section>
  <section class="perigo">
    <h2>Zona de perigo</h2>
    <label><input type="checkbox"> Apagar histórico de compras</label>
    <label><input type="checkbox"> Excluir minha conta</label>
  </section>
</form>

<style>
.config { accent-color: #3457d5; font-family: sans-serif;
  display: grid; gap: 1.5rem; max-width: 440px; }
.config section { display: grid; gap: 0.6rem; border: 1px solid #d7dde8;
  border-radius: 14px; padding: 1.2rem; }
.config h2 { margin: 0; font-size: 1.1rem; }
.config .perigo { accent-color: #c62f3b; border-color: #f0b8bc;
  background: #fff5f5; }
.config .perigo h2 { color: #c62f3b; }
</style>""",
"example2_explanation": "Como accent-color é herdada, o formulário inteiro usa o azul da marca, e a seção de perigo redefine a propriedade para vermelho apenas no seu escopo, tingindo só os controles dela. Nenhum controle foi reconstruído: foco, teclado e leitores de tela continuam perfeitos, e o reforço visual do alerta vem de uma única linha de CSS.",
"hands_on": [
"Crie o arquivo accent.html com o formulário de preferências e veja todos os controles na cor da marca.",
"Mude a cor para um verde e confirme que checkbox, radio, range e progress acompanham juntos.",
"Remova o accent-color e compare com o azul padrão do sistema.",
"Monte as configurações da loja e verifique que só a zona de perigo fica vermelha.",
"Amplie os checkboxes para 1.4rem e teste o toque e a navegação pelo teclado com Tab e espaço.",
"Alterne o navegador para o tema escuro e confira os controles com e sem color-scheme declarado.",
],
"exercise": "Crie um formulário de inscrição em oficinas com três checkboxes e dois radios, todos tingidos com a cor roxa da sua escolha a partir de uma única declaração, controles ampliados para toque confortável e uma barra de progresso mostrando as vagas preenchidas.",
"solution_code": """<form class="oficinas">
  <fieldset>
    <legend>Oficinas de sábado</legend>
    <label><input type="checkbox" checked> Fotografia</label>
    <label><input type="checkbox"> Cerâmica</label>
    <label><input type="checkbox"> Marcenaria</label>
  </fieldset>
  <fieldset>
    <legend>Turno</legend>
    <label><input type="radio" name="turno" checked> Manhã</label>
    <label><input type="radio" name="turno"> Tarde</label>
  </fieldset>
  <label>Vagas preenchidas <progress value="45" max="60">45 de 60</progress></label>
</form>
<style>
.oficinas { accent-color: #7c3aed; font-family: sans-serif;
  display: grid; gap: 1.2rem; max-width: 400px; }
.oficinas fieldset { border: 1px solid #ddd3f5; border-radius: 12px;
  display: grid; gap: 0.55rem; padding: 1rem; }
.oficinas input { width: 1.2rem; height: 1.2rem; }
.oficinas progress { width: 100%; }
</style>""",
"solution_explanation": "Uma única declaração de accent-color no formulário tinge todos os controles e a barra de progresso de roxo, porque a propriedade é herdada. Os controles ampliados facilitam o toque sem perder o comportamento nativo. O acerto se confirma mudando a cor num lugar só e vendo o formulário inteiro acompanhar.",
"challenge": "Combine accent-color com uma variável CSS de marca e faça os controles acompanharem automaticamente o tema claro e escuro. Depois, crie uma seção em que cada grupo de opções tem sua própria cor de destaque.",
"common_error": "Um erro comum é esperar que accent-color mude o tamanho ou o formato do controle, e concluir que não funcionou. Diagnóstico: ela só tinge a parte de destaque; forma e tamanho são do sistema. Correção: ajuste width e height para ampliar, e reserve a reconstrução com appearance: none apenas para desenhos realmente personalizados.",
"quiz": [
{"question": "Quais controles o accent-color tinge?", "answer": "Checkbox, radio e range, além de progress e meter em navegadores que suportam.", "explanation": "São os controles nativos que possuem uma cor de destaque."},
{"question": "Por que declarar accent-color no formulário funciona para todos os controles?", "answer": "Porque a propriedade é herdada pelos descendentes.", "explanation": "E pode ser redefinida num escopo menor, como uma zona de perigo vermelha."},
{"question": "Qual a vantagem sobre reconstruir o controle com divs?", "answer": "Preservar comportamento, foco, teclado e acessibilidade do controle nativo.", "explanation": "Você ganha a cor da marca sem perder nada do que o navegador já entrega."},
],
"summary": "O accent-color tinge checkbox, radio, range e progress com a cor da marca numa única declaração herdada, preservando toda a acessibilidade nativa. Ele não redesenha o controle; para isso, a reconstrução personalizada entra só quando o desenho exigir.",
"next_bridge": "Na próxima aula, até a barra de rolagem entra no tema da marca, com scrollbar-width, scrollbar-color e os pseudo-elementos do WebKit.",
},
{
"number": 69,
"title": "Barras de rolagem personalizadas",
"objective": "Ao final desta aula você saberá estilizar barras de rolagem com scrollbar-width e scrollbar-color, usar os pseudo-elementos ::-webkit-scrollbar para controle fino e manter a barra visível e utilizável.",
"explanation": [
"A barra de rolagem é um dos últimos pedaços da interface que ainda carregam a cara do sistema operacional. Personalizá-la pode integrar um carrossel ou um painel ao desenho da marca, mas também pode prejudicar quem depende dela para entender onde está na página. Existem dois caminhos: as propriedades padronizadas scrollbar-width e scrollbar-color, simples e com bom suporte, e os pseudo-elementos ::-webkit-scrollbar, nascidos no Chrome e no Safari, que dão controle fino sobre cada pedaço, mas não funcionam no Firefox. A prática profissional combina os dois: o padrão como base e o WebKit como refinamento.",
"Com scrollbar-width você escolhe entre auto, thin e none; com scrollbar-color, define a cor do polegar, a parte que arrasta, e a cor da trilha, nessa ordem. Só isso já resolve a maioria dos casos: uma barra fina e discreta num carrossel, ou nas cores do tema num painel escuro. Esconder a barra com none é tentador em carrosséis, mas remove a pista de que há mais conteúdo e de quanto já foi rolado; se esconder, ofereça outra indicação clara, como setas ou o próximo item aparecendo cortado.",
"Os pseudo-elementos do WebKit detalham a anatomia: ::-webkit-scrollbar define a largura da barra, ::-webkit-scrollbar-track pinta a trilha, ::-webkit-scrollbar-thumb pinta o polegar e aceita border-radius e até bordas que simulam respiro, e ::-webkit-scrollbar-thumb:hover responde ao passar o mouse. Com isso dá para criar barras arredondadas, com margem interna e mudança de cor no hover, bem integradas ao desenho. Como são propriedades não padronizadas, trate-as como melhoria progressiva: quem não as suporta fica com a versão padronizada, sem quebrar nada.",
"Cuidados de usabilidade fecham a aula: a barra precisa de contraste suficiente contra o fundo, largura mínima confortável para arrastar com o mouse, e comportamento coerente no tema escuro, o que variáveis CSS resolvem com elegância. Evite barras tão finas ou transparentes que a pessoa não descubra que a área rola. E lembre que em muitos celulares a barra só aparece durante a rolagem, então o desenho não pode depender dela para comunicar que há mais conteúdo.",
],
"code": """<div class="painel">
  <h3>Atualizações do curso</h3>
  <p>Aula nova de container queries publicada.</p>
  <p>Exercícios de Grid revisados com novos gabaritos.</p>
  <p>Simulado de CSS disponível na área do aluno.</p>
  <p>Correção de exemplos na aula de transições.</p>
  <p>Novo projeto guiado: página de restaurante.</p>
  <p>Revisão de acessibilidade nas aulas de formulários.</p>
  <p>Certificados da turma anterior liberados.</p>
</div>

<style>
.painel { max-width: 380px; height: 220px; overflow-y: auto;
  border: 1px solid #d7dde8; border-radius: 14px; padding: 1rem 1.2rem;
  font-family: sans-serif; line-height: 1.55;
  scrollbar-width: thin;
  scrollbar-color: #3457d5 #e8edf5; }
.painel::-webkit-scrollbar { width: 10px; }
.painel::-webkit-scrollbar-track { background: #e8edf5; border-radius: 999px; }
.painel::-webkit-scrollbar-thumb { background: #3457d5; border-radius: 999px;
  border: 2px solid #e8edf5; }
.painel::-webkit-scrollbar-thumb:hover { background: #27439f; }
</style>""",
"code_explanation": [
"`scrollbar-width: thin` e `scrollbar-color: #3457d5 #e8edf5` — a base padronizada: barra fina, polegar azul e trilha clara, funcionando no Firefox e nos navegadores modernos.",
"`::-webkit-scrollbar { width: 10px }` — no Chrome e no Safari, define a largura exata da barra vertical.",
"`::-webkit-scrollbar-thumb` com `border-radius` e borda da cor da trilha — cria o polegar arredondado com respiro interno.",
"`::-webkit-scrollbar-thumb:hover` — o polegar escurece ao passar o mouse, indicando que é arrastável.",
],
"example2_title": "Aplicando num carrossel de uma loja de plantas",
"example2_context": "O carrossel de plantas da loja deve ter uma barra discreta nas cores da marca, visível o bastante para indicar que há mais produtos para o lado, sem roubar a cena das fotos.",
"code2": """<div class="prateleira">
  <article>Samambaia</article>
  <article>Costela-de-adão</article>
  <article>Jiboia</article>
  <article>Espada-de-são-jorge</article>
  <article>Orquídea</article>
  <article>Suculentas</article>
</div>

<style>
.prateleira { display: flex; gap: 1rem; overflow-x: auto;
  padding: 1rem 0.5rem 1.2rem; font-family: sans-serif;
  scrollbar-width: thin;
  scrollbar-color: #2e9e5b #e6f6ec; }
.prateleira article { flex: 0 0 180px; background: #f2faf4;
  border: 1px solid #cdeeda; border-radius: 14px; padding: 2.4rem 1rem;
  text-align: center; }
.prateleira::-webkit-scrollbar { height: 8px; }
.prateleira::-webkit-scrollbar-track { background: #e6f6ec; border-radius: 999px; }
.prateleira::-webkit-scrollbar-thumb { background: #2e9e5b; border-radius: 999px; }
</style>""",
"example2_explanation": "Na rolagem horizontal, o ::-webkit-scrollbar usa height em vez de width para definir a espessura da barra. O verde da marca no polegar e o fundo clarinho na trilha integram a barra ao desenho sem escondê-la: ela continua comunicando que a prateleira continua e quanto já foi percorrido. As propriedades padronizadas garantem o mesmo espírito no Firefox.",
"hands_on": [
"Crie o arquivo rolagem.html com o painel do primeiro exemplo e role o conteúdo observando a barra personalizada.",
"Remova os pseudo-elementos WebKit e veja o que resta só com as propriedades padronizadas no seu navegador.",
"Teste scrollbar-width com auto, thin e none, anotando o efeito de cada um na descoberta do conteúdo.",
"Monte a prateleira de plantas e ajuste a espessura da barra horizontal até ficar discreta, mas visível.",
"Aplique variáveis de tema às cores da barra e alterne entre claro e escuro para conferir a coerência.",
"Verifique o contraste do polegar contra a trilha e aumente a largura até arrastar com conforto.",
],
"exercise": "Crie uma área de comentários com altura fixa e rolagem vertical, barra fina nas cores roxas da sua escolha usando as propriedades padronizadas e os pseudo-elementos WebKit com polegar arredondado e hover mais escuro.",
"solution_code": """<section class="comentarios">
  <p><strong>Ana:</strong> A explicação de Grid ficou ótima.</p>
  <p><strong>Bruno:</strong> Consegui terminar o projeto hoje.</p>
  <p><strong>Carla:</strong> Alguém mais travou no exercício 3?</p>
  <p><strong>Diego:</strong> O gabarito comentado salvou meu dia.</p>
  <p><strong>Elisa:</strong> Já quero a próxima aula.</p>
  <p><strong>Felipe:</strong> Revisando tudo antes do simulado.</p>
</section>
<style>
.comentarios { max-width: 420px; height: 200px; overflow-y: auto;
  border: 1px solid #ddd3f5; border-radius: 14px; padding: 1rem 1.2rem;
  font-family: sans-serif; line-height: 1.55;
  scrollbar-width: thin;
  scrollbar-color: #7c3aed #efe9fd; }
.comentarios::-webkit-scrollbar { width: 10px; }
.comentarios::-webkit-scrollbar-track { background: #efe9fd; border-radius: 999px; }
.comentarios::-webkit-scrollbar-thumb { background: #7c3aed; border-radius: 999px;
  border: 2px solid #efe9fd; }
.comentarios::-webkit-scrollbar-thumb:hover { background: #5b21b6; }
</style>""",
"solution_explanation": "As propriedades padronizadas cobrem o Firefox e a base moderna, enquanto os pseudo-elementos WebKit refinam largura, arredondamento e hover no Chrome e no Safari. O acerto se confirma rolando a área nos dois motores e vendo a barra roxa, fina e claramente arrastável nos dois casos.",
"challenge": "Faça a barra de rolagem da página inteira acompanhar o tema claro e escuro usando variáveis CSS, e crie uma variante em que a barra só ganha cor forte quando o mouse está sobre a área rolável.",
"common_error": "Um erro comum é estilizar só com ::-webkit-scrollbar e concluir que funcionou, esquecendo o Firefox, onde nada muda. Diagnóstico: teste a página em mais de um navegador ou verifique se as propriedades padronizadas estão presentes. Correção: declare sempre scrollbar-width e scrollbar-color como base e use o WebKit apenas como refinamento.",
"quiz": [
{"question": "Quais são as propriedades padronizadas para a barra de rolagem?", "answer": "scrollbar-width, para a espessura, e scrollbar-color, para as cores do polegar e da trilha.", "explanation": "Elas formam a base com bom suporte, incluindo o Firefox."},
{"question": "Qual pseudo-elemento pinta a parte arrastável no Chrome?", "answer": "::-webkit-scrollbar-thumb.", "explanation": "Ele aceita fundo, border-radius, borda e até estado de hover."},
{"question": "Por que esconder a barra com scrollbar-width: none exige cuidado?", "answer": "Porque remove a pista de que há mais conteúdo e de quanto já foi rolado.", "explanation": "Se esconder, ofereça outra indicação clara, como setas ou item cortado."},
],
"summary": "Barras de rolagem se personalizam com scrollbar-width e scrollbar-color como base padronizada e ::-webkit-scrollbar como refinamento para Chrome e Safari. Mantenha contraste, espessura arrastável e coerência com o tema, sem esconder a pista de que a área rola.",
"next_bridge": "Na próxima aula, o foco do teclado ganha o destaque que merece com :focus-visible, separando o foco do mouse do foco de quem navega sem ele.",
},
{
"number": 70,
"title": "Foco visível e acessibilidade: focus-visible",
"objective": "Ao final desta aula você saberá estilizar o foco do teclado com :focus-visible, criar contornos claros e bonitos, usar :focus-within em grupos e nunca remover o indicador de foco sem substituto.",
"explanation": [
"Quem navega pelo teclado, seja por necessidade ou por preferência, precisa enxergar onde está na página: é o indicador de foco, geralmente um contorno ao redor do link ou botão atual. Durante anos, designers removeram esse contorno com outline: none porque ele aparecia também ao clicar com o mouse e parecia feio, deixando usuários de teclado completamente perdidos. A pseudo-classe :focus-visible resolve o conflito: ela aplica o estilo de foco apenas quando o navegador julga que o indicador é necessário, tipicamente na navegação por teclado, e não no clique do mouse.",
"A receita de um bom foco combina outline com espessura generosa, cor de alto contraste e um pequeno afastamento com outline-offset, para o contorno não colar no elemento. Algo como outline: 3px solid #3457d5; outline-offset: 2px funciona na maioria dos fundos. Em fundos coloridos ou escuros, um contorno duplo, combinando outline claro com box-shadow escuro, garante visibilidade em qualquer contexto. O importante é que o foco seja óbvio à primeira vista, não um detalhe que só quem já sabe onde olhar consegue ver.",
"A companheira :focus-within estiliza um contêiner quando qualquer descendente está em foco: o grupo de um campo inteiro acende, o cartão mostra suas ações, o menu se destaca. Ela é perfeita para formulários e componentes compostos. Já o :focus comum continua útil para campos de texto, onde o indicador deve aparecer também ao clicar, porque a pessoa vai digitar ali. A divisão prática: :focus para campos e estados internos, :focus-visible para o contorno de navegação, :focus-within para o grupo ao redor.",
"As regras de ouro são simples de enunciar e exigem disciplina: nunca remova o outline sem oferecer um substituto igualmente visível; teste a página inteira só com Tab, Shift+Tab e Enter, na ordem em que o foco viaja; e garanta que a ordem de foco siga a ordem visual, o que depende mais do HTML bem estruturado do que do CSS. Foco visível não é enfeite de acessibilidade para depois: é a diferença entre uma página utilizável e uma página que exclui pessoas.",
],
"code": """<nav class="menu">
  <a href="#">Início</a>
  <a href="#">Cursos</a>
  <a href="#">Blog</a>
  <button type="button">Entrar</button>
</nav>
<form class="busca">
  <label for="q">Buscar no site</label>
  <input id="q" type="search" placeholder="Ex.: flexbox">
  <button type="submit">Buscar</button>
</form>

<style>
.menu { display: flex; gap: 0.6rem; align-items: center;
  font-family: sans-serif; padding: 1rem; }
.menu a { color: #3457d5; text-decoration: none; padding: 0.5rem 0.9rem;
  border-radius: 999px; }
.menu button, .busca button { background: #3457d5; color: #fff; border: none;
  padding: 0.6rem 1.3rem; border-radius: 999px; cursor: pointer; }
:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
.busca { display: flex; gap: 0.6rem; align-items: center;
  font-family: sans-serif; padding: 0 1rem; }
.busca input { padding: 0.6rem 0.9rem; border: 1.5px solid #b9c2d0;
  border-radius: 999px; }
.busca input:focus { border-color: #3457d5; outline: none;
  box-shadow: 0 0 0 3px #c9d8ff; }
</style>""",
"code_explanation": [
"`:focus-visible` global com contorno âmbar de 3px — aparece na navegação por teclado e some no clique do mouse, resolvendo o antigo conflito.",
"`outline-offset: 2px` — afasta o contorno do elemento, deixando o foco mais legível sobre qualquer fundo.",
"`.busca input:focus` com borda azul e sombra — no campo de texto o indicador aparece também ao clicar, porque a pessoa vai digitar.",
"`border-radius: 999px` nos links e botões — o contorno acompanha o formato arredondado nos navegadores modernos.",
],
"example2_title": "Aplicando num cartão com ações escondidas",
"example2_context": "Um painel de cursos mostra botões de ação sobre o cartão apenas ao passar o mouse. Quem usa teclado precisa do mesmo acesso, com o cartão destacado quando o foco entra nele.",
"code2": """<article class="curso">
  <h3>CSS moderno</h3>
  <p>Flexbox, Grid e componentes.</p>
  <div class="acoes">
    <a href="#">Continuar</a>
    <a href="#">Detalhes</a>
  </div>
</article>

<style>
.curso { max-width: 340px; border: 1.5px solid #d7dde8; border-radius: 16px;
  padding: 1.3rem; font-family: sans-serif;
  transition: border-color 0.25s ease, box-shadow 0.25s ease; }
.curso .acoes { display: flex; gap: 1rem; opacity: 0;
  transition: opacity 0.25s ease; }
.curso:hover .acoes, .curso:focus-within .acoes { opacity: 1; }
.curso:focus-within { border-color: #3457d5;
  box-shadow: 0 0 0 3px #c9d8ff; }
.curso a { color: #3457d5; font-weight: 700; }
.curso a:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px;
  border-radius: 4px; }
</style>""",
"example2_explanation": "O :focus-within faz pelo teclado o que o hover faz pelo mouse: quando o Tab entra num dos links, as ações aparecem e o cartão inteiro ganha destaque. Sem isso, os links receberiam foco invisíveis, um dos erros de acessibilidade mais comuns em painéis. O contorno âmbar no link mostra exatamente onde o foco está dentro do cartão aceso.",
"hands_on": [
"Crie o arquivo foco.html com o menu e a busca do primeiro exemplo e navegue só com Tab, observando o contorno.",
"Clique num link com o mouse e confirme que o contorno forte não aparece, graças ao :focus-visible.",
"Adicione outline: none global temporariamente e tente navegar pelo teclado para sentir o problema que isso causa.",
"Monte o cartão do segundo exemplo e entre nele com Tab, vendo as ações aparecerem com :focus-within.",
"Teste o foco sobre fundos claros, escuros e coloridos, ajustando a cor do contorno até ficar óbvia em todos.",
"Percorra uma página sua inteira com Tab e anote qualquer parada invisível ou fora de ordem visual.",
],
"exercise": "Estilize o foco de uma página de login com campos de e-mail e senha e um botão: contorno forte apenas para teclado nos links e no botão, destaque de borda e sombra nos campos ao focar, e o formulário inteiro com leve destaque quando qualquer campo estiver em foco.",
"solution_code": """<form class="login">
  <label>E-mail <input type="email" name="email"></label>
  <label>Senha <input type="password" name="senha"></label>
  <button type="submit">Entrar</button>
  <a href="#">Esqueci minha senha</a>
</form>
<style>
.login { display: grid; gap: 1rem; max-width: 360px; padding: 1.5rem;
  border: 1.5px solid #d7dde8; border-radius: 16px; font-family: sans-serif;
  transition: box-shadow 0.25s ease, border-color 0.25s ease; }
.login:focus-within { border-color: #3457d5;
  box-shadow: 0 0 0 3px #c9d8ff; }
.login label { display: grid; gap: 0.35rem; }
.login input { padding: 0.7rem 0.9rem; border: 1.5px solid #b9c2d0;
  border-radius: 10px; }
.login input:focus { outline: none; border-color: #3457d5;
  box-shadow: 0 0 0 3px #c9d8ff; }
.login button { background: #3457d5; color: #fff; border: none;
  padding: 0.8rem; border-radius: 10px; font-weight: 700; cursor: pointer; }
.login button:focus-visible, .login a:focus-visible {
  outline: 3px solid #f59e0b; outline-offset: 2px; }
</style>""",
"solution_explanation": "Os campos usam :focus com borda e sombra, visível também ao clicar, enquanto botão e link usam :focus-visible para o contorno de teclado. O :focus-within acende o formulário inteiro. O acerto se testa navegando com Tab do início ao fim sem nunca perder de vista onde o foco está.",
"challenge": "Crie um contorno de foco duplo, com outline claro e box-shadow escuro, que funcione sobre qualquer fundo, e aplique num menu sobre foto. Depois, audite um site que você usa e anote como ele trata o foco do teclado.",
"common_error": "O erro mais grave e comum é remover o outline com outline: none sem substituto, deixando a navegação por teclado invisível. Diagnóstico: navegue pela página só com Tab; se você não sabe onde está, o foco sumiu. Correção: restaure um indicador forte com :focus-visible e só remova o padrão onde houver substituto igualmente óbvio.",
"quiz": [
{"question": "Qual a diferença entre :focus e :focus-visible?", "answer": ":focus vale sempre que o elemento está focado; :focus-visible só quando o navegador julga o indicador necessário, como no teclado.", "explanation": "Isso resolve o conflito entre desenho no clique e acessibilidade no teclado."},
{"question": "Para que serve :focus-within?", "answer": "Para estilizar um contêiner quando qualquer descendente dele está em foco.", "explanation": "É ideal para acender o grupo de um campo ou revelar ações de um cartão."},
{"question": "Qual a regra de ouro do outline?", "answer": "Nunca removê-lo sem oferecer um substituto igualmente visível.", "explanation": "Sem indicador, quem navega pelo teclado fica perdido na página."},
],
"summary": "O :focus-visible mostra o contorno forte só quando ele é necessário, como na navegação por teclado, e :focus-within destaca o grupo ao redor do foco. Campos de texto mantêm indicador também ao clicar. Nunca remova o outline sem substituto e teste tudo só com Tab.",
"next_bridge": "Acessibilidade continua na próxima aula: como respeitar quem prefere menos movimento com prefers-reduced-motion, sem tirar a vida da página para os demais.",
},
{
"number": 71,
"title": "Movimento reduzido: prefers-reduced-motion",
"objective": "Ao final desta aula você saberá detectar a preferência por movimento reduzido, acalmar animações, transições e rolagem suave, e desenhar alternativas que mantêm a comunicação sem o movimento.",
"explanation": [
"Para algumas pessoas, movimento na tela não é enfeite: animações grandes, paralaxe e rolagem suave podem causar tontura, náusea e dor de cabeça, especialmente em quem tem distúrbios vestibulares. Os sistemas operacionais oferecem a opção de reduzir movimento, e o CSS escuta essa preferência pela media query prefers-reduced-motion. Dentro de @media (prefers-reduced-motion: reduce), você acalma ou remove animações e transições, respeitando um pedido explícito da pessoa, do mesmo jeito que o tema escuro respeita a preferência de cores.",
"A abordagem mais comum é uma rede de segurança global que reduz drasticamente durações e repetições: animation-duration e transition-duration quase zero, animation-iteration-count em 1 e scroll-behavior de volta para auto. Isso neutraliza a maior parte do movimento de uma vez. Mas o ideal é ir além do corte seco e pensar no significado: se um elemento entra deslizando para indicar de onde veio, a versão calma pode simplesmente aparecer com um desvanecimento curto ou já estar no lugar. Movimento que comunica pode virar mudança de estado instantânea, sem perder a informação.",
"Nem todo movimento precisa sumir: um carregador girando comunica espera e pode continuar, talvez mais lento; uma microinteração de cor ao passar o mouse não costuma incomodar. O que mais agride é movimento grande, deslocamento de tela inteira, zoom, paralaxe e loops decorativos. Também vale o caminho inverso, cada vez mais recomendado: desenhar a página calma por padrão e adicionar movimento apenas dentro de @media (prefers-reduced-motion: no-preference). Assim, quem não declarou preferência ou usa um navegador antigo recebe a versão segura.",
"Para testar, você não precisa mudar o sistema inteiro: as ferramentas do navegador emulam a preferência nas opções de renderização, e vale incluir esse teste na rotina, junto com teclado e zoom. Lembre também que vídeos com reprodução automática e fundos animados entram na conversa, pedindo pausa ou imagem estática. Respeitar movimento reduzido não empobrece o desenho; ele continua bonito e claro, apenas parado, e quem pediu calma recebe exatamente o que pediu.",
],
"code": """<section class="hero">
  <h1 class="entra">Aprenda no seu ritmo</h1>
  <p class="entra atraso">Aulas claras, projetos reais e nenhum exagero.</p>
  <div class="carregando" role="status" aria-label="Carregando conteúdo"></div>
</section>

<style>
.hero { font-family: sans-serif; padding: 3rem 1.5rem; text-align: center; }
.entra { animation: subir 0.7s ease-out both; }
.atraso { animation-delay: 0.25s; }
@keyframes subir {
  from { opacity: 0; transform: translateY(28px); }
  to { opacity: 1; transform: translateY(0); }
}
.carregando { width: 40px; height: 40px; margin: 1.5rem auto; border-radius: 50%;
  border: 5px solid #d7dde8; border-top-color: #3457d5;
  animation: girar 0.9s linear infinite; }
@keyframes girar { to { transform: rotate(360deg); } }
html { scroll-behavior: smooth; }

@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  .entra { animation: none; }
  .carregando { animation-duration: 2.4s; }
}
</style>""",
"code_explanation": [
"`@media (prefers-reduced-motion: reduce)` — o bloco só vale para quem pediu menos movimento no sistema.",
"`.entra { animation: none }` dentro da media query — título e texto já nascem no lugar, sem deslizar nem desvanecer.",
"`scroll-behavior: auto` — a rolagem suave é desligada, porque o deslize da página inteira é um dos movimentos que mais incomodam.",
"`.carregando` com duração de 2.4s — o indicador de espera continua comunicando, apenas girando bem mais devagar.",
],
"example2_title": "Aplicando numa página com rede de segurança global",
"example2_context": "Um site com muitos componentes animados quer uma garantia geral de calma para quem pediu movimento reduzido, sem caçar cada animação uma a uma, mas sem quebrar estados finais.",
"code2": """<article class="cartao">
  <h3>Curso de animações</h3>
  <p>Transições, keyframes e ritmo.</p>
  <a class="botao" href="#">Ver curso</a>
</article>

<style>
.cartao { max-width: 320px; border: 1px solid #d7dde8; border-radius: 16px;
  padding: 1.4rem; font-family: sans-serif;
  transition: transform 0.35s ease, box-shadow 0.35s ease; }
.cartao:hover { transform: translateY(-6px) scale(1.02);
  box-shadow: 0 16px 32px rgb(0 0 0 / 0.16); }
.botao { display: inline-block; background: #3457d5; color: #fff;
  padding: 0.7rem 1.4rem; border-radius: 999px; text-decoration: none;
  transition: background-color 0.25s ease; }
.botao:hover { background: #27439f; }

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
  .cartao:hover { transform: none; }
}
</style>""",
"example2_explanation": "A rede de segurança zera praticamente todas as durações e repetições, então qualquer animação presente ou futura fica calma para quem pediu. Usar 0.01ms em vez de none preserva eventos e estados finais que dependem da animação terminar. O transform do hover é removido à parte, porque mesmo instantâneo o salto de posição incomoda; já a mudança de cor do botão pode ficar, pois não é movimento.",
"hands_on": [
"Crie o arquivo movimento.html com a seção do primeiro exemplo e veja a entrada animada normalmente.",
"Ative a emulação de prefers-reduced-motion no inspetor e recarregue, conferindo a página calma.",
"Monte o cartão do segundo exemplo e teste o hover com e sem a emulação ligada.",
"Reescreva uma animação sua no padrão inverso: calma por padrão e movimento só em no-preference.",
"Verifique a rolagem suave de âncoras com a preferência ativada e confirme o salto direto ao destino.",
"Percorra uma página animada que você usa com a preferência ligada e anote o que ela respeita e o que ignora.",
],
"exercise": "Pegue um carrossel com transição de deslize e um coração pulsante e adapte os dois para movimento reduzido: o coração deve parar de pulsar mantendo a cor, e o carrossel deve trocar de item sem deslize, mantendo o encaixe funcionando.",
"solution_code": """<span class="coracao" aria-hidden="true">♥</span>
<div class="carrossel">
  <article>HTML</article>
  <article>CSS</article>
  <article>JavaScript</article>
</div>
<style>
.coracao { display: inline-block; font-size: 2rem; color: #d64545;
  animation: pulsar 1.2s ease-in-out infinite; }
@keyframes pulsar {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.25); }
}
.carrossel { display: flex; gap: 1rem; overflow-x: auto;
  scroll-snap-type: x mandatory; scroll-behavior: smooth;
  font-family: sans-serif; }
.carrossel article { flex: 0 0 70%; scroll-snap-align: center;
  background: #eef4ff; border-radius: 14px; padding: 2rem; }
@media (prefers-reduced-motion: reduce) {
  .coracao { animation: none; }
  .carrossel { scroll-behavior: auto; }
}
</style>""",
"solution_explanation": "O coração perde a animação mas mantém cor e tamanho, continuando a comunicar favorito sem pulsar. O carrossel mantém o encaixe do scroll-snap, que ajuda a parar no item certo, mas perde a rolagem suave programática. O acerto se testa emulando a preferência e conferindo que nada se move sozinho, sem perder função.",
"challenge": "Refatore uma página sua para o padrão movimento só com no-preference, listando cada animação e decidindo o que ela comunica. Para um vídeo de fundo com reprodução automática, ofereça uma imagem estática na versão calma.",
"common_error": "Um erro comum é tratar movimento reduzido como remover tudo com animation: none global e quebrar estados que dependiam do quadro final da animação, deixando elementos invisíveis. Diagnóstico: emule a preferência e procure conteúdo sumido. Correção: prefira durações quase zero com fill mode preservado, ou defina explicitamente o estado final calmo de cada elemento.",
"quiz": [
{"question": "Qual media query detecta o pedido por menos movimento?", "answer": "prefers-reduced-motion, com o valor reduce.", "explanation": "Ela reflete a configuração de acessibilidade do sistema da pessoa."},
{"question": "Por que usar duração de 0.01ms em vez de animation: none na rede de segurança?", "answer": "Para a animação terminar quase instantaneamente preservando estados finais e eventos.", "explanation": "Remover tudo pode deixar elementos presos no estado inicial invisível."},
{"question": "Qual é o padrão inverso recomendado?", "answer": "Desenhar calmo por padrão e adicionar movimento só dentro de prefers-reduced-motion: no-preference.", "explanation": "Assim, a versão segura é a base e o movimento é o aprimoramento."},
],
"summary": "A media query prefers-reduced-motion permite acalmar animações, transições e rolagem suave para quem pediu menos movimento, seja com ajustes por componente, seja com uma rede de segurança global. Movimento que comunica vira estado instantâneo; o desenho continua claro, apenas parado.",
"next_bridge": "Na próxima aula, o contraste entra em cena: como medir, escolher cores legíveis e não depender só da cor para comunicar.",
},
{
"number": 72,
"title": "Contraste e legibilidade",
"objective": "Ao final desta aula você saberá medir a razão de contraste entre texto e fundo, aplicar os mínimos recomendados, escolher cores legíveis nos temas claro e escuro e não depender apenas da cor para transmitir informação.",
"explanation": [
"Contraste é a diferença de luminosidade entre o texto e o fundo, expressa numa razão que vai de 1 para 1, quando são idênticos, até 21 para 1, preto sobre branco. As diretrizes de acessibilidade recomendam pelo menos 4.5 para 1 para texto comum e 3 para 1 para texto grande, como títulos a partir de aproximadamente 24 pixels ou 19 em negrito, além de 3 para 1 para elementos de interface e foco. Um cinza clarinho sobre branco pode parecer elegante no seu monitor e ser simplesmente ilegível no celular sob o sol ou para quem tem baixa visão.",
"Medir é fácil: o inspetor do navegador mostra a razão de contraste ao selecionar a cor de um texto, e existem calculadoras on-line que recebem as duas cores e devolvem o veredito. O hábito profissional é conferir cada combinação de texto e fundo do desenho, incluindo estados de hover, textos sobre fotos e o tema escuro, onde o azul que passava no claro pode reprovar sobre o fundo novo. Texto sobre imagem pede uma camada escura ou clara atrás, com opacidade suficiente, para o contraste não depender da foto do dia.",
"Legibilidade vai além da razão numérica: tamanho de fonte confortável, altura de linha generosa em torno de 1.5 para texto corrido, comprimento de linha moderado, algo entre 45 e 75 caracteres, e espaçamento que deixe o texto respirar. Fontes muito finas em tamanhos pequenos somem mesmo com contraste aprovado, e texto todo em maiúsculas ou justificado com buracos entre palavras cansa a leitura. Pense no conjunto como uma conversa: contraste é o volume da voz, mas dicção e ritmo também contam.",
"Outro princípio essencial é nunca usar só a cor para comunicar: um erro indicado apenas pela borda vermelha é invisível para quem não distingue vermelho de verde, e um link que só muda de cor no meio do parágrafo pode passar despercebido. Combine cor com ícone, texto, sublinhado, negrito ou padrão. Da mesma forma, gráficos precisam de rótulos além das cores das séries. Cor é um reforço maravilhoso e um péssimo único mensageiro.",
],
"code": """<article class="artigo">
  <h1>Texto que se lê sem esforço</h1>
  <p class="meta">Publicado em 16 de dezembro · Leitura de 4 minutos</p>
  <p>Este parágrafo usa cor escura sobre fundo claro, tamanho confortável
     e altura de linha generosa. Um <a href="#">link no meio do texto</a>
     é sublinhado, não apenas colorido.</p>
  <p class="erro"><strong>Erro:</strong> o e-mail informado não é válido.</p>
</article>

<style>
.artigo { max-width: 65ch; margin: 0 auto; padding: 2rem 1.25rem;
  font-family: sans-serif; color: #1c2733; background: #ffffff;
  font-size: 1.0625rem; line-height: 1.65; }
.artigo h1 { font-size: 2rem; line-height: 1.15; }
.artigo .meta { color: #47586e; font-size: 0.95rem; }
.artigo a { color: #1d4fb8; text-decoration: underline;
  text-underline-offset: 0.18em; }
.artigo a:hover { color: #123a8a; }
.erro { background: #fdecec; border-left: 5px solid #b4232e;
  color: #7a1620; padding: 0.9rem 1rem; border-radius: 8px; }
</style>""",
"code_explanation": [
"`color: #1c2733` sobre fundo branco — contraste altíssimo para o texto principal, muito acima do mínimo de 4.5 para 1.",
"`.meta` em `#47586e` — o texto secundário é mais suave, mas ainda escuro o bastante para passar no contraste de texto comum.",
"`text-decoration: underline` nos links — o link se anuncia pelo sublinhado, não só pela cor azul.",
"`.erro` com fundo rosado, borda grossa e a palavra Erro em negrito — a informação não depende apenas da cor vermelha.",
"`max-width: 65ch` e `line-height: 1.65` — linha de comprimento confortável e respiro entre linhas para leitura longa.",
],
"example2_title": "Aplicando num aviso sobre foto de uma pousada",
"example2_context": "A pousada quer o nome e o preço sobre a foto da fachada. Sem cuidado, o texto some nas partes claras da imagem; a solução é uma camada de proteção com contraste garantido.",
"code2": """<section class="fachada">
  <div class="conteudo">
    <h2>Pousada Serra Verde</h2>
    <p>Diárias a partir de <strong>R$ 240</strong> com café da manhã</p>
    <a class="botao" href="#">Reservar</a>
  </div>
</section>

<style>
.fachada { position: relative; min-height: 340px; border-radius: 18px;
  overflow: hidden; font-family: sans-serif;
  background: url("fachada.jpg") center / cover; }
.fachada::before { content: ""; position: absolute; inset: 0;
  background: linear-gradient(to top, rgb(6 24 16 / 0.82), rgb(6 24 16 / 0.25)); }
.conteudo { position: relative; color: #ffffff; padding: 2rem;
  display: grid; align-content: end; min-height: 340px; }
.conteudo h2 { font-size: clamp(1.8rem, 1.4rem + 2vw, 2.6rem); margin: 0; }
.botao { justify-self: start; background: #ffb454; color: #40260a;
  font-weight: 700; padding: 0.75rem 1.6rem; border-radius: 999px;
  text-decoration: none; margin-top: 1rem; }
</style>""",
"example2_explanation": "O gradiente escuro sobre a foto, mais forte embaixo onde o texto mora, garante contraste para o branco independentemente da imagem. O botão usa texto marrom bem escuro sobre o laranja claro, combinação que passa com folga, em vez do branco sobre laranja que reprovaria. Assim, a foto continua bonita e a informação continua legível em qualquer tela.",
"hands_on": [
"Crie o arquivo contraste.html com o artigo do primeiro exemplo e meça o contraste de cada texto no inspetor.",
"Clareie a cor do .meta passo a passo até o inspetor reprovar, e anote a razão em que isso acontece.",
"Remova o sublinhado dos links e avalie, de longe, se ainda dá para reconhecê-los no parágrafo.",
"Monte o aviso sobre foto do segundo exemplo e troque a imagem por uma bem clara para testar a proteção.",
"Verifique os dois temas, claro e escuro, de uma página sua com uma calculadora de contraste.",
"Simule daltonismo nas ferramentas de renderização do navegador e confira erros, links e gráficos.",
],
"exercise": "Corrija uma página com texto cinza claro sobre branco, link só colorido sem sublinhado e mensagem de sucesso apenas verde. Entregue as cores com contraste aprovado para texto comum, link reconhecível sem cor e sucesso comunicado também por ícone e texto.",
"solution_code": """<main class="pagina">
  <h1>Inscrição confirmada</h1>
  <p class="sucesso"><strong>✓ Sucesso:</strong> sua vaga está reservada.</p>
  <p>Enviamos os detalhes para o seu e-mail. Se não encontrar,
     verifique a caixa de spam ou <a href="#">fale com a equipe</a>.</p>
</main>
<style>
.pagina { max-width: 62ch; margin: 0 auto; padding: 2rem 1.25rem;
  font-family: sans-serif; color: #22303f; line-height: 1.65;
  font-size: 1.0625rem; }
.pagina a { color: #1d4fb8; text-decoration: underline;
  text-underline-offset: 0.18em; }
.sucesso { background: #e6f6ec; border-left: 5px solid #1e7a46;
  color: #14532d; padding: 0.9rem 1rem; border-radius: 8px; }
</style>""",
"solution_explanation": "O texto principal escureceu até passar com folga, o link ganhou sublinhado além da cor e o sucesso combina ícone, palavra em negrito, borda e fundo, sem depender do verde. O acerto se confirma medindo cada combinação no inspetor e simulando daltonismo sem perder nenhuma informação.",
"challenge": "Audite a paleta completa de um projeto seu, incluindo hover, foco, tema escuro e textos sobre fotos, e monte uma tabela com cada combinação e sua razão de contraste. Ajuste as reprovadas mudando o mínimo possível da identidade.",
"common_error": "O erro mais comum é escolher texto cinza claro por estética e nunca medir, deixando metadados e rodapés ilegíveis para muita gente. Diagnóstico: selecione o texto no inspetor e leia a razão de contraste indicada. Correção: escureça o texto ou clareie o fundo até atingir pelo menos 4.5 para 1 no texto comum.",
"quiz": [
{"question": "Qual o contraste mínimo recomendado para texto comum?", "answer": "4.5 para 1 entre texto e fundo.", "explanation": "Texto grande e elementos de interface pedem pelo menos 3 para 1."},
{"question": "Por que não comunicar erro só com a cor vermelha?", "answer": "Porque quem não distingue cores pode não perceber a informação.", "explanation": "Combine cor com ícone, texto, borda ou padrão para a mensagem chegar a todos."},
{"question": "Como garantir contraste de texto sobre foto?", "answer": "Colocando uma camada escura ou clara atrás do texto, com opacidade suficiente.", "explanation": "Assim o contraste não depende das partes claras ou escuras da imagem."},
],
"summary": "Contraste mínimo de 4.5 para 1 no texto comum e 3 para 1 em texto grande e interface, medido no inspetor e conferido nos dois temas e sobre fotos. Legibilidade também é tamanho, altura de linha e comprimento de linha, e nenhuma informação deve depender só da cor.",
"next_bridge": "Na próxima aula, um modo ainda mais extremo de cores: o modo de cores forçadas do Windows, e como seu CSS pode cooperar com ele em vez de lutar.",
},
{
"number": 73,
"title": "Modo de cores forçadas",
"objective": "Ao final desta aula você saberá como o modo de cores forçadas altera sua página, detectar o modo com a media query forced-colors, preservar bordas e ícones importantes e usar cores do sistema.",
"explanation": [
"O modo de cores forçadas, conhecido pelo Alto Contraste do Windows, é uma configuração de acessibilidade em que o sistema substitui as cores da página por uma paleta escolhida pela pessoa: fundo, texto, links e botões passam a usar cores do sistema, como Canvas, CanvasText, LinkText e ButtonFace. Fundos decorativos, sombras e gradientes são removidos, e imagens de fundo somem. Para quem usa, isso não é um tema: é a condição para conseguir ler a tela. Seu trabalho é garantir que, quando as cores forem trocadas, a estrutura e os significados continuem visíveis.",
"A detecção é feita com @media (forced-colors: active). Dentro dela, você pode reforçar o que o modo tende a apagar: bordas em botões e cartões, contorno em elementos que dependiam de fundo colorido para se destacar, e ajustes em ícones. Um problema clássico é o botão que só se distinguia pelo fundo azul: sem fundo, ele vira texto solto, a menos que tenha borda. Outro é o gráfico ou a barra de progresso cuja informação morava nas cores; rótulos e padrões salvam o dia, como na aula de contraste.",
"As cores do sistema permitem desenhar já pensando no modo: usar ButtonText, Highlight e HighlightText, por exemplo, faz um item selecionado acompanhar a paleta da pessoa. Também existe a propriedade forced-color-adjust: none, que pede para um elemento manter suas cores originais mesmo no modo forçado. Ela deve ser raríssima, reservada para casos em que a cor é a informação, como uma amostra de cor num seletor de cores, e mesmo assim acompanhada de rótulo. Usá-la para preservar a marca é exatamente o contrário do que a pessoa pediu ao ativar o modo.",
"Testar é mais fácil do que parece: o navegador emula forced-colors nas ferramentas de renderização, e vale incluir a emulação na rotina de acessibilidade, junto com teclado, zoom e movimento reduzido. Ao testar, procure por botões sem borda, ícones que somem, estados selecionados invisíveis e textos sobre imagens de fundo que desapareceram. A boa notícia: páginas semânticas, com bordas reais e informação além da cor, costumam atravessar o modo forçado quase sem ajustes.",
],
"code": """<article class="cartao">
  <h3>Plano completo</h3>
  <p>HTML, CSS e JavaScript com projetos.</p>
  <p class="preco">R$ 49,90 por mês</p>
  <button class="botao" type="button">Assinar</button>
  <button class="botao secundario" type="button">Ver detalhes</button>
</article>
<ul class="opcoes">
  <li class="selecionada">Mensal</li>
  <li>Anual</li>
</ul>

<style>
.cartao { max-width: 340px; border: 1px solid #d7dde8; border-radius: 16px;
  padding: 1.4rem; font-family: sans-serif; background: #ffffff; }
.preco { font-size: 1.3rem; font-weight: 700; color: #3457d5; }
.botao { background: #3457d5; color: #fff; border: 2px solid #3457d5;
  padding: 0.7rem 1.4rem; border-radius: 999px; cursor: pointer;
  font-weight: 700; }
.botao.secundario { background: transparent; color: #3457d5; }
.opcoes { display: flex; gap: 0.6rem; list-style: none; padding: 0;
  font-family: sans-serif; }
.opcoes li { border: 1.5px solid #b9c2d0; border-radius: 999px;
  padding: 0.45rem 1.1rem; }
.opcoes .selecionada { background: #3457d5; color: #fff; border-color: #3457d5; }

@media (forced-colors: active) {
  .botao, .opcoes li { border: 2px solid ButtonText; }
  .opcoes .selecionada {
    background: Highlight;
    color: HighlightText;
    forced-color-adjust: none;
  }
  .cartao { border: 1px solid CanvasText; }
}
</style>""",
"code_explanation": [
"`.botao` já nasce com borda de 2px da mesma cor do fundo — quando o modo forçado remove o fundo, o botão continua delimitado.",
"`@media (forced-colors: active)` — o bloco só vale quando o modo de cores forçadas está ligado.",
"`border: 2px solid ButtonText` — usa a cor de texto de botão do sistema, acompanhando a paleta escolhida pela pessoa.",
"`.selecionada` com `Highlight` e `HighlightText` — o item escolhido usa as cores de destaque do sistema e continua óbvio.",
"`forced-color-adjust: none` apenas no item selecionado — exceção pontual para preservar o destaque, não a marca inteira.",
],
"example2_title": "Aplicando numa barra de progresso de curso",
"example2_context": "A barra de progresso de um curso é uma div colorida sobre outra. No modo forçado, os fundos somem e a pessoa perde a noção de quanto já concluiu.",
"code2": """<div class="progresso" role="progressbar" aria-valuenow="70"
     aria-valuemin="0" aria-valuemax="100" aria-label="Progresso do curso">
  <div class="preenchido" style="width: 70%"></div>
</div>
<p class="rotulo">70% do curso concluído</p>

<style>
.progresso { height: 16px; background: #e8edf5; border-radius: 999px;
  overflow: hidden; max-width: 420px; }
.preenchido { height: 100%; background: #2e9e5b; border-radius: 999px; }
.rotulo { font-family: sans-serif; color: #41546e; }

@media (forced-colors: active) {
  .progresso { border: 2px solid CanvasText; }
  .preenchido { background: Highlight; forced-color-adjust: none; }
}
</style>""",
"example2_explanation": "O rótulo em texto já garante a informação para todos, e os atributos ARIA comunicam o valor a leitores de tela. No modo forçado, a trilha ganha borda na cor do texto do sistema e o preenchimento usa Highlight com ajuste preservado, então a proporção continua visível na paleta da pessoa. É o padrão: informação em texto sempre, reforço visual adaptado ao modo.",
"hands_on": [
"Crie o arquivo forcadas.html com o cartão do primeiro exemplo e ative a emulação de forced-colors no inspetor.",
"Observe o que some: fundos, sombras e gradientes, e o que permanece: texto, bordas e estrutura.",
"Remova a borda dos botões e veja como eles se perdem no modo forçado; depois restaure.",
"Monte a barra de progresso e compare a leitura com e sem o bloco da media query.",
"Teste um ícone feito só com fundo colorido e redesenhe usando borda ou texto para sobreviver ao modo.",
"Percorra uma página sua com a emulação ligada e liste botões, estados e gráficos que precisam de reforço.",
],
"exercise": "Adapte um componente de abas em que a aba ativa só se distingue pelo fundo colorido: no modo forçado, ela deve usar Highlight e HighlightText, todas as abas devem ter borda visível e a ativa também deve ser indicada por negrito e sublinhado.",
"solution_code": """<div class="abas" role="tablist">
  <button class="aba ativa" role="tab" aria-selected="true">Aulas</button>
  <button class="aba" role="tab" aria-selected="false">Exercícios</button>
  <button class="aba" role="tab" aria-selected="false">Projetos</button>
</div>
<style>
.abas { display: flex; gap: 0.5rem; font-family: sans-serif; }
.aba { background: #eef4ff; color: #1c2733; border: 1.5px solid #b9c2d0;
  border-radius: 999px; padding: 0.55rem 1.2rem; cursor: pointer; }
.aba.ativa { background: #3457d5; color: #fff; font-weight: 700;
  text-decoration: underline; text-underline-offset: 0.2em; }
@media (forced-colors: active) {
  .aba { border: 2px solid ButtonText; }
  .aba.ativa { background: Highlight; color: HighlightText;
    forced-color-adjust: none; }
}
</style>""",
"solution_explanation": "A aba ativa já se anuncia por negrito e sublinhado além da cor, e no modo forçado recebe as cores de destaque do sistema com bordas reforçadas em todas as abas. O acerto se confirma na emulação: dá para dizer qual aba está ativa sem depender do azul original.",
"challenge": "Audite um formulário seu no modo forçado: campos, foco, erros e botões. Corrija o que sumir usando cores do sistema e bordas, sem usar forced-color-adjust: none fora de casos em que a cor é a própria informação.",
"common_error": "O erro mais comum é aplicar forced-color-adjust: none em tudo para preservar o desenho, anulando justamente a acessibilidade que a pessoa ativou. Diagnóstico: procure a propriedade no CSS e questione cada uso. Correção: remova quase todos, reforce bordas e use cores do sistema; reserve a exceção para amostras de cor e destaques pontuais.",
"quiz": [
{"question": "O que o modo de cores forçadas faz com a página?", "answer": "Substitui as cores por uma paleta do sistema escolhida pela pessoa e remove fundos decorativos e sombras.", "explanation": "É um recurso de acessibilidade, como o Alto Contraste do Windows."},
{"question": "Como detectar o modo no CSS?", "answer": "Com @media (forced-colors: active).", "explanation": "Dentro dela você reforça bordas e usa cores do sistema como Highlight e ButtonText."},
{"question": "Quando forced-color-adjust: none é aceitável?", "answer": "Raramente, quando a cor é a própria informação, como numa amostra de cor.", "explanation": "Usá-lo para preservar a marca anula o pedido de acessibilidade da pessoa."},
],
"summary": "No modo de cores forçadas, o sistema troca a paleta da página e remove fundos decorativos; seu CSS coopera detectando o modo com forced-colors, reforçando bordas, usando cores do sistema e mantendo informação além da cor. Teste com a emulação do navegador na rotina de acessibilidade.",
"next_bridge": "Da tela para o papel: na próxima aula, os estilos de impressão preparam artigos, receitas e comprovantes para sair bem na impressora e no PDF.",
},
{
"number": 74,
"title": "Estilos para impressão",
"objective": "Ao final desta aula você saberá criar uma folha de estilos de impressão com @media print, esconder navegação e anúncios, controlar quebras de página e mostrar os endereços dos links no papel.",
"explanation": [
"Muita gente imprime receitas, artigos, comprovantes e materiais de estudo, ou salva a página em PDF pelo navegador. Sem estilos de impressão, o papel recebe menus, botões, fundos coloridos que gastam tinta e textos cortados no meio da página. A media query @media print permite uma versão pensada para o papel: fundo branco, texto preto em tamanho confortável, apenas o conteúdo que importa e quebras de página em lugares sensatos. É um cuidado pequeno no código e enorme para quem imprime.",
"O primeiro passo é esconder o que só faz sentido na tela: navegação, barras laterais, botões de compartilhar, formulários de busca e elementos fixos, com display: none. Em seguida, ajuste a tipografia para o papel, onde fontes com serifa e tamanhos em pontos funcionam bem, e garanta que links sejam identificáveis: como no papel não há clique, uma técnica clássica mostra o endereço depois do link com a::after { content: \" (\" attr(href) \")\" }, aplicada só a links externos para não poluir com âncoras internas.",
"As quebras de página têm suas próprias propriedades: break-inside: avoid impede que um cartão, figura ou tabela pequena seja cortado ao meio; break-before: page força um capítulo a começar em página nova; e break-after controla o que vem depois de um título, evitando título órfão no fim da folha. A regra @page define margens e até cabeçalhos e rodapés da folha, como número de página, embora o suporte a esses detalhes varie entre navegadores. Também vale pedir print-color-adjust: exact apenas onde a cor é essencial, porque por padrão os navegadores economizam tinta removendo fundos.",
"Testar é simples: a pré-visualização de impressão do navegador mostra o resultado, e as ferramentas de desenvolvimento emulam o meio print para você depurar sem gastar papel. Inclua no teste uma página longa, com imagens e tabelas, e confira órfãos, cortes e links. Um bom estilo de impressão é invisível na tela e transforma o PDF gerado num documento apresentável, daqueles que a pessoa guarda e compartilha sem vergonha.",
],
"code": """<header class="topo"><nav>Início · Cursos · Blog</nav></header>
<main class="artigo">
  <h1>Como estudar CSS sem decoreba</h1>
  <p>Estudar com projetos pequenos e frequentes funciona melhor do que
     maratonas raras. Veja também o <a href="https://exemplo.com/guia">guia
     completo de estudos</a> e volte ao <a href="#topo">início da página</a>.</p>
  <figure>
    <img src="estudos.jpg" alt="Mesa de estudos com caderno e notebook">
    <figcaption>Um canto simples já basta para começar.</figcaption>
  </figure>
  <h2>Um plano de quatro semanas</h2>
  <p>Semana um: seletores e cores. Semana dois: Flexbox e Grid.
     Semana três: responsividade. Semana quatro: projeto final.</p>
</main>
<aside class="lateral">Assine a newsletter</aside>
<footer class="rodape">JL Code</footer>

<style>
body { font-family: sans-serif; color: #1c2733; }
.artigo { max-width: 68ch; margin: 0 auto; line-height: 1.65; }
.artigo img { max-width: 100%; border-radius: 12px; }

@media print {
  .topo, .lateral, .rodape { display: none; }
  body { font-family: Georgia, serif; font-size: 12pt; color: #000; }
  .artigo { max-width: none; }
  .artigo a { color: #000; text-decoration: underline; }
  .artigo a[href^="http"]::after {
    content: " (" attr(href) ")";
    font-size: 0.85em;
    word-break: break-all;
  }
  figure, h2 { break-inside: avoid; }
  h2 { break-after: avoid; }
  @page { margin: 2cm; }
}
</style>""",
"code_explanation": [
"`@media print` — todo o bloco só vale na impressão e na geração de PDF, sem afetar a tela.",
"`.topo, .lateral, .rodape { display: none }` — navegação, newsletter e rodapé somem do papel, sobrando o artigo.",
"`font-size: 12pt` e fonte com serifa — tipografia pensada para leitura impressa, com cor preta pura.",
"`a[href^=\"http\"]::after` com `attr(href)` — links externos mostram o endereço no papel; âncoras internas ficam limpas.",
"`break-inside: avoid` em figuras e títulos — nada de imagem ou título cortado entre duas folhas.",
"`@page { margin: 2cm }` — define as margens da folha impressa.",
],
"example2_title": "Aplicando numa receita imprimível",
"example2_context": "Um site de receitas sabe que muita gente imprime a receita para levar à cozinha. A versão de papel deve trazer título, ingredientes e preparo, sem vídeos, comentários nem anúncios.",
"code2": """<main class="receita">
  <h1>Bolo de cenoura com chocolate</h1>
  <div class="video">Vídeo do preparo</div>
  <h2>Ingredientes</h2>
  <ul>
    <li>3 cenouras médias</li>
    <li>4 ovos</li>
    <li>2 xícaras de açúcar</li>
    <li>2 e meia xícaras de farinha</li>
  </ul>
  <h2>Modo de preparo</h2>
  <ol>
    <li>Bata cenouras, ovos e óleo no liquidificador.</li>
    <li>Misture os secos e junte o creme.</li>
    <li>Asse por 40 minutos a 180 graus.</li>
  </ol>
  <section class="comentarios">Comentários de quem fez</section>
</main>

<style>
.receita { max-width: 680px; margin: 0 auto; font-family: sans-serif;
  line-height: 1.6; }
.video { aspect-ratio: 16 / 9; background: #10204d; color: #fff;
  display: grid; place-items: center; border-radius: 14px; }

@media print {
  .video, .comentarios { display: none; }
  .receita { max-width: none; font-size: 12pt; color: #000; }
  .receita h1 { font-size: 20pt; }
  .receita li { break-inside: avoid; margin-bottom: 0.35em; }
  .receita h2 { break-after: avoid; border-bottom: 1pt solid #000;
    padding-bottom: 0.2em; }
  @page { margin: 1.8cm; }
}
</style>""",
"example2_explanation": "Na impressão, vídeo e comentários desaparecem e sobra a receita limpa, com itens que não se partem entre folhas e títulos que não ficam órfãos no fim da página. O tamanho em pontos e a margem da folha deixam o resultado com cara de ficha de cozinha. Quem salva em PDF recebe o mesmo documento caprichado, sem esforço extra da equipe.",
"hands_on": [
"Crie o arquivo impressao.html com o artigo do primeiro exemplo e abra a pré-visualização de impressão.",
"Confira se navegação, lateral e rodapé sumiram e se o link externo mostra o endereço.",
"Ative a emulação de mídia print no inspetor e depure os estilos sem abrir a pré-visualização.",
"Monte a receita do segundo exemplo e gere um PDF pelo navegador para avaliar o resultado.",
"Adicione conteúdo longo até passar de uma página e ajuste as quebras para não cortar figuras nem títulos.",
"Teste uma tabela larga na impressão e decida entre reduzir a fonte ou permitir quebra entre linhas.",
],
"exercise": "Prepare os estilos de impressão de uma página de comprovante de matrícula: esconda menu e botões, mostre apenas dados do aluno, curso e valor, evite cortar o bloco de dados entre páginas e exiba o endereço completo de um link de suporte.",
"solution_code": """<nav class="menu">Início · Cursos · Sair</nav>
<main class="comprovante">
  <h1>Comprovante de matrícula</h1>
  <section class="dados">
    <p><strong>Aluno:</strong> Marina Duarte</p>
    <p><strong>Curso:</strong> CSS moderno</p>
    <p><strong>Valor:</strong> R$ 49,90 por mês</p>
    <p><strong>Início:</strong> 6 de janeiro</p>
  </section>
  <p>Dúvidas? <a href="https://exemplo.com/suporte">Fale com o suporte</a></p>
  <button type="button">Baixar aplicativo</button>
</main>
<style>
body { font-family: sans-serif; color: #1c2733; }
.comprovante { max-width: 640px; margin: 0 auto; line-height: 1.6; }
.dados { border: 1px solid #d7dde8; border-radius: 14px; padding: 1.2rem; }
@media print {
  .menu, .comprovante button { display: none; }
  body { font-size: 12pt; color: #000; }
  .comprovante { max-width: none; }
  .dados { border: 1pt solid #000; break-inside: avoid; }
  .comprovante a[href^="http"]::after {
    content: " (" attr(href) ")"; font-size: 0.85em; }
  @page { margin: 2cm; }
}
</style>""",
"solution_explanation": "Menu e botão somem no papel, o bloco de dados ganha borda preta e proteção contra corte entre páginas, e o link de suporte revela o endereço. O acerto se confirma na pré-visualização: um documento limpo, completo e legível, pronto para imprimir ou salvar em PDF.",
"challenge": "Adicione cabeçalho e rodapé de página com @page e contadores, onde o navegador suportar, e faça cada capítulo de um material longo começar em página nova com break-before. Compare o PDF gerado em dois navegadores.",
"common_error": "Um erro comum é esquecer elementos fixos e flutuantes, que se repetem ou cobrem o conteúdo em todas as folhas impressas. Diagnóstico: na pré-visualização, procure barras e botões repetidos sobre o texto. Correção: esconda navegação, elementos fixos e chamadas no bloco @media print, deixando só o conteúdo do documento.",
"quiz": [
{"question": "Qual media query guarda os estilos de impressão?", "answer": "@media print.", "explanation": "Tudo dentro dela vale só para impressão e PDF, sem afetar a tela."},
{"question": "Como mostrar o endereço dos links no papel?", "answer": "Com a::after e content usando attr(href), idealmente só em links externos.", "explanation": "No papel não há clique, então o endereço precisa estar escrito."},
{"question": "Para que serve break-inside: avoid?", "answer": "Para impedir que um bloco, como figura ou cartão, seja cortado entre duas páginas.", "explanation": "Ele empurra o bloco inteiro para a folha seguinte quando necessário."},
],
"summary": "Com @media print você esconde navegação e chamadas, ajusta a tipografia para o papel, revela endereços de links externos e controla quebras com break-inside, break-before e @page. O resultado é um PDF limpo e um papel que respeita tinta e leitura.",
"next_bridge": "Para fechar esta faixa, a próxima aula junta tudo num tema que todo site tem: formulários profissionais, bonitos, claros e acessíveis do rótulo ao erro.",
},
{
"number": 75,
"title": "Formulários profissionais",
"objective": "Ao final desta aula você saberá desenhar formulários completos com rótulos claros, campos confortáveis, estados de foco, erro e sucesso, ajuda contextual e validação visual com :invalid, :user-invalid e :has().",
"explanation": [
"Formulário é onde o site pede algo à pessoa: cadastro, compra, contato, matrícula. Um formulário profissional começa pela estrutura: cada campo com rótulo visível associado pelo for e id, agrupamentos com fieldset e legend quando fazem sentido, tipos de input corretos para o teclado certo aparecer no celular e autocomplete indicando o que cada campo guarda. O CSS entra para dar respiro: rótulo acima do campo, espaçamento consistente, largura que combina com o conteúdo esperado e áreas de toque generosas, com altura mínima em torno de 44 pixels.",
"Os estados contam a história da interação. O foco precisa ser óbvio, com borda reforçada e sombra suave, como você aprendeu na aula de foco visível. O erro deve aparecer junto do campo, em texto claro que diz o que corrigir, acompanhado de ícone e borda, nunca só de cor. Para o momento certo de mostrar o erro, o CSS moderno oferece :user-invalid, que só marca o campo depois que a pessoa interagiu com ele, evitando o formulário que já nasce todo vermelho antes de qualquer digitação. Combinado com :has(), o grupo inteiro do campo pode reagir ao erro, incluindo o rótulo e a mensagem.",
"A ajuda contextual evita o erro antes dele acontecer: um texto curto sob o campo explicando o formato esperado, como a senha mínima ou o exemplo de telefone, ligado ao campo com aria-describedby para leitores de tela. O placeholder não substitui rótulo nem ajuda, porque some ao digitar e costuma ter contraste baixo. Campos obrigatórios devem ser indicados em texto, não só com asterisco misterioso, e o botão de envio precisa de estado claro, incluindo o que acontece ao clicar, com retorno de sucesso ou resumo de erros no topo para formulários longos.",
"Por fim, o desenho precisa caber no celular sem zoom: fonte dos campos de pelo menos 16 pixels evita o zoom automático de alguns navegadores, campos empilham em uma coluna e o botão principal ocupa largura confortável. Teste o formulário inteiro pelo teclado, com leitor de tela se possível, e errando de propósito em cada campo para ver as mensagens. Formulário profissional é aquele em que a pessoa acerta de primeira e, quando erra, entende em segundos como corrigir.",
],
"code": """<form class="cadastro" action="#" method="post">
  <h2>Criar conta</h2>

  <div class="campo">
    <label for="nome">Nome completo</label>
    <input id="nome" name="nome" type="text" autocomplete="name" required>
  </div>

  <div class="campo">
    <label for="email">E-mail</label>
    <input id="email" name="email" type="email" autocomplete="email"
           aria-describedby="ajuda-email" required>
    <p class="ajuda" id="ajuda-email">Usaremos só para avisos do curso.</p>
  </div>

  <div class="campo">
    <label for="senha">Senha</label>
    <input id="senha" name="senha" type="password" autocomplete="new-password"
           minlength="8" aria-describedby="ajuda-senha" required>
    <p class="ajuda" id="ajuda-senha">Pelo menos 8 caracteres.</p>
  </div>

  <label class="aceite">
    <input type="checkbox" required>
    Aceito os termos de uso
  </label>

  <button type="submit">Criar minha conta</button>
</form>

<style>
.cadastro { display: grid; gap: 1.1rem; max-width: 420px; margin: 0 auto;
  padding: 1.6rem; border: 1px solid #d7dde8; border-radius: 18px;
  font-family: sans-serif; accent-color: #3457d5; }
.cadastro h2 { margin: 0; }
.campo { display: grid; gap: 0.4rem; }
.campo label { font-weight: 600; }
.campo input { font-size: 1rem; padding: 0.75rem 0.9rem; min-height: 48px;
  border: 1.5px solid #9fb0c3; border-radius: 10px; }
.campo input:focus { outline: none; border-color: #3457d5;
  box-shadow: 0 0 0 3px #c9d8ff; }
.campo input:user-invalid { border-color: #b4232e; }
.campo:has(input:user-invalid) .ajuda { color: #b4232e; font-weight: 600; }
.ajuda { margin: 0; font-size: 0.9rem; color: #52657c; }
.aceite { display: flex; gap: 0.6rem; align-items: center; }
.aceite input { width: 1.2rem; height: 1.2rem; }
.cadastro button { background: #3457d5; color: #fff; border: none;
  padding: 0.9rem; border-radius: 10px; font-size: 1rem; font-weight: 700;
  cursor: pointer; }
.cadastro button:hover { background: #27439f; }
.cadastro button:focus-visible { outline: 3px solid #f59e0b;
  outline-offset: 2px; }
</style>""",
"code_explanation": [
"`label for` ligado ao `id` de cada campo — clicar no rótulo foca o campo e leitores de tela anunciam o nome certo.",
"`autocomplete` em nome, e-mail e senha — o navegador preenche corretamente e a pessoa digita menos.",
"`.campo input` com fonte de 1rem e altura mínima de 48px — toque confortável e sem zoom automático no celular.",
"`input:user-invalid` com borda vermelha — o erro só aparece depois da interação, não no formulário recém-aberto.",
"`.campo:has(input:user-invalid) .ajuda` — o texto de ajuda do grupo inteiro fica vermelho e em negrito junto do erro.",
"`accent-color` no formulário — o checkbox dos termos ganha a cor da marca mantendo o comportamento nativo.",
],
"example2_title": "Aplicando na matrícula de uma escola de idiomas",
"example2_context": "A matrícula pede dados do aluno, nível e turno. A escola quer campos agrupados com sentido, escolha de turno como cartões marcáveis e erro claro sem assustar quem está começando.",
"code2": """<form class="matricula">
  <fieldset>
    <legend>Dados do aluno</legend>
    <div class="campo">
      <label for="aluno">Nome</label>
      <input id="aluno" type="text" autocomplete="name" required>
    </div>
    <div class="campo">
      <label for="nivel">Nível atual</label>
      <select id="nivel" required>
        <option value="">Selecione</option>
        <option>Iniciante</option>
        <option>Intermediário</option>
        <option>Avançado</option>
      </select>
    </div>
  </fieldset>

  <fieldset>
    <legend>Turno preferido</legend>
    <label class="turno">
      <input type="radio" name="turno" checked>
      <span>Manhã</span><small>8h às 10h</small>
    </label>
    <label class="turno">
      <input type="radio" name="turno">
      <span>Noite</span><small>19h às 21h</small>
    </label>
  </fieldset>

  <button type="submit">Confirmar matrícula</button>
</form>

<style>
.matricula { display: grid; gap: 1.4rem; max-width: 460px; margin: 0 auto;
  font-family: sans-serif; accent-color: #1e7a46; }
.matricula fieldset { border: 1px solid #cfe3d6; border-radius: 16px;
  padding: 1.2rem; display: grid; gap: 1rem; }
.matricula legend { font-weight: 700; padding: 0 0.4rem; }
.campo { display: grid; gap: 0.4rem; }
.campo label { font-weight: 600; }
.campo input, .campo select { font-size: 1rem; padding: 0.75rem 0.9rem;
  min-height: 48px; border: 1.5px solid #9db8a8; border-radius: 10px;
  background: #fff; }
.campo input:focus, .campo select:focus { outline: none;
  border-color: #1e7a46; box-shadow: 0 0 0 3px #bfe6cf; }
.turno { display: grid; grid-template-columns: auto 1fr; gap: 0.2rem 0.7rem;
  border: 2px solid #d7e5dc; border-radius: 14px; padding: 0.9rem 1rem;
  cursor: pointer; }
.turno small { grid-column: 2; color: #52657c; }
.turno:has(input:checked) { border-color: #1e7a46; background: #eef8f1; }
.turno:has(input:focus-visible) { outline: 3px solid #f59e0b;
  outline-offset: 2px; }
.matricula button { background: #1e7a46; color: #fff; border: none;
  padding: 0.95rem; border-radius: 12px; font-size: 1rem; font-weight: 700;
  cursor: pointer; }
</style>""",
"example2_explanation": "Os fieldsets agrupam dados e turno com legendas que leitores de tela anunciam, e os turnos viram cartões marcáveis com label:has(input:checked), retomando a aula do seletor de pai. O foco pelo teclado aparece no cartão inteiro com :focus-visible, e accent-color tinge os radios de verde. É a soma das aulas recentes trabalhando juntas num formulário real.",
"hands_on": [
"Crie o arquivo formulario.html com o cadastro do primeiro exemplo e preencha errando o e-mail de propósito.",
"Observe que a borda vermelha só surge depois da interação, graças ao :user-invalid, e não ao abrir a página.",
"Navegue pelo formulário inteiro só com Tab e Shift+Tab, conferindo foco e ordem dos campos.",
"Monte a matrícula do segundo exemplo e alterne os turnos com mouse e com as setas do teclado.",
"Reduza a janela para largura de celular e confirme campos empilhados, toque confortável e sem zoom ao focar.",
"Desative o CSS e verifique se o formulário continua compreensível só com o HTML semântico.",
],
"exercise": "Crie um formulário de contato profissional com nome, e-mail, assunto em select, mensagem em textarea e botão de envio. Inclua rótulos associados, ajuda sob o e-mail, foco óbvio, erro com :user-invalid e grupo do campo reagindo ao erro com :has().",
"solution_code": """<form class="contato">
  <div class="campo">
    <label for="nome">Nome</label>
    <input id="nome" type="text" autocomplete="name" required>
  </div>
  <div class="campo">
    <label for="email">E-mail</label>
    <input id="email" type="email" autocomplete="email"
           aria-describedby="ajuda-email" required>
    <p class="ajuda" id="ajuda-email">Responderemos neste endereço.</p>
  </div>
  <div class="campo">
    <label for="assunto">Assunto</label>
    <select id="assunto" required>
      <option value="">Selecione</option>
      <option>Dúvida sobre curso</option>
      <option>Pagamento</option>
      <option>Outro</option>
    </select>
  </div>
  <div class="campo">
    <label for="mensagem">Mensagem</label>
    <textarea id="mensagem" rows="5" required></textarea>
  </div>
  <button type="submit">Enviar mensagem</button>
</form>
<style>
.contato { display: grid; gap: 1.1rem; max-width: 460px; margin: 0 auto;
  padding: 1.6rem; border: 1px solid #d7dde8; border-radius: 18px;
  font-family: sans-serif; }
.campo { display: grid; gap: 0.4rem; }
.campo label { font-weight: 600; }
.campo input, .campo select, .campo textarea {
  font: inherit; font-size: 1rem; padding: 0.75rem 0.9rem;
  border: 1.5px solid #9fb0c3; border-radius: 10px; }
.campo input, .campo select { min-height: 48px; }
.campo :focus { outline: none; border-color: #3457d5;
  box-shadow: 0 0 0 3px #c9d8ff; }
.campo :user-invalid { border-color: #b4232e; }
.campo:has(:user-invalid) label { color: #b4232e; }
.campo:has(:user-invalid) .ajuda { color: #b4232e; font-weight: 600; }
.ajuda { margin: 0; font-size: 0.9rem; color: #52657c; }
.contato button { background: #3457d5; color: #fff; border: none;
  padding: 0.9rem; border-radius: 10px; font-weight: 700; cursor: pointer; }
.contato button:focus-visible { outline: 3px solid #f59e0b;
  outline-offset: 2px; }
</style>""",
"solution_explanation": "Cada campo tem rótulo associado, o e-mail tem ajuda ligada por aria-describedby e os estados de foco e erro são claros sem depender só de cor, com o grupo inteiro reagindo via :has(). O acerto se testa pelo teclado, errando de propósito e em largura de celular, sem zoom e sem perder o foco de vista.",
"challenge": "Adicione um resumo de erros no topo que aparece quando o formulário contém campo inválido após o envio, usando form:has(:user-invalid), e um estado de sucesso com borda verde usando :user-valid nos campos preenchidos corretamente.",
"common_error": "O erro mais comum é pintar todos os campos obrigatórios de vermelho com :invalid logo ao abrir a página, assustando quem nem começou a digitar. Diagnóstico: se o formulário nasce em estado de erro, a pseudo-classe está errada. Correção: use :user-invalid, que só marca depois da interação, e acompanhe com mensagem de texto clara junto do campo.",
"quiz": [
{"question": "Qual a diferença entre :invalid e :user-invalid?", "answer": ":invalid marca o campo inválido desde o início; :user-invalid só depois que a pessoa interagiu com ele.", "explanation": "Isso evita o formulário todo vermelho antes de qualquer digitação."},
{"question": "Por que o placeholder não substitui o rótulo?", "answer": "Porque some ao digitar e costuma ter contraste baixo, deixando a pessoa sem referência.", "explanation": "Rótulo visível e associado é a base de um formulário acessível."},
{"question": "Para que serve aria-describedby no texto de ajuda?", "answer": "Para ligar a ajuda ao campo, de modo que leitores de tela a anunciem junto do rótulo.", "explanation": "A ajuda visual passa a existir também para quem não enxerga a tela."},
],
"summary": "Formulários profissionais combinam HTML semântico, rótulos associados, autocomplete, ajuda contextual e estados claros de foco, erro e sucesso, com :user-invalid no momento certo e :has() fazendo o grupo reagir. No celular, fonte de 16 pixels e toque generoso completam a experiência.",
"next_bridge": "Com formulários dominados, a próxima faixa da trilha constrói componentes completos: botões e seus estados, cartões, tabelas responsivas e navegação que se adapta.",
},
]
