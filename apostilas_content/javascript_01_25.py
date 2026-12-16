LESSONS = [
{
"number": 1,
"title": "O que é JavaScript",
"objective": "Ao final desta aula, você saberá explicar para que serve o JavaScript em uma página, diferenciá-lo de HTML e CSS e executar suas primeiras instruções exibindo mensagens e fazendo um cálculo simples.",
"explanation": [
"JavaScript é a linguagem de programação que dá comportamento a uma página. Se o HTML organiza o conteúdo — títulos, textos, botões e imagens — e o CSS cuida da aparência — cores, tamanhos e posições —, o JavaScript decide o que acontece quando algo ocorre: um clique, uma digitação, o passar do tempo ou a chegada de uma resposta do servidor. Sem ele, a página é um documento parado; com ele, vira uma aplicação que reage, calcula, valida e atualiza informações sem precisar recarregar.",
"Pense em uma loja virtual: o HTML mostra o botão “Adicionar ao carrinho”, o CSS deixa esse botão verde e arredondado, e o JavaScript soma o preço ao total, atualiza o contador de itens e avisa se o estoque acabou. O mesmo raciocínio vale para um formulário que aponta um e-mail inválido, um carrossel de fotos que avança sozinho ou um jogo que responde às teclas. Em todos esses casos, há instruções sendo executadas em ordem, tomando decisões a partir de dados.",
"Essas instruções são escritas em texto comum e interpretadas pelo navegador, que possui um motor de JavaScript embutido — o Chrome usa o V8, por exemplo. Isso significa que você não precisa instalar nada para começar: basta abrir o console do navegador e digitar comandos. O JavaScript também roda fora do navegador, em servidores com o Node.js, mas nesta trilha o foco é o comportamento das páginas, e todos os exemplos iniciais funcionam nos dois ambientes.",
"Programar, no fundo, é escrever uma sequência precisa de passos que o computador segue sem adivinhar intenções. Por isso a pontuação importa: aspas delimitam textos, parênteses agrupam informações passadas a uma função e o ponto e vírgula encerra uma instrução. No começo, os erros serão quase sempre de digitação — uma aspa esquecida, um parêntese a menos — e aprender a lê-los faz parte do ofício. Cada aula desta trilha adiciona uma peça: guardar valores, decidir caminhos, repetir tarefas e, depois, mexer na página de verdade."
],
"code": """// Primeiras instruções em JavaScript
console.log("Olá! Eu sou o JavaScript.");
console.log("Hoje vou calcular o total de uma compra.");

let preco = 25;
let quantidade = 3;
let total = preco * quantidade;

console.log("Total da compra: R$ " + total);
// Saída esperada:
// Olá! Eu sou o JavaScript.
// Hoje vou calcular o total de uma compra.
// Total da compra: R$ 75""",
"code_explanation": [
"`// Primeiras instruções...` — linhas começadas com `//` são comentários: o computador ignora e elas servem para explicar o código a pessoas.",
"`console.log(\"Olá! ...\")` — `console.log` é a instrução que exibe uma informação no console; o texto entre aspas é exibido exatamente como foi escrito.",
"`let preco = 25;` — cria uma variável chamada `preco` guardando o número 25; variáveis serão o tema da aula 3.",
"`let total = preco * quantidade;` — multiplica os dois valores guardados (25 × 3) e guarda o resultado, 75, em `total`.",
"`\"Total da compra: R$ \" + total` — junta o texto fixo com o valor de `total`, formando a frase final exibida."
],
"example2_title": "Aplicando numa página de uma padaria",
"example2_context": "Uma padaria quer mostrar no site quantos pães de queijo ainda restam na fornada e quanto custam seis unidades. Antes de mexer no visual da página, o dono testa a lógica no console: guardar o estoque, calcular o preço do pacote e exibir os dois avisos.",
"code2": """let estoque = 42;
let precoUnidade = 4.5;
let pacoteComSeis = precoUnidade * 6;

console.log("Restam " + estoque + " pães de queijo.");
console.log("Pacote com 6: R$ " + pacoteComSeis);
// Saída esperada:
// Restam 42 pães de queijo.
// Pacote com 6: R$ 27""",
"example2_explanation": "O segundo exemplo troca o cenário, mas mantém a mesma estrutura: guardar dados em variáveis, calcular algo a partir deles e exibir o resultado. Note que `4.5` usa ponto como separador decimal, como manda a sintaxe da linguagem, embora na tela a gente escreva “R$ 4,50”. Essa diferença entre como o código guarda um número e como ele é apresentado ao usuário vai reaparecer várias vezes na trilha.",
"hands_on": [
"Abra qualquer página no navegador, pressione F12 (ou Ctrl+Shift+J) e clique na aba Console.",
"Digite `console.log(\"Meu primeiro comando\");` e pressione Enter; observe a mensagem aparecer.",
"Digite `console.log(10 + 5);` e confirme que o console mostra 15, sem aspas, porque é um cálculo.",
"Agora digite `console.log(\"10\" + \"5\");` e compare: com aspas, o resultado é o texto \"105\", pois textos são juntados, não somados.",
"Copie o primeiro exemplo da aula, cole no console e execute; depois troque `quantidade` para 5 e execute de novo.",
"Altere o texto da primeira mensagem para o seu nome e confira que só a exibição muda, não o cálculo."
],
"exercise": "No console, crie uma variável `nome` com o seu nome entre aspas, uma variável `idade` com a sua idade e exiba a frase “Meu nome é X e tenho Y anos.” usando `console.log` e o operador `+` para juntar as partes. A frase deve sair em uma única linha.",
"solution_code": """let nome = "Luana";
let idade = 30;
console.log("Meu nome é " + nome + " e tenho " + idade + " anos.");
// Saída esperada: Meu nome é Luana e tenho 30 anos.""",
"solution_explanation": "A solução guarda cada informação em sua variável e monta a frase alternando textos fixos e valores com o operador `+`. O critério de acerto é a frase sair completa e legível, com espaços antes e depois dos valores — repare que os espaços fazem parte dos textos entre aspas. Se sair “éLuanae”, faltaram espaços nos trechos fixos, não nas variáveis.",
"challenge": "Calcule quantos dias, aproximadamente, você já viveu: multiplique sua idade por 365, guarde em `diasVividos` e exiba uma frase com esse número. Depois some os anos bissextos de forma aproximada (idade dividida por 4) e exiba o novo total.",
"common_error": "O erro mais comum no primeiro dia é esquecer as aspas ao exibir um texto: `console.log(Olá);` gera “ReferenceError: Olá is not defined”, porque sem aspas o JavaScript procura uma variável chamada Olá. A correção é envolver todo texto literal em aspas simples ou duplas. Outro clássico é trocar o ponto decimal por vírgula em números, como `4,5`, que a linguagem interpreta de outro jeito e produz resultado inesperado.",
"quiz": [
{"question": "Qual é o papel do JavaScript em uma página, comparado ao HTML e ao CSS?", "answer": "Ele define o comportamento: reage a cliques, faz cálculos, valida dados e atualiza a página.", "explanation": "HTML estrutura o conteúdo e CSS cuida da aparência; o JavaScript executa instruções e decisões."},
{"question": "O que `console.log(\"2\" + \"3\")` exibe, e por quê?", "answer": "Exibe o texto \"23\", porque valores entre aspas são textos e o `+` junta textos em vez de somar.", "explanation": "Sem aspas, `2 + 3` seria a soma 5; com aspas, é concatenação de strings."},
{"question": "Por que `console.log(Olá)` dá erro?", "answer": "Porque sem aspas o JavaScript entende Olá como nome de variável, que não existe.", "explanation": "Textos literais precisam de aspas; nomes sem aspas são procurados como variáveis."}
],
"summary": "JavaScript é a linguagem que dá comportamento às páginas, executando instruções no navegador (e também em servidores com Node.js). Com `console.log` você exibe mensagens e resultados, e já viu variáveis guardando valores e um cálculo simples. Textos vão entre aspas, números usam ponto decimal e a pontuação precisa ser exata.",
"next_bridge": "Você já usou o console sem conhecê-lo a fundo. Na próxima aula, vamos explorar essa ferramenta: como abrir, limpar, testar trechos e ler as mensagens de erro que ela mostra."
},
{
"number": 2,
"title": "O console do navegador",
"objective": "Ao final desta aula, você saberá abrir e usar o console do navegador para testar comandos, inspecionar valores, limpar a tela e interpretar as mensagens de erro mais comuns sem se assustar com elas.",
"explanation": [
"O console é a bancada de testes do JavaScript: um painel das ferramentas de desenvolvedor onde você digita comandos e vê o resultado na hora, sem precisar criar arquivos nem recarregar a página. Ele também é o lugar onde os erros do código da página aparecem, com o nome do arquivo e o número da linha. Quem programa para a web passa boa parte do dia com o console aberto, então vale a pena ficar confortável nele desde já.",
"Ao digitar uma expressão e pressionar Enter, o console avalia e mostra o valor retornado. Digitar `7 * 6` mostra 42; digitar um texto entre aspas mostra o próprio texto. Já `console.log` serve para o código exibir informações durante a execução, o que é diferente: ele imprime o que você pediu e retorna `undefined`, palavra que significa “nenhum valor”. Ver `undefined` depois de um `console.log` é normal, não é erro.",
"Além de `console.log`, existem variações úteis: `console.warn` mostra um aviso amarelo, `console.error` mostra um erro vermelho e `console.table` desenha uma tabelinha a partir de uma lista de dados. Você também pode passar vários valores separados por vírgula, como `console.log(\"idade:\", 30)`, e o console os exibe lado a lado, o que ajuda a rotular cada informação ao investigar um problema.",
"Quando algo dá errado, o console mostra o tipo do erro e uma descrição. `SyntaxError` indica que o código foi escrito de um jeito que a linguagem não entende, como um parêntese faltando; `ReferenceError` indica um nome que não existe, geralmente variável digitada errada ou usada antes de ser criada; `TypeError` indica uma operação impossível para aquele tipo de valor, como tentar chamar como função algo que é um número. Ler a primeira linha da mensagem e conferir a linha apontada resolve a maioria dos casos."
],
"code": """console.log("Mensagem comum");
console.warn("Aviso: estoque baixo");
console.error("Erro simulado para treino");

let produto = "caderno";
let preco = 18.9;
console.log("Produto:", produto, "| Preço:", preco);

console.table([
  { item: "caderno", preco: 18.9 },
  { item: "caneta", preco: 3.5 }
]);
// Saída esperada: as três mensagens (comum, aviso amarelo e erro
// vermelho), a linha "Produto: caderno | Preço: 18.9" e uma tabela
// com duas linhas e as colunas item e preco.""",
"code_explanation": [
"`console.log(...)` — exibe uma mensagem comum, usada para acompanhar valores durante o desenvolvimento.",
"`console.warn(...)` — exibe um aviso em amarelo; serve para situações que merecem atenção, mas não quebram o programa.",
"`console.error(...)` — exibe uma mensagem de erro em vermelho; aqui é só simulação, o código continua rodando.",
"`console.log(\"Produto:\", produto, \"| Preço:\", preco)` — vários argumentos separados por vírgula são exibidos lado a lado, com rótulos que facilitam a leitura.",
"`console.table([...])` — recebe uma lista de objetos e desenha uma tabela no console, ótima para inspecionar coleções de dados."
],
"example2_title": "Investigando o total de um pedido",
"example2_context": "Um cliente reclamou que o total do pedido veio maior que o esperado. Em vez de adivinhar, você reproduz o cálculo no console, exibindo cada parcela com rótulo para descobrir onde o valor desvia.",
"code2": """let subtotal = 80;
let frete = 15;
let desconto = 10;
let total = subtotal + frete - desconto;

console.log("Subtotal:", subtotal);
console.log("Frete:", frete);
console.log("Desconto:", desconto);
console.log("Total calculado:", total);
// Saída esperada:
// Subtotal: 80
// Frete: 15
// Desconto: 10
// Total calculado: 85""",
"example2_explanation": "Exibir cada parcela separadamente é a técnica de depuração mais simples e mais usada: em vez de olhar só o resultado final, você confere os valores intermediários e encontra exatamente qual parcela está errada. Se o total esperado era 75, os rótulos mostram que o desconto aplicado foi 10, e não 20 como o cliente imaginava — o problema pode estar na regra do cupom, não na soma.",
"hands_on": [
"Abra o console com Ctrl+Shift+J (ou F12 e aba Console) em qualquer página.",
"Digite `7 * 6` e pressione Enter; depois digite `\"olá\"` e observe como cada resultado é mostrado.",
"Digite `console.log(\"teste\")` e repare no `undefined` que aparece logo abaixo da mensagem.",
"Use a seta para cima do teclado para recuperar comandos anteriores e executá-los de novo sem redigitar.",
"Provoque um erro de propósito: digite `console.log(nomeQueNaoExiste)` e leia a mensagem de ReferenceError.",
"Limpe o console com o botão de limpar ou com o comando `clear()` e execute o exemplo da aula do início."
],
"exercise": "No console, declare `let cidade = \"Recife\";` e `let temperatura = 31;`. Depois exiba, em uma única chamada de `console.log` com vários argumentos separados por vírgula, os rótulos e valores no formato: Cidade: Recife | Temperatura: 31. Em seguida, exiba um `console.warn` avisando que está calor.",
"solution_code": """let cidade = "Recife";
let temperatura = 31;
console.log("Cidade:", cidade, "| Temperatura:", temperatura);
console.warn("Aviso: está calor em " + cidade);
// Saída esperada:
// Cidade: Recife | Temperatura: 31
// (aviso amarelo) Aviso: está calor em Recife""",
"solution_explanation": "A solução usa os argumentos múltiplos do `console.log` para rotular cada valor sem precisar montar uma frase com `+`. O `console.warn` mostra o aviso em amarelo, chamando atenção sem interromper nada. O acerto se confere visualmente: uma linha com os dois rótulos e, abaixo, o aviso destacado.",
"challenge": "Monte uma lista com três produtos da sua casa, cada um com nome e preço, e exiba com `console.table`. Depois some os três preços manualmente no console e exiba o total com um rótulo claro.",
"common_error": "Um susto frequente é ver `undefined` após cada `console.log` e achar que algo quebrou. Não quebrou: o console sempre mostra o valor retornado pelo comando, e `console.log` não retorna nada, ou seja, `undefined`. Outro erro comum é declarar a mesma variável duas vezes com `let` no console e receber “SyntaxError: Identifier has already been declared”; nesse caso, basta atribuir um novo valor sem repetir o `let`, ou recarregar a página para limpar o ambiente.",
"quiz": [
{"question": "Qual a diferença entre digitar `7 * 6` no console e usar `console.log(7 * 6)`?", "answer": "O primeiro mostra o valor da expressão; o segundo imprime 42 e retorna undefined.", "explanation": "O console exibe o retorno de qualquer comando; console.log apenas imprime e não retorna valor."},
{"question": "O que significa um ReferenceError?", "answer": "Que um nome usado no código não existe — variável não criada ou digitada errada.", "explanation": "É diferente de SyntaxError, que é problema de escrita, e de TypeError, que é operação inválida para o tipo."},
{"question": "Para que serve `console.table`?", "answer": "Para exibir uma lista de dados em formato de tabela, facilitando a inspeção.", "explanation": "É especialmente útil com listas de objetos, como produtos com nome e preço."}
],
"summary": "O console é sua bancada de testes: nele você executa comandos, inspeciona valores com `console.log`, `warn`, `error` e `table`, e lê mensagens de erro que apontam o tipo do problema e a linha. Ver `undefined` após um `console.log` é esperado. Dominar essa ferramenta acelera todas as aulas seguintes.",
"next_bridge": "Você já declarou variáveis de passagem, mas sem entender as regras. Na próxima aula, vamos estudar o `let` a fundo: como criar, alterar e nomear variáveis corretamente."
},
{
"number": 3,
"title": "Variáveis com let",
"objective": "Ao final desta aula, você saberá criar variáveis com `let`, alterar seus valores ao longo do programa, escolher nomes válidos e legíveis e entender por que uma variável só pode ser declarada uma vez no mesmo trecho.",
"explanation": [
"Uma variável é um nome que guarda um valor para ser usado e alterado depois. Com `let`, você declara a variável e, opcionalmente, já entrega um valor inicial: `let pontos = 0;`. A partir daí, sempre que o nome `pontos` aparece, o JavaScript usa o valor guardado naquele momento. É como uma caixa etiquetada: a etiqueta é o nome, o conteúdo pode trocar quantas vezes for preciso.",
"Alterar o valor é chamado de reatribuição e se faz sem repetir o `let`: `pontos = 10;`. Também é comum atualizar a variável a partir dela mesma, como em `pontos = pontos + 5;`, que lê o valor atual, soma 5 e guarda o resultado de volta na mesma caixa. Esse padrão aparece em contadores, acumuladores de total, vidas de um jogo e qualquer situação em que um número evolui durante a execução.",
"Os nomes devem ser descritivos e seguir regras: podem conter letras, números, `_` e `$`, mas não podem começar com número nem conter espaços ou hífens. A convenção em JavaScript é o camelCase: primeira palavra minúscula e as seguintes com inicial maiúscula, como `precoTotal` e `quantidadeDeItens`. Nomes como `x` ou `valor1` funcionam, mas tornam o código difícil de ler semanas depois; prefira nomes que digam o que a caixa guarda.",
"Declarar a mesma variável duas vezes com `let` no mesmo escopo gera erro, porque o JavaScript entende que você está tentando criar duas caixas com a mesma etiqueta. Declarar sem valor inicial também é permitido — `let resposta;` guarda `undefined` até receber algo —, mas o ideal é inicializar sempre que possível, para não trabalhar com um valor ausente sem perceber. Antes do `let` existir, usava-se `var`, que tem regras mais frouxas e causa confusões; em código moderno, `let` e `const` são as escolhas padrão."
],
"code": """let pontos = 0;
console.log("Início:", pontos);

pontos = pontos + 10;
console.log("Após acertar uma questão:", pontos);

pontos = pontos + 5;
pontos = pontos - 3;
console.log("Após bônus e penalidade:", pontos);

let nomeDoJogador = "Marina";
console.log(nomeDoJogador, "terminou com", pontos, "pontos");
// Saída esperada:
// Início: 0
// Após acertar uma questão: 10
// Após bônus e penalidade: 12
// Marina terminou com 12 pontos""",
"code_explanation": [
"`let pontos = 0;` — declara a variável `pontos` já com valor inicial zero, pronta para acumular.",
"`pontos = pontos + 10;` — lê o valor atual (0), soma 10 e guarda 10 de volta; note a ausência do `let` na reatribuição.",
"`pontos = pontos - 3;` — o mesmo padrão serve para diminuir: lê 15, subtrai 3 e guarda 12.",
"`let nomeDoJogador = \"Marina\";` — nome em camelCase, descritivo, guardando um texto entre aspas.",
"`console.log(nomeDoJogador, \"terminou com\", pontos, \"pontos\")` — combina variáveis e textos fixos na mesma exibição."
],
"example2_title": "Controlando as vagas de uma oficina",
"example2_context": "Uma oficina de cerâmica tem 12 vagas e recebe inscrições ao longo do dia. A organizadora quer acompanhar quantas vagas restam a cada nova inscrição, incluindo um cancelamento que libera um lugar.",
"code2": """let vagasRestantes = 12;
console.log("Vagas no início do dia:", vagasRestantes);

vagasRestantes = vagasRestantes - 1; // Ana se inscreveu
vagasRestantes = vagasRestantes - 1; // Bruno se inscreveu
vagasRestantes = vagasRestantes - 2; // casal se inscreveu
console.log("Após 4 inscrições:", vagasRestantes);

vagasRestantes = vagasRestantes + 1; // um cancelamento
console.log("Após um cancelamento:", vagasRestantes);
// Saída esperada:
// Vagas no início do dia: 12
// Após 4 inscrições: 8
// Após um cancelamento: 9""",
"example2_explanation": "Aqui a variável diminui em vez de aumentar, mas o mecanismo é idêntico: cada linha lê o valor atual, aplica a mudança e guarda o novo resultado. Os comentários ao lado de cada linha registram o motivo da alteração, um hábito valioso quando o código representa eventos do mundo real. Se as inscrições fossem muitas, repetir linhas assim seria cansativo — os laços de repetição, mais adiante, resolvem isso.",
"hands_on": [
"No console, declare `let saldo = 100;` e exiba o valor com um rótulo.",
"Simule uma compra: `saldo = saldo - 35;` e exiba o novo saldo.",
"Simule um depósito de 50 usando o mesmo padrão e confira o resultado esperado (115).",
"Tente declarar `let saldo = 200;` de novo e leia o erro; depois corrija usando só `saldo = 200;`.",
"Crie uma variável com nome em camelCase, como `let quantidadeDeLivros = 7;`, e exiba-a.",
"Declare `let resposta;` sem valor, exiba-a para ver `undefined` e depois atribua um texto a ela."
],
"exercise": "Crie a variável `let temperaturaAtual = 28;`. Depois simule três mudanças: subiu 2 graus, subiu mais 1 e caiu 4. Exiba a temperatura após cada mudança com um rótulo. O valor final deve ser 27.",
"solution_code": """let temperaturaAtual = 28;
console.log("Agora:", temperaturaAtual);
temperaturaAtual = temperaturaAtual + 2;
console.log("Subiu 2:", temperaturaAtual);
temperaturaAtual = temperaturaAtual + 1;
console.log("Subiu mais 1:", temperaturaAtual);
temperaturaAtual = temperaturaAtual - 4;
console.log("Caiu 4:", temperaturaAtual);
// Saída esperada: 28, 30, 31 e 27, cada um com seu rótulo.""",
"solution_explanation": "Cada mudança reaproveita o valor anterior, sem repetir o `let`, que só aparece na declaração. Conferir os valores intermediários (28, 30, 31, 27) é o critério de acerto: se algum passo divergir, o erro está naquela linha específica, e não no conjunto. Esse acompanhamento passo a passo é exatamente como se depura um programa maior.",
"challenge": "Crie duas variáveis, `let preco = 50;` e `let desconto = 0;`. Aplique um desconto de 10 por cento calculando `desconto = preco * 0.1;`, depois atualize `preco = preco - desconto;` e exiba os três valores com rótulos. Confira se o preço final é 45.",
"common_error": "O erro clássico é repetir o `let` ao alterar o valor: `let pontos = 0; let pontos = 10;` gera “SyntaxError: Identifier 'pontos' has already been declared”. A correção é usar `let` só na criação e, nas alterações, escrever apenas o nome seguido de `=`. Outro deslize frequente é trocar o nome na hora de usar — declarar `precoTotal` e depois escrever `precototal` —, o que gera ReferenceError, porque maiúsculas e minúsculas fazem diferença.",
"quiz": [
{"question": "Qual a diferença entre `let pontos = 0;` e `pontos = 10;`?", "answer": "A primeira declara e inicializa a variável; a segunda apenas altera o valor de uma variável já existente.", "explanation": "Repetir o let na alteração causa erro de redeclaração."},
{"question": "Se `let n = 5; n = n + 3; n = n * 2;`, qual é o valor final de n?", "answer": "16, pois 5 + 3 = 8 e 8 × 2 = 16.", "explanation": "Cada reatribuição usa o valor atual da variável."},
{"question": "Quais destes nomes são válidos: `2preco`, `preco-total`, `precoTotal`, `preço`?", "answer": "Apenas `precoTotal` é o recomendado; `2preco` e `preco-total` são inválidos, e `preço` até funciona, mas foge da convenção.", "explanation": "Nomes não começam com número nem contêm hífen; o padrão é camelCase sem acentos."}
],
"summary": "Variáveis criadas com `let` guardam valores que podem mudar: declara-se uma vez, com nome descritivo em camelCase, e altera-se depois sem repetir o `let`. O padrão `x = x + 1` atualiza a partir do valor atual e sustenta contadores e acumuladores. Declarar sem inicializar deixa `undefined`, então inicialize sempre que puder.",
"next_bridge": "Nem todo valor deve mudar: o nome de um site ou a taxa de um imposto, por exemplo, precisam ficar fixos. Na próxima aula, o `const` entra em cena para proteger esses valores de alterações acidentais."
},
{
"number": 4,
"title": "Constantes com const",
"objective": "Ao final desta aula, você saberá declarar constantes com `const`, decidir entre `let` e `const` em cada situação e entender por que uma constante precisa receber valor já na declaração.",
"explanation": [
"Uma constante é uma variável cujo valor não pode ser trocado depois de criado. Declara-se com `const` e já com o valor: `const taxaDeEntrega = 7.9;`. Se alguma linha tentar reatribuir, como `taxaDeEntrega = 9.9;`, o JavaScript interrompe com um TypeError. Essa proteção é valiosa: ela transforma um erro silencioso — alguém alterando um valor que deveria ser fixo — em um erro visível, fácil de localizar.",
"A regra prática dos programadores modernos é: comece com `const` e só mude para `let` quando perceber que o valor realmente precisa variar. Preços de tabela, nomes de configuração, limites máximos e resultados de um cálculo que não serão refeitos são candidatos naturais a `const`. Contadores, saldos e estados que evoluem pedem `let`. Declarar com `const` comunica intenção: quem lê o código sabe, de imediato, que aquele valor é estável.",
"Justamente por não poder mudar, uma constante exige valor na declaração: `const limite;` é erro de sintaxe, pois ela ficaria `undefined` para sempre. Também vale a mesma regra de nomes do `let`, com uma convenção extra: constantes que representam valores fixos conhecidos antes da execução, como `const PI = 3.14159;`, costumam ser escritas em maiúsculas com sublinhados, embora isso seja estilo, não obrigação da linguagem.",
"Um detalhe que surpreende: `const` impede trocar o conteúdo da caixa, mas não impede mexer dentro de um valor composto. Se a constante guarda uma lista, é possível adicionar itens à lista, porque a caixa continua apontando para a mesma lista — o que não pode é fazer a caixa apontar para outra. Esse comportamento ficará claro nas aulas de arrays e objetos; por enquanto, guarde a ideia de que `const` trava a reatribuição, não o conteúdo interno."
],
"code": """const nomeDaLoja = "Papelaria Central";
const taxaDeEntrega = 7.9;
const pedidoMinimo = 30;

let subtotal = 45;
let total = subtotal + taxaDeEntrega;

console.log(nomeDaLoja);
console.log("Subtotal: R$", subtotal);
console.log("Entrega: R$", taxaDeEntrega);
console.log("Total: R$", total);
console.log("Acima do pedido mínimo?", subtotal >= pedidoMinimo);
// Saída esperada:
// Papelaria Central
// Subtotal: R$ 45
// Entrega: R$ 7.9
// Total: R$ 52.9
// Acima do pedido mínimo? true""",
"code_explanation": [
"`const nomeDaLoja = \"Papelaria Central\";` — o nome da loja não muda durante a execução, então é constante.",
"`const taxaDeEntrega = 7.9;` — valor fixo da tabela; se alguém tentar alterá-lo depois, o JavaScript acusa o erro.",
"`let subtotal = 45;` — o subtotal depende do carrinho de cada cliente, por isso usa `let`, mesmo sem mudar neste exemplo.",
"`let total = subtotal + taxaDeEntrega;` — constantes participam de cálculos normalmente; o que não podem é ser reatribuídas.",
"`subtotal >= pedidoMinimo` — comparação que resulta em `true` ou `false`; comparações serão estudadas na aula 8."
],
"example2_title": "Calculando a área de um tapete circular",
"example2_context": "Uma artesã vende tapetes redondos e precisa calcular a área de cada tamanho para precificar o material. O valor de pi é fixo, o raio muda conforme o pedido, e a área é calculada uma única vez por tapete.",
"code2": """const PI = 3.14159;
let raio = 0.8;
const area = PI * raio * raio;

console.log("Raio:", raio, "m");
console.log("Área do tapete:", area, "m²");

raio = 1.2;
const areaMaior = PI * raio * raio;
console.log("Área do tapete maior:", areaMaior, "m²");
// Saída esperada:
// Raio: 0.8 m
// Área do tapete: 2.0106176 m²
// Área do tapete maior: 4.5238896 m²""",
"example2_explanation": "Repare nas escolhas: `PI` é constante em maiúsculas, por ser um valor universal e fixo; `raio` é `let`, porque muda entre pedidos; `area` e `areaMaior` são `const`, porque cada uma é calculada uma vez e nunca refeita — para o novo tamanho, criou-se outra constante em vez de alterar a primeira. Esse é o estilo que você verá em código profissional: `const` como padrão, `let` só onde há variação real.",
"hands_on": [
"No console, declare `const anoAtual = 2026;` e exiba o valor.",
"Tente `anoAtual = 2027;` e leia o TypeError que o console mostra.",
"Tente declarar `const limite;` sem valor e observe o erro de sintaxe.",
"Declare `const precoDoQuilo = 32.5;` e `let quilos = 2;`, calcule o total em uma nova constante e exiba.",
"Altere `quilos` para 3, recalcule em outra constante e compare os dois totais.",
"Revise um código seu das aulas anteriores e troque por `const` tudo o que nunca muda."
],
"exercise": "Declare as constantes `nomeDoCurso` com o texto \"JavaScript Básico\", `cargaHoraria` com 40 e `precoMensal` com 99.9. Depois declare `let meses = 3;`, calcule `const totalDoCurso = precoMensal * meses;` e exiba uma frase com o nome do curso, a carga horária e o total. O total deve ser 299.7.",
"solution_code": """const nomeDoCurso = "JavaScript Básico";
const cargaHoraria = 40;
const precoMensal = 99.9;
let meses = 3;
const totalDoCurso = precoMensal * meses;
console.log(nomeDoCurso, "-", cargaHoraria, "horas - total: R$", totalDoCurso);
// Saída esperada: JavaScript Básico - 40 horas - total: R$ 299.7""",
"solution_explanation": "Nome, carga horária e mensalidade são dados fixos do curso, por isso `const`; a quantidade de meses pode variar por aluno, por isso `let`; e o total, calculado uma única vez, também é `const`. Se o total saísse diferente de 299.7, o provável culpado seria a vírgula no lugar do ponto em 99.9.",
"challenge": "Uma academia cobra matrícula fixa de R$ 80 e mensalidade de R$ 120. Declare as duas como constantes, use `let meses = 6;` e calcule o custo total do semestre. Depois mude `meses` para 12, calcule em outra constante e exiba os dois cenários com rótulos.",
"common_error": "O erro típico é tentar reatribuir uma constante ao reaproveitar o nome para um novo cálculo: `const total = 10; total = 20;` gera “TypeError: Assignment to constant variable”. A correção é criar uma nova constante com outro nome ou, se o valor realmente precisa mudar, declarar com `let` desde o início. Outro deslize é declarar `const` sem valor esperando preencher depois, o que é erro de sintaxe imediato.",
"quiz": [
{"question": "Por que preferir `const` como escolha padrão?", "answer": "Porque ele protege contra alterações acidentais e comunica que o valor é estável.", "explanation": "Só se usa let quando o valor precisa variar durante a execução."},
{"question": "O que acontece ao executar `const x = 1; x = 2;`?", "answer": "Um TypeError: não é permitido reatribuir uma constante.", "explanation": "Para um novo valor, crie outra constante ou use let desde o começo."},
{"question": "Por que `const limite;` é inválido?", "answer": "Porque uma constante precisa receber o valor na declaração, já que nunca poderá ser alterada depois.", "explanation": "Sem valor inicial, ela ficaria undefined para sempre."}
],
"summary": "Constantes declaradas com `const` recebem valor na criação e não aceitam reatribuição, o que protege dados fixos e deixa a intenção do código clara. A regra prática é começar com `const` e recorrer ao `let` apenas para valores que variam. Nomes seguem o camelCase, com maiúsculas reservadas a valores universais como PI.",
"next_bridge": "Você já guardou textos, números e até um `true` sem nomear o que são. Na próxima aula, vamos organizar os tipos primitivos do JavaScript e aprender a perguntar o tipo de qualquer valor."
},
{
"number": 5,
"title": "Tipos primitivos",
"objective": "Ao final desta aula, você saberá reconhecer os tipos primitivos do JavaScript — string, number, boolean, undefined, null, bigint e symbol — e usar o operador `typeof` para descobrir o tipo de um valor.",
"explanation": [
"Todo valor em JavaScript tem um tipo, e o tipo define o que se pode fazer com ele: somar números, juntar textos, decidir com verdadeiro ou falso. Os tipos primitivos são os valores mais simples da linguagem, que não são objetos nem listas. Conhecê-los evita surpresas como somar um texto com um número e obter uma frase em vez de um total.",
"Os três tipos do dia a dia são: `string`, para textos entre aspas, como `\"Recife\"`; `number`, para números inteiros ou decimais, como `42` e `3.14` — repare que não há separação entre inteiro e decimal, é tudo number; e `boolean`, que só admite `true` (verdadeiro) ou `false` (falso) e sustenta todas as decisões do programa. Um preço, um nome e uma resposta de sim ou não já cobrem a maior parte dos dados de uma aplicação comum.",
"Dois tipos representam ausência de valor, com nuances: `undefined` significa “nada foi definido ainda” — é o que uma variável declarada sem valor guarda, e o que uma função sem retorno devolve. `null` significa “ausência intencional”: o programador coloca `null` para dizer “aqui não há nada, de propósito”, como um campo de desconto que não se aplica. A distinção é sutil, mas aparece em mensagens de erro e em dados vindos de servidores.",
"Completam a lista dois tipos menos frequentes: `bigint`, para inteiros gigantes além do limite seguro do number, escrito com um `n` no final, como `9007199254740993n`; e `symbol`, um identificador único usado em situações avançadas. Para descobrir o tipo de qualquer valor, usa-se o operador `typeof`: `typeof \"olá\"` resulta em `\"string\"` e `typeof 42` em `\"number\"`. Uma pegadinha histórica: `typeof null` retorna `\"object\"`, um erro antigo da linguagem que foi mantido por compatibilidade — saiba disso para não se confundir ao depurar."
],
"code": """let nome = "Beatriz";
let idade = 27;
let altura = 1.68;
let matriculada = true;
let apelido;
let desconto = null;

console.log(nome, "->", typeof nome);
console.log(idade, "->", typeof idade);
console.log(altura, "->", typeof altura);
console.log(matriculada, "->", typeof matriculada);
console.log(apelido, "->", typeof apelido);
console.log(desconto, "->", typeof desconto);
// Saída esperada:
// Beatriz -> string
// 27 -> number
// 1.68 -> number
// true -> boolean
// undefined -> undefined
// null -> object (pegadinha histórica!)""",
"code_explanation": [
"`let nome = \"Beatriz\";` — texto entre aspas é do tipo string, mesmo que contenha só uma palavra.",
"`let idade = 27;` e `let altura = 1.68;` — inteiro e decimal são ambos number; não existe tipo separado para cada um.",
"`let matriculada = true;` — boolean só aceita `true` ou `false`, sem aspas; com aspas, viraria string.",
"`let apelido;` — declarada sem valor, a variável guarda `undefined` até receber algo.",
"`let desconto = null;` — ausência intencional; e `typeof desconto` mostra `\"object\"`, a famosa pegadinha histórica da linguagem."
],
"example2_title": "Conferindo os dados de um cadastro",
"example2_context": "Um formulário de cadastro coleta nome, idade, se a pessoa aceita receber novidades e um cupom opcional. Antes de processar, você confere o tipo de cada dado no console para garantir que nada chegou como texto quando deveria ser número.",
"code2": """let nomeCadastro = "Carlos";
let idadeCadastro = "34"; // chegou como texto do formulário!
let aceitaNovidades = false;
let cupom = null;

console.log("nome:", typeof nomeCadastro);
console.log("idade:", typeof idadeCadastro);
console.log("aceitaNovidades:", typeof aceitaNovidades);
console.log("cupom:", cupom);

let idadeConvertida = Number(idadeCadastro);
console.log("idade convertida:", idadeConvertida, typeof idadeConvertida);
// Saída esperada:
// nome: string
// idade: string
// aceitaNovidades: boolean
// cupom: null
// idade convertida: 34 number""",
"example2_explanation": "Dados de formulário quase sempre chegam como string, mesmo quando a pessoa digitou um número — é o caso de `idadeCadastro`, que guarda `\"34\"` entre aspas. Somar 1 a ela daria `\"341\"`, não 35. A função `Number(...)` converte o texto em número de verdade, e o `typeof` confirma a mudança. Conferir tipos na entrada dos dados é um hábito que previne uma família inteira de erros silenciosos.",
"hands_on": [
"No console, teste `typeof \"123\"` e `typeof 123` e compare os resultados.",
"Teste `typeof true`, `typeof false` e `typeof \"true\"` para ver a diferença que as aspas fazem.",
"Declare uma variável sem valor e confira `typeof` dela; depois atribua `null` e confira de novo.",
"Calcule `\"10\" + 5` e `10 + 5` no console e explique para si mesmo por que os resultados diferem.",
"Converta com `Number(\"25\")` e some 5 ao resultado para confirmar que virou número.",
"Teste um bigint: `typeof 123n` e `123n + 1n`, observando o `n` no final dos valores."
],
"exercise": "Declare quatro variáveis: `cidade` com um texto, `populacao` com um número, `capital` com um boolean indicando se é capital e `bairro` sem valor. Exiba cada uma junto do seu `typeof`, no formato `valor -> tipo`.",
"solution_code": """let cidade = "Fortaleza";
let populacao = 2428678;
let capital = true;
let bairro;
console.log(cidade, "->", typeof cidade);
console.log(populacao, "->", typeof populacao);
console.log(capital, "->", typeof capital);
console.log(bairro, "->", typeof bairro);
// Saída esperada:
// Fortaleza -> string
// 2428678 -> number
// true -> boolean
// undefined -> undefined""",
"solution_explanation": "Cada variável ilustra um tipo: string, number, boolean e undefined. O ponto de atenção é `capital = true` sem aspas — com aspas seria string e o `typeof` denunciaria. Usar o `typeof` como ferramenta de conferência, como neste exercício, é exatamente o que você fará ao depurar dados reais.",
"challenge": "Declare `let precoTexto = \"49.90\";` e tente somar 10 diretamente, observando o resultado. Depois converta com `Number(precoTexto)`, some 10 e exiba os dois resultados com rótulos explicando a diferença.",
"common_error": "O erro mais traiçoeiro é tratar número entre aspas como número: `\"10\" + 5` resulta em `\"105\"`, sem nenhum erro visível, e o programa segue com um valor errado. O diagnóstico é conferir com `typeof` quando um cálculo der resultado estranho, e a correção é converter com `Number(...)`. Outro deslize é escrever `True` ou `TRUE` com maiúsculas: o JavaScript só reconhece `true` e `false` em minúsculas e acusa ReferenceError para as outras grafias.",
"quiz": [
{"question": "Qual é o tipo de `1.68` e de `\"1.68\"`, respectivamente?", "answer": "number e string; as aspas transformam o valor em texto.", "explanation": "Inteiros e decimais são ambos number; qualquer coisa entre aspas é string."},
{"question": "Qual a diferença entre `undefined` e `null`?", "answer": "undefined é ausência não definida (variável sem valor); null é ausência intencional colocada pelo programador.", "explanation": "Ambos indicam “nada aqui”, mas null comunica uma decisão explícita."},
{"question": "O que `typeof null` retorna e por quê?", "answer": "Retorna \"object\", por um erro histórico da linguagem mantido por compatibilidade.", "explanation": "Apesar disso, null é um tipo primitivo, não um objeto."}
],
"summary": "Os tipos primitivos são string, number, boolean, undefined, null, bigint e symbol. O operador `typeof` revela o tipo de um valor e ajuda a diagnosticar cálculos estranhos, geralmente causados por números guardados como texto. Lembre da pegadinha: `typeof null` retorna `\"object\"`.",
"next_bridge": "As strings apareceram em todas as aulas, mas só juntamos textos com `+`. Na próxima aula, vamos aprofundar os textos: aspas simples e duplas, concatenação e os cuidados ao montar frases."
}
,{
"number": 6,
"title": "Textos (strings) e concatenação",
"objective": "Ao final desta aula, você saberá criar strings com aspas simples, duplas e crases, juntar textos e valores por concatenação, medir o tamanho de um texto e acessar caracteres individuais.",
"explanation": [
"Uma string é uma sequência de caracteres: letras, números, espaços e símbolos tratados como texto. Em JavaScript, ela pode ser escrita com aspas duplas, `\"bom dia\"`, com aspas simples, `'bom dia'`, ou com crases, que têm poderes especiais que veremos em detalhe mais adiante. As duas primeiras formas são equivalentes; a escolha costuma ser convenção da equipe. O cuidado é fechar com o mesmo tipo de aspa que abriu, e usar a outra quando o texto contém aspas, como em `'Ela disse \"oi\"'`.",
"Concatenar é juntar strings em uma só, e o operador para isso é o `+`, o mesmo da soma — o JavaScript decide pelo tipo dos valores: se um dos lados é string, ele junta como texto, convertendo o outro lado. É assim que montamos frases com dados variáveis: `\"Olá, \" + nome + \"!\"`. O detalhe que mais gera frases coladas é esquecer os espaços dentro dos trechos fixos, pois a concatenação não adiciona nada por conta própria: ela cola exatamente o que foi escrito.",
"Com crases, surge a interpolação: dentro de uma template string, `${expressão}` é substituído pelo valor da expressão. Escrever `` `Olá, ${nome}! Você tem ${idade} anos.` `` é bem mais legível do que uma cadeia de `+` e aspas, principalmente em frases longas. A concatenação com `+` continua importante porque aparece em muito código existente, mas, para montar mensagens novas, a crase costuma ser a escolha mais clara e menos propensa a erro de espaço.",
"Toda string sabe seu tamanho pela propriedade `length`: `\"Recife\".length` é 6. Também é possível acessar um caractere pela posição, contando a partir do zero: `\"Recife\"[0]` é `\"R\"` e `\"Recife\"[5]` é `\"e\"`. Posições começando em zero são um padrão da programação que reaparecerá nos arrays. Strings são imutáveis: nenhum método altera o texto original, apenas produz um texto novo — quem quiser guardar o resultado precisa atribuí-lo a uma variável."
],
"code": """let nome = "Fernanda";
let cidade = "Curitiba";
let anosNaCidade = 4;

let saudacao = "Olá, " + nome + "! Você mora em " + cidade + ".";
console.log(saudacao);

let resumo = `${nome} mora em ${cidade} há ${anosNaCidade} anos.`;
console.log(resumo);

console.log("Tamanho do nome:", nome.length);
console.log("Primeira letra:", nome[0]);
console.log("Última letra:", nome[nome.length - 1]);
// Saída esperada:
// Olá, Fernanda! Você mora em Curitiba.
// Fernanda mora em Curitiba há 4 anos.
// Tamanho do nome: 8
// Primeira letra: F
// Última letra: a""",
"code_explanation": [
"`\"Olá, \" + nome + \"! Você mora em \" + cidade + \".\"` — concatenação clássica: textos fixos e variáveis alternados com `+`, espaços incluídos nos trechos fixos.",
"`` `${nome} mora em ${cidade}...` `` — template string com crases: cada `${...}` é trocado pelo valor correspondente, sem precisar de `+`.",
"`nome.length` — propriedade que informa quantos caracteres a string tem; aqui, 8.",
"`nome[0]` — primeiro caractere, porque as posições começam em zero.",
"`nome[nome.length - 1]` — truque para pegar o último caractere sem saber o tamanho de antemão: tamanho menos um é a última posição."
],
"example2_title": "Montando o endereço de entrega",
"example2_context": "Uma loja on-line precisa exibir o endereço completo do cliente na tela de confirmação, juntando rua, número, bairro e cidade que foram digitados em campos separados do formulário.",
"code2": """let rua = "Rua das Flores";
let numero = 123;
let bairro = "Centro";
let cidadeEntrega = "Belo Horizonte";

let endereco = `${rua}, ${numero} - ${bairro}, ${cidadeEntrega}`;
console.log("Entregar em:", endereco);
console.log("Caracteres do endereço:", endereco.length);

let etiqueta = rua + ", " + numero;
console.log("Etiqueta resumida:", etiqueta);
// Saída esperada:
// Entregar em: Rua das Flores, 123 - Centro, Belo Horizonte
// Caracteres do endereço: 44
// Etiqueta resumida: Rua das Flores, 123""",
"example2_explanation": "O endereço completo usa template string porque mistura quatro valores com pontuação no meio — com `+`, seriam sete trechos colados e várias chances de esquecer uma vírgula ou espaço. Já a etiqueta resumida, com apenas dois valores, fica perfeitamente legível com concatenação simples. Note que `numero` é um número, mas ao entrar na frase é convertido em texto automaticamente; o valor original continua sendo number para outros cálculos.",
"hands_on": [
"No console, crie `let produto = \"mochila\";` e exiba `\"Produto: \" + produto`.",
"Monte a mesma frase com crases e `${produto}` e compare a legibilidade das duas formas.",
"Exiba `produto.length` e depois `produto[0]` e `produto[1]` para sentir a contagem a partir do zero.",
"Tente `\"Ela disse 'oi'\"` e `'Ela disse \"oi\"'` e observe que as duas formas funcionam.",
"Junte seu nome e sobrenome com um espaço no meio, primeiro com `+`, depois com crases.",
"Provoque o erro de fechar com aspa diferente da abertura e leia o SyntaxError resultante."
],
"exercise": "Declare `let filme = \"Central do Brasil\";` e `let ano = 1998;`. Monte e exiba a frase “O filme Central do Brasil é de 1998.” usando template string. Depois exiba quantos caracteres tem o título e qual é a sua primeira letra.",
"solution_code": """let filme = "Central do Brasil";
let ano = 1998;
console.log(`O filme ${filme} é de ${ano}.`);
console.log("Caracteres do título:", filme.length);
console.log("Primeira letra:", filme[0]);
// Saída esperada:
// O filme Central do Brasil é de 1998.
// Caracteres do título: 17
// Primeira letra: C""",
"solution_explanation": "A frase usa interpolação com `${filme}` e `${ano}`, dispensando os `+` e deixando os espaços visíveis no próprio texto. O `length` conta também os espaços entre as palavras, por isso o título tem 17 caracteres. A primeira letra vem da posição zero, reforçando a contagem que começa em 0.",
"challenge": "Crie variáveis para um livro (título, autor e páginas) e monte uma ficha em três linhas usando uma única template string com quebras de linha reais dentro das crases. Exiba a ficha e confira a formatação no console.",
"common_error": "Os erros mais comuns são fechar a string com aspa diferente da abertura, gerando SyntaxError, e esquecer espaços na concatenação, produzindo frases como “Olá,Fernanda!Você”. O diagnóstico é ler a frase exibida com atenção e conferir os trechos fixos. Outro deslize é tentar interpolar com aspas comuns: `\"Olá, ${nome}\"` exibe literalmente `${nome}`, porque a interpolação só funciona dentro de crases.",
"quiz": [
{"question": "Qual a diferença entre `\"Olá, \" + nome` e `` `Olá, ${nome}` ``?", "answer": "Nenhuma no resultado; a segunda usa interpolação em template string e costuma ser mais legível.", "explanation": "A interpolação só funciona com crases; com aspas comuns, ${} é texto literal."},
{"question": "Se `let s = \"casa\";`, quanto valem `s.length` e `s[0]`?", "answer": "4 e \"c\", pois as posições começam em zero.", "explanation": "A última posição é length - 1, ou seja, s[3] é \"a\"."},
{"question": "O que `\"Nota: \" + 10 + 5` exibe?", "answer": "Exibe \"Nota: 105\", porque, ao encontrar uma string, o + passa a concatenar.", "explanation": "Para somar antes, use parênteses: \"Nota: \" + (10 + 5) exibe \"Nota: 15\"."}
],
"summary": "Strings são textos entre aspas simples, duplas ou crases. O `+` concatena, convertendo números em texto, e as template strings com `${}` montam frases de forma mais legível. A propriedade `length` mede o tamanho e os caracteres são acessados por posição a partir do zero.",
"next_bridge": "Textos dominados por enquanto; falta o outro tipo do dia a dia. Na próxima aula, vamos aos números e aos operadores aritméticos, incluindo resto de divisão e potência."
},
{
"number": 7,
"title": "Números e operadores aritméticos",
"objective": "Ao final desta aula, você saberá usar os operadores de soma, subtração, multiplicação, divisão, resto e potência, entender a precedência das operações e usar os atalhos de incremento e atribuição composta.",
"explanation": [
"Os operadores aritméticos básicos são `+` para somar, `-` para subtrair, `*` para multiplicar e `/` para dividir. A divisão sempre produz decimal quando necessário: `7 / 2` é `3.5`, diferente de algumas linguagens que truncam o resultado. Números decimais usam ponto, como `3.14`, e valores muito grandes ou pequenos podem ser escritos em notação científica, como `1e6` para um milhão, embora isso apareça pouco no código do dia a dia.",
"Dois operadores merecem atenção especial. O `%` é o resto da divisão: `7 % 2` é `1`, porque 7 dividido por 2 dá 3 e sobra 1. Ele é a ferramenta clássica para saber se um número é par (`n % 2 === 0`), para alternar cores em linhas de uma tabela e para transformar minutos totais em horas e minutos. Já o `**` é a potência: `2 ** 10` é 1024, equivalente a multiplicar 2 por ele mesmo dez vezes, útil em juros compostos e áreas.",
"Quando várias operações aparecem juntas, vale a precedência matemática: potência primeiro, depois multiplicação, divisão e resto, e por último soma e subtração. Assim, `2 + 3 * 4` é 14, não 20, porque a multiplicação acontece antes. Parênteses mudam a ordem e deixam a intenção explícita: `(2 + 3) * 4` é 20. Em código real, parênteses generosos são bem-vindos — eles custam nada e poupam quem lê de decorar a tabela de precedência.",
"Por fim, os atalhos: `contador++` soma 1 ao contador e `contador--` subtrai 1, muito usados em laços. Já os operadores compostos combinam operação e atribuição: `total += 10` equivale a `total = total + 10`, e existem também `-=`, `*=`, `/=` e `%=`. Eles deixam o código mais curto e evitam repetir o nome da variável, reduzindo a chance de digitar o nome errado na atualização. Um cuidado: decimais em computador têm imprecisões, como `0.1 + 0.2` resultar em `0.30000000000000004`; em dinheiro, trabalha-se com centavos inteiros ou arredondamentos."
],
"code": """let preco = 120;
let desconto = 30;
let precoFinal = preco - desconto;
console.log("Preço final:", precoFinal);

console.log("7 / 2 =", 7 / 2);
console.log("7 % 2 =", 7 % 2);
console.log("2 ** 10 =", 2 ** 10);
console.log("2 + 3 * 4 =", 2 + 3 * 4);
console.log("(2 + 3) * 4 =", (2 + 3) * 4);

let minutosTotais = 135;
let horas = Math.floor(minutosTotais / 60);
let minutos = minutosTotais % 60;
console.log(`${minutosTotais} minutos = ${horas}h${minutos}min`);
// Saída esperada:
// Preço final: 90
// 7 / 2 = 3.5
// 7 % 2 = 1
// 2 ** 10 = 1024
// 2 + 3 * 4 = 14
// (2 + 3) * 4 = 20
// 135 minutos = 2h15min""",
"code_explanation": [
"`preco - desconto` — subtração comum guardada em `precoFinal`; os valores originais não são alterados.",
"`7 / 2` resulta em `3.5` — a divisão não trunca; para a parte inteira, usa-se `Math.floor`, como mais abaixo.",
"`7 % 2` resulta em `1` — é o resto da divisão, não uma porcentagem.",
"`2 + 3 * 4` é `14` — a multiplicação tem precedência sobre a soma; os parênteses na linha seguinte forçam a outra ordem, dando 20.",
"`minutosTotais % 60` — o resto da divisão por 60 são os minutos que sobram depois de retirar as horas inteiras."
],
"example2_title": "Dividindo a conta do restaurante",
"example2_context": "Quatro amigos jantaram juntos e querem dividir a conta igualmente, já incluindo os 10% de serviço. Um deles pagou com um vale de R$ 50, e o grupo quer saber quanto cada um deve transferir para quem pagou.",
"code2": """let conta = 280;
let servico = conta * 0.10;
let totalComServico = conta + servico;
let pessoas = 4;
let porPessoa = totalComServico / pessoas;

console.log("Conta:", conta);
console.log("Serviço (10%):", servico);
console.log("Total:", totalComServico);
console.log("Por pessoa:", porPessoa);

let vale = 50;
let restantePorPessoa = porPessoa - vale / pessoas;
console.log("Descontando o vale, cada um paga:", restantePorPessoa);
// Saída esperada:
// Conta: 280
// Serviço (10%): 28
// Total: 308
// Por pessoa: 77
// Descontando o vale, cada um paga: 64.5""",
"example2_explanation": "A porcentagem vira multiplicação por decimal: 10% é `0.10`. Cada etapa guarda seu resultado em uma variável com nome claro, o que torna a conta auditável — se alguém questionar o valor, basta exibir as parcelas. Repare que o vale é dividido entre as quatro pessoas antes de ser abatido da parte de cada um; escrever `porPessoa - vale / pessoas` funciona pela precedência, mas parênteses deixariam a intenção ainda mais evidente.",
"hands_on": [
"No console, calcule `15 % 4` e `15 % 5` e interprete os restos obtidos.",
"Teste `3 ** 3` e compare com `3 * 3 * 3` para confirmar a equivalência.",
"Calcule `10 - 2 * 3` e `(10 - 2) * 3` e explique a diferença entre os resultados.",
"Declare `let contador = 0;`, aplique `contador++` três vezes exibindo o valor a cada vez.",
"Declare `let total = 100;` e use `total += 25;`, `total -= 10;` e `total *= 2;`, conferindo cada etapa.",
"Teste `0.1 + 0.2` no console e observe a imprecisão dos decimais."
],
"exercise": "Uma viagem de 450 km será feita em um carro que consome 1 litro a cada 12 km. Declare as variáveis `distancia` e `consumoPorLitro`, calcule quantos litros serão gastos e, sabendo que o litro custa R$ 5.80, calcule o custo total do combustível. Exiba os dois resultados com rótulos. Os valores esperados são 37.5 litros e R$ 217.5.",
"solution_code": """let distancia = 450;
let consumoPorLitro = 12;
let litros = distancia / consumoPorLitro;
let precoDoLitro = 5.8;
let custoTotal = litros * precoDoLitro;
console.log("Litros necessários:", litros);
console.log("Custo do combustível: R$", custoTotal);
// Saída esperada:
// Litros necessários: 37.5
// Custo do combustível: R$ 217.5""",
"solution_explanation": "A divisão da distância pelo consumo dá os litros, e a multiplicação pelo preço dá o custo. Separar as duas etapas em variáveis nomeadas facilita conferir cada número: 450 ÷ 12 = 37,5 e 37,5 × 5,8 = 217,5. Se o resultado viesse como texto colado, o culpado seria um número entre aspas em alguma variável.",
"challenge": "Calcule quantas caixas de 12 ovos são necessárias para embalar 100 ovos e quantos ovos sobram fora das caixas cheias, usando divisão com `Math.floor` e o operador `%`. Exiba os dois valores e confira se caixas × 12 + sobra = 100.",
"common_error": "O erro mais comum é confundir `%` com porcentagem: `50 % 10` é 0 (o resto de 50 dividido por 10), e não “10% de 50”. Para porcentagem, multiplique pelo decimal correspondente. Outro deslize é esquecer a precedência e escrever `media = nota1 + nota2 / 2`, que divide só a segunda nota; a média correta pede parênteses: `(nota1 + nota2) / 2`.",
"quiz": [
{"question": "Quanto vale `17 % 5` e o que esse operador representa?", "answer": "Vale 2, o resto da divisão de 17 por 5.", "explanation": "17 = 3 × 5 + 2; o % devolve o 2 que sobra."},
{"question": "Qual é o resultado de `4 + 2 ** 3 * 2`?", "answer": "20, pois a potência vem primeiro (8), depois a multiplicação (16) e por fim a soma (4 + 16).", "explanation": "Precedência: potência, depois multiplicação/divisão/resto, depois soma/subtração."},
{"question": "O que `total += 15` faz?", "answer": "Equivale a `total = total + 15`: soma 15 ao valor atual e guarda o resultado.", "explanation": "É o operador de atribuição composta; existem também -=, *=, /= e %=."}
],
"summary": "Os operadores aritméticos são `+`, `-`, `*`, `/`, `%` (resto) e `**` (potência), com precedência matemática que os parênteses podem alterar. Atalhos como `++` e `+=` atualizam variáveis de forma concisa. Decimais têm pequenas imprecisões, então dinheiro pede cuidado extra com arredondamento.",
"next_bridge": "Calcular é metade do trabalho; a outra metade é comparar. Na próxima aula, vamos aos operadores de comparação e à igualdade estrita, que decide se dois valores são realmente iguais."
},
{
"number": 8,
"title": "Comparações e igualdade estrita",
"objective": "Ao final desta aula, você saberá comparar valores com os operadores relacionais, diferenciar a igualdade frouxa `==` da estrita `===` e entender por que a estrita é a escolha padrão em código moderno.",
"explanation": [
"Comparar é fazer uma pergunta cuja resposta é um boolean: `idade >= 18` resulta em `true` ou `false`. Os operadores relacionais são `>` (maior), `<` (menor), `>=` (maior ou igual) e `<=` (menor ou igual). Eles funcionam com números e também com strings, comparando em ordem alfabética — `\"banana\" > \"abacaxi\"` é `true` —, embora comparar textos tenha armadilhas com maiúsculas e acentos. Esses booleanos são a matéria-prima das decisões que veremos com `if`.",
"Para igualdade, o JavaScript oferece dois operadores, e a diferença importa. O `==` (igualdade frouxa) converte os tipos antes de comparar: `\"5\" == 5` é `true`, porque a string é convertida em número. O `===` (igualdade estrita) exige mesmo tipo e mesmo valor: `\"5\" === 5` é `false`. A conversão automática do `==` gera resultados surpreendentes — `0 == \"\"` é `true`, `null == undefined` é `true` — e é fonte clássica de bugs. A recomendação moderna é simples: use sempre `===` e seu oposto `!==`.",
"O operador de diferença segue a mesma lógica: `!=` é a versão frouxa e `!==` é a estrita. Assim, `status !== \"pago\"` pergunta se o status é diferente do texto \"pago\" sem conversões escondidas. Também vale notar que comparar decimais calculados pode falhar por imprecisão: `0.1 + 0.2 === 0.3` é `false`, porque a soma produz 0.30000000000000004. Nesses casos, compara-se a diferença com uma margem pequena, ou trabalha-se com inteiros, como centavos.",
"Um erro de digitação especialmente cruel é usar `=` (atribuição) no lugar de `===` (comparação): `if (idade = 18)` não compara, ele atribui 18 à variável e o resultado é considerado verdadeiro, executando o bloco sempre. O JavaScript não acusa erro, então a revisão visual importa. Outra confusão frequente é encadear comparações como na matemática: `18 <= idade <= 65` não funciona como esperado, porque a primeira comparação vira `true` ou `false` e é esse boolean que entra na segunda; para intervalos, combinam-se duas comparações com o operador lógico `&&`, tema da próxima aula."
],
"code": """let idade = 20;
console.log("Maior de idade?", idade >= 18);
console.log("Exatamente 20?", idade === 20);
console.log("Diferente de 18?", idade !== 18);

console.log('"5" == 5 ->', "5" == 5);
console.log('"5" === 5 ->', "5" === 5);
console.log('0 == "" ->', 0 == "");
console.log('0 === "" ->', 0 === "");

let preco = 49.9;
let limite = 50;
console.log("Dentro do orçamento?", preco <= limite);
console.log("0.1 + 0.2 === 0.3 ->", 0.1 + 0.2 === 0.3);
// Saída esperada:
// Maior de idade? true
// Exatamente 20? true
// Diferente de 18? true
// "5" == 5 -> true
// "5" === 5 -> false
// 0 == "" -> true
// 0 === "" -> false
// Dentro do orçamento? true
// 0.1 + 0.2 === 0.3 -> false""",
"code_explanation": [
"`idade >= 18` — pergunta relacional cuja resposta é um boolean, pronto para alimentar uma decisão.",
"`idade === 20` — igualdade estrita: mesmo tipo (number) e mesmo valor, resultado `true`.",
"`\"5\" == 5` é `true`, mas `\"5\" === 5` é `false` — o `==` converte a string em número antes de comparar; o `===` não converte nada.",
"`0 == \"\"` é `true` — exemplo de conversão surpreendente do `==` que justifica evitá-lo.",
"`0.1 + 0.2 === 0.3` é `false` — imprecisão dos decimais; não é erro de lógica, é a representação binária dos números."
],
"example2_title": "Conferindo a senha e o estoque",
"example2_context": "Um sistema simples precisa verificar se a senha digitada é exatamente a cadastrada e se ainda há unidades de um produto em estoque, antes de liberar a venda.",
"code2": """let senhaDigitada = "abc123";
let senhaCadastrada = "abc123";
let estoque = 0;

console.log("Senha correta?", senhaDigitada === senhaCadastrada);
console.log("Senha com maiúscula confere?", "Abc123" === senhaCadastrada);
console.log("Tem estoque?", estoque > 0);
console.log("Estoque zerado?", estoque === 0);

let quantidadePedida = "2";
console.log("Pedido igual a 2 (estrito)?", quantidadePedida === 2);
console.log("Pedido convertido igual a 2?", Number(quantidadePedida) === 2);
// Saída esperada:
// Senha correta? true
// Senha com maiúscula confere? false
// Tem estoque? false
// Estoque zerado? true
// Pedido igual a 2 (estrito)? false
// Pedido convertido igual a 2? true""",
"example2_explanation": "Comparações de texto são sensíveis a maiúsculas: `\"Abc123\"` não é igual a `\"abc123\"`, como deve ser em uma senha. O caso da quantidade mostra o fluxo saudável: o dado chegou como string, a comparação estrita denunciou a diferença de tipo e a conversão explícita com `Number` resolveu. Se tivéssemos usado `==`, o problema de tipo passaria despercebido e poderia explodir mais tarde, em um cálculo.",
"hands_on": [
"No console, teste `10 > 5`, `10 < 5`, `10 >= 10` e `10 <= 9` e confira cada boolean.",
"Compare `\"10\" == 10` e `\"10\" === 10` e explique a diferença em voz alta.",
"Teste `null == undefined` e `null === undefined` para ver a conversão em ação.",
"Compare textos: `\"casa\" === \"Casa\"` e `\"banana\" > \"abacaxi\"`.",
"Teste `0.1 + 0.2` sozinho e depois a comparação com `0.3` para ver a imprecisão.",
"Declare `let nota = 7;` e exiba `nota >= 7` e `nota !== 7` com rótulos."
],
"exercise": "Declare `let temperatura = 31;` e `let limiteConforto = 28;`. Exiba três respostas booleanas com rótulos: se a temperatura está acima do limite, se é exatamente 31 e se é diferente de 25. Depois declare `let temperaturaTexto = \"31\";` e exiba a comparação estrita dela com 31 e a comparação após converter com `Number`.",
"solution_code": """let temperatura = 31;
let limiteConforto = 28;
console.log("Acima do limite?", temperatura > limiteConforto);
console.log("Exatamente 31?", temperatura === 31);
console.log("Diferente de 25?", temperatura !== 25);

let temperaturaTexto = "31";
console.log("Texto === 31?", temperaturaTexto === 31);
console.log("Convertido === 31?", Number(temperaturaTexto) === 31);
// Saída esperada: true, true, true, false, true""",
"solution_explanation": "As três primeiras comparações são diretas entre números. A quarta mostra a igualdade estrita recusando a string `\"31\"`, e a quinta mostra a conversão explícita resolvendo. Esse padrão — converter na entrada e comparar com `===` — é o que você usará em formulários reais.",
"challenge": "Declare `let saldo = 150;` e `let valorDaCompra = 150;`. Exiba se o saldo é suficiente para a compra usando `>=`, e depois mude o valor da compra para 150.01 e exiba de novo. Reflita sobre por que `>=` é o operador certo aqui, e não apenas `>`.",
"common_error": "O erro mais perigoso é digitar `=` em vez de `===` dentro de uma condição, atribuindo em vez de comparar, sem nenhum aviso do JavaScript. O segundo é usar `==` por hábito e ser surpreendido por conversões como `0 == \"\"`. A defesa é dupla: adotar `===` e `!==` como padrão absoluto e, ao revisar código, procurar visualmente comparações com um único sinal de igual.",
"quiz": [
{"question": "Por que `\"5\" === 5` é false, mas `\"5\" == 5` é true?", "answer": "Porque o === exige mesmo tipo e valor, enquanto o == converte a string em número antes de comparar.", "explanation": "A conversão automática do == gera surpresas; por isso o padrão moderno é o ===."},
{"question": "Qual operador verifica se um status é diferente de \"pago\" sem conversões?", "answer": "O !==, como em `status !== \"pago\"`.", "explanation": "É a versão estrita do !=, sem conversão de tipos."},
{"question": "Por que `0.1 + 0.2 === 0.3` é false?", "answer": "Por imprecisão na representação decimal: a soma resulta em 0.30000000000000004.", "explanation": "Para dinheiro, prefira centavos inteiros ou comparações com margem."}
],
"summary": "Comparações produzem booleanos com `>`, `<`, `>=` e `<=`. Para igualdade, use sempre `===` e `!==`, que não convertem tipos e evitam surpresas do `==`. Cuidado com `=` no lugar de comparação e com a imprecisão de decimais em igualdades exatas.",
"next_bridge": "Uma comparação sozinha responde uma pergunta; programas reais combinam várias: “maior de idade E com documento”, “sábado OU domingo”. Na próxima aula, os operadores lógicos fazem essas combinações."
},
{
"number": 9,
"title": "Operadores lógicos",
"objective": "Ao final desta aula, você saberá combinar condições com `&&` (e), `||` (ou) e `!` (não), montar verificações de intervalo e entender a avaliação de curto-circuito.",
"explanation": [
"Os operadores lógicos combinam booleanos. O `&&` (E) só resulta em `true` se os dois lados forem verdadeiros: `idade >= 18 && temDocumento` exige as duas condições. O `||` (OU) resulta em `true` se pelo menos um lado for verdadeiro: `ehSabado || ehDomingo` cobre o fim de semana inteiro. E o `!` (NÃO) inverte o valor: `!estaChovendo` é `true` quando não está chovendo. Com esses três, qualquer regra de negócio vira uma expressão.",
"Intervalos são o uso mais comum do `&&`: para saber se uma nota está entre 0 e 10, escreve-se `nota >= 0 && nota <= 10`. Como vimos, a forma matemática `0 <= nota <= 10` não funciona em JavaScript. Da mesma forma, uma faixa etária de desconto, como “entre 12 e 17 anos”, vira `idade >= 12 && idade <= 17`. Cada lado da combinação é uma comparação completa, com sua variável repetida — é verboso, mas explícito e sem ambiguidade.",
"Quando `&&` e `||` aparecem juntos, o `&&` tem precedência e é avaliado primeiro, como a multiplicação antes da soma. Em `a || b && c`, o JavaScript entende `a || (b && c)`. Para não depender de memória — nem da sua, nem de quem lê —, use parênteses para agrupar as intenções: `(ehFeriado || ehDomingo) && lojaAberta` deixa claro que o feriado ou domingo só importa se a loja estiver aberta. Parênteses em condições complexas são sinal de código cuidadoso, não de insegurança.",
"Por fim, a avaliação de curto-circuito: o JavaScript para de avaliar assim que o resultado está decidido. Em `false && qualquerCoisa`, o lado direito nem é executado, porque o resultado já será `false`; em `true || qualquerCoisa`, idem. Isso é útil para proteger acessos: `usuario && usuario.nome` só tenta ler o nome se o usuário existir. Também explica por que `||` aparece para valores padrão, como `nomeDigitado || \"Visitante\"`, que usa o texto alternativo quando o primeiro valor é vazio — comportamento que detalharemos ao estudar valores truthy e falsy."
],
"code": """let idade = 16;
let temAutorizacao = true;

let podeEntrar = idade >= 18 || temAutorizacao;
console.log("Pode entrar?", podeEntrar);

let nota = 8.5;
let notaValida = nota >= 0 && nota <= 10;
console.log("Nota dentro do intervalo?", notaValida);

let estaChovendo = false;
console.log("Dá para pedalar?", !estaChovendo);

let ehSabado = true;
let ehDomingo = false;
let lojaAberta = true;
console.log("Comprar no fim de semana?", (ehSabado || ehDomingo) && lojaAberta);

let descontoAplicavel = idade >= 12 && idade <= 17;
console.log("Tem desconto de estudante?", descontoAplicavel);
// Saída esperada:
// Pode entrar? true
// Nota dentro do intervalo? true
// Dá para pedalar? true
// Comprar no fim de semana? true
// Tem desconto de estudante? true""",
"code_explanation": [
"`idade >= 18 || temAutorizacao` — com `||`, basta um lado verdadeiro: a idade não basta, mas a autorização resolve.",
"`nota >= 0 && nota <= 10` — intervalo montado com duas comparações completas ligadas por `&&`.",
"`!estaChovendo` — o `!` inverte `false` para `true`; lê-se “não está chovendo”.",
"`(ehSabado || ehDomingo) && lojaAberta` — os parênteses garantem que o “ou” seja resolvido antes do “e”.",
"`idade >= 12 && idade <= 17` — faixa etária do desconto; repare na variável repetida dos dois lados."
],
"example2_title": "Liberando o frete grátis",
"example2_context": "Uma loja oferece frete grátis quando o pedido passa de R$ 150 ou quando o cliente é assinante do clube de vantagens — mas nunca para entregas em área rural, onde há taxa extra obrigatória.",
"code2": """let totalPedido = 120;
let ehAssinante = true;
let areaRural = false;

let freteGratis = (totalPedido > 150 || ehAssinante) && !areaRural;
console.log("Frete grátis?", freteGratis);

totalPedido = 200;
ehAssinante = false;
areaRural = true;
freteGratis = (totalPedido > 150 || ehAssinante) && !areaRural;
console.log("Segundo cenário, frete grátis?", freteGratis);

let nomeCliente = "";
let nomeExibido = nomeCliente || "Visitante";
console.log("Olá,", nomeExibido);
// Saída esperada:
// Frete grátis? true
// Segundo cenário, frete grátis? false
// Olá, Visitante""",
"example2_explanation": "A regra inteira cabe em uma expressão: o parêntese reúne os dois caminhos para o benefício (valor alto ou assinatura) e o `&& !areaRural` funciona como trava final. No segundo cenário, mesmo com pedido de R$ 200, a área rural bloqueia o frete grátis — exatamente o comportamento desejado. A última parte mostra o `||` como valor padrão: texto vazio é considerado falso, então entra \"Visitante\".",
"hands_on": [
"No console, monte a tabela mental: teste `true && false`, `true || false`, `!true` e `!false`.",
"Declare `let hora = 14;` e verifique se está no horário comercial com `hora >= 9 && hora < 18`.",
"Mude `hora` para 20 e confirme que a mesma expressão passa a dar `false`.",
"Teste `false && console.log(\"não aparece\")` e observe o curto-circuito em ação.",
"Teste `\"\" || \"padrão\"` e `\"Ana\" || \"padrão\"` para ver o valor padrão funcionando.",
"Combine três condições com parênteses: fim de semana, sol e folga, para decidir um passeio."
],
"exercise": "Declare `let temperatura = 26;`, `let umidade = 40;` e `let ventoForte = false;`. Crie a variável `diaAgradavel` que seja verdadeira quando a temperatura estiver entre 20 e 28 graus, a umidade for menor que 60 e não houver vento forte. Exiba o resultado e depois mude a temperatura para 33 e recalcule, exibindo novamente.",
"solution_code": """let temperatura = 26;
let umidade = 40;
let ventoForte = false;

let diaAgradavel = temperatura >= 20 && temperatura <= 28 && umidade < 60 && !ventoForte;
console.log("Dia agradável?", diaAgradavel);

temperatura = 33;
diaAgradavel = temperatura >= 20 && temperatura <= 28 && umidade < 60 && !ventoForte;
console.log("Com 33 graus, dia agradável?", diaAgradavel);
// Saída esperada:
// Dia agradável? true
// Com 33 graus, dia agradável? false""",
"solution_explanation": "A expressão encadeia quatro condições com `&&`: as duas do intervalo de temperatura, o limite de umidade e a negação do vento. Como o `&&` exige tudo verdadeiro, basta a temperatura sair da faixa para o resultado virar `false`. Repetir a expressão após a mudança mostra que booleanos guardados não se atualizam sozinhos — é preciso recalcular.",
"challenge": "Um cinema dá meia-entrada para estudantes com carteirinha ou para pessoas com 60 anos ou mais, exceto aos sábados à noite. Declare variáveis para idade, estudante, temCarteirinha, ehSabado e ehNoite, monte a expressão completa com parênteses e teste dois cenários diferentes.",
"common_error": "O erro clássico é escrever o intervalo como na matemática, `0 <= nota <= 10`, que o JavaScript avalia em etapas e produz resultado enganoso sem avisar. Outro deslize é trocar `&&` por um único `&`, ou `||` por `|`, que são operadores diferentes (bit a bit) e geram comportamentos estranhos. E há a confusão entre “e” e “ou” na linguagem natural: “desconto para idosos e estudantes” na fala costuma significar `||` no código, pois basta pertencer a um dos grupos.",
"quiz": [
{"question": "Quando `a && b` resulta em true?", "answer": "Somente quando a e b são ambos verdadeiros.", "explanation": "Se qualquer lado for false, o resultado é false — e o lado direito nem é avaliado."},
{"question": "Como verificar se `idade` está entre 12 e 17, inclusive?", "answer": "Com `idade >= 12 && idade <= 17`.", "explanation": "A forma encadeada 12 <= idade <= 17 não funciona em JavaScript."},
{"question": "O que `nome || \"Visitante\"` produz quando nome é uma string vazia?", "answer": "Produz \"Visitante\", porque string vazia é considerada falsa e o || passa ao próximo valor.", "explanation": "É o padrão de valor padrão com curto-circuito."}
],
"summary": "Os operadores `&&`, `||` e `!` combinam e invertem condições, permitindo intervalos, regras com alternativas e negações. Parênteses deixam o agrupamento explícito, e o curto-circuito evita avaliações desnecessárias, servindo também para valores padrão com `||`.",
"next_bridge": "Você já sabe montar condições completas, mas ainda só as exibe. Na próxima aula, o `if` entra em cena para o programa agir de forma diferente conforme a resposta da condição."
},
{
"number": 10,
"title": "Condições com if",
"objective": "Ao final desta aula, você saberá usar a estrutura `if` para executar um bloco de código apenas quando uma condição for verdadeira, entendendo blocos, indentação e o fluxo de execução.",
"explanation": [
"Até aqui, seus programas executavam todas as linhas, sempre na mesma ordem. O `if` quebra essa linearidade: ele testa uma condição e só executa o bloco seguinte se ela for verdadeira. A sintaxe é `if (condição) { ... }` — a condição entre parênteses, o bloco entre chaves. Se a condição for falsa, o bloco é simplesmente pulado e o programa continua depois das chaves, como se aquelas linhas não existissem naquela execução.",
"A condição pode ser qualquer expressão que resulte em boolean: uma comparação, uma combinação com operadores lógicos ou uma variável booleana. É aqui que as aulas anteriores se encontram: `if (idade >= 18 && temDocumento)` usa comparação e lógica para decidir. Também é possível usar valores que não são booleanos — uma string não vazia conta como verdadeira, por exemplo —, mas, por clareza, prefira condições explicitamente booleanas enquanto estiver aprendendo.",
"As chaves delimitam o bloco, e a indentação — o recuo das linhas internas — é o que torna a estrutura legível para pessoas. O JavaScript ignora os espaços, mas quem lê o código depende deles para enxergar o que está dentro e o que está fora do `if`. Omitir as chaves quando há uma única linha é permitido, porém arriscado: ao adicionar uma segunda linha depois, ela ficará fora do bloco sem que nada avise. A prática segura é usar chaves sempre.",
"Dentro do bloco, pode ir qualquer código: exibir mensagens, alterar variáveis, chamar funções e até outro `if` aninhado. Um padrão comum é declarar uma variável antes, com um valor padrão, e alterá-la dentro do `if` quando a condição se confirma — por exemplo, começar com `let mensagem = \"Acesso negado\"` e trocar para `\"Bem-vindo\"` se a senha conferir. Assim, o restante do programa trabalha com a variável já decidida, sem precisar repetir a condição."
],
"code": """let saldo = 250;
let valorSaque = 200;

console.log("Saldo antes:", saldo);

if (valorSaque <= saldo) {
  saldo = saldo - valorSaque;
  console.log("Saque realizado:", valorSaque);
}

if (saldo < 100) {
  console.log("Atenção: saldo baixo!");
}

console.log("Saldo final:", saldo);
// Saída esperada:
// Saldo antes: 250
// Saque realizado: 200
// Atenção: saldo baixo!
// Saldo final: 50""",
"code_explanation": [
"`if (valorSaque <= saldo) {` — a condição compara o saque com o saldo; sendo verdadeira (200 <= 250), o bloco executa.",
"`saldo = saldo - valorSaque;` — dentro do bloco, o saldo é atualizado; se a condição fosse falsa, essa linha seria pulada.",
"`if (saldo < 100) {` — um segundo `if` independente, que testa o saldo já atualizado (50) e dispara o aviso.",
"`console.log(\"Saldo final:\", saldo);` — fora de qualquer bloco, executa sempre, mostrando o resultado das decisões.",
"A indentação de dois espaços dentro das chaves mostra visualmente o que pertence a cada `if`."
],
"example2_title": "Avisando sobre o vencimento da fatura",
"example2_context": "Um aplicativo financeiro verifica quantos dias faltam para a fatura vencer e exibe avisos diferentes conforme a urgência: vencida, vence hoje ou vence em breve.",
"code2": """let diasParaVencer = 0;
let mensagem = "Fatura em dia.";

if (diasParaVencer < 0) {
  mensagem = "Fatura vencida! Regularize o quanto antes.";
}

if (diasParaVencer === 0) {
  mensagem = "Sua fatura vence hoje.";
}

if (diasParaVencer > 0 && diasParaVencer <= 3) {
  mensagem = "Sua fatura vence em breve.";
}

console.log(mensagem);
// Saída esperada: Sua fatura vence hoje.""",
"example2_explanation": "Aqui três `if`s independentes testam situações que se excluem mutuamente, e cada um pode trocar a mensagem padrão. Como `diasParaVencer` é 0, apenas o segundo bloco executa. O padrão “valor padrão mais ajustes condicionais” é muito usado porque o restante do programa só precisa exibir `mensagem`, sem saber qual regra a definiu. Na aula 12, veremos como o `else if` expressa essa exclusão de forma ainda mais clara e eficiente.",
"hands_on": [
"No console, declare `let idade = 15;` e um `if (idade >= 18)` que exiba “Maior de idade”; observe que nada aparece.",
"Mude `idade` para 21, reexecute o mesmo `if` e veja a mensagem surgir.",
"Declare `let chovendo = true;` e um `if (chovendo)` que recomende levar guarda-chuva.",
"Combine condições: exiba “Pode viajar” apenas se `temPassaporte && temPassagem` for verdadeiro.",
"Teste um `if` sem chaves com duas linhas e perceba que a segunda executa sempre; depois corrija com chaves.",
"Crie uma variável `status` com valor padrão e altere-a dentro de um `if` conforme um estoque zerado."
],
"exercise": "Declare `let pontos = 850;`. Se os pontos forem maiores ou iguais a 1000, exiba “Você ganhou um brinde!”; se forem maiores ou iguais a 500, exiba “Você tem desconto de 10%.”. Use dois `if`s independentes e, ao final, exiba sempre “Obrigado pela preferência.”. Com 850 pontos, apenas a segunda e a última mensagens devem aparecer.",
"solution_code": """let pontos = 850;

if (pontos >= 1000) {
  console.log("Você ganhou um brinde!");
}

if (pontos >= 500) {
  console.log("Você tem desconto de 10%.");
}

console.log("Obrigado pela preferência.");
// Saída esperada:
// Você tem desconto de 10%.
// Obrigado pela preferência.""",
"solution_explanation": "Os dois `if`s são independentes: o primeiro falha (850 < 1000) e é pulado; o segundo passa e exibe o desconto. A mensagem final, fora dos blocos, aparece sempre. Note que, com 1200 pontos, as duas mensagens de benefício apareceriam — comportamento que pode ou não ser desejado, e que o `else if` da aula 12 ajuda a controlar.",
"challenge": "Simule um semáforo com a variável `cor` valendo \"verde\", \"amarelo\" ou \"vermelho\" e três `if`s exibindo a ação correspondente (siga, atenção, pare). Teste trocando o valor da variável e reexecutando o código para as três cores.",
"common_error": "O erro mais comum é colocar ponto e vírgula logo após o parêntese da condição: `if (idade >= 18); { ... }` — o bloco passa a executar sempre, porque o `if` termina no ponto e vírgula e as chaves viram um bloco solto. Outro deslize é usar `=` em vez de `===` na condição, atribuindo em vez de comparar. E há o clássico esquecimento de fechar as chaves, que gera SyntaxError apontando para o fim do código.",
"quiz": [
{"question": "O que acontece com o bloco de um `if` quando a condição é falsa?", "answer": "Ele é pulado por completo e a execução continua após as chaves.", "explanation": "Nenhuma linha interna roda; variáveis que seriam alteradas mantêm o valor anterior."},
{"question": "Por que usar chaves mesmo quando o bloco tem uma única linha?", "answer": "Porque, ao adicionar linhas depois, elas ficam dentro do bloco; sem chaves, só a primeira linha é condicional.", "explanation": "É uma proteção contra um erro silencioso muito comum em manutenção."},
{"question": "Qual o problema de `if (idade = 18) { ... }`?", "answer": "Ele atribui 18 à variável em vez de comparar, e o bloco executa como se a condição fosse verdadeira.", "explanation": "Comparação de igualdade usa ===; o = sozinho é atribuição."}
],
"summary": "O `if` executa seu bloco apenas quando a condição é verdadeira, pulando-o caso contrário. Condições combinam comparações e operadores lógicos, chaves delimitam o bloco e a indentação revela a estrutura. Um padrão útil é partir de um valor padrão e ajustá-lo dentro do `if`.",
"next_bridge": "E quando a condição é falsa e você quer executar outra coisa, em vez de simplesmente pular? Na próxima aula, o `else` apresenta o caminho alternativo."
}
,{
"number": 11,
"title": "if e else",
"objective": "Ao final desta aula, você saberá usar o `else` para definir o caminho alternativo de uma decisão, garantindo que exatamente um dos dois blocos execute e evitando condições invertidas repetidas.",
"explanation": [
"O `else` completa o `if` com um plano B: se a condição for verdadeira, executa o primeiro bloco; se for falsa, executa o bloco do `else`. Nunca os dois, nunca nenhum — exatamente um caminho é tomado. A sintaxe é `if (condição) { ... } else { ... }`, sem condição no `else`, porque ele representa justamente “todos os outros casos”. Essa garantia de exclusividade é o que torna a estrutura tão útil para decisões de sim ou não.",
"Sem o `else`, seria preciso escrever um segundo `if` com a condição invertida, como `if (idade >= 18)` e depois `if (idade < 18)`. Além de repetitivo, isso é frágil: se a regra mudar — por exemplo, a maioridade passar a ser conferida com outra variável —, é fácil atualizar um `if` e esquecer o outro, criando situações em que os dois blocos executam ou nenhum. Com `else`, a inversão é automática e a regra mora em um único lugar.",
"O `else` também organiza a atribuição de valores: declarar uma variável e preenchê-la em cada ramo, como em `let acesso; if (senhaCorreta) { acesso = \"liberado\"; } else { acesso = \"negado\"; }`. Como um dos ramos sempre executa, a variável nunca fica `undefined`. Esse padrão aparece em mensagens de status, preços com ou sem desconto e qualquer resultado que dependa de uma pergunta binária.",
"Vale pensar na condição pela pergunta mais natural de ler. `if (estoque > 0) { mostrar botão comprar } else { mostrar esgotado }` lê melhor do que começar pela negação. Evite condições duplamente negadas, como `if (!naoTemEstoque)`, que obrigam o leitor a inverter mentalmente duas vezes. E lembre: o `else` pertence ao `if` imediatamente anterior; indentação consistente deixa esse pareamento visível e evita confusão quando há vários `if`s seguidos."
],
"code": """let idade = 17;

if (idade >= 18) {
  console.log("Pode tirar a carteira de motorista.");
} else {
  console.log("Ainda não pode tirar a carteira.");
  console.log("Faltam " + (18 - idade) + " ano(s).");
}

let senhaDigitada = "segredo";
let senhaCorreta = "segredo";
let acesso;

if (senhaDigitada === senhaCorreta) {
  acesso = "liberado";
} else {
  acesso = "negado";
}

console.log("Acesso:", acesso);
// Saída esperada:
// Ainda não pode tirar a carteira.
// Faltam 1 ano(s).
// Acesso: liberado""",
"code_explanation": [
"`if (idade >= 18) { ... } else { ... }` — com 17 anos, a condição é falsa e quem executa é o bloco do `else`.",
"`console.log(\"Faltam \" + (18 - idade) + \" ano(s).\")` — o `else` pode ter quantas linhas forem necessárias, incluindo cálculos.",
"`let acesso;` — variável declarada sem valor, que será preenchida em um dos dois ramos.",
"`if (senhaDigitada === senhaCorreta)` — comparação estrita decidindo o ramo; senhas iguais levam ao primeiro bloco.",
"Como um ramo sempre executa, `acesso` nunca chega `undefined` à exibição final."
],
"example2_title": "Aplicando o desconto de aniversário",
"example2_context": "Uma livraria dá 15% de desconto para clientes no mês do aniversário. O caixa precisa calcular o valor final e mostrar uma mensagem adequada nos dois casos: com e sem desconto.",
"code2": """let precoLivro = 80;
let mesAniversario = true;
let precoFinal;
let mensagem;

if (mesAniversario) {
  precoFinal = precoLivro * 0.85;
  mensagem = "Desconto de aniversário aplicado!";
} else {
  precoFinal = precoLivro;
  mensagem = "Preço normal. Volte no seu aniversário!";
}

console.log(mensagem);
console.log("Total a pagar: R$", precoFinal);
// Saída esperada:
// Desconto de aniversário aplicado!
// Total a pagar: R$ 68""",
"example2_explanation": "Os dois ramos preenchem as mesmas variáveis, `precoFinal` e `mensagem`, cada um com os valores do seu cenário. Depois da estrutura, o restante do código não precisa saber se houve desconto: apenas exibe o que foi decidido. Trocar `mesAniversario` para `false` faz o outro ramo executar, com total de R$ 80 — teste isso no console para ver a exclusividade dos caminhos.",
"hands_on": [
"No console, declare `let numero = 7;` e use `if (numero % 2 === 0)` com `else` para dizer se é par ou ímpar.",
"Troque o número para 10 e reexecute, confirmando que o outro ramo é tomado.",
"Declare `let logado = false;` e exiba “Bem-vindo de volta” ou “Faça login para continuar” conforme o caso.",
"Simule uma nota: se `nota >= 7`, exiba “Aprovado”; senão, exiba quantos pontos faltaram.",
"Reescreva um código seu com dois `if`s invertidos usando `if` e `else` e compare a clareza.",
"Provoque o erro de escrever `else (condição)` e leia a mensagem de sintaxe."
],
"exercise": "Declare `let temperatura = 19;`. Se a temperatura for maior ou igual a 25, exiba “Dia quente, hidrate-se.”; senão, exiba “Temperatura amena.”. Depois declare `let temGuardaChuva = false;` e, usando outra estrutura `if`/`else`, exiba “Pode sair tranquilo.” se tiver guarda-chuva ou “Melhor esperar a chuva passar.” caso contrário, supondo que está chovendo.",
"solution_code": """let temperatura = 19;

if (temperatura >= 25) {
  console.log("Dia quente, hidrate-se.");
} else {
  console.log("Temperatura amena.");
}

let temGuardaChuva = false;

if (temGuardaChuva) {
  console.log("Pode sair tranquilo.");
} else {
  console.log("Melhor esperar a chuva passar.");
}
// Saída esperada:
// Temperatura amena.
// Melhor esperar a chuva passar.""",
"solution_explanation": "Cada decisão tem dois caminhos exclusivos, e em ambas o `else` é o ramo executado. Note que a segunda condição usa diretamente a variável booleana, sem comparação — `if (temGuardaChuva)` já pergunta se ela é verdadeira. Escrever `=== true` seria redundante.",
"challenge": "Um estacionamento cobra R$ 12 pela primeira hora e R$ 8 por hora adicional. Declare `let horas = 3;` e calcule o total usando `if`/`else`: se for só uma hora, o total é 12; senão, 12 mais 8 por cada hora extra. Teste também com `horas = 1`.",
"common_error": "O erro típico é escrever condição no `else`, como `else (idade < 18)`, o que gera SyntaxError — quem tem condição é o `if` (ou o `else if`, da próxima aula). Outro deslize é inverter a lógica sem perceber, colocando no primeiro bloco a ação do caso falso. A defesa é ler a estrutura em voz alta como frase: “se idade maior ou igual a 18, então..., senão...” e conferir se cada bloco combina com a sua parte da frase.",
"quiz": [
{"question": "Quantos blocos executam em um `if`/`else`?", "answer": "Exatamente um: o do if se a condição for verdadeira, o do else se for falsa.", "explanation": "Nunca os dois, nunca nenhum — é a garantia da estrutura."},
{"question": "Por que o `else` não tem condição própria?", "answer": "Porque ele representa todos os casos em que a condição do if é falsa.", "explanation": "Se precisar de outra condição, usa-se else if, tema da próxima aula."},
{"question": "Qual a vantagem do `else` sobre um segundo `if` com condição invertida?", "answer": "A regra fica em um só lugar, sem risco de os dois blocos executarem ou nenhum ao alterar a condição.", "explanation": "A inversão é automática e a manutenção é mais segura."}
],
"summary": "O `else` define o caminho alternativo do `if`, garantindo que exatamente um dos blocos execute. Ele elimina condições invertidas repetidas e permite preencher variáveis em cada ramo com segurança. Formule a condição pela pergunta mais natural e evite negações duplas.",
"next_bridge": "Decisões reais raramente têm só dois caminhos: uma nota pode ser excelente, boa, regular ou insuficiente. Na próxima aula, o `else if` encadeia vários caminhos em uma única decisão."
},
{
"number": 12,
"title": "else if e decisões em cadeia",
"objective": "Ao final desta aula, você saberá encadear condições com `else if` para decisões com vários caminhos, ordenando os testes corretamente e entendendo que apenas o primeiro ramo verdadeiro executa.",
"explanation": [
"Quando uma decisão tem mais de dois caminhos, o `else if` encadeia novos testes: `if (condição1) { ... } else if (condição2) { ... } else { ... }`. O JavaScript testa as condições de cima para baixo e executa o bloco da primeira que for verdadeira, ignorando todo o resto da cadeia. Se nenhuma passar, executa o `else` final, que funciona como rede de segurança para os casos não previstos nos testes.",
"A ordem dos testes é parte da lógica, não um detalhe. Considere faixas de nota: se você testar `nota >= 7` antes de `nota >= 9`, um aluno com 9,5 cairá no ramo do 7 e nunca chegará ao ramo de excelência, porque a primeira condição verdadeira vence. Por isso, em faixas crescentes, testa-se do maior para o menor — ou usam-se intervalos fechados com `&&`, como `nota >= 7 && nota < 9`, que funcionam em qualquer ordem, ao custo de expressões mais longas.",
"A cadeia também é mais eficiente e mais clara do que vários `if`s independentes quando os caminhos se excluem: assim que um ramo executa, os demais testes nem são avaliados. Com `if`s separados, todos os testes rodam e vários blocos podem executar, o que às vezes é desejado — como nos avisos independentes da aula 10 —, mas em classificação por faixas seria um bug: o aluno receberia “excelente”, “aprovado” e “regular” ao mesmo tempo.",
"Um cuidado final é garantir que a cadeia cubra todos os casos possíveis, seja com um `else` final, seja com testes que esgotem as possibilidades. Sem o `else`, um valor inesperado pode atravessar a cadeia sem produzir resposta alguma, e o programa segue silenciosamente com uma variável vazia. Ao montar a cadeia, pergunte-se: “que valores podem chegar aqui, e cada um deles tem um ramo?” — essa pergunta simples previne a maioria dos buracos de lógica."
],
"code": """let nota = 8.5;
let conceito;

if (nota >= 9) {
  conceito = "Excelente";
} else if (nota >= 7) {
  conceito = "Bom";
} else if (nota >= 5) {
  conceito = "Regular";
} else {
  conceito = "Insuficiente";
}

console.log("Nota:", nota, "- Conceito:", conceito);

let hora = 14;
let saudacao;

if (hora < 12) {
  saudacao = "Bom dia";
} else if (hora < 18) {
  saudacao = "Boa tarde";
} else {
  saudacao = "Boa noite";
}

console.log(saudacao + "!");
// Saída esperada:
// Nota: 8.5 - Conceito: Bom
// Boa tarde!""",
"code_explanation": [
"`if (nota >= 9)` — o teste mais exigente vem primeiro; 8,5 não passa e a cadeia continua.",
"`else if (nota >= 7)` — segundo teste; 8,5 passa aqui, o bloco executa e o resto da cadeia é ignorado.",
"`else if (nota >= 5)` e o `else` final — cobrem as faixas restantes, garantindo que `conceito` sempre receba um valor.",
"`if (hora < 12) ... else if (hora < 18)` — aqui a ordem é crescente: quem não é manhã e é antes das 18h é tarde, sem precisar repetir o limite inferior.",
"A ordem dos testes define as faixas; trocar a ordem sem ajustar as condições muda o comportamento."
],
"example2_title": "Classificando o índice de massa corporal",
"example2_context": "Uma clínica calcula o IMC dos pacientes e precisa classificá-lo em faixas: abaixo do peso, peso normal, sobrepeso e obesidade, cada uma com uma orientação resumida.",
"code2": """let peso = 82;
let altura = 1.75;
let imc = peso / (altura * altura);
let classificacao;

if (imc < 18.5) {
  classificacao = "Abaixo do peso";
} else if (imc < 25) {
  classificacao = "Peso normal";
} else if (imc < 30) {
  classificacao = "Sobrepeso";
} else {
  classificacao = "Obesidade";
}

console.log("IMC:", imc.toFixed(1));
console.log("Classificação:", classificacao);
// Saída esperada:
// IMC: 26.8
// Classificação: Sobrepeso""",
"example2_explanation": "As faixas do IMC são intervalos contíguos, e a cadeia crescente aproveita isso: cada `else if` só é alcançado por quem já falhou nos testes anteriores, então basta comparar com o limite superior de cada faixa. O método `toFixed(1)` formata o número com uma casa decimal para exibição, sem alterar o valor usado na classificação. Repare que o `else` final captura qualquer IMC de 30 para cima, sem precisar de um teste explícito.",
"hands_on": [
"No console, reproduza a cadeia de notas e teste com 9.5, 7, 5.5 e 3, conferindo cada conceito.",
"Inverta a ordem dos dois primeiros testes e veja um 9.5 cair no conceito errado; depois corrija.",
"Monte uma cadeia para a idade: criança (até 12), adolescente (até 17), adulto (até 59) e idoso.",
"Declare uma variável de velocidade e classifique: parado, lento, moderado ou rápido, com limites à sua escolha.",
"Remova o `else` final de uma cadeia e passe um valor fora das faixas para observar o silêncio do programa.",
"Reescreva a cadeia de notas usando intervalos com `&&` e compare a legibilidade."
],
"exercise": "Uma loja classifica o cliente pelo total gasto no mês: até R$ 100 é \"Bronze\", até R$ 500 é \"Prata\", até R$ 1000 é \"Ouro\" e acima disso é \"Diamante\". Declare `let totalGasto = 750;`, monte a cadeia de `else if` que define a variável `nivel` e exiba o resultado. O nível esperado é \"Ouro\".",
"solution_code": """let totalGasto = 750;
let nivel;

if (totalGasto <= 100) {
  nivel = "Bronze";
} else if (totalGasto <= 500) {
  nivel = "Prata";
} else if (totalGasto <= 1000) {
  nivel = "Ouro";
} else {
  nivel = "Diamante";
}

console.log("Total gasto: R$", totalGasto, "- Nível:", nivel);
// Saída esperada: Total gasto: R$ 750 - Nível: Ouro""",
"solution_explanation": "A cadeia crescente testa os limites superiores em ordem: 750 não cabe em Bronze nem Prata, mas cabe em Ouro. Como só o primeiro ramo verdadeiro executa, não é preciso repetir o limite inferior em cada teste. O `else` final cobre qualquer valor acima de 1000, fechando a classificação.",
"challenge": "Crie uma calculadora de frete por peso: até 1 kg custa R$ 15, até 5 kg custa R$ 25, até 10 kg custa R$ 40 e acima de 10 kg custa R$ 40 mais R$ 3 por quilo excedente. Teste com 0.5, 3, 10 e 14 kg, exibindo o frete de cada cenário.",
"common_error": "O erro mais comum é ordenar as faixas de forma que um teste amplo capture valores que pertencem a um teste mais específico abaixo — por exemplo, testar `nota >= 5` antes de `nota >= 9`. O sintoma é um ramo que nunca executa. O diagnóstico é testar valores de fronteira de cada faixa (9, 7, 5) e conferir o ramo tomado. Outro deslize é esquecer o `else` final e deixar valores inesperados sem resposta.",
"quiz": [
{"question": "Em uma cadeia de `else if`, quantos blocos executam?", "answer": "No máximo um: o da primeira condição verdadeira, ou o do else final se nenhuma passar.", "explanation": "Assim que um ramo executa, o restante da cadeia é ignorado."},
{"question": "Por que testar `nota >= 9` antes de `nota >= 7`?", "answer": "Porque a primeira condição verdadeira vence; se o 7 viesse antes, notas altas cairiam no ramo errado.", "explanation": "Em faixas com limite inferior, testa-se do maior para o menor."},
{"question": "Qual o papel do `else` final em uma cadeia?", "answer": "Capturar todos os casos que não passaram em nenhum teste, garantindo uma resposta.", "explanation": "Sem ele, valores inesperados podem atravessar a cadeia sem produzir resultado."}
],
"summary": "O `else if` encadeia decisões com vários caminhos exclusivos: testa de cima para baixo e executa apenas o primeiro ramo verdadeiro. A ordem dos testes define as faixas, e o `else` final funciona como rede de segurança. Use cadeias quando os caminhos se excluem; `if`s independentes, quando vários podem valer ao mesmo tempo.",
"next_bridge": "Quando a decisão é escolher entre valores exatos de uma mesma variável — dias da semana, opções de menu —, existe uma estrutura feita sob medida. Na próxima aula, o `switch`."
},
{
"number": 13,
"title": "switch: escolhendo entre casos",
"objective": "Ao final desta aula, você saberá usar o `switch` para escolher entre valores exatos, agrupar casos que compartilham a mesma ação e evitar o erro de esquecer o `break`.",
"explanation": [
"O `switch` compara uma expressão com uma lista de valores possíveis, os casos. A sintaxe é `switch (expressão) { case valor1: ...; break; case valor2: ...; break; default: ...; }`. O JavaScript avalia a expressão uma vez, procura o `case` igual a ela — com igualdade estrita, como o `===` — e executa a partir dali. O `default` é o caso “nenhum dos anteriores”, equivalente ao `else` final da cadeia de `else if`.",
"O `break` é a peça que mais gera confusão: sem ele, a execução continua descendo pelos casos seguintes, executando também os blocos deles, mesmo que os valores não combinem. Esse comportamento se chama fall-through e, na maioria das vezes, é um bug — você escolhe “segunda” e recebe também as mensagens de terça e quarta. Por outro lado, ele pode ser usado de propósito para agrupar casos: listar vários `case` seguidos, sem código entre eles, faz todos compartilharem o mesmo bloco, como sábado e domingo compartilhando “fim de semana”.",
"O `switch` brilha quando a decisão é sobre valores exatos e discretos de uma única variável: dia da semana, código de status, opção de menu, tipo de pagamento. Já decisões por faixas — nota maior que 7, idade entre 12 e 17 — continuam pedindo `if`/`else if`, porque o `switch` não compara intervalos naturalmente. Escolher entre as duas estruturas é uma questão de leitura: se a cadeia de `else if` só repete `variavel === valor`, o `switch` provavelmente ficará mais limpo.",
"Alguns cuidados práticos: os casos podem ser strings, números ou booleanos, mas lembre que a comparação é estrita, então o número 1 não combina com a string \"1\" — atenção a dados vindos de formulários. Declarar variáveis dentro de casos exige cautela, porque todos os casos compartilham o mesmo escopo; se precisar, envolva o bloco do caso em chaves. E sempre inclua um `default`, mesmo que seja só para registrar um valor inesperado: ele transforma um silêncio misterioso em informação de depuração."
],
"code": """let dia = 3;
let nomeDoDia;

switch (dia) {
  case 1:
    nomeDoDia = "domingo";
    break;
  case 2:
    nomeDoDia = "segunda-feira";
    break;
  case 3:
    nomeDoDia = "terça-feira";
    break;
  case 4:
    nomeDoDia = "quarta-feira";
    break;
  case 5:
    nomeDoDia = "quinta-feira";
    break;
  case 6:
    nomeDoDia = "sexta-feira";
    break;
  case 7:
    nomeDoDia = "sábado";
    break;
  default:
    nomeDoDia = "dia inválido";
}

console.log("Dia", dia, "é", nomeDoDia);
// Saída esperada: Dia 3 é terça-feira""",
"code_explanation": [
"`switch (dia) {` — a expressão entre parênteses é avaliada uma única vez e comparada com cada caso.",
"`case 3:` — quando `dia` vale 3, a execução começa aqui; a comparação é estrita, como `dia === 3`.",
"`break;` — encerra o `switch` após o bloco; sem ele, os casos seguintes também executariam.",
"`default:` — executado quando nenhum caso combina, aqui tratando valores fora de 1 a 7.",
"A indentação dos casos dentro do `switch` e do código dentro de cada caso deixa a estrutura fácil de varrer com os olhos."
],
"example2_title": "Respondendo ao tipo de pagamento",
"example2_context": "No caixa de uma loja, cada forma de pagamento gera uma instrução diferente para o atendente, e pix e dinheiro à vista compartilham o mesmo desconto de 5%.",
"code2": """let pagamento = "pix";
let instrucao;

switch (pagamento) {
  case "pix":
  case "dinheiro":
    instrucao = "Aplicar 5% de desconto e finalizar.";
    break;
  case "credito":
    instrucao = "Perguntar o número de parcelas.";
    break;
  case "debito":
    instrucao = "Solicitar a senha na maquininha.";
    break;
  case "boleto":
    instrucao = "Gerar boleto com vencimento em 3 dias.";
    break;
  default:
    instrucao = "Forma de pagamento não reconhecida.";
}

console.log(instrucao);
// Saída esperada: Aplicar 5% de desconto e finalizar.""",
"example2_explanation": "Os casos `\"pix\"` e `\"dinheiro\"` estão empilhados sem código entre eles, então ambos caem no mesmo bloco — é o fall-through usado de propósito. Se amanhã o desconto mudar, altera-se um único lugar. O `default` protege contra valores digitados errados ou novas formas de pagamento ainda não tratadas, exibindo uma mensagem clara em vez de deixar a instrução vazia.",
"hands_on": [
"No console, reproduza o `switch` dos dias e teste com 1, 7 e 9, conferindo inclusive o `default`.",
"Remova o `break` do caso 3 e observe as mensagens dos dias seguintes aparecerem; depois restaure.",
"Crie um `switch` para o mês (1 a 12) que diga a estação do ano, agrupando os meses de cada estação.",
"Teste a igualdade estrita: com `let opcao = \"2\";`, veja que `case 2:` não combina, mas `case \"2\":` sim.",
"Monte um menu de lanchonete: cada código de item exibe nome e preço, com `default` para código inválido.",
"Converta uma cadeia de `else if` que só compara a mesma variável para `switch` e compare a leitura."
],
"exercise": "Declare `let sinal = \"amarelo\";`. Usando `switch`, exiba \"Siga\" para \"verde\", \"Atenção, reduza\" para \"amarelo\", \"Pare\" para \"vermelho\" e \"Sinal desconhecido\" para qualquer outro valor. Inclua `break` em todos os casos e o `default`.",
"solution_code": """let sinal = "amarelo";

switch (sinal) {
  case "verde":
    console.log("Siga");
    break;
  case "amarelo":
    console.log("Atenção, reduza");
    break;
  case "vermelho":
    console.log("Pare");
    break;
  default:
    console.log("Sinal desconhecido");
}
// Saída esperada: Atenção, reduza""",
"solution_explanation": "Cada cor é um caso exato de string, e o `break` impede que a execução desça para os casos seguintes. O `default` cobre qualquer valor inesperado, como um erro de digitação. Trocar `sinal` para \"vermelho\" ou \"azul\" e reexecutar confirma os outros caminhos.",
"challenge": "Crie um conversor de conceito para mensagem: \"A\" exibe \"Excelente\", \"B\" exibe \"Bom\", \"C\" exibe \"Regular\", \"D\" e \"F\" compartilham \"Precisa melhorar\" e qualquer outra letra cai no `default`. Teste com pelo menos três letras diferentes, incluindo uma minúscula, e reflita sobre o resultado.",
"common_error": "O erro clássico do `switch` é esquecer o `break`, fazendo vários casos executarem em cascata. O sintoma é inconfundível: saem mensagens de casos que não foram escolhidos. Outro deslize é esquecer o `default` e deixar valores inesperados sem tratamento. E há a armadilha da igualdade estrita: se o valor vem de um formulário como string, `case 1:` nunca combina com `\"1\"`; converta antes ou use casos de string.",
"quiz": [
{"question": "O que acontece se um caso não tiver `break`?", "answer": "A execução continua pelos casos seguintes, executando os blocos deles também (fall-through).", "explanation": "Isso pode ser bug ou recurso, quando usado para agrupar casos."},
{"question": "Como fazer dois valores compartilharem o mesmo bloco?", "answer": "Empilhando os casos sem código entre eles, como `case \"pix\": case \"dinheiro\":` seguidos do bloco.", "explanation": "Ambos caem no primeiro bloco encontrado abaixo deles."},
{"question": "Quando preferir `if`/`else if` ao `switch`?", "answer": "Quando a decisão envolve faixas ou condições variadas, e não apenas valores exatos de uma variável.", "explanation": "O switch compara igualdade estrita com valores discretos."}
],
"summary": "O `switch` escolhe entre valores exatos de uma expressão, com casos, `break` para encerrar cada bloco e `default` para o inesperado. Casos empilhados compartilham ação, e a comparação é estrita. Para faixas e condições complexas, o `if`/`else if` continua sendo a ferramenta certa.",
"next_bridge": "Para decisões simples de dois caminhos que só escolhem um valor, existe uma forma compacta em uma única linha. Na próxima aula, o operador ternário."
},
{
"number": 14,
"title": "Operador ternário",
"objective": "Ao final desta aula, você saberá usar o operador ternário para escolher entre dois valores de forma compacta, reconhecer quando ele melhora a leitura e quando o `if`/`else` continua preferível.",
"explanation": [
"O operador ternário é uma forma curta de escolher entre dois valores conforme uma condição. A sintaxe é `condição ? valorSeVerdadeiro : valorSeFalso`. Lê-se como uma pergunta: “a condição é verdadeira? então este valor : senão, este outro”. Diferente do `if`, que executa blocos de comandos, o ternário é uma expressão: ele produz um valor, que pode ser guardado em variável, exibido ou usado dentro de outra expressão.",
"Ele é perfeito para atribuições simples que, com `if`/`else`, ocupariam cinco linhas: `let status = estoque > 0 ? \"disponível\" : \"esgotado\";`. Também aparece dentro de template strings, para variar um trecho da frase: `` `Você tem ${mensagens} ${mensagens === 1 ? \"mensagem\" : \"mensagens\"}.` ``, resolvendo o plural de forma elegante. Nesses usos, o ternário deixa o código mais direto, porque a escolha de valor fica visível em uma única linha.",
"É possível encadear ternários para mais de dois caminhos — `nota >= 9 ? \"Excelente\" : nota >= 7 ? \"Bom\" : \"Regular\"` —, mas a legibilidade despenca rápido. A regra prática: um ternário simples, ótimo; dois encadeados, talvez, com formatação cuidadosa em várias linhas; três ou mais, volte para a cadeia de `else if` ou para o `switch`. Código é lido muito mais vezes do que escrito, e economizar linhas à custa de clareza é um mau negócio.",
"Também evite usar o ternário para executar ações com efeitos colaterais, como chamar funções diferentes em cada ramo apenas pelo efeito. Embora funcione, quem lê espera que o ternário produza um valor, não que ele comande o programa; para ações, o `if`/`else` comunica melhor a intenção. Guarde a distinção: `if` decide o que fazer; ternário decide qual valor usar. Com esse critério, você escolherá a estrutura certa quase automaticamente."
],
"code": """let estoque = 0;
let status = estoque > 0 ? "disponível" : "esgotado";
console.log("Status do produto:", status);

let idade = 20;
let categoria = idade >= 18 ? "adulto" : "menor de idade";
console.log("Categoria:", categoria);

let mensagens = 1;
console.log(`Você tem ${mensagens} ${mensagens === 1 ? "mensagem" : "mensagens"}.`);

mensagens = 5;
console.log(`Você tem ${mensagens} ${mensagens === 1 ? "mensagem" : "mensagens"}.`);

let preco = 100;
let ehAssinante = true;
let precoFinal = ehAssinante ? preco * 0.9 : preco;
console.log("Preço final: R$", precoFinal);
// Saída esperada:
// Status do produto: esgotado
// Categoria: adulto
// Você tem 1 mensagem.
// Você tem 5 mensagens.
// Preço final: R$ 90""",
"code_explanation": [
"`estoque > 0 ? \"disponível\" : \"esgotado\"` — condição, valor se verdadeira, valor se falsa; o resultado vai para `status`.",
"`idade >= 18 ? \"adulto\" : \"menor de idade\"` — o mesmo padrão escolhendo um rótulo a partir de uma comparação.",
"`${mensagens === 1 ? \"mensagem\" : \"mensagens\"}` — ternário dentro da template string, resolvendo singular e plural na frase.",
"`ehAssinante ? preco * 0.9 : preco` — os ramos podem ser cálculos, não apenas textos; só o ramo escolhido é avaliado.",
"Em todos os casos, o ternário produz um valor; nenhuma ação é executada por efeito colateral."
],
"example2_title": "Montando o resumo do pedido",
"example2_context": "A tela de confirmação de uma loja mostra se o frete foi grátis ou cobrado, e se o prazo de entrega é expresso ou padrão, conforme o valor do pedido e a região do cliente.",
"code2": """let totalPedido = 180;
let regiao = "sul";

let frete = totalPedido > 150 ? 0 : 19.9;
let prazo = regiao === "sul" || regiao === "sudeste" ? "2 dias úteis" : "5 dias úteis";

console.log("Total do pedido: R$", totalPedido);
console.log(frete === 0 ? "Frete grátis!" : `Frete: R$ ${frete}`);
console.log("Prazo estimado:", prazo);
// Saída esperada:
// Total do pedido: R$ 180
// Frete grátis!
// Prazo estimado: 2 dias úteis""",
"example2_explanation": "Duas regras de negócio viram duas linhas legíveis: o frete depende do valor do pedido e o prazo, da região, com uma condição composta usando `||`. O terceiro uso, dentro do `console.log`, escolhe a frase inteira a exibir. Se as regras ganhassem mais faixas — frete por peso, prazos por estado —, seria hora de migrar para `else if` ou `switch`, porque ternários encadeados ficariam difíceis de auditar.",
"hands_on": [
"No console, declare `let numero = 8;` e exiba `numero % 2 === 0 ? \"par\" : \"ímpar\"`.",
"Declare `let logado = true;` e monte a saudação com ternário dentro de uma template string.",
"Use o ternário para escolher entre “aprovado” e “reprovado” a partir de uma nota e teste os dois lados.",
"Escreva a mesma escolha com `if`/`else` e compare o tamanho e a clareza das duas versões.",
"Tente um ternário encadeado para três faixas de nota e avalie honestamente a legibilidade.",
"Provoque o erro de trocar `:` por `;` no ternário e leia a mensagem de sintaxe."
],
"exercise": "Declare `let temperatura = 32;` e use o ternário para guardar em `conselho` o texto \"Beba água e evite o sol.\" se a temperatura for maior ou igual a 30, ou \"Clima agradável.\" caso contrário. Exiba o conselho. Depois declare `let itens = 1;` e exiba a frase de carrinho com singular/plural resolvido por ternário dentro da template string.",
"solution_code": """let temperatura = 32;
let conselho = temperatura >= 30 ? "Beba água e evite o sol." : "Clima agradável.";
console.log(conselho);

let itens = 1;
console.log(`Seu carrinho tem ${itens} ${itens === 1 ? "item" : "itens"}.`);
// Saída esperada:
// Beba água e evite o sol.
// Seu carrinho tem 1 item.""",
"solution_explanation": "O primeiro ternário escolhe a frase do conselho a partir da comparação de temperatura; o segundo, embutido na template string, ajusta o plural. Ambos produzem valores, que é exatamente o papel do operador. Trocar os valores iniciais e reexecutar mostra os outros ramos.",
"challenge": "Uma papelaria dá desconto progressivo simples: compras acima de R$ 200 pagam 85% do valor; as demais, o valor cheio. Calcule o total com um único ternário e exiba também uma frase dizendo se houve desconto, usando outro ternário. Teste com R$ 150 e R$ 260.",
"common_error": "O erro mais comum é encadear ternários até o código virar um quebra-cabeça, ou usá-lo para executar ações em vez de escolher valores. Outro deslize é esquecer que ele é uma expressão: escrever `condição ? \"sim\" : \"não\";` solto, sem guardar nem exibir o resultado, não faz nada visível. E há a troca dos ramos — colocar o valor do caso falso antes dos dois-pontos —, que inverte a lógica silenciosamente; ler como pergunta ajuda: “condição? então isto : senão aquilo”.",
"quiz": [
{"question": "Qual a diferença essencial entre `if`/`else` e o operador ternário?", "answer": "O if executa blocos de comandos; o ternário é uma expressão que produz um valor.", "explanation": "Por isso o ternário cabe dentro de atribuições e template strings."},
{"question": "Como ler `estoque > 0 ? \"disponível\" : \"esgotado\"`?", "answer": "“Estoque maior que zero? Então disponível; senão, esgotado.”", "explanation": "O ? separa a condição do valor verdadeiro, e o : introduz o valor falso."},
{"question": "Quando evitar o ternário?", "answer": "Quando há muitos caminhos encadeados ou quando os ramos executam ações em vez de produzir valores.", "explanation": "Nesses casos, else if ou switch comunicam melhor a intenção."}
],
"summary": "O ternário `condição ? valorVerdadeiro : valorFalso` escolhe entre dois valores em uma única expressão, ideal para atribuições simples e ajustes dentro de frases. Evite encadeamentos longos e o uso para executar ações; para vários caminhos, prefira `else if` ou `switch`.",
"next_bridge": "Você já decide caminhos; falta repetir tarefas sem copiar e colar linhas. Na próxima aula, o laço `for` executa um bloco quantas vezes você mandar, com um contador sob controle."
},
{
"number": 15,
"title": "Laço for",
"objective": "Ao final desta aula, você saberá usar o laço `for` para repetir um bloco um número conhecido de vezes, controlando início, condição e passo do contador e acumulando resultados ao longo das repetições.",
"explanation": [
"Laços de repetição executam um bloco várias vezes sem duplicar código. O `for` é o laço indicado quando você sabe quantas repetições quer, ou quando percorre uma sequência com contador. Sua sintaxe reúne três partes entre parênteses, separadas por ponto e vírgula: a inicialização, executada uma vez no começo; a condição, testada antes de cada repetição; e a atualização, executada ao fim de cada volta. O exemplo clássico é `for (let i = 0; i < 5; i++)`, que roda com `i` valendo 0, 1, 2, 3 e 4.",
"A variável de controle, convencionalmente chamada de `i`, é declarada com `let` dentro do próprio `for` e só existe ali dentro. A condição decide a parada: enquanto for verdadeira, o bloco repete; quando `i` chega a 5, `i < 5` é falso e o laço termina. Começar em 0 e usar `<` com o total desejado é o padrão que combina com posições de strings e arrays, que também começam em zero. Começar em 1 e usar `<=` também funciona; o importante é conferir a primeira e a última volta.",
"Dentro do bloco, o contador é um número comum: pode entrar em cálculos, montar textos e acessar posições. Um uso fundamental é o acumulador: declarar `let soma = 0;` antes do laço e, a cada volta, fazer `soma += i;` ou somar o valor da vez. Ao final, a variável guarda o total de todas as repetições. O mesmo padrão conta itens que satisfazem uma condição, encontra o maior valor ou monta uma string pedaço a pedaço.",
"O passo não precisa ser de um em um: `i += 2` pula de dois em dois, útil para pares; `i--` conta de trás para frente, como uma contagem regressiva. O perigo do laço é a condição que nunca fica falsa — esquecer a atualização ou atualizar na direção errada cria um laço infinito, que trava a página. Se isso acontecer no console, feche a aba ou interrompa a execução; e, ao escrever um `for`, confira sempre se o contador caminha em direção ao fim."
],
"code": """for (let i = 1; i <= 5; i++) {
  console.log("Volta número", i);
}

let soma = 0;
for (let i = 1; i <= 10; i++) {
  soma += i;
}
console.log("Soma de 1 a 10:", soma);

console.log("Tabuada do 7:");
for (let i = 1; i <= 5; i++) {
  console.log(`7 x ${i} = ${7 * i}`);
}

for (let i = 5; i >= 1; i--) {
  console.log("Contagem regressiva:", i);
}
console.log("Lançar!");
// Saída esperada: voltas de 1 a 5; soma 55; tabuada do 7 até o 5;
// contagem de 5 até 1 e a palavra Lançar!""",
"code_explanation": [
"`for (let i = 1; i <= 5; i++)` — começa em 1, repete enquanto `i` for até 5 e soma 1 ao fim de cada volta: cinco repetições.",
"`let soma = 0;` antes do laço — o acumulador nasce fora para sobreviver a todas as voltas e guardar o total.",
"`soma += i;` — a cada volta, soma o valor atual do contador; ao final, 1+2+...+10 = 55.",
"`` `7 x ${i} = ${7 * i}` `` — o contador entra na frase e no cálculo, gerando cada linha da tabuada.",
"`for (let i = 5; i >= 1; i--)` — contagem regressiva: começa em 5, para depois do 1, diminuindo de um em um."
],
"example2_title": "Somando as vendas da semana",
"example2_context": "Uma feirante anota quanto vendeu em cada um dos sete dias e quer o total da semana e a média diária. Em vez de somar sete variáveis na mão, ela guarda os valores e percorre com um laço.",
"code2": """let vendas = [320, 280, 410, 390, 520, 640, 480];
let totalSemana = 0;

for (let i = 0; i < vendas.length; i++) {
  totalSemana += vendas[i];
  console.log(`Dia ${i + 1}: R$ ${vendas[i]}`);
}

let mediaDiaria = totalSemana / vendas.length;
console.log("Total da semana: R$", totalSemana);
console.log("Média diária: R$", mediaDiaria.toFixed(2));
// Saída esperada: os sete dias listados, total 3040 e média 434.29""",
"example2_explanation": "Aqui o contador serve de posição na lista `vendas`: `i` vai de 0 até `vendas.length - 1`, e `vendas[i]` pega o valor de cada dia. Usar `vendas.length` na condição faz o laço se adaptar sozinho se a lista crescer ou encolher. O `i + 1` na exibição traduz a posição, que começa em zero, para o número do dia, que começa em um. Arrays serão estudados a fundo na aula 25; por ora, basta reconhecer o padrão de percorrê-los com `for`.",
"hands_on": [
"No console, execute `for (let i = 0; i < 3; i++) { console.log(i); }` e observe os valores 0, 1 e 2.",
"Mude a condição para `i <= 3` e veja a volta extra aparecer; entenda a diferença entre `<` e `<=`.",
"Faça um laço que exiba os números pares de 0 a 20 usando passo `i += 2`.",
"Acumule a soma dos números de 1 a 100 em uma variável e confira se o total é 5050.",
"Monte a tabuada completa do 9, do 1 ao 10, com template string.",
"Conte de 10 até 0 de trás para frente e exiba “Fim” ao terminar."
],
"exercise": "Usando um laço `for`, exiba os múltiplos de 3 de 3 até 30, um por linha. Depois, em um segundo laço, calcule o produto dos números de 1 a 5 (o fatorial de 5) usando um acumulador que começa em 1, e exiba o resultado, que deve ser 120.",
"solution_code": """for (let i = 3; i <= 30; i += 3) {
  console.log(i);
}

let produto = 1;
for (let i = 1; i <= 5; i++) {
  produto *= i;
}
console.log("Fatorial de 5:", produto);
// Saída esperada: 3, 6, 9, ..., 30 e depois Fatorial de 5: 120""",
"solution_explanation": "O primeiro laço usa passo 3, gerando diretamente os múltiplos. O segundo mostra o acumulador multiplicativo: começa em 1, porque começar em 0 zeraria qualquer produto. A escolha do valor inicial do acumulador depende da operação — 0 para soma, 1 para multiplicação.",
"challenge": "Desenhe no console um triângulo de asteriscos com 5 linhas, onde a linha `i` tem `i` asteriscos. Dica: monte cada linha com uma string acumuladora e um laço interno, ou use `\"*\".repeat(i)`. Depois inverta o triângulo, da linha maior para a menor.",
"common_error": "O erro mais comum é o “um a mais ou um a menos”: usar `i <= 5` quando queria cinco voltas a partir do 0, gerando seis repetições. A defesa é conferir a primeira e a última volta mentalmente. Outro deslize grave é esquecer a atualização do contador, criando laço infinito que trava a página. E há quem declare o acumulador dentro do laço, zerando-o a cada volta e obtendo só o último valor somado.",
"quiz": [
{"question": "Quantas vezes roda `for (let i = 0; i < 5; i++)` e com quais valores de i?", "answer": "Cinco vezes, com i valendo 0, 1, 2, 3 e 4.", "explanation": "Quando i chega a 5, a condição i < 5 fica falsa e o laço para."},
{"question": "Por que o acumulador é declarado antes do laço?", "answer": "Para existir durante todas as voltas e guardar o total; dentro do laço, ele seria recriado a cada repetição.", "explanation": "O mesmo vale para contadores de ocorrências e strings montadas aos poucos."},
{"question": "O que causa um laço infinito em um `for`?", "answer": "Uma condição que nunca fica falsa, geralmente por esquecer a atualização ou atualizar na direção errada.", "explanation": "Confira se o contador caminha em direção ao fim a cada volta."}
],
"summary": "O `for` repete um bloco com contador controlado por inicialização, condição e atualização. Ele serve para sequências conhecidas, tabuadas, contagens regressivas e, com acumuladores declarados fora do laço, para somas e totais. Confira sempre a primeira e a última volta para evitar repetições a mais ou a menos.",
"next_bridge": "Nem toda repetição tem número conhecido de voltas: às vezes, repete-se enquanto uma condição valer, como esperar um saldo zerar. Na próxima aula, o laço `while` cuida desses casos."
}
,{
"number": 16,
"title": "Laço while",
"objective": "Ao final desta aula, você saberá usar o laço `while` para repetir enquanto uma condição for verdadeira, escolhendo entre `while` e `for` e protegendo seu código contra laços infinitos.",
"explanation": [
"O `while` repete um bloco enquanto uma condição for verdadeira: `while (condição) { ... }`. A condição é testada antes de cada volta; se já começar falsa, o bloco não executa nenhuma vez. Diferente do `for`, que empacota inicialização, condição e atualização em uma linha, o `while` deixa essas peças espalhadas: você declara as variáveis antes, testa no parêntese e atualiza dentro do bloco. Essa liberdade é o seu poder — e também o seu risco.",
"Ele é a escolha natural quando o número de repetições não é conhecido de antemão e depende de algo que evolui: enquanto houver saldo, enquanto a resposta estiver errada, enquanto o número for divisível por dois. Problemas de “continue até...” pedem `while`; problemas de “repita N vezes” ou “percorra esta lista” pedem `for`. Na prática, todo `for` pode ser reescrito como `while` e vice-versa, mas a leitura fica melhor quando a estrutura combina com a natureza do problema.",
"O perigo clássico é o laço infinito: se nada dentro do bloco altera as variáveis da condição, ela nunca fica falsa e o programa trava, consumindo o processador e congelando a página. A defesa é, ao escrever um `while`, apontar mentalmente a linha que faz a condição caminhar para o fim — um contador que sobe, um saldo que desce, um número que é dividido. Se você não consegue apontar essa linha, o laço está errado.",
"Um padrão útil é o contador de segurança: mesmo quando a lógica parece correta, limitar as voltas com uma variável extra, como `let tentativas = 0;` e a condição `tentativas < 100`, evita travamentos em produção enquanto o erro é investigado. Outro padrão é a leitura repetida até um valor válido, muito comum em jogos de adivinhação e em processamento de dados: processa-se um item, atualiza-se o estado e o teste decide se há próximo."
],
"code": """let saldo = 100;
let mes = 0;

while (saldo > 0) {
  saldo -= 30;
  mes++;
  console.log(`Mês ${mes}: saldo de R$ ${saldo}`);
}
console.log("Saldo esgotado após", mes, "meses.");

let numero = 96;
let divisoes = 0;
while (numero % 2 === 0) {
  numero = numero / 2;
  divisoes++;
}
console.log("Resultado ímpar:", numero, "- divisões por 2:", divisoes);
// Saída esperada:
// Mês 1: saldo de R$ 70
// Mês 2: saldo de R$ 40
// Mês 3: saldo de R$ 10
// Mês 4: saldo de R$ -20
// Saldo esgotado após 4 meses.
// Resultado ímpar: 3 - divisões por 2: 5""",
"code_explanation": [
"`while (saldo > 0) {` — o teste acontece antes de cada volta; enquanto houver saldo positivo, o bloco repete.",
"`saldo -= 30;` — é a linha que faz a condição caminhar para o fim, reduzindo o saldo a cada mês.",
"`mes++;` — contador de voltas, que ao final informa quantas repetições aconteceram.",
"`while (numero % 2 === 0)` — repete enquanto o número for par; cada volta divide por 2, até sobrar um ímpar.",
"Note que o saldo termina negativo: a condição só é retestada no início da volta seguinte, então a última subtração pode passar do zero."
],
"example2_title": "Economizando para uma bicicleta",
"example2_context": "Rafael guarda R$ 150 por mês para comprar uma bicicleta de R$ 1.200. Ele quer saber em quantos meses atinge a meta e como o cofrinho evolui mês a mês.",
"code2": """let cofrinho = 0;
let meta = 1200;
let depositoMensal = 150;
let meses = 0;

while (cofrinho < meta) {
  cofrinho += depositoMensal;
  meses++;
  console.log(`Mês ${meses}: R$ ${cofrinho} guardados`);
}

console.log(`Meta atingida em ${meses} meses com R$ ${cofrinho}.`);
// Saída esperada: meses de 1 a 8, com valores de 150 até 1200,
// e a frase final indicando 8 meses.""",
"example2_explanation": "A condição `cofrinho < meta` expressa exatamente a pergunta do problema — “ainda não atingi a meta?” — e o bloco faz o cofrinho crescer até a resposta mudar. Se o depósito mensal mudar, o número de voltas se ajusta sozinho, sem tocar na estrutura do laço. É essa adaptação automática que distingue o `while`: você descreve a condição de parada, e o computador descobre quantas voltas são necessárias.",
"hands_on": [
"No console, reescreva a contagem de 1 a 5 usando `while` com um contador declarado antes.",
"Simule uma bateria de 100% descarregando 15% por hora até acabar, exibindo cada etapa.",
"Teste um `while` cuja condição já começa falsa e confirme que o bloco não executa.",
"Provoque, com cuidado, um laço infinito esquecendo a atualização — e saiba fechar a aba para interromper.",
"Descubra quantas vezes é possível dividir 1000 por 3 até o resultado ficar menor que 1, contando as voltas.",
"Adicione um contador de segurança a um `while` e force a parada ao atingir o limite."
],
"exercise": "Uma caixa d'água com 500 litros perde 45 litros por dia para o consumo da casa, sem reposição. Usando `while`, simule os dias até a caixa esvaziar (volume menor ou igual a zero), exibindo o volume ao fim de cada dia e, ao final, quantos dias a água durou. Confira: a caixa esvazia no 12º dia.",
"solution_code": """let volume = 500;
let dias = 0;

while (volume > 0) {
  volume -= 45;
  dias++;
  console.log(`Dia ${dias}: restam ${volume} litros`);
}

console.log(`A água durou ${dias} dias.`);
// Saída esperada: dias de 1 a 12, terminando com -40 litros,
// e a frase final indicando 12 dias.""",
"solution_explanation": "A condição `volume > 0` mantém a simulação enquanto houver água, e cada volta consome 45 litros e avança um dia. O volume final negativo mostra que, no último dia, a demanda passou do disponível — detalhe que uma versão mais refinada trataria limitando o consumo ao volume restante. O essencial é a linha de atualização existir e empurrar a condição para o fim.",
"challenge": "Simule um empréstimo de R$ 1.000 com juros de 2% ao mês e pagamento mensal de R$ 120. A cada mês, some os juros e subtraia o pagamento, exibindo o saldo devedor, até quitar. Descubra em quantos meses a dívida acaba e quanto foi pago no total, usando um acumulador.",
"common_error": "O erro mais grave é o laço infinito por esquecer de atualizar a variável da condição — a página congela e só fechando a aba para recuperar. Outro deslize é atualizar a variável errada, como incrementar um contador que não participa do teste. E há o erro de condição invertida, como `while (saldo < 0)` quando a intenção era repetir com saldo positivo, fazendo o bloco nunca executar. Antes de rodar, leia a condição em voz alta: “enquanto..., repita” e confira se a frase faz sentido.",
"quiz": [
{"question": "Quando preferir `while` a `for`?", "answer": "Quando o número de repetições não é conhecido e depende de uma condição que evolui, como um saldo que diminui.", "explanation": "Para repetições contadas ou listas, o for costuma ler melhor."},
{"question": "O que acontece se a condição do `while` já começar falsa?", "answer": "O bloco não executa nenhuma vez e o programa segue após o laço.", "explanation": "O teste é feito antes da primeira volta."},
{"question": "Como evitar um laço infinito?", "answer": "Garantindo que algo dentro do bloco altere as variáveis da condição em direção ao fim, e podendo adicionar um contador de segurança.", "explanation": "Se nenhuma linha empurra a condição para falsa, o laço nunca para."}
],
"summary": "O `while` repete enquanto a condição for verdadeira, testando antes de cada volta. É ideal para repetições de quantidade desconhecida, guiadas por um estado que evolui. A atualização dentro do bloco é obrigatória para a condição um dia ficar falsa e o laço terminar.",
"next_bridge": "E quando o bloco precisa executar pelo menos uma vez, mesmo que a condição já comece falsa — como pedir uma senha e só depois conferir? Na próxima aula, o `do...while` inverte a ordem do teste."
},
{
"number": 17,
"title": "Laço do...while",
"objective": "Ao final desta aula, você saberá usar o `do...while` para executar um bloco ao menos uma vez antes de testar a condição, reconhecendo os cenários em que essa ordem importa.",
"explanation": [
"O `do...while` é o irmão do `while` com o teste no final: `do { ... } while (condição);`. O bloco executa primeiro, e só então a condição é avaliada para decidir se repete. A consequência prática é a garantia de pelo menos uma execução, mesmo que a condição já nasça falsa. Note o ponto e vírgula depois do parêntese da condição — ele faz parte da sintaxe dessa estrutura, diferente dos outros laços.",
"Essa ordem combina com situações em que a ação precisa acontecer antes da pergunta fazer sentido: pedir uma senha e depois conferir se está certa; mostrar um menu, ler a escolha e repetir enquanto a opção for inválida; sortear um número e verificar se ele atende a um critério. Com `while` comum, esses casos exigiriam duplicar a ação antes do laço ou inicializar a variável com um valor artificial só para forçar a primeira volta — o `do...while` expressa a intenção diretamente.",
"Na prática, ele é o menos usado dos três laços, porque a maioria das repetições se resolve bem com `for` e `while`. Mas, quando o cenário pede “faça e depois decida”, ele deixa o código mais limpo do que as alternativas. Um exemplo clássico é a validação de entrada: repetir a pergunta enquanto a resposta for inválida, sabendo que a pergunta precisa ser feita ao menos uma vez para existir resposta.",
"Os cuidados são os mesmos do `while`: algo dentro do bloco precisa empurrar a condição para o fim, sob pena de laço infinito. E há um cuidado extra de leitura: como o teste fica longe do início do bloco, quem lê precisa rolar até o final para entender quando a repetição para. Em blocos longos, isso pesa contra o `do...while`; mantenha o bloco curto ou prefira o `while` com a condição visível logo de cara."
],
"code": """let tentativas = 0;
let senhaDigitada;

do {
  tentativas++;
  senhaDigitada = tentativas === 3 ? "correta" : "errada";
  console.log(`Tentativa ${tentativas}: senha ${senhaDigitada}`);
} while (senhaDigitada !== "correta");

console.log("Acesso liberado após", tentativas, "tentativas.");

let numero = 10;
do {
  console.log("Executa mesmo com condição falsa:", numero);
  numero++;
} while (numero < 5);
console.log("Valor final:", numero);
// Saída esperada:
// Tentativa 1: senha errada
// Tentativa 2: senha errada
// Tentativa 3: senha correta
// Acesso liberado após 3 tentativas.
// Executa mesmo com condição falsa: 10
// Valor final: 11""",
"code_explanation": [
"`do {` — o bloco começa executando sem testar nada; a primeira tentativa acontece sempre.",
"`senhaDigitada = tentativas === 3 ? \"correta\" : \"errada\";` — simulação da digitação: só na terceira vez a senha confere.",
"`} while (senhaDigitada !== \"correta\");` — o teste no final decide a repetição; repare no ponto e vírgula encerrando a estrutura.",
"O segundo exemplo prova a garantia: mesmo com `numero` valendo 10 e a condição pedindo menor que 5, o bloco executa uma vez.",
"`numero++` dentro do bloco garante que, se a condição fosse verdadeira, ela caminharia para o fim."
],
"example2_title": "Sorteando um número até sair um par",
"example2_context": "Um jogo de tabuleiro precisa sortear dados até sair um número par para o jogador começar. O sorteio precisa acontecer ao menos uma vez, e só depois se verifica se o resultado serve.",
"code2": """let sorteios = 0;
let dado;

do {
  dado = Math.floor(Math.random() * 6) + 1;
  sorteios++;
  console.log(`Sorteio ${sorteios}: saiu ${dado}`);
} while (dado % 2 !== 0);

console.log(`Número par ${dado} obtido em ${sorteios} sorteio(s).`);
// Saída esperada: um ou mais sorteios de 1 a 6, parando no
// primeiro número par; a quantidade varia a cada execução.""",
"example2_explanation": "O sorteio é a ação que precisa acontecer antes da pergunta “saiu par?” fazer sentido, e o `do...while` expressa isso sem truques. `Math.random()` gera um decimal entre 0 e 1; multiplicar por 6, arredondar para baixo com `Math.floor` e somar 1 produz um inteiro de 1 a 6, como um dado. Como o acaso decide, cada execução mostra um número diferente de sorteios — comportamento esperado em simulações.",
"hands_on": [
"No console, execute um `do...while` com condição falsa desde o início e confirme a única execução.",
"Reescreva o mesmo exemplo com `while` comum e compare o que muda.",
"Simule um menu: exiba as opções, escolha uma inválida duas vezes e uma válida na terceira, repetindo até acertar.",
"Sorteie números de 1 a 10 até sair um maior que 8, contando as tentativas.",
"Esqueça o ponto e vírgula final de propósito e observe se há erro ou apenas estranheza de leitura.",
"Combine contador de segurança: pare o sorteio após 20 tentativas, mesmo sem sucesso."
],
"exercise": "Simule a leitura de um sensor que mede a temperatura a cada tentativa e só para quando a leitura estiver entre 20 e 25 graus. Use uma lista de leituras simuladas, como `[31, 29, 27, 24]`, percorrendo-a com um índice dentro de um `do...while`. Exiba cada leitura e, ao final, quantas foram necessárias.",
"solution_code": """let leituras = [31, 29, 27, 24];
let indice = 0;
let leituraAtual;

do {
  leituraAtual = leituras[indice];
  indice++;
  console.log(`Leitura ${indice}: ${leituraAtual} graus`);
} while (leituraAtual < 20 || leituraAtual > 25);

console.log(`Temperatura ideal na leitura ${indice}.`);
// Saída esperada: leituras 31, 29, 27 e 24, parando na quarta.""",
"solution_explanation": "A primeira leitura acontece antes de qualquer teste, como manda o cenário, e a condição de repetição é “fora da faixa ideal”: menor que 20 ou maior que 25. Quando a leitura 24 chega, a condição fica falsa e o laço para. O índice avança dentro do bloco, garantindo progresso — sem isso, a mesma leitura se repetiria para sempre.",
"challenge": "Simule um caixa eletrônico que pede o valor do saque repetidamente enquanto o valor for inválido (menor ou igual a zero, ou maior que o saldo de R$ 500). Use uma lista de tentativas simuladas, como `[0, -50, 800, 200]`, e exiba o motivo de cada recusa até o saque ser aceito.",
"common_error": "O erro mais comum é usar `do...while` onde um `while` bastava, escondendo a condição no fim de um bloco longo e dificultando a leitura. Outro deslize é esquecer que o bloco executa uma vez mesmo com condição falsa, causando uma ação indesejada — por exemplo, processar um item que não existe. E, como nos outros laços, esquecer a atualização interna gera repetição infinita.",
"quiz": [
{"question": "Qual a diferença entre `while` e `do...while`?", "answer": "O while testa antes e pode não executar nenhuma vez; o do...while executa o bloco ao menos uma vez e testa no final.", "explanation": "A ordem do teste é a única diferença estrutural."},
{"question": "Cite um cenário típico para o `do...while`.", "answer": "Pedir uma senha e repetir enquanto estiver errada, pois a pergunta precisa ser feita ao menos uma vez.", "explanation": "Menus e validações de entrada seguem o mesmo padrão."},
{"question": "O que o ponto e vírgula após o `while` do `do...while` indica?", "answer": "Ele encerra a estrutura, fazendo parte da sintaxe dela.", "explanation": "É diferente do while comum, em que ponto e vírgula após a condição seria um erro de lógica."}
],
"summary": "O `do...while` executa o bloco ao menos uma vez e só depois testa a condição de repetição. Ele combina com senhas, menus e validações, em que a ação precede a pergunta. Use-o com blocos curtos, pois a condição fica no final, longe do início.",
"next_bridge": "Às vezes é preciso sair de um laço no meio do caminho ou pular uma volta específica. Na próxima aula, `break` e `continue` dão esse controle fino sobre as repetições."
},
{
"number": 18,
"title": "break e continue",
"objective": "Ao final desta aula, você saberá interromper um laço com `break`, pular uma volta com `continue` e decidir quando esses comandos deixam o código mais claro em vez de mais confuso.",
"explanation": [
"Dentro de um laço, o `break` encerra a repetição imediatamente, saltando para a primeira linha depois do bloco — mesmo que a condição ainda fosse verdadeira. Ele é a ferramenta para buscas: percorrer uma lista até encontrar o item procurado e parar ali, sem varrer o restante à toa. Também serve como saída de emergência quando uma situação inesperada torna a continuação inútil ou perigosa.",
"O `continue` é mais suave: ele abandona apenas a volta atual e segue para a próxima, retestando a condição (e executando a atualização, no caso do `for`). É o comando para ignorar itens que não interessam: pular números negativos em uma soma, ignorar linhas vazias, deixar de fora quem já foi atendido. Com ele, o corpo principal do laço fica livre de um `if` gigante envolvendo tudo, porque os casos descartados saem cedo.",
"Os dois comandos afetam apenas o laço mais interno em que estão. Em laços aninhados — um `for` dentro de outro —, um `break` no laço interno não encerra o externo. Para sair de vários níveis de uma vez, existem rótulos, mas eles são raros e geralmente sinal de que a lógica merece ser reorganizada, talvez extraindo o trecho para uma função e usando `return`, como veremos adiante.",
"Como todo desvio de fluxo, `break` e `continue` pedem moderação. Um ou dois por laço, com condições claras no topo do bloco, melhoram a leitura; vários espalhados pelo meio transformam o laço em um labirinto. A pergunta de controle é: “quem lê consegue prever quando este laço para e quais voltas são puladas?” Se a resposta for sim, o uso está saudável. Lembre também que o `break` do `switch`, visto na aula 13, é o mesmo comando, encerrando aquela estrutura."
],
"code": """let produtos = ["arroz", "feijão", "café", "açúcar", "sal"];
let procurado = "café";
let posicao = -1;

for (let i = 0; i < produtos.length; i++) {
  if (produtos[i] === procurado) {
    posicao = i;
    break;
  }
}
console.log(`"${procurado}" está na posição ${posicao}.`);

let valores = [10, -5, 20, -3, 15];
let somaPositivos = 0;

for (let i = 0; i < valores.length; i++) {
  if (valores[i] < 0) {
    continue;
  }
  somaPositivos += valores[i];
}
console.log("Soma só dos positivos:", somaPositivos);
// Saída esperada:
// "café" está na posição 2.
// Soma só dos positivos: 45""",
"code_explanation": [
"`if (produtos[i] === procurado)` — a cada volta, compara o item atual com o procurado.",
"`posicao = i; break;` — ao encontrar, guarda a posição e encerra o laço, sem examinar açúcar e sal.",
"`posicao` começa em -1 — convenção para “não encontrado”, já que posições válidas começam em 0.",
"`if (valores[i] < 0) { continue; }` — valores negativos pulam direto para a próxima volta, sem somar.",
"No `for`, o `continue` ainda executa a atualização `i++`, então o laço avança normalmente."
],
"example2_title": "Processando pedidos até o estoque acabar",
"example2_context": "Uma loja tem 10 unidades de um produto e uma fila de pedidos com quantidades variadas. Os pedidos são atendidos em ordem, mas o processamento para assim que o estoque não cobre o próximo pedido; pedidos com quantidade zero são simplesmente ignorados.",
"code2": """let estoque = 10;
let pedidos = [3, 0, 4, 5, 2];
let atendidos = 0;

for (let i = 0; i < pedidos.length; i++) {
  let quantidade = pedidos[i];

  if (quantidade === 0) {
    console.log(`Pedido ${i + 1}: ignorado (quantidade zero).`);
    continue;
  }

  if (quantidade > estoque) {
    console.log(`Pedido ${i + 1}: estoque insuficiente. Encerrando.`);
    break;
  }

  estoque -= quantidade;
  atendidos++;
  console.log(`Pedido ${i + 1}: atendido. Estoque restante: ${estoque}.`);
}

console.log(`Pedidos atendidos: ${atendidos}. Estoque final: ${estoque}.`);
// Saída esperada:
// Pedido 1: atendido. Estoque restante: 7.
// Pedido 2: ignorado (quantidade zero).
// Pedido 3: atendido. Estoque restante: 3.
// Pedido 4: estoque insuficiente. Encerrando.
// Pedidos atendidos: 2. Estoque final: 3.""",
"example2_explanation": "Os dois comandos aparecem com papéis distintos e claros no topo do bloco: `continue` descarta o pedido inválido e segue a fila; `break` encerra o processamento quando o estoque não cobre o pedido, sem olhar os seguintes. Repare que o quinto pedido nem é examinado — decisão de negócio embutida no `break`. Se a regra fosse “pular quem não cabe e tentar os próximos”, trocaríamos o `break` por `continue` e o resultado mudaria.",
"hands_on": [
"No console, percorra os números de 1 a 20 e pare com `break` ao encontrar o primeiro múltiplo de 7.",
"Some os números de 1 a 20 pulando os ímpares com `continue` e confira o total.",
"Busque um nome em uma lista de convidados e exiba se foi encontrado, usando a convenção da posição -1.",
"Simule uma contagem regressiva que para ao chegar em 3, exibindo “Interrompido”.",
"Em um `while`, use `continue` com cuidado: garanta a atualização antes dele para não travar o laço.",
"Reescreva um laço com `continue` usando `if` envolvendo o corpo e compare a leitura das duas versões."
],
"exercise": "Declare `let notas = [8, 5, 9, 4, 10, 6];`. Percorra a lista com `for`, pulando com `continue` as notas menores que 7, e some apenas as notas de aprovação em um acumulador, contando também quantas foram somadas. Exiba a soma e a quantidade. Os valores esperados são soma 27 e quantidade 3.",
"solution_code": """let notas = [8, 5, 9, 4, 10, 6];
let somaAprovadas = 0;
let quantidadeAprovadas = 0;

for (let i = 0; i < notas.length; i++) {
  if (notas[i] < 7) {
    continue;
  }
  somaAprovadas += notas[i];
  quantidadeAprovadas++;
}

console.log("Soma das notas de aprovação:", somaAprovadas);
console.log("Quantidade de notas de aprovação:", quantidadeAprovadas);
// Saída esperada:
// Soma das notas de aprovação: 27
// Quantidade de notas de aprovação: 3""",
"solution_explanation": "O `continue` no topo descarta as notas abaixo de 7, deixando o corpo do laço dedicado só ao que interessa: somar e contar. Sem ele, seria preciso envolver as duas linhas em um `if (notas[i] >= 7)`, o que também funciona, mas adiciona um nível de indentação. Com listas maiores, esse estilo de “saída cedo” mantém o código plano e legível.",
"challenge": "Percorra os números de 1 a 50 e exiba apenas os que são múltiplos de 3, mas pare completamente ao encontrar o primeiro múltiplo de 3 que também seja múltiplo de 5. Use `continue` para os demais e `break` para a parada, e confira em qual número o laço termina.",
"common_error": "A armadilha mais perigosa é o `continue` em um `while` antes da atualização do contador: a volta é abandonada, o contador nunca avança e o laço trava para sempre. No `for`, isso não acontece, porque a atualização roda mesmo com `continue`. Outro erro é confundir os papéis e usar `break` querendo pular um item, encerrando o laço inteiro sem perceber. E há quem espalhe vários `break`s pelo bloco, tornando imprevisível quando o laço para.",
"quiz": [
{"question": "Qual a diferença entre `break` e `continue`?", "answer": "O break encerra o laço inteiro; o continue abandona só a volta atual e segue para a próxima.", "explanation": "Busca que encontrou o item pede break; item a ignorar pede continue."},
{"question": "Em laços aninhados, qual laço o `break` encerra?", "answer": "Apenas o laço mais interno em que ele está.", "explanation": "O laço externo continua suas voltas normalmente."},
{"question": "Por que `continue` em um `while` exige cuidado extra?", "answer": "Porque ele pula o restante do bloco, incluindo a atualização do contador, podendo travar o laço.", "explanation": "No for, a atualização é executada mesmo quando há continue."}
],
"summary": "O `break` encerra o laço imediatamente, ideal para buscas e saídas de emergência; o `continue` pula a volta atual, ideal para ignorar itens. Ambos afetam só o laço mais interno e devem ser usados com moderação e condições claras no topo do bloco.",
"next_bridge": "Você já repete e decide, mas o código ainda é uma sequência solta de comandos. Na próxima aula, as funções entram para agrupar trechos reutilizáveis com nome próprio."
},
{
"number": 19,
"title": "Funções: declarando e chamando",
"objective": "Ao final desta aula, você saberá declarar funções com nome, chamá-las quantas vezes precisar e entender como elas organizam o programa em tarefas reutilizáveis e testáveis.",
"explanation": [
"Uma função é um bloco de código com nome, guardado para ser executado quando chamado. Declara-se com a palavra `function`, o nome, parênteses e o bloco entre chaves: `function saudar() { console.log(\"Olá!\"); }`. Declarar não executa nada — apenas registra a receita. A execução acontece na chamada, escrevendo o nome seguido de parênteses: `saudar();`. Cada chamada roda o bloco inteiro de novo, do começo ao fim.",
"O ganho principal é a reutilização sem duplicação: em vez de copiar o mesmo trecho em cinco lugares, você o escreve uma vez e chama cinco vezes. Se a regra mudar, altera-se um único lugar e todos os chamadores recebem a correção. Funções também dão nome a tarefas — `calcularFrete`, `validarEmail`, `mostrarResumo` —, e um programa bem dividido em funções se lê como uma lista de intenções, em vez de uma sequência misteriosa de comandos.",
"Nomes de função seguem o camelCase e, por convenção, começam com um verbo que diz o que ela faz: `exibirTotal`, `somarPrecos`, `verificarEstoque`. Uma boa função faz uma coisa só e faz bem; se o nome precisa de “e” para ser descrito — `calcularEExibirEEnviar` —, provavelmente são três funções disfarçadas. Funções curtas e focadas são mais fáceis de testar isoladamente no console, chamando-as com valores diferentes e conferindo o comportamento.",
"Por enquanto, nossas funções apenas executam ações, como exibir mensagens. Nas próximas aulas, elas ganharão parâmetros, para receber dados diferentes a cada chamada, e retorno, para devolver resultados a quem chamou. Mesmo sem isso, já dá para organizar um programa: declarar as funções no topo e, abaixo, a sequência principal que as chama na ordem desejada. Esse desenho — receitas primeiro, execução depois — é a espinha dorsal de praticamente todo código JavaScript que você vai ler."
],
"code": """function exibirCabecalho() {
  console.log("==============================");
  console.log("   PAPELARIA CENTRAL");
  console.log("==============================");
}

function exibirRodape() {
  console.log("------------------------------");
  console.log("Obrigado pela preferência!");
}

exibirCabecalho();
console.log("Item: caderno ........ R$ 18.90");
console.log("Item: caneta ......... R$ 3.50");
console.log("Total ................ R$ 22.40");
exibirRodape();

console.log("");
exibirCabecalho();
console.log("Segunda via do recibo.");
exibirRodape();
// Saída esperada: o cabeçalho, os itens e o rodapé; depois,
// novamente o cabeçalho, a frase da segunda via e o rodapé.""",
"code_explanation": [
"`function exibirCabecalho() { ... }` — declara a função; nada é exibido neste momento, apenas a receita é registrada.",
"`exibirCabecalho();` — a chamada executa o bloco; os parênteses são obrigatórios para chamar.",
"A segunda chamada a `exibirCabecalho()` reaproveita o mesmo código, sem duplicar as três linhas do cabeçalho.",
"`exibirRodape` segue o mesmo padrão, separando a responsabilidade de fechar o recibo.",
"A sequência principal do programa fica legível: cabeçalho, itens, rodapé — como um roteiro."
],
"example2_title": "Organizando a rotina da manhã",
"example2_context": "Um aplicativo de hábitos mostra a rotina matinal do usuário em etapas. Cada etapa vira uma função, e o programa principal as chama na ordem, podendo repetir uma etapa quando necessário.",
"code2": """function acordar() {
  console.log("07:00 - Acordar e abrir as janelas.");
}

function exercitar() {
  console.log("07:15 - Alongamento de 10 minutos.");
}

function tomarCafe() {
  console.log("07:30 - Café da manhã reforçado.");
}

function revisarAgenda() {
  console.log("08:00 - Revisar compromissos do dia.");
}

console.log("Rotina de hoje:");
acordar();
exercitar();
tomarCafe();
revisarAgenda();
console.log("Rotina concluída. Bom dia!");
// Saída esperada: o título, as quatro etapas com horários
// e a frase de encerramento.""",
"example2_explanation": "Cada etapa é uma função pequena com nome que diz o que faz, e o programa principal é apenas a sequência de chamadas — fácil de reordenar, comentar uma etapa ou inserir uma nova. Se o horário do alongamento mudar, altera-se só a função `exercitar`. Esse é o espírito da organização em funções: detalhes dentro delas, roteiro fora delas.",
"hands_on": [
"No console, declare `function saudar() { console.log(\"Olá!\"); }` e perceba que nada acontece até chamar `saudar();`.",
"Chame a função três vezes seguidas e observe a repetição do bloco.",
"Tente chamar a função sem parênteses, só `saudar`, e veja o que o console mostra.",
"Crie uma função `mostrarData` que exiba uma data fixa e chame-a duas vezes.",
"Declare duas funções, `abrir` e `fechar`, e monte uma sequência principal que as chame em ordem.",
"Altere o texto dentro de uma função já chamada e reexecute as chamadas para ver a mudança valer para todas."
],
"exercise": "Crie três funções: `mostrarTitulo`, que exibe \"=== Lista de compras ===\"; `mostrarItens`, que exibe três itens, um por linha; e `mostrarFim`, que exibe \"=== Fim da lista ===\". Depois, chame as três na ordem correta para montar a lista completa.",
"solution_code": """function mostrarTitulo() {
  console.log("=== Lista de compras ===");
}

function mostrarItens() {
  console.log("- arroz");
  console.log("- feijão");
  console.log("- café");
}

function mostrarFim() {
  console.log("=== Fim da lista ===");
}

mostrarTitulo();
mostrarItens();
mostrarFim();
// Saída esperada: o título, os três itens e o fechamento,
// cada um em sua linha.""",
"solution_explanation": "Cada função cuida de uma parte da lista, e as chamadas em sequência montam o resultado. Se amanhã a lista ganhar um quarto item, basta editar `mostrarItens`. O critério de acerto é a saída completa e ordenada, produzida pelas três chamadas — nenhuma linha da lista deve estar fora das funções.",
"challenge": "Crie uma função `contarAteDez` que use um laço `for` para exibir os números de 1 a 10. Chame-a duas vezes, com uma linha separadora entre as chamadas. Depois crie `contagemRegressiva` e chame as duas em sequência.",
"common_error": "O erro mais comum é declarar a função e esquecer de chamá-la, esperando que ela execute sozinha — declarar só registra a receita. O segundo é chamar sem parênteses: `saudar;` apenas referencia a função, sem executá-la, e o console mostra o código dela. E há a troca de nome entre declaração e chamada, que gera ReferenceError; confira a grafia exata, incluindo maiúsculas.",
"quiz": [
{"question": "O que acontece quando você declara uma função?", "answer": "Nada é executado; a função apenas fica registrada, esperando ser chamada.", "explanation": "A execução só acontece na chamada, com nome e parênteses."},
{"question": "Por que agrupar código em funções em vez de copiar e colar?", "answer": "Para reutilizar sem duplicar: uma correção vale para todas as chamadas, e o programa ganha nomes que explicam as tarefas.", "explanation": "Funções curtas e focadas também são mais fáceis de testar."},
{"question": "O que `saudar;` sem parênteses faz?", "answer": "Apenas referencia a função, sem executá-la.", "explanation": "Os parênteses são o sinal de chamada."}
],
"summary": "Funções agrupam código reutilizável sob um nome: declara-se com `function`, executa-se chamando com parênteses. Elas eliminam duplicação, organizam o programa em tarefas e tornam cada trecho testável isoladamente. Nomes em camelCase começando com verbo deixam a intenção clara.",
"next_bridge": "Funções que sempre fazem exatamente a mesma coisa têm uso limitado. Na próxima aula, os parâmetros permitem que cada chamada trabalhe com dados diferentes — e valores padrão cobrem quem não informar nada."
},
{
"number": 20,
"title": "Parâmetros e valores padrão",
"objective": "Ao final desta aula, você saberá declarar funções com parâmetros, passar argumentos em cada chamada, definir valores padrão e entender o que acontece quando um argumento falta ou sobra.",
"explanation": [
"Parâmetros são os dados que uma função recebe para trabalhar. Eles são declarados entre os parênteses da função, como variáveis locais: `function saudar(nome) { console.log(\"Olá, \" + nome); }`. Na chamada, os valores entregues são os argumentos: `saudar(\"Ana\")` faz `nome` valer \"Ana\" durante aquela execução. Na chamada seguinte, `saudar(\"Bruno\")` usa outro valor, sem alterar a função. É assim que uma única receita atende a infinitos casos.",
"Uma função pode ter vários parâmetros, separados por vírgula, e os argumentos são combinados pela posição: o primeiro argumento vai para o primeiro parâmetro, e assim por diante. Trocar a ordem na chamada troca os valores dentro da função, sem nenhum aviso — por isso, ao chamar funções com muitos parâmetros, confira a ordem com atenção. Nomes de parâmetros descritivos ajudam quem lê a chamada a adivinhar o que cada posição significa.",
"Valores padrão entram em cena quando um argumento pode faltar: `function saudar(nome = \"visitante\")` usa \"visitante\" se a chamada for `saudar()` ou `saudar(undefined)`. Sem valor padrão, um parâmetro sem argumento vale `undefined`, e usá-lo em contas produz `NaN` ou frases com a palavra undefined no meio. Definir padrões sensatos para os parâmetros opcionais torna a função robusta e documenta, na própria assinatura, o que é esperado quando nada é informado.",
"Argumentos a mais do que parâmetros são simplesmente ignorados pela função — o JavaScript não acusa erro. Isso é flexível, mas também esconde enganos: se você passar três valores para uma função de dois parâmetros esperando que o terceiro faça algo, nada acontecerá. Na outra direção, parâmetros sem argumento e sem padrão viram `undefined`. Conhecer essas duas regras evita surpresas ao ler código alheio e ao depurar as próprias chamadas."
],
"code": """function saudar(nome = "visitante") {
  console.log(`Olá, ${nome}! Seja bem-vindo(a).`);
}

saudar("Ana");
saudar("Bruno");
saudar();

function apresentarProduto(nome, preco, emEstoque = true) {
  let status = emEstoque ? "em estoque" : "esgotado";
  console.log(`${nome}: R$ ${preco} (${status})`);
}

apresentarProduto("Mochila", 149.9);
apresentarProduto("Garrafa térmica", 59.9, false);

function somarTres(a, b, c) {
  console.log("Soma:", a + b + c);
}

somarTres(10, 20, 30);
somarTres(10, 20);
// Saída esperada:
// Olá, Ana! Seja bem-vindo(a).
// Olá, Bruno! Seja bem-vindo(a).
// Olá, visitante! Seja bem-vindo(a).
// Mochila: R$ 149.9 (em estoque)
// Garrafa térmica: R$ 59.9 (esgotado)
// Soma: 60
// Soma: NaN""",
"code_explanation": [
"`function saudar(nome = \"visitante\")` — o parâmetro `nome` tem valor padrão, usado quando a chamada não passa argumento.",
"`saudar(\"Ana\")` e `saudar()` — a mesma função produz saudações diferentes conforme o argumento, ou a falta dele.",
"`function apresentarProduto(nome, preco, emEstoque = true)` — três parâmetros; o último é opcional, com padrão `true`.",
"`apresentarProduto(\"Garrafa térmica\", 59.9, false)` — os argumentos combinam pela posição: nome, preço e estoque.",
"`somarTres(10, 20)` — falta o terceiro argumento, `c` vale `undefined` e a soma vira `NaN`, o “não é um número”."
],
"example2_title": "Calculando o frete por peso e região",
"example2_context": "Uma transportadora cobra o frete a partir de uma base por quilo, com uma taxa extra opcional para entregas urgentes. A função de cálculo recebe peso e urgência, e a maioria dos pedidos é comum, sem urgência.",
"code2": """function calcularFrete(pesoKg, urgente = false) {
  let base = pesoKg * 4.5;
  let total = urgente ? base * 1.8 : base;
  console.log(`Peso: ${pesoKg} kg | Urgente: ${urgente} | Frete: R$ ${total.toFixed(2)}`);
}

calcularFrete(2);
calcularFrete(2, true);
calcularFrete(10);
calcularFrete(0.5, true);
// Saída esperada:
// Peso: 2 kg | Urgente: false | Frete: R$ 9.00
// Peso: 2 kg | Urgente: true | Frete: R$ 16.20
// Peso: 10 kg | Urgente: false | Frete: R$ 45.00
// Peso: 0.5 kg | Urgente: true | Frete: R$ 4.05""",
"example2_explanation": "O parâmetro `urgente` com padrão `false` reflete o caso comum: quem chama só informa o peso, e a urgência é optativa. Isso mantém as chamadas simples sem esconder a possibilidade do serviço expresso. Note que parâmetros com padrão devem vir depois dos obrigatórios — se o opcional viesse primeiro, não haveria como pular só ele na chamada posicional.",
"hands_on": [
"No console, declare `function dobro(n) { console.log(n * 2); }` e chame com 5, 12 e 0.5.",
"Crie `function cumprimentar(nome, cidade)` que monte uma frase com os dois dados e teste com valores seus.",
"Adicione um valor padrão a um parâmetro e chame a função com e sem o argumento correspondente.",
"Chame uma função de dois parâmetros passando três argumentos e confirme que o extra é ignorado.",
"Chame uma função de dois parâmetros passando um só e observe o `undefined` ou `NaN` resultante.",
"Troque a ordem dos argumentos em uma chamada e veja o efeito silencioso da troca."
],
"exercise": "Crie a função `mostrarPedido(produto, quantidade = 1, precoUnitario)` — atenção: reorganize os parâmetros para que o opcional fique por último. A função deve exibir uma frase com produto, quantidade e total calculado. Chame-a uma vez informando a quantidade e outra sem informar, usando o padrão.",
"solution_code": """function mostrarPedido(produto, precoUnitario, quantidade = 1) {
  let total = precoUnitario * quantidade;
  console.log(`${quantidade} x ${produto} = R$ ${total.toFixed(2)}`);
}

mostrarPedido("caderno", 18.9, 3);
mostrarPedido("caneta", 3.5);
// Saída esperada:
// 3 x caderno = R$ 56.70
// 1 x caneta = R$ 3.50""",
"solution_explanation": "O parâmetro opcional `quantidade` foi colocado por último, depois dos obrigatórios, para que possa ser omitido na chamada. Na segunda chamada, o padrão 1 entra em ação e o total é o próprio preço unitário. Se o opcional estivesse no meio, não haveria como informar o preço sem informar também a quantidade.",
"challenge": "Crie a função `formatarPreco(valor, moeda = \"R$\", casas = 2)` que exiba o valor formatado com `toFixed(casas)` e o símbolo da moeda. Chame-a só com o valor, com valor e outra moeda, e com todos os argumentos, incluindo zero casas decimais.",
"common_error": "O erro mais comum é trocar a ordem dos argumentos na chamada, alimentando cada parâmetro com o dado errado sem nenhum aviso. Outro é esquecer um argumento obrigatório e ver `undefined` ou `NaN` na saída — o diagnóstico é conferir a assinatura da função e contar os argumentos. E há quem coloque parâmetro com padrão antes dos obrigatórios, tornando o padrão inalcançável na prática; opcionais sempre por último.",
"quiz": [
{"question": "Qual a diferença entre parâmetro e argumento?", "answer": "Parâmetro é a variável declarada na função; argumento é o valor entregue na chamada.", "explanation": "Os argumentos são combinados com os parâmetros pela posição."},
{"question": "O que acontece ao chamar `saudar()` se a função é `function saudar(nome = \"visitante\")`?", "answer": "O parâmetro nome assume o valor padrão \"visitante\".", "explanation": "Sem valor padrão, ele valeria undefined."},
{"question": "O que acontece com argumentos a mais em uma chamada?", "answer": "São ignorados, sem erro.", "explanation": "Já parâmetros sem argumento e sem padrão valem undefined."}
],
"summary": "Parâmetros tornam as funções reutilizáveis com dados diferentes a cada chamada, combinados pela posição. Valores padrão cobrem argumentos omitidos e devem ficar por último na lista. Argumentos extras são ignorados; parâmetros sem valor viram `undefined`.",
"next_bridge": "Até aqui, suas funções só exibem coisas. Na próxima aula, o `return` faz a função devolver um resultado para quem chamou, permitindo compor cálculos e guardar valores."
}
,{
"number": 21,
"title": "Retorno de valores com return",
"objective": "Ao final desta aula, você saberá fazer funções devolverem resultados com `return`, usar esses resultados em cálculos e outras funções, e entender que o `return` encerra a função imediatamente.",
"explanation": [
"O `return` faz a função entregar um valor a quem a chamou: `function somar(a, b) { return a + b; }`. A chamada `somar(2, 3)` passa a valer 5, como se fosse o próprio número — pode ser guardada em variável, exibida, comparada ou usada dentro de outra conta. É isso que transforma funções em peças de cálculo combináveis, em vez de apenas exibidoras de mensagens. Uma função sem `return` devolve `undefined`, como você viu ao usar `console.log` no console.",
"Ao executar um `return`, a função termina na hora: nenhuma linha abaixo dele roda naquela chamada. Isso permite o padrão da saída antecipada — validar as condições de erro no topo e retornar cedo, deixando o caminho principal livre de aninhamentos. Por exemplo, uma função de desconto pode retornar 0 imediatamente se o cliente não tiver direito, e só depois calcular o desconto de quem tem. O código fica plano e cada caso é tratado em seu lugar.",
"Uma função pode ter vários `return` em ramos diferentes, mas apenas um deles executa por chamada — o primeiro alcançado. Também pode retornar qualquer tipo de valor: número, string, boolean, e mais adiante arrays e objetos. Retornar um boolean é especialmente útil para funções de pergunta, como `ehMaiorDeIdade(idade)`, que devolve `true` ou `false` para ser usado direto em um `if`. O nome começando com “eh” ou “tem” sinaliza esse tipo de função.",
"Vale separar responsabilidades: funções que calculam e retornam são fáceis de testar e reutilizar, porque não dependem de onde o resultado será mostrado. Quem chama decide se exibe, guarda ou soma com outra coisa. Já misturar cálculo e exibição dentro da mesma função amarra o resultado à tela e dificulta o reaproveitamento. A regra prática: calcule e retorne; exiba na borda do programa, onde a interação com a pessoa acontece."
],
"code": """function somar(a, b) {
  return a + b;
}

let resultado = somar(10, 25);
console.log("Resultado guardado:", resultado);
console.log("Usando direto na conta:", somar(5, 5) * 2);
console.log("Somando chamadas:", somar(somar(1, 2), somar(3, 4)));

function ehMaiorDeIdade(idade) {
  return idade >= 18;
}

if (ehMaiorDeIdade(20)) {
  console.log("Pode entrar.");
} else {
  console.log("Entrada não permitida.");
}

function aplicarDesconto(preco, ehAssinante) {
  if (!ehAssinante) {
    return preco;
  }
  return preco * 0.9;
}

console.log("Assinante paga:", aplicarDesconto(100, true));
console.log("Não assinante paga:", aplicarDesconto(100, false));
// Saída esperada:
// Resultado guardado: 35
// Usando direto na conta: 20
// Somando chamadas: 10
// Pode entrar.
// Assinante paga: 90
// Não assinante paga: 100""",
"code_explanation": [
"`return a + b;` — a função entrega a soma a quem chamou; a chamada passa a valer esse número.",
"`let resultado = somar(10, 25);` — o valor retornado é guardado para uso posterior, como qualquer outro dado.",
"`somar(somar(1, 2), somar(3, 4))` — chamadas podem alimentar outras chamadas, compondo cálculos em camadas.",
"`return idade >= 18;` — retorna o boolean da comparação, pronto para ser usado na condição do `if`.",
"`if (!ehAssinante) { return preco; }` — saída antecipada: quem não é assinante retorna o preço cheio e a função termina ali."
],
"example2_title": "Calculando a média e a situação do aluno",
"example2_context": "Uma escola precisa da média de três notas e da situação final do aluno. Duas funções pequenas e reutilizáveis resolvem: uma calcula a média, outra decide a situação a partir dela.",
"code2": """function calcularMedia(n1, n2, n3) {
  return (n1 + n2 + n3) / 3;
}

function situacaoDoAluno(media) {
  if (media >= 7) {
    return "Aprovado";
  }
  if (media >= 5) {
    return "Recuperação";
  }
  return "Reprovado";
}

let mediaAna = calcularMedia(8, 7.5, 9);
console.log("Média da Ana:", mediaAna.toFixed(2));
console.log("Situação:", situacaoDoAluno(mediaAna));

let mediaBruno = calcularMedia(4, 5, 3.5);
console.log("Média do Bruno:", mediaBruno.toFixed(2));
console.log("Situação:", situacaoDoAluno(mediaBruno));
// Saída esperada:
// Média da Ana: 8.17
// Situação: Aprovado
// Média do Bruno: 4.17
// Situação: Reprovado""",
"example2_explanation": "Cada função faz uma coisa e devolve o resultado: `calcularMedia` entrega um número, `situacaoDoAluno` entrega um texto. A saída antecipada dispensa o `else if` na segunda função, porque cada `return` encerra a chamada — se a média não é de aprovação, o teste seguinte já sabe disso. Como nada é exibido dentro das funções, elas serviriam igual para uma tela, um relatório ou um teste automático.",
"hands_on": [
"No console, declare `function triplo(n) { return n * 3; }` e guarde `triplo(7)` em uma variável para exibir.",
"Use o retorno dentro de uma conta maior, como `triplo(4) + 10`, e confira o resultado.",
"Crie `function ehPar(n)` retornando o boolean de `n % 2 === 0` e teste em um `if`.",
"Escreva uma função com retorno antecipado para valores inválidos e teste os dois caminhos.",
"Chame uma função sem `return` e guarde o resultado, confirmando que é `undefined`.",
"Coloque um `console.log` depois de um `return` e confirme que ele nunca executa."
],
"exercise": "Crie a função `calcularAreaRetangulo(largura, altura)` que retorne a área. Depois crie `descreverArea(area)` que retorne \"Grande\" se a área for maior ou igual a 100, \"Média\" se for maior ou igual a 30 e \"Pequena\" nos demais casos. Teste com um retângulo de 12 por 9, exibindo a área e a descrição.",
"solution_code": """function calcularAreaRetangulo(largura, altura) {
  return largura * altura;
}

function descreverArea(area) {
  if (area >= 100) {
    return "Grande";
  }
  if (area >= 30) {
    return "Média";
  }
  return "Pequena";
}

let area = calcularAreaRetangulo(12, 9);
console.log("Área:", area);
console.log("Descrição:", descreverArea(area));
// Saída esperada:
// Área: 108
// Descrição: Grande""",
"solution_explanation": "A primeira função devolve o produto das medidas; a segunda recebe esse número e devolve o rótulo, usando retornos antecipados em vez de `else if`. O programa principal compõe as duas e só exibe no final. Trocar as medidas e reexecutar mostra os outros rótulos sem tocar nas funções.",
"challenge": "Crie a função `converterParaFahrenheit(celsius)` retornando `celsius * 9 / 5 + 32` e a função `descreverTemperatura(fahrenheit)` retornando \"Quente\" acima de 86, \"Agradável\" entre 64 e 86 e \"Frio\" abaixo disso. Teste com 0, 25 e 40 graus Celsius, exibindo conversão e descrição.",
"common_error": "O erro mais comum é calcular dentro da função e esquecer o `return`, recebendo `undefined` do lado de fora — o sintoma é a variável de resultado vazia ou `NaN` nas contas seguintes. Outro deslize é colocar código depois do `return` esperando que ele execute; não executa. E há quem exiba com `console.log` dentro da função achando que isso entrega o valor a quem chamou: exibir e retornar são coisas diferentes, e só o `return` entrega.",
"quiz": [
{"question": "O que uma função sem `return` devolve?", "answer": "Devolve undefined.", "explanation": "É o mesmo que acontecia com o console.log no console do navegador."},
{"question": "O que acontece com as linhas abaixo de um `return` executado?", "answer": "Elas não executam; a função termina imediatamente naquele ponto.", "explanation": "Isso permite o padrão da saída antecipada para casos especiais."},
{"question": "Por que separar cálculo de exibição?", "answer": "Porque a função que retorna pode ser reutilizada e testada em qualquer contexto; quem chama decide o que fazer com o resultado.", "explanation": "Exibir dentro da função amarra o resultado à tela."}
],
"summary": "O `return` entrega um valor a quem chamou e encerra a função na hora. Retornos podem alimentar variáveis, contas, condições e outras funções, compondo cálculos em peças reutilizáveis. Saídas antecipadas tratam casos especiais no topo e mantêm o caminho principal limpo.",
"next_bridge": "Existe uma sintaxe mais curta para escrever funções, muito usada no JavaScript moderno. Na próxima aula, as arrow functions — e quando elas são a melhor escolha."
},
{
"number": 22,
"title": "Arrow functions",
"objective": "Ao final desta aula, você saberá escrever funções com a sintaxe de seta, usar o retorno implícito em funções de uma linha e reconhecer quando a declaração tradicional continua mais adequada.",
"explanation": [
"A arrow function é uma forma compacta de escrever uma função: `const somar = (a, b) => { return a + b; };`. Os parâmetros vêm entre parênteses, a seta `=>` separa, e o bloco segue entre chaves. Como ela é um valor, costuma ser guardada em uma constante com nome, e a chamada é idêntica à de qualquer função: `somar(2, 3)`. Para quem lê código moderno, essa sintaxe aparece o tempo todo, especialmente em métodos de array que veremos adiante.",
"Quando o corpo é uma única expressão, as chaves e o `return` podem ser omitidos: `const somar = (a, b) => a + b;`. Esse é o retorno implícito — o valor da expressão é devolvido automaticamente. Com um único parâmetro, até os parênteses são opcionais: `const dobro = n => n * 2;`. Sem parâmetros, os parênteses vazios são obrigatórios: `const saudar = () => \"Olá!\";`. Essas abreviações deixam funções pequenas muito legíveis, quase como fórmulas.",
"O cuidado é não abreviar demais: se a função tem várias linhas, decisões ou efeitos colaterais, volte às chaves e ao `return` explícito, ou mesmo à declaração tradicional com `function`. Também atenção a um detalhe: ao retornar um objeto com retorno implícito, é preciso envolver o objeto em parênteses, `() => ({ nome: \"Ana\" })`, porque as chaves sozinhas seriam lidas como bloco da função. Esse é um erro que você encontrará em código real; reconheça o padrão.",
"Há ainda uma diferença de comportamento em relação ao `this`, palavra que aponta para o contexto de execução: arrow functions não têm `this` próprio e herdam o do ambiente onde foram criadas, enquanto funções tradicionais recebem o `this` de quem as chama. Isso importa em objetos e eventos, temas futuros. Para funções utilitárias comuns — cálculos, transformações, verificações —, as duas formas se equivalem, e a escolha é de estilo e consistência com o restante do código."
],
"code": """const somar = (a, b) => a + b;
console.log("Soma:", somar(10, 25));

const dobro = n => n * 2;
console.log("Dobro de 21:", dobro(21));

const saudar = () => "Olá, mundo!";
console.log(saudar());

const ehPar = n => n % 2 === 0;
console.log("8 é par?", ehPar(8));
console.log("7 é par?", ehPar(7));

const calcularDesconto = (preco, percentual) => {
  let desconto = preco * (percentual / 100);
  return preco - desconto;
};
console.log("Preço com 20% de desconto:", calcularDesconto(200, 20));

const criarProduto = nome => ({ nome: nome, disponivel: true });
console.log(criarProduto("Teclado"));
// Saída esperada:
// Soma: 35
// Dobro de 21: 42
// Olá, mundo!
// 8 é par? true
// 7 é par? false
// Preço com 20% de desconto: 160
// { nome: 'Teclado', disponivel: true }""",
"code_explanation": [
"`const somar = (a, b) => a + b;` — arrow function com retorno implícito: a expressão é devolvida sem `return`.",
"`const dobro = n => n * 2;` — com um só parâmetro, os parênteses são opcionais.",
"`const saudar = () => \"Olá, mundo!\";` — sem parâmetros, os parênteses vazios são obrigatórios.",
"`const calcularDesconto = (preco, percentual) => { ... }` — corpo com várias linhas pede chaves e `return` explícito.",
"`nome => ({ nome: nome, disponivel: true })` — os parênteses em volta do objeto evitam que as chaves sejam lidas como bloco."
],
"example2_title": "Conversores rápidos para uma loja",
"example2_context": "Uma loja que vende para o exterior precisa converter preços e medidas com frequência. Pequenas arrow functions de uma linha funcionam como uma caixa de ferramentas de conversões.",
"code2": """const reaisParaDolares = reais => reais / 5.2;
const kgParaLibras = kg => kg * 2.20462;
const cmParaPolegadas = cm => cm / 2.54;

let precoReais = 260;
console.log(`R$ ${precoReais} = US$ ${reaisParaDolares(precoReais).toFixed(2)}`);
console.log(`2 kg = ${kgParaLibras(2).toFixed(2)} libras`);
console.log(`30 cm = ${cmParaPolegadas(30).toFixed(2)} polegadas`);

const formatarPreco = valor => `R$ ${valor.toFixed(2)}`;
console.log("Preço formatado:", formatarPreco(49.9));
// Saída esperada:
// R$ 260 = US$ 50.00
// 2 kg = 4.41 libras
// 30 cm = 11.81 polegadas
// Preço formatado: R$ 49.90""",
"example2_explanation": "Cada conversor é uma fórmula de uma linha, e a sintaxe de seta deixa isso evidente: parâmetro, seta, expressão. Guardar as funções em constantes com nomes descritivos cria um vocabulário reutilizável no restante do programa. Se uma conversão ganhasse regras extras — taxas diferentes por faixa de valor, por exemplo —, ela migraria para o corpo com chaves ou para uma declaração tradicional, sem mudar as chamadas.",
"hands_on": [
"No console, reescreva uma função sua da aula anterior como arrow function com retorno implícito.",
"Crie `const quadrado = n => n * n;` e teste com vários valores.",
"Crie uma arrow sem parâmetros que retorne a data de hoje como texto fixo e chame-a.",
"Escreva uma arrow com corpo em chaves e `return` explícito para um cálculo em duas etapas.",
"Tente retornar um objeto sem os parênteses em volta e observe o resultado inesperado; depois corrija.",
"Compare lado a lado a mesma função nas duas sintaxes e escolha a que você acha mais legível."
],
"exercise": "Crie três arrow functions: `areaQuadrado`, que recebe o lado e retorna a área; `ehPositivo`, que retorna se o número é maior que zero; e `saudacaoPersonalizada`, que recebe um nome e retorna a frase \"Olá, NOME!\" usando template string. Teste as três e exiba os resultados.",
"solution_code": """const areaQuadrado = lado => lado * lado;
const ehPositivo = n => n > 0;
const saudacaoPersonalizada = nome => `Olá, ${nome}!`;

console.log("Área do quadrado de lado 6:", areaQuadrado(6));
console.log("10 é positivo?", ehPositivo(10));
console.log("-3 é positivo?", ehPositivo(-3));
console.log(saudacaoPersonalizada("Marina"));
// Saída esperada:
// Área do quadrado de lado 6: 36
// 10 é positivo? true
// -3 é positivo? false
// Olá, Marina!""",
"solution_explanation": "As três funções têm um único parâmetro e uma única expressão, então dispensam parênteses nos parâmetros, chaves e `return`. Cada uma lê como uma fórmula nomeada. Se alguma precisasse de uma segunda etapa, ganharia chaves e `return` explícito, mantendo o mesmo nome e as mesmas chamadas.",
"challenge": "Crie a arrow function `classificarNota` usando ternários encadeados com moderação: retorna \"Aprovado\" para nota maior ou igual a 7, \"Recuperação\" para maior ou igual a 5 e \"Reprovado\" nos demais casos. Teste com 9, 6 e 3 e avalie se a versão com `function` e retornos antecipados não ficaria mais clara.",
"common_error": "O erro mais comum é esquecer que, com chaves, o `return` volta a ser obrigatório: `const dobro = n => { n * 2; };` devolve `undefined`. Outro é tentar retorno implícito de objeto sem parênteses, gerando comportamento estranho. E há a confusão de sintaxe ao trocar `=>` por `->` ou `>=`, que gera SyntaxError. A regra de bolso: uma expressão, sem chaves e sem `return`; várias linhas, com chaves e com `return`.",
"quiz": [
{"question": "O que é o retorno implícito de uma arrow function?", "answer": "Quando o corpo é uma única expressão sem chaves, o valor dela é devolvido automaticamente, sem escrever return.", "explanation": "Com chaves, o return volta a ser necessário."},
{"question": "Quando os parênteses dos parâmetros são opcionais?", "answer": "Quando há exatamente um parâmetro, como em `n => n * 2`.", "explanation": "Com zero ou vários parâmetros, os parênteses são obrigatórios."},
{"question": "Por que envolver um objeto retornado em parênteses?", "answer": "Para que as chaves do objeto não sejam interpretadas como o bloco da função.", "explanation": "Sem os parênteses, `() => { nome: \"Ana\" }` não devolve o objeto esperado."}
],
"summary": "Arrow functions escrevem funções de forma compacta, com retorno implícito para expressões únicas e parênteses opcionais para um só parâmetro. Com várias linhas, usam chaves e `return` explícito. São onipresentes no JavaScript moderno, sobretudo em métodos de array.",
"next_bridge": "Você já declarou variáveis dentro e fora de funções sem formalizar onde cada uma vive. Na próxima aula, o escopo explica onde cada nome existe e por que alguns somem ao sair do bloco."
},
{
"number": 23,
"title": "Escopo de variáveis",
"objective": "Ao final desta aula, você saberá distinguir escopo global, de função e de bloco, prever onde uma variável pode ser acessada e evitar colisões de nomes entre trechos do programa.",
"explanation": [
"Escopo é a região do código onde um nome existe e pode ser usado. Uma variável declarada fora de qualquer bloco ou função tem escopo global: pode ser lida em todo o programa. Variáveis declaradas dentro de uma função têm escopo de função: nascem quando a função é chamada, existem durante a execução e desaparecem ao final. E variáveis declaradas com `let` ou `const` dentro de chaves — um `if`, um laço, um bloco solto — têm escopo de bloco: só vivem ali dentro.",
"Essa separação é uma proteção. O contador `i` de um `for` não vaza para o resto do programa, e duas funções podem usar uma variável chamada `total` sem interferir uma na outra, porque cada uma tem a sua. Sem escopo, qualquer trecho poderia alterar qualquer variável, e depurar seria caçar quem mexeu no valor. A regra de ouro é declarar cada variável no menor escopo possível: se ela só é usada dentro de um bloco, é lá que deve nascer.",
"Quando um nome é usado, o JavaScript procura do escopo mais interno para o mais externo: primeiro no bloco atual, depois na função que o envolve, depois no global. Se encontrar, usa aquele; se não encontrar em nenhum, gera ReferenceError. Isso permite que uma função leia variáveis globais, mas também cria a armadilha do sombreamento: declarar dentro da função uma variável com o mesmo nome de uma global faz a interna esconder a externa naquele trecho, e alterações na interna não afetam a global.",
"O antigo `var` ignora o escopo de bloco: uma variável declarada com `var` dentro de um `if` continua existindo fora dele, vazando para a função inteira. Esse comportamento causou gerações de bugs e é o motivo de `let` e `const` terem sido criados. Em código moderno, use apenas `let` e `const`, e o escopo se comporta como a indentação sugere: o que está dentro das chaves, fica dentro das chaves."
],
"code": """let mensagemGlobal = "Estou em todo lugar";

function demonstrarEscopo() {
  let mensagemLocal = "Só existo dentro da função";
  console.log(mensagemGlobal);
  console.log(mensagemLocal);

  if (true) {
    let mensagemDoBloco = "Só existo dentro do if";
    console.log(mensagemDoBloco);
    console.log(mensagemLocal);
  }
}

demonstrarEscopo();
console.log(mensagemGlobal);

let contador = 100;
for (let contador = 0; contador < 3; contador++) {
  console.log("Dentro do laço:", contador);
}
console.log("Fora do laço:", contador);
// Saída esperada:
// Estou em todo lugar
// Só existo dentro da função
// Só existo dentro do if
// Só existo dentro da função
// Estou em todo lugar
// Dentro do laço: 0
// Dentro do laço: 1
// Dentro do laço: 2
// Fora do laço: 100""",
"code_explanation": [
"`let mensagemGlobal` fora de tudo — pode ser lida dentro da função e fora dela.",
"`let mensagemLocal` dentro da função — existe só durante a chamada; tentar usá-la fora geraria ReferenceError.",
"`let mensagemDoBloco` dentro do `if` — escopo de bloco: visível ali dentro, invisível depois das chaves.",
"O `if` enxerga `mensagemLocal`, porque a busca por nomes sobe do bloco para a função e depois para o global.",
"O `contador` do `for` sombreia o `contador` global durante o laço; ao sair, o global continua valendo 100, intacto."
],
"example2_title": "Calculando o total sem poluir o programa",
"example2_context": "Uma função calcula o total de um pedido com imposto, usando variáveis temporárias que só fazem sentido durante o cálculo. O restante do programa só precisa do resultado final.",
"code2": """let taxaImposto = 0.12;

function totalComImposto(subtotal) {
  let imposto = subtotal * taxaImposto;
  let total = subtotal + imposto;
  return total;
}

let totalPedido = totalComImposto(250);
console.log("Total com imposto: R$", totalPedido.toFixed(2));
console.log("Taxa aplicada:", taxaImposto);

// console.log(imposto); // ReferenceError: imposto só existe na função
// console.log(total);   // ReferenceError: total só existe na função
// Saída esperada:
// Total com imposto: R$ 280.00
// Taxa aplicada: 0.12""",
"example2_explanation": "As variáveis `imposto` e `total` são detalhes internos do cálculo e morrem ao fim da chamada, sem deixar rastros no programa. A função lê a global `taxaImposto`, o que é conveniente, mas cria uma dependência escondida: se a taxa mudar, o comportamento da função muda junto. Em código maior, costuma-se passar a taxa como parâmetro, deixando a dependência explícita na assinatura.",
"hands_on": [
"No console, declare uma variável dentro de um bloco `{ let x = 5; console.log(x); }` e tente usá-la fora.",
"Crie uma função com uma variável local e tente acessá-la depois da chamada, lendo o ReferenceError.",
"Declare uma global e uma local com o mesmo nome dentro de uma função; exiba as duas, dentro e fora.",
"Use o mesmo nome de contador em dois laços seguidos e confirme que não há conflito.",
"Compare `var` e `let` dentro de um `if`: declare com cada um e tente acessar fora do bloco.",
"Pegue um código seu e mova uma variável global para dentro da função que a usa, se for o único uso."
],
"exercise": "Declare a global `let nomeLoja = \"Livraria Horizonte\";`. Crie a função `gerarRecibo(cliente, valor)` que declare internamente `let taxaServico = valor * 0.05;` e retorne uma frase com o nome da loja, o cliente e o total com a taxa. Chame a função, exiba o resultado e, em um comentário, explique por que `taxaServico` não pode ser exibida fora da função.",
"solution_code": """let nomeLoja = "Livraria Horizonte";

function gerarRecibo(cliente, valor) {
  let taxaServico = valor * 0.05;
  let total = valor + taxaServico;
  return `${nomeLoja} - Cliente: ${cliente} - Total: R$ ${total.toFixed(2)}`;
}

console.log(gerarRecibo("Paula", 120));
// taxaServico tem escopo de função: só existe durante a chamada
// de gerarRecibo. Fora dela, o nome não existe e geraria
// ReferenceError se fosse usado.
// Saída esperada: Livraria Horizonte - Cliente: Paula - Total: R$ 126.00""",
"solution_explanation": "A função lê a global `nomeLoja` e cria suas próprias variáveis temporárias, que desaparecem ao retornar. O comentário registra o entendimento do escopo: `taxaServico` é um detalhe interno, inacessível de fora. Esse encapsulamento é o que permite reutilizar a função sem medo de colidir com variáveis do restante do programa.",
"challenge": "Escreva um programa com uma global `let visitas = 0;` e uma função `registrarVisita` que incremente a global e exiba o total. Chame-a três vezes. Depois, crie uma segunda versão em que o contador seja local à função e observe por que ela sempre exibe 1.",
"common_error": "O erro mais comum é tentar usar fora do bloco uma variável declarada dentro dele — por exemplo, declarar o total dentro de um `if` e exibi-lo depois, recebendo ReferenceError. A correção é declarar a variável antes do bloco e apenas atribuir dentro dele. Outro deslize é o sombreamento acidental: redeclarar com `let` dentro da função um nome que você queria alterar na global, e a alteração “sumir” ao fim da chamada.",
"quiz": [
{"question": "Onde vive uma variável declarada com `let` dentro de um `if`?", "answer": "Apenas dentro daquele bloco; fora das chaves, o nome não existe.", "explanation": "É o escopo de bloco, que let e const respeitam e var ignora."},
{"question": "Como o JavaScript procura um nome usado no código?", "answer": "Do escopo mais interno para o mais externo: bloco, função e, por fim, global.", "explanation": "Se não encontrar em nenhum, gera ReferenceError."},
{"question": "O que é sombreamento?", "answer": "Declarar uma variável interna com o mesmo nome de uma externa, escondendo a externa naquele trecho.", "explanation": "Alterações na interna não afetam a externa."}
],
"summary": "Escopo define onde cada nome existe: global, de função ou de bloco. A busca por nomes sobe do interno para o externo, e o sombreamento pode esconder variáveis externas. Declare cada variável no menor escopo possível e prefira `let`/`const`, que respeitam blocos, ao antigo `var`.",
"next_bridge": "Uma dúvida frequente é usar uma variável antes da linha que a declara. Na próxima aula, hoisting e a zona morta temporal explicam o que o JavaScript faz com declarações antes da execução."
},
{
"number": 24,
"title": "Hoisting e zona morta temporal",
"objective": "Ao final desta aula, você saberá o que é hoisting, por que funções declaradas podem ser chamadas antes da declaração e por que `let` e `const` geram erro se usados antes da linha que os declara.",
"explanation": [
"Antes de executar um trecho de código, o JavaScript faz uma leitura prévia registrando as declarações que encontra. Esse comportamento é chamado de hoisting, algo como “içamento”: as declarações são tratadas como se estivessem no topo do escopo. Mas atenção ao detalhe: o que sobe é a declaração, não a atribuição do valor. Essa distinção explica comportamentos que, sem ela, pareceriam mágica ou bug.",
"Com `var`, o içamento inicializa a variável com `undefined`: usar a variável antes da linha da declaração não dá erro, apenas mostra `undefined`, e o valor de verdade só chega quando a atribuição executa. Com funções declaradas com `function`, o içamento é completo: nome e corpo sobem juntos, e por isso é possível chamar uma função em uma linha acima da sua declaração. É o que permite organizar o programa com a sequência principal no topo e as funções declaradas abaixo.",
"Com `let` e `const`, a declaração também é registrada na leitura prévia, mas a variável fica em uma zona morta temporal — temporal dead zone, ou TDZ — desde o início do escopo até a linha da declaração executar. Usar o nome dentro dessa zona gera ReferenceError, com mensagem dizendo que não é possível acessar a variável antes da inicialização. Longe de ser um defeito, isso é uma proteção: em vez de um `undefined` silencioso que contamina cálculos, você recebe um erro claro apontando o uso prematuro.",
"Arrow functions guardadas em `const` seguem a regra do `const`: só podem ser chamadas depois da linha que as cria, porque antes disso a constante está na zona morta. Já a função declarada com `function` pode ser chamada antes. Na prática, a recomendação é simples e dispensa decorar sutilezas: declare variáveis e funções antes de usá-las, na ordem em que o programa as necessita. O hoisting é algo para entender ao ler código alheio e mensagens de erro, não um recurso para explorar de propósito."
],
"code": """console.log(saudar("Ana"));

function saudar(nome) {
  return `Olá, ${nome}!`;
}

console.log("Valor de antigo antes da declaração:", antigo);
var antigo = "agora sim";
console.log("Valor de antigo depois:", antigo);

// console.log(moderno); // ReferenceError: zona morta temporal
let moderno = "declarado com let";
console.log("Valor de moderno:", moderno);

// console.log(dobro(5)); // ReferenceError: dobro ainda não existe
const dobro = n => n * 2;
console.log("Dobro de 5:", dobro(5));
// Saída esperada:
// Olá, Ana!
// Valor de antigo antes da declaração: undefined
// Valor de antigo depois: agora sim
// Valor de moderno: declarado com let
// Dobro de 5: 10""",
"code_explanation": [
"`console.log(saudar(\"Ana\"));` antes da declaração — funciona porque funções declaradas com `function` sobem completas no hoisting.",
"`console.log(antigo)` antes do `var` — mostra `undefined`, pois a declaração subiu, mas a atribuição ainda não executou.",
"A linha comentada com `moderno` — se fosse ativada, daria ReferenceError: `let` na zona morta temporal até a declaração executar.",
"`const dobro = n => n * 2;` — arrow function em constante só pode ser chamada depois desta linha.",
"As linhas comentadas mostram exatamente os erros que a zona morta produz, sem interromper o exemplo."
],
"example2_title": "Organizando o programa com a rotina principal no topo",
"example2_context": "Um relatório de vendas quer mostrar primeiro o roteiro principal — coletar, calcular, exibir — e deixar os detalhes das funções abaixo, para quem lê entender o fluxo antes dos pormenores.",
"code2": """console.log("Iniciando relatório...");
let total = calcularTotal(120, 80, 45);
exibirResumo(total);
console.log("Relatório concluído.");

function calcularTotal(a, b, c) {
  return a + b + c;
}

function exibirResumo(total) {
  console.log(`Total de vendas: R$ ${total.toFixed(2)}`);
}
// Saída esperada:
// Iniciando relatório...
// Total de vendas: R$ 245.00
// Relatório concluído.""",
"example2_explanation": "O programa principal aparece primeiro e chama funções declaradas abaixo, o que só funciona pelo hoisting completo das declarações com `function`. Esse estilo é comum em scripts: o roteiro no topo, os detalhes depois. Se as funções fossem arrow functions em constantes, o mesmo código quebraria com ReferenceError, porque as constantes estariam na zona morta quando chamadas.",
"hands_on": [
"No console, chame uma função declarada com `function` antes da linha da declaração e confirme que funciona.",
"Exiba uma variável `var` antes da declaração e observe o `undefined`; depois exiba após a atribuição.",
"Tente exibir uma variável `let` antes da declaração e leia a mensagem da zona morta temporal.",
"Tente chamar uma arrow function em `const` antes da linha que a cria e compare o erro.",
"Reorganize um programa seu colocando as chamadas no topo e as declarações de função abaixo.",
"Teste o hoisting dentro de uma função: declare uma variável local no fim e tente usá-la no início."
],
"exercise": "Escreva um programa que, nesta ordem: exiba o resultado de `calcularArea(5, 4)`; declare a função `calcularArea` com `function`, retornando o produto dos lados; declare `const perimetro` como arrow function que retorna `2 * (largura + altura)`; e exiba `perimetro(5, 4)`. Em comentários, explique por que a primeira chamada funciona antes da declaração e a segunda só depois.",
"solution_code": """console.log("Área:", calcularArea(5, 4));
// Funciona porque declarações com function sofrem hoisting
// completo: nome e corpo são registrados antes da execução.

function calcularArea(largura, altura) {
  return largura * altura;
}

const perimetro = (largura, altura) => 2 * (largura + altura);
// A arrow function está em uma const, sujeita à zona morta
// temporal: só pode ser chamada depois desta linha.

console.log("Perímetro:", perimetro(5, 4));
// Saída esperada:
// Área: 20
// Perímetro: 18""",
"solution_explanation": "A chamada a `calcularArea` antes da declaração funciona pelo hoisting completo das funções declaradas. Já `perimetro`, sendo uma constante, só existe após a linha que a cria — chamá-la antes geraria ReferenceError da zona morta. Os comentários registram a diferença, que é o coração desta aula.",
"challenge": "Investigue o comportamento dentro de um bloco: escreva um `if (true)` que tente exibir uma variável `let` declarada mais abaixo dentro do próprio bloco, e depois o mesmo com `var`. Compare os resultados e explique, em comentário, o papel da zona morta temporal em cada caso.",
"common_error": "O erro típico é chamar uma arrow function ou usar uma constante antes da linha da declaração, recebendo “ReferenceError: Cannot access before initialization” e achando que o nome está errado. O diagnóstico é procurar onde o nome é declarado e conferir se o uso vem depois. Outro deslize é confiar no `undefined` do `var` içado e deixar um valor ausente contaminar cálculos; com `let` e `const`, o erro aparece cedo e no lugar certo.",
"quiz": [
{"question": "O que exatamente o hoisting iça?", "answer": "As declarações, não as atribuições de valor.", "explanation": "Por isso var aparece como undefined antes da linha da atribuição."},
{"question": "Por que uma função declarada com `function` pode ser chamada antes da declaração?", "answer": "Porque nome e corpo são registrados na leitura prévia, no hoisting completo.", "explanation": "Arrow functions em const não têm esse comportamento."},
{"question": "O que é a zona morta temporal?", "answer": "O período entre o início do escopo e a linha da declaração de let/const, em que usar o nome gera ReferenceError.", "explanation": "É uma proteção contra usos prematuros silenciosos."}
],
"summary": "O hoisting registra declarações antes da execução: funções com `function` sobem completas, `var` sobe como `undefined` e `let`/`const` ficam na zona morta temporal até a declaração executar. Declare antes de usar e trate o hoisting como ferramenta de leitura, não de escrita.",
"next_bridge": "Você já guarda valores individuais e funções reutilizáveis; falta guardar coleções. Na próxima aula, os arrays apresentam as listas de valores e como acessar cada item pela posição."
},
{
"number": 25,
"title": "Arrays: listas de valores",
"objective": "Ao final desta aula, você saberá criar arrays, acessar e alterar itens pela posição, consultar o tamanho da lista e percorrê-la com um laço, preparando o terreno para os métodos de array.",
"explanation": [
"Um array é uma lista ordenada de valores guardada em uma única variável: `let frutas = [\"maçã\", \"banana\", \"uva\"];`. Os colchetes delimitam a lista e as vírgulas separam os itens. Cada item tem uma posição, chamada de índice, contada a partir do zero: `frutas[0]` é \"maçã\", `frutas[1]` é \"banana\" e `frutas[2]` é \"uva\". É a mesma contagem das strings, e pelo mesmo motivo: o índice indica quantos itens há antes daquele.",
"Os itens de um array podem ser de tipos diferentes — `[\"Ana\", 30, true]` é válido —, mas, na prática, listas costumam guardar itens do mesmo tipo: só preços, só nomes, só notas. Isso torna o processamento previsível, porque cada volta do laço lida com o mesmo tipo de dado. Arrays também podem guardar outros arrays, formando listas de listas, como uma tabela de linhas e colunas, estrutura que aparecerá em dados mais complexos.",
"A propriedade `length` informa quantos itens a lista tem, e o último índice é sempre `length - 1`. Acessar um índice inexistente, como `frutas[10]` em uma lista de três itens, devolve `undefined` em vez de erro — um silêncio que exige cuidado, porque o programa continua com um valor ausente. Alterar um item é direto: `frutas[1] = \"pera\";` troca o valor daquela posição. E declarar o array com `const` impede trocar a lista inteira, mas permite alterar os itens, como antecipado na aula 4.",
"Percorrer a lista com `for` usando o índice é o padrão fundamental: `for (let i = 0; i < frutas.length; i++) { console.log(frutas[i]); }`. Usar `length` na condição faz o laço se adaptar ao tamanho real da lista, sem números mágicos. Com o índice em mãos, você sabe também a posição de cada item, o que importa ao numerar uma lista para exibição ou ao relacionar duas listas paralelas. Nas próximas aulas, métodos como `push`, `map` e `filter` vão operar sobre essa base."
],
"code": """let frutas = ["maçã", "banana", "uva", "pera"];

console.log("Lista completa:", frutas);
console.log("Quantidade de frutas:", frutas.length);
console.log("Primeira fruta:", frutas[0]);
console.log("Última fruta:", frutas[frutas.length - 1]);
console.log("Posição inexistente:", frutas[10]);

frutas[1] = "laranja";
console.log("Após a troca:", frutas);

for (let i = 0; i < frutas.length; i++) {
  console.log(`${i + 1}. ${frutas[i]}`);
}

let precos = [18.9, 3.5, 42.0, 7.25];
let soma = 0;
for (let i = 0; i < precos.length; i++) {
  soma += precos[i];
}
console.log("Soma dos preços: R$", soma.toFixed(2));
// Saída esperada:
// Lista completa: [ 'maçã', 'banana', 'uva', 'pera' ]
// Quantidade de frutas: 4
// Primeira fruta: maçã
// Última fruta: pera
// Posição inexistente: undefined
// Após a troca: [ 'maçã', 'laranja', 'uva', 'pera' ]
// 1. maçã / 2. laranja / 3. uva / 4. pera (uma por linha)
// Soma dos preços: R$ 71.65""",
"code_explanation": [
"`let frutas = [\"maçã\", \"banana\", \"uva\", \"pera\"];` — colchetes criam o array; os itens são separados por vírgula.",
"`frutas.length` — quantidade de itens da lista, aqui 4; é a base para laços que se adaptam ao tamanho.",
"`frutas[0]` e `frutas[frutas.length - 1]` — primeiro e último itens, lembrando que os índices começam em zero.",
"`frutas[10]` devolve `undefined` — índice fora da lista não gera erro, apenas um valor ausente.",
"`frutas[1] = \"laranja\";` — altera o item da posição 1 sem tocar nos demais.",
"O laço com `i < frutas.length` percorre todas as posições, e `i + 1` numera a exibição a partir de 1."
],
"example2_title": "Analisando as notas da turma",
"example2_context": "Uma professora tem as notas de seis alunos e quer a média da turma, a maior nota e quantos ficaram acima da média, tudo a partir da lista de notas.",
"code2": """let notas = [7.5, 9.0, 6.0, 8.5, 5.5, 10.0];

let somaNotas = 0;
let maiorNota = notas[0];

for (let i = 0; i < notas.length; i++) {
  somaNotas += notas[i];
  if (notas[i] > maiorNota) {
    maiorNota = notas[i];
  }
}

let media = somaNotas / notas.length;
console.log("Média da turma:", media.toFixed(2));
console.log("Maior nota:", maiorNota);

let acimaDaMedia = 0;
for (let i = 0; i < notas.length; i++) {
  if (notas[i] > media) {
    acimaDaMedia++;
  }
}
console.log("Alunos acima da média:", acimaDaMedia);
// Saída esperada:
// Média da turma: 7.75
// Maior nota: 10
// Alunos acima da média: 3""",
"example2_explanation": "Um único laço acumula a soma e acompanha a maior nota, que começa como o primeiro item da lista — começar em zero funcionaria aqui, mas falharia com valores negativos. A média sai da soma dividida por `length`, sem número mágico. O segundo laço conta quantos superam a média, mostrando que percorrer a mesma lista várias vezes, cada vez com um objetivo, é um padrão normal e legível.",
"hands_on": [
"No console, crie um array com os dias da semana e exiba o primeiro, o último e o tamanho.",
"Acesse um índice além do fim da lista e observe o `undefined` retornado.",
"Altere um item pelo índice e exiba a lista inteira para confirmar a troca.",
"Percorra a lista com `for` exibindo posição e valor, numerando a partir de 1.",
"Crie um array de números e some todos com um acumulador dentro do laço.",
"Declare um array com `const`, altere um item e tente reatribuir a lista inteira para ver a diferença."
],
"exercise": "Declare `let temperaturas = [28, 31, 26, 33, 29];`. Usando um laço `for`, calcule a soma e a média das temperaturas e encontre a maior delas. Exiba os três resultados com rótulos. Os valores esperados são soma 147, média 29.4 e maior 33.",
"solution_code": """let temperaturas = [28, 31, 26, 33, 29];
let soma = 0;
let maior = temperaturas[0];

for (let i = 0; i < temperaturas.length; i++) {
  soma += temperaturas[i];
  if (temperaturas[i] > maior) {
    maior = temperaturas[i];
  }
}

let media = soma / temperaturas.length;
console.log("Soma:", soma);
console.log("Média:", media);
console.log("Maior temperatura:", maior);
// Saída esperada:
// Soma: 147
// Média: 29.4
// Maior temperatura: 33""",
"solution_explanation": "O laço percorre os índices de 0 até `length - 1`, acumulando a soma e atualizando a maior temperatura quando encontra um valor superior. Inicializar `maior` com o primeiro item, e não com zero, é o hábito correto para qualquer faixa de valores. A média usa `length` em vez do número 5 escrito à mão, então continuaria certa se a lista mudasse de tamanho.",
"challenge": "Declare duas listas paralelas, `produtos` e `precos`, com quatro itens cada. Percorra com um único laço exibindo cada produto com seu preço e, ao final, o total. Depois encontre e exiba o produto mais caro, usando o índice da maior posição encontrada.",
"common_error": "O erro mais comum é o índice fora do intervalo: usar `i <= lista.length` no laço faz a última volta acessar `lista[length]`, que é `undefined`, contaminando somas com `NaN`. A condição correta é `i < lista.length`. Outro deslize é confundir posição com índice ao exibir, esquecendo que o primeiro item é o de índice 0. E há quem tente reatribuir um array declarado com `const`, recebendo TypeError — alterar itens pode, trocar a lista, não.",
"quiz": [
{"question": "Se `let cores = [\"azul\", \"verde\", \"rosa\"];`, quanto valem `cores.length` e `cores[1]`?", "answer": "3 e \"verde\", pois os índices começam em zero.", "explanation": "O último índice é length - 1, ou seja, cores[2] é \"rosa\"."},
{"question": "O que `cores[5]` devolve em uma lista de três itens?", "answer": "undefined, sem gerar erro.", "explanation": "Esse silêncio exige cuidado para não contaminar cálculos."},
{"question": "Por que usar `i < lista.length` na condição do laço?", "answer": "Para percorrer exatamente os índices válidos, de 0 até length - 1, adaptando-se ao tamanho da lista.", "explanation": "Com <=, a última volta acessaria um índice inexistente."}
],
"summary": "Arrays guardam listas ordenadas de valores acessados por índice a partir de zero, com `length` indicando o tamanho. Itens podem ser lidos e alterados pela posição, e o laço `for` com `length` percorre a lista inteira de forma adaptável. Índices inexistentes devolvem `undefined`, então confira os limites.",
"next_bridge": "Sua lista está criada, mas ainda é fixa: como adicionar e remover itens conforme o programa roda? Na próxima aula, `push` e `pop` movimentam o final do array."
}
]
