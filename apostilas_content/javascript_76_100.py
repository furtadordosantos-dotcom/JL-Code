# JL Code — JavaScript, aulas 76 a 100
LESSONS = [
{
"number": 76,
"title": "Métodos estáticos e campos privados",
"objective": "Ao final, você saberá diferenciar métodos de instância de métodos estáticos e proteger dados internos de uma classe com campos privados usando #. Também saberá quando essa proteção ajuda e quando ela apenas complica o código.",
"explanation": [
"Uma classe pode guardar comportamentos de dois tipos. Métodos de instância pertencem a cada objeto criado: uma conta bancária específica deposita, saca e consulta o próprio saldo. Métodos estáticos pertencem à classe como um todo e são chamados pelo nome dela, sem criar objeto antes. Eles servem para utilidades ligadas ao conceito, como validar um número de conta, converter um valor ou criar uma instância a partir de dados externos. A palavra static antes do método marca essa diferença.",
"Campos privados começam com #, por exemplo #saldo. Eles só podem ser lidos e alterados dentro da própria classe. De fora, conta.#saldo gera erro de sintaxe, e isso é proposital: ninguém deve mudar o saldo diretamente, pulando regras como impedir saque maior que o disponível. O acesso controlado acontece por métodos públicos, como depositar, sacar e um getter de leitura. Assim a classe protege suas invariantes, isto é, as regras que precisam continuar verdadeiras sempre.",
"Também existem métodos privados, como #validarValor(valor), úteis para etapas internas que não fazem parte da interface pública. Quem usa a classe não precisa conhecer cada detalhe; precisa apenas de operações claras e previsíveis. Essa separação reduz acoplamento: se amanhã a validação mudar, o código externo continua chamando depositar do mesmo jeito. Privacidade aqui não é segurança contra ataques, pois o código roda no navegador do usuário, mas sim organização e prevenção de usos incorretos.",
"Nem tudo deve ser privado ou estático. Se um dado precisa ser exibido em muitos lugares, ofereça um getter ou um método de leitura. Se uma função não usa dados da instância nem da classe, talvez ela seja apenas uma função comum do módulo. Use static para operações do conceito geral, # para estado que exige proteção e métodos públicos para as ações permitidas. Essa escolha consciente deixa classes menores, mais testáveis e mais fáceis de evoluir sem quebrar quem já as utiliza."],
"code": """class Conta {
  #saldo;
  constructor(titular, saldoInicial = 0) {
    this.titular = titular;
    this.#saldo = saldoInicial;
  }
  get saldo() { return this.#saldo; }
  depositar(valor) {
    if (!Conta.valorValido(valor)) throw new Error('Valor inválido');
    this.#saldo += valor;
    return this.#saldo;
  }
  sacar(valor) {
    if (!Conta.valorValido(valor) || valor > this.#saldo) {
      throw new Error('Saque não permitido');
    }
    this.#saldo -= valor;
    return this.#saldo;
  }
  static valorValido(valor) {
    return typeof valor === 'number' && Number.isFinite(valor) && valor > 0;
  }
}
const conta = new Conta('Ana', 100);
console.log(conta.depositar(50)); // 150
console.log(conta.sacar(30)); // 120
console.log(Conta.valorValido(-5)); // false""",
"code_explanation": [
"`#saldo;` — declara o campo privado antes do uso no construtor.",
"`this.#saldo = saldoInicial;` — guarda o valor inicial apenas dentro da classe.",
"`get saldo()` — permite ler o saldo sem permitir atribuição direta de fora.",
"`Conta.valorValido(valor)` — chama o método estático pelo nome da classe.",
"`static valorValido(valor)` — concentra a regra de validação reutilizada por depósito e saque."],
"example2_title": "Aplicando num contador de senhas de uma clínica",
"example2_context": "Uma clínica emite senhas de atendimento e precisa impedir que o número atual seja alterado manualmente. Um método estático formata a senha com zeros à esquerda, enquanto o contador interno fica privado.",
"code2": """class SenhaAtendimento {
  #atual = 0;
  proxima() {
    this.#atual += 1;
    return SenhaAtendimento.formatar(this.#atual);
  }
  static formatar(numero) {
    return 'A-' + String(numero).padStart(3, '0');
  }
}
const senhas = new SenhaAtendimento();
console.log(senhas.proxima()); // A-001
console.log(senhas.proxima()); // A-002
console.log(SenhaAtendimento.formatar(42)); // A-042""",
"example2_explanation": "Aqui o estado que importa, #atual, nunca é exposto para escrita. Quem chama proxima recebe apenas a senha formatada, e a formatação pode ser testada isoladamente pelo método estático, sem criar uma fila inteira. Se a clínica trocar o prefixo para B-, a mudança fica num único lugar.",
"hands_on": [
"Crie o arquivo conta.js e copie a classe Conta do primeiro exemplo.",
"Execute com node conta.js ou no console e confirme os valores 150, 120 e false.",
"Tente ler conta.#saldo fora da classe, observe o erro e depois remova essa linha.",
"Adicione um método transferirPara(outraConta, valor) usando sacar e depositar.",
"Teste uma transferência maior que o saldo e confirme que nenhum saldo muda indevidamente.",
"Crie um método estático criarSemSaldo(titular) que retorne new Conta(titular, 0)."],
"exercise": "Crie a classe Cofrinho com campo privado #total, métodos guardar(valor) e quebrar() — que retorna o total e zera o cofrinho —, getter total e método estático valorValido. Valores inválidos devem lançar erro.",
"solution_code": """class Cofrinho {
  #total = 0;
  get total() { return this.#total; }
  guardar(valor) {
    if (!Cofrinho.valorValido(valor)) throw new Error('Valor inválido');
    this.#total += valor;
  }
  quebrar() {
    const valor = this.#total;
    this.#total = 0;
    return valor;
  }
  static valorValido(valor) {
    return typeof valor === 'number' && valor > 0;
  }
}
const cofrinho = new Cofrinho();
cofrinho.guardar(20);
cofrinho.guardar(15);
console.log(cofrinho.quebrar()); // 35
console.log(cofrinho.total); // 0""",
"solution_explanation": "A solução protege #total e só permite entrada por guardar, depois da validação estática. O método quebrar guarda o valor numa variável antes de zerar, porque retornar depois de zerar devolveria zero. O critério de acerto é: guardar 20 e 15, quebrar retornando 35 e total final igual a zero, sem acesso direto ao campo privado.",
"challenge": "Adicione um campo privado #historico com os valores guardados e um método extrato() que retorne uma cópia do array, para que quem recebe não consiga alterar o histórico interno.",
"common_error": "Erro comum: chamar método estático pela instância, como conta.valorValido(10), ou tentar acessar #saldo de fora da classe. O diagnóstico é ler a mensagem: métodos estáticos vivem na classe, então use Conta.valorValido(10); campos com # só existem dentro do corpo da classe, então exponha leitura por getter e escrita por métodos que validem a operação.",
"quiz": [
{"question": "Como se chama um método estático chamado validar dentro da classe Usuario?", "answer": "Usuario.validar().", "explanation": "Métodos estáticos pertencem à classe, não a uma instância específica."},
{"question": "O que acontece ao tentar ler objeto.#segredo fora da classe?", "answer": "Ocorre erro de sintaxe.", "explanation": "Campos privados só são acessíveis dentro da classe que os declara."},
{"question": "Para que serve proteger #saldo em vez de usar uma propriedade comum?", "answer": "Para obrigar mudanças a passarem por métodos que validam as regras.", "explanation": "Assim ninguém altera o saldo pulando validações de depósito e saque."}],
"summary": "Métodos estáticos servem à classe como um todo e são chamados pelo nome dela. Campos e métodos com # ficam restritos ao interior da classe, protegendo regras internas. A interface pública deve oferecer apenas operações claras, como depositar e sacar, com leitura controlada por getters quando necessário.",
"next_bridge": "Classes protegem estado dentro de objetos; na próxima aula, closures farão algo parecido com funções, lembrando variáveis mesmo depois que a função externa terminou."
},
{
"number": 77,
"title": "Closures: funções que lembram",
"objective": "Ao final, você entenderá como uma função interna continua acessando variáveis da função externa mesmo após o retorno. Você criará contadores independentes, fábricas de funções e esconderá estado sem usar classes.",
"explanation": [
"Closure é a combinação de uma função com o ambiente onde ela foi criada. Quando uma função interna usa uma variável da função externa, o JavaScript mantém essa variável viva enquanto a função interna existir. Não é uma cópia congelada do valor inicial: é uma referência ao mesmo espaço de memória, por isso incrementos persistem entre chamadas. Essa é a base de contadores, caches simples, limitadores e muitos padrões de bibliotecas.",
"Pense numa mochila que a função carrega. Ao criar um contador, a variável total nasce dentro de criarContador e a função retornada leva essa mochila consigo. Cada chamada a criarContador cria uma mochila nova, então dois contadores não se misturam. De fora, ninguém acessa total diretamente; só é possível interagir pelos métodos retornados. É privacidade por escopo, parecida em espírito com campos privados, mas construída apenas com funções.",
"Closures também aparecem sem percebermos: callbacks de eventos lembram variáveis do escopo onde foram registrados, e funções passadas para map ou setTimeout capturam valores do momento da criação. O cuidado clássico envolve laços com var, em que todas as callbacks compartilham a mesma variável e enxergam o valor final. Com let, cada iteração cria um vínculo próprio, e cada callback lembra o seu número. Entender isso evita bugs estranhos em botões criados em laço.",
"Use closure quando uma função precisa de estado próprio e pequeno, ou quando quer configurar comportamento uma vez e reutilizar depois, como criar um formatador de moeda para um idioma específico. Evite esconder estado demais sem necessidade, porque depurar valores invisíveis pode ser difícil. Nomeie bem a fábrica, exponha operações claras e, quando precisar inspecionar, ofereça um método de leitura. Assim a closure vira uma ferramenta de encapsulamento leve e previsível."],
"code": """function criarContador(inicial = 0) {
  let total = inicial;
  return {
    incrementar() { total += 1; return total; },
    decrementar() { total -= 1; return total; },
    valor() { return total; }
  };
}
const cliques = criarContador();
const erros = criarContador(10);
console.log(cliques.incrementar()); // 1
console.log(cliques.incrementar()); // 2
console.log(erros.decrementar()); // 9
console.log(cliques.valor()); // 2""",
"code_explanation": [
"`let total = inicial;` — cria o estado que ficará guardado na closure.",
"`return { ... }` — devolve apenas as operações públicas do contador.",
"`incrementar() { total += 1; ... }` — altera a variável capturada, não uma cópia.",
"`const erros = criarContador(10);` — cria outra closure, com total independente.",
"`cliques.valor()` — lê o estado sem expor a variável para escrita direta."],
"example2_title": "Aplicando num limitador de tentativas de login",
"example2_context": "Uma tela de login permite três tentativas antes de bloquear o botão por alguns segundos. Uma closure guarda quantas tentativas restam sem expor esse número para alteração externa.",
"code2": """function criarLimitador(maximo) {
  let restantes = maximo;
  return function tentar() {
    if (restantes <= 0) return 'Bloqueado. Aguarde e tente de novo.';
    restantes -= 1;
    return 'Tentativa registrada. Restam ' + restantes + '.';
  };
}
const tentarLogin = criarLimitador(3);
console.log(tentarLogin());
console.log(tentarLogin());
console.log(tentarLogin());
console.log(tentarLogin());""",
"example2_explanation": "A função tentar lembra de restantes entre chamadas, mesmo que criarLimitador já tenha terminado. Como restantes não é retornado, outro trecho não consegue simplesmente zerar o limite. Num sistema real, a regra definitiva também precisa existir no servidor, mas a closure organiza bem o estado da interface.",
"hands_on": [
"Crie contador.js com a função criarContador e execute para conferir 1, 2, 9 e 2.",
"Crie um terceiro contador começando em 100 e incremente apenas ele duas vezes.",
"Tente acessar cliques.total e confirme que o resultado é undefined.",
"Adicione um método zerar() que volte total ao valor inicial capturado.",
"Num laço com let de 0 a 2, guarde funções que imprimem o índice e chame todas depois.",
"Repita o laço trocando let por var, compare os resultados e anote a diferença."],
"exercise": "Crie criarSaudacao(saudacao) que retorne uma função recebendo um nome e devolvendo a saudação completa. Crie versões em português e em espanhol e mostre que elas não se misturam.",
"solution_code": """function criarSaudacao(saudacao) {
  return function (nome) {
    return saudacao + ', ' + nome + '!';
  };
}
const ola = criarSaudacao('Olá');
const hola = criarSaudacao('Hola');
console.log(ola('Maria')); // Olá, Maria!
console.log(hola('Maria')); // Hola, Maria!""",
"solution_explanation": "Cada chamada a criarSaudacao captura um parâmetro saudacao diferente, e a função retornada o reutiliza a cada uso. O acerto é demonstrado pelas duas saídas distintas para o mesmo nome. Esse padrão de fábrica configurada aparece em formatadores, validadores e criadores de eventos personalizados.",
"challenge": "Crie criarCache() com métodos guardar(chave, valor), buscar(chave) e tamanho(), usando um objeto interno capturado pela closure e sem expor esse objeto.",
"common_error": "Erro comum: achar que a closure copia o valor inicial e estranhar quando ele muda entre chamadas, ou usar var num laço e ver todas as callbacks imprimirem o último número. Diagnostique perguntando qual variável foi capturada e quantas vezes ela foi criada; prefira let em laços e, se precisar de cópia, guarde explicitamente const copia = valor dentro do bloco.",
"quiz": [
{"question": "Por que dois contadores criados pela mesma fábrica não compartilham total?", "answer": "Cada chamada cria um novo escopo e uma nova variável total.", "explanation": "A closure captura o ambiente daquela execução específica da fábrica."},
{"question": "A closure guarda uma cópia congelada ou uma referência viva da variável?", "answer": "Uma referência viva ao vínculo da variável.", "explanation": "Por isso incrementos persistem e são vistos nas chamadas seguintes."},
{"question": "Como expor leitura de um estado escondido sem permitir escrita direta?", "answer": "Retornando um método de leitura, como valor().", "explanation": "A variável continua privada no escopo e só as operações retornadas a acessam."}],
"summary": "Closure é uma função junto do ambiente que ela capturou. Ela permite estado privado, contadores independentes e fábricas configuradas sem classes. O ponto central é lembrar que a variável capturada continua viva e compartilhada entre as funções internas que a usam.",
"next_bridge": "Na próxima aula, veremos callbacks e funções de ordem superior, que são o outro lado dessa moeda: funções recebendo e devolvendo outras funções."
},
{
"number": 78,
"title": "Callbacks e funções de ordem superior",
"objective": "Ao final, você saberá passar funções como argumento, criar funções que retornam outras funções e compor comportamentos reutilizáveis. Também entenderá por que map, filter e addEventListener são exemplos desse padrão.",
"explanation": [
"Em JavaScript, funções são valores: podem ser guardadas em variáveis, colocadas em arrays, passadas como argumento e retornadas por outras funções. Uma função que recebe ou devolve outra função é chamada de função de ordem superior. A função passada como argumento é o callback, ou seja, o trecho que será chamado de volta no momento certo. Esse desenho separa o mecanismo geral, como percorrer uma lista, da decisão específica, como o que fazer com cada item.",
"Você já usa isso o tempo todo. Em precos.map(preco => preco * 1.1), map cuida do laço e do novo array, enquanto o callback decide a transformação. Em botao.addEventListener('click', salvar), o navegador decide quando chamar salvar. Escrever suas próprias funções de ordem superior permite reutilizar fluxos como validar, registrar tempo de execução, repetir uma tentativa ou aplicar uma regra a cada elemento sem copiar o mesmo esqueleto várias vezes.",
"Um uso poderoso é envolver uma função para acrescentar comportamento antes ou depois, sem alterar a original. Um decorador de registro pode medir quanto tempo uma busca levou; um decorador de segurança pode conferir permissão antes de executar. Como a função retornada mantém a mesma forma de chamada, o restante do código nem percebe a troca. Combinado com closures, esse padrão guarda contadores de chamadas, caches e limites de uso de forma encapsulada.",
"Os cuidados são legibilidade e contrato. Nomeie callbacks pelo papel, como aoClicar ou transformar, documente quais argumentos eles recebem e evite aninhar callbacks profundos quando uma sequência de passos nomeados seria mais clara. Também preserve o retorno: se a função original devolve um valor, o invólucro deve devolvê-lo. Funções de ordem superior bem desenhadas deixam o código menor porque cada peça faz uma coisa e as peças se combinam."],
"code": """function aplicarEmCada(lista, operacao) {
  const resultado = [];
  for (const item of lista) {
    resultado.push(operacao(item));
  }
  return resultado;
}
const precos = [10, 25, 40];
const comDesconto = aplicarEmCada(precos, preco => preco * 0.9);
const rotulos = aplicarEmCada(precos, preco => 'R$ ' + preco.toFixed(2));
console.log(comDesconto); // [9, 22.5, 36]
console.log(rotulos); // ['R$ 10.00', 'R$ 25.00', 'R$ 40.00']""",
"code_explanation": [
"`function aplicarEmCada(lista, operacao)` — recebe a lista e o callback de transformação.",
"`resultado.push(operacao(item));` — chama o callback para cada item e guarda o retorno.",
"`preco => preco * 0.9` — callback que decide a regra de desconto.",
"`preco => 'R$ ' + preco.toFixed(2)` — mesmo mecanismo, outra decisão: formatar.",
"`console.log(rotulos)` — mostra que a função geral foi reutilizada sem duplicar o laço."],
"example2_title": "Aplicando num registro de tempo de uma busca",
"example2_context": "Uma equipe quer medir quanto tempo buscas demoram sem espalhar console.time por todo o código. Uma função de ordem superior envolve qualquer busca e registra a duração.",
"code2": """function comRegistro(nome, funcao) {
  return function (...argumentos) {
    const inicio = Date.now();
    const resultado = funcao(...argumentos);
    const duracao = Date.now() - inicio;
    console.log(nome + ' levou ' + duracao + ' ms');
    return resultado;
  };
}
function buscarProduto(id) {
  return { id: id, nome: 'Teclado' };
}
const buscarComRegistro = comRegistro('buscarProduto', buscarProduto);
console.log(buscarComRegistro(7));""",
"example2_explanation": "A função retornada aceita os mesmos argumentos, chama a original, mede o tempo e devolve o resultado intacto. Quem chama continua recebendo o produto normalmente. Esse invólucro pode envolver outras funções sem que cada uma precise conhecer a lógica de medição.",
"hands_on": [
"Crie ordem-superior.js com aplicarEmCada e confira os dois arrays no console.",
"Use a mesma função para transformar nomes em maiúsculas com toUpperCase.",
"Compare seu resultado com o de precos.map e confirme que são equivalentes.",
"Crie filtrar(lista, criterio) retornando só os itens em que o callback devolve true.",
"Envolva uma função soma(a, b) com comRegistro e confira retorno e mensagem.",
"Adicione ao invólucro um contador de chamadas guardado por closure."],
"exercise": "Escreva repetir(vezes, acao), que chama acao passando o índice atual, começando em zero. Use-a para imprimir três linhas numeradas e depois para somar os índices numa variável externa.",
"solution_code": """function repetir(vezes, acao) {
  for (let i = 0; i < vezes; i++) {
    acao(i);
  }
}
repetir(3, i => console.log('Linha ' + (i + 1)));
let soma = 0;
repetir(4, i => { soma += i; });
console.log(soma); // 6""",
"solution_explanation": "A função repetir conhece apenas quantas vezes repetir e entregar o índice; o callback decide o que fazer. Na primeira chamada ele imprime, na segunda acumula. O critério de acerto é imprimir as três linhas e obter soma igual a 6, que é 0 + 1 + 2 + 3.",
"challenge": "Crie compor(f, g) retornando uma função que aplica g e depois f. Use-a para remover espaços e converter um nome para maiúsculas numa única chamada.",
"common_error": "Erro comum: passar o resultado da chamada em vez da função, como addEventListener('click', salvar()) ou aplicarEmCada(lista, operacao()). Os parênteses executam na hora e entregam o retorno, geralmente undefined. Diagnostique verificando se você quer entregar a função para ser chamada depois — sem parênteses — ou executá-la agora; quando precisar de argumentos, envolva numa arrow function.",
"quiz": [
{"question": "O que torna uma função de ordem superior?", "answer": "Receber outra função como argumento ou retornar uma função.", "explanation": "Ela trata funções como valores que podem ser combinados."},
{"question": "Em lista.map(item => item * 2), qual é o callback?", "answer": "A arrow function item => item * 2.", "explanation": "Map a chama para cada elemento da lista."},
{"question": "Por que salvar() é diferente de salvar ao passar um callback?", "answer": "Salvar() executa imediatamente; salvar entrega a função.", "explanation": "Callbacks devem ser entregues para chamada posterior, salvo quando envolvidos."}],
"summary": "Callbacks entregam decisões específicas a mecanismos gerais. Funções de ordem superior recebem ou retornam funções, permitindo reutilizar laços, eventos e invólucros como registro de tempo. O cuidado principal é entregar a função, não o resultado de chamá-la antes da hora.",
"next_bridge": "A seguir, recursão mostrará outro jeito de repetir trabalho: uma função que chama a si mesma com um problema cada vez menor."
},
{
"number": 79,
"title": "Recursão",
"objective": "Ao final, você escreverá funções recursivas com caso base e passo recursivo, percorrerá estruturas aninhadas como menus e pastas e reconhecerá quando um laço comum é mais simples e seguro.",
"explanation": [
"Recursão é quando uma função chama a si mesma para resolver uma versão menor do mesmo problema. Toda recursão saudável tem duas partes: o caso base, que responde diretamente sem chamar de novo, e o passo recursivo, que reduz o problema e combina o resultado. Sem caso base alcançável, as chamadas se acumulam até estourar a pilha de chamadas, gerando o erro Maximum call stack size exceeded. Antes de escrever o código, pergunte: qual é o menor caso e como cada chamada se aproxima dele?",
"O exemplo clássico é o fatorial: 5! é 5 vezes 4!, que é 5 vezes 4 vezes 3!, até chegar a 1! igual a 1. Mas o uso real mais frequente no front-end é percorrer estruturas em árvore: menus com submenus, comentários com respostas, categorias com subcategorias e pastas com arquivos. Um laço simples percorre um nível; a recursão desce quantos níveis existirem, tratando cada nó do mesmo jeito, sem saber de antemão a profundidade.",
"Cada chamada recursiva tem suas próprias variáveis, guardadas na pilha. Isso ajuda a entender a ordem de execução: a função desce até o caso base e depois os resultados voltam subindo, sendo combinados nível a nível. Ao depurar, desenhe a árvore de chamadas com valores pequenos, como fatorial de 3, e acompanhe o que cada chamada recebe e devolve. Esse desenho costuma revelar caso base faltando ou redução que não reduz de verdade, como chamar com o mesmo argumento.",
"Recursão não é automaticamente melhor que laço. Para somar uma lista simples, um for ou reduce é mais claro e não corre risco de pilha. Para dados aninhados de profundidade desconhecida, recursão expressa a estrutura do problema. Também vale proteger entradas: valide números negativos, limite profundidade quando os dados vêm de fora e considere transformar recursões muito profundas em laço com pilha manual. Escolha pela clareza, não pela elegância aparente."],
"code": """function fatorial(n) {
  if (!Number.isInteger(n) || n < 0) {
    throw new Error('Use um inteiro maior ou igual a zero');
  }
  if (n === 0) return 1;
  return n * fatorial(n - 1);
}
console.log(fatorial(0)); // 1
console.log(fatorial(5)); // 120
console.log(fatorial(6)); // 720""",
"code_explanation": [
"`if (n === 0) return 1;` — caso base que encerra a descida das chamadas.",
"`return n * fatorial(n - 1);` — passo recursivo com problema menor, n menos um.",
"`Number.isInteger(n)` — protege contra entradas que nunca chegariam ao caso base.",
"`fatorial(5)` — expande para 5 * 4 * 3 * 2 * 1 * fatorial(0).",
"`console.log(fatorial(6))` — confirma que o resultado volta combinando cada nível."],
"example2_title": "Aplicando num menu com submenus de um site de cursos",
"example2_context": "Um menu de cursos tem categorias que contêm subcategorias em vários níveis. Precisamos listar todos os títulos com indentação proporcional à profundidade, sem saber quantos níveis existem.",
"code2": """const menu = [
  { titulo: 'Programação', filhos: [
    { titulo: 'JavaScript', filhos: [
      { titulo: 'Funções', filhos: [] }
    ]},
    { titulo: 'HTML', filhos: [] }
  ]},
  { titulo: 'Design', filhos: [] }
];
function listar(itens, nivel = 0) {
  for (const item of itens) {
    console.log('  '.repeat(nivel) + '- ' + item.titulo);
    listar(item.filhos, nivel + 1);
  }
}
listar(menu);""",
"example2_explanation": "A função listar trata um nível e chama a si mesma para os filhos, aumentando a indentação. Quando filhos é um array vazio, o laço não executa e aquela ramificação termina naturalmente — esse é o caso base implícito. O mesmo código funcionaria para cinco ou dez níveis de menu.",
"hands_on": [
"Crie recursao.js com fatorial e confira 1, 120 e 720 no console.",
"Adicione console.log(n) no início da função e observe a descida até zero.",
"Teste fatorial(-1) e confirme que o erro de validação aparece.",
"Copie o exemplo do menu e acrescente um quarto nível dentro de Funções.",
"Escreva contarItens(itens) que some 1 por item mais os filhos recursivamente.",
"Compare contarItens com o número de títulos impressos por listar."],
"exercise": "Escreva somaAninhada(valores) que some números dentro de arrays aninhados em qualquer profundidade, como [1, [2, 3], [[4]]], retornando 10. Ignore valores que não sejam números.",
"solution_code": """function somaAninhada(valores) {
  let total = 0;
  for (const valor of valores) {
    if (Array.isArray(valor)) {
      total += somaAninhada(valor);
    } else if (typeof valor === 'number') {
      total += valor;
    }
  }
  return total;
}
console.log(somaAninhada([1, [2, 3], [[4]]])); // 10
console.log(somaAninhada([5, 'a', [null, 5]])); // 10""",
"solution_explanation": "Cada elemento ou é número, e entra na soma, ou é array, e vira um subproblema resolvido pela mesma função. Arrays vazios retornam zero naturalmente. O critério de acerto é obter 10 nos dois testes, incluindo ignorar textos e null sem quebrar.",
"challenge": "Escreva buscarNoMenu(itens, titulo) que retorne o caminho até o item, como ['Programação', 'JavaScript', 'Funções'], ou null se não encontrar.",
"common_error": "Erro comum: esquecer o caso base ou reduzir errado, como chamar fatorial(n) em vez de fatorial(n - 1), causando estouro de pilha. Diagnostique testando com o menor valor possível primeiro: se fatorial(0) não retorna direto, o caso base está errado. Depois confira se cada chamada recebe um valor estritamente mais próximo do caso base.",
"quiz": [
{"question": "Quais são as duas partes obrigatórias de uma recursão?", "answer": "Caso base e passo recursivo que reduz o problema.", "explanation": "Sem caso base alcançável, as chamadas nunca terminam."},
{"question": "Que erro aparece quando a recursão não para?", "answer": "Maximum call stack size exceeded.", "explanation": "Cada chamada ocupa um nível da pilha até o limite do motor."},
{"question": "Para que tipo de dado a recursão é especialmente natural?", "answer": "Estruturas em árvore, como menus e pastas aninhadas.", "explanation": "Cada nó tem filhos com a mesma forma do todo."}],
"summary": "Recursão resolve um problema chamando a si mesma com versões menores até o caso base. Ela brilha em estruturas aninhadas, como menus, comentários e pastas. Para sequências simples, um laço costuma ser mais claro e seguro contra estouro de pilha.",
"next_bridge": "Na próxima aula, imutabilidade mostrará como atualizar dados criando cópias em vez de alterar o original, um hábito que combina bem com funções puras e recursão."
},
{
"number": 80,
"title": "Imutabilidade na prática",
"objective": "Ao final, você atualizará arrays e objetos criando cópias com spread, map e filter, sem alterar os dados originais. Você entenderá cópia rasa, compartilhamento de referências e por que isso evita bugs difíceis de rastrear.",
"explanation": [
"Imutabilidade, na prática do dia a dia, significa não alterar um dado existente, mas criar um novo com a mudança desejada. Em vez de lista.push(item) modificando a lista que outra parte do código também enxerga, criamos [...lista, item]. O original continua intacto, o que torna o fluxo previsível: quem tinha a versão antiga não é surpreendido, e comparar antes e depois fica trivial. Frameworks de interface exploram exatamente isso para decidir o que redesenhar.",
"Para objetos, o spread copia as propriedades e sobrescreve as que mudam: {...usuario, nome: 'Novo nome'}. Para arrays, map cria uma versão transformada, filter cria uma versão sem alguns itens e o spread adiciona no início ou no fim. Atualizar um item específico combina map com spread: percorremos a lista e, no item alvo, retornamos uma cópia alterada; nos demais, retornamos o item como está. É o padrão central de listas de tarefas, carrinhos e qualquer estado de interface.",
"O cuidado essencial é que spread faz cópia rasa: propriedades que são objetos ou arrays continuam compartilhadas entre cópia e original. Alterar copia.endereco.cidade também muda original.endereco.cidade, porque endereco é o mesmo objeto. Para mudanças profundas, copie cada nível do caminho alterado, ou use structuredClone quando precisar de uma cópia profunda completa. Saber onde a cópia para é o que separa imutabilidade de verdade de uma ilusão de segurança.",
"Imutabilidade tem custo: criar cópias de listas enormes a cada tecla pode pesar, e nem todo código local precisa dela. Dentro de uma função, montar um resultado com push num array que nasceu ali é perfeitamente seguro, porque ninguém mais o compartilha. A regra prática é: dados compartilhados ou que representam estado devem ser tratados como imutáveis; variáveis locais de trabalho podem ser mutadas. Assim você ganha previsibilidade onde importa sem burocratizar o resto."],
"code": """const tarefas = [
  { id: 1, titulo: 'Estudar closures', feita: true },
  { id: 2, titulo: 'Praticar recursão', feita: false }
];
const atualizadas = tarefas.map(tarefa =>
  tarefa.id === 2 ? { ...tarefa, feita: true } : tarefa
);
const comNova = [...atualizadas, { id: 3, titulo: 'Revisar regex', feita: false }];
const pendentes = comNova.filter(tarefa => !tarefa.feita);
console.log(tarefas[1].feita); // false, original intacto
console.log(atualizadas[1].feita); // true
console.log(pendentes.map(t => t.titulo)); // ['Revisar regex']""",
"code_explanation": [
"`tarefas.map(...)` — cria um novo array sem tocar no original.",
"`{ ...tarefa, feita: true }` — copia a tarefa alvo e sobrescreve apenas feita.",
"`: tarefa` — itens não alterados são reaproveitados como estão.",
"`[...atualizadas, { ... }]` — adiciona item criando outro array, sem push.",
"`comNova.filter(...)` — deriva a lista de pendentes sem remover nada da fonte."],
"example2_title": "Aplicando no perfil de um aluno da plataforma",
"example2_context": "Ao editar o perfil, o formulário trabalha sobre uma cópia dos dados do aluno. Se ele cancelar, os dados exibidos na tela não podem ter mudado; se salvar, a nova versão substitui a antiga de uma vez.",
"code2": """const aluno = {
  nome: 'Luana',
  cidade: 'São Paulo',
  preferencias: { tema: 'escuro', emailSemanal: true }
};
const editado = {
  ...aluno,
  cidade: 'Campinas',
  preferencias: { ...aluno.preferencias, tema: 'claro' }
};
console.log(aluno.cidade); // São Paulo
console.log(aluno.preferencias.tema); // escuro
console.log(editado.cidade, editado.preferencias.tema); // Campinas claro""",
"example2_explanation": "Note a cópia em dois níveis: o objeto aluno e também preferencias, porque o tema mudou dentro dele. Se copiássemos só o nível externo e alterássemos editado.preferencias.tema, o original mudaria junto, pois o objeto interno seria compartilhado. Copiar o caminho da mudança é a regra.",
"hands_on": [
"Crie imutabilidade.js com o exemplo das tarefas e confira as três saídas.",
"Marque a tarefa 1 como não feita usando map e spread, sem tocar em tarefas.",
"Remova a tarefa 2 com filter e guarde o resultado numa nova constante.",
"Teste a cópia rasa: copie aluno só com spread e altere preferencias.tema da cópia.",
"Observe que o original também mudou e corrija copiando o nível interno.",
"Use structuredClone(aluno) e repita a alteração para confirmar a cópia profunda."],
"exercise": "Dado um carrinho como array de itens {id, nome, quantidade}, escreva aumentarQuantidade(carrinho, id) retornando um novo carrinho com a quantidade do item somada a 1, sem alterar o original. Mostre os dois carrinhos.",
"solution_code": """function aumentarQuantidade(carrinho, id) {
  return carrinho.map(item =>
    item.id === id ? { ...item, quantidade: item.quantidade + 1 } : item
  );
}
const carrinho = [
  { id: 1, nome: 'Teclado', quantidade: 1 },
  { id: 2, nome: 'Mouse', quantidade: 2 }
];
const novoCarrinho = aumentarQuantidade(carrinho, 2);
console.log(carrinho[1].quantidade); // 2
console.log(novoCarrinho[1].quantidade); // 3""",
"solution_explanation": "O map percorre o carrinho e só o item alvo vira uma cópia com quantidade maior; os demais são reaproveitados. O critério de acerto é o original continuar com quantidade 2 enquanto o novo mostra 3. Esse mesmo padrão serve para concluir tarefas, favoritar produtos e atualizar qualquer lista de estado.",
"challenge": "Escreva atualizarPreferencia(usuario, chave, valor) que copie o usuário e suas preferências, alterando só a chave indicada, e prove com testes que o original não muda.",
"common_error": "Erro comum: copiar com spread e depois alterar um objeto aninhado, achando que o original está protegido. O sintoma é a tela antiga mudar sozinha. Diagnostique perguntando quais propriedades são objetos ou arrays: cada nível alterado precisa da própria cópia, ou use structuredClone para uma cópia profunda quando o dado for simples.",
"quiz": [
{"question": "O que [...lista, item] faz de diferente de lista.push(item)?", "answer": "Cria um novo array sem alterar a lista original.", "explanation": "Push muta o array existente; o spread constrói outro."},
{"question": "Spread copia objetos aninhados profundamente?", "answer": "Não, a cópia é rasa e compartilha referências internas.", "explanation": "É preciso copiar cada nível alterado ou usar structuredClone."},
{"question": "Quando mutar é aceitável sem imutabilidade?", "answer": "Em variáveis locais que ninguém mais compartilha.", "explanation": "O risco da mutação é surpreender outras partes que veem o mesmo dado."}],
"summary": "Imutabilidade prática é atualizar criando cópias com spread, map e filter, preservando o original. A cópia do spread é rasa, então objetos aninhados alterados precisam de cópia própria. Dados compartilhados e estado pedem imutabilidade; rascunhos locais podem ser mutados sem culpa.",
"next_bridge": "Na próxima aula, expressões regulares vão ajudar a validar e transformar textos, como e-mails, telefones e códigos, com padrões compactos e poderosos."
},
{
"number": 81,
"title": "Expressões regulares (regex) essenciais",
"objective": "Ao final, você lerá e escreverá padrões regex para validar formatos, extrair partes de um texto e fazer substituições. Você conhecerá classes de caracteres, quantificadores, âncoras, grupos e as bandeiras mais usadas.",
"explanation": [
"Uma expressão regular descreve um padrão de texto. Entre barras, como /\\d{4}-\\d{4}/, cada símbolo tem significado: \\d é um dígito, {4} repete quatro vezes e o hífen é literal. Regex serve para validar formatos, encontrar ocorrências, extrair pedaços e substituir trechos. Ela não substitui validação de verdade — um padrão de e-mail aceita endereços inexistentes —, mas é excelente para conferir forma e para transformar textos de maneira declarativa e curta.",
"As peças essenciais são poucas. Classes como \\d (dígito), \\w (letra, dígito ou sublinhado), \\s (espaço) e o ponto (quase qualquer caractere) descrevem o que pode aparecer. Quantificadores dizem quantas vezes: * zero ou mais, + uma ou mais, ? zero ou uma, {n,m} entre n e m. Âncoras ^ e $ prendem o padrão ao início e ao fim, fundamentais em validação para impedir texto extra escondido. Colchetes criam conjuntos próprios, como [A-Z] ou [0-9a-f].",
"Parênteses formam grupos de captura, permitindo extrair partes: num telefone, separar código de área e número. Métodos diferentes usam o padrão de formas distintas: test devolve verdadeiro ou falso, match devolve as ocorrências, replace substitui usando $1, $2 para referenciar grupos, e split pode quebrar por padrão. As bandeiras após a barra final ajustam o comportamento: g para todas as ocorrências, i para ignorar maiúsculas e m para tratar cada linha separadamente.",
"Regex também tem armadilhas. O ponto é ganancioso com *: /<.*>/ numa linha com duas tags captura tudo entre a primeira e a última. Quantificadores preguiçosos, como .*?, param na primeira oportunidade. Padrões complexos demais viram um problema de manutenção: prefira vários passos legíveis, comente a intenção e teste casos de borda, incluindo o que deve ser rejeitado. E nunca use regex para interpretar HTML de verdade; para isso existe o DOM."],
"code": """const cepValido = /^\\d{5}-?\\d{3}$/;
console.log(cepValido.test('01310-100')); // true
console.log(cepValido.test('01310100')); // true
console.log(cepValido.test('0131-0100')); // false

const telefone = '(11) 98765-4321';
const partes = telefone.match(/^\\((\\d{2})\\)\\s(\\d{5})-(\\d{4})$/);
console.log(partes[1], partes[2], partes[3]); // 11 98765 4321

const texto = 'Preço: 10 reais e 25 reais';
console.log(texto.replace(/\\d+/g, 'R$ $&')); // Preço: R$ 10 reais e R$ 25 reais""",
"code_explanation": [
"`/^\\d{5}-?\\d{3}$/` — cinco dígitos, hífen opcional e três dígitos, do início ao fim.",
"`cepValido.test(...)` — devolve apenas verdadeiro ou falso para validação de formato.",
"`(\\d{2})` — grupo de captura que isola o código de área do telefone.",
"`partes[1]` — acessa o primeiro grupo capturado; o índice 0 é o casamento inteiro.",
"`replace(/\\d+/g, 'R$ $&')` — substitui cada número, e $& representa o trecho casado."],
"example2_title": "Aplicando na limpeza de nomes de usuário",
"example2_context": "Num cadastro, o nome de usuário só pode ter letras minúsculas, números e sublinhado, entre 3 e 15 caracteres. Antes de validar, o sistema normaliza o que foi digitado removendo espaços das pontas.",
"code2": """function validarUsuario(nomeBruto) {
  const nome = nomeBruto.trim().toLowerCase();
  const padrao = /^[a-z0-9_]{3,15}$/;
  if (!padrao.test(nome)) {
    return 'Use de 3 a 15 caracteres: letras, números ou _.';
  }
  return 'Nome de usuário válido: ' + nome;
}
console.log(validarUsuario('  Ana_Dev '));
console.log(validarUsuario('an'));
console.log(validarUsuario('ana dev'));""",
"example2_explanation": "A normalização com trim e toLowerCase acontece antes do padrão, então o regex pode ser simples e estrito. As âncoras garantem que nada sobre nas pontas, e o quantificador {3,15} impõe o tamanho. A mensagem de erro explica a regra em linguagem humana, não em símbolos.",
"hands_on": [
"Crie regex.js com os exemplos e confira cada saída no console.",
"Altere o padrão do CEP para exigir o hífen e teste os dois formatos de novo.",
"Extraia dia, mês e ano de '16/12/2026' usando três grupos de captura.",
"Use replace com grupos para transformar '2026-12-16' em '16/12/2026'.",
"Teste a diferença entre /<.*>/ e /<.*?>/ numa string com duas tags.",
"Valide uma placa antiga no formato ABC-1234 com letras maiúsculas e dígitos."],
"exercise": "Escreva validarCodigo(codigo) aceitando apenas o formato de duas letras maiúsculas, hífen e quatro dígitos, como 'AB-1234'. Retorne true ou false e teste com um código válido, um sem hífen e um com letras minúsculas.",
"solution_code": """function validarCodigo(codigo) {
  return /^[A-Z]{2}-\\d{4}$/.test(codigo);
}
console.log(validarCodigo('AB-1234')); // true
console.log(validarCodigo('AB1234')); // false
console.log(validarCodigo('ab-1234')); // false""",
"solution_explanation": "O conjunto [A-Z] com {2} exige exatamente duas maiúsculas, seguido de hífen literal e quatro dígitos, com âncoras nas pontas. O critério de acerto são os três resultados na ordem true, false e false. Se letras minúsculas devessem ser aceitas, a bandeira i ou o conjunto [A-Za-z] resolveria.",
"challenge": "Escreva uma função que extraia todas as hashtags de um texto, como '#js e #web', retornando ['#js', '#web'], usando match com a bandeira g.",
"common_error": "Erro comum: esquecer as âncoras ^ e $ na validação, aceitando 'lixo 01310-100 lixo' porque o padrão existe em algum lugar do texto. Outro tropeço é esquecer de escapar caracteres especiais, como o ponto em domínios. Diagnostique testando entradas que devem falhar, não só as que devem passar, e confira se cada símbolo especial foi intencional.",
"quiz": [
{"question": "O que significam ^ e $ num padrão de validação?", "answer": "Início e fim do texto, impedindo sobras nas pontas.", "explanation": "Sem âncoras, o padrão pode casar apenas um trecho do meio."},
{"question": "Para que servem parênteses num regex?", "answer": "Formam grupos de captura para extrair partes do casamento.", "explanation": "Os grupos ficam acessíveis por índice no match e por $1 no replace."},
{"question": "Qual bandeira faz replace trocar todas as ocorrências?", "answer": "A bandeira g, de global.", "explanation": "Sem g, apenas a primeira ocorrência é substituída."}],
"summary": "Regex descreve padrões com classes, quantificadores, âncoras e grupos de captura. Use test para validar formato, match para extrair e replace para transformar, sempre testando o que deve ser rejeitado. Padrões curtos e comentados vencem expressões gigantes e ilegíveis.",
"next_bridge": "Na próxima aula, Map e Set trarão coleções próprias para pares chave-valor e valores únicos, complementando objetos e arrays."
},
{
"number": 82,
"title": "Map e Set",
"objective": "Ao final, você usará Map para guardar pares chave-valor com qualquer tipo de chave e Set para manter valores únicos. Você saberá quando preferir cada um a objetos e arrays comuns.",
"explanation": [
"Objetos guardam pares chave-valor, mas as chaves viram textos e há propriedades herdadas que podem confundir. Map foi feito para esse trabalho: aceita qualquer valor como chave, inclusive objetos e números sem conversão, mantém a ordem de inserção e oferece métodos claros como set, get, has, delete e a propriedade size. Para dicionários dinâmicos, caches e contagens, Map costuma ser mais direto e previsível que um objeto comum.",
"Set guarda valores únicos: adicionar o mesmo valor duas vezes mantém uma só ocorrência. Ele resolve com elegância problemas como remover duplicados de uma lista, controlar itens selecionados e testar pertinência rapidamente com has, sem percorrer um array inteiro com includes em listas grandes. Como Map, Set é iterável: funciona com for...of, spread e conversão para array quando a interface precisa de uma lista comum.",
"A igualdade em Map e Set segue a regra SameValueZero: números e textos iguais são a mesma chave, NaN é igual a NaN para esse fim, mas dois objetos com o mesmo conteúdo são chaves diferentes, porque a comparação é por referência. Isso permite associar dados a elementos do DOM ou a objetos de produto sem inventar ids, mas exige guardar a referência certa. Para chaves textuais simples e dados que viram JSON, objetos continuam mais práticos.",
"Escolha pela intenção. Precisa de pares dinâmicos com chaves variadas ou contagem frequente? Map. Precisa garantir unicidade ou testar presença? Set. Precisa de um registro fixo com campos conhecidos, como um usuário com nome e e-mail? Objeto. Precisa de ordem, índices e métodos como map e filter? Array. Nomear bem a estrutura comunica o problema que ela resolve e evita gambiarras com objetos usados como dicionário improvisado."],
"code": """const precos = new Map();
precos.set('teclado', 199);
precos.set('mouse', 89);
precos.set('teclado', 179);
console.log(precos.get('teclado')); // 179
console.log(precos.has('monitor')); // false
console.log(precos.size); // 2
for (const [produto, preco] of precos) {
  console.log(produto, preco);
}
const categorias = new Set(['js', 'css', 'js', 'html', 'css']);
console.log([...categorias]); // ['js', 'css', 'html']
console.log(categorias.has('css')); // true""",
"code_explanation": [
"`new Map()` — cria o dicionário vazio, pronto para receber pares.",
"`precos.set('teclado', 179)` — sobrescreve o valor da chave existente sem duplicar.",
"`precos.get('teclado')` — lê pelo nome exato da chave, sem conversão para texto.",
"`for (const [produto, preco] of precos)` — percorre os pares na ordem de inserção.",
"`new Set([...])` — descarta duplicados automaticamente ao construir o conjunto."],
"example2_title": "Aplicando na contagem de palavras de um artigo",
"example2_context": "Um editor quer saber quais palavras mais aparecem num texto para revisar repetições. Um Map conta ocorrências e um Set guarda as palavras já revisadas pelo autor.",
"code2": """const texto = 'código limpo é código claro e código testado';
const contagem = new Map();
for (const palavra of texto.split(' ')) {
  contagem.set(palavra, (contagem.get(palavra) || 0) + 1);
}
console.log(contagem.get('código')); // 3
const ordenadas = [...contagem.entries()].sort((a, b) => b[1] - a[1]);
console.log(ordenadas[0]); // ['código', 3]
const revisadas = new Set(['limpo', 'claro']);
console.log(revisadas.has('limpo')); // true""",
"example2_explanation": "O padrão (contagem.get(palavra) || 0) + 1 trata a primeira ocorrência sem precisar de if. Converter as entradas para array permite ordenar por frequência com sort. O Set de revisadas responde presença em tempo praticamente constante, mesmo com milhares de palavras.",
"hands_on": [
"Crie map-set.js com os exemplos e confira preços, categorias e contagens.",
"Adicione um monitor ao Map e remova o mouse com delete, conferindo size.",
"Use um objeto como chave de Map e recupere o valor com a mesma referência.",
"Remova duplicados de uma lista de e-mails usando Set e spread.",
"Controle favoritos com um Set: adicione, remova e teste com has.",
"Converta o Map de preços em array de objetos {produto, preco} com map."],
"exercise": "Dada uma lista de votos ['ana', 'bruno', 'ana', 'carla', 'bruno', 'ana'], use Map para contar os votos e retorne o nome mais votado com sua quantidade. Use Set para listar quantos candidatos diferentes receberam votos.",
"solution_code": """const votos = ['ana', 'bruno', 'ana', 'carla', 'bruno', 'ana'];
const apuracao = new Map();
for (const voto of votos) {
  apuracao.set(voto, (apuracao.get(voto) || 0) + 1);
}
let vencedor = null;
let maior = 0;
for (const [nome, total] of apuracao) {
  if (total > maior) { vencedor = nome; maior = total; }
}
console.log(vencedor, maior); // ana 3
console.log(new Set(votos).size); // 3""",
"solution_explanation": "O Map acumula os votos por nome e um segundo laço encontra o maior total. O Set sobre a lista original revela quantos candidatos distintos existem. O critério de acerto é vencedor ana com 3 votos e 3 candidatos diferentes, sem ordenar nem alterar a lista de votos.",
"challenge": "Implemente um cache simples com Map que guarde resultados de uma função lenta e devolva o valor guardado quando a mesma chave for pedida de novo, contando quantas vezes a função realmente rodou.",
"common_error": "Erro comum: tentar acessar Map como objeto, com precos.teclado ou precos['teclado'], recebendo undefined. Map só responde pelos métodos get, set e has. Outro tropeço é esperar que dois objetos iguais sejam a mesma chave; a comparação é por referência. Diagnostique imprimindo size e has antes de culpar os dados.",
"quiz": [
{"question": "Qual vantagem do Map sobre objetos para chaves?", "answer": "Aceita qualquer tipo de chave, sem converter para texto.", "explanation": "Objetos, números e até funções podem ser chaves de um Map."},
{"question": "O que acontece ao adicionar um valor repetido a um Set?", "answer": "Nada muda; o valor continua presente uma única vez.", "explanation": "Set garante unicidade por definição."},
{"question": "Como converter um Set em array?", "answer": "Com spread, [...conjunto], ou Array.from(conjunto).", "explanation": "Set é iterável, então ambas as formas funcionam."}],
"summary": "Map é o dicionário dinâmico com chaves de qualquer tipo e ordem de inserção; Set é a coleção de valores únicos com teste de presença rápido. Objetos seguem ideais para registros fixos e JSON, e arrays para listas ordenadas com índices.",
"next_bridge": "A seguir, iteradores e generators mostrarão como produzir sequências sob demanda, um valor de cada vez, sem montar a lista inteira na memória."
},
{
"number": 83,
"title": "Iteradores e generators: introdução",
"objective": "Ao final, você entenderá o protocolo de iteração por trás do for...of e escreverá generators com function* e yield para produzir sequências preguiçosas, inclusive infinitas, consumindo apenas o necessário.",
"explanation": [
"Vários valores em JavaScript sabem entregar seus itens um a um: arrays, textos, Map e Set são iteráveis. Por trás, existe um protocolo simples: o objeto tem um método Symbol.iterator que devolve um iterador, e cada chamada a next() retorna um objeto {value, done}. O for...of e o spread usam esse protocolo sem que você precise conhecê-lo, mas entendê-lo explica por que algumas coisas funcionam em laços e outras, como objetos comuns, não.",
"Um generator é uma função especial, declarada com function*, que pode pausar no meio da execução usando yield. Cada yield entrega um valor e congela a função naquele ponto, com suas variáveis intactas, até o próximo next(). Isso permite produzir sequências sob demanda: em vez de montar um array com um milhão de itens, geramos apenas os que serão consumidos. Sequências infinitas, como ids crescentes ou números naturais, tornam-se possíveis porque nada é calculado antes da hora.",
"Generators também servem para percorrer estruturas complexas com código legível. Em vez de montar uma lista de todos os nós de uma árvore, um generator recursivo com yield* entrega cada nó conforme desce. O yield* delega para outro iterável, repassando seus valores. Quem consome decide parar quando quiser: um break no for...of encerra o generator de forma limpa, sem produzir o restante.",
"Nem todo problema pede generator. Se a lista é pequena e será usada várias vezes, um array é mais simples e pode ser percorrido repetidamente; um generator se esgota após o consumo e precisaria ser recriado. Use generators para fluxos grandes, infinitos ou caros de produzir, e para travessias em que o consumidor pode parar cedo. A preguiça, aqui, é uma virtude de desempenho e de memória."],
"code": """function* contagemRegressiva(inicio) {
  for (let atual = inicio; atual >= 0; atual--) {
    yield atual;
  }
}
const contagem = contagemRegressiva(3);
console.log(contagem.next()); // { value: 3, done: false }
console.log(contagem.next().value); // 2
console.log([...contagem]); // [1, 0]

function* idsInfinitos() {
  let id = 1;
  while (true) {
    yield id;
    id += 1;
  }
}
const ids = idsInfinitos();
console.log(ids.next().value, ids.next().value); // 1 2""",
"code_explanation": [
"`function* contagemRegressiva` — o asterisco declara uma função generator.",
"`yield atual;` — entrega o valor e pausa a função até o próximo pedido.",
"`contagem.next()` — retoma a execução e devolve {value, done}.",
"`[...contagem]` — consome o restante do generator, que já estava no meio.",
"`while (true)` com yield — sequência infinita segura porque só produz sob demanda."],
"example2_title": "Aplicando na paginação de resultados de uma busca",
"example2_context": "Uma busca retorna centenas de produtos, mas a tela mostra dez por página. Um generator entrega páginas uma a uma, sem criar todas as sublistas de uma vez.",
"code2": """function* paginas(itens, tamanho) {
  for (let inicio = 0; inicio < itens.length; inicio += tamanho) {
    yield itens.slice(inicio, inicio + tamanho);
  }
}
const produtos = ['a', 'b', 'c', 'd', 'e', 'f', 'g'];
for (const pagina of paginas(produtos, 3)) {
  console.log(pagina);
}
// ['a','b','c']  ['d','e','f']  ['g']""",
"example2_explanation": "Cada yield entrega uma página fatiada com slice, e a próxima só é montada quando o laço pede. Se a interface parar na primeira página, o restante nunca é calculado. O mesmo padrão serve para processar arquivos grandes em blocos e para leitura de registros em lotes.",
"hands_on": [
"Crie generators.js com os exemplos e confira os valores de next e do spread.",
"Chame next até done ser true e observe o value final undefined.",
"Crie um generator pares(limite) que entregue apenas números pares até o limite.",
"Use for...of com break após três ids infinitos e confirme que o programa termina.",
"Escreva um generator que percorra um menu aninhado usando yield* recursivo.",
"Compare a memória de [...idsInfinitos()] com consumir só cinco valores — sem executar o infinito."],
"exercise": "Escreva um generator fibonacci() infinito e consuma apenas os sete primeiros valores num array, obtendo [0, 1, 1, 2, 3, 5, 8]. Use um laço com break ou chamadas a next().",
"solution_code": """function* fibonacci() {
  let a = 0;
  let b = 1;
  while (true) {
    yield a;
    const proximo = a + b;
    a = b;
    b = proximo;
  }
}
const primeiros = [];
for (const numero of fibonacci()) {
  primeiros.push(numero);
  if (primeiros.length === 7) break;
}
console.log(primeiros); // [0, 1, 1, 2, 3, 5, 8]""",
"solution_explanation": "O generator mantém a e b entre yields e calcula o próximo termo só quando pedido. O consumidor para com break após sete valores, encerrando o generator sem travar no laço infinito. O critério de acerto é o array exato [0, 1, 1, 2, 3, 5, 8] e o programa terminar normalmente.",
"challenge": "Crie um generator intervalo(inicio, fim, passo) parecido com o range de outras linguagens e use-o para somar os múltiplos de 3 até 30 sem criar array intermediário.",
"common_error": "Erro comum: chamar o generator e esperar os valores de imediato, recebendo apenas o objeto iterador, ou tentar percorrer o mesmo generator duas vezes e ver a segunda passagem vazia. Diagnostique lembrando que function* só produz ao chamar next() ou ao iterar, e que generators são de uso único: crie um novo para cada percurso completo.",
"quiz": [
{"question": "O que yield faz dentro de um generator?", "answer": "Entrega um valor e pausa a função até o próximo next().", "explanation": "As variáveis locais permanecem guardadas durante a pausa."},
{"question": "Por que um generator pode ser infinito sem travar?", "answer": "Porque só calcula cada valor quando ele é pedido.", "explanation": "Nada é produzido além do que o consumidor solicita."},
{"question": "O que next() retorna?", "answer": "Um objeto {value, done}.", "explanation": "Done indica se a sequência terminou."}],
"summary": "Iteradores entregam valores um a um pelo protocolo {value, done}, que alimenta for...of e spread. Generators com function* e yield produzem sequências preguiçosas, inclusive infinitas, ideais para fluxos grandes ou paginação. Para listas pequenas reutilizáveis, arrays continuam mais simples.",
"next_bridge": "Na próxima aula, APIs do navegador como área de transferência e geolocalização mostrarão recursos do dispositivo acessíveis pelo JavaScript, sempre com permissão do usuário."
},
{
"number": 84,
"title": "APIs do navegador: área de transferência e geolocalização",
"objective": "Ao final, você copiará texto com navigator.clipboard, lerá a posição com navigator.geolocation e tratará permissões negadas e contextos inseguros com mensagens claras e alternativas para o usuário.",
"explanation": [
"O navegador expõe recursos do dispositivo por objetos como navigator.clipboard e navigator.geolocation. São APIs assíncronas e protegidas: a área de transferência exige contexto seguro, em geral HTTPS ou localhost, e muitas vezes um gesto do usuário, como um clique. A geolocalização pede permissão explícita e pode ser negada. Programar com essas APIs é programar para o talvez: sempre existe um caminho de sucesso, um de recusa e um de indisponibilidade, e a interface precisa responder bem aos três.",
"Para copiar, navigator.clipboard.writeText(texto) devolve uma Promise. O padrão é chamar dentro do clique, aguardar com await e confirmar visualmente, trocando o texto do botão para Copiado por alguns segundos. Ler a área de transferência com readText é ainda mais restrito, porque envolve dados que o usuário copiou de outros lugares; muitos navegadores pedem permissão adicional. Prefira oferecer colar apenas quando fizer sentido claro, e nunca leia sem ação explícita da pessoa.",
"A geolocalização clássica usa callbacks: navigator.geolocation.getCurrentPosition(sucesso, erro, opcoes). O sucesso traz coords com latitude, longitude e accuracy, que indica a margem de erro em metros e deve ser considerada antes de mostrar um ponto exato no mapa. O erro tem código próprio: permissão negada, posição indisponível ou tempo esgotado. Opções como timeout e maximumAge evitam espera infinita e reaproveitam uma posição recente quando precisão absoluta não é necessária.",
"Privacidade é parte do design. Peça localização apenas no momento em que ela traz benefício visível, explique para que será usada e ofereça alternativa manual, como digitar a cidade ou o CEP. Não guarde coordenadas sem necessidade nem as envie para servidores sem consentimento claro. Para copiar, mostre o que foi copiado e permita desfazer quando relevante. APIs poderosas pedem comunicação honesta: o usuário deve entender o que acontece e manter o controle."],
"code": """const botaoCopiar = document.querySelector('#copiar-cupom');
const cupom = document.querySelector('#cupom');
const aviso = document.querySelector('#aviso');

botaoCopiar.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(cupom.textContent.trim());
    aviso.textContent = 'Cupom copiado: ' + cupom.textContent.trim();
  } catch (erro) {
    aviso.textContent = 'Não foi possível copiar. Selecione o cupom manualmente.';
  }
});""",
"code_explanation": [
"`document.querySelector('#copiar-cupom')` — localiza o botão que dispara a cópia.",
"`addEventListener('click', async () => ...)` — a cópia parte de um gesto do usuário.",
"`await navigator.clipboard.writeText(...)` — aguarda a Promise da área de transferência.",
"`try/catch` — trata recusa de permissão ou contexto inseguro sem quebrar a página.",
"`aviso.textContent` — confirma o resultado e oferece alternativa manual em caso de falha."],
"example2_title": "Aplicando na busca de lojas próximas",
"example2_context": "Uma loja quer mostrar a unidade mais próxima. Ao clicar em Usar minha localização, pedimos a posição com tempo limite; se a pessoa recusar, exibimos um campo para digitar o bairro.",
"code2": """const botaoLocal = document.querySelector('#usar-localizacao');
const resultado = document.querySelector('#resultado-local');

botaoLocal.addEventListener('click', () => {
  if (!('geolocation' in navigator)) {
    resultado.textContent = 'Geolocalização não disponível neste navegador.';
    return;
  }
  resultado.textContent = 'Buscando sua localização...';
  navigator.geolocation.getCurrentPosition(
    posicao => {
      const { latitude, longitude, accuracy } = posicao.coords;
      resultado.textContent =
        'Você está perto de ' + latitude.toFixed(4) + ', ' +
        longitude.toFixed(4) + ' (margem de ' + Math.round(accuracy) + ' m).';
    },
    erro => {
      resultado.textContent =
        'Não obtivemos sua localização. Digite seu bairro para continuar.';
      console.warn('Erro de geolocalização:', erro.code, erro.message);
    },
    { timeout: 8000, maximumAge: 60000 }
  );
});""",
"example2_explanation": "O código verifica suporte antes de pedir, mostra estado de espera, apresenta a margem de erro junto das coordenadas e transforma qualquer recusa numa alternativa útil, sem culpar o usuário. O timeout evita espera infinita e maximumAge reaproveita posição recente, economizando bateria e tempo.",
"hands_on": [
"Crie uma página com um cupom, um botão de copiar e um parágrafo de aviso.",
"Conecte o primeiro exemplo e teste a cópia colando o resultado num editor.",
"Desative o JavaScript de cópia e confirme que o cupom continua legível e selecionável.",
"Adicione o botão de localização e aceite a permissão para ver as coordenadas.",
"Recuse a permissão nas configurações do site e confira a mensagem alternativa.",
"Registre accuracy no console e compare em ambientes internos e externos."],
"exercise": "Crie um botão Copiar link que copie a URL atual da página usando location.href e navigator.clipboard, mostrando confirmação temporária no próprio botão e restaurando o texto original após dois segundos. Trate falhas com mensagem.",
"solution_code": """const botao = document.querySelector('#copiar-link');
const textoOriginal = botao.textContent;
botao.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(location.href);
    botao.textContent = 'Link copiado!';
  } catch (erro) {
    botao.textContent = 'Copie da barra de endereços';
  }
  setTimeout(() => { botao.textContent = textoOriginal; }, 2000);
});""",
"solution_explanation": "A cópia acontece no clique, com await dentro de try/catch, e o feedback aparece no próprio botão antes de voltar ao texto original. O critério de acerto é colar a URL correta em outro lugar e ver a confirmação temporária; em caso de bloqueio, a mensagem orienta o caminho manual.",
"challenge": "Combine as duas APIs: ao obter a localização, ofereça um botão Copiar coordenadas que copie latitude e longitude formatadas, com o mesmo tratamento de erros.",
"common_error": "Erro comum: chamar clipboard ou geolocalização fora de contexto seguro ou sem gesto do usuário e concluir que a API está quebrada. Diagnostique conferindo se a página está em HTTPS ou localhost, se a chamada parte de um clique e qual erro a Promise ou o callback devolveu. Sempre registre o erro e mostre alternativa manual em vez de falhar em silêncio.",
"quiz": [
{"question": "Por que copiar texto costuma exigir um clique?", "answer": "Para garantir que a ação partiu da intenção do usuário.", "explanation": "O navegador restringe APIs sensíveis a gestos e contexto seguro."},
{"question": "O que accuracy indica nas coordenadas?", "answer": "A margem de erro estimada, em metros.", "explanation": "Ela evita tratar uma posição aproximada como ponto exato."},
{"question": "O que fazer quando a permissão de localização é negada?", "answer": "Oferecer alternativa manual, como digitar cidade ou CEP.", "explanation": "Recusar é um direito do usuário e não deve travar a tarefa."}],
"summary": "Clipboard e geolocalização são APIs assíncronas, protegidas por contexto seguro, gesto e permissão. O código precisa tratar sucesso, recusa e indisponibilidade com feedback claro e alternativas manuais. Pedir apenas o necessário, no momento certo, é parte da funcionalidade.",
"next_bridge": "Na próxima aula, IntersectionObserver permitirá reagir quando elementos entram na tela, base de animações de rolagem e carregamento preguiçoso."
},
{
"number": 85,
"title": "IntersectionObserver: reagindo à rolagem",
"objective": "Ao final, você usará IntersectionObserver para revelar elementos ao rolar, carregar imagens tardiamente e detectar o fim de listas, sem escutar o evento de rolagem a cada pixel.",
"explanation": [
"Antigamente, reagir à rolagem significava escutar o evento scroll e calcular posições manualmente, muitas vezes a cada pixel, com custo de desempenho e código frágil. IntersectionObserver inverte a relação: você declara quais elementos observar e o navegador avisa quando eles cruzam a área visível, ou outro contêiner definido. É a ferramenta padrão para animações de entrada, carregamento preguiçoso de imagens, contadores que começam ao aparecer e rolagem infinita.",
"A criação recebe um callback e opções. O callback recebe uma lista de entradas, cada uma com target, isIntersecting e intersectionRatio, que indica a fração visível do elemento. A opção threshold define em quais frações o aviso dispara: 0 ao primeiro pixel, 0.5 quando metade aparece, 1 quando está inteiro. A opção rootMargin expande ou encolhe a área de detecção, útil para começar a carregar imagens um pouco antes de elas entrarem na tela.",
"O ciclo de vida importa. Observe elementos com observer.observe(elemento), pare de observar um item com unobserve quando a animação já aconteceu e desconecte tudo com disconnect ao desmontar a tela. Para revelar uma vez só, o padrão é adicionar a classe visível e chamar unobserve em seguida, evitando trabalho repetido. Para alternar conforme entra e sai, mantenha a observação e adicione ou remova a classe conforme isIntersecting.",
"Também é preciso pensar em quem não rola ou usa tecnologias assistivas: conteúdo não deve depender da animação para existir. Comece com o conteúdo legível e use a classe apenas para o efeito visual, respeitando prefers-reduced-motion no CSS. Para imagens preguiçosas, o atributo loading igual a lazy já resolve casos simples; o observer entra quando você precisa de controle, como trocar um placeholder, registrar visualização ou buscar mais itens ao aproximar do fim da lista."],
"code": """const observador = new IntersectionObserver(entradas => {
  for (const entrada of entradas) {
    if (entrada.isIntersecting) {
      entrada.target.classList.add('visivel');
      observador.unobserve(entrada.target);
    }
  }
}, { threshold: 0.2 });

document.querySelectorAll('.revelar').forEach(elemento => {
  observador.observe(elemento);
});""",
"code_explanation": [
"`new IntersectionObserver(callback, opcoes)` — cria o observador com suas regras.",
"`entradas` — lista de elementos cujo estado de visibilidade mudou.",
"`entrada.isIntersecting` — indica se o elemento entrou na área observada.",
"`classList.add('visivel')` — dispara a transição definida no CSS.",
"`observador.unobserve(...)` — para de observar após revelar, economizando trabalho."],
"example2_title": "Aplicando no carregamento tardio de fotos de um portfólio",
"example2_context": "Um portfólio tem dezenas de fotos pesadas. Cada imagem guarda o endereço real em data-src e só carrega quando está prestes a aparecer, poupando dados de quem não rola até o fim.",
"code2": """const carregador = new IntersectionObserver(entradas => {
  for (const entrada of entradas) {
    if (!entrada.isIntersecting) continue;
    const imagem = entrada.target;
    imagem.src = imagem.dataset.src;
    imagem.removeAttribute('data-src');
    carregador.unobserve(imagem);
  }
}, { rootMargin: '200px' });

document.querySelectorAll('img[data-src]').forEach(imagem => {
  carregador.observe(imagem);
});""",
"example2_explanation": "O rootMargin de 200px faz o aviso chegar um pouco antes de a foto entrar na tela, escondendo o tempo de download. Ao trocar data-src por src, o navegador busca a imagem; remover o atributo e desobservar evita repetições. Sem JavaScript, convém manter um caminho alternativo para as imagens essenciais.",
"hands_on": [
"Crie uma página longa com vários blocos usando a classe revelar.",
"No CSS, faça .revelar começar transparente e deslocado, e .visivel normalizar.",
"Conecte o observador com threshold 0.2 e role devagar observando as entradas.",
"Troque o threshold para 0.8 e note como a revelação demora mais para disparar.",
"Implemente o carregamento tardio com data-src em três imagens de teste.",
"Adicione uma sentinela no fim da lista que registre no console ao aparecer."],
"exercise": "Crie um contador de visualizações: observe os cartões de uma página e, quando pelo menos metade de um cartão estiver visível, marque-o como visto uma única vez, atualizando um total exibido no topo.",
"solution_code": """let totalVistos = 0;
const total = document.querySelector('#total-vistos');
const observador = new IntersectionObserver(entradas => {
  for (const entrada of entradas) {
    if (entrada.isIntersecting) {
      totalVistos += 1;
      total.textContent = String(totalVistos);
      entrada.target.classList.add('visto');
      observador.unobserve(entrada.target);
    }
  }
}, { threshold: 0.5 });
document.querySelectorAll('.cartao').forEach(cartao => observador.observe(cartao));""",
"solution_explanation": "O threshold de 0.5 garante que metade do cartão apareceu antes de contar, e o unobserve impede contagem dupla ao rolar para cima e para baixo. O critério de acerto é o total subir uma vez por cartão, mesmo com rolagem repetida sobre o mesmo item.",
"challenge": "Implemente rolagem infinita simulada: uma sentinela no fim da lista adiciona cinco itens por vez até o limite de vinte, depois desconecta o observador e mostra uma mensagem de fim.",
"common_error": "Erro comum: esquecer de observar os elementos, ou observar antes de eles existirem no DOM, e concluir que o callback não funciona. Outro tropeço é threshold alto demais para elementos maiores que a tela, que nunca ficam inteiramente visíveis. Diagnostique registrando as entradas no console e reduzindo o threshold para testar.",
"quiz": [
{"question": "Qual a vantagem do IntersectionObserver sobre escutar scroll?", "answer": "O navegador avisa só nas mudanças de visibilidade, sem cálculos a cada pixel.", "explanation": "Isso melhora desempenho e simplifica o código."},
{"question": "O que threshold 0.5 significa?", "answer": "Avisar quando metade do elemento estiver visível.", "explanation": "O valor é a fração visível que dispara o callback."},
{"question": "Para que serve rootMargin?", "answer": "Expandir ou encolher a área de detecção ao redor da viewport.", "explanation": "Ele permite antecipar carregamentos antes da entrada na tela."}],
"summary": "IntersectionObserver avisa quando elementos cruzam a área visível, com thresholds e margem configuráveis. Ele sustenta revelações ao rolar, carregamento tardio e rolagem infinita com pouco custo. Desobserve o que já cumpriu seu papel e não esconda conteúdo essencial atrás de animações.",
"next_bridge": "Na próxima aula, o Canvas permitirá desenhar gráficos, jogos simples e visualizações diretamente com JavaScript."
},
{
"number": 86,
"title": "Canvas com JavaScript",
"objective": "Ao final, você desenhará formas, textos e gráficos de barras no elemento canvas, controlará cores e coordenadas e animará com requestAnimationFrame, entendendo a diferença entre bitmap e elementos do DOM.",
"explanation": [
"O elemento canvas é uma superfície de desenho em pixels controlada por JavaScript. Diferente de elementos HTML, o que você desenha não vira nós do DOM: é tinta num bitmap. Isso o torna ideal para gráficos, jogos, assinaturas, edição de imagens e visualizações com muitos pontos, mas exige cuidado com acessibilidade, pois leitores de tela não enxergam o desenho. Sempre ofereça texto alternativo, tabela de dados ou descrição do que o gráfico mostra.",
"O desenho acontece pelo contexto 2D, obtido com getContext('2d'). O sistema de coordenadas começa no canto superior esquerdo, com x crescendo para a direita e y para baixo — o contrário do gráfico matemático escolar. Métodos como fillRect desenham retângulos preenchidos, beginPath e arc criam círculos, moveTo e lineTo traçam linhas, e fillText escreve texto. Propriedades como fillStyle, strokeStyle e lineWidth definem o estilo antes de cada desenho, como trocar o pincel.",
"Um gráfico de barras mostra bem o raciocínio: cada valor vira altura proporcional à maior altura disponível, e a posição vertical é calculada de baixo para cima, subtraindo a altura da base. Escalar dados para pixels é o coração de qualquer visualização. Também é importante separar os dados do desenho: uma função desenhar(dados) limpa a tela com clearRect e redesenha tudo, permitindo atualizar quando os dados mudam sem acumular tinta antiga.",
"Para animação, requestAnimationFrame sincroniza o desenho com a taxa de atualização da tela e pausa automaticamente em abas ocultas. O padrão é atualizar posições, limpar, redesenhar e pedir o próximo quadro. Por fim, telas de alta densidade podem deixar o canvas borrado se o tamanho interno não acompanhar o tamanho exibido multiplicado por devicePixelRatio. Ajustar largura e altura reais e escalar o contexto mantém linhas nítidas em qualquer aparelho."],
"code": """const canvas = document.querySelector('#grafico');
const ctx = canvas.getContext('2d');
const vendas = [
  { mes: 'Jan', valor: 40 },
  { mes: 'Fev', valor: 65 },
  { mes: 'Mar', valor: 52 },
  { mes: 'Abr', valor: 80 }
];
const larguraBarra = 60;
const base = 220;
const alturaMaxima = 180;
const maiorValor = Math.max(...vendas.map(v => v.valor));
ctx.clearRect(0, 0, canvas.width, canvas.height);
vendas.forEach((venda, indice) => {
  const altura = (venda.valor / maiorValor) * alturaMaxima;
  const x = 30 + indice * (larguraBarra + 30);
  const y = base - altura;
  ctx.fillStyle = '#2563eb';
  ctx.fillRect(x, y, larguraBarra, altura);
  ctx.fillStyle = '#111827';
  ctx.font = '14px sans-serif';
  ctx.fillText(venda.mes, x + 15, base + 20);
  ctx.fillText(String(venda.valor), x + 20, y - 8);
});""",
"code_explanation": [
"`canvas.getContext('2d')` — obtém o pincel de desenho bidimensional.",
"`Math.max(...vendas.map(...))` — encontra o maior valor para escalar as alturas.",
"`const y = base - altura;` — converte altura em posição, pois y cresce para baixo.",
"`ctx.fillRect(x, y, larguraBarra, altura)` — pinta cada barra na posição calculada.",
"`ctx.fillText(...)` — escreve mês e valor como rótulos do gráfico."],
"example2_title": "Aplicando numa bolinha animada de um jogo simples",
"example2_context": "Um mini jogo precisa de uma bolinha que se move e quica nas bordas. O laço de animação atualiza a posição, limpa a tela e redesenha o círculo a cada quadro.",
"code2": """const tela = document.querySelector('#jogo');
const pincel = tela.getContext('2d');
const bola = { x: 50, y: 50, raio: 16, vx: 3, vy: 2 };
function desenharQuadro() {
  pincel.clearRect(0, 0, tela.width, tela.height);
  bola.x += bola.vx;
  bola.y += bola.vy;
  if (bola.x + bola.raio > tela.width || bola.x - bola.raio < 0) bola.vx *= -1;
  if (bola.y + bola.raio > tela.height || bola.y - bola.raio < 0) bola.vy *= -1;
  pincel.beginPath();
  pincel.arc(bola.x, bola.y, bola.raio, 0, Math.PI * 2);
  pincel.fillStyle = '#dc2626';
  pincel.fill();
  requestAnimationFrame(desenharQuadro);
}
requestAnimationFrame(desenharQuadro);""",
"example2_explanation": "Cada quadro segue o ciclo atualizar, limpar e redesenhar. Inverter a velocidade ao tocar as bordas cria o quique, e requestAnimationFrame agenda o próximo quadro no ritmo da tela. Separar estado, a bola, do desenho facilita acrescentar raquetes, pontos e colisões depois.",
"hands_on": [
"Crie uma página com um canvas de 480 por 260 e o gráfico de barras do exemplo.",
"Altere os valores de vendas e confira se as alturas se ajustam proporcionalmente.",
"Troque a cor das barras e adicione uma linha horizontal na base do gráfico.",
"Desenhe um círculo e um triângulo usando arc, moveTo e lineTo.",
"Implemente a bolinha animada e ajuste velocidades até o movimento agradar.",
"Adicione texto alternativo ao canvas descrevendo os dados do gráfico."],
"exercise": "Desenhe um gráfico de barras horizontais com os tempos de estudo da semana, de segunda a sexta, com rótulos dos dias e valores ao fim de cada barra. A maior barra deve ocupar quase toda a largura útil.",
"solution_code": """const canvas = document.querySelector('#estudos');
const ctx = canvas.getContext('2d');
const dias = [
  { dia: 'Seg', horas: 2 }, { dia: 'Ter', horas: 3 },
  { dia: 'Qua', horas: 1 }, { dia: 'Qui', horas: 4 },
  { dia: 'Sex', horas: 2 }
];
const maior = Math.max(...dias.map(d => d.horas));
dias.forEach((item, indice) => {
  const largura = (item.horas / maior) * 300;
  const y = 20 + indice * 40;
  ctx.fillStyle = '#111827';
  ctx.font = '14px sans-serif';
  ctx.fillText(item.dia, 10, y + 16);
  ctx.fillStyle = '#059669';
  ctx.fillRect(50, y, largura, 22);
  ctx.fillStyle = '#111827';
  ctx.fillText(item.horas + 'h', 58 + largura, y + 16);
});""",
"solution_explanation": "A largura de cada barra é proporcional ao maior valor, com espaço reservado à esquerda para o rótulo do dia e o valor escrito logo após a barra. O critério de acerto é a barra de quinta, com 4 horas, ser a mais longa e todos os rótulos ficarem legíveis sem sobreposição.",
"challenge": "Transforme o gráfico de barras verticais numa função desenharGrafico(dados) reutilizável e adicione botões que trocam entre dois conjuntos de dados, redesenhando sem recarregar a página.",
"common_error": "Erro comum: desenhar com y crescendo para cima, como no papel, e ver o gráfico invertido ou fora da tela. Outro tropeço é esquecer beginPath antes de um novo círculo, ligando formas antigas. Diagnostique desenhando um retângulo de referência no canto e lembrando que a origem fica no topo esquerdo, com y para baixo.",
"quiz": [
{"question": "Onde fica a origem das coordenadas do canvas?", "answer": "No canto superior esquerdo, com y crescendo para baixo.", "explanation": "Por isso barras são desenhadas a partir da base menos a altura."},
{"question": "Para que serve clearRect numa animação?", "answer": "Apagar o quadro anterior antes de redesenhar.", "explanation": "Sem limpar, o desenho deixa rastros acumulados."},
{"question": "Por que canvas exige texto alternativo?", "answer": "Porque o desenho é bitmap e não é lido por tecnologias assistivas.", "explanation": "A descrição ou tabela de dados comunica o mesmo conteúdo."}],
"summary": "Canvas é desenho em pixels via contexto 2D, com coordenadas a partir do topo esquerdo. Escalar dados para alturas e larguras é a base dos gráficos, e requestAnimationFrame sustenta animações suaves. Como o desenho não entra no DOM, descrição acessível é obrigatória.",
"next_bridge": "Na próxima aula, segurança e XSS mostrarão como impedir que textos de usuários virem código executado na página de outras pessoas."
},
{
"number": 87,
"title": "Segurança: XSS e boas práticas",
"objective": "Ao final, você reconhecerá ataques de XSS, exibirá dados de usuários com textContent e criação segura de elementos, validará entradas no cliente e no servidor e aplicará defesas em profundidade como CSP.",
"explanation": [
"XSS, ou cross-site scripting, acontece quando um texto fornecido por alguém é inserido na página como se fosse código, e o navegador o executa no contexto do site. Um comentário contendo uma tag de imagem com onerror, por exemplo, pode rodar script na tela de quem lê, roubar dados da sessão ou agir em nome da vítima. A raiz do problema é misturar dados com marcação: o navegador não sabe o que era para ser texto e o que era para ser HTML.",
"A defesa principal no front-end é tratar conteúdo de usuário como texto, nunca como HTML. Usar textContent e createElement faz o navegador exibir os caracteres literalmente, sem interpretá-los. innerHTML deve ficar restrito a marcações que você mesmo controla e que não contêm dados externos. Quando for indispensável exibir HTML de terceiros, use uma biblioteca de sanitização reconhecida, como DOMPurify, configurada para remover tags e atributos perigosos — nunca tente escrever seu próprio filtro com regex.",
"Validação e segurança são camadas diferentes. Validar formato no cliente melhora a experiência, mas um atacante ignora seu JavaScript e envia requisições direto ao servidor; por isso toda regra importante precisa ser repetida e imposta no back-end, incluindo autenticação, autorização e limites. Também evite guardar tokens sensíveis em localStorage, onde qualquer script injetado os leria; cookies com HttpOnly e SameSite, definidos pelo servidor, são a opção mais segura para sessões.",
"Defesa em profundidade soma barreiras: escape correto na exibição, sanitização quando HTML é necessário, Content Security Policy restringindo origens de scripts, e revisão de onde dados externos entram — URL, formulário, API, mensagens. Desconfie especialmente de location.hash, parâmetros de busca e respostas de APIs de terceiros exibidas sem tratamento. Segurança não é um recurso que se adiciona no fim; é um hábito em cada linha que toca dados de outras pessoas."],
"code": """const comentarios = [
  { autor: 'Ana', texto: 'Ótima aula, obrigada!' },
  { autor: 'Visitante', texto: '<img src=x onerror=alert(1)>' }
];
const lista = document.querySelector('#comentarios');
for (const comentario of comentarios) {
  const item = document.createElement('li');
  const autor = document.createElement('strong');
  autor.textContent = comentario.autor + ': ';
  const texto = document.createElement('span');
  texto.textContent = comentario.texto;
  item.append(autor, texto);
  lista.append(item);
}""",
"code_explanation": [
"`document.createElement('li')` — cria o elemento sem interpretar texto como HTML.",
"`autor.textContent = ...` — o nome entra como texto literal, mesmo com símbolos.",
"`texto.textContent = comentario.texto` — a tentativa de ataque aparece escrita, sem executar.",
"`item.append(autor, texto)` — monta a estrutura com nós seguros.",
"`lista.append(item)` — insere o comentário já neutralizado na página."],
"example2_title": "Aplicando na exibição do termo buscado",
"example2_context": "Uma página de busca mostra Você buscou por X usando o parâmetro da URL. Se esse valor for inserido com innerHTML, um link malicioso pode executar script na tela de quem clica.",
"code2": """const parametros = new URLSearchParams(location.search);
const termo = parametros.get('q') || '';
const titulo = document.querySelector('#titulo-busca');
titulo.textContent = 'Resultados para: ' + termo;

const linkSeguro = document.querySelector('#link-externo');
const destino = parametros.get('destino');
if (destino && destino.startsWith('https://')) {
  linkSeguro.href = destino;
} else {
  linkSeguro.removeAttribute('href');
}""",
"example2_explanation": "O termo da URL é exibido com textContent, então qualquer marcação nele vira texto visível e inofensivo. Para o link, conferimos o protocolo antes de atribuir href, bloqueando esquemas perigosos como javascript:. Dados vindos da URL merecem a mesma desconfiança que dados de formulário.",
"hands_on": [
"Crie uma página de comentários e renderize a lista do exemplo com textContent.",
"Confirme que a tentativa com img aparece como texto e nenhum alerta dispara.",
"Troque temporariamente para innerHTML num arquivo local e observe a diferença.",
"Leia um parâmetro q da URL e exiba com textContent, testando símbolos de tag.",
"Revise um código seu procurando innerHTML e classifique cada uso como seguro ou não.",
"Pesquise como uma CSP básica restringe scripts e anote uma política de exemplo."],
"exercise": "Escreva exibirMensagem(nome, mensagem) que crie um parágrafo com o nome em negrito e a mensagem como texto, usando apenas createElement e textContent. Teste com uma mensagem contendo uma tag script escrita por extenso e confirme que ela aparece literalmente.",
"solution_code": """function exibirMensagem(nome, mensagem) {
  const paragrafo = document.createElement('p');
  const destaque = document.createElement('strong');
  destaque.textContent = nome + ': ';
  const corpo = document.createElement('span');
  corpo.textContent = mensagem;
  paragrafo.append(destaque, corpo);
  document.querySelector('#mensagens').append(paragrafo);
}
exibirMensagem('Ana', '<script>alert(1)</' + 'script>');""",
"solution_explanation": "Nome e mensagem entram exclusivamente por textContent, então o navegador os trata como caracteres, não como marcação. O critério de acerto é ver a tag escrita na tela sem nenhum alerta. Note que a string foi montada em partes apenas para este exemplo não fechar blocos de script em páginas HTML.",
"challenge": "Audite uma página sua: liste todas as entradas de dados externos, onde são exibidas e qual defesa protege cada uma. Corrija pelo menos um uso desnecessário de innerHTML.",
"common_error": "Erro comum: achar que validar no front-end impede ataques, ou tentar filtrar tags perigosas com replace de script. Atacantes contornam filtros caseiros com outras tags e atributos, e ignoram seu JavaScript ao falar direto com o servidor. Diagnostique perguntando onde o dado é exibido e troque a exibição para textContent; valide de novo no back-end.",
"quiz": [
{"question": "Qual é a defesa principal contra XSS ao exibir comentários?", "answer": "Inserir o conteúdo como texto, com textContent.", "explanation": "Assim o navegador não interpreta o dado como marcação executável."},
{"question": "Por que validação só no cliente não basta?", "answer": "Porque requisições podem ser enviadas direto ao servidor.", "explanation": "Regras importantes precisam ser impostas no back-end."},
{"question": "Quando innerHTML é aceitável?", "answer": "Com marcação controlada por você, sem dados externos.", "explanation": "HTML de terceiros exige sanitização com biblioteca reconhecida."}],
"summary": "XSS nasce de tratar dados como código. Exibir com textContent, sanitizar HTML inevitável, validar também no servidor e somar CSP formam a defesa em profundidade. Toda entrada externa — formulário, URL ou API — deve ser tratada como não confiável até prova contrária.",
"next_bridge": "Na próxima aula, estado da interface organizará como os dados da tela mudam e como a exibição acompanha essas mudanças sem virar uma bagunça."
},
{
"number": 88,
"title": "Estado da interface",
"objective": "Ao final, você modelará o estado de uma interface num objeto único, atualizará a tela a partir dele com uma função de renderização e evitará dessincronia entre dados, DOM e ações do usuário.",
"explanation": [
"Estado é o conjunto de dados que descreve a interface num instante: itens da lista, filtro escolhido, página atual, carregando ou não, erro exibido. Bugs clássicos nascem quando esse estado fica espalhado — um pouco em variáveis, um pouco escondido em classes do DOM, um pouco no texto dos elementos — e as cópias discordam. A disciplina central é ter uma fonte única da verdade: um objeto de estado, e a tela como reflexo dele, nunca o contrário.",
"O padrão de trabalho tem três passos. Primeiro, eventos apenas atualizam o estado: clicar num filtro muda estado.filtro, digitar muda estado.busca. Segundo, uma função renderizar lê o estado e reconstrói as partes afetadas da tela. Terceiro, ninguém altera o DOM por fora desse caminho. Com isso, qualquer mudança passa pelo mesmo funil, depurar vira inspecionar um objeto e reproduzir um bug vira montar o estado que o causa.",
"Renderizar tudo a cada mudança é simples e suficiente para interfaces pequenas e médias, desde que a reconstrução seja eficiente e preserve foco e rolagem quando necessário. Em listas, reconstruir com createElement e textContent mantém segurança e clareza. Quando a tela cresce, pode-se renderizar por regiões: lista, contadores e mensagens em funções separadas, cada uma lendo o mesmo estado. O princípio não muda; só a granularidade do desenho.",
"Estado também inclui os momentos intermediários: carregando, vazio e erro são estados legítimos que merecem exibição própria, não telas em branco. Modele-os explicitamente, como estado.status igual a 'carregando', 'pronto' ou 'erro', e deixe renderizar decidir o que mostrar. Combinado com imutabilidade nas atualizações, esse desenho é exatamente a base conceitual de frameworks como React, que você entenderá muito melhor depois de praticá-lo com JavaScript puro."],
"code": """const estado = {
  filtro: 'todas',
  tarefas: [
    { id: 1, titulo: 'Estudar estado', feita: true },
    { id: 2, titulo: 'Praticar renderização', feita: false },
    { id: 3, titulo: 'Revisar filtros', feita: false }
  ]
};
const lista = document.querySelector('#lista');
const resumo = document.querySelector('#resumo');
function renderizar() {
  const visiveis = estado.tarefas.filter(tarefa => {
    if (estado.filtro === 'feitas') return tarefa.feita;
    if (estado.filtro === 'pendentes') return !tarefa.feita;
    return true;
  });
  lista.replaceChildren();
  for (const tarefa of visiveis) {
    const item = document.createElement('li');
    item.textContent = (tarefa.feita ? '✓ ' : '○ ') + tarefa.titulo;
    lista.append(item);
  }
  const pendentes = estado.tarefas.filter(t => !t.feita).length;
  resumo.textContent = pendentes + ' tarefa(s) pendente(s)';
}
document.querySelectorAll('[data-filtro]').forEach(botao => {
  botao.addEventListener('click', () => {
    estado.filtro = botao.dataset.filtro;
    renderizar();
  });
});
renderizar();""",
"code_explanation": [
"`const estado = { filtro, tarefas }` — fonte única da verdade da interface.",
"`function renderizar()` — desenha a tela inteira a partir do estado atual.",
"`estado.tarefas.filter(...)` — deriva a lista visível sem alterar os dados.",
"`lista.replaceChildren()` — limpa a lista antes de reconstruí-la do zero.",
"`estado.filtro = botao.dataset.filtro; renderizar();` — evento muda estado e redesenha."],
"example2_title": "Aplicando num painel com carregamento e erro",
"example2_context": "Um painel busca indicadores de uma API. Enquanto espera, mostra um aviso; se falhar, mostra erro com botão de tentar de novo; se der certo, mostra os números. Os três momentos vivem no estado.",
"code2": """const painel = { status: 'carregando', dados: null, erro: '' };
const area = document.querySelector('#painel');
function renderizarPainel() {
  area.replaceChildren();
  const mensagem = document.createElement('p');
  if (painel.status === 'carregando') {
    mensagem.textContent = 'Carregando indicadores...';
  } else if (painel.status === 'erro') {
    mensagem.textContent = 'Algo falhou: ' + painel.erro;
  } else {
    mensagem.textContent = 'Vendas de hoje: ' + painel.dados.vendas;
  }
  area.append(mensagem);
}
async function carregarPainel() {
  painel.status = 'carregando';
  renderizarPainel();
  try {
    const resposta = await fetch('/api/indicadores');
    if (!resposta.ok) throw new Error('HTTP ' + resposta.status);
    painel.dados = await resposta.json();
    painel.status = 'pronto';
  } catch (erro) {
    painel.status = 'erro';
    painel.erro = erro.message;
  }
  renderizarPainel();
}
carregarPainel();""",
"example2_explanation": "Cada transição muda painel.status e chama renderizarPainel, então a tela nunca fica num limbo sem explicação. Carregando, erro e pronto são tratados como estados de primeira classe. Esse desenho evita o clássico spinner eterno quando a requisição falha e ninguém avisa a interface.",
"hands_on": [
"Crie a página de tarefas com botões de filtro usando data-filtro e o código do exemplo.",
"Alterne os filtros e confirme que lista e resumo sempre concordam.",
"Adicione um botão que conclui a primeira pendente alterando só o estado.",
"Inspecione o objeto estado no console após cada ação e relacione com a tela.",
"Acrescente um estado de busca por texto combinado com o filtro atual.",
"Simule status de erro no painel e confira a mensagem exibida."],
"exercise": "Modele o estado de um contador com limite: valor, minimo e maximo. Botões de somar e subtrair atualizam o estado respeitando os limites, e renderizar mostra o valor e desabilita o botão que atingiu o limite.",
"solution_code": """const contador = { valor: 0, minimo: 0, maximo: 5 };
const exibicao = document.querySelector('#valor');
const botaoMais = document.querySelector('#mais');
const botaoMenos = document.querySelector('#menos');
function renderizarContador() {
  exibicao.textContent = String(contador.valor);
  botaoMais.disabled = contador.valor >= contador.maximo;
  botaoMenos.disabled = contador.valor <= contador.minimo;
}
botaoMais.addEventListener('click', () => {
  contador.valor = Math.min(contador.maximo, contador.valor + 1);
  renderizarContador();
});
botaoMenos.addEventListener('click', () => {
  contador.valor = Math.max(contador.minimo, contador.valor - 1);
  renderizarContador();
});
renderizarContador();""",
"solution_explanation": "Os botões só mexem em contador.valor, já limitado por Math.min e Math.max, e renderizarContador reflete valor e disponibilidade dos botões. O critério de acerto é nunca passar de 5 nem abaixo de 0, com os botões desabilitando nas pontas sem código espalhado pelos eventos.",
"challenge": "Adicione histórico ao estado das tarefas: cada ação guarda uma cópia do estado anterior e um botão Desfazer restaura a última, redesenhando a tela.",
"common_error": "Erro comum: alterar o DOM diretamente num evento e esquecer de atualizar o dado correspondente, fazendo filtro e tela discordarem. Diagnostique procurando alterações visuais fora da função de renderização. A correção é sempre o mesmo caminho: evento muda o estado, renderizar desenha; se a tela está errada, o estado está errado ou a renderização está incompleta.",
"quiz": [
{"question": "O que significa fonte única da verdade?", "answer": "Um único objeto de estado do qual a tela é derivada.", "explanation": "Cópias espalhadas no DOM e em variáveis geram dessincronia."},
{"question": "Qual o papel dos eventos nesse padrão?", "answer": "Atualizar o estado e chamar a renderização.", "explanation": "Eventos não devem desenhar a tela por conta própria."},
{"question": "Carregando e erro devem ser modelados como quê?", "answer": "Estados explícitos da interface.", "explanation": "Assim cada momento tem exibição própria e nada fica em branco."}],
"summary": "Estado bem modelado vive num objeto único, eventos apenas o atualizam e uma função de renderização reflete esse estado na tela. Carregando, vazio e erro são estados legítimos. Esse padrão elimina dessincronia e prepara o terreno para frameworks modernos.",
"next_bridge": "Na próxima aula, busca e filtros em tempo real aplicarão estado e renderização a um problema concreto de catálogo."
},
{
"number": 89,
"title": "Busca e filtros em tempo real",
"objective": "Ao final, você combinará campo de busca, filtros por categoria e ordenação sobre uma lista, com normalização de acentos, debounce e mensagens de resultado vazio, tudo guiado por estado.",
"explanation": [
"Busca em tempo real é a soma de três ideias que você já conhece: estado guardando termo e filtros, uma função que deriva os itens visíveis e renderização que desenha o resultado. O evento input atualiza o termo a cada tecla; a derivação filtra por texto e categoria e ordena conforme a escolha; a tela mostra a lista e a contagem. Separar derivação de desenho permite testar a lógica sem DOM e reutilizá-la quando os dados vêm de uma API.",
"Detalhes fazem a experiência. Normalizar texto removendo acentos e igualando maiúsculas faz acai encontrar açaí, como usuários esperam. Buscar em vários campos, como nome e categoria, amplia o acerto. Mostrar quantos resultados existem e uma mensagem amigável quando não há nenhum evita a sensação de página quebrada. E destacar o termo encontrado pode ajudar, desde que feito com nós de texto seguros, sem innerHTML com dados do usuário.",
"Desempenho pede debounce quando a busca dispara requisições ou filtra listas enormes: aguardar uma pausa curta na digitação antes de processar. Para listas locais pequenas, filtrar a cada tecla é instantâneo e mais responsivo. Também vale cancelar ou ignorar respostas antigas quando a busca é remota, para um resultado lento não sobrescrever um mais recente. A regra é medir antes de otimizar, mas conhecer as ferramentas.",
"Acessibilidade completa o recurso: o campo precisa de rótulo, a contagem de resultados deve ser anunciada com aria-live de forma educada e os filtros devem funcionar por teclado. Não mova o foco durante a digitação e preserve o termo ao trocar de categoria. Busca boa é aquela que responde rápido, perdoa acentos, explica quando não encontra nada e não exclui quem navega sem mouse."],
"code": """const produtos = [
  { nome: 'Açaí 500ml', categoria: 'gelados', preco: 18 },
  { nome: 'Pão de queijo', categoria: 'padaria', preco: 6 },
  { nome: 'Suco de acerola', categoria: 'bebidas', preco: 12 },
  { nome: 'Bolo de cenoura', categoria: 'padaria', preco: 22 }
];
const estadoBusca = { termo: '', categoria: 'todas', ordem: 'nome' };
function normalizar(texto) {
  return texto.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase();
}
function itensVisiveis() {
  const termo = normalizar(estadoBusca.termo.trim());
  const filtrados = produtos.filter(produto => {
    const combinaTexto = normalizar(produto.nome).includes(termo);
    const combinaCategoria =
      estadoBusca.categoria === 'todas' || produto.categoria === estadoBusca.categoria;
    return combinaTexto && combinaCategoria;
  });
  return filtrados.sort((a, b) =>
    estadoBusca.ordem === 'preco' ? a.preco - b.preco : a.nome.localeCompare(b.nome)
  );
}
console.log(itensVisiveis().map(p => p.nome));""",
"code_explanation": [
"`normalizar(texto)` — remove acentos e iguala maiúsculas para comparar textos.",
"`estadoBusca` — guarda termo, categoria e ordem como fonte única da verdade.",
"`produtos.filter(...)` — combina critério de texto e de categoria com &&.",
"`normalizar(produto.nome).includes(termo)` — busca parcial sem diferenciar acentos.",
"`.sort(...)` — ordena por preço ou nome conforme o estado, sobre a lista filtrada."],
"example2_title": "Aplicando na tela de um cardápio digital",
"example2_context": "Um restaurante quer que o cliente digite e veja o cardápio filtrar na hora, com botões de categoria e aviso quando nada combina. A renderização usa o estado e a derivação do exemplo anterior.",
"code2": """const campoBusca = document.querySelector('#busca');
const listaProdutos = document.querySelector('#produtos');
const contagem = document.querySelector('#contagem');
function renderizarProdutos() {
  const visiveis = itensVisiveis();
  listaProdutos.replaceChildren();
  if (visiveis.length === 0) {
    const vazio = document.createElement('li');
    vazio.textContent = 'Nenhum item combina com a busca. Tente outro termo.';
    listaProdutos.append(vazio);
  }
  for (const produto of visiveis) {
    const item = document.createElement('li');
    item.textContent = produto.nome + ' — R$ ' + produto.preco.toFixed(2);
    listaProdutos.append(item);
  }
  contagem.textContent = visiveis.length + ' item(ns) encontrado(s)';
}
let temporizador;
campoBusca.addEventListener('input', () => {
  clearTimeout(temporizador);
  temporizador = setTimeout(() => {
    estadoBusca.termo = campoBusca.value;
    renderizarProdutos();
  }, 150);
});
renderizarProdutos();""",
"example2_explanation": "O debounce de 150 milissegundos evita refiltrar a cada tecla em listas grandes, sem parecer lento. A mensagem de vazio e a contagem são parte da renderização, derivadas do mesmo resultado. Trocar categoria ou ordem segue o padrão: atualizar o estado e renderizar de novo.",
"hands_on": [
"Monte a página do cardápio com campo de busca, lista e contagem.",
"Digite acai sem acento e confirme que o açaí aparece nos resultados.",
"Adicione botões de categoria que atualizam estadoBusca.categoria e renderizam.",
"Acrescente um seletor de ordenação por nome e por menor preço.",
"Busque um termo inexistente e confira a mensagem de nenhum item.",
"Teste só com teclado: tabular até a busca, digitar e trocar filtros."],
"exercise": "Adicione ao estado um preço máximo controlado por um campo numérico. A derivação deve combinar termo, categoria e preço máximo, e a contagem deve refletir o resultado. Trate campo vazio como sem limite.",
"solution_code": """const estadoComPreco = { termo: '', categoria: 'todas', precoMaximo: null };
function filtrarComPreco(lista, estado) {
  const termo = normalizar(estado.termo.trim());
  return lista.filter(produto => {
    const combinaTexto = normalizar(produto.nome).includes(termo);
    const combinaCategoria =
      estado.categoria === 'todas' || produto.categoria === estado.categoria;
    const combinaPreco =
      estado.precoMaximo === null || produto.preco <= estado.precoMaximo;
    return combinaTexto && combinaCategoria && combinaPreco;
  });
}
console.log(filtrarComPreco(produtos, { ...estadoComPreco, precoMaximo: 15 })
  .map(p => p.nome));""",
"solution_explanation": "O terceiro critério entra no mesmo filter com &&, e null representa ausência de limite, evitando comparações com texto vazio. O critério de acerto é listar apenas itens até 15 reais quando o limite é aplicado e todos quando o campo está vazio, sem quebrar os filtros anteriores.",
"challenge": "Destaque o trecho encontrado no nome de cada produto usando nós de texto e um elemento mark criado com createElement, sem innerHTML.",
"common_error": "Erro comum: filtrar direto no evento e desenhar pedaços da tela em vários lugares, fazendo contagem e lista discordarem. Outro tropeço é comparar textos sem normalizar, e a busca por acai não encontrar açaí. Diagnostique separando derivação e renderização e testando a função de filtro isolada no console com termos acentuados.",
"quiz": [
{"question": "Por que normalizar acentos na busca?", "answer": "Para acai encontrar açaí, como o usuário espera.", "explanation": "A comparação passa a ignorar acentos e maiúsculas."},
{"question": "Quando o debounce é necessário?", "answer": "Quando buscar é caro, como requisições ou listas enormes.", "explanation": "Ele aguarda uma pausa na digitação antes de processar."},
{"question": "O que mostrar quando nenhum item combina?", "answer": "Mensagem clara de resultado vazio e contagem zero.", "explanation": "Tela em branco parece erro; explicação orienta o próximo passo."}],
"summary": "Busca em tempo real combina estado, derivação com filter e sort, normalização de acentos e renderização completa a cada mudança. Debounce protege buscas caras, e mensagens de vazio com contagem fecham a experiência. A lógica separada do DOM pode ser testada isoladamente.",
"next_bridge": "Na próxima aula, um formulário seguro completo juntará validação, acessibilidade, envio assíncrono e tratamento de erros do servidor."
},
{
"number": 90,
"title": "Formulário seguro completo",
"objective": "Ao final, você construirá um formulário com validação acessível no cliente, envio assíncrono com fetch, proteção contra envio duplicado, mensagens de erro do servidor e confirmação clara de sucesso.",
"explanation": [
"Um formulário completo é uma conversa: a pessoa preenche, o sistema confere, explica problemas sem apagar o que foi digitado, envia uma única vez e confirma o resultado. A validação no cliente serve à experiência — avisar cedo, perto do campo, em linguagem clara — enquanto a validação definitiva acontece no servidor, que pode recusar por regras que o navegador desconhece. Projetar os dois lados dessa conversa é o que separa um formulário amador de um profissional.",
"Acessibilidade estrutura o trabalho: cada campo com label associado, mensagens de erro ligadas por aria-describedby, aria-invalid nos campos com problema e foco levado ao primeiro erro ou a um resumo focável. Erros devem dizer como corrigir, não apenas que algo está inválido: informe o formato esperado de e-mail ou o tamanho mínimo da senha. Nunca dependa só de cor para indicar problema, e preserve os valores digitados após qualquer falha.",
"O envio usa submit com preventDefault, monta os dados, desabilita o botão e muda seu texto para indicar progresso, impedindo cliques duplicados que criariam registros repetidos. A resposta do servidor pode trazer erros por campo, que devem ser exibidos nos lugares certos, ou um erro geral, mostrado num aviso. Em sucesso, confirme o que aconteceu e ofereça o próximo passo; limpar o formulário só faz sentido depois dessa confirmação.",
"Segurança atravessa tudo: dados exibidos de volta usam textContent, senhas nunca são registradas em console nem guardadas em localStorage, e o transporte é HTTPS. O servidor deve limitar tentativas, validar tipos e tamanhos e responder sem vazar detalhes internos. No cliente, trate timeouts e falhas de rede como estados normais, com opção de tentar de novo sem redigitar. Formulário seguro é, no fundo, respeito pelo tempo e pelos dados de quem preenche."],
"code": """const formulario = document.querySelector('#cadastro');
const botaoEnviar = document.querySelector('#enviar');
const avisoGeral = document.querySelector('#aviso-geral');
function mostrarErro(idCampo, mensagem) {
  const campo = document.querySelector('#' + idCampo);
  const erro = document.querySelector('#erro-' + idCampo);
  campo.setAttribute('aria-invalid', mensagem ? 'true' : 'false');
  erro.textContent = mensagem;
}
function validar(dados) {
  const erros = {};
  if (dados.nome.trim().length < 2) erros.nome = 'Informe seu nome completo.';
  if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(dados.email)) {
    erros.email = 'Informe um e-mail válido, como nome@exemplo.com.';
  }
  if (dados.senha.length < 8) erros.senha = 'A senha precisa de pelo menos 8 caracteres.';
  return erros;
}
formulario.addEventListener('submit', async evento => {
  evento.preventDefault();
  const dados = {
    nome: document.querySelector('#nome').value,
    email: document.querySelector('#email').value.trim(),
    senha: document.querySelector('#senha').value
  };
  const erros = validar(dados);
  mostrarErro('nome', erros.nome || '');
  mostrarErro('email', erros.email || '');
  mostrarErro('senha', erros.senha || '');
  if (Object.keys(erros).length > 0) {
    document.querySelector('[aria-invalid="true"]').focus();
    return;
  }
  botaoEnviar.disabled = true;
  botaoEnviar.textContent = 'Enviando...';
  avisoGeral.textContent = '';
  try {
    const resposta = await fetch('/api/cadastro', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(dados)
    });
    if (!resposta.ok) throw new Error('O servidor recusou o cadastro. Confira os dados.');
    avisoGeral.textContent = 'Cadastro concluído. Bem-vinda!';
    formulario.reset();
  } catch (erro) {
    avisoGeral.textContent = erro.message + ' Seus dados foram mantidos.';
  } finally {
    botaoEnviar.disabled = false;
    botaoEnviar.textContent = 'Criar conta';
  }
});""",
"code_explanation": [
"`evento.preventDefault()` — impede o recarregamento e assume o envio via JavaScript.",
"`validar(dados)` — concentra as regras e devolve erros por campo.",
"`mostrarErro(...)` — escreve a mensagem e marca aria-invalid no campo.",
"`document.querySelector('[aria-invalid=\"true\"]').focus()` — leva o foco ao primeiro erro.",
"`botaoEnviar.disabled = true` — bloqueia envio duplicado durante a requisição.",
"`finally` — restaura o botão em sucesso ou falha, sem apagar os dados em erro."],
"example2_title": "Aplicando nos erros devolvidos pelo servidor",
"example2_context": "Mesmo com validação no cliente, o servidor pode recusar um e-mail já cadastrado. A resposta traz erros por campo, e a interface os exibe nos lugares certos sem perder o preenchimento.",
"code2": """async function enviarCadastro(dados) {
  const resposta = await fetch('/api/cadastro', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(dados)
  });
  const corpo = await resposta.json().catch(() => ({}));
  if (resposta.status === 422 && corpo.erros) {
    for (const [campo, mensagem] of Object.entries(corpo.erros)) {
      mostrarErro(campo, mensagem);
    }
    document.querySelector('[aria-invalid="true"]')?.focus();
    return false;
  }
  if (!resposta.ok) {
    throw new Error(corpo.mensagem || 'Falha inesperada. Tente de novo.');
  }
  return true;
}""",
"example2_explanation": "Erros de validação do servidor, geralmente com status 422, são mapeados campo a campo com a mesma função mostrarErro da validação local, mantendo uma única forma de apresentar problemas. Outros status viram erro geral. O foco vai ao primeiro campo inválido, e nada do que foi digitado se perde.",
"hands_on": [
"Monte o formulário com labels, campos de nome, e-mail e senha e áreas de erro.",
"Envie vazio e confira mensagens específicas, foco no primeiro erro e aria-invalid.",
"Corrija um campo por vez e veja apenas o erro dele desaparecer no novo envio.",
"Simule falha de rede desligando a conexão e confira a mensagem com dados mantidos.",
"Clique duas vezes rapidamente em enviar e confirme o bloqueio do botão.",
"Teste navegar e corrigir tudo apenas com teclado e leitor de tela, se possível."],
"exercise": "Adicione um campo de confirmação de senha com validação de igualdade e mensagem própria. A senha original não deve ser exibida de volta em nenhum aviso, e o erro deve sumir quando os dois campos coincidirem.",
"solution_code": """function validarConfirmacao(senha, confirmacao) {
  if (confirmacao.length === 0) return 'Repita a senha para confirmar.';
  if (senha !== confirmacao) return 'As senhas não coincidem. Confira e tente de novo.';
  return '';
}
const erro = validarConfirmacao(
  document.querySelector('#senha').value,
  document.querySelector('#confirmacao').value
);
mostrarErro('confirmacao', erro);""",
"solution_explanation": "A confirmação é comparada sem exibir nenhuma das senhas, e a mensagem orienta a correção sem revelar o conteúdo digitado. O critério de acerto é erro presente quando os campos diferem ou a confirmação está vazia, e ausência de erro quando coincidem, com foco e aria-invalid tratados por mostrarErro.",
"challenge": "Adicione um medidor de força da senha que reaja à digitação com texto descritivo, sem bloquear senhas longas e simples, e um botão mostrar/ocultar senha acessível por teclado.",
"common_error": "Erro comum: validar só no cliente e tratar a resposta do servidor como sempre sucesso, ou limpar o formulário após um erro de rede. Diagnostique testando os caminhos tristes: servidor recusando, rede caindo e clique duplo. A correção é tratar cada status, preservar os dados até a confirmação e desabilitar o botão durante o envio.",
"quiz": [
{"question": "Para que serve a validação no cliente se o servidor valida de novo?", "answer": "Para avisar cedo e melhorar a experiência; a definitiva é a do servidor.", "explanation": "O cliente orienta, mas não pode impor regras de segurança."},
{"question": "Por que desabilitar o botão durante o envio?", "answer": "Para impedir envios duplicados por cliques repetidos.", "explanation": "Registros duplicados são um efeito colateral comum e evitável."},
{"question": "O que fazer com os dados digitados após um erro?", "answer": "Mantê-los, para a pessoa corrigir sem redigitar tudo.", "explanation": "Apagar o formulário em erro desrespeita o tempo do usuário."}],
"summary": "Formulário completo valida com acessibilidade no cliente, envia uma única vez com fetch, exibe erros do servidor por campo e confirma o sucesso sem perder dados em falhas. Segurança inclui textContent, HTTPS e validação definitiva no back-end. Cada caminho triste merece tratamento próprio.",
"next_bridge": "Com essas bases, a próxima aula inicia os projetos: uma lista de tarefas completa, com estado, filtros e persistência."
},
{
"number": 91,
"title": "Projeto: lista de tarefas",
"objective": "Ao final, você terá uma lista de tarefas funcional com adicionar, concluir, excluir, filtrar e persistir no localStorage, organizada pelo padrão estado e renderização e segura contra XSS.",
"explanation": [
"Este projeto junta quase tudo que você estudou: estado único, renderização a partir dos dados, eventos com delegação, imutabilidade nas atualizações, persistência e exibição segura com textContent. A página precisa de um formulário com campo de texto, botões de filtro com data-filtro, uma lista vazia e um resumo. Todo o comportamento vive no JavaScript abaixo, que você pode colar num arquivo tarefas.js ligado à página.",
"A arquitetura é deliberadamente simples. O estado guarda as tarefas e o filtro atual. Funções de ação, como adicionar, alternar e remover, produzem um novo array de tarefas sem mutar o anterior, salvam no localStorage e chamam renderizar. A renderização reconstrói a lista a partir do estado, criando elementos com createElement. Como nenhum texto do usuário passa por innerHTML, uma tarefa chamada com tags aparece literalmente, sem executar nada.",
"A delegação de eventos evita ligar um ouvinte em cada botão da lista: um único ouvinte na lista descobre, pelo data-acao e data-id do botão clicado, o que fazer. Isso funciona também para itens criados depois, sem religar eventos a cada renderização. Os ids usam Date.now combinado com um contador para não colidirem em adições rápidas, e a carga inicial lê o localStorage com try/catch, porque dados guardados podem estar corrompidos ou em formato antigo.",
"Para evoluir o projeto, os próximos passos naturais são editar tarefa, prazos com destaque para atrasadas, arrastar para reordenar e sincronizar com uma API. Antes disso, teste os caminhos de borda: tarefa vazia, texto muito longo, recarregar a página, filtrar sem resultados e usar só o teclado. Um projeto pequeno e bem testado ensina mais que um grande cheio de buracos, e esta lista vira base reutilizável para favoritos, notas e carrinhos."],
"code": """const CHAVE = 'jlcode-tarefas';
const estado = { filtro: 'todas', tarefas: carregar() };
let contadorId = 0;
const formulario = document.querySelector('#form-tarefa');
const campo = document.querySelector('#nova-tarefa');
const lista = document.querySelector('#lista-tarefas');
const resumo = document.querySelector('#resumo-tarefas');
function carregar() {
  try {
    const bruto = localStorage.getItem(CHAVE);
    const dados = bruto ? JSON.parse(bruto) : [];
    return Array.isArray(dados) ? dados : [];
  } catch (erro) {
    return [];
  }
}
function salvar() {
  localStorage.setItem(CHAVE, JSON.stringify(estado.tarefas));
}
function novoId() {
  contadorId += 1;
  return Date.now() + '-' + contadorId;
}
function adicionar(titulo) {
  const texto = titulo.trim();
  if (!texto) return;
  estado.tarefas = [...estado.tarefas, { id: novoId(), titulo: texto, feita: false }];
  salvar();
  renderizar();
}
function alternar(id) {
  estado.tarefas = estado.tarefas.map(tarefa =>
    tarefa.id === id ? { ...tarefa, feita: !tarefa.feita } : tarefa
  );
  salvar();
  renderizar();
}
function remover(id) {
  estado.tarefas = estado.tarefas.filter(tarefa => tarefa.id !== id);
  salvar();
  renderizar();
}
function visiveis() {
  if (estado.filtro === 'feitas') return estado.tarefas.filter(t => t.feita);
  if (estado.filtro === 'pendentes') return estado.tarefas.filter(t => !t.feita);
  return estado.tarefas;
}
function renderizar() {
  lista.replaceChildren();
  const itens = visiveis();
  if (itens.length === 0) {
    const vazio = document.createElement('li');
    vazio.textContent = 'Nenhuma tarefa aqui. Adicione a primeira acima.';
    lista.append(vazio);
  }
  for (const tarefa of itens) {
    const item = document.createElement('li');
    const rotulo = document.createElement('span');
    rotulo.textContent = tarefa.titulo;
    if (tarefa.feita) rotulo.style.textDecoration = 'line-through';
    const botaoAlternar = document.createElement('button');
    botaoAlternar.type = 'button';
    botaoAlternar.textContent = tarefa.feita ? 'Reabrir' : 'Concluir';
    botaoAlternar.dataset.acao = 'alternar';
    botaoAlternar.dataset.id = tarefa.id;
    const botaoRemover = document.createElement('button');
    botaoRemover.type = 'button';
    botaoRemover.textContent = 'Excluir';
    botaoRemover.dataset.acao = 'remover';
    botaoRemover.dataset.id = tarefa.id;
    item.append(rotulo, botaoAlternar, botaoRemover);
    lista.append(item);
  }
  const pendentes = estado.tarefas.filter(t => !t.feita).length;
  resumo.textContent = pendentes + ' pendente(s) de ' + estado.tarefas.length + ' tarefa(s)';
}
formulario.addEventListener('submit', evento => {
  evento.preventDefault();
  adicionar(campo.value);
  campo.value = '';
  campo.focus();
});
lista.addEventListener('click', evento => {
  const botao = evento.target.closest('button[data-acao]');
  if (!botao) return;
  if (botao.dataset.acao === 'alternar') alternar(botao.dataset.id);
  if (botao.dataset.acao === 'remover') remover(botao.dataset.id);
});
document.querySelectorAll('[data-filtro]').forEach(botao => {
  botao.addEventListener('click', () => {
    estado.filtro = botao.dataset.filtro;
    renderizar();
  });
});
renderizar();""",
"code_explanation": [
"`carregar()` — lê o localStorage com try/catch e valida que o resultado é um array.",
"`adicionar`, `alternar` e `remover` — atualizam o estado com imutabilidade e salvam.",
"`renderizar()` — reconstrói a lista e o resumo somente a partir do estado.",
"`rotulo.textContent = tarefa.titulo` — exibe o texto do usuário sem risco de XSS.",
"`lista.addEventListener('click', ...)` — delegação: um ouvinte atende todos os botões.",
"`evento.target.closest('button[data-acao]')` — encontra o botão clicado e sua ação."],
"example2_title": "Aplicando como lista de compras da semana",
"example2_context": "A mesma estrutura serve para a lista de compras: itens com quantidade, marcar o que já foi para o carrinho e filtrar o que falta. Mudam os rótulos e um campo a mais; a arquitetura permanece.",
"code2": """const compras = [
  { id: '1', nome: 'Arroz', quantidade: 2, comprado: false },
  { id: '2', nome: 'Feijão', quantidade: 1, comprado: true },
  { id: '3', nome: 'Café', quantidade: 1, comprado: false }
];
function faltando(itens) {
  return itens.filter(item => !item.comprado);
}
function marcarComprado(itens, id) {
  return itens.map(item =>
    item.id === id ? { ...item, comprado: true } : item
  );
}
const atualizada = marcarComprado(compras, '1');
console.log(faltando(atualizada).map(i => i.nome)); // ['Café']
console.log(compras[0].comprado); // false, original intacto""",
"example2_explanation": "As funções puras faltando e marcarComprado são o coração reutilizável do projeto, separadas do DOM. Testá-las no console, como aqui, confirma a lógica antes de ligar na tela. Trocar tarefa por item de compra mostra que o padrão estado, ação imutável e renderização serve para muitas interfaces de lista.",
"hands_on": [
"Crie tarefas.html com formulário, campo, botões de filtro, lista e resumo com os ids do código.",
"Crie tarefas.js com o código completo e ligue-o ao fim do corpo da página.",
"Adicione três tarefas, conclua uma e recarregue para confirmar a persistência.",
"Teste os filtros de feitas e pendentes e a mensagem de lista vazia.",
"Adicione uma tarefa com texto de tag HTML e confirme que aparece literalmente.",
"Use apenas o teclado para adicionar, concluir e excluir uma tarefa."],
"exercise": "Adicione um botão Limpar concluídas que remova todas as tarefas feitas de uma vez, atualizando estado, localStorage e tela pelo mesmo caminho das outras ações. O botão deve ficar desabilitado quando não houver concluídas.",
"solution_code": """const botaoLimpar = document.querySelector('#limpar-concluidas');
function limparConcluidas() {
  estado.tarefas = estado.tarefas.filter(tarefa => !tarefa.feita);
  salvar();
  renderizar();
}
botaoLimpar.addEventListener('click', limparConcluidas);
// Dentro de renderizar(), após atualizar o resumo:
function atualizarBotaoLimpar() {
  botaoLimpar.disabled = !estado.tarefas.some(tarefa => tarefa.feita);
}""",
"solution_explanation": "Limpar concluídas é só mais uma ação imutável sobre o estado, seguida de salvar e renderizar, como as demais. O estado do botão é derivado dos dados em atualizarBotaoLimpar, chamado dentro da renderização. O critério de acerto é remover apenas as feitas, persistir após recarregar e desabilitar o botão quando não houver concluídas.",
"challenge": "Adicione edição inline: um botão Editar transforma o título num campo preenchido, Enter salva, Esc cancela, tudo sem perder o foco de forma confusa para quem usa teclado.",
"common_error": "Erro comum: religar eventos em cada item após renderizar, acumulando ouvintes duplicados, ou salvar no localStorage um formato e ler outro. Diagnostique contando quantas vezes a ação dispara e inspecionando o JSON guardado. A delegação num ouvinte único e a validação na carga resolvem os dois problemas.",
"quiz": [
{"question": "Por que usar delegação de eventos na lista?", "answer": "Um ouvinte atende itens atuais e futuros, sem religar a cada renderização.", "explanation": "O botão clicado é identificado por data-acao e data-id."},
{"question": "O que garante que a lista sobrevive ao recarregar?", "answer": "Salvar o estado no localStorage a cada ação e carregá-lo no início.", "explanation": "A carga usa try/catch para dados corrompidos não quebrarem a página."},
{"question": "Como o projeto evita XSS nos títulos?", "answer": "Exibindo com textContent, nunca com innerHTML.", "explanation": "Tags digitadas pelo usuário aparecem como texto literal."}],
"summary": "A lista de tarefas combina estado único, ações imutáveis, renderização completa, delegação de eventos, persistência com localStorage e exibição segura. É um projeto pequeno que exercita a arquitetura usada em interfaces reais de lista.",
"next_bridge": "No próximo projeto, um catálogo com busca e filtros aplicará a mesma arquitetura a produtos, categorias e ordenação."
},
{
"number": 92,
"title": "Projeto: catálogo com busca e filtros",
"objective": "Ao final, você terá um catálogo funcional com busca normalizada, filtro por categoria, ordenação, contagem de resultados e estado refletido na URL para compartilhar a busca.",
"explanation": [
"O catálogo é a evolução natural da busca em tempo real: produtos em cartões, campo de busca, seletor de categoria, ordenação por preço ou nome e contagem de resultados. A página precisa de campo #busca, seletores #categoria e #ordem, uma grade #grade e um parágrafo #contagem com aria-live. O JavaScript abaixo cuida de estado, derivação e renderização, criando cartões com createElement e textContent.",
"Refletir o estado na URL com URLSearchParams e history.replaceState permite compartilhar um link já filtrado e sobreviver ao recarregar sem perder a busca. Ao abrir, lemos os parâmetros e inicializamos estado e controles a partir deles. Esse cuidado transforma um filtro local num recurso de verdade, como nas lojas reais, onde voltar e compartilhar precisam funcionar. Use replaceState durante a digitação para não encher o histórico a cada tecla.",
"A derivação combina critérios com && e ordena uma cópia, nunca o array original, para não embaralhar a fonte dos dados. Preços são formatados com Intl.NumberFormat em reais, em vez de montar texto na mão. A normalização de acentos reaproveita a técnica da aula de busca. Cada cartão mostra nome, categoria e preço; imagens, quando existirem, devem ter texto alternativo e carregamento preguiçoso.",
"Para crescer, o catálogo pode buscar produtos de uma API mantendo a mesma derivação no cliente, ou enviar os filtros ao servidor quando o acervo é grande. Paginação, faixa de preço e favoritos entram como novos campos do estado. O importante é que cada recurso novo siga o mesmo caminho: evento atualiza estado, derivação calcula, renderização desenha, URL reflete. Arquitetura consistente é o que mantém o projeto compreensível ao crescer."],
"code": """const produtos = [
  { id: 1, nome: 'Teclado mecânico', categoria: 'periféricos', preco: 349 },
  { id: 2, nome: 'Mouse sem fio', categoria: 'periféricos', preco: 149 },
  { id: 3, nome: 'Cadeira ergonômica', categoria: 'móveis', preco: 1299 },
  { id: 4, nome: 'Monitor 27 polegadas', categoria: 'telas', preco: 1599 },
  { id: 5, nome: 'Suporte para notebook', categoria: 'móveis', preco: 189 },
  { id: 6, nome: 'Webcam Full HD', categoria: 'periféricos', preco: 279 }
];
const formatoPreco = new Intl.NumberFormat('pt-BR', {
  style: 'currency', currency: 'BRL'
});
const estado = { termo: '', categoria: 'todas', ordem: 'nome' };
const campoBusca = document.querySelector('#busca');
const seletorCategoria = document.querySelector('#categoria');
const seletorOrdem = document.querySelector('#ordem');
const grade = document.querySelector('#grade');
const contagem = document.querySelector('#contagem');
function normalizar(texto) {
  return texto.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase();
}
function visiveis() {
  const termo = normalizar(estado.termo.trim());
  const filtrados = produtos.filter(produto => {
    const combinaTexto = normalizar(produto.nome).includes(termo);
    const combinaCategoria =
      estado.categoria === 'todas' || produto.categoria === estado.categoria;
    return combinaTexto && combinaCategoria;
  });
  const ordenados = [...filtrados];
  if (estado.ordem === 'menor-preco') ordenados.sort((a, b) => a.preco - b.preco);
  else if (estado.ordem === 'maior-preco') ordenados.sort((a, b) => b.preco - a.preco);
  else ordenados.sort((a, b) => a.nome.localeCompare(b.nome, 'pt-BR'));
  return ordenados;
}
function sincronizarUrl() {
  const parametros = new URLSearchParams();
  if (estado.termo) parametros.set('q', estado.termo);
  if (estado.categoria !== 'todas') parametros.set('categoria', estado.categoria);
  if (estado.ordem !== 'nome') parametros.set('ordem', estado.ordem);
  const consulta = parametros.toString();
  history.replaceState(null, '', consulta ? '?' + consulta : location.pathname);
}
function renderizar() {
  const itens = visiveis();
  grade.replaceChildren();
  if (itens.length === 0) {
    const vazio = document.createElement('p');
    vazio.textContent = 'Nenhum produto combina com os filtros. Limpe a busca para ver tudo.';
    grade.append(vazio);
  }
  for (const produto of itens) {
    const cartao = document.createElement('article');
    const titulo = document.createElement('h3');
    titulo.textContent = produto.nome;
    const categoria = document.createElement('p');
    categoria.textContent = produto.categoria;
    const preco = document.createElement('p');
    preco.textContent = formatoPreco.format(produto.preco);
    cartao.append(titulo, categoria, preco);
    grade.append(cartao);
  }
  contagem.textContent = itens.length + ' produto(s) encontrado(s)';
  sincronizarUrl();
}
function lerUrl() {
  const parametros = new URLSearchParams(location.search);
  estado.termo = parametros.get('q') || '';
  estado.categoria = parametros.get('categoria') || 'todas';
  estado.ordem = parametros.get('ordem') || 'nome';
  campoBusca.value = estado.termo;
  seletorCategoria.value = estado.categoria;
  seletorOrdem.value = estado.ordem;
}
let temporizador;
campoBusca.addEventListener('input', () => {
  clearTimeout(temporizador);
  temporizador = setTimeout(() => {
    estado.termo = campoBusca.value;
    renderizar();
  }, 150);
});
seletorCategoria.addEventListener('change', () => {
  estado.categoria = seletorCategoria.value;
  renderizar();
});
seletorOrdem.addEventListener('change', () => {
  estado.ordem = seletorOrdem.value;
  renderizar();
});
lerUrl();
renderizar();""",
"code_explanation": [
"`Intl.NumberFormat('pt-BR', ...)` — formata preços em reais com padrão brasileiro.",
"`visiveis()` — deriva os produtos combinando termo, categoria e ordenação.",
"`const ordenados = [...filtrados]` — ordena uma cópia, preservando a fonte.",
"`sincronizarUrl()` — reflete o estado na URL sem recarregar nem poluir o histórico.",
"`lerUrl()` — inicializa estado e controles a partir de um link compartilhado.",
"`renderizar()` — desenha cartões com textContent e atualiza a contagem acessível."],
"example2_title": "Aplicando num catálogo de cursos",
"example2_context": "A mesma derivação filtra cursos por título e nível, ordenando por duração. Trocar produtos por cursos mostra que a lógica de busca não depende do domínio, só da forma dos dados.",
"code2": """const cursos = [
  { titulo: 'JavaScript do zero', nivel: 'iniciante', horas: 12 },
  { titulo: 'CSS moderno', nivel: 'intermediário', horas: 8 },
  { titulo: 'HTML semântico', nivel: 'iniciante', horas: 6 }
];
function filtrarCursos(lista, termo, nivel) {
  const busca = normalizar(termo.trim());
  return lista
    .filter(curso =>
      normalizar(curso.titulo).includes(busca) &&
      (nivel === 'todos' || curso.nivel === nivel))
    .sort((a, b) => a.horas - b.horas);
}
console.log(filtrarCursos(cursos, '', 'iniciante').map(c => c.titulo));""",
"example2_explanation": "A função filtrarCursos é pura: recebe lista e critérios e devolve o resultado ordenado, sem tocar no DOM. É esse núcleo testável que o catálogo de produtos usa dentro de visiveis. Separar derivação de renderização permite reaproveitar a lógica em telas diferentes.",
"hands_on": [
"Crie a página com busca, seletores de categoria e ordem, grade e contagem.",
"Preencha as opções de categoria com os valores usados nos produtos.",
"Busque por ergonomica sem acento e confirme que a cadeira aparece.",
"Filtre por móveis, ordene por menor preço e copie a URL para outra aba.",
"Recarregue a página e confirme que filtros e busca são restaurados da URL.",
"Busque algo inexistente e confira a mensagem de nenhum produto."],
"exercise": "Adicione um filtro de preço máximo com campo numérico, refletido também na URL como precoMax. Campo vazio significa sem limite, e a contagem deve acompanhar o resultado combinado.",
"solution_code": """// No estado: precoMaximo: null
// Em visiveis(), dentro do filter:
function combinaPreco(produto, precoMaximo) {
  return precoMaximo === null || produto.preco <= precoMaximo;
}
// No evento do campo:
const campoPreco = document.querySelector('#preco-maximo');
campoPreco.addEventListener('input', () => {
  const valor = campoPreco.value.trim();
  estado.precoMaximo = valor === '' ? null : Number(valor);
  renderizar();
});""",
"solution_explanation": "O preço máximo entra como mais um critério com && na derivação e como parâmetro precoMax na sincronização da URL, seguindo o mesmo padrão dos outros filtros. O critério de acerto é combinar busca, categoria e limite ao mesmo tempo, com campo vazio removendo o limite sem quebrar os demais filtros.",
"challenge": "Adicione favoritos com um Set de ids, botão em cada cartão e um filtro Somente favoritos, persistindo os favoritos no localStorage.",
"common_error": "Erro comum: ordenar o array original de produtos e perder a ordem de referência, ou atualizar a URL com pushState a cada tecla e quebrar o botão voltar. Diagnostique conferindo se sort atua sobre cópia e se a digitação usa replaceState. Outro tropeço é inicializar controles sem ler a URL, dessincronizando link e tela.",
"quiz": [
{"question": "Por que ordenar uma cópia da lista filtrada?", "answer": "Para não alterar a ordem da fonte original de dados.", "explanation": "Sort muta o array sobre o qual é chamado."},
{"question": "Para que serve refletir filtros na URL?", "answer": "Permitir compartilhar e recarregar mantendo a mesma busca.", "explanation": "O link passa a descrever o estado da tela."},
{"question": "Como formatar preços em reais corretamente?", "answer": "Com Intl.NumberFormat em pt-BR e moeda BRL.", "explanation": "Ele cuida de símbolo, separadores e casas decimais."}],
"summary": "O catálogo combina busca normalizada, categoria, ordenação sobre cópia, contagem acessível e estado refletido na URL com replaceState. A derivação pura separada da renderização mantém a lógica testável e reutilizável em outros domínios.",
"next_bridge": "No próximo projeto, os dados virão de uma API pública, com estados de carregamento, erro e nova tentativa."
},
{
"number": 93,
"title": "Projeto: consumindo uma API pública",
"objective": "Ao final, você consumirá uma API pública com fetch e async/await, tratará carregamento, erros HTTP e de rede, cancelará buscas antigas e exibirá os dados com segurança.",
"explanation": [
"Consumir uma API pública é onde assincronia encontra a interface de verdade. O projeto busca usuários fictícios numa API de demonstração e exibe cartões com nome, e-mail e cidade, com campo para filtrar pelo nome no cliente. A página precisa de um botão ou busca que dispare a carga, uma área de resultados e um aviso de status. O código abaixo usa JSONPlaceholder, um serviço público feito para testes, sem chave de acesso.",
"O estado guarda status, dados e erro, como no painel da aula de estado. Ao carregar, mostramos o andamento; em sucesso, os cartões; em falha, mensagem com botão de tentar de novo. Erros HTTP não lançam exceção sozinhos no fetch: é preciso conferir resposta.ok e transformar status de erro em exceção própria. Falhas de rede, por outro lado, rejeitam a Promise e caem no catch. Tratar os dois caminhos é obrigatório.",
"Quando buscas podem se sobrepor, um AbortController cancela a requisição anterior para que uma resposta lenta e antiga não sobrescreva a mais recente. Também validamos o formato recebido antes de confiar: se a API mudar e devolver outra estrutura, a interface mostra erro em vez de quebrar no meio da renderização. Dados externos são exibidos com textContent, porque nem API conhecida merece confiança cega na hora de desenhar a tela.",
"Para evoluir, acrescente paginação pedida ao servidor, cache simples com Map para repetir buscas instantaneamente e um tempo limite com AbortSignal.timeout quando suportado. Registre no console apenas informações de depuração sem dados pessoais. E lembre que APIs públicas têm limites de uso: debounce na digitação e cache respeitam o serviço e melhoram a experiência ao mesmo tempo."],
"code": """const estado = { status: 'ocioso', usuarios: [], erro: '', termo: '' };
const area = document.querySelector('#resultados');
const aviso = document.querySelector('#aviso');
const campoBusca = document.querySelector('#busca-usuario');
const botaoRecarregar = document.querySelector('#recarregar');
let controladorAtual = null;
function renderizar() {
  area.replaceChildren();
  if (estado.status === 'carregando') {
    aviso.textContent = 'Carregando usuários...';
    return;
  }
  if (estado.status === 'erro') {
    aviso.textContent = 'Não foi possível carregar: ' + estado.erro;
    return;
  }
  const termo = estado.termo.trim().toLowerCase();
  const visiveis = estado.usuarios.filter(usuario =>
    usuario.nome.toLowerCase().includes(termo)
  );
  aviso.textContent = visiveis.length + ' usuário(s) encontrado(s)';
  for (const usuario of visiveis) {
    const cartao = document.createElement('article');
    const titulo = document.createElement('h3');
    titulo.textContent = usuario.nome;
    const detalhes = document.createElement('p');
    detalhes.textContent = usuario.email + ' — ' + usuario.cidade;
    cartao.append(titulo, detalhes);
    area.append(cartao);
  }
}
async function carregarUsuarios() {
  if (controladorAtual) controladorAtual.abort();
  controladorAtual = new AbortController();
  estado.status = 'carregando';
  estado.erro = '';
  renderizar();
  try {
    const resposta = await fetch('https://jsonplaceholder.typicode.com/users', {
      signal: controladorAtual.signal
    });
    if (!resposta.ok) throw new Error('HTTP ' + resposta.status);
    const dados = await resposta.json();
    if (!Array.isArray(dados)) throw new Error('Resposta em formato inesperado');
    estado.usuarios = dados.map(usuario => ({
      id: usuario.id,
      nome: String(usuario.name || 'Sem nome'),
      email: String(usuario.email || ''),
      cidade: String(usuario.address?.city || 'Cidade não informada')
    }));
    estado.status = 'pronto';
  } catch (erro) {
    if (erro.name === 'AbortError') return;
    estado.status = 'erro';
    estado.erro = erro.message;
  }
  renderizar();
}
campoBusca.addEventListener('input', () => {
  estado.termo = campoBusca.value;
  if (estado.status === 'pronto') renderizar();
});
botaoRecarregar.addEventListener('click', carregarUsuarios);
carregarUsuarios();""",
"code_explanation": [
"`estado.status` — separa carregando, erro e pronto como estados da interface.",
"`controladorAtual.abort()` — cancela a busca anterior antes de iniciar outra.",
"`if (!resposta.ok) throw ...` — transforma erro HTTP em exceção tratável.",
"`Array.isArray(dados)` — valida o formato antes de confiar na resposta.",
"`dados.map(...)` — traduz a API para o formato interno, com valores padrão seguros.",
"`erro.name === 'AbortError'` — cancelamento intencional não vira mensagem de erro."],
"example2_title": "Aplicando numa busca de CEP",
"example2_context": "Um formulário de endereço consulta o CEP numa API pública e preenche rua, bairro e cidade. A resposta pode indicar CEP inexistente mesmo com status de sucesso, exigindo leitura do corpo.",
"code2": """async function buscarCep(cepBruto) {
  const cep = cepBruto.replace(/\\D/g, '');
  if (cep.length !== 8) throw new Error('CEP precisa de 8 dígitos.');
  const resposta = await fetch('https://viacep.com.br/ws/' + cep + '/json/');
  if (!resposta.ok) throw new Error('HTTP ' + resposta.status);
  const dados = await resposta.json();
  if (dados.erro) throw new Error('CEP não encontrado.');
  return {
    logradouro: dados.logradouro || '',
    bairro: dados.bairro || '',
    cidade: dados.localidade || '',
    uf: dados.uf || ''
  };
}
buscarCep('01310-100')
  .then(endereco => console.log(endereco))
  .catch(erro => console.warn(erro.message));""",
"example2_explanation": "A função limpa a entrada com regex, valida o tamanho antes de gastar uma requisição e trata o campo erro do corpo, porque essa API responde sucesso mesmo para CEP inexistente. Devolver um objeto traduzido isola o restante do sistema do formato externo, facilitando trocar de provedor depois.",
"hands_on": [
"Crie a página com busca, botão de recarregar, aviso e área de resultados.",
"Carregue os usuários e filtre pelo nome digitando parte dele.",
"Desligue a rede nas ferramentas do navegador e recarregue para ver o erro.",
"Religue a rede, use o botão de recarregar e confirme a recuperação.",
"Clique em recarregar várias vezes seguidas e observe o cancelamento sem duplicar cartões.",
"Teste a busca de CEP com um código válido e outro inexistente."],
"exercise": "Adicione um cache com Map: se os usuários já foram carregados uma vez, o botão de recarregar deve reaproveitar os dados sem nova requisição, mostrando um aviso de que vieram do cache. Um botão separado força a atualização.",
"solution_code": """const cache = new Map();
async function carregarComCache(forcar = false) {
  if (!forcar && cache.has('usuarios')) {
    estado.usuarios = cache.get('usuarios');
    estado.status = 'pronto';
    renderizar();
    aviso.textContent += ' (dados do cache)';
    return;
  }
  await carregarUsuarios();
  if (estado.status === 'pronto') cache.set('usuarios', estado.usuarios);
}""",
"solution_explanation": "O cache guarda a lista já traduzida e o caminho rápido evita a rede, enquanto forcar permite atualizar quando necessário. O critério de acerto é a segunda carga ser instantânea com aviso de cache e a atualização forçada buscar dados novos. Em produção, defina também um prazo de validade para o cache.",
"challenge": "Adicione tempo limite de cinco segundos à requisição combinando AbortController com setTimeout, e diferencie na mensagem erro de rede, erro HTTP e tempo esgotado.",
"common_error": "Erro comum: esquecer de conferir resposta.ok e tentar desenhar uma página de erro como se fosse dado, ou tratar cancelamento como falha para o usuário. Diagnostique registrando status e corpo nas respostas inesperadas e separando AbortError dos demais erros no catch.",
"quiz": [
{"question": "Fetch lança exceção automaticamente em erro HTTP 404?", "answer": "Não; é preciso conferir resposta.ok.", "explanation": "A Promise só rejeita em falha de rede ou cancelamento."},
{"question": "Para que serve o AbortController numa busca?", "answer": "Cancelar a requisição anterior para ela não sobrescrever a nova.", "explanation": "Isso evita resultados antigos chegando depois dos recentes."},
{"question": "Por que traduzir a resposta da API para um formato interno?", "answer": "Para isolar a interface de mudanças e campos ausentes da API.", "explanation": "Valores padrão e nomes próprios deixam a renderização previsível."}],
"summary": "Consumir API exige estado com carregando, erro e pronto, conferência de resposta.ok, validação do formato, cancelamento de buscas antigas e exibição segura. Traduzir os dados para um formato interno protege a interface de mudanças externas.",
"next_bridge": "No próximo projeto, um carrinho de compras somará itens, quantidades e total com formatação monetária e persistência."
},
{
"number": 94,
"title": "Projeto: carrinho de compras simples",
"objective": "Ao final, você terá um carrinho funcional com adicionar produtos, ajustar quantidades, remover itens, calcular subtotal e frete, formatar valores e persistir entre visitas.",
"explanation": [
"O carrinho é o projeto que amarra catálogo, estado e dinheiro. A página mostra produtos com botão de adicionar e, ao lado, o carrinho com itens, quantidades, subtotal, frete e total. O estado guarda apenas id e quantidade de cada item; nome e preço vêm do catálogo, evitando divergência se um preço mudar. Essa separação entre referência e dado completo é uma lição de modelagem que vale para qualquer sistema.",
"Dinheiro pede cuidado: valores em reais com centavos devem ser calculados em centavos inteiros para fugir dos erros de ponto flutuante, como 0.1 mais 0.2 não dar exatamente 0.3. Guardamos preços em centavos no catálogo e formatamos só na exibição, dividindo por cem para o Intl.NumberFormat. Totais são derivados com reduce a cada renderização, nunca guardados como número solto que pode dessincronizar dos itens.",
"As ações seguem o padrão conhecido: adicionar soma quantidade se o item já existe ou cria a entrada; aumentar e diminuir ajustam com limite mínimo, removendo ao chegar a zero conforme a regra escolhida; remover exclui a entrada. Tudo com atualizações imutáveis, salvando no localStorage e renderizando. Frete grátis acima de um valor é uma regra derivada do subtotal, exibida com quanto falta para alcançá-la, um incentivo comum em lojas reais.",
"Um carrinho de verdade também conversa com o servidor: preços e estoque são confirmados no fechamento, porque o cliente pode ter dados velhos ou adulterados. Aqui, o fechamento é simulado com um resumo e limpeza do carrinho após a confirmação. Teste adicionar o mesmo produto duas vezes, zerar quantidades, recarregar a página e conferir os centavos em valores quebrados antes de considerar o projeto pronto."],
"code": """const catalogo = [
  { id: 'teclado', nome: 'Teclado mecânico', precoCentavos: 34900 },
  { id: 'mouse', nome: 'Mouse sem fio', precoCentavos: 14990 },
  { id: 'webcam', nome: 'Webcam Full HD', precoCentavos: 27950 }
];
const CHAVE = 'jlcode-carrinho';
const estado = { itens: carregarItens() };
const formato = new Intl.NumberFormat('pt-BR', { style: 'currency', currency: 'BRL' });
const listaProdutos = document.querySelector('#produtos');
const listaCarrinho = document.querySelector('#carrinho');
const resumo = document.querySelector('#resumo-carrinho');
function formatar(centavos) {
  return formato.format(centavos / 100);
}
function carregarItens() {
  try {
    const dados = JSON.parse(localStorage.getItem(CHAVE) || '[]');
    return Array.isArray(dados)
      ? dados.filter(item => catalogo.some(p => p.id === item.id) && item.quantidade > 0)
      : [];
  } catch (erro) {
    return [];
  }
}
function salvar() {
  localStorage.setItem(CHAVE, JSON.stringify(estado.itens));
}
function adicionar(id) {
  const existente = estado.itens.find(item => item.id === id);
  estado.itens = existente
    ? estado.itens.map(item =>
        item.id === id ? { ...item, quantidade: item.quantidade + 1 } : item)
    : [...estado.itens, { id: id, quantidade: 1 }];
  salvar();
  renderizar();
}
function alterarQuantidade(id, delta) {
  estado.itens = estado.itens
    .map(item => item.id === id ? { ...item, quantidade: item.quantidade + delta } : item)
    .filter(item => item.quantidade > 0);
  salvar();
  renderizar();
}
function remover(id) {
  estado.itens = estado.itens.filter(item => item.id !== id);
  salvar();
  renderizar();
}
function detalhar() {
  return estado.itens.map(item => {
    const produto = catalogo.find(p => p.id === item.id);
    return { ...produto, quantidade: item.quantidade,
      subtotal: produto.precoCentavos * item.quantidade };
  });
}
function renderizar() {
  listaProdutos.replaceChildren();
  for (const produto of catalogo) {
    const linha = document.createElement('li');
    const texto = document.createElement('span');
    texto.textContent = produto.nome + ' — ' + formatar(produto.precoCentavos);
    const botao = document.createElement('button');
    botao.type = 'button';
    botao.textContent = 'Adicionar';
    botao.dataset.adicionar = produto.id;
    linha.append(texto, botao);
    listaProdutos.append(linha);
  }
  const detalhes = detalhar();
  listaCarrinho.replaceChildren();
  if (detalhes.length === 0) {
    const vazio = document.createElement('li');
    vazio.textContent = 'Seu carrinho está vazio.';
    listaCarrinho.append(vazio);
  }
  for (const item of detalhes) {
    const linha = document.createElement('li');
    const texto = document.createElement('span');
    texto.textContent = item.nome + ' x' + item.quantidade + ' — ' + formatar(item.subtotal);
    const menos = document.createElement('button');
    menos.type = 'button';
    menos.textContent = '-';
    menos.dataset.diminuir = item.id;
    const mais = document.createElement('button');
    mais.type = 'button';
    mais.textContent = '+';
    mais.dataset.aumentar = item.id;
    const excluir = document.createElement('button');
    excluir.type = 'button';
    excluir.textContent = 'Remover';
    excluir.dataset.remover = item.id;
    linha.append(texto, menos, mais, excluir);
    listaCarrinho.append(linha);
  }
  const subtotal = detalhes.reduce((soma, item) => soma + item.subtotal, 0);
  const frete = subtotal === 0 || subtotal >= 30000 ? 0 : 1990;
  resumo.replaceChildren();
  const linhas = [
    'Subtotal: ' + formatar(subtotal),
    frete === 0 && subtotal > 0
      ? 'Frete: grátis'
      : 'Frete: ' + formatar(frete) + ' (grátis acima de ' + formatar(30000) + ')',
    'Total: ' + formatar(subtotal + frete)
  ];
  for (const textoLinha of linhas) {
    const paragrafo = document.createElement('p');
    paragrafo.textContent = textoLinha;
    resumo.append(paragrafo);
  }
}
document.addEventListener('click', evento => {
  const botao = evento.target.closest('button');
  if (!botao) return;
  if (botao.dataset.adicionar) adicionar(botao.dataset.adicionar);
  if (botao.dataset.aumentar) alterarQuantidade(botao.dataset.aumentar, 1);
  if (botao.dataset.diminuir) alterarQuantidade(botao.dataset.diminuir, -1);
  if (botao.dataset.remover) remover(botao.dataset.remover);
});
renderizar();""",
"code_explanation": [
"`precoCentavos` — preços em centavos inteiros evitam erros de ponto flutuante.",
"`estado.itens` — guarda só id e quantidade; nome e preço vêm do catálogo.",
"`adicionar(id)` — soma quantidade se já existe, senão cria a entrada.",
"`alterarQuantidade` com filter — diminuir até zero remove o item do carrinho.",
"`detalhar()` — junta item e produto calculando o subtotal de cada linha.",
"`reduce` no subtotal — total derivado dos itens a cada renderização, sem dessincronia."],
"example2_title": "Aplicando um cupom de desconto",
"example2_context": "A loja oferece dez por cento com o cupom BEMVINDA10. O desconto é calculado sobre o subtotal em centavos, com arredondamento definido, e exibido como linha própria do resumo.",
"code2": """function aplicarCupom(subtotalCentavos, codigo) {
  if (codigo.trim().toUpperCase() !== 'BEMVINDA10') {
    return { desconto: 0, mensagem: 'Cupom não reconhecido.' };
  }
  const desconto = Math.round(subtotalCentavos * 0.10);
  return { desconto: desconto, mensagem: 'Cupom aplicado: 10% de desconto.' };
}
console.log(aplicarCupom(34900, 'bemvinda10'));
console.log(aplicarCupom(34900, 'OUTRO'));""",
"example2_explanation": "O cupom é normalizado para maiúsculas e o desconto usa Math.round sobre centavos, mantendo valores inteiros. Retornar desconto e mensagem juntos facilita exibir o resultado sem recalcular. Num sistema real, o cupom seria validado no servidor no fechamento da compra.",
"hands_on": [
"Crie a página com listas de produtos e carrinho e a área de resumo.",
"Adicione o mesmo produto duas vezes e confirme quantidade dois numa linha só.",
"Diminua a quantidade até zero e veja o item sair do carrinho.",
"Monte um pedido acima de trezentos reais e confira o frete grátis.",
"Recarregue a página e confirme que o carrinho foi restaurado do localStorage.",
"Some valores com centavos quebrados e confira o total sem erros de arredondamento."],
"exercise": "Adicione um botão Finalizar compra que, havendo itens, mostre uma confirmação com o total, limpe o carrinho e o localStorage e renderize o estado vazio. Com carrinho vazio, o botão deve ficar desabilitado.",
"solution_code": """const botaoFinalizar = document.querySelector('#finalizar');
botaoFinalizar.addEventListener('click', () => {
  const detalhes = detalhar();
  if (detalhes.length === 0) return;
  const subtotal = detalhes.reduce((soma, item) => soma + item.subtotal, 0);
  const frete = subtotal >= 30000 ? 0 : 1990;
  const aviso = document.querySelector('#aviso-compra');
  aviso.textContent = 'Compra confirmada no total de ' + formatar(subtotal + frete) + '. Obrigado!';
  estado.itens = [];
  salvar();
  renderizar();
});
// Em renderizar(): botaoFinalizar.disabled = estado.itens.length === 0;""",
"solution_explanation": "Finalizar deriva o total dos itens, confirma com o valor formatado e só então limpa estado e persistência, redesenhando o carrinho vazio. O botão desabilitado sem itens evita confirmações vazias. O critério de acerto é total correto na mensagem e carrinho vazio após recarregar.",
"challenge": "Integre o cupom ao resumo: campo para o código, linha de desconto quando válido, mensagem quando inválido e recálculo do frete sobre o subtotal com desconto, deixando a regra explícita na tela.",
"common_error": "Erro comum: guardar preços como decimais e ver totais como 499.799999, ou guardar o total numa variável atualizada à mão que dessincroniza dos itens. Diagnostique somando em centavos inteiros e derivando todos os totais com reduce a cada renderização, a partir da lista de itens.",
"quiz": [
{"question": "Por que calcular dinheiro em centavos inteiros?", "answer": "Para evitar erros de ponto flutuante com decimais.", "explanation": "Inteiros somam e multiplicam com exatidão; formata-se só na exibição."},
{"question": "Por que o estado guarda só id e quantidade?", "answer": "Nome e preço vêm do catálogo, sem divergência de cópias.", "explanation": "Referenciar em vez de duplicar mantém uma fonte para cada dado."},
{"question": "Como o total deve ser obtido?", "answer": "Derivado dos itens com reduce a cada renderização.", "explanation": "Total guardado à mão dessincroniza; derivado está sempre certo."}],
"summary": "O carrinho combina catálogo, estado mínimo com id e quantidade, ações imutáveis, dinheiro em centavos, totais derivados e persistência. Frete e cupom são regras derivadas do subtotal, exibidas com clareza.",
"next_bridge": "Projetos feitos, as próximas aulas revisam os grandes temas antes da avaliação e do projeto final, começando por lógica e funções."
},
{
"number": 95,
"title": "Revisão de lógica e funções",
"objective": "Ao final, você revisará condições, laços, funções, escopo e closures resolvendo problemas combinados, e identificará seus pontos fracos antes da avaliação com um roteiro de prática dirigido.",
"explanation": [
"Revisar lógica é revisitar decisões e repetições com olhos de quem já construiu projetos. Condições com if, else if, ternário e switch expressam escolhas; operadores lógicos combinam critérios; laços repetem com controle. O erro mais comum continua sendo fronteira: maior ou maior igual, começar do zero ou do um, parar antes ou depois. Testar os valores exatamente na borda — o limite, um abaixo e um acima — é o hábito que mais evita bugs silenciosos.",
"Funções organizam a lógica em peças com nome, parâmetros e retorno. Nesta revisão, vale reforçar a diferença entre devolver um valor e apenas imprimir, entre parâmetro e argumento e entre função pura, que só depende das entradas, e função que mexe no mundo externo. Arrow functions, valores padrão, rest e spread completam o kit. Quando uma função cresce demais, quebrar em ajudantes nomeados costuma revelar o erro que estava escondido no meio.",
"Escopo e closures explicam onde cada variável vive. Variáveis de bloco com let e const, parâmetros que sombreiam nomes externos e funções que lembram do ambiente onde nasceram aparecem em todo código real, de contadores a callbacks de evento. Recursão entra como alternativa para estruturas aninhadas, sempre com caso base claro. Se você consegue prever a saída de um trecho antes de executar, o conceito está dominado; se precisa rodar para saber, é ali que a revisão deve focar.",
"Use esta aula como diagnóstico: resolva os exemplos sem olhar, cronometre sem pressa e anote onde travou. Depois volte à aula específica daquele tema e refaça o exercício dela. Revisão eficiente não é reler tudo, é encontrar as lacunas e atacá-las com prática curta e repetida. Os problemas abaixo combinam vários conceitos de propósito, porque a avaliação e o trabalho real também combinam."],
"code": """function classificarNota(nota) {
  if (typeof nota !== 'number' || nota < 0 || nota > 10) return 'inválida';
  if (nota >= 9) return 'excelente';
  if (nota >= 7) return 'boa';
  if (nota >= 5) return 'regular';
  return 'insuficiente';
}
function resumirTurma(notas) {
  const validas = notas.filter(nota => classificarNota(nota) !== 'inválida');
  const soma = validas.reduce((total, nota) => total + nota, 0);
  const media = validas.length ? soma / validas.length : 0;
  const aprovados = validas.filter(nota => nota >= 7).length;
  return { media: Number(media.toFixed(2)), aprovados: aprovados, total: validas.length };
}
console.log(classificarNota(9)); // excelente
console.log(classificarNota(7)); // boa
console.log(resumirTurma([8, 6, 10, 4, 12]));""",
"code_explanation": [
"`classificarNota` — cadeia de condições da maior faixa para a menor, com validação antes.",
"`nota >= 9` — fronteira inclusiva testada exatamente no valor limite.",
"`notas.filter(...)` — descarta inválidas reaproveitando a própria classificação.",
"`reduce` — acumula a soma para a média sem laço manual.",
"`validas.length ? ... : 0` — ternário protege a divisão por zero."],
"example2_title": "Aplicando num validador de senhas com regras combinadas",
"example2_context": "Um cadastro exige senha com tamanho mínimo, letra e número. Uma função devolve a lista de problemas encontrados, em vez de parar no primeiro, para orientar a correção completa.",
"code2": """function problemasDaSenha(senha) {
  const problemas = [];
  if (senha.length < 8) problemas.push('pelo menos 8 caracteres');
  if (!/[A-Za-z]/.test(senha)) problemas.push('pelo menos uma letra');
  if (!/\\d/.test(senha)) problemas.push('pelo menos um número');
  return problemas;
}
function senhaAceitavel(senha) {
  return problemasDaSenha(senha).length === 0;
}
console.log(problemasDaSenha('abc'));
console.log(senhaAceitavel('curso2026'));""",
"example2_explanation": "Cada regra é um if independente acumulando problemas, padrão útil quando todas as orientações devem aparecer de uma vez. A função senhaAceitavel reaproveita a lista em vez de repetir regras. Separar coletar problemas de decidir aceitação deixa cada função com um papel claro e testável.",
"hands_on": [
"Preveja as saídas do primeiro exemplo antes de executar e confira no console.",
"Teste classificarNota com 0, 5, 10, -1 e um texto, anotando cada resultado.",
"Reescreva resumirTurma usando apenas laço for e compare clareza e resultado.",
"Crie um contador com closure que some de dois em dois até um limite.",
"Escreva uma função recursiva que conte vogais numa palavra, sem laço.",
"Liste três conceitos em que você travou e refaça o exercício das aulas deles."],
"exercise": "Escreva analisarTexto(texto) retornando um objeto com total de palavras, palavra mais longa e quantidade de palavras com mais de cinco letras. Ignore espaços duplicados e trate texto vazio sem quebrar.",
"solution_code": """function analisarTexto(texto) {
  const palavras = texto.trim().split(/\\s+/).filter(Boolean);
  let maisLonga = '';
  let longas = 0;
  for (const palavra of palavras) {
    if (palavra.length > maisLonga.length) maisLonga = palavra;
    if (palavra.length > 5) longas += 1;
  }
  return { total: palavras.length, maisLonga: maisLonga, longas: longas };
}
console.log(analisarTexto('programar em JavaScript é divertido'));
console.log(analisarTexto(''));""",
"solution_explanation": "A divisão por regex de espaços com filter(Boolean) trata espaços duplicados e texto vazio, que viraria uma palavra fantasma. Um único laço coleta a mais longa e a contagem de longas. O critério de acerto é total cinco, mais longa JavaScript e duas palavras longas no primeiro teste, sem erro no segundo.",
"challenge": "Implemente fizzBuzz até um limite usando função que devolve o array de resultados, e depois uma versão que aceita regras personalizadas como pares de divisor e palavra.",
"common_error": "Erro comum em revisão: confundir imprimir com retornar, usando console.log dentro da função e recebendo undefined fora dela. Diagnostique perguntando quem precisa do valor: se outra parte do código usa o resultado, a função deve retorná-lo; imprimir é só para depurar e mostrar ao usuário final.",
"quiz": [
{"question": "Por que testar valores exatamente na fronteira das condições?", "answer": "Porque erros de maior ou maior igual aparecem justamente no limite.", "explanation": "Testar limite, um abaixo e um acima cobre a decisão inteira."},
{"question": "Qual a diferença entre retornar e imprimir numa função?", "answer": "Retornar entrega o valor ao chamador; imprimir só mostra no console.", "explanation": "Sem return, o resultado é undefined para quem chamou."},
{"question": "O que uma closure lembra?", "answer": "As variáveis do escopo onde a função foi criada.", "explanation": "Elas continuam vivas e acessíveis entre chamadas."}],
"summary": "A revisão de lógica e funções reforça fronteiras de condições, funções com retorno claro, escopo, closures e recursão com caso base. Diagnosticar lacunas com problemas combinados e voltar à aula específica é a estratégia de estudo mais eficiente.",
"next_bridge": "Na próxima revisão, arrays e objetos voltam ao centro, com transformações, imutabilidade e coleções Map e Set."
},
{
"number": 96,
"title": "Revisão de arrays e objetos",
"objective": "Ao final, você dominará transformações com map, filter, reduce e sort, desestruturação, spread, imutabilidade e o uso de Map e Set, resolvendo problemas de dados combinados.",
"explanation": [
"Arrays e objetos são as estruturas onde quase todos os dados de uma aplicação vivem. A revisão começa pelo vocabulário de transformação: map transforma cada item, filter seleciona, find localiza o primeiro, reduce acumula, sort ordena mutando a cópia sobre a qual atua. Escolher o método certo pelo nome da intenção deixa o código legível: quem lê filter sabe que itens serão descartados, quem lê map espera o mesmo tamanho de lista.",
"Objetos guardam registros com campos nomeados, e a desestruturação extrai o que importa com sintaxe curta, inclusive renomeando e definindo padrões. Spread copia e sobrescreve, rest coleta o restante. Combinados, eles sustentam a imutabilidade prática: atualizar um item de lista com map e spread, remover com filter, adicionar com spread. Lembrar que a cópia é rasa e copiar o caminho alterado continua sendo o cuidado central.",
"Map e Set completam o kit quando a intenção é dicionário dinâmico ou unicidade. Contar ocorrências, agrupar por categoria e remover duplicados são problemas recorrentes que essas coleções resolvem com clareza. Agrupar, aliás, é um padrão que vale memorizar: percorrer a lista e acumular num Map de arrays, ou num objeto quando as chaves são textos simples. Ele aparece em relatórios, catálogos e painéis de todo tipo.",
"Para revisar de verdade, resolva problemas que encadeiam métodos: filtrar, transformar e somar numa sequência legível, quebrando em passos nomeados quando a cadeia ficar longa. Confira sempre se o array original deveria permanecer intacto e se sort recebeu uma cópia. Dados bem tratados são metade de qualquer interface; a outra metade é desenhar o resultado, tema da próxima revisão."],
"code": """const pedidos = [
  { id: 1, cliente: 'Ana', valor: 120, pago: true },
  { id: 2, cliente: 'Bruno', valor: 80, pago: false },
  { id: 3, cliente: 'Ana', valor: 200, pago: true },
  { id: 4, cliente: 'Carla', valor: 50, pago: true }
];
const totalPago = pedidos
  .filter(pedido => pedido.pago)
  .reduce((soma, pedido) => soma + pedido.valor, 0);
const porCliente = new Map();
for (const pedido of pedidos) {
  if (!porCliente.has(pedido.cliente)) porCliente.set(pedido.cliente, []);
  porCliente.get(pedido.cliente).push(pedido);
}
const clientes = [...new Set(pedidos.map(p => p.cliente))];
const ordenados = [...pedidos].sort((a, b) => b.valor - a.valor);
console.log(totalPago); // 370
console.log(porCliente.get('Ana').length); // 2
console.log(clientes); // ['Ana', 'Bruno', 'Carla']
console.log(ordenados[0].cliente); // Ana""",
"code_explanation": [
"`.filter(...).reduce(...)` — encadeia seleção e soma com intenção legível.",
"`new Map()` com arrays — agrupa pedidos por cliente sem perder nenhum.",
"`[...new Set(...)]` — extrai clientes únicos preservando a ordem de aparição.",
"`[...pedidos].sort(...)` — ordena uma cópia, protegendo a lista original.",
"`ordenados[0]` — maior valor primeiro graças ao comparador b menos a."],
"example2_title": "Aplicando na atualização imutável de um estoque",
"example2_context": "Um estoque precisa baixar a quantidade de um produto após a venda, sem alterar a lista que a tela de relatório ainda está usando. Map com spread resolve mantendo o original.",
"code2": """const estoque = [
  { sku: 'A1', nome: 'Teclado', quantidade: 10 },
  { sku: 'B2', nome: 'Mouse', quantidade: 4 }
];
function baixarEstoque(lista, sku, unidades) {
  return lista.map(item =>
    item.sku === sku
      ? { ...item, quantidade: Math.max(0, item.quantidade - unidades) }
      : item
  );
}
const atualizado = baixarEstoque(estoque, 'B2', 3);
console.log(atualizado[1].quantidade); // 1
console.log(estoque[1].quantidade); // 4""",
"example2_explanation": "A função pura recebe a lista e devolve outra, com Math.max impedindo quantidade negativa. O original permanece com quatro unidades para quem ainda o referencia. Funções de dados puras assim podem ser testadas no console sem montar tela nenhuma.",
"hands_on": [
"Execute o exemplo dos pedidos e preveja cada saída antes de conferir.",
"Calcule o valor médio dos pedidos pagos encadeando filter e reduce.",
"Agrupe os pedidos por status pago ou pendente usando Map.",
"Extraia com desestruturação o nome e o valor do maior pedido.",
"Atualize o pedido 2 para pago com map e spread, sem mutar o original.",
"Remova duplicados de uma lista de categorias usando Set e spread."],
"exercise": "Dada uma lista de alunos com nome, turma e nota, retorne um objeto com a média por turma e a lista de alunos aprovados com nota maior ou igual a sete, ordenada da maior para a menor nota.",
"solution_code": """function resumoTurmas(alunos) {
  const somas = new Map();
  const contagens = new Map();
  for (const aluno of alunos) {
    somas.set(aluno.turma, (somas.get(aluno.turma) || 0) + aluno.nota);
    contagens.set(aluno.turma, (contagens.get(aluno.turma) || 0) + 1);
  }
  const medias = {};
  for (const [turma, soma] of somas) {
    medias[turma] = Number((soma / contagens.get(turma)).toFixed(2));
  }
  const aprovados = alunos
    .filter(aluno => aluno.nota >= 7)
    .sort((a, b) => b.nota - a.nota)
    .map(aluno => aluno.nome);
  return { medias: medias, aprovados: aprovados };
}
console.log(resumoTurmas([
  { nome: 'Ana', turma: 'A', nota: 9 },
  { nome: 'Bruno', turma: 'A', nota: 7 },
  { nome: 'Carla', turma: 'B', nota: 6 }
]));""",
"solution_explanation": "Dois Maps acumulam soma e contagem por turma, e as médias são derivadas ao final. Aprovados vêm de filter, sort sobre a lista já filtrada — que é nova, sem risco ao original — e map para nomes. O critério de acerto é média oito para a turma A, seis para a B e aprovados Ana e Bruno nessa ordem.",
"challenge": "Implemente agruparPor(lista, chave) genérico usando Map e use-o para agrupar produtos por categoria e pedidos por cliente sem repetir código.",
"common_error": "Erro comum: usar sort direto no array original e estranhar a ordem mudar em outras telas, ou esquecer o valor inicial do reduce em listas vazias. Diagnostique procurando sort sem cópia e reduce sem segundo argumento; a correção é espalhar antes de ordenar e sempre inicializar o acumulador.",
"quiz": [
{"question": "Qual método transforma cada item mantendo o tamanho da lista?", "answer": "Map.", "explanation": "Filter pode reduzir; map devolve um item por item."},
{"question": "Como remover duplicados de uma lista?", "answer": "Convertendo para Set e de volta com spread.", "explanation": "Set guarda apenas valores únicos."},
{"question": "Por que sort pede uma cópia do array?", "answer": "Porque sort ordena mutando o próprio array.", "explanation": "A cópia protege a ordem da fonte original."}],
"summary": "A revisão de arrays e objetos consolida transformações encadeadas, desestruturação, spread, imutabilidade e agrupamento com Map, além de unicidade com Set. Escolher o método pela intenção e proteger o original são os hábitos centrais.",
"next_bridge": "Na próxima revisão, DOM e eventos voltam ao centro: selecionar, criar, escutar e delegar sem dessincronizar a tela."
},
{
"number": 97,
"title": "Revisão de DOM e eventos",
"objective": "Ao final, você revisará seleção de elementos, criação segura de nós, classList, eventos, delegação, formulários e observação de visibilidade, com foco em acessibilidade e estado consistente.",
"explanation": [
"O DOM é a representação viva da página, e revisá-lo é revisar como dados viram tela. Selecionar com querySelector e querySelectorAll, ler e escrever textContent, alternar classes com classList e criar elementos com createElement e append formam o vocabulário básico. A regra de segurança continua valendo: conteúdo de usuário entra como texto, nunca como innerHTML. E a regra de arquitetura também: a tela reflete o estado, desenhada por uma função de renderização.",
"Eventos conectam ações a respostas. Clique, input, change, submit e teclado têm momentos e significados próprios: input a cada tecla, change ao confirmar, submit ao enviar o formulário com preventDefault para assumir o controle. O objeto do evento informa alvo e detalhes, e a delegação permite um ouvinte atender uma lista inteira, inclusive itens futuros. Remover ouvintes ou usar a opção once evita duplicações em telas que se remontam.",
"Formulários concentram acessibilidade: label associado, mensagens ligadas por aria-describedby, foco no primeiro erro e valores preservados. Botões precisam de type explícito dentro de formulários para não enviar sem querer. Elementos interativos devem ser botões e links de verdade, alcançáveis por teclado, em vez de divs clicáveis. Revisar esses pontos num projeto seu, navegando só com Tab, revela mais problemas que qualquer leitura de código.",
"IntersectionObserver e temporizadores completam o repertório de reações: revelar ao rolar, carregar tardiamente, debounce na digitação. O cuidado é limpar o que não se usa mais — desobservar, cancelar intervalos — para não acumular trabalho em telas de vida longa. Com DOM e eventos revisados, a última revisão cobre o tempo: assincronia, Promises e fetch."],
"code": """const estado = { itens: ['HTML', 'CSS', 'JavaScript'], selecionado: null };
const lista = document.querySelector('#topicos');
const detalhe = document.querySelector('#detalhe');
function renderizar() {
  lista.replaceChildren();
  estado.itens.forEach((topico, indice) => {
    const item = document.createElement('li');
    const botao = document.createElement('button');
    botao.type = 'button';
    botao.textContent = topico;
    botao.dataset.indice = String(indice);
    botao.classList.toggle('ativo', estado.selecionado === indice);
    botao.setAttribute('aria-pressed', String(estado.selecionado === indice));
    item.append(botao);
    lista.append(item);
  });
  detalhe.textContent = estado.selecionado === null
    ? 'Selecione um tópico para ver detalhes.'
    : 'Você selecionou: ' + estado.itens[estado.selecionado];
}
lista.addEventListener('click', evento => {
  const botao = evento.target.closest('button[data-indice]');
  if (!botao) return;
  estado.selecionado = Number(botao.dataset.indice);
  renderizar();
});
renderizar();""",
"code_explanation": [
"`querySelector('#topicos')` — seleciona o contêiner uma única vez, fora da renderização.",
"`createElement` e `textContent` — constroem itens seguros a partir dos dados.",
"`classList.toggle('ativo', condicao)` — liga a classe conforme o estado.",
"`aria-pressed` — comunica a seleção para tecnologias assistivas.",
"`closest('button[data-indice]')` — delegação encontra o botão clicado na lista."],
"example2_title": "Aplicando num formulário de busca com teclado",
"example2_context": "Um campo de busca reage à digitação com debounce e à tecla Escape limpando o termo. O formulário não recarrega a página e o resultado é anunciado de forma acessível.",
"code2": """const formularioBusca = document.querySelector('#form-busca');
const campoBusca = document.querySelector('#campo-busca');
const resultadoBusca = document.querySelector('#resultado-busca');
let temporizadorBusca;
campoBusca.addEventListener('input', () => {
  clearTimeout(temporizadorBusca);
  temporizadorBusca = setTimeout(() => {
    resultadoBusca.textContent = 'Buscando por: ' + campoBusca.value;
  }, 200);
});
campoBusca.addEventListener('keydown', evento => {
  if (evento.key === 'Escape') {
    campoBusca.value = '';
    resultadoBusca.textContent = 'Busca limpa.';
  }
});
formularioBusca.addEventListener('submit', evento => {
  evento.preventDefault();
  resultadoBusca.textContent = 'Resultados para: ' + campoBusca.value;
});""",
"example2_explanation": "Input com debounce trata a digitação, keydown trata o Escape e submit com preventDefault trata o Enter sem recarregar. Cada evento cuida do seu momento, e o texto de resultado usa textContent. Com aria-live no resultado, leitores de tela acompanham as mudanças sem interrupções bruscas.",
"hands_on": [
"Monte a lista de tópicos do exemplo e selecione itens com mouse e teclado.",
"Confira no inspetor as classes e o aria-pressed mudando com o estado.",
"Adicione um tópico novo ao estado e confirme que a delegação já o atende.",
"Implemente a busca com debounce e Escape do segundo exemplo.",
"Navegue pela página só com Tab e anote onde o foco some ou confunde.",
"Revele um bloco ao rolar usando IntersectionObserver com threshold 0.3."],
"exercise": "Crie uma galeria de miniaturas em que clicar numa imagem a mostra grande com legenda, usando delegação no contêiner, botões de verdade nas miniaturas e texto alternativo em todas as imagens.",
"solution_code": """const galeria = document.querySelector('#miniaturas');
const imagemGrande = document.querySelector('#imagem-grande');
const legenda = document.querySelector('#legenda');
galeria.addEventListener('click', evento => {
  const botao = evento.target.closest('button[data-src]');
  if (!botao) return;
  imagemGrande.src = botao.dataset.src;
  imagemGrande.alt = botao.dataset.alt;
  legenda.textContent = botao.dataset.legenda;
  galeria.querySelectorAll('button').forEach(b => {
    b.classList.toggle('ativa', b === botao);
    b.setAttribute('aria-pressed', String(b === botao));
  });
});""",
"solution_explanation": "A delegação no contêiner atende todas as miniaturas, e os dados de cada foto vivem em atributos data- do botão. Legenda entra por textContent e o estado visual e acessível da seleção é atualizado em conjunto. O critério de acerto é trocar imagem, alt e legenda a cada clique, funcionando também pelo teclado.",
"challenge": "Adicione navegação por setas do teclado na galeria, movendo a seleção e o foco de forma previsível, sem prender o usuário num laço sem saída.",
"common_error": "Erro comum: ligar ouvintes em elementos que a renderização recria, perdendo os eventos, ou acumular ouvintes a cada desenho. Diagnostique perguntando quem sobrevive à renderização: o contêiner sobrevive, os filhos não. A delegação no contêiner resolve os dois lados do problema.",
"quiz": [
{"question": "Qual a diferença entre input e change num campo de texto?", "answer": "Input dispara a cada alteração; change, ao confirmar o valor.", "explanation": "Busca em tempo real usa input; validação final pode usar change."},
{"question": "Por que botões dentro de formulário precisam de type?", "answer": "Sem type, o padrão é submit e pode enviar sem querer.", "explanation": "Use type button para ações que não enviam o formulário."},
{"question": "Onde ligar o ouvinte de uma lista que é redesenhada?", "answer": "No contêiner, usando delegação de eventos.", "explanation": "Os filhos são recriados; o contêiner permanece."}],
"summary": "A revisão de DOM e eventos reforça criação segura de nós, renderização a partir do estado, delegação, formulários acessíveis e limpeza de observadores e temporizadores. Teclado e leitores de tela fazem parte do teste, não são um extra.",
"next_bridge": "A última revisão cobre assincronia e fetch: Promises, async/await, erros e cancelamento sem travar a interface."
},
{
"number": 98,
"title": "Revisão de assincronia e fetch",
"objective": "Ao final, você revisará o laço de eventos, Promises, async/await, fetch com tratamento completo de erros, cancelamento e concorrência com Promise.all, aplicando tudo num carregamento robusto.",
"explanation": [
"Assincronia é o JavaScript lidando com espera sem travar a tela. O código síncrono roda até o fim; callbacks de temporizadores e respostas de rede entram na fila e executam quando a pilha esvazia. Entender essa ordem explica por que um console.log depois de um setTimeout de zero milissegundos aparece antes do callback. Quem domina o laço de eventos para de estranhar a ordem das coisas e começa a projetá-la.",
"Promises representam um valor futuro com três estados: pendente, resolvida ou rejeitada. Then encadeia passos, catch trata falhas da cadeia e finally roda sempre. Async e await são a mesma máquina com sintaxe de código sequencial: await pausa só aquela função, sem bloquear a página. Erros viram exceções tratadas com try/catch. Esquecer um await é o bug clássico: a variável recebe a Promise em vez do valor, e o sintoma aparece longe da causa.",
"Fetch junta tudo: devolve Promise, exige conferir ok, ler o corpo com json ou text e tratar rede, HTTP e formato como falhas distintas. AbortController cancela o que ficou obsoleto, e debounce evita disparar requisições a cada tecla. Para várias buscas independentes, Promise.all espera todas e falha rápido se uma falhar; Promise.allSettled espera todas e relata cada resultado, útil quando falhas parciais são aceitáveis.",
"Na interface, assincronia vira estados: carregando, pronto e erro, com botão de tentar de novo e dados anteriores preservados quando uma atualização falha. Também vale evitar condições de corrida, em que respostas fora de ordem sobrescrevem dados novos, cancelando ou ignorando o que chegou tarde. Revisar esses padrões com um carregamento completo, como o exemplo, amarra a teoria à prática dos projetos."],
"code": """async function buscarJson(url, opcoes = {}) {
  const resposta = await fetch(url, opcoes);
  if (!resposta.ok) throw new Error('HTTP ' + resposta.status + ' em ' + url);
  return resposta.json();
}
async function carregarResumo() {
  const [usuarios, posts] = await Promise.all([
    buscarJson('https://jsonplaceholder.typicode.com/users'),
    buscarJson('https://jsonplaceholder.typicode.com/posts')
  ]);
  return { totalUsuarios: usuarios.length, totalPosts: posts.length };
}
carregarResumo()
  .then(resumo => console.log(resumo))
  .catch(erro => console.warn('Falha ao carregar:', erro.message));""",
"code_explanation": [
"`buscarJson` — centraliza fetch, conferência de ok e leitura do corpo.",
"`await fetch(url, opcoes)` — pausa só esta função até a resposta chegar.",
"`Promise.all([...])` — dispara as duas buscas em paralelo e espera ambas.",
"`const [usuarios, posts] = ...` — desestrutura os resultados na ordem pedida.",
"`.catch(...)` — trata qualquer falha das duas requisições num lugar só."],
"example2_title": "Aplicando num carregamento com nova tentativa",
"example2_context": "Uma tela tenta carregar dados e, se a rede falhar, tenta de novo algumas vezes com espera crescente antes de mostrar erro. Isso absorve instabilidades passageiras sem incomodar o usuário.",
"code2": """function esperar(ms) {
  return new Promise(resolve => setTimeout(resolve, ms));
}
async function buscarComTentativas(url, tentativas = 3) {
  let ultimoErro;
  for (let tentativa = 1; tentativa <= tentativas; tentativa++) {
    try {
      const resposta = await fetch(url);
      if (!resposta.ok) throw new Error('HTTP ' + resposta.status);
      return await resposta.json();
    } catch (erro) {
      ultimoErro = erro;
      if (tentativa < tentativas) await esperar(tentativa * 500);
    }
  }
  throw ultimoErro;
}
buscarComTentativas('https://jsonplaceholder.typicode.com/todos/1')
  .then(dados => console.log(dados))
  .catch(erro => console.warn('Desistiu após tentar:', erro.message));""",
"example2_explanation": "O laço com try/catch repete a busca com espera crescente entre tentativas, padrão chamado de backoff. Só após esgotar as tentativas o erro sobe para a interface. Em produção, erros de cliente como 404 não devem ser repetidos; apenas falhas de rede e de servidor merecem nova tentativa.",
"hands_on": [
"Preveja a ordem de logs com setTimeout zero e Promise resolvida, depois confira.",
"Execute carregarResumo e observe as duas requisições em paralelo na aba de rede.",
"Troque uma URL por um endereço inválido e veja o catch tratar a falha.",
"Reescreva uma cadeia de then como async/await e compare a legibilidade.",
"Cancele uma busca lenta com AbortController e confirme o AbortError tratado.",
"Use Promise.allSettled com uma URL boa e outra ruim e inspecione os resultados."],
"exercise": "Escreva carregarPerfil(id) que busque usuário e seus posts em paralelo numa API de demonstração, devolvendo nome e quantidade de posts. Erros devem lançar exceção com mensagem clara, sem deixar Promise sem tratamento.",
"solution_code": """async function carregarPerfil(id) {
  const [usuario, posts] = await Promise.all([
    buscarJson('https://jsonplaceholder.typicode.com/users/' + id),
    buscarJson('https://jsonplaceholder.typicode.com/posts?userId=' + id)
  ]);
  return { nome: usuario.name, totalPosts: posts.length };
}
carregarPerfil(1)
  .then(perfil => console.log(perfil))
  .catch(erro => console.warn(erro.message));""",
"solution_explanation": "As duas buscas independentes rodam em paralelo com Promise.all, reaproveitando buscarJson para erros HTTP consistentes. O retorno traduz a API para o que a tela precisa. O critério de acerto é exibir nome e total de posts do usuário um, e uma mensagem clara ao pedir um id inexistente.",
"challenge": "Combine busca com debounce, cancelamento da requisição anterior e estados de carregando e erro numa caixa de pesquisa de usuários da API de demonstração.",
"common_error": "Erro comum: esquecer o await e tratar a Promise como se fosse o dado, recebendo undefined nas propriedades. Outro tropeço é disparar buscas em sequência quando são independentes, somando tempos de espera. Diagnostique inspecionando o tipo do valor e usando Promise.all para o que pode andar junto.",
"quiz": [
{"question": "Por que um setTimeout de zero roda depois do código síncrono?", "answer": "Porque seu callback espera a pilha esvaziar na fila de tarefas.", "explanation": "É o funcionamento do laço de eventos."},
{"question": "Quando usar Promise.allSettled em vez de Promise.all?", "answer": "Quando falhas parciais são aceitáveis e todos os resultados importam.", "explanation": "All rejeita na primeira falha; allSettled relata cada desfecho."},
{"question": "O que acontece ao esquecer um await?", "answer": "A variável recebe a Promise, não o valor resolvido.", "explanation": "O erro aparece depois, ao acessar propriedades inexistentes."}],
"summary": "A revisão de assincronia amarra laço de eventos, Promises, async/await, fetch com erros completos, cancelamento e concorrência. Na tela, tudo isso vira estados claros de carregando, pronto e erro, sem corridas entre respostas.",
"next_bridge": "Na próxima aula, a preparação para a avaliação transforma as revisões num plano de estudo com simulado e critérios claros."
},
{
"number": 99,
"title": "Preparação para a avaliação de JavaScript",
"objective": "Ao final, você terá um plano de preparação com mapa de temas, simulado cronometrado, critérios de correção e estratégia para resolver questões práticas sem travar.",
"explanation": [
"Preparar-se para uma avaliação de JavaScript é transformar cem aulas num mapa manejável. Agrupe os temas em cinco blocos: lógica e funções; arrays, objetos e coleções; DOM, eventos e formulários; assincronia e fetch; e projetos com estado. Para cada bloco, liste o que você sabe fazer sem consultar e o que ainda exige olhar exemplos. Essa honestidade inicial direciona o estudo para onde ele rende, em vez de reler confortavelmente o que já domina.",
"O simulado é a ferramenta central: questões curtas de prever saída, corrigir código e implementar funções, mais uma tarefa prática de interface com tempo marcado. Resolver com relógio revela o que a leitura esconde — hesitação em sintaxe, esquecimento de await, fronteiras de condição. Corrija com critério: não basta funcionar no caso feliz; conte pontos por tratar bordas, nomear bem, evitar mutações indevidas e exibir dados com segurança.",
"Durante a prova prática, trabalhe em camadas. Primeiro faça o caminho feliz funcionar com dados fixos; depois ligue eventos; depois trate erros e estados vazios; por fim, refine. Leia o enunciado inteiro antes de codar e anote entradas, saídas e casos de borda. Se travar num item, marque e avance: pontos parciais de várias questões valem mais que uma questão perfeita e três em branco. Console e testes pequenos são aliados, não sinal de fraqueza.",
"Na véspera, troque maratona por revisão leve: refaça o simulado errado, releia seus resumos e durma bem. No dia, gerencie o tempo por questão e reserve minutos finais para revisar nomes, retornos esquecidos e mensagens ao usuário. Avaliação mede o que você construiu ao longo da trilha; preparação boa apenas organiza esse conhecimento para aparecer sob pressão."],
"code": """const simulado = [
  { tema: 'lógica', minutos: 20, questoes: 6 },
  { tema: 'arrays e objetos', minutos: 25, questoes: 6 },
  { tema: 'DOM e eventos', minutos: 30, questoes: 5 },
  { tema: 'assincronia', minutos: 25, questoes: 5 },
  { tema: 'projeto prático', minutos: 60, questoes: 1 }
];
function planoDeEstudo(blocos, minutosPorDia) {
  const total = blocos.reduce((soma, bloco) => soma + bloco.minutos, 0);
  const dias = Math.ceil(total / minutosPorDia);
  return { totalMinutos: total, diasNecessarios: dias };
}
function desempenho(acertos, total) {
  const percentual = total ? Math.round((acertos / total) * 100) : 0;
  return percentual >= 80 ? 'pronto' : percentual >= 60 ? 'quase lá' : 'revisar base';
}
console.log(planoDeEstudo(simulado, 45));
console.log(desempenho(19, 23));""",
"code_explanation": [
"`simulado` — mapa de temas com tempo e quantidade de questões por bloco.",
"`reduce` — soma os minutos para dimensionar o plano de estudo.",
"`Math.ceil(total / minutosPorDia)` — arredonda os dias para cima, sem frações otimistas.",
"`desempenho` — traduz acertos em diagnóstico simples para decidir o próximo passo.",
"`console.log(planoDeEstudo(...))` — mostra total de minutos e dias necessários."],
"example2_title": "Aplicando numa questão de prever a saída",
"example2_context": "Questões de prever saída testam escopo, closures e ordem assíncrona sem exigir código novo. Treinar esse formato ensina a ler código com calma, linha a linha, antes de executar.",
"code2": """function criarMultiplicador(fator) {
  return numero => numero * fator;
}
const dobrar = criarMultiplicador(2);
const triplicar = criarMultiplicador(3);
const valores = [1, 2, 3].map(dobrar).filter(valor => valor > 2);
console.log(valores); // [4, 6]
console.log(triplicar(5)); // 15
console.log('início');
setTimeout(() => console.log('depois'), 0);
console.log('fim');""",
"example2_explanation": "A questão combina closure configurada, encadeamento de map e filter e laço de eventos. A ordem dos logs é início, fim e depois, porque o temporizador espera a pilha esvaziar. Prever por escrito antes de rodar transforma cada acerto e erro em aprendizado dirigido.",
"hands_on": [
"Monte seu mapa de temas marcando domínio sem consulta em cada bloco.",
"Faça um simulado cronometrado com questões de prever saída e implementar funções.",
"Corrija com critérios: bordas, nomes, imutabilidade e segurança na exibição.",
"Anote os três erros mais repetidos e refaça as aulas correspondentes.",
"Resolva uma tarefa prática completa em camadas, do caminho feliz aos erros.",
"Refaça apenas as questões erradas dois dias depois, sem olhar as respostas."],
"exercise": "Implemente, em até vinte minutos, uma função agruparEContar(lista, chave) que devolva um objeto com a contagem por valor da chave, e uma função maiorValor(lista) que devolva o maior número ou null para lista vazia. Teste com casos de borda.",
"solution_code": """function agruparEContar(lista, chave) {
  const contagem = {};
  for (const item of lista) {
    const valor = item[chave];
    contagem[valor] = (contagem[valor] || 0) + 1;
  }
  return contagem;
}
function maiorValor(lista) {
  if (lista.length === 0) return null;
  return Math.max(...lista);
}
console.log(agruparEContar(
  [{ turma: 'A' }, { turma: 'B' }, { turma: 'A' }], 'turma'
)); // { A: 2, B: 1 }
console.log(maiorValor([])); // null
console.log(maiorValor([3, 9, 4])); // 9""",
"solution_explanation": "A contagem usa o padrão de inicializar ou somar, e maiorValor trata a lista vazia antes do Math.max, que devolveria menos infinito. O critério de acerto inclui os casos de borda testados e a solução dentro do tempo, com nomes claros. Se estourou o relógio, o diagnóstico é praticar o padrão, não decorar a resposta.",
"challenge": "Monte um simulado próprio com dez questões cobrindo os cinco blocos, gabarito comentado e tempo total, e troque com um colega ou resolva após uma semana.",
"common_error": "Erro comum: estudar relendo aulas inteiras sem resolver nada cronometrado, chegando à prova sem saber onde trava. Diagnostique seu preparo com um simulado honesto e corrija pelos critérios, não só pelo resultado final. Outro tropeço é gastar todo o tempo numa questão só em vez de garantir pontos nas demais.",
"quiz": [
{"question": "Qual é a melhor forma de descobrir lacunas antes da prova?", "answer": "Resolver um simulado cronometrado e corrigir com critérios.", "explanation": "Ele revela hesitações que a leitura confortável esconde."},
{"question": "Como abordar a tarefa prática durante a avaliação?", "answer": "Em camadas: caminho feliz, eventos, erros e refinamento.", "explanation": "Assim sempre existe algo funcionando para entregar."},
{"question": "O que fazer ao travar numa questão?", "answer": "Marcar, avançar e voltar se sobrar tempo.", "explanation": "Pontos parciais em várias questões valem mais que uma perfeita."}],
"summary": "Preparação eficiente mapeia temas, simula com relógio, corrige com critérios e ataca as lacunas encontradas. Na prova, trabalhar em camadas e gerenciar o tempo transforma conhecimento em pontos. Revisão leve e sono completam o plano.",
"next_bridge": "Na aula final, o projeto integrador reúne toda a trilha numa aplicação completa, do estado ao fetch, com segurança e acessibilidade."
},
{
"number": 100,
"title": "Projeto final integrador de JavaScript",
"objective": "Ao final, você construirá uma aplicação completa que integra estado, busca e filtros, consumo de API com estados de erro, favoritos persistidos, segurança e acessibilidade, e saberá os próximos passos da sua evolução.",
"explanation": [
"O projeto final é um explorador de cursos: busca e filtro por nível sobre dados carregados de uma API de demonstração adaptada, favoritos persistidos, contagem de resultados e estados completos de carregando, erro e vazio. Ele integra o que a trilha construiu em camadas — lógica, arrays e objetos, DOM e eventos, assincronia, estado e renderização, segurança com textContent e acessibilidade com rótulos e aria-live. A página precisa de busca, seletor de nível, botão de somente favoritos, área de resultados e aviso.",
"A arquitetura repete o padrão vencedor dos projetos: um objeto de estado, ações que o atualizam, uma derivação pura que calcula o visível e uma renderização que desenha tudo. Favoritos vivem num Set de ids persistido no localStorage. A carga usa fetch com conferência de ok, validação de formato e tradução para o modelo interno; como a API de demonstração não tem cursos, transformamos usuários em mentores com nível derivado, mantendo o exercício realista sem depender de chave de acesso.",
"Os detalhes profissionais fazem a diferença: debounce na busca, cancelamento de carga obsoleta, mensagem de erro com nova tentativa, favoritos sobrevivendo ao recarregar, contagem anunciada para leitores de tela e navegação completa por teclado. Cada recurso entra pelo mesmo funil de estado, então o código cresce sem virar remendo. Ao terminar, teste os caminhos tristes — rede desligada, busca sem resultado, favorito removido — com o mesmo carinho dado ao caminho feliz.",
"Concluir a trilha não é o fim, é a base. Os próximos passos naturais são aprofundar testes automatizados, aprender um framework como React percebendo que estado e renderização são os mesmos conceitos com outra sintaxe, estudar TypeScript para tipos em projetos maiores e construir um portfólio com projetos próprios publicados. Continue o ciclo que funcionou aqui: construir, testar as bordas, revisar e refatorar. Você já sabe programar a web; agora é prática deliberada e curiosidade."],
"code": """const estado = {
  status: 'ocioso',
  cursos: [],
  termo: '',
  nivel: 'todos',
  somenteFavoritos: false,
  favoritos: carregarFavoritos(),
  erro: ''
};
const campoBusca = document.querySelector('#busca');
const seletorNivel = document.querySelector('#nivel');
const botaoFavoritos = document.querySelector('#somente-favoritos');
const area = document.querySelector('#resultados');
const aviso = document.querySelector('#aviso');
const botaoRecarregar = document.querySelector('#recarregar');
let controlador = null;
function carregarFavoritos() {
  try {
    const dados = JSON.parse(localStorage.getItem('jlcode-favoritos') || '[]');
    return new Set(Array.isArray(dados) ? dados : []);
  } catch (erro) {
    return new Set();
  }
}
function salvarFavoritos() {
  localStorage.setItem('jlcode-favoritos', JSON.stringify([...estado.favoritos]));
}
function normalizar(texto) {
  return texto.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '').toLowerCase();
}
function visiveis() {
  const termo = normalizar(estado.termo.trim());
  return estado.cursos.filter(curso => {
    const combinaTexto = normalizar(curso.titulo).includes(termo);
    const combinaNivel = estado.nivel === 'todos' || curso.nivel === estado.nivel;
    const combinaFavorito = !estado.somenteFavoritos || estado.favoritos.has(curso.id);
    return combinaTexto && combinaNivel && combinaFavorito;
  });
}
function renderizar() {
  area.replaceChildren();
  botaoFavoritos.setAttribute('aria-pressed', String(estado.somenteFavoritos));
  if (estado.status === 'carregando') {
    aviso.textContent = 'Carregando cursos...';
    return;
  }
  if (estado.status === 'erro') {
    aviso.textContent = 'Não foi possível carregar: ' + estado.erro + ' Use Recarregar.';
    return;
  }
  const itens = visiveis();
  aviso.textContent = itens.length + ' curso(s) encontrado(s)';
  if (itens.length === 0) {
    const vazio = document.createElement('p');
    vazio.textContent = 'Nenhum curso combina com os filtros atuais.';
    area.append(vazio);
    return;
  }
  for (const curso of itens) {
    const cartao = document.createElement('article');
    const titulo = document.createElement('h3');
    titulo.textContent = curso.titulo;
    const detalhes = document.createElement('p');
    detalhes.textContent = 'Mentoria de ' + curso.mentor + ' — nível ' + curso.nivel;
    const favorito = document.createElement('button');
    favorito.type = 'button';
    const ehFavorito = estado.favoritos.has(curso.id);
    favorito.textContent = ehFavorito ? 'Remover dos favoritos' : 'Favoritar';
    favorito.dataset.favorito = String(curso.id);
    favorito.setAttribute('aria-pressed', String(ehFavorito));
    cartao.append(titulo, detalhes, favorito);
    area.append(cartao);
  }
}
async function carregarCursos() {
  if (controlador) controlador.abort();
  controlador = new AbortController();
  estado.status = 'carregando';
  estado.erro = '';
  renderizar();
  try {
    const resposta = await fetch('https://jsonplaceholder.typicode.com/users', {
      signal: controlador.signal
    });
    if (!resposta.ok) throw new Error('HTTP ' + resposta.status);
    const dados = await resposta.json();
    if (!Array.isArray(dados)) throw new Error('Formato inesperado da API');
    const niveis = ['iniciante', 'intermediário', 'avançado'];
    estado.cursos = dados.map((usuario, indice) => ({
      id: usuario.id,
      titulo: 'Trilha de programação ' + (indice + 1),
      mentor: String(usuario.name || 'Mentor convidado'),
      nivel: niveis[indice % niveis.length]
    }));
    estado.status = 'pronto';
  } catch (erro) {
    if (erro.name === 'AbortError') return;
    estado.status = 'erro';
    estado.erro = erro.message;
  }
  renderizar();
}
let temporizador;
campoBusca.addEventListener('input', () => {
  clearTimeout(temporizador);
  temporizador = setTimeout(() => {
    estado.termo = campoBusca.value;
    renderizar();
  }, 150);
});
seletorNivel.addEventListener('change', () => {
  estado.nivel = seletorNivel.value;
  renderizar();
});
botaoFavoritos.addEventListener('click', () => {
  estado.somenteFavoritos = !estado.somenteFavoritos;
  renderizar();
});
area.addEventListener('click', evento => {
  const botao = evento.target.closest('button[data-favorito]');
  if (!botao) return;
  const id = Number(botao.dataset.favorito);
  if (estado.favoritos.has(id)) estado.favoritos.delete(id);
  else estado.favoritos.add(id);
  salvarFavoritos();
  renderizar();
});
botaoRecarregar.addEventListener('click', carregarCursos);
carregarCursos();""",
"code_explanation": [
"`estado` único — status, dados, filtros e favoritos como fonte da verdade.",
"`carregarFavoritos` com Set — unicidade e presença rápida, persistidos em localStorage.",
"`visiveis()` — derivação pura combinando texto, nível e favoritos.",
"`renderizar()` — desenha carregando, erro, vazio ou cartões conforme o estado.",
"`AbortController` — cancela carga obsoleta ao recarregar rapidamente.",
"`textContent` em tudo — dados da API exibidos sem risco de XSS.",
"Delegação em `area` — um ouvinte atende os botões de favorito dos cartões."],
"example2_title": "Aplicando a mesma base num explorador de receitas",
"example2_context": "Trocar cursos por receitas mostra a força da arquitetura: mudam a fonte de dados e os rótulos, permanecem estado, derivação, favoritos e renderização. É assim que projetos reais reaproveitam fundações.",
"code2": """const receitas = [
  { id: 1, nome: 'Bolo de cenoura', tempo: 45, dificuldade: 'fácil' },
  { id: 2, nome: 'Risoto de cogumelos', tempo: 60, dificuldade: 'média' },
  { id: 3, nome: 'Salada de grão-de-bico', tempo: 20, dificuldade: 'fácil' }
];
function filtrarReceitas(lista, termo, dificuldade, favoritos, somenteFavoritos) {
  const busca = normalizar(termo.trim());
  return lista.filter(receita =>
    normalizar(receita.nome).includes(busca) &&
    (dificuldade === 'todas' || receita.dificuldade === dificuldade) &&
    (!somenteFavoritos || favoritos.has(receita.id))
  );
}
console.log(filtrarReceitas(receitas, 'bolo', 'todas', new Set(), false)
  .map(r => r.nome));""",
"example2_explanation": "A função de filtro é a mesma ideia de visiveis, agora pura e parametrizada, testável sem tela. Reconhecer esse núcleo reutilizável é sinal de maturidade: você para de escrever cada tela do zero e passa a compor soluções a partir de padrões dominados.",
"hands_on": [
"Monte a página com busca, seletor de nível, botões, aviso com aria-live e resultados.",
"Carregue os cursos e combine busca, nível e somente favoritos ao mesmo tempo.",
"Favorite dois cursos, recarregue a página e confirme a persistência.",
"Desligue a rede, recarregue os dados e use o botão de recarregar para recuperar.",
"Navegue por tudo só com teclado, conferindo foco visível e aria-pressed.",
"Busque um termo inexistente e confira a mensagem de nenhum curso."],
"exercise": "Adicione ordenação por título e por nível ao explorador, com seletor próprio, mantendo estado, derivação sobre cópia e contagem corretos. A ordenação deve combinar com busca, nível e favoritos sem quebrar nenhum deles.",
"solution_code": """// No estado: ordem: 'titulo'
// Em visiveis(), após o filter:
function ordenarCursos(lista, ordem) {
  const copia = [...lista];
  if (ordem === 'nivel') {
    const peso = { iniciante: 1, 'intermediário': 2, 'avançado': 3 };
    copia.sort((a, b) => peso[a.nivel] - peso[b.nivel] ||
      a.titulo.localeCompare(b.titulo, 'pt-BR'));
  } else {
    copia.sort((a, b) => a.titulo.localeCompare(b.titulo, 'pt-BR'));
  }
  return copia;
}
// No seletor de ordem:
const seletorOrdem = document.querySelector('#ordem');
seletorOrdem.addEventListener('change', () => {
  estado.ordem = seletorOrdem.value;
  renderizar();
});""",
"solution_explanation": "A ordenação atua sobre cópia da lista filtrada e usa pesos para os níveis, com título como desempate. Ela entra na derivação sem tocar nos outros critérios. O critério de acerto é combinar busca, nível, favoritos e ordem ao mesmo tempo, com a contagem sempre refletindo o resultado final.",
"challenge": "Publique o projeto com uma página de apresentação, README explicando arquitetura e decisões, e uma lista de melhorias futuras priorizada. Compartilhar o trabalho faz parte de aprender em público.",
"common_error": "Erro comum no projeto final: tentar escrever tudo de uma vez e só testar no fim, sem saber qual camada quebrou. Diagnostique construindo em camadas testáveis — dados fixos, depois fetch, depois filtros, depois favoritos — conferindo cada uma antes de somar a próxima. Arquitetura boa também é estratégia de depuração.",
"quiz": [
{"question": "Qual padrão arquitetural sustenta o projeto final?", "answer": "Estado único, derivação pura e renderização a partir do estado.", "explanation": "É o mesmo padrão dos projetos anteriores, agora completo."},
{"question": "Por que favoritos usam Set persistido?", "answer": "Unicidade, presença rápida e sobrevivência ao recarregar.", "explanation": "O Set é convertido para array ao salvar no localStorage."},
{"question": "Quais são bons próximos passos após a trilha?", "answer": "Testes, um framework, TypeScript e projetos próprios publicados.", "explanation": "A base conceitual já está construída; agora é aprofundar e praticar."}],
"summary": "O projeto final integra estado, busca normalizada, filtros, fetch com cancelamento e erros, favoritos persistidos, segurança e acessibilidade numa aplicação só. Você percorreu da primeira variável a uma arquitetura completa de interface. Parabéns pela trilha concluída.",
"next_bridge": "A trilha de JavaScript termina aqui, mas o caminho continua: construa projetos próprios, aprenda testes e um framework, estude TypeScript e publique seu trabalho. Cada projeto novo reaproveita estado, derivação e renderização que você dominou. Bons códigos, e até o próximo nível."
},
]
