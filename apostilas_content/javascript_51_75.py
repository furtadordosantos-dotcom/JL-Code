LESSONS = [
{
"number": 51,
"title": "classList e estilos pelo JavaScript",
"objective": "Ao final, você saberá ligar e desligar classes CSS com classList.add, remove, toggle e contains, e também alterar estilos pontuais com a propriedade style. Isso permite mudar a aparência da página em resposta a ações do usuário sem reescrever o CSS.",
"explanation": [
"Na aula anterior você mudou o texto dos elementos; agora vai mudar como eles se parecem. A forma mais saudável de fazer isso é não escrever cores e tamanhos soltos no JavaScript, e sim preparar classes no CSS — como .destaque, .oculto ou .tema-escuro — e deixar o JavaScript apenas ligar e desligar essas classes. Assim, o visual continua morando no CSS, onde ele é fácil de ajustar, e o JavaScript cuida só do comportamento. É a mesma divisão de tarefas que você já viu entre HTML, CSS e JavaScript, agora aplicada à interação.",
"Todo elemento possui a propriedade classList, uma lista viva das classes dele. Com classList.add('destaque') você acrescenta uma classe sem apagar as que já existem; com remove, retira uma; com toggle, alterna: se a classe está presente, ela sai, e se não está, ela entra — perfeito para botões de mostrar/esconder e para o modo escuro. Já contains responde true ou false e serve para perguntar o estado atual antes de decidir o que fazer, por exemplo trocar o texto do botão entre 'Abrir' e 'Fechar'.",
"Existe também a propriedade style, que altera o estilo inline do elemento: elemento.style.color = 'red'. Ela é útil para valores calculados na hora, como a largura de uma barra de progresso em porcentagem ou a posição de um elemento que segue o mouse. Para todo o resto, prefira classes: estilos inline têm especificidade altíssima, são difíceis de sobrescrever depois e espalham decisões visuais pelo código. Uma regra prática: se o valor é fixo e conhecido, ele pertence a uma classe; se nasce de um cálculo, pode ir para o style.",
"Um detalhe que confunde iniciantes: no JavaScript, propriedades CSS com hífen viram camelCase. background-color vira backgroundColor, font-size vira fontSize e border-radius vira borderRadius. Além disso, valores precisam de unidade quando o CSS exige: style.width = '200px', e não apenas 200. Para remover um estilo inline, atribua uma string vazia: style.color = ''. E lembre que classList aceita vários nomes de uma vez em add e remove, como add('ativo', 'visivel'), o que deixa o código mais curto.",
],
"code": """// HTML esperado: <p id="aviso">Promoção válida hoje</p>
// CSS esperado: .destaque { background: #fff3cd; padding: 12px; }
const aviso = document.querySelector("#aviso");

aviso.classList.add("destaque");
console.log(aviso.classList.contains("destaque")); // true

aviso.classList.toggle("destaque");
console.log(aviso.classList.contains("destaque")); // false

aviso.style.fontSize = "20px";
aviso.style.borderRadius = "8px";
""",
"code_explanation": [
"`document.querySelector(\"#aviso\")` — seleciona o parágrafo pelo id e guarda a referência na constante aviso.",
"`aviso.classList.add(\"destaque\")` — acrescenta a classe definida no CSS, aplicando fundo e espaçamento de uma vez.",
"`aviso.classList.contains(\"destaque\")` — pergunta se a classe está presente e devolve true ou false.",
"`aviso.classList.toggle(\"destaque\")` — alterna a classe: como ela estava presente, desta vez ela é removida.",
"`aviso.style.fontSize = \"20px\"` — estilo inline pontual; repare no camelCase e na unidade px dentro da string.",
],
"example2_title": "Aplicando num cardápio de lanchonete",
"example2_context": "Uma lanchonete quer destacar os itens em promoção no cardápio digital. Ao clicar num botão, todos os pratos com desconto ganham uma borda verde e um selo visual, sem recarregar a página.",
"code2": """// HTML esperado: vários <li class="prato promo"> e um <button id="btnPromo">
const botao = document.querySelector("#btnPromo");
const pratos = document.querySelectorAll(".prato");

botao.addEventListener("click", () => {
  pratos.forEach((prato) => {
    if (prato.classList.contains("promo")) {
      prato.classList.toggle("em-oferta");
    }
  });
  botao.textContent = "Alternar destaques";
});
""",
"example2_explanation": "Aqui o contains funciona como filtro: só os pratos que já têm a classe promo recebem o destaque em-oferta. O toggle faz o mesmo botão ligar e desligar o efeito, e o forEach percorre a lista devolvida pelo querySelectorAll. Repare que nenhum estilo foi escrito no JavaScript — cores e bordas ficam no CSS, nas classes .em-oferta.",
"hands_on": [
"Crie aula51.html com um parágrafo id=\"aviso\", um botão e o CSS da classe .destaque no head.",
"Num script no fim do body, selecione o parágrafo e adicione a classe destaque; abra no navegador e confira.",
"No console, digite document.querySelector('#aviso').classList e veja a lista de classes ao vivo.",
"Troque o add por toggle ligado ao clique do botão e clique várias vezes observando o liga/desliga.",
"Adicione aviso.style.color = 'darkgreen' e depois remova com aviso.style.color = '' pelo console.",
"Crie uma segunda classe .grande no CSS e alterne as duas juntas com add('destaque', 'grande').",
],
"exercise": "Crie uma página com um título e um botão 'Modo escuro'. No CSS, defina body.escuro com fundo escuro e texto claro. Ao clicar no botão, alterne a classe escuro no body e troque o texto do botão entre 'Modo escuro' e 'Modo claro' conforme o estado.",
"solution_code": """// HTML: <button id="btnTema">Modo escuro</button>
// CSS: body.escuro { background: #1a1a1a; color: #f5f5f5; }
const btnTema = document.querySelector("#btnTema");

btnTema.addEventListener("click", () => {
  document.body.classList.toggle("escuro");
  const escuroAtivo = document.body.classList.contains("escuro");
  btnTema.textContent = escuroAtivo ? "Modo claro" : "Modo escuro";
});
""",
"solution_explanation": "A solução usa toggle para alternar o tema e contains para descobrir o estado depois da troca, ajustando o rótulo do botão com o operador ternário. Você acertou se o clique alterna fundo e texto juntos e o botão sempre anuncia a ação contrária ao estado atual, sem nenhum estilo inline.",
"challenge": "Adicione três botões de tamanho de fonte (P, M, G) que aplicam classes fonte-p, fonte-m e fonte-g num artigo, garantindo que apenas uma delas esteja ativa por vez: antes de adicionar a nova, remova as outras duas.",
"common_error": "Escrever classList.add('.destaque') com ponto, como se fosse um seletor. O classList recebe só o nome da classe, sem ponto e sem espaços: add('destaque'). Outro erro frequente é usar className = 'destaque' e apagar sem querer as classes que o elemento já tinha; o classList existe justamente para somar e retirar sem destruir o restante. Se o estilo não aparece, abra o inspetor e confira se a classe entrou no elemento e se ela existe no CSS.",
"quiz": [
{"question": "Qual método alterna uma classe, adicionando se falta e removendo se existe?", "answer": "classList.toggle()", "explanation": "O toggle inverte a presença da classe e ainda devolve true se ela ficou ativa."},
{"question": "Como se escreve background-color ao usar a propriedade style?", "answer": "backgroundColor", "explanation": "Propriedades com hífen viram camelCase no JavaScript: fontSize, borderRadius etc."},
{"question": "Quando vale usar style em vez de uma classe CSS?", "answer": "Para valores calculados na hora.", "explanation": "Larguras de progresso ou posições dinâmicas nascem de cálculo; valores fixos pertencem a classes."},
],
"summary": "Você aprendeu a controlar a aparência com classList.add, remove, toggle e contains, mantendo o visual no CSS e o comportamento no JavaScript. Também viu o style inline, seu camelCase e quando ele realmente compensa. Com isso, temas, destaques e estados visuais ficam a um clique de distância.",
"next_bridge": "Até aqui você só modificou elementos que já existiam na página. Na próxima aula, vai criar elementos novos do zero com createElement e append, montando listas e cards direto pelo JavaScript.",
},
{
"number": 52,
"title": "Criando elementos: createElement e append",
"objective": "Ao final, você saberá criar elementos com document.createElement, preencher texto, classes e atributos, e inseri-los na página com append e prepend. Com isso, listas e cards passam a nascer dos seus dados, e não de HTML escrito à mão.",
"explanation": [
"Imagine uma lista de tarefas com cem itens: escrever cem <li> no HTML seria inviável, e os itens mudam conforme o usuário usa o site. A solução é criar elementos pelo JavaScript. O document.createElement('li') fabrica um elemento novinho, ainda fora da página — ele existe na memória, mas ninguém o vê. Você então o prepara: define o texto com textContent, adiciona classes com classList, ajusta atributos com setAttribute e só no fim o encaixa na árvore do documento. Criar, preparar e inserir: essa é a sequência que você repetirá em quase todo projeto.",
"A inserção acontece com append, que coloca o elemento como último filho do pai escolhido: lista.append(item). O prepend faz o contrário, inserindo como primeiro filho — útil para mostrar o comentário mais recente no topo. O append também aceita textos e vários nós de uma vez, como lista.append(item1, item2). Já o appendChild, mais antigo, aceita um único nó e devolve o filho inserido. Na prática moderna, append e prepend resolvem quase tudo com menos cerimônia.",
"Quando você precisa montar uma estrutura maior — um card com título, preço e botão — crie cada peça e monte de dentro para fora: primeiro os filhos, depois encaixe tudo no card, e só então coloque o card na página. Montar fora da tela e inserir uma vez só é mais rápido e evita que o navegador redesenhe a página a cada pedacinho. Para listas longas vindas de um array, o padrão é percorrer os dados com forEach ou map, criando um elemento por item e anexando ao contêiner.",
"Um cuidado importante de segurança: preencha textos vindos do usuário com textContent, nunca com innerHTML, para que um texto como '<script>' seja exibido como texto, e não interpretado como código. O createElement também combina bem com dataset: item.dataset.id = '42' grava um atributo data-id, que depois você lê para saber qual registro aquele elemento representa — ponte essencial quando a lista vem de uma API.",
],
"code": """// HTML esperado: <ul id="lista"></ul>
const lista = document.querySelector("#lista");

const item = document.createElement("li");
item.textContent = "Estudar JavaScript";
item.classList.add("tarefa");
item.dataset.id = "1";

lista.append(item);
console.log(lista.children.length); // 1
""",
"code_explanation": [
"`document.querySelector(\"#lista\")` — pega a lista vazia que servirá de pai para os itens criados.",
"`document.createElement(\"li\")` — cria um item de lista novo, ainda invisível, fora da página.",
"`item.textContent = \"Estudar JavaScript\"` — preenche o texto com segurança, sem interpretar HTML.",
"`item.classList.add(\"tarefa\")` e `item.dataset.id = \"1\"` — aplicam classe para o CSS e um identificador de dados.",
"`lista.append(item)` — encaixa o item como último filho da lista; só agora ele aparece na tela.",
],
"example2_title": "Aplicando numa vitrine de papelaria",
"example2_context": "Uma papelaria quer exibir os produtos a partir de um array de dados, para trocar preços sem editar o HTML. Cada produto vira um card com nome e preço formatado.",
"code2": """// HTML esperado: <section id="vitrine"></section>
const produtos = [
  { nome: "Caderno pautado", preco: 24.9 },
  { nome: "Caneta azul", preco: 4.5 },
  { nome: "Mochila escolar", preco: 159.9 },
];
const vitrine = document.querySelector("#vitrine");

produtos.forEach((produto) => {
  const card = document.createElement("article");
  const titulo = document.createElement("h3");
  const preco = document.createElement("p");

  titulo.textContent = produto.nome;
  preco.textContent = produto.preco.toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL",
  });

  card.classList.add("card");
  card.append(titulo, preco);
  vitrine.append(card);
});
""",
"example2_explanation": "O forEach transforma cada objeto do array num card montado de dentro para fora: título e preço entram no article com um único append de dois nós, e o card pronto entra na vitrine. Se amanhã houver cinquenta produtos, o mesmo código funciona — só o array muda. O toLocaleString formata o preço em reais, com vírgula decimal.",
"hands_on": [
"Crie aula52.html com uma <ul id=\"lista\"> vazia e um script no fim do body.",
"Crie um <li> com createElement, defina o textContent e faça append na lista; confira no navegador.",
"Transforme um array de três frutas em itens da lista usando forEach.",
"Troque append por prepend num dos itens e observe a ordem mudar na tela.",
"Adicione uma classe a cada item e estilize essa classe no CSS para ver o efeito.",
"No console, inspecione lista.children e compare com os itens que você criou.",
],
"exercise": "A partir do array ['HTML', 'CSS', 'JavaScript', 'Git'], gere uma lista numerada <ol id=\"trilha\"> em que cada item mostre a posição e o nome, por exemplo '1. HTML'. Use createElement e append, sem innerHTML.",
"solution_code": """// HTML esperado: <ol id="trilha"></ol>
const materias = ["HTML", "CSS", "JavaScript", "Git"];
const trilha = document.querySelector("#trilha");

materias.forEach((materia, indice) => {
  const item = document.createElement("li");
  item.textContent = `${indice + 1}. ${materia}`;
  trilha.append(item);
});
""",
"solution_explanation": "O forEach entrega o item e o índice; somando 1 ao índice, a numeração começa em 1, como as pessoas esperam. Você acertou se a lista mostra os quatro itens na ordem do array e se nenhum innerHTML foi usado — o textContent com template string resolve com segurança.",
"challenge": "Crie uma função criarCard(titulo, descricao) que devolve um article pronto com h3 e p, e use-a para renderizar três avisos de um mural. Depois, adicione um botão 'Novo aviso' que insere um card no topo com prepend.",
"common_error": "Criar o elemento e esquecer de inseri-lo: o createElement sozinho não mostra nada, porque o nó nasce fora do documento. Se 'nada aparece', verifique se existe um append (ou prepend) ligando o elemento a algo que já está na página. Outro tropeço é reutilizar o mesmo elemento em dois appends achando que ele será copiado — ele apenas muda de lugar, pois um nó só tem um pai por vez.",
"quiz": [
{"question": "O que document.createElement('li') faz exatamente?", "answer": "Cria um elemento fora da página.", "explanation": "O nó existe na memória; só aparece depois de um append num elemento do documento."},
{"question": "Qual a diferença entre append e prepend?", "answer": "append põe no fim; prepend, no início.", "explanation": "Ambos inserem como filhos; muda a posição entre os irmãos já existentes."},
{"question": "Por que preencher texto do usuário com textContent?", "answer": "Para não interpretar HTML malicioso.", "explanation": "O textContent exibe qualquer texto como texto, evitando injeção de código na página."},
],
"summary": "Você aprendeu o ciclo criar, preparar e inserir: createElement fabrica o nó, textContent, classList e dataset o preparam, e append ou prepend o colocam na página. Combinado com arrays e forEach, isso transforma dados em listas e cards sem HTML repetido à mão.",
"next_bridge": "Se elementos podem nascer pelo JavaScript, também podem sair ou ser trocados. Na próxima aula você remove e substitui elementos com remove, replaceWith e técnicas para limpar listas inteiras.",
},
{
"number": 53,
"title": "Removendo e substituindo elementos",
"objective": "Ao final, você saberá remover elementos com remove(), esvaziar contêineres, substituir nós com replaceWith e clonar elementos com cloneNode. São as operações que completam o ciclo de vida dos elementos criados na aula anterior.",
"explanation": [
"Toda interface viva precisa desfazer o que fez: excluir uma tarefa concluída, fechar um aviso, trocar um botão de 'Carregar' por um spinner e depois pelo conteúdo. A forma moderna de remover é chamar remove() no próprio elemento: item.remove(). Ele se desliga do pai e some da tela, sem você precisar guardar referência ao contêiner. O método antigo, pai.removeChild(filho), ainda aparece em código legado, mas o remove() é mais direto e legível para o dia a dia.",
"Para esvaziar um contêiner inteiro — por exemplo, antes de renderizar uma lista filtrada — você tem três caminhos. O mais simples é contêiner.replaceChildren(), que remove todos os filhos de uma vez e ainda aceita novos nós como argumentos, trocando o conteúdo inteiro numa chamada só. Também funcionam contêiner.innerHTML = '' e o laço while (contêiner.firstChild) contêiner.firstChild.remove(). Prefira replaceChildren: é explícito, rápido e não passa pelo interpretador de HTML.",
"Substituir um elemento por outro é trabalho do replaceWith: antigo.replaceWith(novo). Ele aceita um elemento novo ou até um texto. Um uso clássico é trocar um parágrafo 'Carregando...' pelo resultado quando os dados chegam. Já o cloneNode(true) cria uma cópia profunda do elemento, incluindo filhos, classes e atributos — ótimo para repetir um modelo de card. Atenção: o clone copia também os ids, gerando duplicados inválidos, e não copia os ouvintes de evento adicionados com addEventListener.",
"Remover não é o mesmo que esconder. Esconder com uma classe .oculto mantém o elemento no documento, pronto para reaparecer com toggle — ideal para menus e abas. Remover destrói o nó da tela; se você guardou a referência numa variável, pode reinseri-lo depois com append, mas se não guardou, precisará recriá-lo. Escolha conforme a intenção: estado temporário pede classe; exclusão de verdade pede remove().",
],
"code": """// HTML esperado: <ul id="lista"><li>HTML</li><li>CSS</li><li>JS</li></ul>
const lista = document.querySelector("#lista");
const itens = lista.querySelectorAll("li");

itens[1].remove(); // some o item "CSS"
console.log(lista.children.length); // 2

const novoItem = document.createElement("li");
novoItem.textContent = "JavaScript";
itens[2].replaceWith(novoItem);

lista.replaceChildren(); // esvazia a lista inteira
console.log(lista.children.length); // 0
""",
"code_explanation": [
"`lista.querySelectorAll(\"li\")` — busca os itens dentro da lista e devolve uma NodeList indexável.",
"`itens[1].remove()` — o próprio item se remove do documento; o 'CSS' desaparece da tela.",
"`document.createElement(\"li\")` — cria o elemento substituto, já com o texto 'JavaScript'.",
"`itens[2].replaceWith(novoItem)` — troca o item antigo 'JS' pelo novo, na mesma posição.",
"`lista.replaceChildren()` — sem argumentos, remove todos os filhos e deixa a lista vazia.",
],
"example2_title": "Aplicando numa lista de compras da feira",
"example2_context": "Num aplicativo de feira, cada item da lista tem um botão de excluir. Ao clicar, só aquele item some, e um contador mostra quantos restam para comprar.",
"code2": """// HTML esperado: <ul id="compras"></ul><p id="restam"></p>
const compras = document.querySelector("#compras");
const restam = document.querySelector("#restam");
const itensFeira = ["Banana", "Queijo minas", "Café", "Pão de queijo"];

function atualizarContador() {
  restam.textContent = `Restam ${compras.children.length} itens`;
}

itensFeira.forEach((nome) => {
  const item = document.createElement("li");
  const botao = document.createElement("button");
  item.textContent = nome + " ";
  botao.textContent = "Excluir";
  botao.addEventListener("click", () => {
    item.remove();
    atualizarContador();
  });
  item.append(botao);
  compras.append(item);
});
atualizarContador();
""",
"example2_explanation": "Cada botão guarda, pela closure, a referência do seu próprio item; ao clicar, item.remove() apaga exatamente aquela linha e o contador é recalculado a partir de compras.children.length. Repare que a contagem vem do DOM atualizado, e não de uma variável paralela que poderia dessincronizar.",
"hands_on": [
"Crie aula53.html com uma lista de quatro itens escritos no HTML e um script no fim do body.",
"Selecione o segundo item e remova-o com remove(); confira o resultado no navegador.",
"Crie um item novo e use replaceWith para trocar o último item da lista por ele.",
"Chame replaceChildren() na lista e confirme que ela fica vazia no inspetor de elementos.",
"Recrie três itens pelo JavaScript e depois esvazie de novo, repetindo o ciclo.",
"Clone um item com cloneNode(true), mude o texto do clone e insira-o com append.",
],
"exercise": "Monte uma lista de avisos com três itens criados pelo JavaScript. Adicione um botão 'Limpar tudo' que esvazia a lista com replaceChildren() e um botão 'Restaurar' que recria os três avisos originais a partir de um array.",
"solution_code": """// HTML: <ul id="avisos"></ul><button id="limpar">Limpar tudo</button>
//       <button id="restaurar">Restaurar</button>
const avisos = document.querySelector("#avisos");
const textos = ["Reunião às 10h", "Entrega na sexta", "Novo curso no ar"];

function renderizar() {
  avisos.replaceChildren();
  textos.forEach((texto) => {
    const item = document.createElement("li");
    item.textContent = texto;
    avisos.append(item);
  });
}

document.querySelector("#limpar").addEventListener("click", () => {
  avisos.replaceChildren();
});
document.querySelector("#restaurar").addEventListener("click", renderizar);
renderizar();
""",
"solution_explanation": "A função renderizar primeiro esvazia e depois reconstrói a partir do array, o que evita duplicações ao clicar em Restaurar várias vezes. Você acertou se Limpar deixa a lista vazia, Restaurar traz os três itens de volta e cliques repetidos não multiplicam os avisos.",
"challenge": "Adicione a cada aviso um botão 'Arquivar' que, em vez de excluir, move o item para uma segunda lista 'Arquivados' usando append no novo pai — observe que o nó muda de lugar sem ser recriado, mantendo até o botão funcionando.",
"common_error": "Tentar remover um elemento que já foi removido ou usar uma referência velha depois de re-renderizar a lista: o remove() num nó órfão não dá erro, mas também não faz nada visível, o que gera a sensação de que 'o botão parou de funcionar'. Diagnostique conferindo no console se o elemento ainda está no documento com document.contains(elemento) e, ao recriar listas, busque as referências de novo em vez de reaproveitar as antigas.",
"quiz": [
{"question": "Qual método remove o próprio elemento do documento?", "answer": "elemento.remove()", "explanation": "Ele desliga o nó do pai sem precisar referenciar o contêiner."},
{"question": "Como esvaziar um contêiner de forma moderna e explícita?", "answer": "contêiner.replaceChildren()", "explanation": "Sem argumentos, remove todos os filhos; com argumentos, troca o conteúdo inteiro."},
{"question": "O que cloneNode(true) não copia?", "answer": "Ouvintes de evento.", "explanation": "Ele copia estrutura, classes e atributos (inclusive ids), mas não os addEventListener."},
],
"summary": "Você completou o ciclo de vida dos elementos: remove() exclui, replaceChildren() esvazia ou troca o conteúdo, replaceWith() substitui um nó por outro e cloneNode(true) copia estruturas. Também diferenciou remover de esconder com classe, escolhendo conforme a intenção.",
"next_bridge": "Nos exemplos, cliques já apareceram de passagem. Na próxima aula, eventos de clique ganham o palco: addEventListener, contadores, alternâncias e os cuidados para não registrar o mesmo ouvinte duas vezes.",
},
{
"number": 54,
"title": "Eventos de clique",
"objective": "Ao final, você saberá reagir a cliques com addEventListener, atualizar contadores e estados da interface, e remover ouvintes com removeEventListener. É a base de praticamente toda interação que você construirá daqui em diante.",
"explanation": [
"Até agora, seu código rodava uma vez, de cima para baixo, e parava. Eventos mudam o jogo: você registra uma função para ser chamada quando algo acontecer — um clique, uma tecla, o envio de um formulário — e o navegador a executa no momento certo. O registro é feito com addEventListener('click', funcao). Repare que você passa a função sem parênteses: está entregando a receita para depois, e não executando agora. Esse é, de longe, o erro mais comum de quem começa, e vale gravá-lo desde já.",
"Um mesmo elemento pode ter vários ouvintes para o mesmo evento, e todos serão chamados na ordem em que foram registrados. Isso é uma vantagem sobre o antigo atributo onclick no HTML ou a propriedade elemento.onclick, que aceita uma única função e mistura comportamento com marcação. Com addEventListener, o HTML fica limpo, o JavaScript concentra a lógica e equipes diferentes podem adicionar reações sem se atropelar.",
"Para remover um ouvinte, use removeEventListener com exatamente a mesma função registrada — por isso, quando você prevê a remoção, guarde a função numa constante nomeada em vez de usar uma arrow anônima. Existe ainda a opção { once: true }, que faz o ouvinte se autodestruir após o primeiro disparo, perfeita para botões de 'aceitar' ou tutoriais de primeira visita. E lembre: cliques também acontecem via teclado (Enter e Espaço num botão focado disparam click), então usar botões de verdade já nasce acessível.",
"Por dentro, cada clique carrega informações que você pode aproveitar: a função recebe um objeto de evento com coordenadas, teclas modificadoras e o elemento alvo — tema aprofundado daqui a três aulas. Por ora, foque no padrão mental: selecionar o elemento, registrar o ouvinte, e dentro dele ler o estado atual, decidir e atualizar a interface. Contadores, curtidas, abas e menus são todos variações desse mesmo esqueleto.",
],
"code": """// HTML esperado: <button id="curtir">Curtir</button><p id="total">0 curtidas</p>
const botao = document.querySelector("#curtir");
const total = document.querySelector("#total");
let curtidas = 0;

function registrarCurtida() {
  curtidas++;
  total.textContent = `${curtidas} curtida(s)`;
}

botao.addEventListener("click", registrarCurtida);
""",
"code_explanation": [
"`document.querySelector(\"#curtir\")` — seleciona o botão que receberá o ouvinte de clique.",
"`let curtidas = 0` — o estado fica numa variável fora da função, sobrevivendo entre cliques.",
"`function registrarCurtida()` — a função que será chamada a cada clique; ela soma e atualiza o texto.",
"`botao.addEventListener(\"click\", registrarCurtida)` — registra a função sem parênteses, para o navegador chamá-la depois.",
],
"example2_title": "Aplicando num controle de quantidade de pizzaria",
"example2_context": "Num pedido de pizzaria, botões de mais e menos ajustam a quantidade de pizzas, sem deixar o valor passar de 10 nem cair abaixo de 1, e o preço total acompanha na hora.",
"code2": """// HTML: <button id="menos">-</button><span id="qtd">1</span>
//       <button id="mais">+</button><p id="preco"></p>
const qtdEl = document.querySelector("#qtd");
const precoEl = document.querySelector("#preco");
const precoUnitario = 49.9;
let quantidade = 1;

function atualizar() {
  qtdEl.textContent = quantidade;
  const total = quantidade * precoUnitario;
  precoEl.textContent = total.toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL",
  });
}

document.querySelector("#mais").addEventListener("click", () => {
  if (quantidade < 10) quantidade++;
  atualizar();
});
document.querySelector("#menos").addEventListener("click", () => {
  if (quantidade > 1) quantidade--;
  atualizar();
});
atualizar();
""",
"example2_explanation": "Os dois botões mexem na mesma variável quantidade, cada um com seu limite, e chamam a mesma função atualizar para redesenhar a tela — assim, a exibição nunca dessincroniza do estado. Repare no padrão: o ouvinte muda o dado, e uma função separada cuida de mostrar. Esse desenho vai se repetir em projetos inteiros.",
"hands_on": [
"Crie aula54.html com um botão e um parágrafo de contador, mais o script no fim do body.",
"Registre um ouvinte de clique que some 1 e atualize o texto; clique várias vezes e observe.",
"Adicione um segundo ouvinte no mesmo botão que mude a cor de fundo e veja os dois rodarem.",
"Registre um ouvinte com { once: true } mostrando um alerta e confirme que ele só dispara uma vez.",
"Guarde uma função nomeada, registre-a e depois remova com removeEventListener; teste o clique.",
"Navegue com Tab até o botão e pressione Enter e Espaço, confirmando que o clique também dispara.",
],
"exercise": "Crie um botão 'Mostrar detalhes' e um parágrafo escondido com a classe .oculto (display: none). Ao clicar, alterne a classe do parágrafo e troque o texto do botão entre 'Mostrar detalhes' e 'Esconder detalhes'.",
"solution_code": """// HTML: <button id="alternar">Mostrar detalhes</button>
//       <p id="detalhes" class="oculto">Entrega em até 3 dias úteis.</p>
// CSS: .oculto { display: none; }
const botao = document.querySelector("#alternar");
const detalhes = document.querySelector("#detalhes");

botao.addEventListener("click", () => {
  const ficouOculto = detalhes.classList.toggle("oculto");
  botao.textContent = ficouOculto ? "Mostrar detalhes" : "Esconder detalhes";
});
""",
"solution_explanation": "O toggle devolve true quando a classe ficou ativa, ou seja, quando o parágrafo acabou de esconder — e é esse retorno que decide o rótulo do botão. Você acertou se texto e visibilidade alternam sempre em sincronia, sem variáveis extras de controle.",
"challenge": "Crie um botão de 'seguir' que alterna entre 'Seguir' e 'Seguindo', muda de cor com uma classe e atualiza um contador de seguidores somando ou subtraindo conforme o estado, sem deixar o contador ficar negativo.",
"common_error": "Escrever addEventListener('click', minhaFuncao()) com parênteses: a função roda imediatamente, uma única vez, e o que é registrado é o retorno dela (geralmente undefined), então o clique não faz nada. Se o comportamento acontece ao carregar a página e nunca no clique, procure os parênteses indevidos. A forma certa entrega a função: addEventListener('click', minhaFuncao).",
"quiz": [
{"question": "Por que passamos a função sem parênteses ao addEventListener?", "answer": "Para o navegador chamá-la no evento.", "explanation": "Com parênteses ela executaria na hora do registro, e não no clique."},
{"question": "Quantos ouvintes de clique um elemento pode ter?", "answer": "Vários, todos são chamados.", "explanation": "Diferente do onclick, o addEventListener acumula ouvintes na ordem de registro."},
{"question": "Para que serve a opção { once: true }?", "answer": "Remover o ouvinte após o 1º disparo.", "explanation": "Ideal para ações únicas, como aceitar termos ou fechar um aviso inicial."},
],
"summary": "Você aprendeu a reagir a cliques com addEventListener, mantendo o estado em variáveis e redesenhando a interface a cada interação. Também viu vários ouvintes no mesmo elemento, a opção once e a remoção com removeEventListener usando função nomeada.",
"next_bridge": "Clique é só o começo. Na próxima aula, você reage à digitação com os eventos input e change, mostrando contadores de caracteres e prévias ao vivo enquanto o usuário escreve.",
},
{
"number": 55,
"title": "Eventos de digitação: input e change",
"objective": "Ao final, você saberá ouvir os eventos input e change em campos de texto, selects e checkboxes, lendo o valor atual com a propriedade value. Com isso, você cria contadores, prévias ao vivo e reações imediatas à digitação.",
"explanation": [
"Quando o usuário digita num campo, o navegador dispara o evento input a cada alteração: cada letra digitada, apagada ou colada gera um disparo. É o evento certo para tudo que precisa reagir na hora — contador de caracteres, busca instantânea, prévia de nome num crachá. Dentro do ouvinte, você lê campo.value para obter o texto atual, já atualizado com a última tecla. Não é preciso esperar o usuário sair do campo nem apertar botão algum.",
"O evento change tem outro ritmo: em campos de texto, ele só dispara quando o valor mudou e o campo perde o foco; já em selects, checkboxes e radios, dispara imediatamente na escolha. Essa diferença importa: use input para feedback contínuo e change para decisões 'confirmadas', como aplicar um filtro de categoria ou registrar que a pessoa aceitou os termos. Confundir os dois gera a sensação de que a página está atrasada ou reagindo cedo demais.",
"Além do value, cada tipo de campo expõe seu estado de um jeito: checkbox e radio usam checked (true ou false), o select entrega o value da opção escolhida, e campos numéricos podem ser lidos com valueAsNumber, que já devolve número em vez de texto. Lembre que value é sempre string, mesmo num input type number — somar dois values sem converter concatena textos, gerando o clássico '2' + '3' = '23'. Converter com Number() na leitura evita essa armadilha.",
"Uma prática que melhora muito a experiência é reagir sem punir: enquanto a pessoa digita, mostre orientações suaves ('faltam 3 caracteres') em vez de erros vermelhos agressivos, e reserve a validação firme para o envio. Também vale atualizar apenas o pedaço da tela que mudou — um contador, uma prévia — em vez de re-renderizar a página inteira a cada tecla, o que pode roubar o foco e travar digitações rápidas.",
],
"code": """// HTML: <input id="nome" type="text" placeholder="Seu nome">
//       <p id="previa">Olá, visitante!</p>
const campoNome = document.querySelector("#nome");
const previa = document.querySelector("#previa");

campoNome.addEventListener("input", () => {
  const nome = campoNome.value.trim();
  previa.textContent = nome ? `Olá, ${nome}!` : "Olá, visitante!";
});
""",
"code_explanation": [
"`document.querySelector(\"#nome\")` — seleciona o campo de texto que será ouvido.",
"`campoNome.addEventListener(\"input\", ...)` — registra a reação a cada alteração do valor, tecla a tecla.",
"`campoNome.value.trim()` — lê o texto atual já sem espaços nas pontas.",
"`nome ? ... : ...` — se houver nome, cumprimenta pelo nome; senão, volta à saudação genérica.",
],
"example2_title": "Aplicando num contador de recado de floricultura",
"example2_context": "Uma floricultura permite escrever um cartão de até 120 caracteres para acompanhar o buquê. A página mostra quantos caracteres restam e avisa quando o limite se aproxima.",
"code2": """// HTML: <textarea id="cartao" maxlength="120"></textarea>
//       <p id="restam">Restam 120 caracteres</p>
const cartao = document.querySelector("#cartao");
const restam = document.querySelector("#restam");
const LIMITE = 120;

cartao.addEventListener("input", () => {
  const restantes = LIMITE - cartao.value.length;
  restam.textContent = `Restam ${restantes} caracteres`;
  restam.classList.toggle("alerta", restantes <= 10);
});
""",
"example2_explanation": "A cada tecla, o comprimento do texto é recalculado e o contador atualizado; quando restam dez ou menos, a classe alerta entra para pintar o aviso. Repare no segundo argumento do toggle: ele força a classe conforme a condição, em vez de apenas alternar — perfeito para estados derivados de um cálculo.",
"hands_on": [
"Crie aula55.html com um input de nome e um parágrafo de prévia, ligando os dois com o evento input.",
"Digite e apague letras observando a prévia acompanhar em tempo real, sem sair do campo.",
"Adicione um contador de caracteres ao lado e atualize-o no mesmo ouvinte.",
"Troque temporariamente input por change e perceba que a reação só vem ao sair do campo.",
"Adicione um select de cidade com evento change mostrando a escolha num parágrafo.",
"Adicione um checkbox de novidades e mostre 'inscrito' ou 'não inscrito' lendo a propriedade checked.",
],
"exercise": "Crie dois campos numéricos de preço e quantidade e um parágrafo de total. A cada digitação em qualquer campo, recalcule o total convertendo os valores com Number() e exiba formatado em reais; se algum campo estiver vazio, mostre 'R$ 0,00'.",
"solution_code": """// HTML: <input id="preco" type="number"><input id="qtd" type="number">
//       <p id="total">R$ 0,00</p>
const preco = document.querySelector("#preco");
const qtd = document.querySelector("#qtd");
const total = document.querySelector("#total");

function recalcular() {
  const valor = Number(preco.value) * Number(qtd.value);
  total.textContent = valor.toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL",
  });
}

preco.addEventListener("input", recalcular);
qtd.addEventListener("input", recalcular);
""",
"solution_explanation": "A mesma função recalcular é registrada nos dois campos, então qualquer digitação atualiza o total. O Number() converte as strings do value — e campo vazio vira 0, o que cobre o requisito do zero formatado. Você acertou se o total acompanha a digitação sem concatenar textos.",
"challenge": "Crie um campo de busca que, a cada digitação, esconde os itens de uma lista que não contêm o texto buscado (ignore maiúsculas com toLowerCase) e mostra uma mensagem 'Nenhum item encontrado' quando todos somem.",
"common_error": "Ouvir o evento change esperando reação a cada tecla num campo de texto: nada acontece enquanto a pessoa digita, e a página parece quebrada. Para feedback imediato, o evento é input. O erro inverso também existe: usar input num select funciona, mas o change é o evento semântico da escolha confirmada. Se a reação está 'atrasada', confira primeiro qual evento você registrou.",
"quiz": [
{"question": "Qual evento dispara a cada tecla digitada num campo?", "answer": "input", "explanation": "Ele dispara em qualquer alteração do valor: digitar, apagar ou colar."},
{"question": "Quando o change dispara num campo de texto?", "answer": "Ao sair do campo com valor alterado.", "explanation": "Em selects e checkboxes, porém, o change é imediato na escolha."},
{"question": "Qual o tipo de campo.value num input type number?", "answer": "String, sempre.", "explanation": "Converta com Number() ou use valueAsNumber antes de fazer contas."},
],
"summary": "Você aprendeu a reagir à digitação com input para feedback imediato e change para escolhas confirmadas, lendo value, checked e convertendo números com segurança. Contadores, prévias e totais ao vivo são aplicações diretas desse padrão.",
"next_bridge": "Campos isolados você já domina; agora é hora do conjunto. Na próxima aula, o envio de formulários entra em cena, com preventDefault para assumir o controle sem recarregar a página.",
},
{
"number": 56,
"title": "Envio de formulário e preventDefault",
"objective": "Ao final, você saberá interceptar o envio de um formulário com o evento submit, impedir o recarregamento da página com preventDefault e ler os valores enviados com FormData. É a porta de entrada para cadastros, logins e buscas controlados pelo JavaScript.",
"explanation": [
"Por padrão, ao enviar um formulário, o navegador recarrega a página e manda os dados para o endereço do atributo action. Esse comportamento nasceu antes do JavaScript moderno e continua útil em sites simples, mas apaga todo o estado da tela — contadores zeram, listas somem. Quando a experiência é interativa, você assume o controle: ouve o evento submit no formulário e chama event.preventDefault() para cancelar o envio padrão, tratando os dados ali mesmo, sem recarregar nada.",
"Repare onde o ouvinte fica: no formulário, e não no botão. O submit dispara tanto ao clicar no botão de enviar quanto ao pressionar Enter dentro de um campo de texto, então ouvir o formulário cobre todos os caminhos de envio. Ouvir só o clique do botão deixa o Enter escapar e recarregar a página — um bug clássico e intermitente, daqueles que aparecem só quando o usuário usa o teclado.",
"Para ler os valores, você pode selecionar campo a campo, mas o FormData facilita: new FormData(formulario) coleta todos os campos que têm atributo name, e formData.get('email') devolve o valor. Campos sem name ficam de fora da coleta, detalhe que causa muita confusão. Com Object.fromEntries(formData) você transforma tudo num objeto comum, pronto para validar, exibir ou enviar a uma API nas próximas aulas.",
"Depois de tratar os dados, decida o destino da experiência: mostrar uma mensagem de sucesso, adicionar o item a uma lista, limpar os campos com formulario.reset() ou manter os valores para edição. O reset devolve os campos aos valores iniciais do HTML. E lembre que preventDefault não valida nada sozinho: ele só impede o comportamento padrão; conferir os dados continua sendo seu trabalho, tema da aula de validação.",
],
"code": """// HTML: <form id="cadastro"><input name="nome" required>
//       <input name="email" type="email" required>
//       <button>Enviar</button></form><p id="resposta"></p>
const formulario = document.querySelector("#cadastro");
const resposta = document.querySelector("#resposta");

formulario.addEventListener("submit", (event) => {
  event.preventDefault();
  const dados = new FormData(formulario);
  const nome = dados.get("nome");
  resposta.textContent = `Obrigado, ${nome}! Cadastro recebido.`;
  formulario.reset();
});
""",
"code_explanation": [
"`formulario.addEventListener(\"submit\", ...)` — ouve o envio no formulário, cobrindo botão e tecla Enter.",
"`event.preventDefault()` — cancela o recarregamento padrão; sem ele, a página reiniciaria e o estado se perderia.",
"`new FormData(formulario)` — coleta os valores de todos os campos com atributo name.",
"`dados.get(\"nome\")` — lê o valor do campo cujo name é 'nome'.",
"`formulario.reset()` — limpa os campos após o sucesso, preparando um novo cadastro.",
],
"example2_title": "Aplicando numa reserva de mesa de restaurante",
"example2_context": "Um restaurante recebe reservas pelo site e quer confirmar na hora, sem sair da página. O formulário pede nome, data e número de pessoas, e a confirmação aparece logo abaixo.",
"code2": """// HTML: <form id="reserva"><input name="nome" required>
//       <input name="data" type="date" required>
//       <select name="pessoas"><option>2</option><option>4</option></select>
//       <button>Reservar</button></form><p id="confirmacao"></p>
const reserva = document.querySelector("#reserva");
const confirmacao = document.querySelector("#confirmacao");

reserva.addEventListener("submit", (event) => {
  event.preventDefault();
  const dados = Object.fromEntries(new FormData(reserva));
  confirmacao.textContent =
    `Mesa para ${dados.pessoas} em nome de ${dados.nome}, dia ${dados.data}.`;
});
""",
"example2_explanation": "O Object.fromEntries converte o FormData num objeto comum, então os valores são acessados como dados.nome, dados.data e dados.pessoas — leitura mais confortável quando há vários campos. Como o preventDefault segurou o envio, a confirmação aparece na mesma página, sem perder o que a pessoa digitou.",
"hands_on": [
"Crie aula56.html com um formulário de nome e e-mail, botão de enviar e um parágrafo de resposta.",
"Sem JavaScript, envie o formulário e observe a página recarregar e os campos esvaziarem.",
"Adicione o ouvinte de submit com preventDefault e confirme que a página não recarrega mais.",
"Leia os valores com FormData e mostre uma mensagem de agradecimento com o nome digitado.",
"Pressione Enter dentro do campo de nome e verifique que o submit também é interceptado.",
"Remova o name de um campo, envie e veja o get devolver null; restaure o name depois.",
],
"exercise": "Crie um formulário de comentário com nome e mensagem. Ao enviar, sem recarregar, adicione o comentário como novo item no topo de uma lista (use createElement e prepend), mostre 'nome: mensagem' e limpe o formulário.",
"solution_code": """// HTML: <form id="comentario"><input name="nome" required>
//       <textarea name="mensagem" required></textarea>
//       <button>Publicar</button></form><ul id="lista"></ul>
const formulario = document.querySelector("#comentario");
const lista = document.querySelector("#lista");

formulario.addEventListener("submit", (event) => {
  event.preventDefault();
  const dados = new FormData(formulario);
  const item = document.createElement("li");
  item.textContent = `${dados.get("nome")}: ${dados.get("mensagem")}`;
  lista.prepend(item);
  formulario.reset();
});
""",
"solution_explanation": "O submit é interceptado, os valores viram um item de lista inserido no topo com prepend e o formulário é limpo para o próximo comentário. Você acertou se vários envios empilham comentários sem recarregar a página e se o textContent impede que HTML digitado vire código.",
"challenge": "Adicione um contador de comentários enviados e um botão 'Limpar comentários' que esvazia a lista e zera o contador, mantendo o formulário funcionando depois da limpeza.",
"common_error": "Colocar o ouvinte no clique do botão em vez do submit do formulário: funciona no mouse, mas o Enter num campo envia o formulário do jeito padrão e recarrega a página, apagando tudo. Outro erro é esquecer o preventDefault e concluir que 'o JavaScript não rodou' — ele rodou, mas o recarregamento apagou o resultado antes de você ver. Se a página pisca ao enviar, falta preventDefault ou o ouvinte está no lugar errado.",
"quiz": [
{"question": "O que event.preventDefault() faz no submit?", "answer": "Impede o envio padrão e o recarregamento.", "explanation": "Ele cancela o comportamento nativo, deixando o tratamento dos dados com o seu código."},
{"question": "Por que ouvir o submit no formulário, e não o clique no botão?", "answer": "Porque o Enter também envia.", "explanation": "O submit cobre botão e teclado; o clique deixa o Enter escapar."},
{"question": "Quais campos o FormData coleta?", "answer": "Os que têm atributo name.", "explanation": "Sem name, o campo é ignorado e get() devolve null para ele."},
],
"summary": "Você aprendeu a interceptar o envio com o evento submit, segurar o recarregamento com preventDefault, ler valores com FormData e limpar o formulário com reset. Esse é o esqueleto de cadastros, comentários, buscas e reservas interativas.",
"next_bridge": "O event que apareceu aqui carrega muito mais informação. Na próxima aula, você explora o objeto do evento e o event.target para saber exatamente onde o usuário clicou ou digitou.",
},
{
"number": 57,
"title": "O objeto do evento e event.target",
"objective": "Ao final, você saberá usar o objeto de evento recebido pelo ouvinte: event.target para identificar o elemento atingido, currentTarget para o dono do ouvinte e propriedades como key, clientX e preventDefault. Isso elimina a necessidade de um ouvinte separado para cada elemento parecido.",
"explanation": [
"Toda vez que um evento acontece, o navegador monta um objeto com os detalhes e o entrega como argumento à sua função. Você pode chamá-lo de event, evento ou e — o nome é seu, a posição é que importa: primeiro parâmetro. Dentro dele mora, entre outras coisas, o target: o elemento exato onde o evento nasceu. Se o ouvinte está numa lista e o clique foi num item dela, o target é o item, mesmo que quem ouviu tenha sido a lista.",
"Não confunda target com currentTarget. O currentTarget é o elemento que possui o ouvinte registrado — a lista, no exemplo — e muda conforme o evento sobe pela árvore; o target permanece o elemento de origem durante todo o caminho. Essa distinção é a chave da próxima aula, sobre delegação, e também ajuda a depurar: quando algo reage no elemento 'errado', quase sempre é target e currentTarget trocados na sua cabeça.",
"O objeto de evento muda conforme o tipo: cliques trazem clientX e clientY com as coordenadas na janela e booleanos como shiftKey e ctrlKey; eventos de teclado trazem key com a tecla pressionada; o submit traz o formulário como target. Métodos como preventDefault() e stopPropagation() também vivem nele. Conhecer esse 'relatório' do evento permite reações ricas, como atalhos com Ctrl ou menus que sabem onde o clique aconteceu.",
"Um cuidado prático: o target pode ser um filho interno que você não esperava — um ícone ou um span dentro do botão clicado. Para chegar ao elemento que interessa, use closest(seletor), que sobe a árvore a partir do target até encontrar quem casa com o seletor: event.target.closest('button'). Combinado com dataset, isso permite identificar qual registro foi clicado sem guardar referências individuais.",
],
"code": """// HTML: <div id="painel"><button data-acao="salvar">Salvar</button>
//       <button data-acao="excluir">Excluir</button></div>
const painel = document.querySelector("#painel");

painel.addEventListener("click", (event) => {
  const botao = event.target.closest("button");
  if (!botao) return;
  console.log("Ação:", botao.dataset.acao);
  console.log("Ouvinte em:", event.currentTarget.id);
  console.log("Posição:", event.clientX, event.clientY);
});
""",
"code_explanation": [
"`painel.addEventListener(\"click\", (event) => ...)` — um único ouvinte no painel recebe os cliques dos botões.",
"`event.target.closest(\"button\")` — sobe a partir do elemento clicado até achar o botão correspondente.",
"`if (!botao) return;` — se o clique foi fora de qualquer botão, a função para aqui.",
"`botao.dataset.acao` — lê o data-acao que identifica qual botão foi acionado.",
"`event.currentTarget.id` — mostra o dono do ouvinte (painel), diferente do target clicado.",
],
"example2_title": "Aplicando numa galeria de fotos de pousada",
"example2_context": "Uma pousada exibe miniaturas dos quartos; ao clicar numa foto, ela aparece ampliada com a legenda. Um único ouvinte na galeria descobre qual imagem foi clicada.",
"code2": """// HTML: <div id="galeria"><img src="quarto1.jpg" alt="Quarto duplo">
//       <img src="quarto2.jpg" alt="Suíte com varanda"></div>
//       <figure><img id="grande"><figcaption id="legenda"></figcaption></figure>
const galeria = document.querySelector("#galeria");
const grande = document.querySelector("#grande");
const legenda = document.querySelector("#legenda");

galeria.addEventListener("click", (event) => {
  if (event.target.tagName !== "IMG") return;
  grande.src = event.target.src;
  grande.alt = event.target.alt;
  legenda.textContent = event.target.alt;
});
""",
"example2_explanation": "O target diz exatamente qual miniatura foi clicada, e suas propriedades src e alt alimentam a foto grande e a legenda. A checagem de tagName ignora cliques nos espaços entre as imagens. Adicionar novas fotos à galeria não exige novos ouvintes — o padrão escala sozinho.",
"hands_on": [
"Crie aula57.html com um painel contendo três botões com data-acao diferentes e um script.",
"Registre um ouvinte no painel e mostre no console event.target e event.currentTarget a cada clique.",
"Clique nos espaços entre os botões e observe o que o target aponta nesses casos.",
"Use closest('button') com a guarda if (!botao) return e confirme que cliques fora são ignorados.",
"Mostre event.clientX e clientY num parágrafo, atualizando a cada clique no painel.",
"Segure Shift ao clicar e exiba event.shiftKey para ver o modificador detectado.",
],
"exercise": "Crie uma lista de cinco tarefas, cada item com data-id. Com um único ouvinte na lista, ao clicar num item marque-o com a classe .feita (toggle) e mostre num parágrafo o id da última tarefa clicada, lido do dataset.",
"solution_code": """// HTML: <ul id="tarefas"><li data-id="1">Lavar louça</li>
//       <li data-id="2">Regar plantas</li><li data-id="3">Estudar</li>
//       <li data-id="4">Treinar</li><li data-id="5">Ler</li></ul>
//       <p id="ultima"></p>
const tarefas = document.querySelector("#tarefas");
const ultima = document.querySelector("#ultima");

tarefas.addEventListener("click", (event) => {
  const item = event.target.closest("li");
  if (!item) return;
  item.classList.toggle("feita");
  ultima.textContent = `Última tarefa clicada: ${item.dataset.id}`;
});
""",
"solution_explanation": "Um só ouvinte resolve os cinco itens: closest encontra o li clicado, toggle alterna o estado visual e o dataset.id identifica a tarefa. Você acertou se clicar alterna cada item independentemente e o parágrafo sempre mostra o id correto.",
"challenge": "Adicione um botão 'remover' dentro de cada item; no mesmo ouvinte, detecte se o clique foi no botão (closest('button')) e, nesse caso, remova o item em vez de alternar a classe.",
"common_error": "Esperar que event.target seja sempre o elemento do ouvinte. Se há um span ou ícone dentro do botão, o target será esse filho, e comparações como event.target.id === 'salvar' falham de forma intermitente, dependendo de onde o clique pegou. A correção é subir com closest até o elemento de interesse e só então ler id, dataset ou classes dele.",
"quiz": [
{"question": "O que event.target representa?", "answer": "O elemento onde o evento nasceu.", "explanation": "Ele não muda durante a propagação; quem muda é o currentTarget."},
{"question": "E event.currentTarget?", "answer": "O elemento dono do ouvinte atual.", "explanation": "É onde o addEventListener foi registrado para aquela chamada."},
{"question": "Para que serve event.target.closest('button')?", "answer": "Achar o botão ancestral do clique.", "explanation": "Resolve cliques em filhos internos, como ícones e spans dentro do botão."},
],
"summary": "Você aprendeu a ler o objeto de evento: target para a origem, currentTarget para o dono do ouvinte, coordenadas e modificadores para cliques, e closest para chegar ao elemento certo a partir de filhos internos. É a base para ouvir muitos elementos com um ouvinte só.",
"next_bridge": "Esse truque tem nome e técnica própria: delegação de eventos. Na próxima aula, você usa a propagação dos eventos a seu favor em listas dinâmicas, onde itens nascem e morrem o tempo todo.",
},
{
"number": 58,
"title": "Delegação de eventos",
"objective": "Ao final, você saberá usar delegação de eventos: um único ouvinte num contêiner que reage aos filhos, inclusive os criados depois. Você também entenderá a propagação (bubbling) e quando interrompê-la com stopPropagation.",
"explanation": [
"Quando você clica num botão dentro de uma div dentro do body, o evento não acontece só no botão: ele nasce no alvo e sobe, borbulhando, por cada ancestral até o documento. Esse fenômeno se chama propagação ou bubbling. Ouvintes registrados nos ancestrais também são chamados, na ordem de dentro para fora. Longe de ser um problema, essa subida é uma ferramenta poderosa — é ela que permite ouvir um contêiner e reagir a tudo que acontece dentro dele.",
"Delegação é exatamente isso: em vez de registrar um ouvinte em cada item de uma lista, você registra um só no pai e usa event.target.closest para descobrir qual filho foi atingido. As vantagens são grandes: menos ouvintes ocupando memória, código mais simples e, principalmente, itens criados depois já nascem funcionando, sem precisar registrar nada neles. Numa lista de tarefas em que itens são adicionados e removidos o tempo todo, delegação não é otimização — é o que mantém o código são.",
"O padrão de uma delegação bem feita tem três passos: ouvir o contêiner, localizar o filho de interesse com closest e ignorar cliques que não casam com nada (a guarda if (!item) return). Se dentro do item há ações diferentes — concluir, editar, excluir —, um atributo data-acao no elemento clicado diz qual operação executar, e um switch ou ifs encadeados despacham para a lógica certa. O data-id, por sua vez, identifica o registro afetado.",
"Às vezes você quer impedir a subida: stopPropagation() faz o evento parar no elemento atual, sem avisar os ancestrais. Um caso típico é o botão de excluir dentro de um card clicável: sem parar a propagação, excluir também dispararia a abertura do card. Use com parcimônia, porém: interromper eventos pode quebrar ouvintes globais legítimos, como fechar menus ao clicar fora. Prefira decidir pela origem com closest e data-acao antes de sair cortando a propagação.",
],
"code": """// HTML: <ul id="tarefas"></ul><button id="adicionar">Nova tarefa</button>
const lista = document.querySelector("#tarefas");
let contador = 0;

document.querySelector("#adicionar").addEventListener("click", () => {
  contador++;
  const item = document.createElement("li");
  item.dataset.id = contador;
  item.innerHTML = `Tarefa ${contador} <button data-acao="excluir">x</button>`;
  lista.append(item);
});

lista.addEventListener("click", (event) => {
  const botao = event.target.closest("[data-acao='excluir']");
  if (!botao) return;
  botao.closest("li").remove();
});
""",
"code_explanation": [
"`lista.addEventListener(\"click\", ...)` — um único ouvinte no pai cobre todos os itens, presentes e futuros.",
"`event.target.closest(\"[data-acao='excluir']\")` — verifica se o clique nasceu num botão de excluir.",
"`if (!botao) return;` — cliques no texto do item são ignorados silenciosamente.",
"`botao.closest(\"li\").remove()` — sobe do botão ao item e o remove da lista.",
"O item criado no botão 'Nova tarefa' já funciona sem registro próprio: essa é a delegação em ação.",
],
"example2_title": "Aplicando num cardápio com botões de adicionar",
"example2_context": "Num cardápio digital, cada prato tem um botão 'Adicionar' e o carrinho conta os itens. Pratos novos podem entrar no cardápio a qualquer momento, sem reconfigurar ouvintes.",
"code2": """// HTML: <section id="cardapio">
//   <article><h3>Feijoada</h3><button data-prato="Feijoada">Adicionar</button></article>
//   <article><h3>Moqueca</h3><button data-prato="Moqueca">Adicionar</button></article>
// </section><p id="carrinho">Carrinho: 0 itens</p>
const cardapio = document.querySelector("#cardapio");
const carrinho = document.querySelector("#carrinho");
const itens = [];

cardapio.addEventListener("click", (event) => {
  const botao = event.target.closest("[data-prato]");
  if (!botao) return;
  itens.push(botao.dataset.prato);
  carrinho.textContent = `Carrinho: ${itens.length} itens (${itens.join(", ")})`;
});
""",
"example2_explanation": "O ouvinte único no cardápio identifica o prato pelo data-prato do botão clicado e alimenta o array do carrinho. Se a cozinha adicionar dez pratos novos ao HTML ou via JavaScript, todos funcionam de imediato — nenhum ouvinte novo é necessário.",
"hands_on": [
"Crie aula58.html com uma lista de itens, cada um com botão de excluir, e um ouvinte só na lista.",
"Clique em excluir e confirme que apenas o item certo some; clique no texto e veja nada acontecer.",
"Adicione um botão que cria itens novos e teste excluir um item recém-criado sem registrar ouvinte nele.",
"Registre também um ouvinte no body mostrando o target, e observe o clique borbulhar até lá.",
"Chame stopPropagation no ouvinte da lista e perceba que o body para de receber os cliques internos.",
"Retire o stopPropagation e, em vez disso, diferencie as ações com data-acao concluir e excluir.",
],
"exercise": "Monte uma tabela de produtos gerada por JavaScript, cada linha com botões '+' e '−' e uma quantidade. Com um único ouvinte no corpo da tabela, ajuste a quantidade da linha clicada, sem deixar ficar negativa, usando data-acao para distinguir os botões.",
"solution_code": """// HTML: <table><tbody id="produtos"></tbody></table>
const corpo = document.querySelector("#produtos");
const nomes = ["Arroz 5kg", "Feijão 1kg", "Azeite"];

nomes.forEach((nome) => {
  const linha = document.createElement("tr");
  linha.innerHTML = `<td>${nome}</td>
    <td><button data-acao="menos">-</button>
    <span class="qtd">0</span>
    <button data-acao="mais">+</button></td>`;
  corpo.append(linha);
});

corpo.addEventListener("click", (event) => {
  const botao = event.target.closest("[data-acao]");
  if (!botao) return;
  const qtd = botao.closest("tr").querySelector(".qtd");
  let valor = Number(qtd.textContent);
  valor += botao.dataset.acao === "mais" ? 1 : -1;
  qtd.textContent = Math.max(0, valor);
});
""",
"solution_explanation": "A delegação no tbody identifica o botão pela data-acao, localiza a quantidade da mesma linha com closest('tr') e ajusta o valor com piso zero via Math.max. Você acertou se cada linha tem sua quantidade independente e linhas novas funcionariam sem código extra.",
"challenge": "Adicione uma coluna de subtotal por linha e um total geral recalculado a cada clique, guardando o preço em data-preco na linha e lendo-o na delegação.",
"common_error": "Registrar ouvintes item a item numa lista dinâmica e descobrir que itens novos não respondem — ou, pior, registrar de novo em todos a cada renderização e ver a ação disparar várias vezes. A delegação resolve os dois problemas de uma vez. Outro tropeço é esquecer a guarda do closest: clicar no contêiner fora de qualquer item devolve null, e chamar métodos nesse null lança erro que quebra o ouvinte.",
"quiz": [
{"question": "O que é o bubbling de um evento?", "answer": "A subida do evento pelos ancestrais.", "explanation": "O evento nasce no alvo e borbulha até o documento, acionando ouvintes no caminho."},
{"question": "Qual a maior vantagem prática da delegação?", "answer": "Itens futuros já funcionam.", "explanation": "Um ouvinte no pai cobre filhos criados depois, sem registros adicionais."},
{"question": "Quando stopPropagation é realmente necessário?", "answer": "Quando o ancestral não deve reagir.", "explanation": "Exemplo: excluir dentro de um card clicável não deve abrir o card."},
],
"summary": "Você aprendeu que eventos borbulham dos filhos para os ancestrais e transformou isso em técnica: um ouvinte no contêiner, closest para achar o filho, data-acao e data-id para decidir o que fazer. Listas dinâmicas ficam simples e robustas com delegação.",
"next_bridge": "Mouse dominado; falta o teclado. Na próxima aula, eventos de teclado permitem atalhos, navegação com setas e envio com Enter, sempre respeitando quem navega sem mouse.",
},
{
"number": 59,
"title": "Eventos de teclado",
"objective": "Ao final, você saberá ouvir keydown e keyup, identificar teclas com event.key e event.code, detectar modificadores como Ctrl e Shift e criar atalhos sem atrapalhar a digitação normal. Também aprenderá quando não interceptar o teclado, por acessibilidade.",
"explanation": [
"O teclado gera dois eventos principais: keydown, quando a tecla desce (e se repete se ficar pressionada), e keyup, quando ela sobe. Para atalhos e comandos, o keydown é o momento certo, porque reage na hora e permite cancelar o comportamento padrão com preventDefault. O antigo keypress está obsoleto e deve ser evitado em código novo. Dentro do ouvinte, event.key traz o significado da tecla já interpretado — 'Enter', 'Escape', 'a', 'A' com Shift — enquanto event.code traz a posição física no teclado, como 'KeyA', útil para jogos em que a posição importa mais que a letra.",
"Modificadores vêm como booleanos no evento: ctrlKey, shiftKey, altKey e metaKey (a tecla Command no Mac, Windows no PC). Um atalho típico combina modificador e tecla: if (event.ctrlKey && event.key === 's') para salvar. Atenção redobrada aqui: muitos atalhos já pertencem ao navegador ou ao sistema, e sequestrá-los sem necessidade frustra o usuário. Intercepte apenas combinações que fazem sentido no seu aplicativo e sempre cancele o padrão quando assumir o comando, para não disparar as duas ações.",
"Onde ouvir também importa. Um ouvinte no document captura teclas da página inteira — bom para atalhos globais e para fechar modais com Escape. Já um ouvinte num campo específico reage só à digitação ali, como confirmar com Enter num campo de busca ou navegar sugestões com as setas. Antes de tratar uma tecla globalmente, verifique se o foco está num campo de texto: ninguém quer que apertar a letra 'e' num formulário dispare um atalho de edição. Checar event.target.tagName ou isContentEditable evita esse desastre.",
"Teclado é também acessibilidade: quem navega sem mouse depende de Tab, Enter, Espaço e setas funcionando como esperado. Nunca bloqueie o Tab nem remova o contorno de foco sem oferecer alternativa visível. Ao criar componentes personalizados — menus, abas, listas selecionáveis — implemente as teclas que os usuários esperam: setas para mover, Enter ou Espaço para ativar, Escape para fechar e devolver o foco a quem abriu. Eventos de teclado bem usados tornam o site mais rápido para todos, não só para quem gosta de atalhos.",
],
"code": """// HTML: <input id="busca" placeholder="Buscar e apertar Enter">
//       <p id="resultado"></p>
const busca = document.querySelector("#busca");
const resultado = document.querySelector("#resultado");

busca.addEventListener("keydown", (event) => {
  if (event.key === "Enter") {
    resultado.textContent = `Buscando por: ${busca.value}`;
  }
  if (event.key === "Escape") {
    busca.value = "";
    resultado.textContent = "";
  }
});

document.addEventListener("keydown", (event) => {
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
    event.preventDefault();
    busca.focus();
  }
});
""",
"code_explanation": [
"`busca.addEventListener(\"keydown\", ...)` — ouve as teclas apenas enquanto o campo de busca está focado.",
"`event.key === \"Enter\"` — identifica a tecla pelo significado; 'Escape' limpa o campo e o resultado.",
"`document.addEventListener(\"keydown\", ...)` — ouvinte global para o atalho de focar a busca.",
"`(event.ctrlKey || event.metaKey)` — aceita Ctrl no Windows/Linux e Command no Mac.",
"`event.preventDefault()` — impede o comportamento padrão do navegador para essa combinação.",
],
"example2_title": "Aplicando num visualizador de fotos com setas",
"example2_context": "Num álbum de viagem, as setas esquerda e direita trocam a foto exibida, e o Escape volta à primeira imagem. O ouvinte fica no documento para funcionar sem clicar antes.",
"code2": """// HTML: <img id="foto"><p id="legenda"></p>
const fotos = [
  { src: "praia.jpg", legenda: "Praia do Rosa" },
  { src: "serra.jpg", legenda: "Serra do Cipó" },
  { src: "cidade.jpg", legenda: "Centro histórico" },
];
let atual = 0;
const foto = document.querySelector("#foto");
const legenda = document.querySelector("#legenda");

function mostrar() {
  foto.src = fotos[atual].src;
  foto.alt = fotos[atual].legenda;
  legenda.textContent = `${atual + 1}/${fotos.length} — ${fotos[atual].legenda}`;
}

document.addEventListener("keydown", (event) => {
  if (event.key === "ArrowRight") atual = (atual + 1) % fotos.length;
  if (event.key === "ArrowLeft") atual = (atual - 1 + fotos.length) % fotos.length;
  if (event.key === "Escape") atual = 0;
  mostrar();
});
mostrar();
""",
"example2_explanation": "As setas movem o índice com aritmética modular: o % faz a galeria dar a volta ao chegar no fim, e somar o tamanho antes do módulo evita índice negativo ao voltar da primeira foto. A função mostrar concentra a atualização da tela, chamada após qualquer tecla tratada.",
"hands_on": [
"Crie aula59.html com um campo de busca e um parágrafo, tratando Enter e Escape no keydown.",
"Mostre event.key e event.code no console a cada tecla e compare letras, números e setas.",
"Pressione uma tecla com e sem Shift e observe o event.key mudar de 'a' para 'A'.",
"Adicione o atalho Ctrl+K (ou Cmd+K) para focar o campo de busca de qualquer lugar da página.",
"Abra um modal simples com um botão e feche-o com Escape, devolvendo o foco ao botão.",
"Teste navegar só com Tab e Enter, confirmando que nada do seu código bloqueia o teclado.",
],
"exercise": "Crie um contador controlado pelo teclado: seta para cima soma 1, seta para baixo subtrai 1 (sem ficar negativo) e a tecla 'r' zera. Mostre o valor num parágrafo e ignore as teclas se o foco estiver num campo de texto da página.",
"solution_code": """// HTML: <p id="contador">0</p><input placeholder="Campo de teste">
const contadorEl = document.querySelector("#contador");
let valor = 0;

document.addEventListener("keydown", (event) => {
  const alvo = event.target;
  if (alvo.tagName === "INPUT" || alvo.tagName === "TEXTAREA") return;

  if (event.key === "ArrowUp") valor++;
  if (event.key === "ArrowDown") valor = Math.max(0, valor - 1);
  if (event.key.toLowerCase() === "r") valor = 0;
  contadorEl.textContent = valor;
});
""",
"solution_explanation": "A guarda inicial ignora teclas digitadas em campos, para o atalho não brigar com a digitação. As setas ajustam o valor com piso zero e o 'r' zera, aceitando maiúscula via toLowerCase. Você acertou se o contador responde fora do campo e fica quieto dentro dele.",
"challenge": "Transforme uma lista de itens em navegável: as setas movem uma classe .selecionado entre os itens (com volta nas pontas) e o Enter alterna a classe .feito no item selecionado.",
"common_error": "Usar event.keyCode, propriedade obsoleta com números mágicos como 13 para Enter, em vez de event.key com nomes legíveis. Outro erro é registrar atalhos globais sem checar se o usuário está digitando num campo, fazendo letras comuns dispararem comandos no meio de um formulário. E há ainda o preventDefault esquecido em combinações que o navegador também usa, gerando ação dupla.",
"quiz": [
{"question": "Qual a diferença entre event.key e event.code?", "answer": "key é o significado; code, a posição física.", "explanation": "Com Shift, key muda de 'a' para 'A'; code continua 'KeyA'."},
{"question": "Por que checar o alvo antes de um atalho global?", "answer": "Para não disparar ao digitar em campos.", "explanation": "Letras comuns em formulários não devem virar comandos do aplicativo."},
{"question": "Qual evento usar para atalhos: keydown ou keyup?", "answer": "keydown", "explanation": "Ele reage na hora e permite preventDefault antes do comportamento padrão."},
],
"summary": "Você aprendeu a ouvir keydown, identificar teclas com event.key, combinar modificadores para atalhos e proteger a digitação em campos. Também viu o lado da acessibilidade: setas, Enter e Escape devem se comportar como o usuário espera.",
"next_bridge": "Com cliques, digitação e teclado dominados, falta garantir que os dados prestam. Na próxima aula, validação de formulários com JavaScript: mensagens claras, regras por campo e envio só quando tudo estiver certo.",
},
{
"number": 60,
"title": "Validação de formulários com JavaScript",
"objective": "Ao final, você saberá validar campos com regras próprias, mostrar mensagens de erro junto a cada campo, marcar visualmente o que está errado e liberar o envio apenas quando tudo estiver válido. Você combinará a validação nativa do HTML com verificações em JavaScript.",
"explanation": [
"O HTML já valida bastante sozinho: required, type email, minlength e pattern bloqueiam envios inválidos com mensagens do navegador. O JavaScript entra quando as regras são do negócio — confirmar que duas senhas coincidem, que a data de volta é depois da ida, que o CPF tem dígitos verificadores válidos — ou quando você quer mensagens no seu tom, no seu idioma e no lugar certo da tela. A melhor estratégia é somar as duas camadas, e não desligar a nativa sem motivo.",
"Uma validação bem desenhada valida em dois momentos: no envio, conferindo tudo e focando o primeiro campo com problema; e durante a correção, limpando o erro assim que a pessoa conserta o campo, para ela sentir progresso. Validar agressivamente a cada tecla, com erros vermelhos enquanto a pessoa ainda digita o e-mail, só gera ansiedade. A regra de ouro: seja paciente ao apontar, generoso ao perdoar — erro some na hora em que o campo fica válido.",
"Para mostrar o erro, cada campo ganha uma mensagem própria, num elemento ligado a ele, e uma classe visual de inválido; o atributo aria-invalid e o aria-describedby conectam a mensagem ao campo para leitores de tela. Mensagens boas dizem o que fazer, não só o que falhou: 'Digite um e-mail como nome@exemplo.com' ajuda mais que 'E-mail inválido'. E nunca dependa só da cor vermelha para comunicar o erro — texto e ícone acompanham, pensando em quem não distingue cores.",
"Por fim, lembre que validação no navegador é experiência do usuário, não segurança: qualquer pessoa pode contorná-la e enviar dados crus ao servidor, que deve validar tudo de novo. No cliente, seu trabalho é guiar e evitar frustração; no servidor, é proteger. Também sanitize espaços com trim antes de conferir, trate maiúsculas onde fizer sentido e normalize valores — como remover pontos e traço de um documento — antes de comparar ou enviar.",
],
"code": """// HTML: <form id="cadastro" novalidate>
//   <label>E-mail <input name="email" type="email"></label>
//   <p class="erro" id="erro-email"></p>
//   <label>Senha <input name="senha" type="password"></label>
//   <p class="erro" id="erro-senha"></p>
//   <button>Criar conta</button></form>
const formulario = document.querySelector("#cadastro");

function mostrarErro(campo, mensagem) {
  document.querySelector(`#erro-${campo}`).textContent = mensagem;
  formulario.elements[campo].classList.toggle("invalido", Boolean(mensagem));
  formulario.elements[campo].setAttribute("aria-invalid", Boolean(mensagem));
}

formulario.addEventListener("submit", (event) => {
  event.preventDefault();
  const email = formulario.elements.email.value.trim();
  const senha = formulario.elements.senha.value;
  let valido = true;

  if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) {
    mostrarErro("email", "Digite um e-mail como nome@exemplo.com.");
    valido = false;
  } else mostrarErro("email", "");

  if (senha.length < 8) {
    mostrarErro("senha", "A senha precisa de pelo menos 8 caracteres.");
    valido = false;
  } else mostrarErro("senha", "");

  if (valido) alert("Conta criada com sucesso!");
});
""",
"code_explanation": [
"`<form novalidate>` — desliga as bolhas nativas para assumirmos as mensagens, mantendo os tipos semânticos.",
"`mostrarErro(campo, mensagem)` — centraliza texto, classe visual e aria-invalid de cada campo.",
"`/^[^\\s@]+@.../.test(email)` — expressão regular simples que confere o formato básico do e-mail.",
"`let valido = true` — bandeira que qualquer erro derruba; o sucesso só acontece se ela sobreviver.",
"`formulario.elements.email` — acessa o campo pelo name dentro da coleção de elementos do formulário.",
],
"example2_title": "Aplicando numa inscrição de corrida de rua",
"example2_context": "A inscrição de uma corrida pede nome completo e idade mínima de 16 anos para a prova de 10 km. Erros aparecem sob cada campo e somem conforme a pessoa corrige.",
"code2": """// HTML: <form id="inscricao" novalidate>
//   <input name="nome" placeholder="Nome completo">
//   <p class="erro" id="erro-nome"></p>
//   <input name="idade" type="number" placeholder="Idade">
//   <p class="erro" id="erro-idade"></p>
//   <button>Inscrever</button></form>
const form = document.querySelector("#inscricao");

function validar() {
  const nome = form.elements.nome.value.trim();
  const idade = Number(form.elements.idade.value);
  const erros = {
    nome: nome.split(" ").filter(Boolean).length < 2
      ? "Informe nome e sobrenome." : "",
    idade: !idade || idade < 16
      ? "A prova de 10 km exige 16 anos ou mais." : "",
  };
  for (const campo in erros) {
    document.querySelector(`#erro-${campo}`).textContent = erros[campo];
  }
  return !erros.nome && !erros.idade;
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  if (validar()) alert("Inscrição confirmada. Boa corrida!");
});
form.addEventListener("input", validar);
""",
"example2_explanation": "A função validar concentra as regras e devolve se está tudo certo; ela roda no envio e também a cada digitação, o que faz os erros sumirem assim que são corrigidos. O nome é conferido contando palavras, e a idade é convertida para número antes da comparação — value sozinho é texto.",
"hands_on": [
"Crie aula60.html com o formulário de cadastro da aula, incluindo os parágrafos de erro vazios.",
"Envie vazio e veja as duas mensagens aparecerem; corrija um campo e reenvie observando o outro erro persistir.",
"Adicione um ouvinte de input que limpa o erro do campo assim que ele fica válido.",
"Estilize a classe .invalido com borda vermelha e confira o aria-invalid no inspetor.",
"Teste e-mails limítrofes: sem arroba, sem domínio, com espaços nas pontas (o trim deve salvar).",
"Ao enviar válido, foque o primeiro campo com erro quando houver, usando focus() no submit.",
],
"exercise": "Valide um formulário de contato com nome (mínimo 3 letras), e-mail em formato válido e mensagem com pelo menos 10 caracteres. Mostre o erro sob cada campo, impeça o envio se algo falhar e, no sucesso, exiba 'Mensagem enviada!' e limpe o formulário.",
"solution_code": """// HTML: <form id="contato" novalidate>
//   <input name="nome"><p class="erro" id="erro-nome"></p>
//   <input name="email" type="email"><p class="erro" id="erro-email"></p>
//   <textarea name="mensagem"></textarea><p class="erro" id="erro-mensagem"></p>
//   <button>Enviar</button><p id="sucesso"></p></form>
const form = document.querySelector("#contato");
const sucesso = document.querySelector("#sucesso");

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const nome = form.elements.nome.value.trim();
  const email = form.elements.email.value.trim();
  const mensagem = form.elements.mensagem.value.trim();
  const erros = {
    nome: nome.length < 3 ? "O nome precisa de ao menos 3 letras." : "",
    email: /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)
      ? "" : "Digite um e-mail válido, como nome@exemplo.com.",
    mensagem: mensagem.length < 10
      ? "A mensagem precisa de pelo menos 10 caracteres." : "",
  };
  let primeiroErro = null;
  for (const campo in erros) {
    document.querySelector(`#erro-${campo}`).textContent = erros[campo];
    if (erros[campo] && !primeiroErro) primeiroErro = campo;
  }
  if (primeiroErro) {
    sucesso.textContent = "";
    form.elements[primeiroErro].focus();
    return;
  }
  sucesso.textContent = "Mensagem enviada!";
  form.reset();
});
""",
"solution_explanation": "As três regras são avaliadas de uma vez, cada erro vai para seu parágrafo e o foco salta para o primeiro campo problemático, guiando a correção. Você acertou se o envio só 'passa' com tudo válido, as mensagens são específicas e o formulário limpa após o sucesso.",
"challenge": "Adicione o campo 'confirmar e-mail' e valide que ele é idêntico ao e-mail, mostrando o erro no campo de confirmação; revalide quando qualquer um dos dois mudar.",
"common_error": "Validar só no clique do botão e deixar o Enter enviar sem conferência — ouça o submit, como na aula 56. Outro erro é confiar apenas na validação do navegador para segurança: ela é contornável e o servidor precisa repetir as checagens. E há o clássico comparar value de número como texto: '9' < '16' é falso em comparação de strings, então converta com Number antes de comparar idades e quantidades.",
"quiz": [
{"question": "Validação no navegador garante segurança dos dados?", "answer": "Não; é experiência do usuário.", "explanation": "Ela pode ser contornada; o servidor deve validar tudo novamente."},
{"question": "Quando limpar a mensagem de erro de um campo?", "answer": "Assim que ele ficar válido.", "explanation": "Perdoar rápido mostra progresso; apontar cedo demais gera ansiedade."},
{"question": "Por que converter idade com Number antes de comparar?", "answer": "Porque value é string.", "explanation": "Comparar textos segue ordem alfabética: '9' pareceria maior que '16'."},
],
"summary": "Você aprendeu a combinar validação nativa e regras próprias, mostrar erros específicos junto a cada campo com apoio de ARIA, focar o primeiro problema e liberar o envio só com tudo válido. Também entendeu que validar no cliente guia o usuário, mas não substitui o servidor.",
"next_bridge": "Nem tudo acontece na hora do clique: avisos somem sozinhos, relógios andam, slides giram. Na próxima aula, temporizadores com setTimeout e setInterval colocam o tempo a seu favor.",
},
{
"number": 61,
"title": "Temporizadores: setTimeout e setInterval",
"objective": "Ao final, você saberá agendar ações com setTimeout, repetir tarefas com setInterval e cancelar ambos com clearTimeout e clearInterval. Você criará relógios, contagens regressivas e avisos que somem sozinhos, sem travar a página.",
"explanation": [
"setTimeout(funcao, milissegundos) agenda uma execução única para daqui a pouco: mostrar um aviso após dois segundos, fechar um modal depois da animação, esperar o usuário parar de digitar. O ponto essencial é que ele não pausa o código: as linhas seguintes rodam imediatamente, e a função agendada entra numa fila para ser chamada quando o tempo passar e a pilha estiver livre. Por isso, mesmo setTimeout com zero milissegundo só executa depois do código atual terminar — comportamento que a aula de assincronia vai destrinchar.",
"setInterval(funcao, milissegundos) repete a chamada continuamente, como um metrônomo: atualizar um relógio a cada segundo, girar um carrossel, verificar novidades. Ambos devolvem um identificador numérico que você guarda para cancelar depois: clearTimeout(id) impede a execução futura e clearInterval(id) para a repetição. Esquecer de cancelar intervalos é fonte clássica de vazamento: o relógio continua rodando mesmo depois que o componente saiu da tela, consumindo processamento à toa.",
"Os tempos são mínimos aproximados, não garantias de precisão. Se a aba estiver em segundo plano, o navegador reduz a frequência dos temporizadores para economizar bateria, e um intervalo de um segundo pode virar um minuto. Para contagens regressivas sérias, não confie em somar de um em um: guarde o instante final e calcule quanto falta a cada disparo, usando Date.now(). Assim, mesmo com atrasos, o número exibido continua correto.",
"Outro cuidado é não empilhar intervalos: se um botão 'iniciar' pode ser clicado várias vezes, cada clique criaria um novo intervalo e a contagem aceleraria como um foguete. Guarde o identificador e, antes de criar outro, cancele o anterior ou ignore cliques enquanto estiver rodando. Esse padrão de 'um temporizador por vez' aparece em cronômetros, slideshows e verificações periódicas de todo tipo.",
],
"code": """// HTML: <p id="relogio"></p><button id="parar">Parar relógio</button>
const relogio = document.querySelector("#relogio");

function atualizarRelogio() {
  relogio.textContent = new Date().toLocaleTimeString("pt-BR");
}
atualizarRelogio();
const idIntervalo = setInterval(atualizarRelogio, 1000);

document.querySelector("#parar").addEventListener("click", () => {
  clearInterval(idIntervalo);
  relogio.textContent += " (parado)";
});

setTimeout(() => {
  console.log("Dois segundos se passaram desde o carregamento.");
}, 2000);
""",
"code_explanation": [
"`atualizarRelogio()` — chamada imediata para a tela não ficar vazia durante o primeiro segundo.",
"`setInterval(atualizarRelogio, 1000)` — repete a atualização a cada segundo e devolve o identificador.",
"`const idIntervalo = ...` — guardar o id é o que permite cancelar depois.",
"`clearInterval(idIntervalo)` — para a repetição quando o botão é clicado.",
"`setTimeout(..., 2000)` — agenda uma ação única para dois segundos depois, sem travar o restante.",
],
"example2_title": "Aplicando numa contagem regressiva de promoção",
"example2_context": "Uma loja anuncia 'oferta termina em 10 minutos' e quer um contador honesto, que não atrase mesmo se a aba ficar em segundo plano por um instante.",
"code2": """// HTML: <p id="oferta"></p>
const oferta = document.querySelector("#oferta");
const fim = Date.now() + 10 * 60 * 1000;

function atualizarOferta() {
  const falta = Math.max(0, fim - Date.now());
  const minutos = Math.floor(falta / 60000);
  const segundos = Math.floor((falta % 60000) / 1000);
  oferta.textContent =
    `A oferta termina em ${minutos}:${String(segundos).padStart(2, "0")}`;
  if (falta === 0) {
    clearInterval(idOferta);
    oferta.textContent = "Oferta encerrada.";
  }
}
const idOferta = setInterval(atualizarOferta, 250);
atualizarOferta();
""",
"example2_explanation": "Em vez de subtrair um a cada disparo, o código guarda o instante final e calcula o restante com Date.now() — atrasos do navegador não acumulam erro. O intervalo de 250 milissegundos deixa a virada do segundo suave, e o clearInterval encerra tudo ao zerar, sem gastar processamento depois do fim.",
"hands_on": [
"Crie aula61.html com um relógio atualizado por setInterval e um botão para pará-lo.",
"Agende um setTimeout de três segundos que muda a cor de fundo e observe o restante da página responder antes.",
"Teste setTimeout com zero milissegundo e um console.log depois dele; veja qual mensagem sai primeiro.",
"Crie um cronômetro com iniciar, pausar e zerar, guardando o identificador do intervalo.",
"Clique em iniciar várias vezes sem proteção e veja a contagem acelerar; depois corrija cancelando o intervalo anterior.",
"Deixe a aba em segundo plano por um minuto e compare um contador por subtração com um baseado em Date.now().",
],
"exercise": "Crie um aviso 'Salvo com sucesso' que aparece ao clicar num botão Salvar e some sozinho após três segundos. Se o usuário clicar de novo antes de sumir, o prazo deve recomeçar do zero, sem o aviso piscar ou sumir no meio.",
"solution_code": """// HTML: <button id="salvar">Salvar</button>
//       <p id="aviso" class="oculto">Salvo com sucesso</p>
// CSS: .oculto { display: none; }
const aviso = document.querySelector("#aviso");
let idAviso = null;

document.querySelector("#salvar").addEventListener("click", () => {
  aviso.classList.remove("oculto");
  clearTimeout(idAviso);
  idAviso = setTimeout(() => aviso.classList.add("oculto"), 3000);
});
""",
"solution_explanation": "O truque está em cancelar o temporizador anterior antes de agendar o novo: cada clique reinicia a contagem de três segundos. Você acertou se o aviso permanece visível enquanto houver cliques recentes e some três segundos após o último, sem desaparecer de forma inesperada.",
"challenge": "Crie um carrossel simples de três frases que troca a cada quatro segundos, pausa quando o mouse está sobre ele e retoma ao sair, sem empilhar intervalos nas idas e vindas do mouse.",
"common_error": "Chamar a função em vez de passá-la: setTimeout(minhaFuncao(), 1000) executa na hora e agenda o retorno, geralmente undefined — o mesmo tropeço do addEventListener. Outro erro comum é criar intervalos dentro de cliques sem cancelar os anteriores, acelerando contagens e multiplicando chamadas. Se algo 'anda cada vez mais rápido', procure intervalos empilhados e guarde o identificador para limpar antes de recriar.",
"quiz": [
{"question": "setTimeout pausa a execução do código seguinte?", "answer": "Não; ele apenas agenda.", "explanation": "As linhas seguintes rodam já; a função agendada espera na fila."},
{"question": "Como cancelar um setInterval em andamento?", "answer": "clearInterval(id) com o id guardado.", "explanation": "O retorno do setInterval é o identificador necessário para parar."},
{"question": "Por que calcular contagens com Date.now()?", "answer": "Para não acumular atrasos do navegador.", "explanation": "Abas em segundo plano atrasam temporizadores; o relógio real não mente."},
],
"summary": "Você aprendeu a agendar com setTimeout, repetir com setInterval e cancelar com clearTimeout e clearInterval, guardando sempre o identificador. Também viu contagens baseadas em Date.now() e a proteção contra intervalos empilhados.",
"next_bridge": "Tempo dominado, falta memória: ao recarregar a página, tudo some. Na próxima aula, o localStorage guarda dados no navegador para o tema, a lista e as preferências sobreviverem ao fechamento da aba.",
},
{
"number": 62,
"title": "Guardando dados: localStorage",
"objective": "Ao final, você saberá salvar, ler e apagar dados com localStorage, serializando objetos e arrays com JSON. Com isso, preferências, rascunhos e listas persistem entre visitas, sem servidor e sem login.",
"explanation": [
"O localStorage é um pequeno cofre que o navegador oferece a cada site: pares de chave e valor guardados no computador do usuário, que sobrevivem a recarregamentos e ao fechamento do navegador. Você salva com localStorage.setItem('tema', 'escuro'), lê com getItem('tema') — que devolve null se a chave não existir — e apaga com removeItem ou limpa tudo com clear. É perfeito para preferências, rascunhos de formulário, itens recentes e o estado de uma lista de tarefas.",
"Há uma limitação central: só cabem textos. Números viram string na ida e precisam de Number na volta; objetos e arrays exigem JSON.stringify ao salvar e JSON.parse ao ler. Esquecer o stringify grava o inútil '[object Object]', e esquecer o parse devolve um texto onde você esperava um objeto. O padrão seguro de leitura é: const bruto = localStorage.getItem('tarefas'); const tarefas = bruto ? JSON.parse(bruto) : []; — assim, primeira visita e visitas seguintes funcionam com o mesmo código.",
"O espaço é generoso para textos, algo em torno de cinco megabytes por site, mas não é banco de dados: nada de guardar fotos em base64 gigantes ou histórico infinito. Também não é lugar para segredos: qualquer script da página lê o localStorage, então senhas e tokens sensíveis não moram aqui — esse cuidado volta na aula de segurança. E o acesso é síncrono, ou seja, bloqueia por um instante; para volumes grandes, existem soluções assíncronas como o IndexedDB, fora do nosso escopo atual.",
"Um detalhe elegante: quando uma aba altera o localStorage, as outras abas do mesmo site recebem o evento storage, podendo sincronizar o tema ou a lista em tempo real. E como os dados são por origem (protocolo, domínio e porta), o que você salva em localhost não aparece no site publicado, e vice-versa — lembre disso ao testar e 'não encontrar' um dado que você jura ter salvado.",
],
"code": """// HTML: <button id="tema">Alternar tema</button>
const botaoTema = document.querySelector("#tema");

function aplicarTema(tema) {
  document.body.classList.toggle("escuro", tema === "escuro");
}

const temaSalvo = localStorage.getItem("tema") || "claro";
aplicarTema(temaSalvo);

botaoTema.addEventListener("click", () => {
  const novoTema = document.body.classList.contains("escuro")
    ? "claro"
    : "escuro";
  aplicarTema(novoTema);
  localStorage.setItem("tema", novoTema);
});
""",
"code_explanation": [
"`localStorage.getItem(\"tema\")` — lê a preferência salva; na primeira visita devolve null.",
"`|| \"claro\"` — valor padrão quando ainda não há nada guardado.",
"`aplicarTema(temaSalvo)` — a página já nasce no tema escolhido da visita anterior.",
"`localStorage.setItem(\"tema\", novoTema)` — grava a nova escolha para as próximas visitas.",
"O ciclo ler ao abrir e salvar ao mudar é o padrão de qualquer preferência persistente.",
],
"example2_title": "Aplicando numa lista de tarefas que não some",
"example2_context": "Uma lista de tarefas perde tudo ao recarregar — inaceitável. Guardando o array de tarefas no localStorage a cada mudança, a lista renasce exatamente como foi deixada.",
"code2": """// HTML: <input id="nova"><button id="adicionar">Adicionar</button>
//       <ul id="lista"></ul>
const lista = document.querySelector("#lista");
const campo = document.querySelector("#nova");
let tarefas = JSON.parse(localStorage.getItem("tarefas") || "[]");

function salvar() {
  localStorage.setItem("tarefas", JSON.stringify(tarefas));
}
function renderizar() {
  lista.replaceChildren();
  tarefas.forEach((texto) => {
    const item = document.createElement("li");
    item.textContent = texto;
    lista.append(item);
  });
}

document.querySelector("#adicionar").addEventListener("click", () => {
  const texto = campo.value.trim();
  if (!texto) return;
  tarefas.push(texto);
  campo.value = "";
  salvar();
  renderizar();
});
renderizar();
""",
"example2_explanation": "O array tarefas é a fonte da verdade: nasce do JSON guardado (ou de lista vazia), e toda alteração chama salvar() e renderizar() em sequência. Repare no '|| \"[]\"' que protege a primeira visita, quando getItem devolve null e o parse de null quebraria o código.",
"hands_on": [
"Crie aula62.html com o botão de tema da aula e alterne; recarregue e confirme que a escolha persiste.",
"No console, rode localStorage.setItem('nome', 'Ana') e depois getItem('nome') para ver o retorno.",
"Salve um objeto sem JSON.stringify e veja o '[object Object]'; corrija com stringify e parse.",
"Abra as ferramentas do navegador, aba Aplicativo/Armazenamento, e inspecione as chaves salvas.",
"Abra a mesma página em duas abas, mude o tema numa e observe a outra (ainda sem sincronizar).",
"Apague uma chave com removeItem e recarregue, conferindo o comportamento de primeira visita.",
],
"exercise": "Crie um campo de rascunho de mensagem que salva o texto no localStorage a cada digitação e o restaura ao abrir a página. Adicione um botão 'Descartar' que limpa o campo e remove a chave guardada.",
"solution_code": """// HTML: <textarea id="rascunho"></textarea>
//       <button id="descartar">Descartar</button>
const rascunho = document.querySelector("#rascunho");

rascunho.value = localStorage.getItem("rascunho") || "";

rascunho.addEventListener("input", () => {
  localStorage.setItem("rascunho", rascunho.value);
});

document.querySelector("#descartar").addEventListener("click", () => {
  rascunho.value = "";
  localStorage.removeItem("rascunho");
});
""",
"solution_explanation": "Ao abrir, o campo é preenchido com o que estava guardado; a cada tecla, o texto é salvo; descartar limpa tela e cofre juntos. Você acertou se fechar e reabrir a página mantém o rascunho, e se após descartar ele não ressuscita.",
"challenge": "Guarde também a data do último salvamento e mostre 'Rascunho salvo às 14:32' abaixo do campo, atualizando a cada digitação e restaurando o horário ao reabrir.",
"common_error": "Salvar objetos sem JSON.stringify e ler '[object Object]' depois, ou fazer JSON.parse direto no retorno do getItem sem tratar o null da primeira visita, quebrando a página para usuários novos. Outro tropeço é testar em origens diferentes — arquivo local, localhost e site publicado têm cofres separados — e concluir que o salvamento falhou. Diagnostique inspecionando o armazenamento nas ferramentas do navegador.",
"quiz": [
{"question": "Que tipos o localStorage guarda diretamente?", "answer": "Apenas strings.", "explanation": "Objetos e arrays precisam de JSON.stringify na ida e JSON.parse na volta."},
{"question": "O que getItem devolve para uma chave inexistente?", "answer": "null", "explanation": "Por isso o padrão '|| valorPadrao' protege a primeira visita."},
{"question": "Os dados sobrevivem ao fechar o navegador?", "answer": "Sim, até serem apagados.", "explanation": "Diferente do sessionStorage, o localStorage não tem prazo de validade."},
],
"summary": "Você aprendeu a persistir dados com setItem, getItem e removeItem, serializando estruturas com JSON e tratando a primeira visita. Tema, rascunhos e listas agora sobrevivem a recarregamentos e fechamentos do navegador.",
"next_bridge": "Nem tudo deve durar para sempre: há dados de sessão e dados que viajam ao servidor. Na próxima aula, sessionStorage e cookies entram em cena, com as diferenças que decidem onde cada dado deve morar.",
},
{
"number": 63,
"title": "sessionStorage e cookies: diferenças",
"objective": "Ao final, você saberá diferenciar localStorage, sessionStorage e cookies quanto a duração, escopo e envio ao servidor, e escolher o lugar certo para cada dado. Você também criará e lerá cookies pelo JavaScript, entendendo seus limites.",
"explanation": [
"O sessionStorage é irmão do localStorage, com a mesma API de setItem e getItem, mas vida curta: os dados vivem enquanto a aba estiver aberta e somem ao fechá-la. Cada aba tem seu próprio cofre de sessão, mesmo no mesmo site. Ele serve para dados temporários de um fluxo: etapas de um formulário longo, filtros de uma busca em andamento, um carrinho de visitante que não precisa sobreviver ao fechamento. Se a pergunta é 'precisa lembrar amanhã?', a resposta separa os dois irmãos.",
"Cookies são outra espécie: pequenos textos que o navegador anexa automaticamente a cada requisição ao servidor daquele domínio. Nasceram para o servidor reconhecer o usuário entre páginas — sessões de login, preferências que o servidor precisa conhecer. Por viajarem em toda requisição, devem ser pequenos (cerca de quatro kilobytes cada) e poucos. Eles têm prazo de validade configurável: sem prazo, morrem ao fechar o navegador; com max-age ou expires, duram dias ou meses.",
"Criar cookie pelo JavaScript é peculiar: document.cookie = 'tema=escuro; max-age=2592000; path=/' grava um cookie por vez, e ler document.cookie devolve todos juntos numa string 'a=1; b=2', que você precisa fatiar. Atributos importantes: path define em quais caminhos ele vale, SameSite protege contra envios indevidos entre sites e Secure exige HTTPS. Cookies marcados como HttpOnly pelo servidor são invisíveis ao JavaScript — proteção deliberada para sessões, que você não deve tentar contornar.",
"A escolha prática fica assim: preferência visual e rascunhos vão para o localStorage; estado passageiro de uma aba vai para o sessionStorage; aquilo que o servidor precisa receber a cada requisição — sessão, idioma para renderizar no servidor — vai em cookie, geralmente criado pelo próprio servidor. Guardar dados grandes em cookie é erro duplo: estoura o limite e pesa em todas as requisições, deixando o site mais lento para todo mundo.",
],
"code": """// Guardando o passo atual de um formulário longo, só nesta aba:
sessionStorage.setItem("passoCadastro", "2");
console.log(sessionStorage.getItem("passoCadastro")); // "2"

// Criando um cookie válido por 30 dias em todo o site:
document.cookie =
  "idioma=pt-BR; max-age=" + 30 * 24 * 60 * 60 + "; path=/; SameSite=Lax";

function lerCookie(nome) {
  const pares = document.cookie.split("; ");
  for (const par of pares) {
    const [chave, valor] = par.split("=");
    if (chave === nome) return decodeURIComponent(valor);
  }
  return null;
}
console.log(lerCookie("idioma")); // "pt-BR"
""",
"code_explanation": [
"`sessionStorage.setItem(\"passoCadastro\", \"2\")` — guarda o passo do fluxo apenas enquanto a aba viver.",
"`document.cookie = \"idioma=pt-BR; max-age=...\"` — cria um cookie; max-age está em segundos (30 dias).",
"`path=/` — faz o cookie valer para o site inteiro, e não só para a pasta atual.",
"`SameSite=Lax` — limita o envio do cookie em requisições vindas de outros sites, por segurança.",
"`lerCookie` fatia a string de document.cookie em pares chave=valor até achar o nome pedido.",
],
"example2_title": "Aplicando num aviso de cookies que não insiste",
"example2_context": "Um site mostra o aviso de privacidade uma única vez: ao aceitar, guarda a decisão por seis meses num cookie, para o servidor também saber que o aviso já foi visto.",
"code2": """// HTML: <div id="aviso">Usamos cookies para melhorar o site.
//       <button id="aceitar">Entendi</button></div>
const aviso = document.querySelector("#aviso");

function jaAceitou() {
  return document.cookie
    .split("; ")
    .some((par) => par.startsWith("privacidade=aceita"));
}

if (jaAceitou()) {
  aviso.remove();
} else {
  document.querySelector("#aceitar").addEventListener("click", () => {
    const seisMeses = 180 * 24 * 60 * 60;
    document.cookie =
      `privacidade=aceita; max-age=${seisMeses}; path=/; SameSite=Lax`;
    aviso.remove();
  });
}
""",
"example2_explanation": "Ao abrir, o código procura o cookie de aceite: se existe, o aviso nem aparece; se não, o clique grava a decisão por seis meses e remove o aviso da tela. Como é cookie, o servidor também enxerga o aceite nas próximas requisições — algo que o localStorage não oferece.",
"hands_on": [
"Crie aula63.html salvando um valor no sessionStorage e outro no localStorage; recarregue e veja ambos.",
"Feche a aba, reabra a página e confirme: o sessionStorage sumiu, o localStorage ficou.",
"Abra a página em duas abas e altere o sessionStorage numa; observe que a outra não muda.",
"Crie um cookie pelo console com max-age curto, de dez segundos, e veja-o expirar nas ferramentas.",
"Leia document.cookie com vários cookies criados e fatie a string até isolar um deles.",
"Apague um cookie gravando-o de novo com max-age=0 e confirme o desaparecimento.",
],
"exercise": "Crie uma página de busca em que o termo digitado é guardado no sessionStorage e restaurado ao recarregar a mesma aba, mas não aparece ao abrir uma aba nova. Explique no código, em comentário, por que sessionStorage é a escolha certa aqui.",
"solution_code": """// HTML: <input id="termo" placeholder="Buscar...">
// O termo é estado passageiro desta aba: sessionStorage, não localStorage.
const campo = document.querySelector("#termo");

campo.value = sessionStorage.getItem("termoBusca") || "";

campo.addEventListener("input", () => {
  sessionStorage.setItem("termoBusca", campo.value);
});
""",
"solution_explanation": "O termo sobrevive a recarregamentos na mesma aba, mas uma aba nova começa limpa e fechar a aba apaga tudo — exatamente o comportamento de estado de sessão. Você acertou se testou os três cenários: recarregar, nova aba e fechar/reabrir.",
"challenge": "Combine os três cofres numa página: tema no localStorage, passo de um assistente no sessionStorage e idioma em cookie de 30 dias, com um painel que mostra o conteúdo atual de cada um.",
"common_error": "Guardar dados grandes ou listas inteiras em cookies: além do limite de cerca de quatro kilobytes, eles viajam em toda requisição e pesam no site inteiro. Outro erro é criar cookie sem path=/ e ele 'sumir' ao navegar para outra pasta, ou esperar ler pelo JavaScript um cookie HttpOnly de sessão — ele é invisível de propósito. Se um cookie não aparece onde deveria, confira path, prazo e origem antes de culpar o código.",
"quiz": [
{"question": "Quando os dados do sessionStorage somem?", "answer": "Ao fechar a aba.", "explanation": "Cada aba tem sua sessão; recarregar mantém, fechar apaga."},
{"question": "Qual a diferença essencial dos cookies?", "answer": "Eles viajam ao servidor a cada requisição.", "explanation": "Por isso são pequenos e servem a sessões e preferências do servidor."},
{"question": "Como apagar um cookie pelo JavaScript?", "answer": "Regravá-lo com max-age=0.", "explanation": "Com o mesmo nome e path, o prazo zero expira o cookie imediatamente."},
],
"summary": "Você diferenciou os três cofres do navegador: localStorage para o que dura, sessionStorage para o estado da aba e cookies para o que o servidor precisa receber. Também aprendeu a criar, ler e apagar cookies com prazo, path e SameSite.",
"next_bridge": "Até aqui, tudo acontecia dentro da página. A partir da próxima aula, o tempo e a rede entram no jogo: assincronia, o laço de eventos e por que o JavaScript não espera parado por ninguém.",
},
{
"number": 64,
"title": "Assincronia e o laço de eventos",
"objective": "Ao final, você entenderá como o JavaScript executa código assíncrono com uma única thread: pilha de chamadas, filas de tarefas e o laço de eventos. Esse modelo mental explica a ordem das mensagens no console e prepara o terreno para promises e fetch.",
"explanation": [
"O JavaScript roda numa única thread: uma coisa de cada vez, sem paralelismo no seu código. Se uma função demora dez segundos, a página congela — cliques não respondem, animações param. Para não travar, operações demoradas (esperar um temporizador, buscar dados na rede, ler um arquivo) são delegadas ao navegador, e o JavaScript segue executando o restante. Quando a operação termina, um aviso entra numa fila, aguardando a thread ficar livre. Assincronia é essa combinação de delegar, seguir em frente e reagir depois.",
"O mecanismo que organiza tudo é o laço de eventos (event loop). Imagine um garçom único: ele executa as tarefas da pilha de chamadas — o código síncrono, função chamando função — até ela esvaziar. Só então olha as filas: primeiro a fila de microtarefas, onde moram as continuações de promises, executando todas; depois pega uma tarefa da fila comum, onde moram temporizadores e eventos, e repete o ciclo. Por isso um setTimeout de zero milissegundo roda depois do código atual: ele espera a pilha esvaziar e sua vez na fila.",
"Essa ordem explica resultados que parecem mágica: console.log('a'); setTimeout(() => console.log('b'), 0); console.log('c') imprime a, c, b. Não é que o temporizador seja lento — é que ele nem pode começar enquanto a pilha não esvazia. Da mesma forma, um clique durante um cálculo pesado só é atendido quando o cálculo termina; se o cálculo nunca termina, a página morre. Dividir trabalhos longos em pedaços, ou delegá-los, mantém a interface respirando.",
"Entender o modelo muda como você escreve código: nada de esperar parado por resposta de rede, nada de laços infinitos 'aguardando' algo. Em vez disso, você registra o que fazer quando a resposta chegar — com callbacks, promises ou async/await, os temas das próximas aulas. Quem internaliza pilha, filas e laço para de se surpreender com a ordem de execução e passa a prever o comportamento do programa antes de rodá-lo.",
],
"code": """console.log("1 - início");

setTimeout(() => {
  console.log("2 - temporizador de zero milissegundo");
}, 0);

Promise.resolve().then(() => {
  console.log("3 - microtarefa da promise");
});

console.log("4 - fim do código síncrono");

// Saída: 1, 4, 3, 2
""",
"code_explanation": [
"`console.log(\"1 - início\")` e `\"4 - fim...\"` — código síncrono roda primeiro, na pilha de chamadas.",
"`setTimeout(..., 0)` — mesmo com zero, a função vai para a fila de tarefas e espera a pilha esvaziar.",
"`Promise.resolve().then(...)` — a continuação da promise é microtarefa, executada antes das tarefas comuns.",
"A ordem final 1, 4, 3, 2 resume o modelo: síncrono, microtarefas, depois tarefas.",
],
"example2_title": "Aplicando num botão que não pode travar a loja",
"example2_context": "Um relatório de vendas soma cem mil registros. Feito de uma vez, congela a página; fatiado em pedaços com setTimeout, a interface continua respondendo entre as fatias.",
"code2": """// HTML: <button id="gerar">Gerar relatório</button><p id="progresso"></p>
const progresso = document.querySelector("#progresso");
const TOTAL = 100000;
const FATIA = 10000;

document.querySelector("#gerar").addEventListener("click", () => {
  let processados = 0;
  let soma = 0;

  function processarFatia() {
    const limite = Math.min(processados + FATIA, TOTAL);
    while (processados < limite) {
      soma += processados;
      processados++;
    }
    progresso.textContent = `Processando: ${processados}/${TOTAL}`;
    if (processados < TOTAL) {
      setTimeout(processarFatia, 0);
    } else {
      progresso.textContent = `Relatório pronto. Soma: ${soma}`;
    }
  }
  processarFatia();
});
""",
"example2_explanation": "Cada fatia processa dez mil registros e devolve o controle ao navegador com setTimeout de zero, permitindo redesenhar o progresso e atender cliques entre uma fatia e outra. O trabalho total é o mesmo, mas a página nunca congela — o laço de eventos trabalhando a seu favor.",
"hands_on": [
"Crie aula64.html com o exemplo 1-4-3-2 e confira a ordem no console do navegador.",
"Troque o zero do setTimeout por 1000 e preveja a ordem antes de recarregar; depois confirme.",
"Adicione um segundo setTimeout de zero e um segundo then, prevendo a fila completa no papel.",
"Crie um laço pesado de bilhões de voltas num botão e tente clicar em outro botão durante a execução.",
"Refaça o cálculo fatiado com setTimeout e compare a responsividade da página.",
"Registre um clique que agenda um temporizador e clique várias vezes, observando a fila de tarefas.",
],
"exercise": "Preveja e depois comprove no console a ordem de saída: console.log('A'); setTimeout(() => console.log('B'), 0); Promise.resolve().then(() => console.log('C')); setTimeout(() => console.log('D'), 0); console.log('E'). Escreva a previsão em comentário antes de rodar.",
"solution_code": """// Previsão: A, E (síncrono), C (microtarefa), B, D (tarefas na ordem)
console.log("A");
setTimeout(() => console.log("B"), 0);
Promise.resolve().then(() => console.log("C"));
setTimeout(() => console.log("D"), 0);
console.log("E");
""",
"solution_explanation": "O código síncrono imprime A e E; a microtarefa da promise vem em seguida, C; por fim as tarefas dos temporizadores, B e D, na ordem em que foram agendadas. Você acertou se previu A, E, C, B, D antes de executar — sinal de que o modelo mental assentou.",
"challenge": "Crie uma função esperar(ms) que devolve uma promise resolvida após o tempo dado, e use-a com then para encadear três mensagens com um segundo de intervalo entre elas, sem aninhar setTimeouts.",
"common_error": "Esperar que o código 'pare' aguardando um temporizador ou uma resposta, e usar a variável logo depois como se ela já tivesse o valor futuro — ela ainda terá o valor inicial, pois a função agendada não rodou. Outro erro é bloquear a thread com laços longos ou esperas ativas, congelando cliques e animações. Se um valor aparece undefined 'só às vezes', desconfie de ordem assíncrona antes de culpar a lógica.",
"quiz": [
{"question": "Por que setTimeout de zero não roda imediatamente?", "answer": "Ele espera a pilha esvaziar e sua vez na fila.", "explanation": "Temporizadores são tarefas; o código síncrono atual termina primeiro."},
{"question": "Quem roda antes: microtarefas ou tarefas comuns?", "answer": "As microtarefas, todas elas.", "explanation": "Continuações de promises têm prioridade sobre temporizadores e eventos."},
{"question": "O que acontece com cliques durante um cálculo pesado?", "answer": "Eles esperam na fila até a thread liberar.", "explanation": "Uma única thread significa uma coisa de cada vez; fatie trabalhos longos."},
],
"summary": "Você montou o modelo mental da assincronia: uma thread, pilha de chamadas para o síncrono, microtarefas para promises, fila de tarefas para temporizadores e eventos, tudo orquestrado pelo laço de eventos. A ordem de execução deixou de ser mistério.",
"next_bridge": "Promises apareceram como microtarefas; agora elas ganham aula própria. Na próxima, você cria e consome promises com then e catch, o alicerce de toda comunicação com APIs.",
},
{
"number": 65,
"title": "Promises: then e catch",
"objective": "Ao final, você saberá o que é uma promise, seus três estados, e como consumir resultados com then, catch e finally. Você também criará promises próprias e encadeará etapas assíncronas sem cair na pirâmide de callbacks.",
"explanation": [
"Uma promise é um recibo de um valor futuro: algo que ainda não chegou, mas chegará — ou falhará. Ela nasce pendente e termina de um de dois jeitos: cumprida (fulfilled), com um valor, ou rejeitada (rejected), com um motivo de erro. Uma vez resolvida, não muda mais de estado. Buscar dados numa API, esperar um temporizador e ler um arquivo são operações que devolvem promises, e é com elas que você programa o 'quando chegar, faça isto'.",
"Você consome uma promise com then, que registra o que fazer com o valor quando ela cumprir, e catch, que registra o que fazer se ela rejeitar. O finally roda nos dois casos — perfeito para esconder um spinner. O detalhe que torna tudo elegante: then devolve uma nova promise, então você encadeia etapas em sequência legível, cada uma recebendo o retorno da anterior. Se uma etapa devolver outra promise, a cadeia espera por ela automaticamente. Um único catch no fim captura erros de qualquer etapa do caminho.",
"Antes das promises, o padrão era aninhar callbacks dentro de callbacks — a famosa pirâmide da perdição, difícil de ler e de tratar erros. Com o encadeamento, o fluxo vira uma lista vertical de passos: buscar, converter, filtrar, exibir, e um catch final para os tropeços. Erros lançados com throw dentro de um then também caem no catch, unificando o tratamento de falhas síncronas e assíncronas num lugar só.",
"Você também pode criar promises com new Promise((resolve, reject) => { ... }), chamando resolve(valor) no sucesso e reject(erro) na falha. Isso serve para embrulhar operações antigas baseadas em callback, como temporizadores: uma função esperar(ms) que resolve depois do tempo. Para várias promises ao mesmo tempo, Promise.all espera todas e entrega os valores em ordem — ou rejeita na primeira falha —, enquanto Promise.race entrega a que terminar primeiro.",
],
"code": """function esperar(ms) {
  return new Promise((resolve) => {
    setTimeout(() => resolve(`Esperei ${ms} ms`), ms);
  });
}

esperar(1000)
  .then((mensagem) => {
    console.log(mensagem);
    return esperar(500);
  })
  .then((mensagem) => {
    console.log(mensagem);
    console.log("Fim da cadeia");
  })
  .catch((erro) => {
    console.error("Algo falhou:", erro);
  })
  .finally(() => {
    console.log("Encerrando, com ou sem erro.");
  });
""",
"code_explanation": [
"`new Promise((resolve) => ...)` — cria a promise; chamar resolve cumpre com o valor entregue.",
"`setTimeout(() => resolve(...), ms)` — o temporizador antigo vira uma promise reutilizável.",
"`.then((mensagem) => ...)` — recebe o valor cumprido e devolve outra promise, encadeando a espera.",
"`.catch((erro) => ...)` — um único ponto captura rejeições de qualquer etapa da cadeia.",
"`.finally(...)` — roda sempre, ideal para limpar estados de carregamento.",
],
"example2_title": "Aplicando numa simulação de entrega de encomenda",
"example2_context": "Uma transportadora simula o rastreio: o pedido é confirmado, sai para entrega e chega — ou é extraviado. Cada etapa é uma promise encadeada, com um catch para o imprevisto.",
"code2": """function etapa(nome, ms, falhar = false) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (falhar) reject(new Error(`Problema em: ${nome}`));
      else resolve(nome);
    }, ms);
  });
}

etapa("Pedido confirmado", 600)
  .then((status) => {
    console.log(status);
    return etapa("Saiu para entrega", 800);
  })
  .then((status) => {
    console.log(status);
    return etapa("Entregue", 500);
  })
  .then((status) => console.log(status))
  .catch((erro) => console.error(erro.message));
""",
"example2_explanation": "Cada etapa devolve uma promise e a cadeia avança em ordem, imprimindo os status conforme chegam. Troque o terceiro parâmetro de alguma etapa para true e veja o catch capturar o erro, pulando as etapas restantes — o comportamento exato que você quer num fluxo real com falhas.",
"hands_on": [
"Crie aula65.html com a função esperar e a cadeia da aula; observe os tempos no console.",
"Faça uma etapa rejeitar com reject(new Error(...)) e confirme que o catch recebe a mensagem.",
"Lance um throw dentro de um then e veja o mesmo catch capturar o erro.",
"Adicione um finally que registra 'fim' e teste nos caminhos de sucesso e de falha.",
"Use Promise.all com três esperas de tempos diferentes e meça quanto a soma demora.",
"Esqueça um return dentro de um then e observe o próximo passo receber undefined; depois corrija.",
],
"exercise": "Crie a função verificarEstoque(produto) que devolve uma promise: após 700 milissegundos, resolve com 'em estoque' se o produto for 'teclado', ou rejeita com um erro 'produto esgotado' caso contrário. Consuma com then e catch mostrando o resultado num parágrafo.",
"solution_code": """// HTML: <p id="estoque"></p>
const saida = document.querySelector("#estoque");

function verificarEstoque(produto) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (produto === "teclado") resolve("em estoque");
      else reject(new Error("produto esgotado"));
    }, 700);
  });
}

verificarEstoque("teclado")
  .then((status) => {
    saida.textContent = `Teclado: ${status}`;
  })
  .catch((erro) => {
    saida.textContent = `Ops: ${erro.message}`;
  });
""",
"solution_explanation": "A promise cumpre ou rejeita conforme o produto, e cada desfecho tem seu tratamento na página. Você acertou se trocar 'teclado' por outro nome mostra a mensagem de erro após a espera, sem travar a página durante os 700 milissegundos.",
"challenge": "Verifique três produtos ao mesmo tempo com Promise.allSettled, que espera todos e relata sucesso ou falha de cada um sem interromper os demais, e liste os resultados na tela.",
"common_error": "Esquecer o return ao encadear: sem devolver a promise interna, o próximo then roda imediatamente com undefined, em vez de esperar a etapa terminar. Outro erro é não colocar catch e deixar rejeições sem tratamento, que aparecem como avisos vermelhos no console e falhas silenciosas para o usuário. Se uma etapa 'pula' ou recebe undefined, procure primeiro o return que falta.",
"quiz": [
{"question": "Quais são os estados de uma promise?", "answer": "Pendente, cumprida e rejeitada.", "explanation": "Ela nasce pendente e resolve uma única vez, com valor ou com erro."},
{"question": "O que o then devolve?", "answer": "Uma nova promise.", "explanation": "É isso que permite encadear etapas e esperar promises internas."},
{"question": "Para que serve o finally?", "answer": "Rodar sempre, no sucesso ou no erro.", "explanation": "Ideal para esconder spinners e liberar recursos ao fim do fluxo."},
],
"summary": "Você aprendeu que promises são recibos de valores futuros, consumidos com then, catch e finally e encadeados sem pirâmides de callbacks. Também criou promises próprias e conheceu Promise.all para esperar várias ao mesmo tempo.",
"next_bridge": "Encadear then funciona, mas existe uma sintaxe que lê como código comum. Na próxima aula, async e await transformam fluxos assíncronos em texto linear, com try/catch para os erros.",
},
{
"number": 66,
"title": "async e await",
"objective": "Ao final, você saberá escrever fluxos assíncronos com async e await, tratando erros com try/catch e finally. O código passará a ler de cima para baixo, como o síncrono, sem perder os benefícios das promises.",
"explanation": [
"async e await são uma sintaxe mais legível sobre as promises da aula anterior. Marcar uma função com async faz duas coisas: ela sempre devolve uma promise, e dentro dela você pode usar await antes de outra promise para 'esperar' o valor dela, escrevendo const dados = await buscarDados() como se fosse código comum. Por baixo dos panos, nada bloqueia: a função pausa naquele ponto, devolve o controle ao laço de eventos e retoma quando a promise resolve. A página continua viva enquanto espera.",
"Os erros voltam a ser tratados com try/catch, o mesmo das aulas de exceções: envolva os awaits num try, capture rejeições no catch e use finally para a limpeza. Isso unifica a leitura: sucesso no fluxo principal, falha no bloco de exceção, encerramento garantido no finally. Quem lê o código enxerga a história completa sem saltar entre then e catch espalhados.",
"Há duas armadilhas clássicas. A primeira: await só funciona dentro de funções async (e no topo de módulos, que você verá em breve); esquecer o async gera erro de sintaxe. A segunda é esperar em sequência o que poderia ir em paralelo: três awaits um após o outro somam os tempos, mesmo quando as buscas são independentes. Nesses casos, dispare as promises primeiro e aguarde juntas com await Promise.all([...]), cortando o tempo total para o da mais lenta.",
"Também vale lembrar que uma função async que lança erro devolve uma promise rejeitada, e quem a chama precisa tratar — com await dentro de try/catch ou com catch na cadeia. Chamar uma função async sem aguardar nem tratar é como disparar e esquecer: às vezes é intencional, mas erros somem em silêncio. Decida conscientemente: ou você espera o resultado, ou registra um catch, ou documenta por que ignora.",
],
"code": """function esperar(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function prepararCafe() {
  console.log("Moendo os grãos...");
  await esperar(800);
  console.log("Passando a água...");
  await esperar(1200);
  console.log("Café pronto!");
  return "xícara cheia";
}

prepararCafe().then((resultado) => {
  console.log("Resultado:", resultado);
});
console.log("Enquanto isso, a página segue respondendo.");
""",
"code_explanation": [
"`async function prepararCafe()` — o async permite usar await dentro e faz a função devolver uma promise.",
"`await esperar(800)` — pausa esta função por 800 milissegundos sem travar o restante da página.",
"`return \"xícara cheia\"` — o retorno vira o valor cumprido da promise devolvida.",
"`prepararCafe().then(...)` — quem chama pode consumir com then, como qualquer promise.",
"O console.log final roda antes do café ficar pronto: a espera não bloqueia o programa.",
],
"example2_title": "Aplicando no carregamento de um perfil de usuário",
"example2_context": "Ao abrir o painel, o site busca o perfil e depois as notificações do usuário, mostrando um indicador de carregamento que some no sucesso ou no erro.",
"code2": """// HTML: <p id="status">Carregando...</p><div id="perfil"></div>
const status = document.querySelector("#status");
const perfilEl = document.querySelector("#perfil");

function buscarSimulado(dado, ms) {
  return new Promise((resolve) => setTimeout(() => resolve(dado), ms));
}

async function carregarPainel() {
  try {
    const perfil = await buscarSimulado({ nome: "Marina" }, 700);
    const avisos = await buscarSimulado(["Boleto vence amanhã"], 500);
    perfilEl.textContent = `${perfil.nome} — ${avisos[0]}`;
    status.textContent = "Tudo carregado.";
  } catch (erro) {
    status.textContent = "Não foi possível carregar. Tente de novo.";
    console.error(erro);
  } finally {
    status.classList.remove("carregando");
  }
}
carregarPainel();
""",
"example2_explanation": "O fluxo lê como uma história: busca o perfil, busca os avisos, exibe; se algo rejeitar, o catch mostra a mensagem amigável; o finally remove o estado de carregamento em qualquer desfecho. Como as duas buscas são independentes, um refinamento seria dispará-las juntas com Promise.all — fica como exercício mental.",
"hands_on": [
"Crie aula66.html com o exemplo do café e confira a ordem das mensagens no console.",
"Reescreva uma cadeia de then da aula anterior usando async/await e compare a legibilidade.",
"Faça uma etapa rejeitar e trate com try/catch, mostrando a mensagem na página.",
"Meça três esperas sequenciais de um segundo e depois as mesmas com Promise.all; compare os tempos.",
"Remova o async da função e veja o erro de sintaxe ao usar await; restaure em seguida.",
"Adicione um finally que esconde um spinner e teste nos caminhos de sucesso e erro.",
],
"exercise": "Crie a função async baixarRelatorio() que aguarda uma promise simulada de 900 milissegundos resolvendo com 'relatorio.pdf', exibe 'Baixando...' antes e 'Download concluído: relatorio.pdf' depois, tratando uma possível rejeição com try/catch.",
"solution_code": """// HTML: <button id="baixar">Baixar relatório</button><p id="msg"></p>
const msg = document.querySelector("#msg");

function baixarSimulado() {
  return new Promise((resolve) => {
    setTimeout(() => resolve("relatorio.pdf"), 900);
  });
}

async function baixarRelatorio() {
  msg.textContent = "Baixando...";
  try {
    const arquivo = await baixarSimulado();
    msg.textContent = `Download concluído: ${arquivo}`;
  } catch (erro) {
    msg.textContent = "Falha no download. Tente novamente.";
    console.error(erro);
  }
}

document.querySelector("#baixar").addEventListener("click", baixarRelatorio);
""",
"solution_explanation": "O clique dispara a função async, que mostra o estado intermediário, aguarda a promise e exibe o resultado — ou a falha, via catch. Você acertou se a página continua clicável durante a espera e as mensagens aparecem na ordem certa.",
"challenge": "Busque três cidades simuladas em paralelo com Promise.all e await, exibindo as temperaturas juntas; depois force uma a rejeitar e observe o comportamento, comparando com Promise.allSettled.",
"common_error": "Usar await fora de função async e receber erro de sintaxe, ou esquecer o await e trabalhar com a promise em vez do valor — o sintoma é ver '[object Promise]' na tela ou undefined nas propriedades. Outro erro é serializar buscas independentes, somando tempos à toa. Se algo mostra Promise onde deveria mostrar dado, procure o await que falta.",
"quiz": [
{"question": "O que uma função async sempre devolve?", "answer": "Uma promise.", "explanation": "O retorno vira o valor cumprido; um erro lançado vira rejeição."},
{"question": "await bloqueia a página enquanto espera?", "answer": "Não; pausa só aquela função.", "explanation": "O laço de eventos segue atendendo cliques e animações."},
{"question": "Como aguardar buscas independentes em paralelo?", "answer": "await Promise.all([...]).", "explanation": "Dispara todas juntas e espera a mais lenta, sem somar tempos."},
],
"summary": "Você aprendeu a escrever assincronia legível com async e await, tratando erros com try/catch/finally e paralelizando com Promise.all quando as tarefas são independentes. É a sintaxe que você usará com fetch nas próximas aulas.",
"next_bridge": "Chegou a hora de sair da simulação: buscar dados reais de um servidor. Na próxima aula, o fetch faz requisições GET e traz JSON para a sua página.",
},
{
"number": 67,
"title": "Buscando dados com fetch (GET)",
"objective": "Ao final, você saberá buscar dados de uma API com fetch, converter a resposta com response.json() e exibir os resultados na página. Você entenderá as duas esperas envolvidas e o papel dos cabeçalhos e do status HTTP.",
"explanation": [
"O fetch é a função nativa do navegador para conversar com servidores via HTTP. fetch(url) devolve uma promise que resolve com um objeto Response assim que os cabeçalhos chegam — repare: ainda sem o corpo completo. Para ler os dados, você aguarda um segundo passo, como response.json() para JSON ou response.text() para texto puro, que também devolve promise. São duas esperas: a da resposta começar e a do corpo terminar de baixar e ser interpretado.",
"Com async/await, o fluxo fica natural: const resposta = await fetch(url); const dados = await resposta.json(); e então você renderiza. APIs públicas de estudo, como a JSONPlaceholder, devolvem listas de usuários, posts e tarefas em JSON, perfeitas para praticar sem precisar de servidor próprio. Os dados chegam como objetos e arrays comuns, prontos para o forEach e o createElement que você já domina — buscar e exibir se encaixam como peças do mesmo quebra-cabeça.",
"Nem toda resposta é sucesso: o fetch só rejeita em falha de rede, como falta de conexão; um erro 404 ou 500 resolve normalmente, com resposta.ok igual a false. Por isso, confira resposta.ok antes de interpretar o corpo — tema aprofundado daqui a duas aulas. Também vale mostrar estado de carregamento enquanto espera e uma mensagem amigável se algo falhar, porque rede é o lugar onde as coisas demoram e quebram de verdade.",
"Por fim, o navegador impõe a política de mesma origem: por padrão, você só lê respostas de APIs que autorizam seu site via CORS, um cabeçalho que o servidor envia liberando o acesso. APIs públicas geralmente liberam; APIs privadas, não. Quando o console acusa erro de CORS, o problema não é o seu código de leitura — é a permissão do servidor, e a solução passa pelo dono da API ou por um intermediário próprio.",
],
"code": """// HTML: <ul id="usuarios"></ul><p id="status">Carregando...</p>
const lista = document.querySelector("#usuarios");
const status = document.querySelector("#status");

async function carregarUsuarios() {
  try {
    const resposta = await fetch("https://jsonplaceholder.typicode.com/users");
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    const usuarios = await resposta.json();

    usuarios.forEach((usuario) => {
      const item = document.createElement("li");
      item.textContent = `${usuario.name} — ${usuario.email}`;
      lista.append(item);
    });
    status.textContent = `${usuarios.length} usuários carregados.`;
  } catch (erro) {
    status.textContent = "Não foi possível carregar os usuários.";
    console.error(erro);
  }
}
carregarUsuarios();
""",
"code_explanation": [
"`await fetch(\"https://jsonplaceholder.typicode.com/users\")` — primeira espera: a resposta começa a chegar.",
"`if (!resposta.ok) throw ...` — erros HTTP não rejeitam sozinhos; conferimos o status manualmente.",
"`await resposta.json()` — segunda espera: baixa o corpo e o converte de JSON para objetos.",
"`usuarios.forEach(...)` — os dados viram itens de lista com createElement, como nas aulas de DOM.",
"O catch cobre falha de rede e o erro lançado, mostrando mensagem amigável em vez de tela vazia.",
],
"example2_title": "Aplicando numa cotação de moeda para viajantes",
"example2_context": "Um blog de viagens mostra a cotação atual do dólar buscada de uma API pública, formatada em reais, com horário da última atualização.",
"code2": """// HTML: <p id="cotacao">Buscando cotação...</p>
const cotacaoEl = document.querySelector("#cotacao");

async function mostrarCotacao() {
  try {
    const resposta = await fetch(
      "https://economia.awesomeapi.com.br/json/last/USD-BRL"
    );
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    const dados = await resposta.json();
    const valor = Number(dados.USDBRL.bid);
    cotacaoEl.textContent =
      `Dólar agora: ${valor.toLocaleString("pt-BR", {
        style: "currency",
        currency: "BRL",
      })}`;
  } catch (erro) {
    cotacaoEl.textContent = "Cotação indisponível no momento.";
    console.error(erro);
  }
}
mostrarCotacao();
""",
"example2_explanation": "A estrutura é a mesma do exemplo principal — fetch, conferência do ok, json — mudando só o formato dos dados: aqui um objeto com a chave USDBRL, cujo campo bid traz o preço como texto, convertido com Number antes de formatar. Aprender a inspecionar o JSON no console é metade do trabalho com APIs.",
"hands_on": [
"Crie aula67.html com a lista de usuários e abra no navegador, observando o carregamento.",
"Na aba Rede das ferramentas, clique na requisição e inspecione status, cabeçalhos e resposta.",
"Mostre os dados crus no console com console.log(usuarios) e explore as propriedades disponíveis.",
"Troque a URL para /posts e exiba os títulos dos cinco primeiros usando slice.",
"Desligue a internet ou erre o domínio e veja o catch mostrar a mensagem de falha.",
"Adicione um botão 'Recarregar' que limpa a lista e busca de novo, sem duplicar itens.",
],
"exercise": "Busque as tarefas de https://jsonplaceholder.typicode.com/todos, filtre apenas as concluídas (completed igual a true) e exiba as dez primeiras numa lista, com um contador do total de concluídas.",
"solution_code": """// HTML: <p id="resumo">Carregando...</p><ul id="tarefas"></ul>
const resumo = document.querySelector("#resumo");
const lista = document.querySelector("#tarefas");

async function carregarTarefas() {
  try {
    const resposta = await fetch("https://jsonplaceholder.typicode.com/todos");
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    const tarefas = await resposta.json();
    const concluidas = tarefas.filter((tarefa) => tarefa.completed);

    concluidas.slice(0, 10).forEach((tarefa) => {
      const item = document.createElement("li");
      item.textContent = tarefa.title;
      lista.append(item);
    });
    resumo.textContent = `${concluidas.length} tarefas concluídas no total.`;
  } catch (erro) {
    resumo.textContent = "Falha ao carregar as tarefas.";
    console.error(erro);
  }
}
carregarTarefas();
""",
"solution_explanation": "Buscar, filtrar e fatiar: o filter separa as concluídas, o slice limita a exibição e o contador usa o total real. Você acertou se a lista mostra dez itens e o resumo traz a contagem completa, com tratamento de erro presente.",
"challenge": "Adicione um campo de busca que filtra os usuários já carregados pelo nome, sem novas requisições, combinando fetch uma única vez com o evento input.",
"common_error": "Esquecer o segundo await e tentar usar resposta.json() como se já fosse o dado: você recebe uma promise e as propriedades vêm undefined. Outro erro é não conferir resposta.ok e tentar interpretar a página de erro 404 como JSON, gerando exceção confusa. E há o erro de CORS, que não se resolve no cliente: se o console menciona 'blocked by CORS policy', a API não autorizou seu site.",
"quiz": [
{"question": "Quantas esperas um fetch com JSON envolve?", "answer": "Duas: a resposta e o corpo.", "explanation": "fetch resolve com os cabeçalhos; response.json() aguarda e converte o corpo."},
{"question": "Um erro 404 faz o fetch rejeitar?", "answer": "Não; ele resolve com ok false.", "explanation": "Só falhas de rede rejeitam; confira resposta.ok manualmente."},
{"question": "O que é um erro de CORS?", "answer": "O servidor não autorizou seu site a ler a resposta.", "explanation": "A liberação vem do servidor, via cabeçalhos; não é bug do seu código."},
],
"summary": "Você aprendeu a buscar dados com fetch, aguardar o corpo com response.json(), conferir o status e renderizar o resultado com as técnicas de DOM já dominadas. Estados de carregamento e mensagens de erro completam a experiência.",
"next_bridge": "Buscar é metade da conversa; a outra é enviar. Na próxima aula, requisições POST mandam dados em JSON para a API, como num cadastro ou numa nova tarefa.",
},
{
"number": 68,
"title": "Enviando dados com fetch (POST)",
"objective": "Ao final, você saberá enviar dados com fetch usando POST, configurando método, cabeçalhos e corpo em JSON, e tratar a resposta do servidor. É o padrão de cadastros, comentários, pedidos e qualquer criação de registro.",
"explanation": [
"Para enviar, o fetch recebe um segundo argumento com as opções da requisição: method define o verbo HTTP, headers descreve o que está sendo mandado e body carrega o conteúdo. Num POST em JSON, o trio é: method: 'POST', headers: { 'Content-Type': 'application/json' } e body: JSON.stringify(dados). O cabeçalho Content-Type avisa o servidor como interpretar o corpo; sem ele, muitos servidores ignoram ou rejeitam os dados, mesmo com o JSON perfeito.",
"O corpo precisa ser texto: por isso o JSON.stringify transforma seu objeto antes do envio, o caminho inverso do response.json() da leitura. Para formulários com arquivos, existe o FormData como corpo, que o navegador formata sozinho — nesse caso, não defina o Content-Type manualmente, pois ele precisa incluir um separador gerado na hora. Saber qual formato a API espera é parte de ler a documentação dela antes de codar.",
"A resposta de um POST bem-sucedido costuma trazer o registro criado, já com id gerado pelo servidor, e status 201. Você aguarda o corpo, confere o ok e atualiza a interface com o que voltou — por exemplo, adicionando o item à lista com o id oficial, em vez de inventar um local. Se o servidor recusar por validação, o status tende a 400 ou 422 e o corpo traz as mensagens de erro por campo, que você exibe junto ao formulário.",
"Um cuidado de experiência: desabilite o botão de enviar enquanto a requisição está em andamento e reabilite ao final, no finally. Sem isso, cliques impacientes criam registros duplicados — o famoso pedido feito três vezes. Combinado ao preventDefault do submit, esse padrão fecha o ciclo completo de um formulário moderno: interceptar, validar, enviar, confirmar e limpar.",
],
"code": """// HTML: <form id="nova-tarefa"><input name="titulo" required>
//       <button>Adicionar</button></form><ul id="lista"></ul>
const formulario = document.querySelector("#nova-tarefa");
const lista = document.querySelector("#lista");

formulario.addEventListener("submit", async (event) => {
  event.preventDefault();
  const titulo = new FormData(formulario).get("titulo");
  const botao = formulario.querySelector("button");
  botao.disabled = true;

  try {
    const resposta = await fetch("https://jsonplaceholder.typicode.com/todos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title: titulo, completed: false }),
    });
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    const criada = await resposta.json();

    const item = document.createElement("li");
    item.textContent = `#${criada.id} ${criada.title}`;
    lista.append(item);
    formulario.reset();
  } catch (erro) {
    alert("Não foi possível salvar a tarefa.");
    console.error(erro);
  } finally {
    botao.disabled = false;
  }
});
""",
"code_explanation": [
"`method: \"POST\"` — indica criação de um novo registro no servidor.",
"`headers: { \"Content-Type\": \"application/json\" }` — avisa que o corpo vai em JSON.",
"`body: JSON.stringify({...})` — o objeto vira texto para viajar no corpo da requisição.",
"`const criada = await resposta.json()` — o servidor devolve o registro com o id que ele gerou.",
"`botao.disabled` com finally — impede envios duplicados e sempre reabilita ao terminar.",
],
"example2_title": "Aplicando num cadastro de newsletter",
"example2_context": "Um blog coleta e-mails para a newsletter e confirma a inscrição na hora, mostrando a mensagem que o servidor devolveu e tratando e-mail já cadastrado.",
"code2": """// HTML: <form id="newsletter"><input name="email" type="email" required>
//       <button>Assinar</button></form><p id="retorno"></p>
const form = document.querySelector("#newsletter");
const retorno = document.querySelector("#retorno");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const email = new FormData(form).get("email");
  retorno.textContent = "Enviando...";

  try {
    const resposta = await fetch("https://jsonplaceholder.typicode.com/users", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email }),
    });
    const dados = await resposta.json();
    if (!resposta.ok) {
      retorno.textContent = dados.mensagem || "Não foi possível assinar.";
      return;
    }
    retorno.textContent = `Inscrição confirmada para ${email}.`;
    form.reset();
  } catch (erro) {
    retorno.textContent = "Sem conexão. Tente novamente.";
    console.error(erro);
  }
});
""",
"example2_explanation": "Aqui o corpo da resposta é lido antes de conferir o ok, porque APIs bem feitas devolvem a explicação do erro em JSON — como 'e-mail já cadastrado' — e você a mostra ao usuário em vez de um genérico 'falhou'. O catch fica só para a falha de rede, separando erro do servidor de erro de conexão.",
"hands_on": [
"Crie aula68.html com o formulário de tarefas e envie algumas, vendo os ids retornados.",
"Na aba Rede, inspecione a requisição POST: método, cabeçalhos e o corpo enviado.",
"Remova o cabeçalho Content-Type e observe como a API de estudo responde; restaure depois.",
"Clique várias vezes no botão durante o envio, primeiro sem e depois com o disabled.",
"Envie para uma URL inexistente da mesma API e trate o 404 com mensagem na tela.",
"Troque o corpo para FormData com um campo de arquivo e note o Content-Type automático.",
],
"exercise": "Crie um formulário de comentário (nome e mensagem) que envia um POST em JSON para https://jsonplaceholder.typicode.com/comments e, com a resposta, adiciona o comentário ao topo de uma lista mostrando o id retornado. Desabilite o botão durante o envio.",
"solution_code": """// HTML: <form id="comentario"><input name="nome" required>
//       <textarea name="mensagem" required></textarea>
//       <button>Publicar</button></form><ul id="lista"></ul>
const form = document.querySelector("#comentario");
const lista = document.querySelector("#lista");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const dados = Object.fromEntries(new FormData(form));
  const botao = form.querySelector("button");
  botao.disabled = true;

  try {
    const resposta = await fetch(
      "https://jsonplaceholder.typicode.com/comments",
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: dados.nome, body: dados.mensagem }),
      }
    );
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    const criado = await resposta.json();

    const item = document.createElement("li");
    item.textContent = `#${criado.id} ${dados.nome}: ${dados.mensagem}`;
    lista.prepend(item);
    form.reset();
  } catch (erro) {
    alert("Falha ao publicar o comentário.");
    console.error(erro);
  } finally {
    botao.disabled = false;
  }
});
""",
"solution_explanation": "O formulário é interceptado, os dados viram JSON no corpo do POST e a resposta fornece o id exibido junto ao comentário. Você acertou se envios repetidos não duplicam por clique duplo e a lista cresce no topo a cada publicação.",
"challenge": "Depois de criar, permita excluir o comentário com uma requisição DELETE para a mesma API usando o id retornado, removendo o item da tela apenas se o servidor confirmar.",
"common_error": "Esquecer o JSON.stringify e passar o objeto direto no body: o navegador o converte para o texto '[object Object]' e o servidor recebe lixo. Outro erro é omitir o Content-Type, fazendo APIs rigorosas rejeitarem o corpo. E há o envio duplicado por cliques repetidos sem desabilitar o botão. Se o servidor diz que não entendeu os dados, inspecione o corpo na aba Rede antes de mexer no código.",
"quiz": [
{"question": "Quais três opções um POST em JSON exige?", "answer": "method, headers e body.", "explanation": "Verbo POST, Content-Type application/json e corpo serializado."},
{"question": "Por que o body passa por JSON.stringify?", "answer": "Porque o corpo viaja como texto.", "explanation": "Objetos precisam virar string; sem isso vai '[object Object]'."},
{"question": "Como evitar registros duplicados por clique duplo?", "answer": "Desabilitar o botão durante o envio.", "explanation": "Reabilite no finally, para liberar mesmo se der erro."},
],
"summary": "Você aprendeu a enviar dados com POST, configurando método, cabeçalho e corpo em JSON, lendo a resposta com o registro criado e protegendo contra envios duplicados. GET e POST juntos cobrem a maior parte da conversa com APIs.",
"next_bridge": "Servidores respondem com erros de muitos tipos, e cada um pede uma reação. Na próxima aula, você organiza o tratamento de erros HTTP e das respostas da API como um profissional.",
},
{
"number": 69,
"title": "Erros HTTP e respostas da API",
"objective": "Ao final, você saberá distinguir falhas de rede, erros do cliente (4xx) e do servidor (5xx), ler mensagens de erro do corpo da resposta e decidir entre mostrar, corrigir ou tentar de novo. Suas telas deixarão de quebrar em silêncio.",
"explanation": [
"Nem todo erro é igual, e tratá-los igual gera mensagens inúteis. Falha de rede — sem internet, DNS que não resolve, servidor fora do ar — faz o fetch rejeitar e cai no catch. Erros 4xx indicam problema no pedido: 400 dados inválidos, 401 não autenticado, 403 sem permissão, 404 não encontrado, 422 validação recusada. Erros 5xx são problema do servidor: 500 erro interno, 502/503 indisponibilidade temporária. Cada família pede uma reação: corrigir o dado, pedir login, avisar que não existe ou tentar de novo em instantes.",
"O ponto que mais confunde: respostas 4xx e 5xx não rejeitam a promise. O fetch cumpriu o transporte; quem 'falhou' foi a operação. Por isso o padrão é conferir resposta.ok e, se falso, ler o corpo — muitas APIs devolvem JSON com mensagem e detalhes por campo — e lançar um erro seu, carregando status e mensagem para o catch decidir. Ler o corpo de erro exige cuidado: ele pode não ser JSON, então proteja a leitura com um catch próprio ou verifique o Content-Type antes.",
"Para o usuário, traduza: nada de mostrar 'Erro 422' cru na tela. Mostre o que aconteceu em linguagem humana e o que fazer em seguida: 'Este e-mail já está cadastrado. Faça login ou use outro e-mail.' Erros de validação vão para junto dos campos, como na aula 60; erros gerais viram um aviso no topo do formulário ou da página. Guarde os detalhes técnicos — status, corpo bruto — no console ou num registro, para você depurar sem assustar ninguém.",
"Tentar de novo automaticamente faz sentido só para falhas passageiras: rede instável e 5xx, com espera crescente entre tentativas e limite de vezes. Repetir um 400 ou 422 só repete o mesmo erro, gastando servidor e paciência. E requisições que criam registros exigem cautela redobrada ao repetir, para não duplicar pedidos — APIs sérias oferecem chaves de idempotência para isso, conceito que vale conhecer pelo nome.",
],
"code": """async function buscarJSON(url) {
  let resposta;
  try {
    resposta = await fetch(url);
  } catch (erroRede) {
    throw new Error("Sem conexão com o servidor. Verifique sua internet.");
  }

  const dados = await resposta.json().catch(() => null);

  if (!resposta.ok) {
    const mensagem =
      (dados && dados.mensagem) ||
      `O servidor respondeu com erro ${resposta.status}.`;
    const erro = new Error(mensagem);
    erro.status = resposta.status;
    throw erro;
  }
  return dados;
}

// Uso:
buscarJSON("https://jsonplaceholder.typicode.com/users/9999")
  .then((usuario) => console.log(usuario))
  .catch((erro) => {
    if (erro.status === 404) console.log("Usuário não encontrado.");
    else console.error(erro.message);
  });
""",
"code_explanation": [
"`try { resposta = await fetch(url) } catch` — separa a falha de rede, que rejeita, dos erros HTTP.",
"`await resposta.json().catch(() => null)` — lê o corpo sem quebrar se ele não for JSON válido.",
"`if (!resposta.ok)` — 4xx e 5xx chegam aqui, pois não rejeitam a promise sozinhos.",
"`erro.status = resposta.status` — anexa o código ao erro para quem chama decidir a reação.",
"No uso, o 404 ganha mensagem própria, diferente de um erro genérico de servidor.",
],
"example2_title": "Aplicando numa busca de CEP dos Correios",
"example2_context": "Um formulário de endereço busca o CEP numa API pública: CEP inexistente, formato inválido e falha de rede precisam de mensagens diferentes para a pessoa saber o que corrigir.",
"code2": """// HTML: <input id="cep" placeholder="01310100">
//       <button id="buscar">Buscar</button><p id="endereco"></p>
const campoCep = document.querySelector("#cep");
const enderecoEl = document.querySelector("#endereco");

document.querySelector("#buscar").addEventListener("click", async () => {
  const cep = campoCep.value.replace(/\\D/g, "");
  if (cep.length !== 8) {
    enderecoEl.textContent = "Digite um CEP com 8 números.";
    return;
  }
  enderecoEl.textContent = "Buscando...";
  try {
    const resposta = await fetch(`https://viacep.com.br/ws/${cep}/json/`);
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    const dados = await resposta.json();
    if (dados.erro) {
      enderecoEl.textContent = "CEP não encontrado. Confira os números.";
      return;
    }
    enderecoEl.textContent =
      `${dados.logradouro}, ${dados.bairro} — ${dados.localidade}/${dados.uf}`;
  } catch (erro) {
    enderecoEl.textContent = "Falha na busca. Tente novamente em instantes.";
    console.error(erro);
  }
});
""",
"example2_explanation": "Três camadas de erro, três mensagens: formato inválido é barrado antes da rede; CEP inexistente vem sinalizado no próprio JSON da API, mesmo com status 200 — lição de que ok não garante dado válido; e a falha de transporte cai no catch. Ler a documentação da API revela esses sinais particulares.",
"hands_on": [
"Crie aula69.html com a função buscarJSON e teste um usuário existente e o 9999 inexistente.",
"Desconecte a internet e busque de novo, confirmando a mensagem específica de rede.",
"Force um 500 usando um serviço de teste de status, como https://httpbin.org/status/500.",
"Mostre no console o corpo bruto de um erro e identifique onde a API coloca a mensagem.",
"Transforme cada família de erro numa mensagem humana diferente na página.",
"Implemente uma nova tentativa automática apenas para erro de rede, com espera de um segundo.",
],
"exercise": "Escreva a função carregarProduto(id) que busca https://jsonplaceholder.typicode.com/posts/ID e trata: 404 mostra 'Produto não encontrado', outro erro HTTP mostra 'Erro do servidor (código)', falha de rede mostra 'Sem conexão'. No sucesso, exibe o título do post.",
"solution_code": """// HTML: <p id="produto"></p>
const produtoEl = document.querySelector("#produto");

async function carregarProduto(id) {
  let resposta;
  try {
    resposta = await fetch(`https://jsonplaceholder.typicode.com/posts/${id}`);
  } catch {
    produtoEl.textContent = "Sem conexão.";
    return;
  }
  if (resposta.status === 404) {
    produtoEl.textContent = "Produto não encontrado.";
    return;
  }
  if (!resposta.ok) {
    produtoEl.textContent = `Erro do servidor (${resposta.status}).`;
    return;
  }
  const post = await resposta.json();
  produtoEl.textContent = post.title;
}
carregarProduto(1);
""",
"solution_explanation": "Cada desfecho tem seu caminho: o catch cuida do transporte, o 404 ganha mensagem própria, outros status mostram o código e o sucesso exibe o título. Você acertou se trocar o id para 9999 mostra 'não encontrado' e desligar a rede mostra 'sem conexão'.",
"challenge": "Crie uma função com até três tentativas para erros 5xx e de rede, esperando 500 milissegundos, depois 1000, entre elas, e desistindo com mensagem final se todas falharem.",
"common_error": "Tratar todo erro com a mesma mensagem genérica — ou pior, nenhum tratamento, deixando a tela eternamente em 'Carregando...'. Outro erro é chamar resposta.json() duas vezes no mesmo corpo, o que lança exceção porque o corpo só pode ser lido uma vez; guarde o resultado numa variável. E lembre: status 200 com sinal de erro no JSON, como no ViaCEP, exige ler a documentação da API.",
"quiz": [
{"question": "Qual erro faz o fetch rejeitar a promise?", "answer": "Falha de rede.", "explanation": "Erros 4xx e 5xx resolvem normalmente, com resposta.ok falso."},
{"question": "O que um status 422 geralmente significa?", "answer": "Dados recusados na validação.", "explanation": "O corpo costuma trazer as mensagens por campo para exibir no formulário."},
{"question": "Quando tentar de novo automaticamente?", "answer": "Em falhas passageiras: rede e 5xx.", "explanation": "Repetir 4xx só repete o mesmo erro; use espera crescente e limite."},
],
"summary": "Você aprendeu a separar falha de rede, erros 4xx e 5xx, ler mensagens do corpo da resposta e traduzir tudo em orientações humanas. Também viu que ok não garante dado válido e que repetições automáticas têm hora certa.",
"next_bridge": "E quando a resposta demora demais, ou o usuário já mudou de ideia? Na próxima aula, o AbortController cancela requisições em andamento e impõe prazos máximos de espera.",
},
{
"number": 70,
"title": "Cancelando requisições: AbortController",
"objective": "Ao final, você saberá cancelar requisições com AbortController, impor tempo limite às buscas e evitar que respostas atrasadas sobrescrevam resultados mais novos. É o controle fino que buscas instantâneas e telas rápidas exigem.",
"explanation": [
"Nem toda requisição merece chegar ao fim: a pessoa digitou outra letra na busca, trocou de página, clicou em cancelar. O AbortController é o controle remoto dessas operações: você cria um controlador, passa controlador.signal nas opções do fetch e, quando quiser interromper, chama controlador.abort(). A promise do fetch rejeita com um erro de nome AbortError, que você reconhece e trata em silêncio — cancelar de propósito não é falha para mostrar ao usuário.",
"O uso mais valioso é o tempo limite: combine o controlador com um setTimeout que chama abort após, por exemplo, oito segundos. Se a resposta chegar antes, cancele o temporizador; se estourar, a requisição é interrompida e você mostra 'demorou demais, tente de novo' em vez de deixar o spinner girando para sempre. Navegadores modernos até oferecem AbortSignal.timeout(ms) pronto, mas montar com controlador ensina o mecanismo e funciona em qualquer ambiente.",
"Outro cenário clássico é a corrida de respostas: numa busca que dispara a cada tecla, a resposta da letra anterior pode chegar depois da mais recente e sobrescrever a tela com dado velho. Cancelar a requisição anterior ao disparar a nova resolve na raiz. Quando cancelar não é possível, a alternativa é numerar as buscas e só exibir a resposta cujo número for o último disparado. As duas técnicas aparecem em qualquer campo de busca profissional.",
"O mesmo sinal serve para outros ouvintes: addEventListener aceita { signal } e remove o ouvinte automaticamente quando o controlador aborta, o que facilita desligar vários ouvintes de um componente de uma vez. E um controlador pode ser reutilizado para cancelar um grupo inteiro de requisições relacionadas — todas que receberam o mesmo signal param juntas com um único abort.",
],
"code": """// HTML: <button id="buscar">Buscar</button>
//       <button id="cancelar">Cancelar</button><p id="saida"></p>
const saida = document.querySelector("#saida");
let controlador = null;

document.querySelector("#buscar").addEventListener("click", async () => {
  controlador = new AbortController();
  saida.textContent = "Buscando...";
  try {
    const resposta = await fetch("https://jsonplaceholder.typicode.com/posts", {
      signal: controlador.signal,
    });
    const posts = await resposta.json();
    saida.textContent = `${posts.length} posts recebidos.`;
  } catch (erro) {
    if (erro.name === "AbortError") {
      saida.textContent = "Busca cancelada.";
    } else {
      saida.textContent = "Falha na busca.";
      console.error(erro);
    }
  }
});

document.querySelector("#cancelar").addEventListener("click", () => {
  if (controlador) controlador.abort();
});
""",
"code_explanation": [
"`controlador = new AbortController()` — cria um controlador novo para cada busca disparada.",
"`signal: controlador.signal` — entrega ao fetch o 'fio' pelo qual o cancelamento chega.",
"`controlador.abort()` — interrompe a requisição em andamento ao clicar em Cancelar.",
"`erro.name === \"AbortError\"` — distingue cancelamento intencional de falha de verdade.",
"Sem essa distinção, cancelar mostraria mensagem de erro assustadora sem motivo.",
],
"example2_title": "Aplicando num prazo máximo para a cotação",
"example2_context": "A cotação do dólar precisa responder em até cinco segundos; passando disso, a página avisa e oferece tentar de novo, em vez de esperar indefinidamente.",
"code2": """// HTML: <p id="cotacao">Buscando...</p>
const cotacaoEl = document.querySelector("#cotacao");

async function buscarComPrazo(url, prazoMs) {
  const controlador = new AbortController();
  const idPrazo = setTimeout(() => controlador.abort(), prazoMs);
  try {
    const resposta = await fetch(url, { signal: controlador.signal });
    if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
    return await resposta.json();
  } finally {
    clearTimeout(idPrazo);
  }
}

buscarComPrazo("https://economia.awesomeapi.com.br/json/last/USD-BRL", 5000)
  .then((dados) => {
    cotacaoEl.textContent = `Dólar: R$ ${Number(dados.USDBRL.bid).toFixed(2)}`;
  })
  .catch((erro) => {
    cotacaoEl.textContent =
      erro.name === "AbortError"
        ? "A cotação demorou demais. Recarregue para tentar de novo."
        : "Cotação indisponível no momento.";
  });
""",
"example2_explanation": "A função buscarComPrazo encapsula o padrão: agenda o abort, dispara o fetch com o sinal e limpa o temporizador no finally, chegue a resposta ou não. Quem chama só distingue o AbortError para mostrar a mensagem de prazo estourado — e a função serve para qualquer URL e qualquer limite.",
"hands_on": [
"Crie aula70.html com os botões Buscar e Cancelar e tente cancelar durante o carregamento.",
"Na aba Rede, limite a velocidade para 'Slow 3G' e veja o cancelamento ficar fácil de testar.",
"Implemente buscarComPrazo com prazo de um milissegundo e confirme a mensagem de demora.",
"Dispare duas buscas seguidas cancelando a primeira e observe apenas a segunda concluir.",
"Use o mesmo signal em dois fetch simultâneos e cancele os dois com um único abort.",
"Registre um ouvinte com { signal } e confirme que ele para de responder após o abort.",
],
"exercise": "Crie um campo de busca de usuários que, a cada digitação, cancela a requisição anterior antes de disparar a nova para https://jsonplaceholder.typicode.com/users?q=TERMO, exibindo os nomes encontrados e ignorando AbortErrors em silêncio.",
"solution_code": """// HTML: <input id="busca" placeholder="Buscar usuário">
//       <ul id="resultados"></ul>
const campo = document.querySelector("#busca");
const resultados = document.querySelector("#resultados");
let controlador = null;

campo.addEventListener("input", async () => {
  if (controlador) controlador.abort();
  controlador = new AbortController();
  const termo = campo.value.trim();
  if (!termo) {
    resultados.replaceChildren();
    return;
  }
  try {
    const resposta = await fetch(
      `https://jsonplaceholder.typicode.com/users?q=${encodeURIComponent(termo)}`,
      { signal: controlador.signal }
    );
    const usuarios = await resposta.json();
    resultados.replaceChildren();
    usuarios.forEach((usuario) => {
      const item = document.createElement("li");
      item.textContent = usuario.name;
      resultados.append(item);
    });
  } catch (erro) {
    if (erro.name !== "AbortError") console.error(erro);
  }
});
""",
"solution_explanation": "Cada tecla aborta a busca anterior antes de criar um controlador novo, então só a requisição mais recente pode pintar a tela — nada de resposta velha sobrescrevendo a nova. Você acertou se digitar rápido não gera erros no console nem resultados trocados.",
"challenge": "Combine prazo e cancelamento manual numa função buscarJSON(url, { prazo }) reutilizável, e use-a em duas telas diferentes da mesma página.",
"common_error": "Tratar o AbortError como falha e mostrar 'erro na busca' quando foi o próprio código que cancelou — sempre verifique erro.name antes de alarmar o usuário. Outro erro é reutilizar um controlador já abortado numa nova requisição: o sinal nasce cancelado e o fetch rejeita na hora; crie um controlador novo para cada operação. E não esqueça de limpar o temporizador do prazo no finally.",
"quiz": [
{"question": "Como se cancela um fetch em andamento?", "answer": "controlador.abort(), com o signal passado ao fetch.", "explanation": "A promise rejeita com um erro de nome AbortError."},
{"question": "Por que ignorar o AbortError na interface?", "answer": "Porque cancelar foi intencional.", "explanation": "Mostrar erro assustaria o usuário por uma ação do próprio código."},
{"question": "Que problema o cancelamento resolve em buscas por tecla?", "answer": "Respostas velhas sobrescrevendo as novas.", "explanation": "Abortar a busca anterior garante que só a última pinte a tela."},
],
"summary": "Você aprendeu a cancelar requisições com AbortController, impor prazos com temporizador e evitar corridas de respostas em buscas instantâneas. O AbortError tratado em silêncio completa o padrão profissional.",
"next_bridge": "Cancelar é uma defesa; não disparar à toa é outra. Na próxima aula, debounce e throttle controlam a frequência de eventos como digitação e rolagem, poupando rede e processamento.",
},
{
"number": 71,
"title": "Debounce e throttle",
"objective": "Ao final, você saberá aplicar debounce para esperar a pausa do usuário e throttle para limitar a frequência de execução, escolhendo a técnica certa para digitação, rolagem e redimensionamento. Suas páginas ficarão leves sem perder responsividade.",
"explanation": [
"Alguns eventos disparam em rajada: cada tecla num campo, dezenas de eventos de rolagem por segundo, o arrastar contínuo da janela. Reagir a todos com trabalho pesado — buscar na API, recalcular layout — desperdiça rede e processamento e pode travar a interface. Debounce e throttle são as duas válvulas clássicas para esse fluxo, e confundi-las é comum: elas resolvem problemas parecidos com estratégias opostas.",
"O debounce espera o silêncio: cada novo evento reinicia um temporizador, e a função só roda quando o usuário faz uma pausa do tamanho definido, como 300 milissegundos após a última tecla. É a escolha certa para busca enquanto digita, validação de nome de usuário e salvamento automático de rascunho — situações em que só o estado final interessa e disparos intermediários são desperdício. Você já usou a mecânica na aula de temporizadores, ao reiniciar o prazo do aviso de 'salvo'.",
"O throttle limita o ritmo: a função roda no máximo uma vez a cada intervalo, como um porteiro que deixa passar um por vez. Durante uma rolagem longa, ele garante atualizações regulares — mostrar o progresso de leitura, verificar se chegou perto do fim para carregar mais itens — sem executar centenas de vezes. Se só o fim importasse, seria debounce; como o acompanhamento contínuo importa, é throttle.",
"Implementar os dois na mão é curto e instrutivo: debounce guarda o id do temporizador e o limpa a cada chamada; throttle guarda o instante da última execução e ignora chamadas dentro da janela. Em projetos reais, bibliotecas como Lodash oferecem versões refinadas, com opções de executar na borda inicial ou final. Mas entender a mecânica evita o erro de aplicar debounce onde a resposta precisa ser imediata, como num botão de emergência ou num jogo.",
],
"code": """// HTML: <input id="busca" placeholder="Buscar produtos">
//       <p id="saida"></p>
const campo = document.querySelector("#busca");
const saida = document.querySelector("#saida");

function debounce(funcao, espera) {
  let idTemporizador = null;
  return function (...argumentos) {
    clearTimeout(idTemporizador);
    idTemporizador = setTimeout(() => funcao(...argumentos), espera);
  };
}

const buscar = debounce((termo) => {
  saida.textContent = termo
    ? `Buscando por "${termo}"...`
    : "Digite para buscar.";
}, 300);

campo.addEventListener("input", () => buscar(campo.value.trim()));
""",
"code_explanation": [
"`function debounce(funcao, espera)` — recebe a função original e devolve uma versão 'paciente' dela.",
"`clearTimeout(idTemporizador)` — cada tecla cancela a execução agendada anterior.",
"`setTimeout(() => funcao(...argumentos), espera)` — só roda após 300 ms de silêncio, com os últimos argumentos.",
"`const buscar = debounce(...)` — a busca de verdade só acontece quando a digitação pausa.",
"O ouvinte de input continua disparando a cada tecla, mas o trabalho pesado espera a pausa.",
],
"example2_title": "Aplicando numa barra de progresso de leitura",
"example2_context": "Num artigo longo, uma barra no topo mostra quanto já foi lido. O evento de rolagem dispara sem parar, mas atualizar a barra dez vezes por segundo já basta para parecer suave.",
"code2": """// HTML: <div id="progresso"></div> (barra fixa no topo, largura em %)
const barra = document.querySelector("#progresso");

function throttle(funcao, intervalo) {
  let ultimaExecucao = 0;
  return function (...argumentos) {
    const agora = Date.now();
    if (agora - ultimaExecucao >= intervalo) {
      ultimaExecucao = agora;
      funcao(...argumentos);
    }
  };
}

const atualizarBarra = throttle(() => {
  const rolado = window.scrollY;
  const total = document.body.scrollHeight - window.innerHeight;
  const porcentagem = total > 0 ? (rolado / total) * 100 : 0;
  barra.style.width = `${porcentagem}%`;
}, 100);

window.addEventListener("scroll", atualizarBarra);
""",
"example2_explanation": "O throttle deixa a atualização passar no máximo a cada 100 milissegundos, mesmo que a rolagem dispare dezenas de eventos nesse período. A barra continua acompanhando a leitura de forma fluida, e o navegador economiza recálculos de layout — exatamente o equilíbrio que a técnica promete.",
"hands_on": [
"Crie aula71.html com o campo de busca e o debounce de 300 milissegundos; digite rápido e observe.",
"Aumente a espera para um segundo e sinta a diferença; depois reduza para 150 e compare.",
"Conte no console quantas vezes a função de busca roda ao digitar uma palavra inteira.",
"Adicione a barra de progresso com throttle e role a página observando a suavidade.",
"Troque o throttle por debounce na barra e perceba que ela só atualiza ao parar de rolar.",
"Aplique debounce ao salvamento de um rascunho no localStorage, salvando só nas pausas.",
],
"exercise": "Crie um campo de nome de usuário que, com debounce de 500 milissegundos após a pausa, simula a verificação de disponibilidade (nomes com menos de 4 letras são inválidos; 'admin' está em uso; os demais estão livres) e mostra o resultado num parágrafo.",
"solution_code": """// HTML: <input id="usuario" placeholder="Nome de usuário">
//       <p id="disponibilidade"></p>
const campo = document.querySelector("#usuario");
const saida = document.querySelector("#disponibilidade");

function debounce(funcao, espera) {
  let id = null;
  return function (...argumentos) {
    clearTimeout(id);
    id = setTimeout(() => funcao(...argumentos), espera);
  };
}

const verificar = debounce((nome) => {
  if (nome.length < 4) {
    saida.textContent = "Use pelo menos 4 letras.";
  } else if (nome.toLowerCase() === "admin") {
    saida.textContent = "Esse nome já está em uso.";
  } else {
    saida.textContent = `"${nome}" está disponível!`;
  }
}, 500);

campo.addEventListener("input", () => {
  saida.textContent = "Verificando...";
  verificar(campo.value.trim());
});
""",
"solution_explanation": "A verificação só roda após meio segundo de pausa, mas o 'Verificando...' aparece na hora, dando retorno imediato sem gastar a consulta. Você acertou se digitar rápido gera uma única verificação, com o nome final, e as três mensagens aparecem nos casos certos.",
"challenge": "Combine as técnicas numa busca completa: debounce de 300 milissegundos para disparar, AbortController para cancelar a busca anterior e um indicador de carregamento que some ao concluir.",
"common_error": "Aplicar debounce onde a resposta precisa acompanhar o movimento — como numa barra de progresso ou num arrastar — e a interface parecer travada até o usuário parar. O erro inverso é usar throttle numa busca por tecla e disparar consultas para textos intermediários que ninguém quer. Pergunte-se: interessa só o estado final (debounce) ou o acompanhamento contínuo (throttle)?",
"quiz": [
{"question": "O que o debounce faz a cada novo evento?", "answer": "Reinicia o temporizador da execução.", "explanation": "A função só roda após a pausa definida sem novos eventos."},
{"question": "Quando o throttle é a escolha certa?", "answer": "Quando o acompanhamento contínuo importa.", "explanation": "Rolagem e redimensionamento pedem atualizações regulares, não só finais."},
{"question": "Qual técnica para busca enquanto digita?", "answer": "Debounce.", "explanation": "Só o texto final interessa; consultas intermediárias são desperdício."},
],
"summary": "Você aprendeu a domar eventos em rajada: debounce espera a pausa e executa uma vez com o estado final; throttle limita o ritmo mantendo atualizações regulares. Implementar os dois na mão deixou a mecânica transparente.",
"next_bridge": "Seu código cresceu e um arquivo só já não basta. Na próxima aula, módulos com import e export organizam o projeto em arquivos que compartilham apenas o que devem.",
},
{
"number": 72,
"title": "Módulos: import e export",
"objective": "Ao final, você saberá dividir o JavaScript em módulos, exportar funções e valores com export, importar com import e usar exportações nomeadas e padrão. Seu projeto ganha organização, reuso e escopos isolados por arquivo.",
"explanation": [
"Quando o projeto cresce, um único arquivo de script vira um emaranhado: tudo no escopo global, nomes colidindo, difícil saber o que depende do quê. Módulos resolvem isso dividindo o código em arquivos, cada um com seu escopo próprio — variáveis declaradas num módulo não vazam para os outros. Um módulo só expõe o que declara com export, e outro só usa o que pede com import. Essa fronteira explícita é o que permite equipes e projetos grandes respirarem.",
"Há duas formas de exportar. A nomeada exporta vários itens com seus nomes: export function formatarPreco() {} e export const TAXA = 0.1; quem importa usa chaves com os mesmos nomes: import { formatarPreco, TAXA } from './utilidades.js'. A padrão exporta um item principal por arquivo: export default function criarCard() {}; quem importa escolhe o nome: import criarCard from './card.js'. Convenção comum: padrão para a peça central do arquivo, nomeadas para utilidades e constantes.",
"No HTML, módulos são carregados com <script type=\"module\" src=\"principal.js\"></script>. Esse tipo muda comportamentos importantes: o script é adiado automaticamente até o documento ser analisado, roda em modo estrito e cada arquivo é baixado uma única vez, mesmo se importado por vários. Caminhos relativos precisam da extensão .js no navegador: './utilidades.js', e não apenas './utilidades' — detalhe que derruba muito iniciante vindo de tutoriais de empacotadores.",
"Um cuidado prático: módulos não funcionam abrindo o arquivo direto pelo file://, por causa das regras de origem; é preciso um servidor local simples, como a extensão Live Server ou npx serve. Em compensação, você ganha organização de verdade: um arquivo para a API, outro para a interface, outro para utilidades, cada um testável e reutilizável. É a estrutura que todo projeto profissional usa, e o passo natural depois de dominar DOM, eventos e fetch.",
],
"code": """// arquivo: utilidades.js
export function formatarPreco(valor) {
  return valor.toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL",
  });
}

export const TAXA_ENTREGA = 7.9;

// arquivo: principal.js
// import { formatarPreco, TAXA_ENTREGA } from "./utilidades.js";
console.log(formatarPreco(49.9 + TAXA_ENTREGA));
""",
"code_explanation": [
"`export function formatarPreco` — exportação nomeada: a função fica disponível para quem importar pelo nome.",
"`export const TAXA_ENTREGA` — constantes também são exportadas e compartilhadas sem duplicação.",
"`import { formatarPreco, TAXA_ENTREGA } from \"./utilidades.js\"` — importa exatamente os nomes pedidos, com extensão.",
"O comentário mostra o import no arquivo principal, que no HTML entra com type=\"module\".",
"Cada arquivo tem escopo próprio: nada vaza para o global sem export explícito.",
],
"example2_title": "Aplicando na organização de uma lojinha",
"example2_context": "A lojinha separa responsabilidades: api.js conversa com o servidor, carrinho.js guarda os itens e principal.js monta a tela usando os dois, sem misturar tudo num arquivo só.",
"code2": """// arquivo: api.js
export async function buscarProdutos() {
  const resposta = await fetch("https://jsonplaceholder.typicode.com/posts?_limit=5");
  if (!resposta.ok) throw new Error(`HTTP ${resposta.status}`);
  return resposta.json();
}

// arquivo: carrinho.js
const itens = [];
export function adicionar(item) {
  itens.push(item);
}
export function totalItens() {
  return itens.length;
}

// arquivo: principal.js
// import { buscarProdutos } from "./api.js";
// import { adicionar, totalItens } from "./carrinho.js";
async function iniciar() {
  const produtos = await buscarProdutos();
  console.log(`${produtos.length} produtos carregados`);
  adicionar(produtos[0]);
  console.log(`Carrinho com ${totalItens()} item(ns)`);
}
iniciar();
""",
"example2_explanation": "Cada arquivo guarda seu estado e expõe só o necessário: o array de itens do carrinho é privado ao módulo, acessível apenas pelas funções exportadas — um encapsulamento natural. O principal orquestra sem saber detalhes internos, e trocar a API amanhã mexe num arquivo só.",
"hands_on": [
"Crie uma pasta projeto com utilidades.js e principal.js, servindo por um servidor local simples.",
"Exporte formatarPreco e TAXA_ENTREGA de utilidades e importe no principal, exibindo um preço.",
"No HTML, carregue o principal com script type=\"module\" e confirme o funcionamento no navegador.",
"Tente importar sem a extensão .js e veja o erro; corrija e anote a lição.",
"Crie um módulo com export default e importe-o com um nome escolhido por você.",
"Declare uma variável sem export num módulo e tente usá-la no outro; observe o isolamento.",
],
"exercise": "Crie o módulo matematica.js exportando somar, subtrair e a constante PI_APROXIMADO. No principal.js, importe os três e mostre no console a soma, a subtração e o valor da constante. Carregue tudo com type=\"module\" num servidor local.",
"solution_code": """// arquivo: matematica.js
export function somar(a, b) {
  return a + b;
}
export function subtrair(a, b) {
  return a - b;
}
export const PI_APROXIMADO = 3.14159;

// arquivo: principal.js
// import { somar, subtrair, PI_APROXIMADO } from "./matematica.js";
console.log(somar(10, 5));
console.log(subtrair(10, 5));
console.log(PI_APROXIMADO);
""",
"solution_explanation": "As duas funções e a constante são exportações nomeadas, importadas com chaves e os mesmos nomes. Você acertou se o console mostra 15, 5 e 3.14159 servindo a página por um servidor local, com o script marcado como type=\"module\".",
"challenge": "Reorganize um projeto anterior seu — por exemplo, a lista de tarefas — em três módulos: armazenamento.js (localStorage), interface.js (renderização) e principal.js (eventos), sem mudar o comportamento.",
"common_error": "Abrir o HTML pelo file:// e ver o módulo falhar silenciosamente no console com erro de CORS: módulos exigem servidor HTTP, mesmo local. Outro erro é esquecer a extensão .js no caminho do import, ou importar um nome que o módulo não exporta — a mensagem de erro cita o nome, leia-a com calma. E export default é um por arquivo; tentar dois gera erro de sintaxe.",
"quiz": [
{"question": "Como o HTML carrega um módulo?", "answer": "Com script type=\"module\".", "explanation": "Ele é adiado automaticamente e roda em modo estrito, com escopo próprio."},
{"question": "Diferença entre export nomeado e padrão?", "answer": "Nomeado: vários, com nome fixo. Padrão: um por arquivo.", "explanation": "No padrão, quem importa escolhe o nome; no nomeado, usa chaves e o nome original."},
{"question": "Por que módulos não rodam via file://?", "answer": "Regras de origem bloqueiam a leitura.", "explanation": "Use um servidor local simples durante o desenvolvimento."},
],
"summary": "Você aprendeu a organizar o código em módulos com escopos isolados, exportações nomeadas e padrão, e imports com caminho e extensão corretos. Projetos grandes ficam navegáveis, reutilizáveis e testáveis.",
"next_bridge": "Com o código organizado, é hora de modelar melhor os dados. Na próxima aula, classes e construtores criam moldes para objetos com comportamento próprio, como produtos, usuários e tarefas.",
},
{
"number": 73,
"title": "Classes e construtores",
"objective": "Ao final, você saberá declarar classes com constructor e métodos, criar instâncias com new e entender como this aponta para cada objeto. Você modelará entidades do seu projeto com dados e comportamento juntos, de forma reutilizável.",
"explanation": [
"Objetos literais funcionam bem para dados únicos, mas quando você precisa de muitos objetos parecidos — produtos, tarefas, usuários — cada um com os mesmos campos e comportamentos, copiar e colar vira fonte de erro. Uma classe é o molde: ela descreve quais propriedades cada instância terá e quais métodos poderá executar. Com new Produto('Teclado', 199.9), você fabrica uma instância nova, com seus próprios valores, a partir do mesmo molde.",
"O método especial constructor roda automaticamente na criação e recebe os argumentos do new; dentro dele, this aponta para a instância recém-nascida, e é com this.nome = nome que você grava os dados nela. Os demais métodos declarados na classe são compartilhados por todas as instâncias — não ocupam memória repetida — e acessam os dados do objeto certo também via this. Esquecer o this e usar só nome dentro de um método é o erro clássico: você lê o parâmetro ou uma variável qualquer, não a propriedade do objeto.",
"Classes em JavaScript são uma sintaxe mais legível sobre o sistema de protótipos que sempre existiu na linguagem. Na prática, isso significa que métodos moram no protótipo da classe e instâncias os herdam, e que instanceof verifica se um objeto nasceu de determinada classe. Você não precisa dominar protótipos agora, mas saber que a classe é uma fachada amigável evita surpresas ao ler código antigo baseado em funções construtoras.",
"Modelar bem é metade do trabalho: a classe deve guardar os dados que fazem sentido juntos e oferecer métodos que operam sobre eles, como um produto que sabe calcular seu preço com desconto ou uma tarefa que sabe se marcar como concluída. Se um método não usa this para nada, talvez ele seja uma função utilitária comum, fora da classe. E nem tudo precisa virar classe: objetos simples e funções resolvem muito; classes brilham quando há muitas instâncias com comportamento compartilhado.",
],
"code": """class Produto {
  constructor(nome, preco) {
    this.nome = nome;
    this.preco = preco;
    this.estoque = 0;
  }

  precoComDesconto(porcentagem) {
    return this.preco * (1 - porcentagem / 100);
  }

  adicionarEstoque(quantidade) {
    this.estoque += quantidade;
    return this.estoque;
  }

  descricao() {
    return `${this.nome} — R$ ${this.preco.toFixed(2)} (${this.estoque} em estoque)`;
  }
}

const teclado = new Produto("Teclado mecânico", 349.9);
teclado.adicionarEstoque(12);
console.log(teclado.descricao());
console.log(teclado.precoComDesconto(10).toFixed(2));
console.log(teclado instanceof Produto);
""",
"code_explanation": [
"`class Produto` — declara o molde; por convenção, nomes de classes começam com letra maiúscula.",
"`constructor(nome, preco)` — roda no new e grava os dados iniciais na instância via this.",
"`this.estoque = 0` — propriedades podem nascer com valor padrão, sem vir de parâmetro.",
"`precoComDesconto(porcentagem)` — método compartilhado que lê this.preco da instância que o chamou.",
"`new Produto(...)` — fabrica a instância; instanceof confirma de qual molde ela nasceu.",
],
"example2_title": "Aplicando nas tarefas de um quadro de equipe",
"example2_context": "Cada tarefa do quadro tem título, responsável e estado. Modelar como classe garante que todas nasçam completas e saibam se concluir e se descrever do mesmo jeito.",
"code2": """class Tarefa {
  constructor(titulo, responsavel) {
    this.titulo = titulo;
    this.responsavel = responsavel;
    this.concluida = false;
    this.criadaEm = new Date();
  }

  concluir() {
    this.concluida = true;
  }

  rotulo() {
    const marca = this.concluida ? "[x]" : "[ ]";
    return `${marca} ${this.titulo} (${this.responsavel})`;
  }
}

const tarefas = [
  new Tarefa("Revisar o relatório", "Marina"),
  new Tarefa("Enviar a proposta", "Carlos"),
];
tarefas[0].concluir();
tarefas.forEach((tarefa) => console.log(tarefa.rotulo()));
""",
"example2_explanation": "O construtor garante o estado inicial coerente — toda tarefa nasce não concluída e com data de criação — e os métodos concentram as regras de exibição e conclusão. Um array de instâncias se comporta como qualquer array, pronto para filter, map e renderização na tela.",
"hands_on": [
"Crie aula73.html com a classe Produto e duas instâncias diferentes; compare as descrições.",
"Altere o estoque de uma instância e confirme que a outra não é afetada.",
"Adicione um método aplicarDesconto que muda o próprio preco, em vez de só calcular.",
"Esqueça o new ao criar uma instância e leia o erro; depois corrija e anote a mensagem.",
"Teste instanceof com a classe certa e com outra qualquer, observando true e false.",
"Guarde instâncias num array e use filter para listar só as com estoque maior que zero.",
],
"exercise": "Crie a classe ContaBancaria com titular e saldo inicial, métodos depositar(valor), sacar(valor) que recusa saque maior que o saldo devolvendo false, e extrato() que devolve uma frase com titular e saldo formatado. Teste depósitos e um saque impossível.",
"solution_code": """class ContaBancaria {
  constructor(titular, saldoInicial = 0) {
    this.titular = titular;
    this.saldo = saldoInicial;
  }

  depositar(valor) {
    if (valor <= 0) return false;
    this.saldo += valor;
    return true;
  }

  sacar(valor) {
    if (valor <= 0 || valor > this.saldo) return false;
    this.saldo -= valor;
    return true;
  }

  extrato() {
    const saldo = this.saldo.toLocaleString("pt-BR", {
      style: "currency",
      currency: "BRL",
    });
    return `${this.titular}: saldo de ${saldo}`;
  }
}

const conta = new ContaBancaria("Luana", 500);
conta.depositar(200);
console.log(conta.sacar(1000)); // false
console.log(conta.extrato());
""",
"solution_explanation": "O construtor define o estado, depositar e sacar protegem as regras — valores positivos e saldo suficiente — e extrato formata a exibição. Você acertou se o saque de mil é recusado sem alterar o saldo e o extrato mostra setecentos reais formatados.",
"challenge": "Adicione à conta um histórico de movimentações: cada depósito e saque registra uma frase com data, e um método historico() devolve a lista completa para exibição.",
"common_error": "Esquecer o new e chamar a classe como função comum, o que lança erro imediato — classes só nascem com new. Outro erro é esquecer o this dentro dos métodos, lendo variáveis soltas em vez das propriedades da instância, com resultados undefined misteriosos. E há quem declare métodos com vírgulas entre eles, como num objeto literal; dentro da classe, métodos se separam apenas por quebra de linha.",
"quiz": [
{"question": "Para que serve o constructor?", "answer": "Inicializar a instância no momento do new.", "explanation": "Ele recebe os argumentos e grava os dados iniciais via this."},
{"question": "O que this representa dentro de um método?", "answer": "A instância que chamou o método.", "explanation": "É assim que o mesmo método opera sobre dados diferentes em cada objeto."},
{"question": "Os métodos são copiados para cada instância?", "answer": "Não; são compartilhados pelo protótipo.", "explanation": "Cada instância guarda seus dados; o comportamento mora na classe."},
],
"summary": "Você aprendeu a modelar entidades com classes: constructor inicializa, métodos compartilham comportamento e this liga cada chamada à instância certa. Produtos, tarefas e contas ganham molde único e regras concentradas.",
"next_bridge": "Moldes podem herdar de outros moldes: um produto digital é um produto, com algo a mais. Na próxima aula, extends e super criam hierarquias sem repetir código.",
},
{
"number": 74,
"title": "Herança com extends e super",
"objective": "Ao final, você saberá criar subclasses com extends, chamar o construtor da classe mãe com super e sobrescrever métodos reaproveitando o comportamento original. Você montará hierarquias enxutas, sem duplicar código entre classes parecidas.",
"explanation": [
"Quando duas classes compartilham quase tudo — um funcionário e um gerente, um produto físico e um digital —, repetir os campos e métodos comuns em ambas é convite a inconsistência. A herança resolve: a subclasse declara extends ClasseMae e herda propriedades e métodos dela, adicionando só o que a diferencia. O gerente é um funcionário com equipe e bônus; o produto digital é um produto com link de download em vez de frete. A relação 'é um' é o teste mental para saber se herança cabe.",
"O construtor da subclasse tem uma obrigação: chamar super(...) antes de usar this, passando os dados que a classe mãe espera inicializar. O super executa o construtor da mãe na instância que está nascendo; só depois você grava os campos próprios da filha. Inverter essa ordem — tocar em this antes do super — lança erro, porque o objeto ainda não foi devidamente construído pela mãe. Pense na fundação: primeiro a base, depois o andar de cima.",
"Sobrescrever métodos é o outro poder: a subclasse declara um método com o mesmo nome e ele passa a valer para suas instâncias, substituindo o da mãe. Dentro dele, super.metodo() chama a versão original, permitindo estender em vez de reescrever — por exemplo, a descrição do produto digital aproveita a descrição comum e acrescenta 'entrega imediata'. Esse reaproveitamento mantém a regra num lugar só: mudou a mãe, as filhas acompanham.",
"Herança pede moderação: hierarquias profundas e rígidas viram labirinto, e nem toda relação é 'é um' — um carrinho tem produtos, mas não é um produto; isso é composição, guardar objetos dentro de objetos, geralmente mais flexível. Use herança para especializações claras e rasas, um ou dois níveis, e prefira compor o restante. O instanceof continua funcionando na hierarquia: uma instância da filha também é instância da mãe.",
],
"code": """class Produto {
  constructor(nome, preco) {
    this.nome = nome;
    this.preco = preco;
  }

  descricao() {
    return `${this.nome} — R$ ${this.preco.toFixed(2)}`;
  }
}

class ProdutoDigital extends Produto {
  constructor(nome, preco, linkDownload) {
    super(nome, preco);
    this.linkDownload = linkDownload;
  }

  descricao() {
    return `${super.descricao()} (entrega imediata)`;
  }
}

const ebook = new ProdutoDigital("E-book de JavaScript", 39.9, "/baixar/ebook");
console.log(ebook.descricao());
console.log(ebook instanceof Produto);
console.log(ebook instanceof ProdutoDigital);
""",
"code_explanation": [
"`class ProdutoDigital extends Produto` — a filha herda nome, preco e os métodos da mãe.",
"`super(nome, preco)` — chama o construtor da mãe antes de qualquer uso de this na filha.",
"`this.linkDownload = linkDownload` — campo próprio da especialização, gravado após o super.",
"`super.descricao()` — reaproveita a descrição original e acrescenta o toque digital.",
"`instanceof` confirma a dupla identidade: é ProdutoDigital e também é Produto.",
],
"example2_title": "Aplicando nos funcionários de uma clínica",
"example2_context": "A clínica tem funcionários comuns e médicos: todos têm nome e salário, mas médicos têm especialidade e um adicional. A herança evita repetir a base em cada tipo.",
"code2": """class Funcionario {
  constructor(nome, salario) {
    this.nome = nome;
    this.salario = salario;
  }

  pagamentoMensal() {
    return this.salario;
  }

  cracha() {
    return `${this.nome} — R$ ${this.pagamentoMensal().toFixed(2)}`;
  }
}

class Medico extends Funcionario {
  constructor(nome, salario, especialidade) {
    super(nome, salario);
    this.especialidade = especialidade;
  }

  pagamentoMensal() {
    return this.salario * 1.2;
  }

  cracha() {
    return `${super.cracha()} — ${this.especialidade}`;
  }
}

const equipe = [
  new Funcionario("Ana da recepção", 2800),
  new Medico("Dr. Paulo", 12000, "Cardiologia"),
];
equipe.forEach((pessoa) => console.log(pessoa.cracha()));
""",
"example2_explanation": "O método cracha da mãe chama pagamentoMensal, e cada instância usa a sua versão: o médico recebe o adicional de vinte por cento sem a mãe saber disso. Esse polimorfismo — mesmo chamado, comportamento conforme o objeto — permite tratar a equipe inteira numa lista única.",
"hands_on": [
"Crie aula74.html com Produto e ProdutoDigital e compare as descrições das duas instâncias.",
"Tente usar this antes do super no construtor da filha e leia o erro; depois corrija a ordem.",
"Crie ProdutoFisico com peso e um método frete estimado, reaproveitando a descrição da mãe.",
"Monte um array misto de produtos e exiba as descrições com um único forEach.",
"Teste instanceof nos dois sentidos: filha como mãe (true) e mãe como filha (false).",
"Sobrescreva um método sem chamar super e observe o comportamento original desaparecer.",
],
"exercise": "Crie a classe Veiculo com marca e ano e método descricao(). Depois, Carro extends Veiculo adicionando portas, e Moto extends Veiculo adicionando cilindradas; cada uma sobrescreve descricao() reaproveitando a da mãe com super. Exiba as descrições de um carro e uma moto.",
"solution_code": """class Veiculo {
  constructor(marca, ano) {
    this.marca = marca;
    this.ano = ano;
  }

  descricao() {
    return `${this.marca} (${this.ano})`;
  }
}

class Carro extends Veiculo {
  constructor(marca, ano, portas) {
    super(marca, ano);
    this.portas = portas;
  }

  descricao() {
    return `${super.descricao()} — carro de ${this.portas} portas`;
  }
}

class Moto extends Veiculo {
  constructor(marca, ano, cilindradas) {
    super(marca, ano);
    this.cilindradas = cilindradas;
  }

  descricao() {
    return `${super.descricao()} — moto de ${this.cilindradas} cc`;
  }
}

console.log(new Carro("Fiat Argo", 2023, 4).descricao());
console.log(new Moto("Honda CG", 2024, 160).descricao());
""",
"solution_explanation": "A base comum mora em Veiculo; cada filha chama super no construtor, guarda seu campo próprio e estende a descrição sem repetir a formatação da mãe. Você acertou se as duas descrições trazem marca, ano e o detalhe específico de cada veículo.",
"challenge": "Adicione à hierarquia um método idade(anoAtual) na mãe e use-o nas filhas para mostrar 'seminovo' quando o veículo tiver até três anos, sem duplicar a conta.",
"common_error": "Usar this antes de chamar super no construtor da subclasse, o que lança ReferenceError porque a instância ainda não foi construída pela mãe. Outro erro é esquecer de passar ao super os dados que a mãe espera, gerando propriedades undefined silenciosas. E há o excesso de hierarquia: se você precisa de um mapa para entender quem herda de quem, provavelmente composição resolveria melhor.",
"quiz": [
{"question": "O que extends declara?", "answer": "Que a classe herda de outra.", "explanation": "A filha recebe propriedades e métodos da mãe e adiciona os seus."},
{"question": "Por que super vem antes de this no construtor?", "answer": "A mãe precisa construir a base primeiro.", "explanation": "Usar this antes do super lança erro; a fundação vem antes do andar."},
{"question": "Para que serve super.metodo()?", "answer": "Chamar a versão original da mãe.", "explanation": "Permite estender o comportamento em vez de reescrevê-lo do zero."},
],
"summary": "Você aprendeu a especializar classes com extends, inicializar a base com super e sobrescrever métodos reaproveitando o original. Hierarquias rasas e claras eliminam duplicação sem virar labirinto.",
"next_bridge": "Falta controlar o acesso aos dados da instância: validar ao gravar e formatar ao ler. Na próxima aula, getters e setters colocam porteiros nas propriedades das suas classes.",
},
{
"number": 75,
"title": "Getters e setters",
"objective": "Ao final, você saberá criar getters e setters para interceptar a leitura e a escrita de propriedades, validando valores e calculando dados derivados. Suas classes passam a proteger o próprio estado sem mudar a forma de uso.",
"explanation": [
"Nem toda propriedade deve aceitar qualquer valor: um preço negativo, uma idade de trezentos anos ou um e-mail sem arroba são estados inválidos que, uma vez dentro do objeto, contaminam o resto do programa. Getters e setters colocam porteiros no acesso: o setter intercepta a escrita e pode validar, corrigir ou recusar; o getter intercepta a leitura e pode formatar ou calcular. Para quem usa o objeto, nada muda na sintaxe — continua produto.preco = 10 e console.log(produto.preco) —, mas por trás há uma função cuidando da fronteira.",
"A declaração usa as palavras get e set antes do nome da propriedade dentro da classe. O cuidado essencial é não guardar o valor na própria propriedade, o que causaria recursão infinita: o setter chamaria a si mesmo sem parar. Por convenção, o dado real mora numa propriedade de apoio com sublinhado, como _preco, e o par get/set com o nome público faz a mediação. Na próxima aula, campos privados com # tornam essa proteção oficial; por ora, o sublinhado sinaliza 'não mexa direto'.",
"Getters brilham para valores derivados: nomeCompleto a partir de nome e sobrenome, idade a partir da data de nascimento, total do carrinho a partir dos itens. Em vez de guardar um valor que pode dessincronizar, você calcula na leitura e ele está sempre certo. Setters brilham para normalizar: aparar espaços de um nome, converter para maiúsculas uma sigla, impedir negativos com Math.max. A regra de ouro: se um dado pode ser calculado de outros, ele deve ser getter, não campo guardado.",
"Use com equilíbrio: transformar toda propriedade em get/set sem necessidade só adiciona cerimônia. O momento certo é quando surge uma regra — validação, formatação, cálculo derivado ou reação a mudanças, como redesenhar a tela ao trocar um valor. Comece com propriedades comuns e promova a get/set quando a regra aparecer; como a sintaxe de uso não muda, ninguém que usa a classe precisa saber da promoção.",
],
"code": """class Produto {
  constructor(nome, preco) {
    this.nome = nome;
    this.preco = preco;
  }

  get preco() {
    return this._preco;
  }

  set preco(valor) {
    if (typeof valor !== "number" || valor < 0) {
      throw new Error("O preço deve ser um número maior ou igual a zero.");
    }
    this._preco = valor;
  }

  get precoFormatado() {
    return this._preco.toLocaleString("pt-BR", {
      style: "currency",
      currency: "BRL",
    });
  }
}

const livro = new Produto("JavaScript Essencial", 89.9);
console.log(livro.precoFormatado);
livro.preco = 79.9;
console.log(livro.preco);
""",
"code_explanation": [
"`get preco()` — intercepta a leitura e devolve o valor guardado em _preco.",
"`set preco(valor)` — intercepta a escrita e valida antes de gravar; preço negativo lança erro.",
"`this._preco` — propriedade de apoio onde o dado mora, evitando recursão infinita.",
"`get precoFormatado()` — valor derivado calculado na leitura, sempre sincronizado com o preço.",
"O construtor usa this.preco = preco, passando pelo setter: a validação vale desde o nascimento.",
],
"example2_title": "Aplicando no perfil de um aluno da academia",
"example2_context": "O perfil guarda nome e data de nascimento; a idade é calculada na leitura e o nome é normalizado ao gravar, sem espaços sobrando nem caixa bagunçada.",
"code2": """class Aluno {
  constructor(nome, nascimento) {
    this.nome = nome;
    this.nascimento = nascimento;
  }

  get nome() {
    return this._nome;
  }

  set nome(valor) {
    this._nome = valor.trim().replace(/\\s+/g, " ");
  }

  get idade() {
    const hoje = new Date();
    const nasc = new Date(this.nascimento);
    let anos = hoje.getFullYear() - nasc.getFullYear();
    const aniversarioPassou =
      hoje.getMonth() > nasc.getMonth() ||
      (hoje.getMonth() === nasc.getMonth() &&
        hoje.getDate() >= nasc.getDate());
    if (!aniversarioPassou) anos--;
    return anos;
  }
}

const aluno = new Aluno("  Marina   Silva ", "2000-05-10");
console.log(aluno.nome);
console.log(aluno.idade);
""",
"example2_explanation": "O setter de nome apara e colapsa espaços, então o dado entra limpo uma única vez; a idade é um getter calculado da data de nascimento, sempre correta sem ninguém precisar atualizá-la a cada aniversário. São os dois usos clássicos: normalizar na escrita, derivar na leitura.",
"hands_on": [
"Crie aula75.html com a classe Produto e tente atribuir um preço negativo; leia o erro lançado.",
"Adicione um setter de nome que recusa texto vazio e teste com espaços apenas.",
"Crie um getter dobro do preço e confirme que ele acompanha mudanças no preço original.",
"Provoque a recursão guardando em this.preco dentro do setter e veja o erro de pilha; corrija com _preco.",
"Modele um retângulo com largura e altura validadas e um getter area calculado.",
"Compare usar produto.precoFormatado com um método precoFormatado() e note a diferença de sintaxe.",
],
"exercise": "Crie a classe Termostato com temperatura interna guardada via get/set: o setter aceita apenas valores entre 10 e 35 graus, lançando erro fora disso; um getter fahrenheit devolve a conversão. Teste valores válidos e um inválido com try/catch.",
"solution_code": """class Termostato {
  constructor(temperatura) {
    this.temperatura = temperatura;
  }

  get temperatura() {
    return this._temperatura;
  }

  set temperatura(valor) {
    if (valor < 10 || valor > 35) {
      throw new Error("Temperatura fora da faixa de 10 a 35 graus.");
    }
    this._temperatura = valor;
  }

  get fahrenheit() {
    return this._temperatura * 1.8 + 32;
  }
}

const sala = new Termostato(23);
console.log(sala.temperatura, sala.fahrenheit);
try {
  sala.temperatura = 40;
} catch (erro) {
  console.log(erro.message);
}
console.log(sala.temperatura);
""",
"solution_explanation": "O setter protege a faixa válida inclusive no construtor, e o getter fahrenheit deriva a conversão sem guardar valor duplicado. Você acertou se a tentativa de 40 graus lança erro, a temperatura permanece 23 e a conversão mostra 73,4.",
"challenge": "Adicione ao Produto um setter de desconto que aceita porcentagem entre 0 e 90 e um getter precoFinal calculado a partir do preço e do desconto, sempre sincronizados.",
"common_error": "Guardar o valor na própria propriedade dentro do setter — this.preco = valor dentro de set preco — gerando recursão infinita e erro de pilha estourada. A correção é a propriedade de apoio com sublinhado, this._preco. Outro erro é definir só o getter e tentar atribuir depois: em modo estrito, isso lança erro; se a propriedade deve ser gravável, declare o par completo.",
"quiz": [
{"question": "Por que guardar o dado em _preco e não em preco?", "answer": "Para não chamar o setter recursivamente.", "explanation": "Atribuir a this.preco dentro do setter chamaria o próprio setter sem parar."},
{"question": "Quando um dado deve ser getter em vez de campo?", "answer": "Quando pode ser calculado de outros dados.", "explanation": "Calculado na leitura, ele nunca dessincroniza da fonte."},
{"question": "A sintaxe de uso muda com get/set?", "answer": "Não; continua objeto.propriedade.", "explanation": "A interceptação é transparente para quem usa a classe."},
],
"summary": "Você aprendeu a proteger propriedades com getters e setters: validar e normalizar na escrita, formatar e derivar na leitura, sem mudar a sintaxe de uso. Suas classes agora defendem o próprio estado contra valores inválidos.",
"next_bridge": "O sublinhado era só uma convenção; a linguagem tem proteção de verdade. Na próxima aula, métodos estáticos e campos privados com # fecham o ciclo de classes com encapsulamento oficial.",
},
]
