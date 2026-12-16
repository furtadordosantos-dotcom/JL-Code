# -*- coding: utf-8 -*-
"""Aulas 26 a 50 de JavaScript das apostilas do JL Code."""

LESSONS = [
    {
        "number": 26,
        "title": "push e pop",
        "objective": "Ao final desta aula, você saberá adicionar itens ao fim de um array com push e remover o último item com pop, aproveitando os valores que esses métodos retornam. Você também entenderá que os dois alteram o array original, em vez de criar uma cópia.",
        "explanation": [
            "Na aula anterior, você criou arrays com uma quantidade fixa de itens, mas listas reais mudam o tempo todo: um produto entra no carrinho, uma tarefa é concluída, uma música é adicionada à fila. O método push resolve a entrada de itens pelo fim do array. Ao escrever lista.push('leite'), você está dizendo ao JavaScript: coloque este valor depois do último elemento atual. É possível adicionar vários valores de uma só vez, separando-os por vírgulas, e eles entram na ordem em que foram escritos. Um detalhe que surpreende iniciantes é o retorno do push: ele não devolve o array atualizado, e sim o novo comprimento da lista, um número. Guardar esse retorno pode ser útil, por exemplo, para mostrar quantos itens o carrinho passou a ter.",
            "O parceiro do push é o pop, que remove o último elemento do array e o devolve para você usar. Essa devolução é a parte mais valiosa do método: em vez de apenas apagar o item, você pode capturá-lo numa variável, exibi-lo numa mensagem de confirmação ou guardá-lo em outro lugar. Pense numa pilha de pratos: o push coloca um prato no topo e o pop retira exatamente o prato do topo, nunca um do meio. Por isso, push e pop formam a base da estrutura chamada pilha, usada, por exemplo, no botão de voltar do navegador e no desfazer de editores de texto. Se o array estiver vazio, o pop não lança erro: ele simplesmente retorna undefined, o que permite testar se ainda havia algo para remover.",
            "Os dois métodos modificam o array original, comportamento chamado de mutação. Isso significa que, depois de lista.push('pão'), a própria variável lista já contém o novo item, sem necessidade de reatribuir nada. Essa característica também explica por que declaramos o array com const e mesmo assim conseguimos alterá-lo: o const impede trocar a variável por outro array, mas não congela o conteúdo da lista. Confundir essas duas coisas é fonte frequente de dúvida. Outro ponto importante é o desempenho e a simplicidade: trabalhar na ponta final do array é a operação mais direta, pois nenhum outro elemento precisa mudar de posição, ao contrário do que acontece quando inserimos itens no começo da lista, assunto da próxima aula.",
            "Na prática, combine push e pop com condições e laços para modelar situações reais. Você pode encher uma lista dentro de um for, usando push a cada volta, em vez de declarar todos os itens de antemão. Também pode esvaziar uma pilha com um while que continua enquanto o pop retornar algo diferente de undefined. Ao depurar, exiba o array inteiro com console.log depois de cada operação e confira o comprimento com a propriedade length: se o comprimento não mudou como esperado, provavelmente você chamou o método no array errado ou confundiu o retorno do push com o próprio array. Dominar essa dupla é o primeiro passo para manipular coleções de verdade, e não apenas lê-las.",
        ],
        "code": """const compras = ["arroz", "feijão", "café"];
console.log(compras.length); // Saída: 3

const novoTotal = compras.push("leite", "ovos");
console.log(novoTotal); // Saída: 5
console.log(compras); // Saída: ["arroz", "feijão", "café", "leite", "ovos"]

const removido = compras.pop();
console.log(removido); // Saída: ovos
console.log(compras); // Saída: ["arroz", "feijão", "café", "leite"]

const vazia = [];
console.log(vazia.pop()); // Saída: undefined""",
        "code_explanation": [
            "`const compras = [...]` — cria a lista inicial com três itens; mesmo sendo const, o conteúdo pode mudar.",
            "`compras.push(\"leite\", \"ovos\")` — adiciona os dois itens ao fim, na ordem escrita, e retorna o novo comprimento, 5.",
            "`const novoTotal = ...` — guarda esse retorno numérico; repare que ele não é o array, e sim a quantidade de itens.",
            "`const removido = compras.pop()` — remove o último item, 'ovos', e guarda o valor removido para uso posterior.",
            "`vazia.pop()` — num array vazio, o pop retorna undefined em vez de gerar erro, o que facilita testar pilhas vazias.",
        ],
        "example2_title": "Aplicando no histórico de páginas visitadas",
        "example2_context": "Um site de receitas quer guardar as páginas que a pessoa visitou para oferecer um botão de voltar. Cada nova página entra no fim do histórico, e o botão de voltar retira a página mais recente, exatamente o comportamento de uma pilha.",
        "code2": """const historico = [];
historico.push("início");
historico.push("receitas");
historico.push("bolo de cenoura");
console.log(historico); // Saída: ["início", "receitas", "bolo de cenoura"]

const paginaAtual = historico.pop();
console.log(`Saindo de: ${paginaAtual}`); // Saída: Saindo de: bolo de cenoura
console.log(`Voltando para: ${historico[historico.length - 1]}`); // Saída: Voltando para: receitas""",
        "example2_explanation": "Aqui o push é chamado três vezes, uma para cada navegação, mostrando que a lista pode crescer aos poucos conforme os acontecimentos, e não apenas na declaração. O pop retira a página atual e o valor retornado alimenta a mensagem de saída. Para saber qual é a nova página atual sem removê-la, acessamos o último índice com historico.length - 1, pois os índices começam em zero. Essa combinação de push, pop e leitura do último elemento é o esqueleto de qualquer funcionalidade de desfazer ou de voltar.",
        "hands_on": [
            "Abra o console do navegador, declare const mochila = ['caderno', 'caneta'] e exiba mochila.length para confirmar que são 2 itens.",
            "Adicione 'garrafa' com mochila.push('garrafa') e observe que o console mostra o número 3, o novo comprimento, e não a lista.",
            "Exiba a lista inteira com console.log(mochila) e confirme que 'garrafa' entrou no fim, depois de 'caneta'.",
            "Guarde o retorno de mochila.pop() numa variável chamada retirado e exiba essa variável; ela deve mostrar 'garrafa'.",
            "Chame mochila.pop() mais duas vezes, exibindo a lista após cada chamada, até ela ficar vazia.",
            "Chame mochila.pop() uma última vez na lista vazia e confirme que o retorno é undefined, sem nenhum erro no console.",
        ],
        "exercise": "Crie um array chamado tarefas com os itens 'estudar', 'treinar' e 'ler'. Adicione 'cozinhar' e 'dormir' usando um único push com dois argumentos. Depois, remova o último item guardando-o numa variável chamada ultimaTarefa, e exiba a lista final, o comprimento final e o item removido, nessa ordem.",
        "solution_code": """const tarefas = ["estudar", "treinar", "ler"];
tarefas.push("cozinhar", "dormir");
const ultimaTarefa = tarefas.pop();
console.log(tarefas); // Saída: ["estudar", "treinar", "ler", "cozinhar"]
console.log(tarefas.length); // Saída: 4
console.log(ultimaTarefa); // Saída: dormir""",
        "solution_explanation": "A solução usa um único push com dois argumentos, que entram na ordem escrita, levando a lista a cinco itens. Em seguida, o pop remove 'dormir' e o valor retornado é guardado em ultimaTarefa, em vez de ser descartado. O acerto se confere por três sinais: a lista final tem quatro itens terminando em 'cozinhar', o comprimento exibido é 4 e o item removido é 'dormir'. Se você chamou push duas vezes separadas, o resultado também está correto; o essencial é a ordem final dos itens.",
        "challenge": "Modele uma pilha de desfazer de um editor: comece com const acoes = [] e registre as ações 'digitar', 'colar' e 'apagar' com push. Depois, escreva um laço while que desfaça as ações uma a uma com pop, exibindo 'Desfazendo: ...' para cada uma, até a pilha esvaziar. A ordem exibida deve ser a inversa da ordem de registro.",
        "common_error": "O erro mais comum é esperar que o push retorne o array atualizado e escrever algo como const novaLista = lista.push('item'), para depois tentar usar novaLista como lista. O resultado é um número, e qualquer tentativa de acessar novaLista[0] ou novaLista.length se comporta de forma estranha. Para diagnosticar, exiba o retorno com console.log e confira o tipo com typeof: será 'number'. A correção é simples: chame lista.push('item') sem guardar o retorno, ou guarde-o sabendo que ele representa apenas o novo comprimento da lista original, que já foi alterada no lugar.",
        "quiz": [
            {
                "question": "O que o método push retorna depois de adicionar um item?",
                "answer": "O novo comprimento do array, um número.",
                "explanation": "O push altera o array original e devolve quantos itens ele passou a ter, não uma cópia da lista.",
            },
            {
                "question": "O que acontece ao chamar pop num array vazio?",
                "answer": "Ele retorna undefined, sem lançar erro.",
                "explanation": "Como não há item para remover, o JavaScript devolve undefined, o que permite testar se a pilha esvaziou.",
            },
            {
                "question": "Por que conseguimos usar push num array declarado com const?",
                "answer": "Porque o const impede reatribuir a variável, mas não congela o conteúdo do array.",
                "explanation": "A variável continua apontando para o mesmo array; apenas os itens dentro dele mudam com push e pop.",
            },
        ],
        "summary": "Você aprendeu a fazer uma lista crescer pelo fim com push, que aceita vários valores de uma vez e retorna o novo comprimento. Também viu que o pop remove e devolve o último item, retornando undefined quando a lista está vazia. Os dois métodos alteram o array original, mesmo declarado com const, e juntos formam o comportamento de pilha usado em históricos e no desfazer.",
        "next_bridge": "Push e pop trabalham na ponta final da lista, mas e quando precisamos mexer no começo ou no meio dela? Na próxima aula, shift, unshift e splice vão permitir remover o primeiro item, inserir no início e cortar ou substituir trechos em qualquer posição.",
    },
    {
        "number": 27,
        "title": "shift, unshift e splice",
        "objective": "Ao final desta aula, você saberá remover o primeiro item de um array com shift, inserir itens no início com unshift e usar o splice para remover, inserir e substituir elementos em qualquer posição. Você também reconhecerá quando essas operações custam mais caro que push e pop.",
        "explanation": [
            "Se push e pop trabalham no fim da lista, shift e unshift são os espelhos deles no começo. O unshift insere um ou mais valores no início do array, empurrando todos os itens existentes uma posição para a frente, e retorna o novo comprimento, assim como o push. O shift faz o caminho contrário: remove o primeiro elemento e o devolve, deslocando os demais para trás e renumerando os índices. Esse comportamento é perfeito para modelar uma fila de atendimento, em que a primeira pessoa a chegar é a primeira a ser chamada: quem entra vai para o fim com push, e quem é atendido sai pelo começo com shift. Num array vazio, o shift retorna undefined, igual ao pop.",
            "Existe um custo escondido nessas operações: como todos os elementos mudam de índice, o JavaScript precisa mover cada um deles na memória. Numa lista com poucos itens, isso é imperceptível, mas numa lista com dezenas de milhares de elementos, chamar shift repetidamente pode ficar lento. Por isso, quando a ordem de saída não importa, prefira pop; reserve shift e unshift para quando a lógica realmente pede o começo da lista, como filas, listas de prioridade simples ou o item mais antigo de um histórico. Conhecer esse custo ajuda a escolher a ferramenta certa em vez de usar sempre a mesma.",
            "O splice é o canivete suíço dos arrays: ele remove, insere e substitui elementos a partir de qualquer posição. A assinatura é splice(início, quantidadeParaRemover, ...itensParaInserir). O primeiro argumento diz onde começar, o segundo quantos itens remover a partir dali, e os argumentos seguintes, se existirem, são inseridos naquele ponto. O retorno é um novo array contendo os itens removidos, mesmo que seja um só, detalhe que confunde quem espera receber o item diretamente. Com quantidade zero, o splice apenas insere; com itens novos e quantidade maior que zero, ele substitui um trecho por outro. Como push e pop, o splice altera o array original.",
            "Alguns cuidados evitam surpresas com o splice. Índices negativos contam a partir do fim: splice(-1, 1) remove o último item, por exemplo. Se a quantidade a remover for maior que os itens restantes, ele remove só até o fim, sem erro. E se você esquecer o segundo argumento, o splice remove tudo do ponto inicial até o fim do array, o que raramente é a intenção. Ao depurar, exiba o array antes e depois da operação e também o retorno, lembrando que o retorno é a lista do que saiu. Com shift, unshift e splice, você passa a ter controle total sobre qualquer posição da lista, e não apenas sobre as pontas.",
        ],
        "code": """const fila = ["Ana", "Bruno", "Carla"];
const atendida = fila.shift();
console.log(atendida); // Saída: Ana
console.log(fila); // Saída: ["Bruno", "Carla"]

fila.unshift("Diego");
console.log(fila); // Saída: ["Diego", "Bruno", "Carla"]

const removidos = fila.splice(1, 1, "Elisa", "Fábio");
console.log(removidos); // Saída: ["Bruno"]
console.log(fila); // Saída: ["Diego", "Elisa", "Fábio", "Carla"]""",
        "code_explanation": [
            "`fila.shift()` — remove a primeira pessoa da fila, 'Ana', e devolve esse valor para a variável atendida.",
            "`fila.unshift(\"Diego\")` — insere 'Diego' no início, empurrando 'Bruno' e 'Carla' uma posição para a frente.",
            "`fila.splice(1, 1, \"Elisa\", \"Fábio\")` — a partir do índice 1, remove 1 item e insere 'Elisa' e 'Fábio' naquele ponto.",
            "`const removidos = ...` — o splice retorna um array com os itens removidos, aqui apenas ['Bruno'], mesmo sendo um único item.",
            "`console.log(fila)` — confirma o estado final: o array original foi alterado no lugar por todas as operações.",
        ],
        "example2_title": "Aplicando na agenda de compromissos do dia",
        "example2_context": "Uma pessoa organiza os compromissos do dia numa lista. Um compromisso urgente precisa entrar no início, outro foi cancelado no meio da tarde e um novo compromisso deve ser encaixado numa posição específica, sem refazer a lista inteira.",
        "code2": """const agenda = ["dentista", "mercado", "academia", "cinema"];
agenda.unshift("reunião urgente");
console.log(agenda); // Saída: ["reunião urgente", "dentista", "mercado", "academia", "cinema"]

const cancelado = agenda.splice(3, 1);
console.log(cancelado); // Saída: ["academia"]
console.log(agenda); // Saída: ["reunião urgente", "dentista", "mercado", "cinema"]

agenda.splice(2, 0, "farmácia");
console.log(agenda); // Saída: ["reunião urgente", "dentista", "farmácia", "mercado", "cinema"]""",
        "example2_explanation": "O unshift coloca a reunião urgente na frente de tudo, como pede a situação. Depois, o splice(3, 1) remove apenas a 'academia', que estava no índice 3 após a inserção, e devolve um array com o item cancelado, útil para exibir uma confirmação. Por fim, splice(2, 0, 'farmácia') usa quantidade zero para apenas inserir, sem remover nada, encaixando a farmácia antes do mercado. Repare que cada operação muda os índices dos itens seguintes, por isso conferimos a lista entre uma operação e outra.",
        "hands_on": [
            "No console, crie const senhas = [101, 102, 103] e chame senhas.shift(), guardando o retorno e exibindo a lista restante.",
            "Adicione uma senha prioritária com senhas.unshift(100) e confirme que ela assumiu o índice 0.",
            "Use senhas.splice(1, 1) para remover o segundo item e observe que o retorno é um array, não um número solto.",
            "Insira a senha 105 na posição 1 sem remover nada, com senhas.splice(1, 0, 105), e exiba a lista completa.",
            "Substitua o último item usando splice com índice negativo: senhas.splice(-1, 1, 999) e confira o resultado.",
            "Teste senhas.splice(1) numa cópia da lista e observe que tudo a partir do índice 1 é removido; anote por que o segundo argumento importa.",
        ],
        "exercise": "Crie o array const letras = ['a', 'b', 'c', 'd', 'e']. Remova a primeira letra com shift guardando-a numa variável. Insira 'z' no início com unshift. Depois, com um único splice, substitua as letras 'c' e 'd' por 'x' e 'y'. Exiba a letra removida e a lista final.",
        "solution_code": """const letras = ["a", "b", "c", "d", "e"];
const primeira = letras.shift();
letras.unshift("z");
letras.splice(2, 2, "x", "y");
console.log(primeira); // Saída: a
console.log(letras); // Saída: ["z", "b", "x", "y", "e"]""",
        "solution_explanation": "Depois do shift e do unshift, a lista é ['z', 'b', 'c', 'd', 'e'], ou seja, as letras 'c' e 'd' ocupam os índices 2 e 3. Por isso o splice começa no índice 2, remove 2 itens e insere 'x' e 'y' no lugar, produzindo ['z', 'b', 'x', 'y', 'e']. O critério de acerto é a letra removida ser 'a' e a lista final ter cinco itens nessa ordem. Confira sempre os índices depois de cada operação antes de montar o splice, pois esse é o ponto onde a maioria dos erros acontece: um índice deslocado substitui o trecho errado sem gerar nenhum aviso.",
        "challenge": "Simule a fila de um caixa: comece com ['João', 'Maria', 'Pedro'], adicione 'Luísa' ao fim, atenda as duas primeiras pessoas com shift exibindo quem foi atendido, e insira 'Carlos' como prioritário na segunda posição usando splice sem remover ninguém. Exiba a fila final e quantas pessoas restam.",
        "common_error": "O erro clássico é tratar o retorno do splice como se fosse o item removido, escrevendo const removido = lista.splice(0, 1) e depois exibindo removido esperando um texto, quando na verdade aparece um array com um elemento dentro. O diagnóstico é exibir typeof removido ou usar Array.isArray(removido), que retorna true. Se você precisa do item em si, acesse removido[0] ou desestruture com const [removido] = lista.splice(0, 1). Outro deslize frequente é esquecer o segundo argumento do splice e apagar metade da lista sem querer; sempre declare explicitamente quantos itens quer remover, mesmo que seja zero.",
        "quiz": [
            {
                "question": "Qual método remove e devolve o primeiro item de um array?",
                "answer": "O shift.",
                "explanation": "O shift retira o elemento do índice 0, desloca os demais para trás e retorna o valor removido.",
            },
            {
                "question": "O que splice(2, 0, 'novo') faz?",
                "answer": "Insere 'novo' no índice 2 sem remover nenhum item.",
                "explanation": "O segundo argumento é a quantidade a remover; com zero, o splice apenas insere os itens informados.",
            },
            {
                "question": "O que o splice retorna?",
                "answer": "Um novo array com os itens removidos.",
                "explanation": "Mesmo removendo um único item, o retorno é um array; se nada foi removido, é um array vazio.",
            },
        ],
        "summary": "Você aprendeu a mexer no começo da lista com shift, que remove e devolve o primeiro item, e unshift, que insere no início e retorna o novo comprimento. Também dominou o splice, capaz de remover, inserir e substituir trechos em qualquer posição, sempre retornando um array com o que saiu. Ficou claro ainda que operações no início deslocam todos os índices, o que pede um pouco mais de cuidado e pode custar desempenho em listas grandes.",
        "next_bridge": "Até aqui, todos os métodos alteraram o array original. Na próxima aula, você verá o caminho oposto: slice, concat e o espalhamento criam listas novas a partir das existentes, preservando os dados de origem intactos.",
    },
    {
        "number": 28,
        "title": "slice, concat e espalhamento de arrays",
        "objective": "Ao final desta aula, você saberá copiar trechos de um array com slice, juntar listas com concat e com o operador de espalhamento, sem alterar os arrays originais. Você também entenderá a diferença entre copiar a lista e copiar os itens dentro dela.",
        "explanation": [
            "Nem sempre queremos modificar a lista original. Às vezes, precisamos de um trecho dela para exibir, ou de uma combinação de duas listas para um relatório, mantendo as fontes intactas. O método slice faz exatamente isso: slice(início, fim) devolve um novo array com os itens do índice inicial até um antes do índice final, sem tocar no original. O fim é exclusivo, ou seja, slice(1, 3) traz os itens dos índices 1 e 2. Omitindo o fim, a cópia vai até o último item; omitindo os dois argumentos, slice() copia o array inteiro, uma forma simples de duplicar uma lista antes de alterá-la com sort ou splice, por exemplo.",
            "Para juntar arrays, o método concat recebe uma ou mais listas, ou valores soltos, e devolve um novo array com tudo concatenado na ordem informada. Os arrays de origem permanecem inalterados, o que é ótimo quando eles representam dados que não devem mudar, como o cardápio fixo de uma lanchonete. O concat também achata apenas um nível: se você passar um array, os itens dele entram individualmente, mas arrays dentro de arrays continuam aninhados. Vale notar que concat não é o mesmo que push: o push altera a lista e retorna um número, enquanto o concat cria uma lista nova e a retorna.",
            "A sintaxe moderna para essas tarefas é o operador de espalhamento, os três pontos dentro de um novo array: [...listaA, ...listaB]. Ele 'despeja' os itens de cada lista no novo array, e permite misturar valores soltos no meio, como ['início', ...itens, 'fim']. O espalhamento também serve para copiar uma lista com [...original] e para inserir um item no meio sem splice, combinando slice com spread. A leitura fica muito clara: o novo array é montado item a item, na ordem escrita. É a forma preferida hoje para combinar e copiar arrays em código novo, embora concat continue válido e apareça em códigos mais antigos.",
            "Um aviso importante: slice, concat e espalhamento fazem uma cópia rasa. A nova lista é independente, então adicionar ou remover itens dela não afeta a original. Porém, se os itens forem objetos, as duas listas apontam para os mesmos objetos; alterar uma propriedade de um objeto aparece nas duas. Para listas de números e textos, isso não é problema, mas com objetos é preciso copiar também cada item quando a independência total importa, assunto que retomaremos ao falar de imutabilidade. Enquanto isso, a regra prática é: quer preservar o original, copie antes de mexer; quer apenas ler um trecho ou combinar listas, use slice, concat ou espalhamento e deixe a fonte em paz.",
        ],
        "code": """const semana = ["segunda", "terça", "quarta", "quinta", "sexta"];
const meioDaSemana = semana.slice(1, 4);
console.log(meioDaSemana); // Saída: ["terça", "quarta", "quinta"]
console.log(semana); // Saída: ["segunda", "terça", "quarta", "quinta", "sexta"]

const fimDeSemana = ["sábado", "domingo"];
const semanaCompleta = semana.concat(fimDeSemana);
console.log(semanaCompleta.length); // Saída: 7

const copia = [...semana];
copia.push("feriado");
console.log(copia.length); // Saída: 6
console.log(semana.length); // Saída: 5""",
        "code_explanation": [
            "`semana.slice(1, 4)` — copia os índices 1, 2 e 3; o índice 4 fica de fora porque o fim é exclusivo.",
            "`console.log(semana)` — prova que o slice não alterou o array original, que continua com os cinco dias.",
            "`semana.concat(fimDeSemana)` — cria um novo array com os sete dias, sem modificar nenhuma das duas listas de origem.",
            "`const copia = [...semana]` — o espalhamento despeja os itens de semana num array novo e independente.",
            "`copia.push(\"feriado\")` — altera só a cópia; o comprimento de semana continua 5, confirmando a independência das listas.",
        ],
        "example2_title": "Aplicando na junção de duas turmas",
        "example2_context": "Uma escola de idiomas vai juntar a turma da manhã com a turma da tarde para uma aula especial, mas precisa manter as listas originais separadas para as aulas regulares. Além disso, quer destacar os três primeiros alunos da lista combinada para uma apresentação.",
        "code2": """const turmaManha = ["Beatriz", "Caio", "Duda"];
const turmaTarde = ["Enzo", "Fernanda"];
const aulaEspecial = [...turmaManha, ...turmaTarde, "convidado: Gabriel"];
console.log(aulaEspecial);
// Saída: ["Beatriz", "Caio", "Duda", "Enzo", "Fernanda", "convidado: Gabriel"]

const apresentadores = aulaEspecial.slice(0, 3);
console.log(apresentadores); // Saída: ["Beatriz", "Caio", "Duda"]
console.log(turmaManha); // Saída: ["Beatriz", "Caio", "Duda"]""",
        "example2_explanation": "O espalhamento monta a lista da aula especial despejando as duas turmas em sequência e ainda aceita um valor solto no fim, o convidado, algo que o concat também faria, mas com leitura menos direta. Em seguida, slice(0, 3) recorta os três primeiros nomes para a apresentação sem tocar na lista combinada. As turmas originais seguem intactas, prontas para as aulas regulares. Esse padrão, combinar com spread e recortar com slice, aparece o tempo todo em telas que mostram 'os primeiros itens' de uma lista maior.",
        "hands_on": [
            "No console, crie const cores = ['vermelho', 'verde', 'azul', 'amarelo'] e exiba cores.slice(1, 3), conferindo quais cores aparecem.",
            "Exiba cores.slice(2) e cores.slice(-2), observando que o índice negativo conta a partir do fim da lista.",
            "Junte cores com ['roxo', 'rosa'] usando concat, guarde o resultado numa variável e confirme que cores continua com 4 itens.",
            "Repita a junção usando espalhamento, [...cores, 'roxo', 'rosa'], e compare o resultado com o do concat.",
            "Copie cores com [...cores], faça push de 'preto' na cópia e exiba os comprimentos das duas listas para provar a independência.",
            "Monte uma lista nova com um item no meio sem usar splice: [...cores.slice(0, 2), 'laranja', ...cores.slice(2)] e exiba o resultado.",
        ],
        "exercise": "Crie const frutas = ['maçã', 'banana', 'uva', 'pera', 'manga']. Usando slice, obtenha apenas as três frutas do meio. Depois, crie uma nova lista chamada feira que combine todas as frutas com 'abacaxi' no início e 'kiwi' no fim, usando espalhamento. Exiba as três listas e confirme que frutas não mudou.",
        "solution_code": """const frutas = ["maçã", "banana", "uva", "pera", "manga"];
const doMeio = frutas.slice(1, 4);
const feira = ["abacaxi", ...frutas, "kiwi"];
console.log(doMeio); // Saída: ["banana", "uva", "pera"]
console.log(feira); // Saída: ["abacaxi", "maçã", "banana", "uva", "pera", "manga", "kiwi"]
console.log(frutas); // Saída: ["maçã", "banana", "uva", "pera", "manga"]""",
        "solution_explanation": "O slice(1, 4) recorta os índices 1, 2 e 3, que são exatamente as três frutas do meio, lembrando que o fim é exclusivo. O espalhamento monta a feira colocando 'abacaxi' antes de despejar todas as frutas e 'kiwi' depois, numa única expressão legível. O critério de acerto é triplo: doMeio com três itens, feira com sete na ordem pedida e frutas intacta com cinco. Se a sua feira saiu sem o abacaxi no início, provavelmente você espalhou as frutas antes de escrever o valor solto.",
        "challenge": "Dada a lista const numeros = [10, 20, 30, 40, 50], crie uma nova lista sem o número 30, usando apenas slice e espalhamento, sem splice e sem alterar a original. Depois, crie outra lista com os números duplicados no sentido de repetidos: os cinco originais seguidos dos mesmos cinco outra vez.",
        "common_error": "O erro mais frequente é confundir slice com splice, por causa dos nomes parecidos. O splice altera o original e o segundo argumento é uma quantidade; o slice não altera nada e o segundo argumento é o índice final exclusivo. Quem escreve lista.slice(1, 1) esperando remover um item não remove nada e recebe um array vazio, pois o início e o fim são iguais. Para diagnosticar, exiba a lista original depois da operação: se ela não mudou, você usou slice. Guarde a associação: sPLice mexe na lista, como uma emenda; slice é só uma fatia de leitura, como cortar uma fatia de bolo sem desmontar o bolo.",
        "quiz": [
            {
                "question": "O que ['a', 'b', 'c', 'd'].slice(1, 3) retorna?",
                "answer": "['b', 'c'].",
                "explanation": "O slice copia do índice inicial até um antes do índice final, pois o fim é exclusivo.",
            },
            {
                "question": "O concat altera os arrays originais?",
                "answer": "Não, ele cria e retorna um novo array.",
                "explanation": "Tanto concat quanto slice e espalhamento preservam as listas de origem, diferente de push e splice.",
            },
            {
                "question": "Como copiar um array usando espalhamento?",
                "answer": "Escrevendo [...original] dentro de um novo array.",
                "explanation": "Os três pontos despejam os itens do original numa lista nova e independente quanto à adição e remoção de itens.",
            },
        ],
        "summary": "Você aprendeu a recortar trechos com slice, lembrando que o índice final fica de fora, e a juntar listas com concat ou com o espalhamento de três pontos. Essas três ferramentas criam arrays novos e preservam os originais, o que permite exibir partes de uma lista ou combinar fontes sem destruí-las. Também ficou o aviso da cópia rasa: a lista nova é independente, mas objetos dentro dela continuam compartilhados.",
        "next_bridge": "Copiar e combinar listas é útil, mas o trabalho mais comum com arrays é percorrer item por item para exibir, somar ou conferir algo. Na próxima aula, o forEach vai substituir o laço manual por uma forma direta de visitar cada elemento.",
    },
    {
        "number": 29,
        "title": "forEach: percorrendo arrays",
        "objective": "Ao final desta aula, você saberá percorrer um array com forEach executando uma função para cada item, usando o valor, o índice e a própria lista quando necessário. Você também saberá em quais situações o forEach não é a ferramenta certa.",
        "explanation": [
            "Percorrer um array significa visitar cada item, um de cada vez, para fazer algo com ele: exibir um nome, somar um preço, marcar uma presença. O método forEach recebe uma função e a chama uma vez para cada elemento, na ordem dos índices. Essa função, chamada de callback, recebe até três informações: o item atual, o índice dele e o array inteiro. Na maioria das vezes, só o item importa, mas o índice é útil para numerar linhas, como numa lista de chamada, e o array completo ajuda em comparações com o tamanho total. Usar arrow function deixa a escrita curta e legível: precos.forEach(preco => console.log(preco)).",
            "Diferente de map e filter, que você verá em seguida, o forEach não retorna nada útil: o retorno dele é sempre undefined. Ele existe para efeitos colaterais, isto é, ações como exibir na tela, acumular uma soma numa variável externa ou atualizar elementos da página. Se a sua intenção é produzir uma nova lista transformada, o forEach é a ferramenta errada, e forçar esse uso com push dentro do callback é sinal de que map resolveria melhor. Também não é possível interromper o forEach no meio com break: ele sempre visita todos os itens. Quando você precisa parar ao encontrar algo, prefira um laço for clássico ou métodos como find e some, que param sozinhos.",
            "Um cuidado importante é não alterar o array enquanto o percorre com forEach, adicionando ou removendo itens no meio do caminho. Isso pode fazer itens serem pulados ou visitados duas vezes, gerando comportamentos difíceis de depurar. Se precisar montar uma lista nova a partir da percorrida, acumule os resultados num array separado ou, melhor ainda, use map ou filter. Outro detalhe: o forEach ignora posições vazias de arrays esparsos, aqueles com buracos criados ao pular índices, enquanto um laço for comum visitaria essas posições como undefined. Na prática do dia a dia, com listas normais e completas, esse detalhe raramente aparece, mas explica diferenças estranhas em códigos antigos.",
            "O forEach brilha quando cada item pede uma ação individual e independente: renderizar cartões de produtos, aplicar um desconto exibindo o novo preço, enviar uma mensagem para cada aluno. Combinado com template strings, ele monta linhas numeradas e formatadas com pouco código. Para depurar, coloque um console.log dentro do callback mostrando item e índice; se algum item não aparecer, verifique se a lista realmente o contém e se você não está chamando forEach num valor que não é array, como um objeto ou o retorno de querySelectorAll antigo. Dominar o forEach é dominar a leitura de listas, base para os métodos de transformação das próximas aulas.",
        ],
        "code": """const precos = [19.9, 49.9, 9.9];
let total = 0;

precos.forEach((preco, indice) => {
  total += preco;
  console.log(`Item ${indice + 1}: R$ ${preco.toFixed(2)}`);
});
// Saída:
// Item 1: R$ 19.90
// Item 2: R$ 49.90
// Item 3: R$ 9.90

console.log(`Total: R$ ${total.toFixed(2)}`); // Saída: Total: R$ 79.70""",
        "code_explanation": [
            "`precos.forEach((preco, indice) => {...})` — chama a função uma vez para cada preço, entregando o valor e a posição dele.",
            "`total += preco` — acumula a soma numa variável externa, um efeito colateral típico do forEach, que não retorna valor.",
            "`indice + 1` — converte o índice, que começa em zero, numa numeração humana que começa em um.",
            "`preco.toFixed(2)` — formata o número com duas casas decimais, como se espera de um preço em reais.",
            "`console.log` do total — depois do forEach, a variável total já guarda a soma completa dos três itens.",
        ],
        "example2_title": "Aplicando na chamada de uma turma",
        "example2_context": "Uma professora quer exibir a lista de chamada numerada e contar quantos alunos faltaram. A lista de presença guarda objetos com nome e um campo indicando se o aluno está presente, e o forEach visita cada um para montar a exibição e a contagem.",
        "code2": """const chamada = [
  { nome: "Alice", presente: true },
  { nome: "Bruno", presente: false },
  { nome: "Clara", presente: true },
];
let faltas = 0;

chamada.forEach((aluno, indice) => {
  const marca = aluno.presente ? "presente" : "FALTOU";
  if (!aluno.presente) faltas++;
  console.log(`${indice + 1}. ${aluno.nome} - ${marca}`);
});
// Saída:
// 1. Alice - presente
// 2. Bruno - FALTOU
// 3. Clara - presente

console.log(`Total de faltas: ${faltas}`); // Saída: Total de faltas: 1""",
        "example2_explanation": "Cada item da lista é um objeto, e o callback acessa suas propriedades para decidir a marca exibida com o operador ternário. O contador de faltas vive fora do forEach e é incrementado quando necessário, mostrando o padrão de acumulação com efeito colateral. Repare que não criamos lista nova nenhuma: o objetivo era exibir e contar, exatamente o tipo de tarefa para a qual o forEach foi feito. Se quiséssemos apenas os nomes dos faltosos numa nova lista, o filter da aula 31 seria o caminho mais direto.",
        "hands_on": [
            "No console, crie const frutas = ['maçã', 'banana', 'uva'] e percorra com frutas.forEach(fruta => console.log(fruta)).",
            "Repita a travessia incluindo o índice e exiba linhas no formato '0: maçã', depois ajuste para começar a numeração em 1.",
            "Crie const notas = [7, 8.5, 6, 9] e use forEach para acumular a soma numa variável, exibindo o total ao final.",
            "Calcule a média dividindo a soma por notas.length e exiba o resultado com duas casas decimais.",
            "Tente guardar o retorno do forEach numa variável e exiba essa variável, confirmando que ela é undefined.",
            "Percorra uma lista de nomes exibindo cada um em letras maiúsculas com toUpperCase, sem alterar a lista original.",
        ],
        "exercise": "Dada a lista const produtos = ['teclado', 'mouse', 'monitor', 'cadeira'], use forEach para exibir cada produto numerado a partir de 1, no formato '1 - teclado'. Ao mesmo tempo, conte quantos produtos têm mais de 5 letras e exiba essa contagem ao final.",
        "solution_code": """const produtos = ["teclado", "mouse", "monitor", "cadeira"];
let longos = 0;

produtos.forEach((produto, indice) => {
  console.log(`${indice + 1} - ${produto}`);
  if (produto.length > 5) longos++;
});
// Saída:
// 1 - teclado
// 2 - mouse
// 3 - monitor
// 4 - cadeira

console.log(`Com mais de 5 letras: ${longos}`); // Saída: Com mais de 5 letras: 3""",
        "solution_explanation": "O callback recebe o produto e o índice, monta a linha numerada somando 1 ao índice e verifica o comprimento do nome com produto.length. Teclado, monitor e cadeira têm mais de cinco letras, então o contador termina em 3; mouse, com exatamente cinco, fica de fora porque a condição é maior que 5, não maior ou igual. O acerto se confere pelas quatro linhas numeradas na ordem original e pela contagem final. Se a sua contagem deu 4, provavelmente você usou >= na comparação.",
        "challenge": "Dada a lista de temperaturas const temps = [22, 25, 19, 30, 27], use forEach para exibir cada temperatura com um aviso: 'agradável' para valores entre 20 e 28, 'frio' abaixo disso e 'quente' acima. Ao final, exiba quantas temperaturas foram classificadas como quentes.",
        "common_error": "O erro mais comum é tentar usar break ou return dentro do forEach para parar a travessia ao encontrar um item. O break nem sequer é permitido ali dentro, pois o callback é uma função, não um laço, e o return apenas encerra aquela chamada específica, seguindo para o próximo item normalmente. Quem precisa parar cedo deve usar um laço for comum, ou métodos como find, some e every, que interrompem a busca sozinhos. Outro deslize frequente é esperar um retorno do forEach e guardar undefined numa variável, achando que virá uma lista nova; para transformar itens, o método certo é o map, tema da próxima aula.",
        "quiz": [
            {
                "question": "Quais informações o callback do forEach recebe?",
                "answer": "O item atual, o índice dele e o array inteiro, nessa ordem.",
                "explanation": "Na prática, usa-se quase sempre só o item, e o índice quando é preciso numerar ou comparar posições.",
            },
            {
                "question": "O que o forEach retorna?",
                "answer": "Undefined; ele serve para efeitos colaterais, não para gerar uma nova lista.",
                "explanation": "Exibir, somar num acumulador externo e atualizar a página são usos típicos; transformar pede o map.",
            },
            {
                "question": "É possível interromper um forEach no meio com break?",
                "answer": "Não; ele sempre visita todos os itens.",
                "explanation": "Para parar ao encontrar algo, use um laço for ou métodos como find e some, que param sozinhos.",
            },
        ],
        "summary": "Você aprendeu a percorrer arrays com forEach, recebendo item, índice e a lista inteira em cada chamada do callback. Viu que ele não retorna valor e serve para ações como exibir, contar e acumular em variáveis externas. Também ficou claro que não dá para interrompê-lo no meio nem alterar a lista durante a travessia sem risco de comportamento estranho.",
        "next_bridge": "Percorrer para exibir é só metade do trabalho: muitas vezes queremos uma lista nova, com cada item transformado. Na próxima aula, o map vai converter preços, nomes e objetos numa nova lista, sem tocar na original.",
    },
    {
        "number": 30,
        "title": "map: transformando arrays",
        "objective": "Ao final desta aula, você saberá transformar cada item de um array com map, gerando uma nova lista do mesmo tamanho sem alterar a original. Você também reconhecerá quando usar map em vez de forEach com push.",
        "explanation": [
            "O map é o método de transformação dos arrays: ele percorre a lista, aplica uma função a cada item e monta um novo array com os resultados, na mesma ordem e com o mesmo comprimento do original. Se a lista tem dez preços, o resultado tem dez preços transformados; nenhum item some nem aparece do nada. A função que você passa deve retornar o novo valor de cada item, e é esse retorno que entra na lista nova. Por exemplo, precos.map(preco => preco * 0.9) devolve os preços com dez por cento de desconto, enquanto a lista original continua com os valores cheios, pronta para outras consultas.",
            "A diferença para o forEach é de intenção e de resultado. O forEach executa ações e não devolve nada; o map devolve uma lista nova e não deveria produzir efeitos colaterais. Quando você se pega criando um array vazio, percorrendo com forEach e fazendo push de cada item transformado, esse é o sinal clássico de que map expressaria a mesma ideia em uma linha, com menos chance de erro. Além disso, como o map retorna um array, ele pode ser encadeado com outros métodos: filtrar e depois transformar, ou transformar e depois somar com reduce, formando uma linha de produção de dados muito legível.",
            "O callback do map recebe os mesmos três argumentos do forEach: item, índice e array. O índice ajuda, por exemplo, a numerar os itens transformados ou a tratar o primeiro item de forma especial. Um cuidado essencial é sempre retornar algo em todos os caminhos da função: se você usar chaves no corpo da arrow function, precisa escrever return explicitamente, senão o item vira undefined na lista nova. Esse é o erro número um de quem começa com map: a lista resultante cheia de undefined quase sempre indica um return esquecido. Com o corpo curto, sem chaves, o retorno é automático e esse problema desaparece.",
            "O map é perfeito para converter formatos: extrair só os nomes de uma lista de objetos, formatar preços como texto, transformar graus Celsius em Fahrenheit, gerar as linhas de uma tabela a partir dos dados. Ele também é a base da renderização de listas em interfaces modernas, em que cada item de dado vira um elemento visual. Como a lista original não é alterada, você pode transformar os mesmos dados de jeitos diferentes para telas diferentes, sem medo de estragar a fonte. Sempre que a frase for 'para cada item, quero um novo valor correspondente', pense em map.",
        ],
        "code": """const precos = [100, 50, 200];
const comDesconto = precos.map(preco => preco * 0.9);
console.log(comDesconto); // Saída: [90, 45, 180]
console.log(precos); // Saída: [100, 50, 200]

const rotulos = precos.map((preco, indice) => `Produto ${indice + 1}: R$ ${preco.toFixed(2)}`);
console.log(rotulos);
// Saída: ["Produto 1: R$ 100.00", "Produto 2: R$ 50.00", "Produto 3: R$ 200.00"]""",
        "code_explanation": [
            "`precos.map(preco => preco * 0.9)` — aplica o desconto de dez por cento a cada preço e monta a nova lista de resultados.",
            "`console.log(precos)` — confirma que a lista original não foi alterada pela transformação.",
            "`(preco, indice) => ...` — o segundo argumento do callback é a posição do item, usada aqui para numerar os rótulos.",
            "`preco.toFixed(2)` — dentro da template string, formata cada preço com duas casas decimais para exibição.",
            "A lista rotulos tem o mesmo tamanho da original, três itens, apenas com valores de outro tipo: textos em vez de números.",
        ],
        "example2_title": "Aplicando na lista de alunos de um curso",
        "example2_context": "Um curso guarda os alunos como objetos com nome e nota. Para o mural da turma, a coordenação precisa de uma lista só com os nomes em letras maiúsculas e de outra lista com a situação de cada aluno, aprovado ou em recuperação, sem mexer nos dados originais.",
        "code2": """const alunos = [
  { nome: "alice", nota: 8 },
  { nome: "bruno", nota: 5.5 },
  { nome: "clara", nota: 9 },
];

const nomes = alunos.map(aluno => aluno.nome.toUpperCase());
console.log(nomes); // Saída: ["ALICE", "BRUNO", "CLARA"]

const situacoes = alunos.map(aluno =>
  aluno.nota >= 7 ? `${aluno.nome}: aprovado` : `${aluno.nome}: recuperação`
);
console.log(situacoes);
// Saída: ["alice: aprovado", "bruno: recuperação", "clara: aprovado"]""",
        "example2_explanation": "O primeiro map extrai uma única propriedade de cada objeto e a transforma, gerando uma lista de textos a partir de uma lista de objetos. O segundo map usa o operador ternário dentro do callback para decidir o texto de cada aluno conforme a nota, mostrando que a transformação pode envolver lógica, não só contas. Nos dois casos, o array alunos permanece intacto, com nomes em minúsculas e notas originais. Esse padrão de derivar listas de exibição a partir de dados brutos é exatamente o que interfaces fazem o tempo todo.",
        "hands_on": [
            "No console, crie const numeros = [1, 2, 3, 4] e gere os dobros com numeros.map(n => n * 2), exibindo o resultado.",
            "Exiba numeros em seguida e confirme que a lista original continua [1, 2, 3, 4].",
            "Transforme const nomes = ['ana', 'bia'] em maiúsculas com map e toUpperCase, guardando numa nova variável.",
            "Use o índice no map para gerar ['1. ana', '2. bia'] a partir da mesma lista de nomes.",
            "Escreva um map com chaves e sem return de propósito, observe a lista de undefined e depois corrija adicionando o return.",
            "Converta temperaturas de Celsius para Fahrenheit com map: [0, 20, 30] usando a fórmula c * 1.8 + 32 e confira os valores.",
        ],
        "exercise": "Dada a lista const produtos = [{ nome: 'caneta', preco: 2.5 }, { nome: 'caderno', preco: 15 }, { nome: 'mochila', preco: 120 }], use map para criar uma lista de textos no formato 'caneta - R$ 2.50', com o preço formatado com duas casas decimais. Exiba a nova lista e confirme que produtos não foi alterado.",
        "solution_code": """const produtos = [
  { nome: "caneta", preco: 2.5 },
  { nome: "caderno", preco: 15 },
  { nome: "mochila", preco: 120 },
];

const rotulos = produtos.map(p => `${p.nome} - R$ ${p.preco.toFixed(2)}`);
console.log(rotulos);
// Saída: ["caneta - R$ 2.50", "caderno - R$ 15.00", "mochila - R$ 120.00"]
console.log(produtos.length); // Saída: 3""",
        "solution_explanation": "Cada objeto vira um texto combinando nome e preço formatado, e a lista resultante tem os mesmos três itens, na mesma ordem. O toFixed(2) garante as duas casas decimais mesmo para valores inteiros como 15, que aparece como 15.00. O critério de acerto é a lista de rótulos exatamente no formato pedido e a lista original preservada. Se algum item saiu como undefined, faltou o retorno: confira se a arrow function está sem chaves ou com return explícito.",
        "challenge": "Dada a lista de palavras const palavras = ['sol', 'lua', 'estrela', 'mar'], use map para gerar uma lista de objetos no formato { palavra: 'sol', letras: 3 }, com a quantidade de letras de cada palavra. Depois, use outro map sobre o resultado para extrair só as quantidades de letras.",
        "common_error": "O erro clássico do map é esquecer o return ao usar chaves no corpo da função, gerando uma lista cheia de undefined. Isso acontece porque, com chaves, a arrow function se comporta como uma função comum e só devolve o que estiver depois de return. O diagnóstico é imediato: se a lista nova tem o tamanho certo, mas todos os itens são undefined, o problema é o retorno. A correção é adicionar o return ou simplificar para o corpo curto sem chaves. Outro deslize é usar map só para exibir itens, descartando o resultado; nesse caso, o forEach comunica melhor a intenção e evita criar uma lista à toa.",
        "quiz": [
            {
                "question": "O tamanho da lista gerada pelo map pode ser diferente do original?",
                "answer": "Não, o map sempre gera uma lista com o mesmo número de itens.",
                "explanation": "Cada item original produz exatamente um item transformado; para reduzir a lista, o método é o filter.",
            },
            {
                "question": "Por que um map pode gerar uma lista cheia de undefined?",
                "answer": "Porque o callback com chaves não retornou valor.",
                "explanation": "Sem return explícito, a função devolve undefined, e é isso que entra em cada posição da lista nova.",
            },
            {
                "question": "O map altera o array original?",
                "answer": "Não, ele cria e retorna um novo array.",
                "explanation": "Os dados de origem ficam intactos, permitindo transformar a mesma lista de várias maneiras.",
            },
        ],
        "summary": "Você aprendeu a transformar arrays com map, gerando uma nova lista do mesmo tamanho, com cada item convertido pela função que você fornece. Viu a diferença de intenção para o forEach e o cuidado de sempre retornar um valor no callback. Extrair propriedades, formatar textos e converter unidades são usos típicos dessa ferramenta, que ainda pode ser encadeada com outros métodos.",
        "next_bridge": "Transformar todos os itens é útil, mas muitas vezes queremos só alguns deles: os aprovados, os produtos em estoque, as tarefas pendentes. Na próxima aula, o filter vai selecionar itens por uma condição e montar a lista apenas com quem passar no teste.",
    },
    {
        "number": 31,
        "title": "filter: filtrando arrays",
        "objective": "Ao final desta aula, você saberá selecionar itens de um array com filter, usando uma condição que decide quem permanece na nova lista. Você também combinará filter com map e entenderá por que a lista filtrada pode ter qualquer tamanho, inclusive zero.",
        "explanation": [
            "O filter é o método da seleção: ele percorre o array, testa cada item com uma função de condição e monta uma nova lista apenas com os itens para os quais a função retornou um valor verdadeiro. Diferente do map, que mantém o tamanho, o filter pode devolver uma lista menor, igual ou até vazia, se nenhum item passar no teste. A lista original não é alterada. Por exemplo, notas.filter(nota => nota >= 7) devolve só as notas de aprovação, enquanto a lista completa continua disponível para outros relatórios. A função de teste é chamada de predicado, e o retorno dela é interpretado como verdadeiro ou falso, mesmo que você devolva algo que não seja estritamente true ou false.",
            "A condição pode ser tão simples ou tão composta quanto o problema pedir. Você pode combinar critérios com os operadores lógicos && e ||, como produtos em estoque e abaixo de certo preço, e pode usar o índice quando a posição importa, embora isso seja raro. Um padrão muito comum é filtrar textos por um termo de busca usando includes, transformando tudo para minúsculas antes, para a busca não diferenciar maiúsculas de minúsculas. Outro padrão é remover itens inválidos, como valores vazios ou nulos, filtrando apenas os que têm conteúdo. Em todos os casos, a leitura do código conta a história: 'destes itens, fique com os que satisfazem isto'.",
            "Filter e map formam uma dupla poderosa quando encadeados. Primeiro você seleciona quem interessa, depois transforma os selecionados, ou o contrário, conforme o problema. Por exemplo, de uma lista de produtos, filtrar os que estão em promoção e mapear para os nomes gera a lista de chamada da vitrine. O encadeamento funciona porque cada método retorna um novo array, sobre o qual o próximo método pode trabalhar. A ordem importa para o desempenho e para a clareza: filtrar antes de transformar evita transformar itens que serão descartados. Ler o encadeamento de cima para baixo, uma etapa por linha, é um hábito que deixa o código fácil de revisar.",
            "Alguns cuidados evitam armadilhas. O filter sempre devolve um array, mesmo que só um item passe ou nenhum passe; se você quer um único item, o método é o find, da próxima aula. Confundir os dois gera erros como tentar acessar .nome de um array. Também é importante retornar a condição de verdade: escrever o callback com chaves e esquecer o return faz o teste devolver undefined, que é falso, e a lista resultante sai vazia, um sintoma clássico. Por fim, lembre que filtrar objetos não copia os objetos: a nova lista aponta para os mesmos itens da original, então alterar uma propriedade reflete nos dois lugares.",
        ],
        "code": """const notas = [5, 8, 6.5, 9, 7, 4];
const aprovadas = notas.filter(nota => nota >= 7);
console.log(aprovadas); // Saída: [8, 9, 7]
console.log(notas); // Saída: [5, 8, 6.5, 9, 7, 4]

const recuperacao = notas.filter(nota => nota >= 5 && nota < 7);
console.log(recuperacao); // Saída: [5, 6.5]

const perfeitas = notas.filter(nota => nota === 10);
console.log(perfeitas); // Saída: []""",
        "code_explanation": [
            "`notas.filter(nota => nota >= 7)` — mantém apenas as notas maiores ou iguais a 7, gerando uma lista nova e menor.",
            "`console.log(notas)` — a lista original continua completa, com as seis notas, sem nenhuma remoção.",
            "`nota >= 5 && nota < 7` — combina dois critérios com && para selecionar a faixa de recuperação, incluindo o 5 e excluindo o 7.",
            "`nota === 10` — como nenhuma nota é 10, o resultado é um array vazio, e não um erro nem undefined.",
            "A ordem dos itens filtrados é a mesma da lista original, pois o filter apenas seleciona, sem reordenar.",
        ],
        "example2_title": "Aplicando na vitrine de uma loja virtual",
        "example2_context": "Uma loja quer mostrar na página inicial apenas os produtos que estão em estoque e custam até 100 reais, exibindo somente os nomes deles. O catálogo completo continua guardado para as outras páginas, então a seleção precisa gerar uma lista nova.",
        "code2": """const catalogo = [
  { nome: "camiseta", preco: 59.9, estoque: 12 },
  { nome: "tênis", preco: 249.9, estoque: 5 },
  { nome: "boné", preco: 39.9, estoque: 0 },
  { nome: "meia", preco: 19.9, estoque: 30 },
];

const vitrine = catalogo
  .filter(produto => produto.estoque > 0 && produto.preco <= 100)
  .map(produto => produto.nome);

console.log(vitrine); // Saída: ["camiseta", "meia"]
console.log(catalogo.length); // Saída: 4""",
        "example2_explanation": "O filter aplica os dois critérios ao mesmo tempo: o boné sai por falta de estoque e o tênis sai pelo preço, restando camiseta e meia. Em seguida, o map transforma os objetos selecionados apenas nos nomes, que é o que a vitrine exibe. Repare no encadeamento com uma etapa por linha, que deixa a leitura clara: do catálogo, filtre, depois transforme. O catálogo original segue com quatro produtos, pronto para a página completa da loja. Esse é o padrão central de buscas e listagens em interfaces reais.",
        "hands_on": [
            "No console, crie const numeros = [3, 8, 12, 5, 20] e filtre os maiores que 10, exibindo o resultado.",
            "Filtre os números pares usando o resto da divisão: numeros.filter(n => n % 2 === 0) e confira a lista.",
            "Crie uma lista de palavras e filtre as que têm mais de 4 letras, observando o tamanho da lista resultante.",
            "Filtre uma lista de nomes pelos que contêm a letra 'a', usando includes, e depois repita ignorando maiúsculas com toLowerCase.",
            "Encadeie filter e map: dos números maiores que 10, gere os dobros e exiba a lista final.",
            "Filtre por uma condição impossível, como n > 1000, e confirme que o retorno é um array vazio, sem erro.",
        ],
        "exercise": "Dada a lista const tarefas = [{ titulo: 'estudar', feita: true }, { titulo: 'treinar', feita: false }, { titulo: 'ler', feita: false }, { titulo: 'cozinhar', feita: true }], use filter para obter apenas as tarefas pendentes e, com map encadeado, exiba somente os títulos delas. Exiba também quantas tarefas pendentes existem.",
        "solution_code": """const tarefas = [
  { titulo: "estudar", feita: true },
  { titulo: "treinar", feita: false },
  { titulo: "ler", feita: false },
  { titulo: "cozinhar", feita: true },
];

const pendentes = tarefas
  .filter(tarefa => !tarefa.feita)
  .map(tarefa => tarefa.titulo);

console.log(pendentes); // Saída: ["treinar", "ler"]
console.log(pendentes.length); // Saída: 2""",
        "solution_explanation": "O filter mantém as tarefas em que feita é false, usando o operador de negação ! para inverter o valor booleano. O map encadeado extrai os títulos, e o comprimento da lista final informa a quantidade de pendências. O critério de acerto é a lista ['treinar', 'ler'] e a contagem 2, com a lista original intacta. Se o seu resultado trouxe as tarefas concluídas, você provavelmente esqueceu a negação; se trouxe objetos em vez de títulos, faltou o map depois do filter.",
        "challenge": "Dada a lista de idades const idades = [12, 17, 18, 25, 15, 30, 18], filtre quem pode votar considerando a regra simplificada de ter 16 anos ou mais, e depois filtre, a partir do resultado, quem tem exatamente 18 anos. Exiba as duas listas e diga quantas pessoas há em cada uma.",
        "common_error": "O erro mais comum é esperar que o filter devolva um item único ou o primeiro que passa no teste. Ele sempre devolve um array, mesmo com um item só, então escrever const produto = produtos.filter(p => p.id === 3) e depois produto.nome resulta em undefined, pois arrays não têm propriedade nome. Para um item único, use find; para vários, filter. Outro deslize é esquecer o return no callback com chaves, o que torna o teste sempre falso e devolve uma lista vazia misteriosa. Se o filter retornou vazio sem motivo aparente, confira primeiro o retorno da função de condição com um console.log dentro dela.",
        "quiz": [
            {
                "question": "O que acontece se nenhum item passar no teste do filter?",
                "answer": "Ele retorna um array vazio.",
                "explanation": "O retorno é sempre um array; vazio significa apenas que nenhum item satisfez a condição.",
            },
            {
                "question": "Qual a diferença de tamanho entre map e filter?",
                "answer": "O map mantém o tamanho original; o filter pode reduzir a lista.",
                "explanation": "O map transforma todos os itens, enquanto o filter seleciona apenas os que passam na condição.",
            },
            {
                "question": "O filter altera a lista original?",
                "answer": "Não, ele cria uma nova lista com os itens selecionados.",
                "explanation": "A lista de origem continua completa, e os objetos selecionados são os mesmos, sem cópia.",
            },
        ],
        "summary": "Você aprendeu a selecionar itens com filter, usando uma condição que pode combinar vários critérios com operadores lógicos. Viu que o resultado é sempre um novo array, possivelmente vazio, e que a lista original permanece intacta. Encadear filter com map mostrou como selecionar e transformar numa sequência legível, padrão central de buscas e vitrines.",
        "next_bridge": "Filtrar devolve todos os que passam no teste, mas às vezes queremos apenas o primeiro que atende à condição, como um produto pelo código. Na próxima aula, find e findIndex vão localizar um item específico e a posição dele na lista.",
    },
    {
        "number": 32,
        "title": "find e findIndex",
        "objective": "Ao final desta aula, você saberá localizar o primeiro item de um array que satisfaz uma condição usando find, e descobrir a posição dele com findIndex. Você também tratará corretamente o caso em que nada é encontrado.",
        "explanation": [
            "Enquanto o filter devolve todos os itens que passam no teste, o find devolve apenas o primeiro deles e para de procurar assim que o encontra. Isso o torna ideal para buscas por identificador único: encontrar o produto com determinado código, o aluno com determinada matrícula, a tarefa com determinado título. O callback do find recebe item, índice e array, como nos outros métodos, e deve retornar verdadeiro para o item procurado. O retorno é o próprio item, que pode ser um número, um texto ou um objeto inteiro, pronto para uso direto, sem precisar acessar a posição zero de uma lista.",
            "Quando nenhum item satisfaz a condição, o find retorna undefined. Esse é o sinal oficial de 'não encontrado', e o seu código precisa tratá-lo antes de tentar usar o resultado. Acessar uma propriedade de undefined, como produto.nome quando o produto não existe, lança um erro que interrompe o programa. O padrão seguro é guardar o resultado, testar se ele existe com um if e só então usar, exibindo uma mensagem amigável no caso contrário. Esse cuidado separa um programa que quebra de um programa que avisa 'produto não encontrado' e continua funcionando, comportamento esperado em qualquer busca feita por uma pessoa usuária.",
            "O findIndex é o irmão que devolve a posição em vez do item: o índice do primeiro elemento que passa no teste, ou -1 quando nada é encontrado. Saber a posição é útil quando você pretende alterar ou remover aquele item com splice, ou mostrar em que lugar da lista ele está. O valor -1 merece atenção especial, pois usá-lo como índice sem conferir pode remover o último item da lista por acidente, já que splice(-1, 1) apaga o fim do array. Por isso, o padrão é sempre testar se o índice é diferente de -1 antes de agir. Para buscas simples de valores exatos em listas de primitivos, indexOf e includes também existem, mas find e findIndex aceitam qualquer condição.",
            "Como o find para na primeira correspondência, ele também é mais eficiente que filtrar a lista inteira quando só um item interessa, especialmente em listas grandes. A contrapartida é que, se houver vários itens que satisfazem a condição, você recebe apenas o primeiro; para todos, continue com filter. Escolher entre find e filter é, no fundo, responder à pergunta: 'quero um item ou quero a lista dos que servem?'. Com essa decisão clara, o código fica mais simples e os erros de tipo, como tratar array como objeto, desaparecem. Busca segura e direta é uma habilidade que você usará em praticamente todo projeto com dados.",
        ],
        "code": """const produtos = [
  { codigo: 101, nome: "teclado", preco: 149.9 },
  { codigo: 102, nome: "mouse", preco: 79.9 },
  { codigo: 103, nome: "monitor", preco: 899.9 },
];

const achado = produtos.find(produto => produto.codigo === 102);
console.log(achado.nome); // Saída: mouse

const posicao = produtos.findIndex(produto => produto.preco > 500);
console.log(posicao); // Saída: 2

const inexistente = produtos.find(produto => produto.codigo === 999);
console.log(inexistente); // Saída: undefined

if (inexistente) {
  console.log(inexistente.nome);
} else {
  console.log("Produto não encontrado."); // Saída: Produto não encontrado.
}""",
        "code_explanation": [
            "`produtos.find(produto => produto.codigo === 102)` — percorre a lista e devolve o primeiro objeto com esse código, o mouse.",
            "`achado.nome` — como o find devolve o próprio objeto, acessamos suas propriedades diretamente, sem índice.",
            "`findIndex(produto => produto.preco > 500)` — devolve a posição do primeiro produto acima de 500 reais, o índice 2.",
            "`produtos.find(... codigo === 999)` — nenhum produto tem esse código, então o retorno é undefined.",
            "O `if (inexistente)` protege o acesso à propriedade, evitando o erro de ler nome de undefined e mostrando uma mensagem amigável.",
        ],
        "example2_title": "Aplicando na busca de um aluno pela matrícula",
        "example2_context": "A secretaria de uma escola precisa localizar um aluno pela matrícula para atualizar o telefone dele e, se a matrícula não existir, avisar sem travar o sistema. Também quer saber a posição do aluno na lista para conferir a ficha impressa correspondente.",
        "code2": """const alunos = [
  { matricula: "A01", nome: "Alice", telefone: "1111" },
  { matricula: "A02", nome: "Bruno", telefone: "2222" },
  { matricula: "A03", nome: "Clara", telefone: "3333" },
];

const aluno = alunos.find(a => a.matricula === "A02");
if (aluno) {
  aluno.telefone = "9999";
  console.log(`${aluno.nome} atualizado: ${aluno.telefone}`); // Saída: Bruno atualizado: 9999
}

const indice = alunos.findIndex(a => a.matricula === "A03");
console.log(`Clara está na posição ${indice + 1} da lista.`); // Saída: Clara está na posição 3 da lista.

const falta = alunos.findIndex(a => a.matricula === "Z99");
console.log(falta); // Saída: -1""",
        "example2_explanation": "O find localiza o objeto do Bruno e, como ele é o mesmo objeto guardado na lista, alterar o telefone por meio da variável aluno atualiza o cadastro original. O findIndex informa a posição da Clara, convertida para numeração humana somando 1. Quando a matrícula não existe, o retorno -1 sinaliza a ausência e deve ser testado antes de qualquer uso como índice. Esse trio, buscar, conferir se achou e só então agir, é o roteiro seguro de qualquer tela de consulta e edição.",
        "hands_on": [
            "No console, crie const numeros = [4, 9, 16, 25] e encontre o primeiro maior que 10 usando find, exibindo o resultado.",
            "Use findIndex para descobrir a posição do número 16 e confirme que o retorno é 2.",
            "Busque um valor inexistente, como o primeiro maior que 100, e observe o retorno undefined do find.",
            "Crie uma lista de objetos de livros com título e ano, e encontre um livro pelo título exato usando find.",
            "Guarde o resultado de uma busca que falha e proteja o acesso com if, exibindo 'não encontrado' no else.",
            "Compare find e filter na mesma lista: encontre o primeiro número par com find e todos os pares com filter, observando os tipos de retorno.",
        ],
        "exercise": "Dada a lista const cidades = [{ nome: 'Recife', populacao: 1.6 }, { nome: 'Fortaleza', populacao: 2.7 }, { nome: 'Salvador', populacao: 2.9 }], com populações em milhões, use find para localizar Salvador e exibir sua população. Depois, use findIndex para descobrir a posição da primeira cidade com mais de 2 milhões de habitantes e exiba essa posição em numeração humana, começando em 1.",
        "solution_code": """const cidades = [
  { nome: "Recife", populacao: 1.6 },
  { nome: "Fortaleza", populacao: 2.7 },
  { nome: "Salvador", populacao: 2.9 },
];

const salvador = cidades.find(cidade => cidade.nome === "Salvador");
console.log(salvador.populacao); // Saída: 2.9

const posicao = cidades.findIndex(cidade => cidade.populacao > 2);
console.log(posicao + 1); // Saída: 2""",
        "solution_explanation": "O find compara o nome de cada cidade e devolve o objeto de Salvador, cuja população é exibida diretamente. O findIndex para na primeira cidade acima de 2 milhões, Fortaleza, no índice 1, que somado a 1 vira a posição humana 2. O critério de acerto é exibir 2.9 e 2, nessa ordem. Se você obteve um array em vez do objeto, usou filter no lugar do find; se a posição saiu 1, faltou converter o índice para a numeração que começa em um.",
        "challenge": "Dada a lista de tarefas const tarefas = ['estudar', 'treinar', 'ler', 'treinar'], encontre o índice da primeira ocorrência de 'treinar' com findIndex e remova apenas essa ocorrência usando splice, conferindo antes se o índice é diferente de -1. Exiba a lista final e repita a busca para mostrar onde a outra ocorrência ficou.",
        "common_error": "O erro mais perigoso é usar o resultado do find sem conferir se ele existe. Quando a busca falha, o retorno é undefined, e acessar qualquer propriedade dele lança o erro 'Cannot read properties of undefined', interrompendo o programa. O diagnóstico é ler a mensagem de erro e procurar a busca que pode ter falhado; a correção é testar o resultado com if antes de usar, ou usar o encadeamento opcional produto?.nome, que você verá mais adiante. O erro gêmeo é usar o -1 do findIndex direto num splice, apagando o último item da lista sem perceber; sempre confirme que o índice é maior ou igual a zero antes de remover.",
        "quiz": [
            {
                "question": "O que o find retorna quando nada satisfaz a condição?",
                "answer": "Undefined.",
                "explanation": "Esse é o sinal de 'não encontrado' e precisa ser testado antes de acessar propriedades do resultado.",
            },
            {
                "question": "O que o findIndex retorna quando nada é encontrado?",
                "answer": "-1.",
                "explanation": "Como nenhum índice válido é negativo, o -1 indica ausência e deve ser conferido antes de usar splice.",
            },
            {
                "question": "Qual a diferença entre find e filter?",
                "answer": "O find devolve o primeiro item que passa no teste; o filter devolve um array com todos.",
                "explanation": "Use find para um item específico, como um código único, e filter para selecionar vários itens.",
            },
        ],
        "summary": "Você aprendeu a localizar o primeiro item que satisfaz uma condição com find e a posição dele com findIndex. Viu que os sinais de ausência são undefined e -1, respectivamente, e que ambos precisam ser testados antes do uso para evitar erros e remoções acidentais. Buscar por identificador com segurança é uma operação central em cadastros, catálogos e listas de tarefas.",
        "next_bridge": "Encontrar itens resolve buscas, mas somar preços, contar categorias e calcular médias pedem acumular valores ao longo da lista. Na próxima aula, o reduce vai transformar um array inteiro num único resultado, passo a passo.",
    },
    {
        "number": 33,
        "title": "reduce: acumulando valores",
        "objective": "Ao final desta aula, você saberá usar reduce para transformar um array num único valor, como uma soma, uma média ou uma contagem por categoria. Você também entenderá o papel do valor inicial e do acumulador em cada passo.",
        "explanation": [
            "O reduce é o método da acumulação: ele percorre o array carregando um valor que vai sendo atualizado a cada item, até sobrar um único resultado. A função que você passa recebe dois argumentos principais, o acumulador, que guarda o resultado parcial, e o item atual; o que ela retornar vira o acumulador do próximo passo. Além da função, o reduce aceita um valor inicial para o acumulador, e fornecê-lo é quase sempre a escolha certa, pois define o ponto de partida e evita erros com listas vazias. Somar preços é o exemplo clássico: o acumulador começa em zero e cada passo adiciona o preço atual, até o total final.",
            "Para entender o reduce, imagine acompanhar a soma com uma calculadora na mão: você começa com zero no visor, soma o primeiro número, o visor mostra o parcial, soma o segundo, e assim por diante. O retorno de cada chamada da função é o número que fica no visor. Se você esquecer de retornar o novo acumulador, o visor apaga e vira undefined, e a conta desanda a partir daí, sintoma clássico de resultados NaN. Escrever o reduce com nomes claros, como total e preco, em vez de letras soltas, torna esse fluxo fácil de seguir e de depurar com um console.log dentro da função mostrando acumulador e item a cada passo.",
            "Embora a soma seja o exemplo mais conhecido, o acumulador pode ser de qualquer tipo. Ele pode ser um texto sendo montado pedaço a pedaço, o maior valor encontrado até agora, um objeto contando quantos itens há em cada categoria ou até um novo array sendo construído. Contar por categoria é um uso muito prático: o acumulador começa como objeto vazio e, para cada item, incrementa a contagem da categoria dele, criando a chave se ela ainda não existir. Esse padrão aparece em relatórios, gráficos e resumos de vendas. A pergunta que destrava o reduce é: 'que valor único eu quero no fim, e como cada item contribui para ele?'.",
            "Nem tudo precisa de reduce. Se a tarefa é transformar cada item, use map; se é selecionar, filter; se é apenas exibir, forEach. O reduce entra quando o resultado é um valor só, ou quando map e filter não expressam a ideia com clareza. Também vale saber que chamar reduce sem valor inicial numa lista vazia lança erro, pois não há item para servir de ponto de partida; com valor inicial, a lista vazia simplesmente devolve esse valor, comportamento seguro para carrinhos e somas. Dominar o reduce completa o quarteto de métodos de array mais usados e prepara você para lidar com dados de verdade, como totais de pedidos e estatísticas simples.",
        ],
        "code": """const precos = [19.9, 49.9, 9.9, 20];
const total = precos.reduce((acumulador, preco) => acumulador + preco, 0);
console.log(total.toFixed(2)); // Saída: 99.70

const maior = precos.reduce((atual, preco) => (preco > atual ? preco : atual), 0);
console.log(maior); // Saída: 49.9

const vazio = [].reduce((acumulador, item) => acumulador + item, 0);
console.log(vazio); // Saída: 0""",
        "code_explanation": [
            "`precos.reduce((acumulador, preco) => acumulador + preco, 0)` — o acumulador começa em 0 e cada passo soma o preço atual.",
            "O retorno de cada chamada vira o acumulador do passo seguinte, até sobrar apenas o total final, 99.7.",
            "`(atual, preco) => (preco > atual ? preco : atual)` — aqui o acumulador guarda o maior preço visto até o momento.",
            "O valor inicial 0 também protege o caso da lista vazia, que devolve 0 em vez de lançar erro.",
            "`total.toFixed(2)` — formata o total com duas casas decimais apenas na exibição, sem alterar o número guardado.",
        ],
        "example2_title": "Aplicando no resumo de vendas de uma papelaria",
        "example2_context": "Uma papelaria registrou as vendas do dia como uma lista de categorias e quer um resumo com a quantidade vendida de cada uma, para saber o que repor no estoque. O reduce vai acumular essas contagens num objeto, categoria por categoria.",
        "code2": """const vendas = ["caneta", "caderno", "caneta", "borracha", "caderno", "caneta"];

const resumo = vendas.reduce((contagem, item) => {
  contagem[item] = (contagem[item] || 0) + 1;
  return contagem;
}, {});

console.log(resumo); // Saída: { caneta: 3, caderno: 2, borracha: 1 }
console.log(`Itens vendidos: ${vendas.length}`); // Saída: Itens vendidos: 6""",
        "example2_explanation": "O acumulador começa como um objeto vazio e, a cada venda, a contagem daquela categoria é incrementada. A expressão (contagem[item] || 0) trata a primeira aparição de cada categoria, quando a chave ainda não existe e o valor seria undefined, usando zero como ponto de partida. O return contagem é indispensável para o objeto atualizado seguir para o próximo passo. No fim, um único objeto resume as seis vendas, pronto para virar um relatório ou alimentar um gráfico de estoque.",
        "hands_on": [
            "No console, some const numeros = [10, 20, 30] com reduce e valor inicial 0, exibindo o total.",
            "Adicione um console.log dentro da função do reduce mostrando acumulador e item, e observe os passos um a um.",
            "Calcule o produto de [2, 3, 4] com reduce, usando valor inicial 1, e confira por que começar em 0 estragaria a conta.",
            "Encontre o menor valor de [8, 3, 12, 5] com reduce e um valor inicial bem grande, como Infinity, ou o primeiro item da lista.",
            "Conte quantas palavras começam com a letra 'a' numa lista de palavras, acumulando um número com reduce e uma condição.",
            "Teste o reduce numa lista vazia sem valor inicial, observe o erro, e depois repita com valor inicial para ver a diferença.",
        ],
        "exercise": "Dada a lista const notas = [8, 6, 9, 7], use reduce para somar todas as notas e depois calcule a média dividindo a soma pela quantidade de notas. Exiba a soma e a média com uma casa decimal. Em seguida, use outro reduce para encontrar a maior nota da lista e exiba esse valor.",
        "solution_code": """const notas = [8, 6, 9, 7];
const soma = notas.reduce((total, nota) => total + nota, 0);
const media = soma / notas.length;
console.log(soma); // Saída: 30
console.log(media.toFixed(1)); // Saída: 7.5

const maiorNota = notas.reduce((maior, nota) => (nota > maior ? nota : maior), 0);
console.log(maiorNota); // Saída: 9""",
        "solution_explanation": "O primeiro reduce acumula a soma a partir de zero, chegando a 30, e a média sai da divisão pelo comprimento da lista, 7.5. O segundo reduce carrega a maior nota vista até o momento, trocando o acumulador sempre que encontra uma nota maior, e termina em 9. O critério de acerto são os três valores exibidos nessa ordem. Se a média saiu estranha, confira se você dividiu por notas.length e não por um número fixo; se a maior nota saiu errada, revise a comparação dentro do ternário.",
        "challenge": "Dado um carrinho com itens no formato { nome, preco, quantidade }, crie uma lista com três produtos e use reduce para calcular o valor total da compra, multiplicando preço por quantidade em cada passo. Depois, use outro reduce para contar a quantidade total de unidades no carrinho.",
        "common_error": "O erro mais comum é esquecer de retornar o acumulador quando a função do reduce usa chaves. Sem o return, o próximo passo recebe undefined como acumulador, e somas viram NaN ou o programa quebra ao tentar acessar propriedades de undefined. O diagnóstico é colocar um console.log do acumulador dentro da função e ver em que passo ele vira undefined. O segundo deslize é omitir o valor inicial sem pensar: numa lista vazia, isso lança erro, e numa lista de objetos, o primeiro objeto vira acumulador e contamina a conta. A regra prática é sempre informar o valor inicial, do mesmo tipo do resultado que você espera no fim.",
        "quiz": [
            {
                "question": "Para que serve o valor inicial do reduce?",
                "answer": "Ele é o ponto de partida do acumulador e o resultado quando a lista está vazia.",
                "explanation": "Sem ele, o primeiro item vira o acumulador e uma lista vazia gera erro; com ele, o comportamento é previsível.",
            },
            {
                "question": "O que a função do reduce precisa retornar?",
                "answer": "O novo acumulador, que será usado no passo seguinte.",
                "explanation": "Esquecer esse retorno faz o acumulador virar undefined e quebra o restante da acumulação.",
            },
            {
                "question": "O resultado do reduce precisa ser um número?",
                "answer": "Não, pode ser texto, objeto, array ou qualquer valor único acumulado.",
                "explanation": "Contagens por categoria usam um objeto como acumulador, e montagens de texto usam uma string.",
            },
        ],
        "summary": "Você aprendeu a acumular um array inteiro num único valor com reduce, controlando o acumulador e o valor inicial. Viu aplicações além da soma, como encontrar o maior valor e contar itens por categoria num objeto. Também ficou o cuidado de sempre retornar o acumulador e informar o valor inicial para lidar com listas vazias sem erro.",
        "next_bridge": "Somar e resumir dados é essencial, mas apresentar listas pede ordem: preços do menor para o maior, nomes em ordem alfabética. Na próxima aula, o sort vai ordenar arrays, com uma armadilha clássica nos números que você aprenderá a evitar.",
    },
    {
        "number": 34,
        "title": "Ordenando com sort",
        "objective": "Ao final desta aula, você saberá ordenar arrays com sort usando funções de comparação para números, textos e objetos. Você também entenderá por que o sort altera a lista original e como ordenar uma cópia quando isso importa.",
        "explanation": [
            "O método sort ordena os itens de um array no próprio lugar e devolve o mesmo array ordenado. Sem nenhum argumento, ele converte cada item para texto e compara os textos caractere a caractere, o que funciona bem para palavras simples, mas produz resultados surpreendentes com números: [10, 2, 30] ordenado sem comparação vira [10, 2, 30], porque, como texto, '10' vem antes de '2', já que o primeiro caractere '1' é menor que '2'. Essa é a armadilha mais famosa do sort, e quase todo iniciante cai nela uma vez. A correção é passar uma função de comparação que ensine o sort a comparar os valores do jeito certo para o seu tipo de dado.",
            "A função de comparação recebe dois itens, geralmente chamados de a e b, e deve retornar um número negativo se a deve vir antes de b, positivo se b deve vir antes, e zero se a ordem entre eles tanto faz. Para números em ordem crescente, a receita é (a, b) => a - b: se a é menor, a subtração é negativa e a vem antes. Para ordem decrescente, inverta para (a, b) => b - a. O sort chama essa função muitas vezes, comparando pares, até a lista inteira ficar ordenada; você não controla quais pares, apenas a regra de decisão. Entender esse contrato de retorno negativo, positivo ou zero destrava qualquer ordenação.",
            "Para textos, a subtração não funciona, pois textos não se subtraem de forma útil. A ferramenta certa é o método localeCompare, que compara duas strings respeitando as regras do idioma, incluindo acentos: a.nome.localeCompare(b.nome, 'pt-BR') ordena nomes brasileiros corretamente, colocando 'Ágata' perto de 'Ana', e não depois de 'Zeca', como faria a comparação crua de códigos de caracteres. Para objetos, a comparação acessa a propriedade desejada: ordenar produtos por preço usa (a, b) => a.preco - b.preco, e ordenar alunos por nome usa localeCompare sobre a propriedade nome. Combinar critérios, como primeiro a categoria e depois o preço, é possível encadeando comparações com o operador ||.",
            "Um ponto que merece atenção: o sort modifica o array original. Se a ordem original importa, por exemplo a ordem de chegada de pedidos, ordenar destrói essa informação. A solução é copiar antes de ordenar, com [...lista].sort(...) ou lista.slice().sort(...), preservando a fonte. Em JavaScript moderno, também existe o toSorted, que já devolve uma cópia ordenada sem tocar no original, mas a cópia manual funciona em qualquer ambiente. Outro detalhe: a ordenação atual é estável, ou seja, itens considerados iguais mantêm a ordem relativa que tinham, o que ajuda ao ordenar por um critério secundário depois do principal. Ordenar com consciência do efeito colateral evita surpresas em telas que mostram a mesma lista de jeitos diferentes.",
        ],
        "code": """const numeros = [10, 2, 30, 4];
console.log([...numeros].sort()); // Saída: [10, 2, 30, 4] (como texto!)

const crescente = [...numeros].sort((a, b) => a - b);
console.log(crescente); // Saída: [2, 4, 10, 30]

const decrescente = [...numeros].sort((a, b) => b - a);
console.log(decrescente); // Saída: [30, 10, 4, 2]

console.log(numeros); // Saída: [10, 2, 30, 4]""",
        "code_explanation": [
            "`[...numeros].sort()` — sem função de comparação, os números são tratados como texto e '10' vem antes de '2'.",
            "`sort((a, b) => a - b)` — a subtração produz retorno negativo quando a é menor, gerando a ordem crescente correta.",
            "`sort((a, b) => b - a)` — inverter a subtração inverte a ordem, do maior para o menor.",
            "`[...numeros]` antes de cada sort — ordenamos cópias, então a lista original permanece na ordem de chegada.",
            "`console.log(numeros)` — confirma que o array de origem não foi tocado por nenhuma das ordenações.",
        ],
        "example2_title": "Aplicando na ordenação de produtos de uma loja",
        "example2_context": "Uma loja quer oferecer ao cliente a opção de ver os produtos do menor para o maior preço e também em ordem alfabética, sem perder a ordem original do catálogo, que segue o cadastro feito pela equipe.",
        "code2": """const produtos = [
  { nome: "monitor", preco: 899.9 },
  { nome: "teclado", preco: 149.9 },
  { nome: "mouse", preco: 79.9 },
  { nome: "Áudio: caixa de som", preco: 199.9 },
];

const porPreco = [...produtos].sort((a, b) => a.preco - b.preco);
console.log(porPreco.map(p => p.nome));
// Saída: ["mouse", "teclado", "Áudio: caixa de som", "monitor"]

const porNome = [...produtos].sort((a, b) => a.nome.localeCompare(b.nome, "pt-BR"));
console.log(porNome.map(p => p.nome));
// Saída: ["Áudio: caixa de som", "monitor", "mouse", "teclado"]

console.log(produtos[0].nome); // Saída: monitor""",
        "example2_explanation": "Para ordenar objetos por preço, a função de comparação subtrai a propriedade preco dos dois itens, aplicando a mesma receita dos números. Para a ordem alfabética, o localeCompare com 'pt-BR' trata o acento de 'Áudio' corretamente, colocando o item no início, onde a letra A pertence, em vez de jogá-lo para o fim. O map depois do sort extrai só os nomes para exibição, encadeando métodos como você já viu. E o catálogo original continua começando pelo monitor, pois ordenamos cópias feitas com espalhamento.",
        "hands_on": [
            "No console, ordene [5, 12, 1, 30] com sort sem argumentos e observe a ordem estranha resultante.",
            "Repita com (a, b) => a - b e depois com (a, b) => b - a, comparando as três ordenações.",
            "Ordene uma lista de nomes com acentos, como ['Zeca', 'Ágata', 'Ana'], usando localeCompare com 'pt-BR'.",
            "Crie objetos de alunos com nome e nota e ordene da maior para a menor nota usando a propriedade nota.",
            "Ordene uma lista diretamente, sem copiar, e confirme que a variável original mudou de ordem.",
            "Repita a ordenação copiando com [...lista] antes e prove que a original preservou a ordem inicial.",
        ],
        "exercise": "Dada a lista const precos = [59.9, 9.9, 199.9, 29.9], crie uma nova lista com os preços em ordem crescente e outra em ordem decrescente, sem alterar a lista original. Exiba as três listas. Depois, dada a lista de nomes ['Carlos', 'ana', 'Beatriz'], ordene alfabeticamente ignorando maiúsculas e minúsculas, usando localeCompare com a opção de sensibilidade adequada ou convertendo para minúsculas na comparação.",
        "solution_code": """const precos = [59.9, 9.9, 199.9, 29.9];
const crescente = [...precos].sort((a, b) => a - b);
const decrescente = [...precos].sort((a, b) => b - a);
console.log(crescente); // Saída: [9.9, 29.9, 59.9, 199.9]
console.log(decrescente); // Saída: [199.9, 59.9, 29.9, 9.9]
console.log(precos); // Saída: [59.9, 9.9, 199.9, 29.9]

const nomes = ["Carlos", "ana", "Beatriz"];
const ordenados = [...nomes].sort((a, b) =>
  a.toLowerCase().localeCompare(b.toLowerCase(), "pt-BR")
);
console.log(ordenados); // Saída: ["ana", "Beatriz", "Carlos"]""",
        "solution_explanation": "As duas ordenações numéricas usam cópias com espalhamento e a função de comparação por subtração, invertida para a ordem decrescente. A lista original permanece como foi declarada, o que se confere na terceira exibição. Para os nomes, converter para minúsculas antes do localeCompare evita que 'Carlos' e 'Beatriz', com maiúsculas, pulem na frente de 'ana' por causa dos códigos de caracteres. O critério de acerto é a sequência ana, Beatriz, Carlos, que é a ordem alfabética que uma pessoa espera ao ler a lista.",
        "challenge": "Dada uma lista de produtos com nome, categoria e preço, ordene primeiro por categoria em ordem alfabética e, dentro da mesma categoria, do menor para o maior preço, numa única chamada de sort. Dica: combine as duas comparações com o operador ||, lembrando que zero significa empate e deixa a segunda comparação decidir.",
        "common_error": "O erro número um é ordenar números sem função de comparação e estranhar que 10 aparece antes de 2. A causa é a conversão para texto feita pelo sort padrão. O diagnóstico é simples: se a ordem parece alfabética em vez de numérica, faltou o (a, b) => a - b. O segundo erro é esquecer que o sort altera o original e perder a ordem de cadastro de uma lista que seria usada depois; a correção é ordenar uma cópia com espalhamento. O terceiro é retornar verdadeiro ou falso da função de comparação, em vez de um número negativo, positivo ou zero, o que gera ordenações imprevisíveis; sempre retorne a subtração ou o localeCompare.",
        "quiz": [
            {
                "question": "Por que [10, 2].sort() mantém 10 antes de 2?",
                "answer": "Porque, sem função de comparação, o sort compara os itens como texto.",
                "explanation": "Como texto, '10' vem antes de '2', pois o primeiro caractere '1' é menor que '2'.",
            },
            {
                "question": "Como ordenar números em ordem decrescente?",
                "answer": "Passando a função de comparação (a, b) => b - a.",
                "explanation": "O retorno positivo ou negativo indica qual item vem antes; inverter a subtração inverte a ordem.",
            },
            {
                "question": "O sort cria uma nova lista ou altera a original?",
                "answer": "Ele altera a lista original e a devolve ordenada.",
                "explanation": "Para preservar a ordem de origem, copie antes com [...lista] e ordene a cópia.",
            },
        ],
        "summary": "Você aprendeu a ordenar com sort usando funções de comparação: subtração para números e propriedades numéricas, localeCompare para textos com acentos. Viu a armadilha da ordenação como texto e o cuidado de copiar a lista antes de ordenar quando a ordem original importa. Com isso, vitrines por preço, listas alfabéticas e rankings por nota ficam ao seu alcance.",
        "next_bridge": "Até aqui, os objetos apareceram dentro das listas, mas ainda não foram o assunto principal. Na próxima aula, você vai estudar objetos a fundo: como criar, ler, alterar e remover propriedades, a base para representar qualquer coisa do mundo real em código.",
    },
    {
        "number": 35,
        "title": "Objetos: propriedades e valores",
        "objective": "Ao final desta aula, você saberá criar objetos com propriedades e valores, ler e alterar essas propriedades com ponto e colchetes, e adicionar ou remover campos. Você também entenderá quando cada forma de acesso é a mais adequada.",
        "explanation": [
            "Se o array é uma lista ordenada de valores, o objeto é uma ficha com campos nomeados: um livro tem título, autor e ano; um produto tem nome, preço e estoque. Criamos um objeto com chaves, escrevendo pares de propriedade e valor separados por vírgulas, como const livro = { titulo: 'Dom Casmurro', ano: 1899 }. Cada propriedade é um nome, e o valor pode ser de qualquer tipo: texto, número, booleano, outro objeto ou até um array. Essa estrutura é a forma padrão de representar entidades do mundo real em JavaScript e é o formato que APIs devolvem o tempo todo, então dominá-la é indispensável.",
            "Para ler uma propriedade, a forma mais comum é a notação de ponto: livro.titulo devolve o valor guardado naquela chave. A alternativa é a notação de colchetes, livro['titulo'], em que o nome da propriedade vai como texto entre colchetes. Os colchetes são obrigatórios quando o nome vem de uma variável, por exemplo ao ler um campo escolhido pela pessoa usuária, ou quando o nome contém espaços ou caracteres especiais. Ler uma propriedade que não existe não gera erro: o retorno é undefined, o que permite testar se um campo está presente antes de usá-lo. Já tentar ler uma propriedade de undefined, como livro.editora.nome quando editora não existe, lança erro e exige cuidado.",
            "Objetos são mutáveis: você pode alterar o valor de uma propriedade existente com uma atribuição simples, livro.ano = 1900, e pode criar propriedades novas do mesmo jeito, livro.editora = 'Editora Exemplo', mesmo que o objeto tenha sido declarado com const, pois o const protege a variável, não o conteúdo. Para remover uma propriedade, usa-se o operador delete, como delete livro.ano, embora na prática seja mais comum apenas deixar de usar o campo ou atribuir undefined. Também é possível verificar se uma propriedade existe com o operador in, como 'titulo' in livro, ou listar todas as chaves com Object.keys e todos os valores com Object.values, úteis para exibir fichas completas.",
            "Objetos podem conter outros objetos e arrays, formando estruturas aninhadas que espelham dados reais: um pedido tem um cliente, que tem um endereço, e uma lista de itens. O acesso encadeia pontos e índices, como pedido.cliente.endereco.cidade ou pedido.itens[0].nome. A legibilidade pede nomes de propriedades claros e consistentes, geralmente em camelCase, como precoUnitario e dataEntrega. Ao depurar, exiba o objeto inteiro com console.log para ver todas as propriedades de uma vez e confira a grafia dos nomes: livro.Titulo com maiúscula é uma propriedade diferente de livro.titulo e retornará undefined silenciosamente. Com objetos bem modelados, o restante do programa fica muito mais simples de escrever e de entender.",
        ],
        "code": """const livro = {
  titulo: "Dom Casmurro",
  autor: "Machado de Assis",
  ano: 1899,
  disponivel: true,
};

console.log(livro.titulo); // Saída: Dom Casmurro
console.log(livro["autor"]); // Saída: Machado de Assis

livro.ano = 1900;
livro.editora = "Editora Exemplo";
console.log(livro.ano); // Saída: 1900
console.log(livro.editora); // Saída: Editora Exemplo

console.log(livro.paginas); // Saída: undefined
console.log(Object.keys(livro)); // Saída: ["titulo", "autor", "ano", "disponivel", "editora"]""",
        "code_explanation": [
            "`const livro = { titulo: ..., ano: 1899 }` — cria o objeto com quatro propriedades nomeadas, de tipos diferentes.",
            "`livro.titulo` — a notação de ponto lê o valor da propriedade titulo diretamente.",
            "`livro[\"autor\"]` — a notação de colchetes lê a mesma informação usando o nome da chave como texto.",
            "`livro.ano = 1900` e `livro.editora = ...` — a atribuição altera uma propriedade existente e cria uma nova, mesmo com const.",
            "`livro.paginas` — ler uma propriedade inexistente devolve undefined, sem erro; Object.keys lista todas as chaves atuais.",
        ],
        "example2_title": "Aplicando na ficha de um produto com endereço de entrega",
        "example2_context": "Um pedido de uma loja guarda os dados do cliente, o endereço de entrega aninhado e a lista de itens comprados. A tela de confirmação precisa ler o nome do cliente, a cidade de entrega e o nome do primeiro item, além de registrar o status do pedido.",
        "code2": """const pedido = {
  numero: 4521,
  cliente: { nome: "Luana", email: "luana@exemplo.com" },
  endereco: { rua: "Rua das Flores, 123", cidade: "Fortaleza", uf: "CE" },
  itens: ["teclado", "mouse"],
};

console.log(pedido.cliente.nome); // Saída: Luana
console.log(pedido.endereco.cidade); // Saída: Fortaleza
console.log(pedido.itens[0]); // Saída: teclado

pedido.status = "em separação";
console.log(pedido.status); // Saída: em separação

const campo = "numero";
console.log(pedido[campo]); // Saída: 4521""",
        "example2_explanation": "O acesso encadeado com pontos navega pelos objetos aninhados: pedido.endereco.cidade atravessa duas camadas até chegar ao valor. A lista de itens dentro do objeto é acessada com índice, combinando as duas estruturas que você já conhece. Adicionar o status depois da criação mostra como objetos crescem conforme o processo avança. Por fim, ler pedido[campo] demonstra o uso essencial dos colchetes: quando o nome da propriedade está guardado numa variável, só os colchetes conseguem usá-lo, pois pedido.campo procuraria uma propriedade chamada literalmente campo.",
        "hands_on": [
            "No console, crie um objeto filme com titulo, ano e nota, e exiba cada propriedade usando a notação de ponto.",
            "Leia as mesmas propriedades usando colchetes com o nome entre aspas e confirme os mesmos valores.",
            "Guarde o nome de uma propriedade numa variável e leia o objeto usando essa variável entre colchetes.",
            "Altere a nota do filme com uma atribuição e adicione uma propriedade nova, diretor, exibindo o objeto inteiro depois.",
            "Leia uma propriedade que não existe, como filme.duracao, e observe o retorno undefined sem erro.",
            "Liste as chaves com Object.keys e os valores com Object.values, e teste 'titulo' in filme no console.",
        ],
        "exercise": "Crie um objeto chamado aluno com as propriedades nome, idade e curso. Depois, adicione a propriedade notaFinal com o valor 8.5, altere a idade para um ano a mais e exiba uma frase usando template string no formato 'Nome, X anos, curso de Y, nota final Z', lendo todos os valores do objeto. Por fim, exiba a lista de chaves do objeto.",
        "solution_code": """const aluno = {
  nome: "Rafael",
  idade: 20,
  curso: "JavaScript",
};

aluno.notaFinal = 8.5;
aluno.idade = aluno.idade + 1;

console.log(`${aluno.nome}, ${aluno.idade} anos, curso de ${aluno.curso}, nota final ${aluno.notaFinal}`);
// Saída: Rafael, 21 anos, curso de JavaScript, nota final 8.5

console.log(Object.keys(aluno)); // Saída: ["nome", "idade", "curso", "notaFinal"]""",
        "solution_explanation": "O objeto nasce com três propriedades e ganha a quarta por atribuição, mostrando que objetos podem crescer depois de criados. A idade é atualizada a partir do próprio valor atual, sem depender de um número solto no código. A frase lê todas as informações do objeto, e Object.keys confirma as quatro chaves na ordem em que foram criadas. Se a sua frase exibiu undefined em algum ponto, confira a grafia da propriedade: notaFinal com F maiúsculo é diferente de notafinal, e o JavaScript diferencia maiúsculas de minúsculas nos nomes.",
        "challenge": "Modele um objeto biblioteca com nome e um array de livros, em que cada livro é um objeto com titulo e emprestado (booleano). Exiba o título do segundo livro, marque o primeiro como emprestado alterando a propriedade dele dentro da lista e exiba quantos livros a biblioteca tem usando o comprimento do array interno.",
        "common_error": "O erro mais comum é confundir a notação de ponto com nome dinâmico: escrever objeto.campo quando campo é uma variável com o nome da propriedade. O JavaScript procura uma propriedade chamada literalmente 'campo', não encontra e devolve undefined, sem avisar. O diagnóstico é exibir Object.keys(objeto) e comparar com o que você tentou ler; a correção é usar colchetes, objeto[campo]. Outro deslize frequente é errar a grafia ou a caixa das letras da propriedade, como precoUnitario versus preco_unitario, gerando undefined silencioso. E há o erro de tentar ler propriedade de algo undefined, como pedido.cliente.nome quando cliente não existe, que lança exceção e pede uma verificação prévia ou o encadeamento opcional.",
        "quiz": [
            {
                "question": "O que acontece ao ler uma propriedade que não existe num objeto?",
                "answer": "O retorno é undefined, sem erro.",
                "explanation": "Isso permite testar a presença de um campo; o erro só aparece ao ler propriedade de undefined.",
            },
            {
                "question": "Quando os colchetes são obrigatórios para acessar uma propriedade?",
                "answer": "Quando o nome da propriedade está numa variável ou contém espaços e caracteres especiais.",
                "explanation": "A notação de ponto só aceita o nome escrito literalmente no código, seguindo as regras de identificadores.",
            },
            {
                "question": "Um objeto declarado com const pode ganhar propriedades novas?",
                "answer": "Sim, o const impede reatribuir a variável, mas não congela o objeto.",
                "explanation": "Alterar, adicionar e remover propriedades continua permitido; só trocar o objeto inteiro é proibido.",
            },
        ],
        "summary": "Você aprendeu a modelar entidades com objetos, lendo propriedades com ponto e com colchetes conforme a situação. Viu que objetos crescem e mudam mesmo declarados com const, que propriedades ausentes retornam undefined e que estruturas aninhadas representam dados reais como pedidos e endereços. Object.keys e Object.values completam o kit para inspecionar fichas inteiras.",
        "next_bridge": "Objetos guardam dados, mas também podem guardar comportamento: funções que agem sobre os próprios dados, como depositar numa conta ou calcular a área de um retângulo. Na próxima aula, os métodos dentro de objetos e a palavra-chave this vão dar vida a essas fichas.",
    },
    {
        "number": 36,
        "title": "Métodos dentro de objetos",
        "objective": "Ao final desta aula, você saberá definir métodos dentro de objetos usando a sintaxe curta e a palavra-chave this para acessar os próprios dados. Você também reconhecerá por que arrow functions não servem como métodos que dependem do objeto.",
        "explanation": [
            "Um objeto pode guardar não só dados, mas também comportamento: funções associadas a ele, chamadas de métodos. Você já usou métodos o tempo todo sem perceber, como lista.push, texto.toUpperCase e numero.toFixed; agora vai criar os seus. A sintaxe moderna é curta e direta: dentro do objeto, escreve-se o nome do método seguido de parênteses e do corpo, como apresentar() { return 'Olá'; }. Ao chamar pessoa.apresentar(), o JavaScript executa aquela função no contexto do objeto pessoa. Agrupar dados e comportamento na mesma ficha deixa o código organizado: tudo que diz respeito à conta bancária, saldo e operações, vive junto.",
            "Dentro de um método, a palavra-chave this se refere ao objeto que chamou o método, ou seja, ao objeto antes do ponto na chamada. É com this.saldo que o método depositar acessa e altera o saldo daquela conta específica, e não de qualquer outra. Esse mecanismo permite que o mesmo molde de comportamento sirva para muitos objetos: duas contas com saldos diferentes usam métodos idênticos, mas cada chamada enxerga os dados do seu próprio objeto por meio do this. Sem o this, o método não teria como saber de qual objeto estamos falando, e seria preciso passar o objeto como parâmetro em toda chamada, de forma repetitiva e propensa a erro.",
            "Um cuidado essencial: não use arrow function para definir métodos que dependem do this. As arrow functions não têm this próprio; elas herdam o this do contexto onde foram escritas, que num objeto literal não é o objeto. O resultado é this apontando para algo inesperado, geralmente undefined em módulos ou o objeto global, e o método quebra ao tentar ler propriedades. A regra prática é simples: método de objeto se escreve com a sintaxe curta nome() {} ou com function; arrow function fica para callbacks, como os de map e filter, onde herdar o contexto costuma ser justamente o desejado. Misturar os dois papéis é uma das fontes mais comuns de confusão com this.",
            "Métodos podem receber parâmetros, retornar valores e chamar outros métodos do mesmo objeto usando this.outroMetodo(). Uma conta pode ter um método extrato que usa this.saldo e um método formatar para exibir o valor em reais, compondo comportamentos pequenos e reutilizáveis. Também é possível adicionar um método a um objeto já existente por atribuição, conta.fechar = function() {...}, embora definir tudo na criação seja mais claro. Ao depurar métodos, exiba o this dentro dele com console.log(this) para confirmar qual objeto está em jogo; se aparecer algo inesperado, verifique como o método foi chamado, pois o this depende da chamada, e não de onde a função foi escrita, exceto nas arrow functions.",
        ],
        "code": """const conta = {
  titular: "Marina",
  saldo: 500,
  depositar(valor) {
    this.saldo += valor;
    return this.saldo;
  },
  sacar(valor) {
    if (valor > this.saldo) {
      return "Saldo insuficiente.";
    }
    this.saldo -= valor;
    return this.saldo;
  },
};

console.log(conta.depositar(200)); // Saída: 700
console.log(conta.sacar(150)); // Saída: 550
console.log(conta.sacar(1000)); // Saída: Saldo insuficiente.
console.log(conta.saldo); // Saída: 550""",
        "code_explanation": [
            "`depositar(valor) { ... }` — a sintaxe curta define um método dentro do objeto, sem precisar da palavra function.",
            "`this.saldo += valor` — o this aponta para a conta que chamou o método, então o saldo dela é que aumenta.",
            "`if (valor > this.saldo)` — o método sacar valida a operação antes de alterar o saldo, protegendo os dados.",
            "`return this.saldo` — o método devolve o novo saldo, permitindo exibir ou usar o resultado na chamada.",
            "`conta.sacar(1000)` — como o valor supera o saldo, nada é sacado e a mensagem de erro é retornada, com o saldo intacto em 550.",
        ],
        "example2_title": "Aplicando num retângulo que calcula a própria área",
        "example2_context": "Um aplicativo de desenho guarda retângulos com largura e altura e precisa calcular área, perímetro e uma descrição de cada um. Em vez de funções soltas recebendo medidas, cada retângulo carrega os métodos que conhecem as próprias dimensões.",
        "code2": """const retangulo = {
  largura: 8,
  altura: 5,
  area() {
    return this.largura * this.altura;
  },
  perimetro() {
    return 2 * (this.largura + this.altura);
  },
  descrever() {
    return `Retângulo de ${this.largura} x ${this.altura}: área ${this.area()}, perímetro ${this.perimetro()}.`;
  },
};

console.log(retangulo.area()); // Saída: 40
console.log(retangulo.perimetro()); // Saída: 26
console.log(retangulo.descrever());
// Saída: Retângulo de 8 x 5: área 40, perímetro 26.

retangulo.largura = 10;
console.log(retangulo.area()); // Saída: 50""",
        "example2_explanation": "Cada método lê as medidas atuais do objeto pelo this, então, ao alterar a largura para 10, a área recalculada já reflete o novo valor, sem precisar passar parâmetros. O método descrever chama os outros dois métodos do mesmo objeto com this.area() e this.perimetro(), compondo a frase a partir de comportamentos menores. Esse é o coração da programação orientada a objetos em escala pequena: dados e operações sobre eles morando juntos, com o this costurando os dois lados. O mesmo desenho serve para produtos que calculam preço com desconto ou alunos que calculam a própria média.",
        "hands_on": [
            "No console, crie um objeto pessoa com nome e um método saudar que retorna uma frase usando this.nome; chame o método e confira.",
            "Adicione um método aniversario que aumenta this.idade em 1 e retorne a nova idade; chame duas vezes e observe o acúmulo.",
            "Crie um segundo objeto pessoa com outro nome e o mesmo método saudar, confirmando que cada um usa o próprio nome.",
            "Reescreva o método saudar como arrow function num objeto de teste e observe o que acontece com this.nome; depois volte à sintaxe curta.",
            "Dentro de um método, exiba console.log(this) e confirme que ele mostra o objeto inteiro que fez a chamada.",
            "Crie um objeto produto com preco e um método comDesconto(percentual) que retorna o preço já descontado, sem alterar o preço original.",
        ],
        "exercise": "Crie um objeto chamado carrinho com a propriedade itens começando como array vazio e os métodos adicionar(item), que coloca o item na lista usando push, e totalItens(), que retorna quantos itens há. Adicione 'livro' e 'caneta', exiba a lista de itens e o total retornado pelo método.",
        "solution_code": """const carrinho = {
  itens: [],
  adicionar(item) {
    this.itens.push(item);
  },
  totalItens() {
    return this.itens.length;
  },
};

carrinho.adicionar("livro");
carrinho.adicionar("caneta");
console.log(carrinho.itens); // Saída: ["livro", "caneta"]
console.log(carrinho.totalItens()); // Saída: 2""",
        "solution_explanation": "O método adicionar acessa a lista do próprio objeto com this.itens e usa o push que você já conhece para inserir cada item. O totalItens devolve o comprimento atual da lista, sempre coerente com o que foi adicionado. O critério de acerto é a lista com os dois itens na ordem de entrada e o total 2. Se apareceu um erro dizendo que push não é função, provavelmente o this não apontava para o carrinho, o que acontece se o método foi definido como arrow function; troque para a sintaxe curta nome() {}.",
        "challenge": "Crie um objeto aluno com nome, notas (array) e os métodos adicionarNota(nota) e media(), que calcula a média usando reduce sobre this.notas. Adicione três notas, exiba a média com uma casa decimal e um método situacao() que retorna 'aprovado' se a média for maior ou igual a 7, reutilizando this.media().",
        "common_error": "O erro clássico é definir o método com arrow function e estranhar que this.nome vem undefined. Arrow functions não têm this próprio e herdam o do contexto externo, que não é o objeto. O diagnóstico é exibir console.log(this) dentro do método e ver que ele não mostra o objeto esperado. A correção é usar a sintaxe curta metodo() {} ou function. Outro deslize é esquecer o this e escrever apenas saldo dentro do método, o que procura uma variável solta chamada saldo e lança erro de referência ou lê um valor errado de fora. Dentro de métodos, toda propriedade do objeto deve ser acessada com this na frente.",
        "quiz": [
            {
                "question": "O que o this representa dentro de um método?",
                "answer": "O objeto que chamou o método, aquele antes do ponto na chamada.",
                "explanation": "É assim que o mesmo método enxerga os dados certos de cada objeto que o utiliza.",
            },
            {
                "question": "Por que não usar arrow function como método que depende do this?",
                "answer": "Porque arrow functions herdam o this do contexto externo, e não do objeto.",
                "explanation": "O resultado é this apontando para outro lugar e as propriedades do objeto vindo undefined.",
            },
            {
                "question": "Um método pode chamar outro método do mesmo objeto?",
                "answer": "Sim, usando this.outroMetodo().",
                "explanation": "Isso permite compor comportamentos, como um descrever que reutiliza area e perimetro.",
            },
        ],
        "summary": "Você aprendeu a colocar comportamento dentro dos objetos com a sintaxe curta de métodos e a acessar os próprios dados com this. Viu que o this depende de quem chama o método e que arrow functions não servem para esse papel. Conta bancária, retângulo e carrinho mostraram como dados e operações juntos deixam o código mais organizado e reutilizável.",
        "next_bridge": "Ler propriedades uma a uma com ponto funciona, mas fica repetitivo quando precisamos de vários campos de uma vez. Na próxima aula, a desestruturação vai extrair valores de objetos e arrays para variáveis em uma única linha, com renomeação e valores padrão.",
    },
    {
        "number": 37,
        "title": "Desestruturação de objetos e arrays",
        "objective": "Ao final desta aula, você saberá extrair valores de objetos e arrays para variáveis com desestruturação, renomear campos e definir valores padrão. Você também usará a técnica em parâmetros de função e na troca de valores entre variáveis.",
        "explanation": [
            "A desestruturação é uma forma curta de tirar valores de dentro de um objeto ou array e guardá-los em variáveis com nomes próprios. Em vez de escrever const nome = usuario.nome; const email = usuario.email;, você escreve const { nome, email } = usuario; e as duas variáveis nascem de uma vez, com os valores das propriedades de mesmo nome. A sintaxe espelha a estrutura do objeto: as chaves à esquerda indicam quais campos você quer. Isso deixa o código mais limpo, principalmente quando vários campos serão usados em seguida, e comunica de imediato quais dados aquela parte do programa realmente consome.",
            "Nem sempre o nome da propriedade é o nome que você quer para a variável. Com a sintaxe de renomeação, const { nome: nomeCompleto } = usuario, a variável criada se chama nomeCompleto e recebe o valor da propriedade nome. Também é possível definir valores padrão para campos que podem faltar: const { tema = 'claro' } = preferencias usa 'claro' quando a propriedade tema não existe ou é undefined. Renomear e dar padrão podem ser combinados na mesma extração. Esses dois recursos são muito usados ao receber dados de APIs, em que campos opcionais aparecem e desaparecem conforme o cadastro da pessoa.",
            "Nos arrays, a desestruturação é posicional: const [primeiro, segundo] = lista guarda os itens dos índices 0 e 1 nas variáveis, na ordem escrita. É possível pular posições deixando espaços vazios entre as vírgulas, como const [, segundo] = lista, e definir valores padrão para posições que podem não existir. Um uso elegante é a troca de valores entre duas variáveis sem variável temporária: [a, b] = [b, a] troca os conteúdos em uma linha. Outro uso comum é receber os dois valores de uma função que retorna um par, como coordenadas ou o resultado e o erro de uma operação.",
            "A desestruturação também brilha nos parâmetros de função. Em vez de receber um objeto inteiro e ler campo por campo dentro da função, você desestrutura direto na assinatura: function exibir({ nome, preco }) {...}, e a função já nasce com as variáveis prontas. Isso documenta o que a função espera receber e evita repetições de objeto.propriedade pelo corpo inteiro. O cuidado é garantir que o argumento não seja undefined, pois desestruturar undefined lança erro; um valor padrão para o parâmetro inteiro, como function exibir({ nome } = {}), protege esse caso. Usada com moderação, a desestruturação deixa o código mais declarativo e fácil de ler.",
        ],
        "code": """const usuario = { nome: "Luana", email: "luana@exemplo.com", cidade: "Fortaleza" };

const { nome, email } = usuario;
console.log(nome); // Saída: Luana
console.log(email); // Saída: luana@exemplo.com

const { cidade: cidadeAtual, tema = "claro" } = usuario;
console.log(cidadeAtual); // Saída: Fortaleza
console.log(tema); // Saída: claro

const coordenadas = [-3.73, -38.52];
const [latitude, longitude] = coordenadas;
console.log(latitude, longitude); // Saída: -3.73 -38.52

let a = 1;
let b = 2;
[a, b] = [b, a];
console.log(a, b); // Saída: 2 1""",
        "code_explanation": [
            "`const { nome, email } = usuario` — extrai as propriedades nome e email para variáveis de mesmo nome, numa linha só.",
            "`cidade: cidadeAtual` — a renomeação guarda o valor da propriedade cidade numa variável chamada cidadeAtual.",
            "`tema = \"claro\"` — como o objeto não tem a propriedade tema, o valor padrão 'claro' é usado.",
            "`const [latitude, longitude] = coordenadas` — nos arrays, a extração é posicional: primeiro item para latitude, segundo para longitude.",
            "`[a, b] = [b, a]` — troca os valores das duas variáveis sem precisar de uma variável temporária.",
        ],
        "example2_title": "Aplicando na exibição de um produto da loja",
        "example2_context": "A página de um produto recebe um objeto completo vindo do cadastro, mas a função que monta o cartão de exibição só precisa de nome, preço e, quando houver, do selo de promoção. Desestruturar no parâmetro deixa essa necessidade explícita logo na assinatura.",
        "code2": """function cartaoProduto({ nome, preco, selo = "sem selo" }) {
  return `${nome} - R$ ${preco.toFixed(2)} (${selo})`;
}

const teclado = { nome: "teclado", preco: 149.9, selo: "promoção", estoque: 8 };
const mouse = { nome: "mouse", preco: 79.9, estoque: 20 };

console.log(cartaoProduto(teclado)); // Saída: teclado - R$ 149.90 (promoção)
console.log(cartaoProduto(mouse)); // Saída: mouse - R$ 79.90 (sem selo)""",
        "example2_explanation": "A assinatura da função declara exatamente os campos que ela usa, e o campo estoque, presente nos objetos, é simplesmente ignorado. O selo tem valor padrão, então o mouse, que não tem selo cadastrado, exibe 'sem selo' em vez de undefined. Quem lê a função sabe de imediato o formato esperado do argumento, sem precisar caçar leituras de propriedades pelo corpo. Esse padrão aparece em praticamente todo código moderno que recebe objetos de configuração ou dados de API.",
        "hands_on": [
            "No console, crie const pessoa = { nome: 'Ana', idade: 30, cidade: 'Recife' } e extraia nome e idade com desestruturação, exibindo as variáveis.",
            "Extraia a cidade renomeando para cidadeNatal e exiba a nova variável, confirmando que o objeto não mudou.",
            "Extraia uma propriedade inexistente, como profissao, com valor padrão 'não informada' e exiba o resultado.",
            "Desestruture o array [10, 20, 30] em primeiro e terceiro, pulando o item do meio com uma vírgula vazia.",
            "Troque os valores de duas variáveis usando [x, y] = [y, x] e confira os novos valores no console.",
            "Escreva uma função que recebe um objeto de livro desestruturado no parâmetro e retorna uma frase com título e autor; teste com dois livros.",
        ],
        "exercise": "Dado o objeto const curso = { titulo: 'JavaScript do zero', cargaHoraria: 40, nivel: 'iniciante', preco: 199.9 }, extraia titulo e preco com desestruturação, renomeie cargaHoraria para horas e extraia certificado com valor padrão true. Exiba uma frase com os quatro valores. Depois, desestruture o array const notas = [9, 7.5, 8] nas variáveis primeira, segunda e terceira e exiba a soma delas.",
        "solution_code": """const curso = { titulo: "JavaScript do zero", cargaHoraria: 40, nivel: "iniciante", preco: 199.9 };

const { titulo, preco, cargaHoraria: horas, certificado = true } = curso;
console.log(`${titulo}: ${horas} horas, R$ ${preco.toFixed(2)}, certificado: ${certificado}`);
// Saída: JavaScript do zero: 40 horas, R$ 199.90, certificado: true

const notas = [9, 7.5, 8];
const [primeira, segunda, terceira] = notas;
console.log(primeira + segunda + terceira); // Saída: 24.5""",
        "solution_explanation": "A desestruturação do objeto combina os três recursos da aula: extração direta de titulo e preco, renomeação de cargaHoraria para horas e valor padrão para certificado, que não existia no objeto. O campo nivel foi ignorado, pois não era necessário. No array, a extração posicional distribui as três notas nas variáveis, e a soma confere 24.5. Se alguma variável saiu undefined, confira a grafia da propriedade no objeto: a desestruturação casa os nomes exatamente, incluindo maiúsculas e minúsculas.",
        "challenge": "Escreva uma função resumoPedido que recebe um objeto de pedido desestruturando cliente, total e formaPagamento com valor padrão 'pix', e retorna uma frase de confirmação. Teste com um pedido completo e outro sem formaPagamento. Depois, desestruture o retorno de uma função que devolve [resultado, erro] e exiba os dois valores.",
        "common_error": "O erro mais comum é inverter a renomeação: escrever const { nomeCompleto: nome } = usuario esperando criar nomeCompleto, quando na verdade a sintaxe é propriedade: novoNome, ou seja, o nome novo fica depois dos dois pontos. O diagnóstico é conferir qual variável foi criada e qual valor ela recebeu. Outro deslize é desestruturar algo que pode ser undefined, como o resultado de um find que não encontrou nada, o que lança erro imediato; proteja com um valor padrão, const { nome } = achado || {}. E há quem desestruture demais, extraindo dez campos quando usará dois, poluindo o escopo; extraia só o que a etapa realmente consome.",
        "quiz": [
            {
                "question": "Como renomear uma propriedade ao desestruturar?",
                "answer": "Escrevendo propriedade: novoNome dentro das chaves.",
                "explanation": "O nome da esquerda é a chave no objeto e o da direita é a variável que será criada.",
            },
            {
                "question": "Quando o valor padrão da desestruturação é usado?",
                "answer": "Quando a propriedade não existe ou vale undefined.",
                "explanation": "Se a propriedade existe com outro valor, inclusive null, o padrão não entra em ação.",
            },
            {
                "question": "Na desestruturação de array, o que define qual item vai para cada variável?",
                "answer": "A posição: a ordem das variáveis corresponde aos índices do array.",
                "explanation": "Diferente dos objetos, que casam por nome, os arrays casam por posição, e vírgulas vazias pulam itens.",
            },
        ],
        "summary": "Você aprendeu a extrair valores de objetos e arrays com desestruturação, renomeando campos e definindo valores padrão para o que pode faltar. Viu a técnica em parâmetros de função, documentando o que cada função espera, e na troca de valores sem variável temporária. O resultado é um código mais curto e que declara logo no início quais dados serão usados.",
        "next_bridge": "Extrair valores é metade do caminho; a outra metade é montar objetos e listas novas a partir dos existentes, copiando e sobrescrevendo campos. Na próxima aula, spread e rest vão espalhar propriedades, coletar argumentos e atualizar dados sem mutar o original.",
    },
    {
        "number": 38,
        "title": "Spread e rest",
        "objective": "Ao final desta aula, você saberá usar o operador spread para copiar e combinar arrays e objetos, atualizando campos sem alterar o original. Você também usará o rest para coletar argumentos e o restante de uma desestruturação.",
        "explanation": [
            "Os três pontos do JavaScript têm dois papéis opostos, conforme o lugar onde aparecem. Como spread, eles espalham os itens de um array ou as propriedades de um objeto dentro de uma nova estrutura: [...lista] copia a lista e { ...objeto } copia o objeto. Como rest, eles coletam o que sobrou: nos parâmetros de uma função, juntam todos os argumentos restantes num array; na desestruturação, reúnem as propriedades ou itens que não foram extraídos. A posição decide o significado: espalhando dentro de um literal, é spread; coletando numa variável, é rest. Dominar os dois papéis é dominar a manipulação moderna de dados.",
            "O spread em objetos é a ferramenta padrão para atualizar dados sem mutar o original. Para mudar o preço de um produto preservando o cadastro antigo, escreve-se const atualizado = { ...produto, preco: 89.9 }: todas as propriedades são copiadas e, em seguida, o campo preco é sobrescrito, pois o que vem depois vence o que veio antes. Essa ordem é crucial: { preco: 89.9, ...produto } manteria o preço antigo, porque o espalhamento posterior sobrescreveria o valor novo. Combinar objetos segue a mesma lógica, como juntar configurações padrão com as escolhas da pessoa usuária, deixando as escolhas por último para prevalecerem.",
            "O rest nos parâmetros permite funções que aceitam qualquer quantidade de argumentos: function somar(...numeros) recebe todos os valores num array de verdade, sobre o qual você pode usar reduce, map e filter normalmente. Isso substitui o antigo objeto arguments, que não era um array de verdade. O rest deve ser sempre o último parâmetro, pois coleta tudo que sobrar depois dos parâmetros nomeados, como em function registrar(tipo, ...mensagens). Na desestruturação, o rest separa o que interessa do restante: const { senha, ...dadosPublicos } = usuario cria um objeto sem a senha, padrão muito usado para não vazar campos sensíveis ao exibir ou enviar dados.",
            "Como nas cópias de array, o spread faz cópia rasa: as propriedades de primeiro nível são copiadas, mas objetos aninhados continuam compartilhados entre original e cópia. Alterar atualizado.endereco.cidade também muda o endereço do objeto original, pois os dois apontam para o mesmo objeto interno. Quando a independência do aninhado importa, é preciso espalhar também o nível interno: { ...pedido, endereco: { ...pedido.endereco, cidade: 'Natal' } }. Esse padrão de atualização imutável, nível a nível, é a base de como interfaces modernas tratam estado. Com spread e rest, você copia, combina, atualiza e coleta dados com uma sintaxe única e legível.",
        ],
        "code": """const produto = { nome: "teclado", preco: 149.9, estoque: 8 };
const emPromocao = { ...produto, preco: 119.9 };
console.log(emPromocao); // Saída: { nome: "teclado", preco: 119.9, estoque: 8 }
console.log(produto.preco); // Saída: 149.9

function somar(...numeros) {
  return numeros.reduce((total, n) => total + n, 0);
}
console.log(somar(10, 20, 30)); // Saída: 60
console.log(somar(5, 5)); // Saída: 10

const { estoque, ...semEstoque } = produto;
console.log(semEstoque); // Saída: { nome: "teclado", preco: 149.9 }""",
        "code_explanation": [
            "`{ ...produto, preco: 119.9 }` — copia todas as propriedades do produto e sobrescreve o preço, pois o campo posterior vence.",
            "`console.log(produto.preco)` — o objeto original mantém o preço antigo, provando que a atualização criou um objeto novo.",
            "`function somar(...numeros)` — o rest coleta todos os argumentos num array, seja quantos forem, de dois a muitos.",
            "`numeros.reduce(...)` — como o rest gera um array de verdade, os métodos de array funcionam normalmente sobre ele.",
            "`const { estoque, ...semEstoque } = produto` — o rest na desestruturação reúne as propriedades restantes num novo objeto, sem o estoque.",
        ],
        "example2_title": "Aplicando nas configurações de um aplicativo",
        "example2_context": "Um aplicativo tem configurações padrão de tema, idioma e notificações. Cada pessoa pode personalizar algumas opções, e o sistema precisa montar a configuração final combinando os padrões com as escolhas, sem alterar os padrões que servem para todo mundo.",
        "code2": """const padroes = { tema: "claro", idioma: "pt-BR", notificacoes: true, fonte: 16 };
const escolhasDaAna = { tema: "escuro", fonte: 18 };

const configFinal = { ...padroes, ...escolhasDaAna };
console.log(configFinal);
// Saída: { tema: "escuro", idioma: "pt-BR", notificacoes: true, fonte: 18 }

console.log(padroes.tema); // Saída: claro

const numerosDaSorte = [7, 14, 21];
const todos = [1, 2, ...numerosDaSorte, 99];
console.log(todos); // Saída: [1, 2, 7, 14, 21, 99]""",
        "example2_explanation": "Espalhar os padrões primeiro e as escolhas depois faz as preferências da Ana sobrescreverem apenas tema e fonte, mantendo idioma e notificações dos padrões. Os padrões originais seguem intactos para as próximas pessoas, pois a combinação gerou um objeto novo. No array, o spread despeja os números da sorte no meio da nova lista, entre valores soltos, mostrando a mesma sintaxe trabalhando nas duas estruturas. Esse padrão de mesclar configurações é um dos usos mais frequentes do spread em projetos reais.",
        "hands_on": [
            "No console, copie um objeto de pessoa com { ...pessoa }, altere o nome da cópia e confirme que o original não mudou.",
            "Atualize um campo usando { ...pessoa, idade: 31 } e exiba os dois objetos para comparar.",
            "Inverta a ordem de propósito, { idade: 31, ...pessoa }, e observe qual idade prevalece; anote a regra da ordem.",
            "Escreva uma função maior(...numeros) que retorna o maior valor usando Math.max com spread ou reduce, e teste com quantidades diferentes de argumentos.",
            "Desestruture um objeto de usuário separando a senha do restante com rest e exiba o objeto público resultante.",
            "Combine dois arrays com spread inserindo um item no meio e confira a ordem final dos elementos.",
        ],
        "exercise": "Dado o objeto const perfil = { nome: 'João', cidade: 'São Paulo', plano: 'gratuito' }, crie um novo objeto perfilAtualizado com a cidade alterada para 'Curitiba' e o plano para 'premium', sem alterar o original. Depois, escreva uma função media(...notas) que recebe qualquer quantidade de notas e retorna a média, e teste com as notas 8, 9 e 7. Exiba os dois objetos e a média.",
        "solution_code": """const perfil = { nome: "João", cidade: "São Paulo", plano: "gratuito" };
const perfilAtualizado = { ...perfil, cidade: "Curitiba", plano: "premium" };
console.log(perfil); // Saída: { nome: "João", cidade: "São Paulo", plano: "gratuito" }
console.log(perfilAtualizado); // Saída: { nome: "João", cidade: "Curitiba", plano: "premium" }

function media(...notas) {
  const soma = notas.reduce((total, nota) => total + nota, 0);
  return soma / notas.length;
}
console.log(media(8, 9, 7)); // Saída: 8""",
        "solution_explanation": "O spread copia o perfil e os campos escritos depois sobrescrevem cidade e plano apenas no objeto novo, com o original preservado para conferência. A função media usa rest para coletar as notas num array e reduce para somar, dividindo pela quantidade recebida, o que funciona para qualquer número de argumentos. O critério de acerto é o perfil original intacto, o atualizado com os dois campos novos e a média 8. Se a cidade não mudou, você provavelmente espalhou o perfil depois dos campos novos, e o valor antigo venceu.",
        "challenge": "Dado um pedido com cliente aninhado, const pedido = { numero: 1, cliente: { nome: 'Ana', cidade: 'Recife' } }, crie uma cópia atualizada com a cidade do cliente alterada para 'Olinda', espalhando também o objeto interno, e prove que o pedido original continua com 'Recife'. Depois, escreva uma função registrar(nivel, ...mensagens) que exibe o nível e cada mensagem numerada.",
        "common_error": "O erro mais comum é a ordem do spread na atualização: escrever { preco: 99, ...produto } e estranhar que o preço antigo prevaleceu, porque o espalhamento posterior sobrescreve o campo escrito antes. A regra é: o que vem depois vence, então os valores novos vão por último. O segundo deslize é achar que a cópia com spread é profunda e alterar um objeto aninhado da cópia, afetando o original sem perceber; a cópia é rasa e os níveis internos são compartilhados. O terceiro é colocar o rest no meio dos parâmetros da função, o que gera erro de sintaxe, pois ele precisa ser sempre o último, coletando tudo que sobra.",
        "quiz": [
            {
                "question": "Qual a diferença entre spread e rest, se ambos usam três pontos?",
                "answer": "O spread espalha itens e propriedades numa nova estrutura; o rest coleta o restante numa variável.",
                "explanation": "A posição decide: dentro de um literal, espalha; numa variável ou parâmetro, coleta.",
            },
            {
                "question": "Em { ...produto, preco: 99 }, qual preço prevalece e por quê?",
                "answer": "O 99, porque propriedades escritas depois sobrescrevem as anteriores.",
                "explanation": "Por isso os valores novos de uma atualização devem vir depois do espalhamento do objeto original.",
            },
            {
                "question": "A cópia feita com spread é profunda?",
                "answer": "Não, é rasa: objetos aninhados continuam compartilhados com o original.",
                "explanation": "Para independência total, é preciso espalhar também cada nível interno que será alterado.",
            },
        ],
        "summary": "Você aprendeu os dois papéis dos três pontos: spread para copiar, combinar e atualizar arrays e objetos sem mutar o original, e rest para coletar argumentos e o restante de desestruturações. Viu que a ordem importa na sobrescrita de campos e que a cópia é rasa, exigindo espalhar também os níveis aninhados. Configurações mescladas e perfis atualizados mostraram o padrão em ação.",
        "next_bridge": "Você já usa crases e interpolações há algumas aulas, mas ainda não estudou o recurso a fundo. Na próxima aula, as template strings vão ganhar o palco: textos em várias linhas, expressões embutidas e a montagem de mensagens e trechos de HTML com clareza.",
    },
    {
        "number": 39,
        "title": "Template strings",
        "objective": "Ao final desta aula, você saberá montar textos com template strings, interpolando variáveis e expressões e escrevendo textos em várias linhas. Você também comparará essa sintaxe com a concatenação antiga e saberá quando cada uma aparece.",
        "explanation": [
            "Template strings são textos delimitados por crases, em vez de aspas simples ou duplas, e trazem dois superpoderes: interpolar valores com a sintaxe ${...} e quebrar linhas livremente. Dentro das chaves da interpolação pode ir qualquer expressão válida: uma variável, uma conta, uma chamada de método, um ternário. O resultado da expressão é convertido para texto e encaixado naquele ponto da frase. Comparado à concatenação antiga, com sinais de mais e aspas abrindo e fechando, o template mantém a frase legível como um texto contínuo, com os espaços e a pontuação exatamente onde serão exibidos, o que reduz erros de espaço faltando ou sobrando.",
            "A quebra de linhas é o segundo recurso: dentro das crases, apertar Enter no código produz uma quebra real no texto, sem precisar do caractere especial \\n. Isso é perfeito para montar mensagens, recibos, endereços e trechos de HTML em várias linhas, mantendo a estrutura visual no código. Um cuidado é a indentação: os espaços usados para alinhar o código dentro do template também fazem parte do texto, o que pode gerar recuos indesejados na saída. Em textos para exibição simples, isso raramente importa; em HTML gerado, o navegador ignora espaços extras na maioria dos casos. Conhecer esse comportamento evita surpresas ao comparar textos com igualdade estrita.",
            "As expressões dentro de ${...} podem ser tão elaboradas quanto necessário, mas a legibilidade pede moderação. Formatar um preço com toFixed, escolher uma palavra com ternário conforme a quantidade, ou chamar uma função que devolve um texto são usos ideais. Já enfiar uma lógica longa e aninhada dentro da interpolação torna a frase difícil de ler; nesses casos, calcule o valor antes, numa variável com nome claro, e interpole só a variável. Também é possível aninhar template strings dentro de expressões, como montar uma lista com map e join dentro de uma frase maior, padrão comum ao gerar itens de uma lista em HTML a partir de dados.",
            "Alguns detalhes completam o domínio do recurso. Para exibir uma crase ou a sequência ${ literalmente dentro do texto, usa-se a barra invertida de escape, \\` e \\${. Template strings também podem ser combinadas com métodos de string normalmente, pois o resultado é uma string comum. E existe um recurso avançado, as funções de tag, em que uma função processa o template antes de virar texto, usado por bibliotecas para montar consultas e estilos com segurança; você não precisa dele agora, mas reconhecer a sintaxe evita estranhamento ao ler código alheio. No dia a dia, crases com interpolações claras substituem quase toda concatenação manual de textos.",
        ],
        "code": """const nome = "Beatriz";
const pontos = 1250;
const nivel = pontos >= 1000 ? "ouro" : "prata";

const mensagem = `Olá, ${nome}! Você tem ${pontos} pontos e está no nível ${nivel}.`;
console.log(mensagem);
// Saída: Olá, Beatriz! Você tem 1250 pontos e está no nível ouro.

const preco = 59.9;
const quantidade = 3;
console.log(`Total: R$ ${(preco * quantidade).toFixed(2)}`);
// Saída: Total: R$ 179.70

const itens = 1;
console.log(`Você tem ${itens} ${itens === 1 ? "item" : "itens"} no carrinho.`);
// Saída: Você tem 1 item no carrinho.""",
        "code_explanation": [
            "`Olá, ${nome}! ...` — as crases delimitam o template e cada ${...} encaixa o valor da variável no texto.",
            "`${pontos}` e `${nivel}` — números e textos são convertidos e inseridos na frase sem concatenação manual.",
            "`${(preco * quantidade).toFixed(2)}` — dentro da interpolação pode haver uma conta e uma chamada de método, com o resultado formatado.",
            "`${itens === 1 ? \"item\" : \"itens\"}` — o ternário escolhe a palavra no singular ou plural conforme a quantidade.",
            "A frase inteira permanece legível como texto contínuo, com espaços e pontuação visíveis exatamente como serão exibidos.",
        ],
        "example2_title": "Aplicando no recibo de uma compra",
        "example2_context": "Uma loja precisa gerar o recibo de uma compra em várias linhas, com os itens listados, o total e uma mensagem de agradecimento personalizada. O template em múltiplas linhas, combinado com map e join, monta o documento inteiro de uma vez.",
        "code2": """const cliente = "Carlos";
const itens = [
  { nome: "caderno", preco: 15 },
  { nome: "caneta", preco: 2.5 },
  { nome: "mochila", preco: 120 },
];
const total = itens.reduce((soma, item) => soma + item.preco, 0);

const recibo = `Recibo de compra
Cliente: ${cliente}
--------------------------
${itens.map(item => `${item.nome}: R$ ${item.preco.toFixed(2)}`).join("\\n")}
--------------------------
Total: R$ ${total.toFixed(2)}
Obrigado pela preferência, ${cliente}!`;

console.log(recibo);
// Saída:
// Recibo de compra
// Cliente: Carlos
// --------------------------
// caderno: R$ 15.00
// caneta: R$ 2.50
// mochila: R$ 120.00
// --------------------------
// Total: R$ 137.50
// Obrigado pela preferência, Carlos!""",
        "example2_explanation": "O template ocupa várias linhas no código e cada quebra vira uma linha do recibo, sem nenhum \\n manual nas partes fixas. A lista de itens é gerada com map, transformando cada objeto numa linha de texto, e o join com quebra de linha costura essas linhas num bloco só, interpolado no meio do recibo. O total, calculado antes com reduce, entra já formatado. Esse padrão, template grande com trechos gerados por map e join, é exatamente como se montam listas e cartões em HTML a partir de dados, habilidade que você usará ao trabalhar com o DOM.",
        "hands_on": [
            "No console, crie variáveis de nome e idade e monte uma frase de apresentação com template string, exibindo o resultado.",
            "Reescreva a mesma frase usando concatenação com + e compare a legibilidade das duas versões.",
            "Monte um endereço em três linhas usando um único template com quebras de linha reais e exiba no console.",
            "Interpole uma conta direta, como ${7 * 6}, e uma chamada de método, como ${'ana'.toUpperCase()}, dentro de frases.",
            "Use um ternário dentro da interpolação para exibir 'aprovado' ou 'reprovado' conforme uma nota guardada em variável.",
            "Gere uma lista numerada a partir de um array de nomes usando map, join com quebra de linha e um template ao redor.",
        ],
        "exercise": "Crie as variáveis produto = 'fone de ouvido', preco = 199.9 e parcelas = 4. Usando uma template string, monte e exiba a frase: 'O fone de ouvido custa R$ 199.90 ou 4x de R$ 49.98 sem juros.', calculando o valor da parcela dentro da interpolação e formatando os valores com duas casas decimais. Depois, monte um texto de duas linhas com o nome do produto na primeira e o preço à vista com dez por cento de desconto na segunda.",
        "solution_code": """const produto = "fone de ouvido";
const preco = 199.9;
const parcelas = 4;

console.log(`O ${produto} custa R$ ${preco.toFixed(2)} ou ${parcelas}x de R$ ${(preco / parcelas).toFixed(2)} sem juros.`);
// Saída: O fone de ouvido custa R$ 199.90 ou 4x de R$ 49.98 sem juros.

const oferta = `${produto}
À vista: R$ ${(preco * 0.9).toFixed(2)}`;
console.log(oferta);
// Saída:
// fone de ouvido
// À vista: R$ 179.91""",
        "solution_explanation": "A frase interpola o produto, o preço formatado, a quantidade de parcelas e o valor de cada parcela calculado dentro da própria interpolação, com toFixed garantindo as duas casas e o arredondamento de 49.975 para 49.98. O segundo texto usa a quebra de linha real do template e aplica o desconto de dez por cento multiplicando por 0.9. O critério de acerto são os valores exibidos exatamente como pedidos. Se algum valor saiu com muitas casas decimais, faltou o toFixed; se a frase quebrou em lugares estranhos, confira onde as crases abrem e fecham.",
        "challenge": "Monte uma função etiqueta(aluno) que retorna um texto de três linhas com nome, turma e média formatada, usando template string e desestruturação no parâmetro. Depois, gere as etiquetas de uma lista com três alunos usando map e join com uma linha em branco entre elas, e exiba o resultado completo.",
        "common_error": "O erro mais comum é usar aspas comuns esperando interpolação: escrever 'Olá, ${nome}' com aspas simples exibe o texto literalmente, incluindo o ${nome}, sem substituir nada. Só as crases ativam a interpolação. O diagnóstico é olhar o delimitador do texto quando a saída mostra ${...} cru. Outro deslize é esquecer de fechar a chave da interpolação ou a crase final, gerando erro de sintaxe que aponta para uma linha confusa; conferir os pares de crases e chaves resolve. E há o recuo indesejado: indentar as linhas internas do template para alinhar com o código coloca espaços extras no texto final, o que importa ao comparar strings ou gerar arquivos.",
        "quiz": [
            {
                "question": "Qual delimitador ativa a interpolação com ${...}?",
                "answer": "A crase, que delimita as template strings.",
                "explanation": "Com aspas simples ou duplas, o ${...} é tratado como texto comum e aparece literalmente na saída.",
            },
            {
                "question": "O que pode ir dentro de ${...}?",
                "answer": "Qualquer expressão válida: variável, conta, chamada de método ou ternário.",
                "explanation": "O resultado da expressão é convertido para texto e encaixado naquele ponto da frase.",
            },
            {
                "question": "Como criar um texto em várias linhas com template string?",
                "answer": "Escrevendo as quebras de linha diretamente dentro das crases.",
                "explanation": "Cada Enter no código vira uma quebra real no texto, sem precisar do caractere \\n.",
            },
        ],
        "summary": "Você aprendeu a montar textos com template strings, interpolando variáveis e expressões e escrevendo em várias linhas com quebras reais. Viu como isso substitui a concatenação manual com mais legibilidade e como map com join gera listas dentro de um texto maior. Recibos, mensagens personalizadas e trechos de HTML são aplicações diretas desse recurso.",
        "next_bridge": "Montar textos é metade do trabalho; a outra metade é limpar, buscar, cortar e transformar textos que chegam de formulários e APIs. Na próxima aula, os métodos de string essenciais vão tratar maiúsculas, espaços, substituições e divisões com segurança.",
    },
    {
        "number": 40,
        "title": "Métodos de string essenciais",
        "objective": "Ao final desta aula, você saberá limpar e transformar textos com trim, toLowerCase, toUpperCase, includes, replace, slice, split e padStart. Você também entenderá que strings são imutáveis e que cada método devolve um texto novo.",
        "explanation": [
            "Textos que chegam de formulários, buscas e cadastros quase nunca vêm prontos: têm espaços sobrando, maiúsculas inconsistentes e formatos variados. Os métodos de string são as ferramentas de limpeza e transformação. O trim remove espaços do início e do fim, essencial antes de guardar um nome ou comparar um e-mail. toLowerCase e toUpperCase convertem a caixa das letras, e a combinação trim().toLowerCase() é o padrão para normalizar entradas antes de comparar, garantindo que ' Ana@Exemplo.com ' e 'ana@exemplo.com' sejam tratados como o mesmo endereço. Como os métodos retornam textos novos, eles podem ser encadeados numa sequência de limpeza legível.",
            "Para investigar o conteúdo de um texto, includes responde se um trecho existe dentro dele, retornando verdadeiro ou falso, e é a base das buscas simples. startsWith e endsWith verificam o começo e o fim, úteis para conferir prefixos e extensões de arquivo. O indexOf devolve a posição de um trecho, ou -1 se ele não existir, quando você precisa saber onde algo está. Lembre que essas buscas diferenciam maiúsculas de minúsculas; para uma busca tolerante, normalize os dois lados com toLowerCase antes de comparar, padrão que você já viu ao filtrar nomes. A propriedade length informa quantos caracteres o texto tem, base de validações de tamanho mínimo e máximo.",
            "Para transformar, replace troca um trecho por outro, mas atenção: com um texto simples como primeiro argumento, ele substitui apenas a primeira ocorrência; para trocar todas, usa-se replaceAll ou uma expressão regular global, que você verá mais adiante. O slice recorta um pedaço do texto pelos índices, com o fim exclusivo, igual ao slice dos arrays, e aceita índices negativos para contar do fim. O split quebra um texto num array usando um separador, como transformar 'ana,bia,caio' numa lista de nomes, e o join dos arrays faz o caminho inverso. Juntos, split e join permitem trocar separadores e processar listas que chegam como texto único.",
            "Dois métodos de formatação completam o kit: padStart e padEnd preenchem o texto até um tamanho desejado com um caractere repetido, perfeitos para códigos com zeros à esquerda, como transformar 7 em '007', e para alinhar colunas de um relatório em texto. repeat repete um trecho várias vezes, útil para linhas divisórias. O ponto que amarra tudo é a imutabilidade: strings nunca mudam no lugar; cada método devolve um texto novo e o original permanece intacto, então é preciso guardar o retorno numa variável para aproveitar a transformação. Esquecer de guardar o retorno é o erro clássico de quem chama nome.trim() e estranha que o nome continua com espaços.",
        ],
        "code": """const entrada = "  Ana.Silva@Exemplo.com  ";
const email = entrada.trim().toLowerCase();
console.log(email); // Saída: ana.silva@exemplo.com
console.log(entrada); // Saída: "  Ana.Silva@Exemplo.com  " (original intacto)

console.log(email.includes("@")); // Saída: true
console.log(email.startsWith("ana")); // Saída: true
console.log(email.endsWith(".com")); // Saída: true

const usuario = email.slice(0, email.indexOf("@"));
console.log(usuario); // Saída: ana.silva

console.log("7".padStart(3, "0")); // Saída: 007""",
        "code_explanation": [
            "`entrada.trim().toLowerCase()` — encadeia a remoção dos espaços das pontas com a conversão para minúsculas, normalizando o e-mail.",
            "`console.log(entrada)` — o texto original continua com espaços e maiúsculas, pois strings são imutáveis e cada método devolve um novo texto.",
            "`email.includes(\"@\")` — verifica se o trecho existe no texto, retornando verdadeiro ou falso para validações rápidas.",
            "`email.slice(0, email.indexOf(\"@\"))` — recorta do início até a posição do arroba, extraindo o nome de usuário do e-mail.",
            "`\"7\".padStart(3, \"0\")` — preenche o início com zeros até o texto ter três caracteres, formato comum de códigos.",
        ],
        "example2_title": "Aplicando na geração de um endereço amigável de artigo",
        "example2_context": "Um blog transforma o título de cada artigo num endereço amigável, o chamado slug: tudo em minúsculas, sem espaços nas pontas e com hífens no lugar dos espaços internos. Os métodos de string fazem essa conversão em uma sequência curta.",
        "code2": """const titulo = "  Como Aprender JavaScript em 2026  ";

const slug = titulo
  .trim()
  .toLowerCase()
  .replaceAll(" ", "-");

console.log(slug); // Saída: como-aprender-javascript-em-2026

const tags = "javascript, iniciante, arrays";
const listaTags = tags.split(", ");
console.log(listaTags); // Saída: ["javascript", "iniciante", "arrays"]
console.log(listaTags.join(" | ")); // Saída: javascript | iniciante | arrays""",
        "example2_explanation": "A sequência de limpeza remove os espaços das pontas, baixa a caixa das letras e troca todos os espaços internos por hífens com replaceAll, que, diferente do replace simples, substitui todas as ocorrências. O resultado é um endereço legível e seguro para URL. Em seguida, o split quebra o texto de tags num array de verdade, pronto para virar etiquetas clicáveis, e o join remonta a lista com outro separador para exibição. Esse vai e volta entre texto e lista é constante no tratamento de dados vindos de formulários.",
        "hands_on": [
            "No console, normalize o texto '  MARIA Clara  ' com trim e toLowerCase, guardando o retorno e exibindo o resultado.",
            "Verifique com includes se a frase 'aprendendo javascript' contém 'java' e depois se contém 'python', observando os booleanos.",
            "Extraia a extensão de 'relatorio.pdf' usando slice a partir do indexOf do ponto e exiba o resultado.",
            "Troque a palavra 'gato' por 'cachorro' na frase 'o gato dorme e o gato come' usando replace e depois replaceAll, comparando os resultados.",
            "Quebre o texto 'segunda-terça-quarta' com split usando o hífen e exiba o array resultante e o seu comprimento.",
            "Formate os números de 1 a 3 como códigos de três dígitos com padStart, exibindo '001', '002' e '003'.",
        ],
        "exercise": "Dada a entrada const nomeDigitado = '  joão pedro santos  ', produza o nome limpo sem espaços nas pontas e com cada palavra começando em maiúscula, usando split, map e join. Depois, verifique se o nome limpo contém 'Pedro' usando includes e exiba o resultado. Por fim, gere um código de matrícula a partir do número 42, formatado com cinco dígitos e zeros à esquerda, e exiba esse código.",
        "solution_code": """const nomeDigitado = "  joão pedro santos  ";

const nomeLimpo = nomeDigitado
  .trim()
  .split(" ")
  .map(palavra => palavra[0].toUpperCase() + palavra.slice(1))
  .join(" ");

console.log(nomeLimpo); // Saída: João Pedro Santos
console.log(nomeLimpo.includes("Pedro")); // Saída: true

const matricula = String(42).padStart(5, "0");
console.log(matricula); // Saída: 00042""",
        "solution_explanation": "O trim remove os espaços das pontas, o split separa as palavras, o map capitaliza a primeira letra de cada uma combinando toUpperCase com o restante via slice, e o join remonta o nome com espaços simples. O includes confirma a presença de 'Pedro' já com a caixa correta, e a matrícula usa String(42) para converter o número em texto antes do padStart, pois padStart é método de string. O critério de acerto são as três saídas exibidas. Se o nome saiu com espaços duplicados, provavelmente o trim foi esquecido antes do split.",
        "challenge": "Escreva uma função mascararEmail(email) que devolve o e-mail com o nome de usuário parcialmente escondido, mantendo a primeira letra e trocando o restante por asteriscos com repeat, como 'a***@exemplo.com'. Use indexOf, slice e repeat, e teste com dois e-mails de tamanhos diferentes.",
        "common_error": "O erro clássico é chamar um método de string e descartar o retorno, esperando que o texto original mude: nome.trim() sozinho não limpa nada, pois strings são imutáveis e o texto limpo é o valor retornado. O diagnóstico é exibir a variável depois da chamada e ver que ela não mudou; a correção é guardar o retorno, nome = nome.trim() ou numa nova variável. O segundo deslize é usar replace esperando trocar todas as ocorrências e ver só a primeira trocada; para todas, use replaceAll. E há a busca que falha por caixa das letras: includes('Ana') não encontra 'ana', então normalize os dois lados com toLowerCase antes de comparar.",
        "quiz": [
            {
                "question": "O método trim altera o texto original?",
                "answer": "Não, ele devolve um texto novo sem os espaços das pontas.",
                "explanation": "Strings são imutáveis; é preciso guardar o retorno para aproveitar qualquer transformação.",
            },
            {
                "question": "Qual a diferença entre replace e replaceAll com texto simples?",
                "answer": "O replace troca só a primeira ocorrência; o replaceAll troca todas.",
                "explanation": "Para substituir um separador que aparece várias vezes, como espaços num slug, o replaceAll é o correto.",
            },
            {
                "question": "O que o split devolve?",
                "answer": "Um array com os pedaços do texto, separados pelo separador informado.",
                "explanation": "É assim que um texto de tags ou nomes separados por vírgula vira uma lista de verdade.",
            },
        ],
        "summary": "Você aprendeu a limpar textos com trim e conversão de caixa, investigar conteúdo com includes, startsWith, endsWith e indexOf, e transformar com replace, replaceAll, slice, split e padStart. O fio condutor é a imutabilidade: cada método devolve um texto novo e o retorno precisa ser guardado. Normalizar entradas e gerar slugs e códigos são aplicações imediatas desse kit.",
        "next_bridge": "Textos tratados, é hora de tratar números com o mesmo cuidado: arredondamentos, valores aleatórios, limites e formatação de preços. Na próxima aula, o objeto Math e os métodos numéricos vão cuidar das contas que aparecem em qualquer loja, jogo ou relatório.",
    },
    {
        "number": 41,
        "title": "Números, Math e arredondamentos",
        "objective": "Ao final desta aula, você saberá arredondar números com Math.round, floor, ceil e trunc, gerar valores aleatórios em intervalos e encontrar maiores e menores com Math.max e Math.min. Você também distinguirá formatação para exibição de arredondamento para cálculo.",
        "explanation": [
            "O objeto Math reúne as funções matemáticas do JavaScript, acessadas como Math.round, Math.floor e companhia, sem precisar criar instância alguma. Para arredondar, cada função tem uma direção: Math.round vai para o inteiro mais próximo, com metades subindo; Math.floor sempre desce, para o inteiro abaixo; Math.ceil sempre sobe, para o inteiro acima; e Math.trunc apenas corta a parte decimal, sem se importar com o valor dela. A escolha depende do significado: páginas de um relatório usam ceil, pois meia página ainda é uma página; idades completas usam floor; preços de exibição costumam usar round. Confundir floor com trunc aparece nos números negativos, em que floor desce mais um degrau e trunc apenas corta.",
            "Arredondar para casas decimais exige um truque, pois as funções do Math trabalham com inteiros. O padrão é multiplicar, arredondar e dividir: Math.round(valor * 100) / 100 arredonda para duas casas. Já o método toFixed, que você vem usando para preços, formata o número como texto com a quantidade de casas pedida, arredondando no processo. A diferença é crucial: toFixed devolve uma string, pronta para exibição, mas inadequada para continuar calculando sem converter de volta. A regra prática é calcular com números até o fim e formatar com toFixed apenas no momento de mostrar, evitando somar textos ou perder precisão no meio das contas.",
            "Para sorteios e jogos, Math.random devolve um número decimal entre 0, inclusive, e 1, exclusive, diferente a cada chamada. Para transformar isso num inteiro dentro de um intervalo, usa-se a receita Math.floor(Math.random() * quantidade) + início: multiplicar amplia a faixa, floor corta para inteiro e somar o início desloca o intervalo. Um dado de seis lados é Math.floor(Math.random() * 6) + 1, gerando de 1 a 6. Sortear um item de uma lista segue a mesma ideia, gerando um índice aleatório entre 0 e o comprimento menos um. Como o resultado muda a cada execução, testar sorteios pede rodar várias vezes e conferir se os valores ficam dentro do intervalo esperado.",
            "Math.max e Math.min devolvem o maior e o menor entre os valores passados, e combinados com spread funcionam sobre arrays: Math.max(...notas) encontra a maior nota sem laço manual. Math.abs devolve o valor absoluto, útil para distâncias e diferenças sem sinal, e Math.pow ou o operador ** calculam potências. Um cuidado de fundo: números decimais em JavaScript são aproximações binárias, e contas como 0.1 + 0.2 resultam em 0.30000000000000004. Em dinheiro, a prática segura é trabalhar com centavos inteiros durante os cálculos e dividir por 100 só na exibição, evitando centavos fantasmas. Conhecer essas ferramentas e armadilhas deixa suas contas confiáveis.",
        ],
        "code": """console.log(Math.round(4.5)); // Saída: 5
console.log(Math.round(4.4)); // Saída: 4
console.log(Math.floor(4.9)); // Saída: 4
console.log(Math.ceil(4.1)); // Saída: 5
console.log(Math.trunc(4.9)); // Saída: 4
console.log(Math.floor(-4.1)); // Saída: -5
console.log(Math.trunc(-4.9)); // Saída: -4

const preco = 19.995;
console.log(Math.round(preco * 100) / 100); // Saída: 20
console.log(preco.toFixed(2)); // Saída: "20.00" (texto)

const notas = [7, 9.5, 6, 8];
console.log(Math.max(...notas)); // Saída: 9.5
console.log(Math.min(...notas)); // Saída: 6""",
        "code_explanation": [
            "`Math.round(4.5)` — arredonda para o inteiro mais próximo, e a metade sobe, resultando em 5.",
            "`Math.floor` e `Math.ceil` — descem e sobem sempre, independentemente da parte decimal, como mostram 4.9 virando 4 e 4.1 virando 5.",
            "`Math.floor(-4.1)` versus `Math.trunc(-4.9)` — nos negativos, floor desce para -5, enquanto trunc apenas corta o decimal e fica em -4.",
            "`Math.round(preco * 100) / 100` — multiplica, arredonda e divide para obter duas casas decimais mantendo o valor numérico.",
            "`Math.max(...notas)` — o spread despeja os itens do array como argumentos, e o Math devolve o maior deles.",
        ],
        "example2_title": "Aplicando num sorteio de brindes e no frete de uma loja",
        "example2_context": "Uma loja sorteia um brinde entre os clientes do dia e calcula quantas caixas de envio um pedido precisa, sabendo que cada caixa comporta até cinco itens e que uma caixa parcialmente cheia também conta como caixa.",
        "code2": """const clientes = ["Ana", "Bruno", "Clara", "Diego", "Elisa"];
const indiceSorteado = Math.floor(Math.random() * clientes.length);
console.log(`Brinde para: ${clientes[indiceSorteado]}`);
// Saída: um dos cinco nomes, diferente a cada execução

function rolarDado() {
  return Math.floor(Math.random() * 6) + 1;
}
console.log(rolarDado()); // Saída: um inteiro de 1 a 6

const itensDoPedido = 23;
const caixas = Math.ceil(itensDoPedido / 5);
console.log(`Caixas necessárias: ${caixas}`); // Saída: Caixas necessárias: 5""",
        "example2_explanation": "O índice sorteado multiplica o aleatório pelo tamanho da lista e corta com floor, gerando um inteiro válido entre 0 e 4, sem nunca alcançar o comprimento da lista. O dado segue a mesma receita, deslocada em um para ir de 1 a 6. Já as caixas usam ceil porque 23 itens em caixas de 5 dão 4,6 caixas, e na prática são necessárias 5 caixas físicas. Escolher a direção do arredondamento conforme o significado do problema é a habilidade central desta aula, mais do que decorar os nomes das funções.",
        "hands_on": [
            "No console, compare Math.round, floor, ceil e trunc sobre 7.5, 7.1 e 7.9, anotando os quatro resultados de cada número.",
            "Repita a comparação com -7.1 e -7.9 e observe a diferença entre floor e trunc nos negativos.",
            "Arredonde 3.14159 para duas casas usando multiplicar, Math.round e dividir, e depois formate com toFixed(2), conferindo o tipo de cada resultado com typeof.",
            "Gere dez números aleatórios entre 1 e 100 com a receita do dado adaptada e confirme que todos ficam dentro do intervalo.",
            "Encontre o maior e o menor valor de uma lista de temperaturas usando Math.max e Math.min com spread.",
            "Calcule quantas páginas de 10 itens são necessárias para listar 47 produtos, usando Math.ceil, e confira o resultado manualmente.",
        ],
        "exercise": "Uma conta de restaurante deu R$ 187,60 para ser dividida entre 4 pessoas. Calcule o valor por pessoa, exiba esse valor formatado com duas casas decimais e também o valor arredondado para cima em reais inteiros, usando Math.ceil. Depois, gere um número inteiro aleatório entre 1 e 50 e exiba uma frase dizendo qual número foi sorteado, aceitando que ele muda a cada execução.",
        "solution_code": """const conta = 187.6;
const pessoas = 4;
const porPessoa = conta / pessoas;

console.log(`Por pessoa: R$ ${porPessoa.toFixed(2)}`); // Saída: Por pessoa: R$ 46.90
console.log(`Arredondando para cima: R$ ${Math.ceil(porPessoa)}`);
// Saída: Arredondando para cima: R$ 47

const sorteado = Math.floor(Math.random() * 50) + 1;
console.log(`Número sorteado: ${sorteado}`); // Saída: um inteiro de 1 a 50""",
        "solution_explanation": "A divisão gera 46.9, exibido como 46.90 pelo toFixed, que é formatação para leitura. O Math.ceil sobe para 47 reais inteiros, útil se o grupo preferir pagar valores redondos. O sorteio usa a receita padrão: multiplicar por 50, cortar com floor e somar 1, garantindo um inteiro entre 1 e 50, nunca 0 nem 51. O critério de acerto são os dois primeiros valores exatos e o sorteado dentro do intervalo ao rodar várias vezes. Se o sorteado já apareceu como 0, faltou o + 1 no fim da receita.",
        "challenge": "Escreva uma função precoFinal(preco, descontoPercentual) que aplica o desconto e devolve o valor arredondado para duas casas usando a técnica de multiplicar, arredondar e dividir, mantendo o retorno numérico. Teste com 199.9 e 15 por cento. Depois, simule mil rolagens de um dado e conte quantas vezes saiu o número 6, usando um laço e a receita do sorteio.",
        "common_error": "O erro mais comum é tratar o retorno do toFixed como número e continuar calculando com ele: como é texto, somar dois valores formatados concatena em vez de somar, gerando resultados absurdos como '10.00' + '5.00' virando '10.005.00'. O diagnóstico é conferir typeof do valor antes da conta; a correção é formatar só na exibição ou converter de volta com Number. O segundo deslize é gerar aleatórios fora do intervalo, esquecendo o floor ou o deslocamento inicial, produzindo decimais ou zeros inesperados. E há a surpresa do 0.1 + 0.2 diferente de 0.3, que pede trabalhar com centavos inteiros em contas de dinheiro.",
        "quiz": [
            {
                "question": "Qual a diferença entre Math.floor e Math.trunc num número negativo como -4.9?",
                "answer": "Floor devolve -5, descendo; trunc devolve -4, apenas cortando o decimal.",
                "explanation": "Nos positivos os dois coincidem, mas nos negativos a direção do floor continua sendo para baixo.",
            },
            {
                "question": "O que o toFixed devolve?",
                "answer": "Um texto formatado com as casas decimais pedidas.",
                "explanation": "Ele serve para exibição; para continuar calculando, mantenha o número e formate só no fim.",
            },
            {
                "question": "Como gerar um inteiro aleatório de 1 a 6?",
                "answer": "Com Math.floor(Math.random() * 6) + 1.",
                "explanation": "Multiplicar amplia a faixa, floor corta para inteiro de 0 a 5 e somar 1 desloca para 1 a 6.",
            },
        ],
        "summary": "Você aprendeu as quatro direções de arredondamento do Math e quando cada uma faz sentido no problema. Viu a técnica de arredondar casas decimais mantendo o número, a diferença para o toFixed que formata como texto, e a receita de inteiros aleatórios em intervalos. Math.max e Math.min com spread e o cuidado com centavos completam o tratamento confiável de números.",
        "next_bridge": "Números e textos estão sob controle; falta o tempo. Na próxima aula, o objeto Date vai criar datas, ler dia, mês e ano, calcular prazos e formatar datas no padrão brasileiro, com a armadilha dos meses que começam em zero.",
    },
    {
        "number": 42,
        "title": "Datas e horas com Date",
        "objective": "Ao final desta aula, você saberá criar datas com Date, ler suas partes, calcular diferenças em dias e formatá-las no padrão brasileiro. Você também entenderá por que os meses começam em zero e como evitar esse erro clássico.",
        "explanation": [
            "O objeto Date representa um instante no tempo: uma data com hora, minuto, segundo e milissegundo. Criar com new Date() captura o momento atual do relógio do aparelho; passar ano, mês e dia cria uma data específica, como new Date(2026, 11, 25) para o Natal de 2026. Repare no mês 11 para dezembro: os meses no JavaScript são numerados de 0 a 11, janeiro é 0 e dezembro é 11, herança de linguagens antigas que continua pegando iniciantes. Os dias do mês, ao contrário, começam em 1, e o dia da semana vai de 0, domingo, a 6, sábado. Guardar essas três numerações diferentes é o primeiro passo para não errar datas.",
            "Para ler as partes de uma data, usam-se métodos como getFullYear para o ano com quatro dígitos, getMonth para o mês de 0 a 11, getDate para o dia do mês e getDay para o dia da semana. Horas, minutos e segundos vêm de getHours, getMinutes e getSeconds. Como getMonth devolve o mês deslocado, exibir uma data montada manualmente pede somar 1 ao mês e preencher dia e mês com dois dígitos usando padStart, que você já conhece. Confundir getDate, dia do mês, com getDay, dia da semana, é outro deslize frequente: os nomes são parecidos, mas os valores são completamente diferentes, e o erro passa despercebido em testes rápidos.",
            "Datas podem ser subtraídas: a diferença entre dois objetos Date é um número de milissegundos, que dividido por 1000, 60, 60 e 24 vira dias. Essa conta é a base para prazos de entrega, dias restantes de uma assinatura e idades. Para somar dias a uma data, cria-se uma cópia e usa-se setDate com o dia atual mais a quantidade desejada; o próprio Date ajusta a virada de mês e de ano automaticamente, sem você precisar saber quantos dias o mês tem. Comparar datas com maior e menor também funciona, pois por baixo elas são números de milissegundos desde 1970, o chamado timestamp, acessível com getTime ou Date.now para o instante atual.",
            "Para exibir datas de forma amigável, o método toLocaleDateString com o idioma 'pt-BR' formata no padrão brasileiro, dia/mês/ano, e aceita opções para mostrar o mês por extenso e o dia da semana. Isso evita montar textos manualmente e respeita as convenções de cada país. Um cuidado importante é o fuso horário: uma data criada a partir de texto no formato ISO, como '2026-12-25', é interpretada em horário universal e pode aparecer como dia 24 em fusos negativos, como o do Brasil, ao ser exibida localmente. Para datas sem hora, como aniversários e vencimentos, prefira criar com ano, mês e dia separados, que usa o horário local e evita o deslocamento de um dia.",
        ],
        "code": """const natal = new Date(2026, 11, 25);
console.log(natal.getFullYear()); // Saída: 2026
console.log(natal.getMonth()); // Saída: 11 (dezembro, pois janeiro é 0)
console.log(natal.getDate()); // Saída: 25
console.log(natal.getDay()); // Saída: 5 (sexta-feira, pois domingo é 0)

console.log(natal.toLocaleDateString("pt-BR")); // Saída: 25/12/2026

const hoje = new Date(2026, 11, 16);
const diferencaMs = natal - hoje;
const dias = diferencaMs / (1000 * 60 * 60 * 24);
console.log(`Faltam ${dias} dias para o Natal.`); // Saída: Faltam 9 dias para o Natal.""",
        "code_explanation": [
            "`new Date(2026, 11, 25)` — cria 25 de dezembro de 2026; o mês 11 é dezembro porque a contagem começa em zero.",
            "`natal.getMonth()` — devolve 11, confirmando a numeração deslocada dos meses que exige somar 1 ao exibir manualmente.",
            "`natal.getDay()` — devolve o dia da semana, 5 para sexta-feira, diferente de getDate, que devolve o dia do mês, 25.",
            "`toLocaleDateString(\"pt-BR\")` — formata a data no padrão brasileiro sem montagem manual de texto.",
            "`natal - hoje` — a subtração de datas gera milissegundos, convertidos para dias dividindo por 1000, 60, 60 e 24.",
        ],
        "example2_title": "Aplicando no prazo de entrega de um pedido",
        "example2_context": "Uma loja promete entregar em sete dias corridos a partir da compra e quer mostrar a data prevista por extenso, além de avisar quantos dias faltam. O cálculo soma dias à data da compra deixando o Date cuidar da virada do mês.",
        "code2": """const compra = new Date(2026, 11, 28);
const entrega = new Date(compra);
entrega.setDate(entrega.getDate() + 7);

console.log(compra.toLocaleDateString("pt-BR")); // Saída: 28/12/2026
console.log(entrega.toLocaleDateString("pt-BR")); // Saída: 04/01/2027

const formatoLongo = { weekday: "long", day: "numeric", month: "long", year: "numeric" };
console.log(entrega.toLocaleDateString("pt-BR", formatoLongo));
// Saída: segunda-feira, 4 de janeiro de 2027

const agora = new Date();
console.log(agora.getHours() >= 0 && agora.getHours() <= 23); // Saída: true""",
        "example2_explanation": "A data de entrega nasce como cópia da data da compra, para não alterar o registro original, e o setDate soma sete dias atravessando a virada do ano sem nenhuma conta manual de calendário. As opções de formatação pedem dia da semana e mês por extenso, gerando uma frase pronta para o cliente. Por fim, new Date() sem argumentos captura o instante atual, do qual lemos a hora apenas para confirmar o intervalo válido. Esse conjunto, criar, copiar, somar e formatar, cobre a maioria das necessidades de datas em lojas, agendas e lembretes.",
        "hands_on": [
            "No console, crie const agora = new Date() e exiba ano, mês, dia, hora e minuto com os métodos get correspondentes, somando 1 ao mês.",
            "Crie a data do seu aniversário neste ano com new Date(ano, mes - 1, dia) e exiba formatada com toLocaleDateString('pt-BR').",
            "Descubra em que dia da semana cai essa data usando getDay e um array com os nomes dos dias, de domingo a sábado.",
            "Some 30 dias à data de hoje usando uma cópia e setDate, exibindo a data resultante formatada.",
            "Calcule quantos dias faltam para o fim do ano subtraindo a data atual de 31 de dezembro e convertendo os milissegundos.",
            "Formate uma data com opções longas, pedindo weekday, day, month e year por extenso em pt-BR, e compare com o formato curto.",
        ],
        "exercise": "Crie a data de 10 de março de 2026 usando new Date com ano, mês e dia separados. Exiba a data formatada em pt-BR, o dia da semana por extenso usando um array de nomes e o getDay, e a data de 15 dias depois, também formatada. Por fim, calcule e exiba quantos dias há entre 10 de março e 10 de abril de 2026.",
        "solution_code": """const inicio = new Date(2026, 2, 10);
console.log(inicio.toLocaleDateString("pt-BR")); // Saída: 10/03/2026

const diasDaSemana = ["domingo", "segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado"];
console.log(diasDaSemana[inicio.getDay()]); // Saída: terça-feira

const depois = new Date(inicio);
depois.setDate(depois.getDate() + 15);
console.log(depois.toLocaleDateString("pt-BR")); // Saída: 25/03/2026

const abril = new Date(2026, 3, 10);
const diferenca = (abril - inicio) / (1000 * 60 * 60 * 24);
console.log(diferenca); // Saída: 31""",
        "solution_explanation": "Março é o mês 2 na contagem que começa em zero, detalhe central do exercício, e abril é o mês 3. O dia da semana vem de getDay usado como índice no array de nomes, que começa em domingo. A soma de 15 dias é feita numa cópia com setDate, preservando a data inicial para a conta seguinte. A diferença entre 10 de março e 10 de abril é 31 dias, pois março tem 31 dias. Se a sua data saiu em fevereiro, você esqueceu de subtrair 1 do mês ao criar a data.",
        "challenge": "Escreva uma função diasRestantes(dataAlvo) que recebe uma data e devolve quantos dias faltam a partir de hoje, arredondando para cima com Math.ceil para não contar frações de dia como dia inteiro passado. Teste com uma data daqui a dez dias criada a partir de hoje e com uma data passada, observando o sinal do resultado.",
        "common_error": "O erro número um é esquecer que os meses começam em zero e criar new Date(2026, 12, 25) esperando dezembro, quando na verdade o mês 12 transborda para janeiro de 2027, sem nenhum erro visível. O diagnóstico é exibir a data formatada logo após criá-la e conferir o mês. O segundo deslize é confundir getDay, dia da semana de 0 a 6, com getDate, dia do mês de 1 a 31. E há o deslocamento por fuso horário ao criar datas a partir de texto ISO sem hora, que pode mostrar o dia anterior no Brasil; para datas de calendário, crie com ano, mês e dia separados, usando o horário local.",
        "quiz": [
            {
                "question": "Qual número representa dezembro ao criar uma data com new Date(ano, mes, dia)?",
                "answer": "O número 11, pois os meses vão de 0, janeiro, a 11, dezembro.",
                "explanation": "Usar 12 não gera erro: a data transborda para janeiro do ano seguinte, o que torna o deslize silencioso.",
            },
            {
                "question": "Qual a diferença entre getDate e getDay?",
                "answer": "getDate devolve o dia do mês, de 1 a 31; getDay devolve o dia da semana, de 0 a 6.",
                "explanation": "Os nomes parecidos escondem valores bem diferentes, e trocar um pelo outro é um erro comum.",
            },
            {
                "question": "O que resulta da subtração de duas datas?",
                "answer": "A diferença em milissegundos, conversível para dias dividindo por 1000, 60, 60 e 24.",
                "explanation": "Por baixo, cada data é um número de milissegundos desde 1970, então a aritmética funciona diretamente.",
            },
        ],
        "summary": "Você aprendeu a criar datas, lembrando que os meses começam em zero, a ler suas partes com os métodos get e a distinguir dia do mês de dia da semana. Viu como subtrair datas para obter prazos, somar dias com setDate deixando o calendário se ajustar e formatar em pt-BR com toLocaleDateString. O cuidado com fuso horário ao criar datas a partir de texto completa o kit.",
        "next_bridge": "Datas e objetos prontos, falta trocar dados com o mundo externo: salvar no navegador, enviar para uma API e ler respostas. Na próxima aula, o JSON vai converter objetos em texto e texto em objetos, o formato universal dessa troca.",
    },
    {
        "number": 43,
        "title": "JSON: stringify e parse",
        "objective": "Ao final desta aula, você saberá converter objetos e arrays em texto JSON com JSON.stringify e fazer o caminho inverso com JSON.parse. Você também reconhecerá o que o JSON não consegue representar e os cuidados ao ler textos externos.",
        "explanation": [
            "JSON é um formato de texto para representar dados estruturados, com uma sintaxe quase idêntica à dos objetos e arrays do JavaScript: chaves e textos sempre entre aspas duplas, números, booleanos, null, objetos e arrays aninhados. Ele é a língua franca da troca de dados na web: APIs respondem em JSON, arquivos de configuração usam JSON e o armazenamento do navegador guarda textos que costumam ser JSON. Como é apenas texto, ele pode viajar pela rede, ser salvo em arquivo e ser lido por qualquer linguagem, não só JavaScript. Entender JSON é entender como os dados entram e saem do seu programa.",
            "A conversão de objeto para texto é feita por JSON.stringify, que devolve a string JSON correspondente. O caminho inverso é JSON.parse, que lê um texto JSON e reconstrói o objeto ou array. O par aparece em todo lugar: antes de salvar dados no localStorage, você stringifica; ao ler de volta, parseia. Ao receber a resposta de uma API, o texto chega e o parse o transforma em objeto utilizável. Um detalhe de formatação: stringify aceita um terceiro argumento de espaçamento, como JSON.stringify(objeto, null, 2), que gera um texto indentado e legível, ótimo para depuração e arquivos de configuração editados por pessoas.",
            "Nem tudo do JavaScript sobrevive à viagem pelo JSON. Funções e valores undefined são simplesmente omitidos dos objetos e viram null dentro de arrays. Datas viram textos no formato ISO e, ao voltar pelo parse, continuam textos, não objetos Date, exigindo conversão manual se você precisar dos métodos de data. Referências circulares, quando um objeto aponta para si mesmo, fazem o stringify lançar erro. E as chaves do JSON são sempre textos entre aspas duplas: aspas simples, comentários e vírgulas sobrando no fim, tolerados no código JavaScript, são inválidos em JSON e fazem o parse falhar. Conhecer esses limites evita surpresas ao salvar e recuperar dados.",
            "O parse merece um cuidado especial porque ele lança erro quando o texto não é JSON válido. Se o texto veio de fora, de uma API, de um arquivo ou do armazenamento, ele pode estar corrompido ou num formato inesperado, e um parse sem proteção interrompe o programa. O padrão seguro é envolver o parse num try e catch, tratando a falha com um valor padrão ou uma mensagem, assunto da próxima aula. Também vale conferir o formato do objeto resultante antes de usar suas propriedades, pois JSON válido não garante que os campos esperados estejam presentes. Com stringify e parse dominados, você está pronto para persistir dados e conversar com APIs.",
        ],
        "code": """const produto = { nome: "teclado", preco: 149.9, emEstoque: true, tags: ["periférico", "usb"] };

const texto = JSON.stringify(produto);
console.log(texto);
// Saída: {"nome":"teclado","preco":149.9,"emEstoque":true,"tags":["periférico","usb"]}
console.log(typeof texto); // Saída: string

const recuperado = JSON.parse(texto);
console.log(recuperado.nome); // Saída: teclado
console.log(recuperado.tags[1]); // Saída: usb

console.log(JSON.stringify(produto, null, 2));
// Saída: o mesmo JSON, indentado com dois espaços por nível""",
        "code_explanation": [
            "`JSON.stringify(produto)` — converte o objeto num texto JSON, com chaves e textos entre aspas duplas.",
            "`typeof texto` — confirma que o resultado é uma string, pronta para salvar ou enviar pela rede.",
            "`JSON.parse(texto)` — reconstrói o objeto a partir do texto, com propriedades e arrays acessíveis normalmente.",
            "`recuperado.tags[1]` — o array aninhado sobreviveu à viagem de ida e volta, mantendo os itens na ordem.",
            "`JSON.stringify(produto, null, 2)` — o terceiro argumento indenta o texto com dois espaços, facilitando a leitura humana.",
        ],
        "example2_title": "Aplicando no salvamento das preferências do usuário",
        "example2_context": "Um aplicativo guarda as preferências de cada pessoa como texto, simulando o que aconteceria no armazenamento do navegador. Ao reabrir, ele lê o texto salvo, converte de volta para objeto e aplica o tema e o tamanho de fonte escolhidos.",
        "code2": """const preferencias = { tema: "escuro", fonte: 18, notificacoes: false };

// Salvando: objeto vira texto
const salvo = JSON.stringify(preferencias);
console.log(salvo); // Saída: {"tema":"escuro","fonte":18,"notificacoes":false}

// Reabrindo o aplicativo: texto vira objeto
const carregadas = JSON.parse(salvo);
console.log(`Tema: ${carregadas.tema}, fonte: ${carregadas.fonte}px`);
// Saída: Tema: escuro, fonte: 18px

const comData = JSON.parse(JSON.stringify({ criadoEm: new Date(2026, 11, 16) }));
console.log(typeof comData.criadoEm); // Saída: string""",
        "example2_explanation": "O ciclo salvar e carregar mostra o par stringify e parse trabalhando como tradutor entre o mundo dos objetos e o mundo dos textos, que é onde o armazenamento e a rede vivem. O último trecho revela uma pegadinha importante: a data foi convertida para texto ISO no stringify e, ao voltar pelo parse, continuou sendo texto, sem os métodos de Date. Quem precisa da data de verdade deve reconvertê-la com new Date(texto). Saber o que muda na viagem evita erros silenciosos ao recuperar dados salvos.",
        "hands_on": [
            "No console, crie um objeto de aluno com nome, notas em array e aprovado booleano, e converta com JSON.stringify, exibindo o texto.",
            "Converta o texto de volta com JSON.parse e acesse a segunda nota do objeto recuperado.",
            "Gere a versão indentada com JSON.stringify(objeto, null, 2) e compare a legibilidade com a versão compacta.",
            "Inclua uma função e uma propriedade undefined num objeto, stringifique e observe o que desaparece do texto gerado.",
            "Tente fazer parse de um texto com aspas simples, como \"{'nome': 'Ana'}\", e observe o erro lançado no console.",
            "Converta um array de objetos para JSON e de volta, conferindo com Array.isArray que o resultado continua sendo um array.",
        ],
        "exercise": "Crie um objeto pedido com numero, cliente e um array itens com dois produtos. Converta o pedido para texto JSON indentado com dois espaços e exiba o texto. Depois, faça o parse desse texto, altere o número do pedido recuperado para 999 e exiba o objeto resultante. Por fim, exiba o tipo do texto JSON e o tipo do objeto recuperado usando typeof.",
        "solution_code": """const pedido = {
  numero: 4521,
  cliente: "Luana",
  itens: ["teclado", "mouse"],
};

const textoPedido = JSON.stringify(pedido, null, 2);
console.log(textoPedido);
// Saída:
// {
//   "numero": 4521,
//   "cliente": "Luana",
//   "itens": [
//     "teclado",
//     "mouse"
//   ]
// }

const pedidoRecuperado = JSON.parse(textoPedido);
pedidoRecuperado.numero = 999;
console.log(pedidoRecuperado.numero); // Saída: 999
console.log(typeof textoPedido); // Saída: string
console.log(typeof pedidoRecuperado); // Saída: object""",
        "solution_explanation": "O stringify com espaçamento gera o JSON indentado, legível linha a linha, e o parse reconstrói um objeto independente, cujo número pode ser alterado sem tocar no pedido original. Os tipos confirmam os dois mundos: string para o texto que viaja e object para o dado utilizável no programa. O critério de acerto é o JSON bem formado com aspas duplas, o número alterado apenas no objeto recuperado e os tipos exibidos corretamente. Se o parse lançou erro, confira se você passou o texto gerado, e não o objeto, para o JSON.parse.",
        "challenge": "Simule a resposta de uma API com o texto '{\"cidade\":\"Fortaleza\",\"temperatura\":29,\"unidade\":\"C\"}'. Faça o parse, exiba uma frase com cidade e temperatura e converta o objeto de volta para JSON compacto. Depois, tente o parse de um texto quebrado, como '{\"cidade\": }', dentro de um try e catch simples, exibindo uma mensagem de falha em vez de travar.",
        "common_error": "O erro mais comum é passar um objeto para o JSON.parse ou um texto para o JSON.stringify esperando o efeito contrário: parse espera texto e stringify espera dado estruturado. Trocar os dois gera erros ou resultados inúteis, como o texto '[object Object]'. O diagnóstico é conferir typeof do argumento antes da chamada. O segundo deslize é escrever JSON à mão com aspas simples, comentários ou vírgula sobrando, o que o parse rejeita com erro de sintaxe. E há a surpresa das datas e funções que não sobrevivem à conversão: depois do ciclo completo, datas são textos e métodos desaparecem, então objetos com comportamento precisam ser remontados ao serem recuperados.",
        "quiz": [
            {
                "question": "Qual método converte um objeto em texto JSON?",
                "answer": "JSON.stringify.",
                "explanation": "Ele gera a string com chaves e textos entre aspas duplas, pronta para salvar ou enviar.",
            },
            {
                "question": "O que acontece com uma data ao passar por stringify e parse?",
                "answer": "Ela vira texto no formato ISO e continua texto ao voltar.",
                "explanation": "Para recuperar os métodos de Date, é preciso reconverter com new Date(texto) manualmente.",
            },
            {
                "question": "Por que o JSON.parse pode lançar erro?",
                "answer": "Porque o texto recebido pode não ser JSON válido.",
                "explanation": "Aspas simples, vírgulas sobrando ou texto corrompido fazem o parse falhar e pedem proteção com try e catch.",
            },
        ],
        "summary": "Você aprendeu a converter dados em texto JSON com stringify e a reconstruí-los com parse, incluindo a versão indentada para leitura. Viu o que não sobrevive à viagem, como funções, undefined e datas que viram texto, e por que o parse de textos externos pede proteção. Esse par é a base para salvar dados no navegador e conversar com APIs.",
        "next_bridge": "O parse que falha é só um exemplo de erro que não deveria travar o programa inteiro. Na próxima aula, try, catch e finally vão ensinar a capturar falhas, tratar cada caso e garantir que o código continue de forma controlada.",
    },
    {
        "number": 44,
        "title": "Tratamento de erros com try e catch",
        "objective": "Ao final desta aula, você saberá proteger trechos arriscados com try e catch, lançar erros próprios com throw e usar finally para tarefas que devem acontecer sempre. Você também distinguirá erros esperados de falhas que devem ser corrigidas no código.",
        "explanation": [
            "Erros acontecem: um texto que não é JSON válido, uma divisão por zero disfarçada, um dado que chegou em formato inesperado. Sem tratamento, qualquer exceção interrompe a execução naquele ponto e o restante do programa não roda, o que numa página significa botões mortos e tela congelada. O bloco try e catch muda esse destino: o código arriscado vai dentro do try; se algo lançar um erro ali, a execução salta imediatamente para o catch, que recebe o objeto do erro e decide o que fazer, como exibir uma mensagem amigável ou usar um valor padrão. Depois do tratamento, o programa continua normalmente a partir do bloco seguinte.",
            "O objeto de erro recebido no catch traz informações úteis, principalmente a propriedade message, com a descrição do problema, e name, com o tipo do erro. Exibir a mensagem crua para a pessoa usuária raramente é boa ideia, pois ela é técnica e em inglês; o padrão é registrar o detalhe no console para depuração e mostrar uma explicação simples na interface. Também é possível relançar o erro com throw dentro do catch quando aquela camada não sabe tratar o problema, deixando uma camada superior decidir. Tratar erro não é escondê-lo: é responder a ele de forma controlada, sem perder o registro do que aconteceu.",
            "Você também pode lançar os próprios erros com throw, geralmente criando um objeto Error com uma mensagem clara: throw new Error('Idade não pode ser negativa'). Isso é muito usado em validações de funções: se o argumento não faz sentido, a função sinaliza o problema em vez de devolver um resultado silenciosamente errado. Quem chama a função decide se captura com try e catch ou deixa o erro subir. Lançar erros com mensagens descritivas transforma falhas misteriosas em diagnósticos rápidos, pois a mensagem diz exatamente qual regra foi violada e, muitas vezes, qual valor causou o problema.",
            "O bloco finally completa a estrutura: ele executa sempre, tenha havido erro ou não, tenha o catch tratado ou relançado. É o lugar de tarefas de limpeza e encerramento, como esconder um indicador de carregamento, fechar uma conexão ou reativar um botão que foi desativado durante a operação. A ordem é try, catch opcional e finally opcional, com pelo menos um dos dois presente. Um cuidado final: não use try e catch para esconder erros de programação, como variável com nome errado; esses devem ser corrigidos no código, não capturados em silêncio. Reserve o tratamento para falhas esperadas do mundo real: dados inválidos, rede instável e entradas imprevisíveis.",
        ],
        "code": """function lerConfiguracao(texto) {
  try {
    const config = JSON.parse(texto);
    return config;
  } catch (erro) {
    console.log(`Falha ao ler configuração: ${erro.message}`);
    return { tema: "claro" };
  } finally {
    console.log("Tentativa de leitura concluída.");
  }
}

console.log(lerConfiguracao('{"tema": "escuro"}'));
// Saída:
// Tentativa de leitura concluída.
// { tema: "escuro" }

console.log(lerConfiguracao("texto quebrado"));
// Saída:
// Falha ao ler configuração: ... (mensagem do erro)
// Tentativa de leitura concluída.
// { tema: "claro" }""",
        "code_explanation": [
            "`try { JSON.parse(texto) }` — o trecho arriscado fica protegido; se o parse falhar, a execução salta para o catch.",
            "`catch (erro)` — recebe o objeto do erro, cuja propriedade message descreve o problema para registro no console.",
            "`return { tema: \"claro\" }` — em vez de travar, a função devolve uma configuração padrão segura quando a leitura falha.",
            "`finally { ... }` — executa nos dois caminhos, com sucesso ou com erro, ideal para encerramentos e limpezas.",
            "Na segunda chamada, o texto inválido faz o parse lançar erro, o catch trata e o programa segue funcionando normalmente.",
        ],
        "example2_title": "Aplicando na validação de um saque",
        "example2_context": "Uma função de saque precisa recusar valores inválidos com mensagens claras, e quem chama precisa exibir o motivo sem interromper o atendimento. O throw sinaliza cada regra violada e o try e catch de quem chama transforma o erro numa resposta amigável.",
        "code2": """function sacar(saldo, valor) {
  if (typeof valor !== "number" || Number.isNaN(valor)) {
    throw new Error("Valor do saque deve ser um número.");
  }
  if (valor <= 0) {
    throw new Error("Valor do saque deve ser positivo.");
  }
  if (valor > saldo) {
    throw new Error("Saldo insuficiente para este saque.");
  }
  return saldo - valor;
}

try {
  console.log(sacar(500, 200)); // Saída: 300
  console.log(sacar(500, 900));
} catch (erro) {
  console.log(`Não foi possível sacar: ${erro.message}`);
  // Saída: Não foi possível sacar: Saldo insuficiente para este saque.
}

console.log("Atendimento continua."); // Saída: Atendimento continua.""",
        "example2_explanation": "A função valida cada regra e lança um Error com mensagem específica quando algo está errado, em vez de devolver um número sem sentido. Quem chama envolve as tentativas num try: o primeiro saque funciona e exibe o novo saldo; o segundo lança erro, a execução salta para o catch e a mensagem é exibida de forma amigável. Repare que, depois do catch, o atendimento continua, provando que o erro tratado não derruba o programa. Esse desenho separa responsabilidades: a função conhece as regras, e a interface decide como comunicar o problema.",
        "hands_on": [
            "No console, envolva JSON.parse('quebrado') num try e catch e exiba erro.message dentro do catch, confirmando que o programa continua depois.",
            "Faça o mesmo com um JSON válido e observe que o catch não é executado quando nada falha.",
            "Adicione um finally que exibe 'fim da tentativa' e rode os dois casos, com sucesso e com erro, conferindo que ele sempre aparece.",
            "Escreva uma função dividir(a, b) que lança Error se b for zero e teste a chamada dentro de try e catch.",
            "Dentro de um catch, exiba erro.name e erro.message de um erro proposital, como acessar propriedade de undefined, e identifique o tipo.",
            "Relance um erro dentro do catch com throw erro e envolva tudo num segundo try externo para capturá-lo, observando o caminho do erro.",
        ],
        "exercise": "Escreva uma função converterIdade(texto) que usa Number para converter o texto, lança um Error com a mensagem 'Idade inválida.' se o resultado for NaN ou negativo, e devolve a idade caso contrário. Chame a função dentro de try e catch para os textos '25', 'abc' e '-3', exibindo o resultado ou a mensagem de erro em cada caso, e um finally que exiba 'Verificação encerrada.' a cada chamada protegida.",
        "solution_code": """function converterIdade(texto) {
  const idade = Number(texto);
  if (Number.isNaN(idade) || idade < 0) {
    throw new Error("Idade inválida.");
  }
  return idade;
}

for (const entrada of ["25", "abc", "-3"]) {
  try {
    console.log(converterIdade(entrada));
  } catch (erro) {
    console.log(erro.message);
  } finally {
    console.log("Verificação encerrada.");
  }
}
// Saída:
// 25
// Verificação encerrada.
// Idade inválida.
// Verificação encerrada.
// Idade inválida.
// Verificação encerrada.""",
        "solution_explanation": "A função converte o texto e valida o resultado: NaN indica texto não numérico e valor negativo viola a regra da idade, ambos lançando o mesmo Error descritivo. O laço chama a função para cada entrada dentro de try e catch, exibindo o valor válido ou a mensagem, e o finally marca o encerramento de cada verificação, tenha ela dado certo ou não. O critério de acerto é a sequência de saídas exatamente como mostrada. Se 'abc' não gerou erro, confira se você testou Number.isNaN, pois comparações com NaN usando igualdade nunca são verdadeiras.",
        "challenge": "Crie uma função buscarProduto(produtos, codigo) que usa find para localizar o produto e lança um Error com a mensagem 'Produto não encontrado: código X' quando ele não existe. Chame a função para um código existente e outro inexistente dentro de try e catch, exibindo o nome encontrado ou a mensagem, e garanta que uma mensagem final de encerramento apareça nos dois casos com finally.",
        "common_error": "O erro mais comum é capturar o erro e não fazer nada com ele, com um catch vazio que engole a falha em silêncio. O programa continua, mas o problema some sem deixar rastro, e depurar depois vira adivinhação. O mínimo responsável é registrar erro.message no console e responder de forma visível, nem que seja com um valor padrão consciente. O deslize oposto é envolver o programa inteiro num try gigante, sem saber qual trecho falhou; proteja apenas as operações arriscadas e específicas. E há quem lance textos soltos com throw 'erro', perdendo o rastreamento que o objeto Error oferece; prefira sempre throw new Error com mensagem clara.",
        "quiz": [
            {
                "question": "O que acontece quando um erro é lançado dentro do try?",
                "answer": "A execução salta para o catch, que recebe o objeto do erro, e o programa continua depois do bloco.",
                "explanation": "As linhas restantes do try são puladas, e o tratamento decide a resposta sem derrubar o programa.",
            },
            {
                "question": "Para que serve o bloco finally?",
                "answer": "Para executar tarefas que devem acontecer sempre, com erro ou sem erro.",
                "explanation": "Limpezas e encerramentos, como esconder um carregamento, pertencem ao finally.",
            },
            {
                "question": "Como lançar um erro próprio com mensagem clara?",
                "answer": "Com throw new Error('mensagem descritiva').",
                "explanation": "O objeto Error carrega a mensagem e o rastreamento, facilitando o diagnóstico de quem captura.",
            },
        ],
        "summary": "Você aprendeu a proteger operações arriscadas com try e catch, a lançar erros descritivos com throw new Error e a garantir encerramentos com finally. Viu que tratar erro é responder de forma controlada, registrando o detalhe e mostrando uma mensagem amigável, sem esconder falhas de programação. Validações e leituras de dados externos são os usos centrais dessa estrutura.",
        "next_bridge": "Muitos erros nascem de valores ausentes: um campo que não veio, uma busca que não encontrou, uma variável sem valor. Na próxima aula, null e undefined vão ficar claros, junto com o encadeamento opcional e o operador de coalescência para lidar com ausências sem quebrar.",
    },
    {
        "number": 45,
        "title": "null, undefined e valores ausentes",
        "objective": "Ao final desta aula, você saberá diferenciar null de undefined, reconhecer de onde cada um surge e usar o encadeamento opcional e o operador ?? para tratar ausências com segurança. Você também saberá quando usar valores padrão em parâmetros e desestruturação.",
        "explanation": [
            "O JavaScript tem dois valores para representar ausência, e eles contam histórias diferentes. O undefined é a ausência automática: uma variável declarada sem valor, uma propriedade que não existe, um parâmetro não passado e uma função sem return devolvem undefined. O null é a ausência intencional: alguém escreveu null de propósito para dizer 'aqui não há valor', como um campo de formulário ainda não preenchido ou o resultado de uma busca que a própria API decidiu representar assim. Essa distinção ajuda a depurar: undefined geralmente indica algo que faltou ou foi esquecido, enquanto null indica uma decisão explícita de quem produziu o dado.",
            "Comparar esses valores pede cuidado. Com igualdade estrita, null === undefined é falso, pois são valores diferentes; com igualdade solta, null == undefined é verdadeiro, um dos poucos usos aceitos do ==, justamente para testar 'é nulo ou indefinido?' numa tacada só. O typeof também reserva uma pegadinha histórica: typeof null devolve 'object', um erro antigo da linguagem que nunca foi corrigido por compatibilidade, enquanto typeof undefined devolve 'undefined'. Para testar ausência, os padrões claros são valor === null, valor === undefined ou a combinação valor == null quando os dois casos devem ser tratados da mesma forma.",
            "Duas ferramentas modernas tornam o tratamento de ausências muito mais seguro. O encadeamento opcional, escrito com ?. , acessa propriedades apenas se o valor existir: usuario?.endereco?.cidade devolve undefined em vez de lançar erro quando endereco não existe, encadeando quantos níveis forem necessários. O operador de coalescência nula, ??, fornece um valor reserva apenas quando o lado esquerdo é null ou undefined: nome ?? 'Visitante' usa o reserva só na ausência real, preservando valores como texto vazio e zero, que o operador || descartaria por serem falsos. Juntos, eles substituem cadeias longas de verificações com if e tornam o código de leitura de dados muito mais direto.",
            "Valores padrão completam o kit. Em parâmetros de função, function saudar(nome = 'Visitante') usa o padrão quando o argumento é omitido ou undefined, mas não quando é null, detalhe que já causou confusão: passar null explicitamente mantém null. Na desestruturação, o padrão segue a mesma regra. Ao modelar dados, decida uma convenção e mantenha consistência: muitos projetos usam null para campos vazios vindos do banco de dados e tratam undefined como sinal de erro de programação. O importante é que a ausência seja uma possibilidade prevista no desenho do código, com cada leitura protegida, e não uma surpresa que derruba a página quando um cadastro vem incompleto.",
        ],
        "code": """let apelido;
console.log(apelido); // Saída: undefined

const perfil = { nome: "Ana", foto: null };
console.log(perfil.foto); // Saída: null
console.log(perfil.cidade); // Saída: undefined

console.log(null === undefined); // Saída: false
console.log(null == undefined); // Saída: true
console.log(typeof null); // Saída: object (pegadinha histórica)

const usuario = { nome: "Bruno" };
console.log(usuario?.endereco?.cidade); // Saída: undefined
console.log(usuario?.endereco?.cidade ?? "Cidade não informada");
// Saída: Cidade não informada

const quantidade = 0;
console.log(quantidade ?? 10); // Saída: 0
console.log(quantidade || 10); // Saída: 10""",
        "code_explanation": [
            "`let apelido;` — variável declarada sem valor nasce undefined, a ausência automática do JavaScript.",
            "`foto: null` — o null foi escrito de propósito, indicando ausência intencional da foto no perfil.",
            "`perfil.cidade` — ler uma propriedade inexistente devolve undefined, sem lançar erro.",
            "`usuario?.endereco?.cidade` — o encadeamento opcional para no primeiro nível ausente e devolve undefined com segurança.",
            "`quantidade ?? 10` versus `quantidade || 10` — o ?? preserva o zero, que é um valor válido, enquanto o || o descarta por ser falso.",
        ],
        "example2_title": "Aplicando num perfil incompleto de rede social",
        "example2_context": "Uma rede social exibe o cartão de perfil mesmo quando a pessoa não preencheu foto, cidade ou biografia. A tela precisa mostrar reservas amigáveis para cada campo ausente, sem quebrar quando o objeto de endereço nem sequer existe.",
        "code2": """const perfil = {
  nome: "Clara",
  foto: null,
  bio: "",
};

const nomeExibido = perfil.nome ?? "Visitante";
const fotoExibida = perfil.foto ?? "foto-padrao.png";
const cidadeExibida = perfil.endereco?.cidade ?? "Cidade não informada";
const bioExibida = perfil.bio || "Sem biografia ainda.";

console.log(nomeExibido); // Saída: Clara
console.log(fotoExibida); // Saída: foto-padrao.png
console.log(cidadeExibida); // Saída: Cidade não informada
console.log(bioExibida); // Saída: Sem biografia ainda.""",
        "example2_explanation": "Cada campo ausente recebe sua reserva pelo operador ??: a foto null vira a imagem padrão e a cidade, acessada com encadeamento opcional sobre um endereço inexistente, vira o texto de reserva. A biografia é um caso diferente: ela existe, mas está vazia, e como texto vazio não é null nem undefined, o ?? a manteria; por isso aqui o || é a escolha certa, pois queremos a reserva também para texto vazio. Escolher entre ?? e || conforme o significado da ausência é a decisão fina desta aula: ?? para ausência real, || para qualquer valor falso, incluindo vazio e zero.",
        "hands_on": [
            "No console, declare uma variável sem valor e exiba ela e o seu typeof, confirmando o undefined.",
            "Crie um objeto com um campo null e leia um campo inexistente, comparando os dois retornos e os seus tipos com typeof.",
            "Teste null === undefined, null == undefined e null == null, anotando qual comparação serve para testar ausência dos dois tipos.",
            "Acesse uma propriedade aninhada inexistente primeiro sem proteção, observe o erro, e depois com ?. para ver o undefined seguro.",
            "Compare os resultados de 0 ?? 10, 0 || 10, '' ?? 'reserva' e '' || 'reserva', explicando cada diferença.",
            "Escreva uma função com parâmetro padrão e chame sem argumento, com undefined e com null, observando em quais casos o padrão entra.",
        ],
        "exercise": "Dado o objeto const produto = { nome: 'cadeira', preco: 349.9, desconto: null }, exiba o desconto usando ?? com reserva 0, a categoria acessada com encadeamento opcional a partir de produto.detalhes?.categoria com reserva 'sem categoria', e o preço final calculado subtraindo o desconto tratado. Depois, declare uma variável observacao sem valor e exiba observacao ?? 'sem observações'.",
        "solution_code": """const produto = { nome: "cadeira", preco: 349.9, desconto: null };

const desconto = produto.desconto ?? 0;
console.log(desconto); // Saída: 0
console.log(produto.detalhes?.categoria ?? "sem categoria"); // Saída: sem categoria
console.log(produto.preco - desconto); // Saída: 349.9

let observacao;
console.log(observacao ?? "sem observações"); // Saída: sem observações""",
        "solution_explanation": "O desconto null é convertido para zero pelo ??, permitindo a conta do preço final sem gerar NaN. A categoria é lida com encadeamento opcional sobre detalhes, que não existe, devolvendo undefined e acionando a reserva 'sem categoria'. A variável declarada sem valor é undefined e também recebe a reserva pelo ??. O critério de acerto são as quatro saídas exibidas. Se o preço final saiu NaN, o desconto null entrou na conta sem tratamento; se houve erro ao ler a categoria, faltou o ?. antes do ponto.",
        "challenge": "Escreva uma função enderecoResumido(usuario) que devolve 'Cidade - UF' usando encadeamento opcional e ?? para reservas quando endereço, cidade ou uf faltarem. Teste com um usuário completo, um sem endereço e um com endereço parcial, apenas com cidade. Depois, compare o comportamento usando || no lugar de ?? para um campo que pode ser texto vazio de propósito.",
        "common_error": "O erro mais comum é acessar propriedade de algo ausente sem proteção, como usuario.endereco.cidade quando endereco é undefined, lançando o erro de leitura de propriedades de undefined que interrompe o programa. O diagnóstico é ler a mensagem e identificar qual nível da cadeia está ausente; a correção é usar ?. nos níveis incertos e ?? para a reserva final. O segundo deslize é usar || para reservas e descartar valores válidos como zero e texto vazio que deveriam ser mantidos, por exemplo mostrar quantidade 10 quando o estoque real é 0. E há a confusão do typeof null ser 'object', que já fez muita gente testar tipos de forma errada; para ausência, compare diretamente com null.",
        "quiz": [
            {
                "question": "Qual a diferença de significado entre null e undefined?",
                "answer": "Undefined é ausência automática; null é ausência intencional, escrita de propósito.",
                "explanation": "Variável sem valor e propriedade inexistente geram undefined; null aparece quando alguém decidiu representar o vazio.",
            },
            {
                "question": "O que usuario?.endereco?.cidade devolve se endereco não existe?",
                "answer": "Undefined, sem lançar erro.",
                "explanation": "O encadeamento opcional interrompe o acesso no primeiro nível ausente e devolve undefined com segurança.",
            },
            {
                "question": "Quando o operador ?? usa o valor reserva?",
                "answer": "Apenas quando o lado esquerdo é null ou undefined.",
                "explanation": "Valores como 0 e texto vazio são preservados pelo ??, diferente do ||, que os descarta por serem falsos.",
            },
        ],
        "summary": "Você aprendeu a diferenciar null, ausência intencional, de undefined, ausência automática, e a testar os dois com segurança. O encadeamento opcional ?. protege leituras em estruturas incompletas e o operador ?? fornece reservas sem descartar zero ou texto vazio. Valores padrão em parâmetros e desestruturação completam o tratamento de dados que podem faltar.",
        "next_bridge": "Ausências se relacionam com uma pergunta maior: quais valores o JavaScript considera verdadeiros ou falsos numa condição? Na próxima aula, truthy, falsy e a conversão explícita de tipos vão deixar esse comportamento previsível e sob seu controle.",
    },
    {
        "number": 46,
        "title": "Truthy, falsy e conversão de tipos",
        "objective": "Ao final desta aula, você saberá quais valores são falsy em JavaScript e preverá o comportamento de condições com textos, números, arrays e objetos. Você também converterá tipos explicitamente com Number, String e Boolean, em vez de depender de conversões escondidas.",
        "explanation": [
            "Toda vez que um valor aparece numa condição, como num if, num ternário ou depois de um operador lógico, o JavaScript o interpreta como verdadeiro ou falso, mesmo que ele não seja um booleano. Os valores considerados falsos, chamados de falsy, são apenas oito: false, 0, -0, 0n, texto vazio, null, undefined e NaN. Todo o resto é truthy, incluindo alguns que surpreendem: o texto 'false', o texto '0', um array vazio, um objeto vazio e até uma função. Memorizar a lista curta dos falsy é o caminho: se o valor não está nela, a condição o trata como verdadeiro. Esse conhecimento explica comportamentos que parecem mágica, como if ([]) ser verdadeiro.",
            "A conversão explícita coloca você no comando. Number(texto) transforma textos numéricos em números, Number('42') é 42 e Number(' 3.5 ') é 3.5, mas Number('42 reais') é NaN, pois o texto inteiro precisa ser numérico. String(valor) transforma qualquer valor em texto, e Boolean(valor) revela se ele é truthy ou falsy. Também existem parseInt e parseFloat, que leem o começo do texto e param no primeiro caractere inválido: parseInt('42 reais') devolve 42, e parseInt('10.9') devolve 10, cortando a parte decimal. Escolher entre Number e parseInt depende de quão rigorosa a leitura deve ser: validação de formulário pede rigor, leitura de medidas com unidade pede tolerância.",
            "Os dados que chegam de formulários são sempre textos, mesmo quando a pessoa digita números, e essa é a origem de muitos erros. Somar dois valores de campos sem converter concatena textos: '10' + '5' é '105', não 15. A conversão com Number logo na leitura do campo resolve e ainda permite validar com Number.isNaN se a digitação era realmente numérica. O mesmo cuidado vale para valores vindos de APIs e do armazenamento, que podem chegar como texto quando você espera número. Converter na fronteira, assim que o dado entra no programa, mantém o restante do código trabalhando com tipos previsíveis.",
            "Nas condições do dia a dia, o conhecimento de truthy e falsy deixa o código mais curto e expressivo, desde que usado com consciência. Testar if (nome) verifica ao mesmo tempo se o nome existe e não está vazio, e if (lista.length) verifica se há itens, pois zero é falsy. Mas a brevidade tem armadilhas: if (quantidade) trata quantidade zero como ausência, o que pode esconder um estoque zerado legítimo, e if (preco) falha para um produto gratuito. Quando zero ou texto vazio são valores válidos, compare explicitamente com null e undefined ou use o operador ??, como você viu na aula anterior. A regra é usar a verdade implícita quando ela coincide com o significado do problema, e ser explícito quando não coincide.",
        ],
        "code": """console.log(Boolean(0)); // Saída: false
console.log(Boolean("")); // Saída: false
console.log(Boolean("false")); // Saída: true
console.log(Boolean([])); // Saída: true
console.log(Boolean(null)); // Saída: false
console.log(Boolean(NaN)); // Saída: false

console.log(Number("42")); // Saída: 42
console.log(Number("42 reais")); // Saída: NaN
console.log(parseInt("42 reais")); // Saída: 42
console.log(parseFloat("3.5 kg")); // Saída: 3.5
console.log(String(2026)); // Saída: "2026"

const campoA = "10";
const campoB = "5";
console.log(campoA + campoB); // Saída: "105" (concatenação)
console.log(Number(campoA) + Number(campoB)); // Saída: 15""",
        "code_explanation": [
            "`Boolean(0)` e `Boolean(\"\")` — zero e texto vazio estão na lista curta dos valores falsy.",
            "`Boolean(\"false\")` e `Boolean([])` — texto com conteúdo e array vazio são truthy, por mais estranho que pareça.",
            "`Number(\"42 reais\")` versus `parseInt(\"42 reais\")` — Number exige o texto inteiro numérico e devolve NaN; parseInt lê o começo e devolve 42.",
            "`String(2026)` — converte o número em texto explicitamente, sem depender de concatenação escondida.",
            "`campoA + campoB` — sem conversão, o + entre textos concatena e gera '105'; convertendo com Number, a soma é 15.",
        ],
        "example2_title": "Aplicando na leitura de um formulário de inscrição",
        "example2_context": "Um formulário de inscrição coleta nome, idade e quantidade de acompanhantes, tudo como texto. O sistema precisa validar os campos, converter os números e decidir se a inscrição pode prosseguir, tratando campo vazio e zero de forma consciente.",
        "code2": """const formulario = { nome: "  Ana  ", idade: "28", acompanhantes: "0" };

const nome = formulario.nome.trim();
const idade = Number(formulario.idade);
const acompanhantes = Number(formulario.acompanhantes);

if (nome && !Number.isNaN(idade) && idade >= 18) {
  console.log(`Inscrição de ${nome} aceita.`);
  // Saída: Inscrição de Ana aceita.
  console.log(`Acompanhantes: ${acompanhantes}`);
  // Saída: Acompanhantes: 0
} else {
  console.log("Verifique os dados da inscrição.");
}

console.log(Boolean(formulario.acompanhantes)); // Saída: true (texto "0" é truthy)
console.log(Boolean(acompanhantes)); // Saída: false (número 0 é falsy)""",
        "example2_explanation": "A conversão acontece logo na leitura: o nome é limpo com trim e os campos numéricos viram números com Number, antes de qualquer decisão. A condição usa a verdade implícita do nome, que só é truthy se houver texto depois da limpeza, e valida a idade com Number.isNaN e a maioridade. O detalhe final é a armadilha clássica: o texto '0' vindo do formulário é truthy, pois é um texto com conteúdo, mas o número 0 convertido é falsy. Quem testa o campo cru sem converter toma decisões erradas sobre quantidades zeradas; converter na fronteira evita toda essa classe de erro.",
        "hands_on": [
            "No console, teste Boolean sobre 0, 1, '', '0', 'false', [], {}, null, undefined e NaN, anotando quais são falsy.",
            "Converta os textos '15', '15.5', '15 reais' e 'reais 15' com Number, parseInt e parseFloat, comparando os resultados.",
            "Some dois textos numéricos sem converter e depois convertendo com Number, observando a diferença entre concatenar e somar.",
            "Escreva uma condição if (lista.length) para uma lista vazia e outra com itens, confirmando quando cada ramo executa.",
            "Teste if (quantidade) com quantidade valendo 0 e depois com a comparação explícita quantidade !== null, refletindo sobre qual expressa melhor um estoque zerado.",
            "Converta um número para texto com String e um booleano para texto, conferindo os tipos com typeof antes e depois.",
        ],
        "exercise": "Dados os valores const entradaPreco = '89.90', const entradaQuantidade = '3' e const entradaCupom = '', converta preço e quantidade para números, calcule o total da compra e exiba o valor formatado com duas casas decimais. Depois, exiba se há cupom aplicado usando uma condição sobre o texto do cupom, mostrando 'Com cupom' ou 'Sem cupom'. Por fim, exiba Boolean de cada um dos três valores originais e dos convertidos, quando houver conversão.",
        "solution_code": """const entradaPreco = "89.90";
const entradaQuantidade = "3";
const entradaCupom = "";

const preco = Number(entradaPreco);
const quantidade = Number(entradaQuantidade);
const total = preco * quantidade;
console.log(`Total: R$ ${total.toFixed(2)}`); // Saída: Total: R$ 269.70

console.log(entradaCupom ? "Com cupom" : "Sem cupom"); // Saída: Sem cupom

console.log(Boolean(entradaPreco)); // Saída: true
console.log(Boolean(preco)); // Saída: true
console.log(Boolean(entradaQuantidade)); // Saída: true
console.log(Boolean(quantidade)); // Saída: true
console.log(Boolean(entradaCupom)); // Saída: false""",
        "solution_explanation": "Preço e quantidade são convertidos com Number antes da multiplicação, evitando qualquer concatenação e gerando o total 269.70 formatado. O cupom vazio é falsy, então o ternário escolhe 'Sem cupom' sem precisar comparar com texto vazio explicitamente. Os Boolean mostram que textos com conteúdo e números diferentes de zero são truthy, enquanto o texto vazio é falsy. O critério de acerto são o total e as respostas de verdade exibidas. Se o total saiu como texto estranho, faltou converter algum dos valores antes da conta.",
        "challenge": "Escreva uma função lerNumero(texto, padrao) que converte o texto com Number e devolve o valor convertido, ou o padrão quando o texto estiver vazio ou a conversão resultar em NaN. Teste com '42', '', 'abc' e '0', observando que o zero digitado é um valor válido e não deve cair no padrão.",
        "common_error": "O erro mais comum é somar valores de formulário sem converter e obter concatenação, como '10' + '5' virando '105', que depois aparece como total absurdo na tela. O diagnóstico é conferir typeof dos valores antes da conta; a correção é converter com Number na leitura. O segundo deslize é confiar na verdade implícita quando zero ou texto vazio são valores legítimos, escondendo estoque zerado ou preço gratuito atrás de uma condição if (valor). E há a surpresa do array vazio ser truthy: if (lista) nunca detecta lista vazia, pois o array existe; o teste certo é if (lista.length), que usa o zero falsy do comprimento.",
        "quiz": [
            {
                "question": "Quais são os valores falsy do JavaScript?",
                "answer": "False, 0, -0, 0n, texto vazio, null, undefined e NaN.",
                "explanation": "Todo o resto é truthy, incluindo o texto 'false', o texto '0' e um array vazio.",
            },
            {
                "question": "Qual a diferença entre Number('42 reais') e parseInt('42 reais')?",
                "answer": "Number devolve NaN, pois exige o texto inteiro numérico; parseInt devolve 42, lendo o começo.",
                "explanation": "Number é rigoroso para validação; parseInt e parseFloat são tolerantes com unidades e sufixos.",
            },
            {
                "question": "Por que if (lista) não detecta uma lista vazia?",
                "answer": "Porque um array, mesmo vazio, é truthy; o teste correto é if (lista.length).",
                "explanation": "O comprimento zero é falsy, então a condição sobre length reflete se há itens na lista.",
            },
        ],
        "summary": "Você aprendeu a lista curta dos valores falsy e a prever condições com textos, números, arrays e objetos. Viu a conversão explícita com Number, String, Boolean, parseInt e parseFloat, e por que converter dados de formulário na leitura evita concatenações acidentais. A verdade implícita é útil quando coincide com o significado do problema e pede comparações explícitas quando zero ou vazio são valores válidos.",
        "next_bridge": "Conversões explícitas são o antídoto para as conversões escondidas que o JavaScript faz sozinho em comparações e contas. Na próxima aula, a coerção de tipos e as armadilhas da igualdade vão mostrar por que == pode surpreender e por que === é o padrão seguro.",
    },
    {
        "number": 47,
        "title": "Coerção e armadilhas de igualdade",
        "objective": "Ao final desta aula, você saberá como a coerção de tipos afeta somas, subtrações e comparações, e por que a igualdade estrita === deve ser o padrão. Você também reconhecerá os casos especiais de NaN e das comparações entre textos e números.",
        "explanation": [
            "Coerção é a conversão automática de tipos que o JavaScript faz quando uma operação mistura valores de tipos diferentes. O operador + é o mais traiçoeiro, pois ele tanto soma quanto concatena: se qualquer lado for texto, o outro lado vira texto e o resultado é concatenação, como em '5' + 3, que dá '53'. Já os operadores -, *, / e % não têm versão para textos, então eles convertem os lados para número: '5' - 3 é 2 e '10' * '2' é 20. Essa assimetria explica resultados que parecem incoerentes até você conhecer a regra: com +, texto manda; com os outros operadores aritméticos, número manda. Converter explicitamente antes de operar elimina a adivinhação.",
            "Nas comparações, existem duas igualdades. A igualdade solta, ==, converte os tipos antes de comparar, seguindo regras complexas que produzem resultados famosos e contraintuitivos: 0 == '' é verdadeiro, 0 == '0' é verdadeiro, mas '' == '0' é falso; null == undefined é verdadeiro, mas null == 0 é falso. A igualdade estrita, ===, não converte nada: valores de tipos diferentes são simplesmente diferentes, então 0 === '0' é falso e 0 === '' é falso. Por ser previsível, o === é o padrão recomendado em praticamente todo código moderno, e o == fica reservado, no máximo, para o teste combinado de null ou undefined que você viu antes.",
            "O NaN, resultado de contas inválidas como Number('abc') ou 0 / 0, tem um comportamento único: ele não é igual a nada, nem a si mesmo, então NaN === NaN é falso. Testar se um valor é NaN com igualdade nunca funciona; o caminho certo é Number.isNaN(valor), que responde verdadeiro apenas para o NaN de verdade, sem converter outros tipos como faz o antigo isNaN global. Para comparar valores incluindo NaN e distinguir 0 de -0, existe Object.is, usado em casos muito específicos. No dia a dia, a combinação de === para comparações comuns e Number.isNaN para validar conversões cobre todas as necessidades com previsibilidade.",
            "Comparações de ordem entre textos e números também coagem: '10' > 2 é verdadeiro, pois o texto vira número, mas '10' > '2' é falso, pois entre dois textos a comparação é alfabética, caractere a caractere, e '1' vem antes de '2'. Ordenar textos numéricos sem converter gera sequências erradas, como você viu no sort. A defesa geral contra coerção é um conjunto de hábitos simples: converta dados na entrada com Number, String e Boolean; compare sempre com === e !==; valide conversões com Number.isNaN; e desconfie de qualquer + envolvendo valores que podem ser texto. Com esses hábitos, o JavaScript para de surpreender e as contas passam a ser exatamente as que você escreveu.",
        ],
        "code": """console.log("5" + 3); // Saída: "53" (concatenação)
console.log("5" - 3); // Saída: 2 (subtração converte para número)
console.log("10" * "2"); // Saída: 20
console.log(5 + true); // Saída: 6 (true vira 1)

console.log(0 == ""); // Saída: true (coerção)
console.log(0 === ""); // Saída: false (tipos diferentes)
console.log(0 == "0"); // Saída: true
console.log("" == "0"); // Saída: false
console.log(null == undefined); // Saída: true
console.log(null === undefined); // Saída: false

console.log(NaN === NaN); // Saída: false
console.log(Number.isNaN(NaN)); // Saída: true
console.log("10" > 2); // Saída: true (texto vira número)
console.log("10" > "2"); // Saída: false (comparação alfabética)""",
        "code_explanation": [
            "`\"5\" + 3` versus `\"5\" - 3` — com +, o texto manda e concatena; com -, os lados viram números e a conta é aritmética.",
            "`5 + true` — o booleano true é convertido para 1 na soma, mostrando como a coerção alcança vários tipos.",
            "`0 == \"\"` versus `0 === \"\"` — a igualdade solta converte e considera iguais; a estrita compara tipos e considera diferentes.",
            "`\"\" == \"0\"` ser falso, mesmo com 0 igual aos dois, mostra que as regras do == não são transitivas e não merecem confiança.",
            "`NaN === NaN` ser falso exige Number.isNaN para testar o NaN, e as comparações com '10' mostram a coerção mudando conforme os tipos dos dois lados.",
        ],
        "example2_title": "Aplicando numa conferência de código de produto",
        "example2_context": "Um sistema de estoque recebe o código do produto ora como número, vindo do cadastro interno, ora como texto, vindo de um leitor de código de barras. A conferência precisa funcionar de forma previsível, sem aceitar códigos diferentes por acidente de coerção.",
        "code2": """const codigoCadastrado = 1024;
const codigoLido = "1024";

console.log(codigoCadastrado == codigoLido); // Saída: true (coerção esconde a diferença de tipo)
console.log(codigoCadastrado === codigoLido); // Saída: false (tipos diferentes)

// Convertendo na entrada, a comparação estrita funciona:
const codigoConvertido = Number(codigoLido);
console.log(codigoCadastrado === codigoConvertido); // Saída: true

const codigoVazio = "";
console.log(codigoVazio == 0); // Saída: true (armadilha: vazio virando zero)
console.log(Number.isNaN(Number("abc"))); // Saída: true""",
        "example2_explanation": "A igualdade solta faz o código lido como texto parecer igual ao cadastrado como número, escondendo a diferença de tipos e funcionando por acidente, até o dia em que um código vazio também é considerado igual a zero, como mostra a armadilha do fim. O caminho confiável é converter o código lido com Number assim que ele entra e comparar com ===, de modo que tipos e valores sejam conferidos de verdade. A validação com Number.isNaN ainda detecta leituras inválidas antes da comparação. Esse padrão, converter na fronteira e comparar estritamente, é o que sistemas sérios fazem com qualquer dado externo.",
        "hands_on": [
            "No console, teste '7' + 1, '7' - 1, '7' * 2 e '7' / 2, anotando quais operações concatenam e quais calculam.",
            "Compare 1 == true, 1 === true, '' == false e '' === false, explicando cada resultado pela coerção ou pela falta dela.",
            "Teste as três comparações 0 == '', 0 == '0' e '' == '0' e observe a falta de transitividade da igualdade solta.",
            "Verifique que NaN === NaN é falso e que Number.isNaN(Number('xyz')) é verdadeiro, usando o teste correto.",
            "Compare '9' > '10' e 9 > 10, e relacione o resultado com a ordenação de textos que você viu na aula de sort.",
            "Reescreva uma comparação solta de um código seu usando conversão explícita e ===, conferindo que o resultado fica previsível.",
        ],
        "exercise": "Dado o valor const resposta = '18', vindo de um formulário, exiba o resultado de resposta == 18, resposta === 18 e, depois de converter com Number, da comparação estrita com 18. Em seguida, calcule e exiba resposta + 2 sem conversão e com conversão. Por fim, teste se Number('dezoito') é NaN usando Number.isNaN e exiba o resultado.",
        "solution_code": """const resposta = "18";

console.log(resposta == 18); // Saída: true
console.log(resposta === 18); // Saída: false

const idade = Number(resposta);
console.log(idade === 18); // Saída: true

console.log(resposta + 2); // Saída: "182"
console.log(idade + 2); // Saída: 20

console.log(Number.isNaN(Number("dezoito"))); // Saída: true""",
        "solution_explanation": "A igualdade solta converte o texto '18' para número e considera os valores iguais, enquanto a estrita enxerga tipos diferentes e devolve falso. Depois da conversão explícita, a comparação estrita funciona e a soma vira aritmética, 20, em vez da concatenação '182'. O teste com Number.isNaN confirma que converter um texto não numérico produz NaN de forma detectável. O critério de acerto é a sequência de resultados exibida. Se alguma comparação saiu diferente, confira se você usou == onde era ===, ou o contrário, pois um único sinal de igual muda tudo.",
        "challenge": "Escreva uma função mesmoValor(a, b) que devolve verdadeiro apenas se os valores forem estritamente iguais ou ambos forem NaN, usando === e Number.isNaN. Teste com (5, 5), (5, '5'), (NaN, NaN) e (null, undefined), exibindo os quatro resultados e explicando cada um em comentário.",
        "common_error": "O erro mais comum é usar == por hábito e ser surpreendido quando a coerção considera iguais valores que deveriam ser diferentes, como código vazio igual a zero ou texto numérico igual ao número sem conversão consciente. O diagnóstico é trocar a comparação por === e ver se o comportamento muda; se mudar, havia coerção escondida decidindo por você. O segundo deslize é testar NaN com igualdade, como resultado === NaN, que é sempre falso e deixa passar valores inválidos; o teste correto é Number.isNaN. E há o + com textos de formulário concatenando em vez de somar, que se resolve convertendo com Number na leitura dos campos.",
        "quiz": [
            {
                "question": "Por que '5' + 3 é '53', mas '5' - 3 é 2?",
                "answer": "Porque o + concatena quando há texto envolvido, enquanto o - sempre converte para número.",
                "explanation": "O + tem dupla função, somar e concatenar, e o texto vence; os outros operadores aritméticos só trabalham com números.",
            },
            {
                "question": "Qual igualdade deve ser o padrão no código e por quê?",
                "answer": "A estrita, ===, porque ela não converte tipos e é previsível.",
                "explanation": "A igualdade solta == segue regras de coerção contraintuitivas, como 0 == '' ser verdadeiro.",
            },
            {
                "question": "Como testar se um valor é NaN?",
                "answer": "Com Number.isNaN(valor), pois NaN não é igual nem a si mesmo.",
                "explanation": "Comparações de igualdade com NaN são sempre falsas, então o método específico é o caminho correto.",
            },
        ],
        "summary": "Você aprendeu como a coerção automática afeta o operador +, os demais operadores aritméticos e as comparações. Viu por que a igualdade estrita === é o padrão seguro, como o NaN exige Number.isNaN e como comparações entre textos seguem ordem alfabética. Converter na entrada e comparar estritamente são os hábitos que eliminam essa classe inteira de surpresas.",
        "next_bridge": "Até aqui, tudo aconteceu no console, com dados e lógica. Agora o JavaScript vai encontrar a página: na próxima aula, você seleciona elementos do DOM para ler e alterar o que a pessoa vê no navegador, começando por getElementById e querySelector.",
    },
    {
        "number": 48,
        "title": "Selecionando elementos do DOM",
        "objective": "Ao final desta aula, você saberá selecionar elementos da página com getElementById e querySelector, usando seletores de id, classe e elemento. Você também tratará o caso em que o elemento não é encontrado e entenderá a importância da ordem de carregamento do script.",
        "explanation": [
            "O DOM, Document Object Model, é a representação viva da página HTML que o navegador constrói em memória: cada tag vira um objeto, chamado de nó ou elemento, organizado numa árvore que espelha a estrutura do documento. O JavaScript conversa com a página por meio dessa árvore, usando o objeto global document como ponto de entrada. Selecionar um elemento é o primeiro passo de qualquer interação: antes de mudar um texto, reagir a um clique ou ler um campo, você precisa de uma referência ao elemento certo. Os exemplos desta aula pressupõem uma página HTML simples e devem ser executados no console do navegador com a página aberta, ou num script ligado a ela.",
            "A seleção mais direta é document.getElementById('titulo'), que devolve o elemento com aquele id, ou null se nenhum elemento tiver esse id. Como ids devem ser únicos na página, o retorno é um elemento só, nunca uma lista. O método mais flexível é document.querySelector, que aceita qualquer seletor CSS e devolve o primeiro elemento que combina: querySelector('#titulo') pelo id, querySelector('.destaque') pela classe, querySelector('button') pela tag e até combinações como querySelector('main .card'), o primeiro cartão dentro do conteúdo principal. Quem já sabe seletores de CSS já sabe selecionar elementos; a sintaxe é exatamente a mesma.",
            "Quando a seleção não encontra nada, o retorno é null, e tentar usar esse null como elemento lança erro ao acessar propriedades ou métodos. Por isso, o padrão seguro é guardar o elemento numa variável e testar se ele existe antes de agir, especialmente quando o seletor depende de conteúdo dinâmico. Erros de digitação no seletor são a causa mais comum de null inesperado: esquecer o # do id, o ponto da classe ou trocar uma letra do nome. O diagnóstico é exibir o resultado da seleção no console e conferir o HTML real da página, lembrando que seletores diferenciam maiúsculas de minúsculas nos nomes de classes e ids.",
            "A ordem de carregamento importa: se o script roda antes de o navegador construir os elementos, a seleção devolve null mesmo com o seletor correto, pois aqueles nós ainda não existem. As soluções padrão são colocar a tag script no fim do body, depois do conteúdo, ou usar o atributo defer, que adia a execução do script externo até o HTML estar pronto. Também é possível ouvir o evento DOMContentLoaded, que avisa quando a árvore inicial foi construída. Com a seleção funcionando e protegida contra null, você tem a ponte entre o JavaScript e a página, pronta para ler e alterar conteúdo nas próximas aulas.",
        ],
        "code": """// HTML pressuposto:
// <h1 id="titulo">Bem-vindo</h1>
// <p class="descricao">Texto inicial</p>
// <button id="botao">Clique aqui</button>

const titulo = document.getElementById("titulo");
console.log(titulo.textContent); // Saída: Bem-vindo

const descricao = document.querySelector(".descricao");
console.log(descricao.textContent); // Saída: Texto inicial

const botao = document.querySelector("#botao");
console.log(botao.tagName); // Saída: BUTTON

const inexistente = document.querySelector("#nao-existe");
console.log(inexistente); // Saída: null

if (inexistente) {
  console.log(inexistente.textContent);
} else {
  console.log("Elemento não encontrado."); // Saída: Elemento não encontrado.
}""",
        "code_explanation": [
            "`document.getElementById(\"titulo\")` — busca o elemento pelo id, sem o sinal de #, e devolve o elemento ou null.",
            "`document.querySelector(\".descricao\")` — usa a sintaxe de seletor CSS, com ponto para classe, e devolve o primeiro elemento que combina.",
            "`document.querySelector(\"#botao\")` — o # indica id no seletor CSS, chegando ao mesmo elemento que o getElementById encontraria.",
            "`botao.tagName` — toda seleção devolve um objeto elemento, com propriedades como tagName e textContent para inspecionar.",
            "O teste `if (inexistente)` protege o uso do resultado, pois selecionar algo que não existe devolve null, e null não tem propriedades.",
        ],
        "example2_title": "Aplicando na leitura de um cartão de produto",
        "example2_context": "Uma página de produto tem o nome, o preço e um botão de compra com classes e ids definidos. O script precisa localizar esses três elementos para, nas próximas etapas, atualizar o preço exibido e reagir ao clique, começando por confirmar que todos foram encontrados.",
        "code2": """// HTML pressuposto:
// <article class="produto">
//   <h2 class="produto-nome">Teclado mecânico</h2>
//   <p class="produto-preco">R$ 149,90</p>
//   <button id="comprar">Comprar</button>
// </article>

const nome = document.querySelector(".produto .produto-nome");
const preco = document.querySelector(".produto-preco");
const botaoComprar = document.getElementById("comprar");

console.log(nome.textContent); // Saída: Teclado mecânico
console.log(preco.textContent); // Saída: R$ 149,90
console.log(botaoComprar.textContent); // Saída: Comprar

const selo = document.querySelector(".produto-selo");
console.log(selo ?? "Produto sem selo promocional.");
// Saída: Produto sem selo promocional.""",
        "example2_explanation": "O seletor '.produto .produto-nome' usa o combinador de descendente do CSS para pegar o nome apenas dentro do cartão do produto, evitando confusão com outros nomes da página. O preço é selecionado pela classe e o botão pelo id, mostrando as duas ferramentas trabalhando juntas. A busca pelo selo promocional, que não existe neste produto, devolve null e o operador ?? fornece a mensagem reserva, unindo o tratamento de ausência das aulas anteriores à seleção de elementos. Confirmar as seleções no console antes de alterar qualquer coisa é o hábito que separa depuração rápida de adivinhação.",
        "hands_on": [
            "Crie uma página HTML simples com um h1 com id titulo, um parágrafo com classe texto e um botão, e abra essa página no navegador.",
            "No console da página, selecione o título com document.getElementById('titulo') e exiba o textContent dele.",
            "Selecione o parágrafo com document.querySelector('.texto') e o botão com document.querySelector('button'), exibindo os dois.",
            "Selecione um elemento inexistente, como document.querySelector('#fantasma'), e confirme o retorno null no console.",
            "Teste um seletor com erro de propósito, esquecendo o ponto da classe, e observe o null resultante; depois corrija e compare.",
            "Mova o script para o head sem defer, tente selecionar o título e observe o null; depois volte o script para o fim do body e confirme a seleção.",
        ],
        "exercise": "Numa página com o HTML <header><h1 id='logo'>JL Code</h1><nav><a class='link' href='#'>Início</a></nav></header> e um parágrafo com id='aviso', escreva o JavaScript que seleciona o logo pelo id, o primeiro link pela classe dentro da navegação usando um seletor combinado, e o aviso pelo id com querySelector. Exiba o textContent dos três e, para um elemento com id 'rodape' que não existe na página, exiba uma mensagem de não encontrado usando uma verificação de null.",
        "solution_code": """// HTML pressuposto:
// <header><h1 id="logo">JL Code</h1><nav><a class="link" href="#">Início</a></nav></header>
// <p id="aviso">Matrículas abertas</p>

const logo = document.getElementById("logo");
const link = document.querySelector("nav .link");
const aviso = document.querySelector("#aviso");

console.log(logo.textContent); // Saída: JL Code
console.log(link.textContent); // Saída: Início
console.log(aviso.textContent); // Saída: Matrículas abertas

const rodape = document.getElementById("rodape");
if (rodape) {
  console.log(rodape.textContent);
} else {
  console.log("Rodapé não encontrado."); // Saída: Rodapé não encontrado.
}""",
        "solution_explanation": "O logo é selecionado pelo id com getElementById, o link usa o seletor combinado 'nav .link' para garantir que é o link da navegação, e o aviso mostra o querySelector com # para id. A busca pelo rodapé inexistente devolve null e a verificação exibe a mensagem em vez de quebrar ao ler textContent de null. O critério de acerto são os três textos exibidos e a mensagem de não encontrado. Se algum retorno foi null inesperadamente, confira a grafia do id ou da classe no HTML e se o script roda depois que os elementos existem na página.",
        "challenge": "Numa página com uma lista de tarefas em que cada item tem a classe tarefa e o primeiro também tem a classe urgente, selecione o item urgente usando um seletor que combine as duas classes no mesmo elemento, como '.tarefa.urgente', e exiba o texto dele. Depois, selecione o título da página usando apenas o nome da tag e compare com a seleção por id, confirmando que os dois caminhos chegam ao mesmo elemento.",
        "common_error": "O erro mais comum é selecionar com o seletor errado e receber null sem perceber: esquecer o # ao usar querySelector para id, esquecer o ponto para classe ou digitar o nome com uma letra trocada. O programa então quebra ao tentar ler textContent de null, com uma mensagem que não menciona o seletor. O diagnóstico é exibir o resultado da seleção no console antes de usá-lo e conferir o HTML real, incluindo maiúsculas e minúsculas. O segundo deslize é o script rodar antes de os elementos existirem, por estar no head sem defer; a correção é mover o script para o fim do body ou adicionar defer ao script externo.",
        "quiz": [
            {
                "question": "O que getElementById devolve quando o id não existe na página?",
                "answer": "Null.",
                "explanation": "Por isso o resultado deve ser testado antes de acessar propriedades, evitando erro ao ler de null.",
            },
            {
                "question": "Qual seletor o querySelector usa para buscar pela classe destaque?",
                "answer": "'.destaque', com ponto, na mesma sintaxe dos seletores CSS.",
                "explanation": "Id usa #, classe usa ponto e tag usa o nome puro, exatamente como nas folhas de estilo.",
            },
            {
                "question": "Por que um script no head pode não encontrar os elementos?",
                "answer": "Porque ele executa antes de o navegador construir aqueles elementos no DOM.",
                "explanation": "Colocar o script no fim do body ou usar defer garante que a árvore já existe quando a seleção acontece.",
            },
        ],
        "summary": "Você aprendeu que o DOM é a árvore viva da página e que document é a porta de entrada para selecioná-la. getElementById busca pelo id e querySelector aceita qualquer seletor CSS, devolvendo o primeiro elemento que combina ou null quando nada é encontrado. Testar o resultado e cuidar da ordem de carregamento do script evitam os erros mais comuns dessa etapa.",
        "next_bridge": "Selecionar um elemento de cada vez resolve parte dos casos, mas listas de produtos, tarefas e comentários pedem selecionar vários de uma vez. Na próxima aula, querySelectorAll vai devolver todos os elementos que combinam com o seletor e você aprenderá a percorrê-los com segurança.",
    },
    {
        "number": 49,
        "title": "querySelectorAll e listas de elementos",
        "objective": "Ao final desta aula, você saberá selecionar vários elementos com querySelectorAll, percorrer a NodeList resultante e convertê-la em array quando precisar dos métodos de lista. Você também distinguirá NodeList de array e de coleções vivas.",
        "explanation": [
            "Quando vários elementos combinam com um seletor, como todos os cartões de produto ou todos os itens de uma lista, a ferramenta é document.querySelectorAll, que devolve todos eles de uma vez. O retorno é uma NodeList, uma estrutura parecida com array: tem comprimento, aceita acesso por índice e pode ser percorrida com forEach e com for...of. Mas ela não é um array de verdade: métodos como map, filter e reduce não existem nela diretamente. Confundir os dois gera o erro de que map não é uma função, muito comum em quem acabou de aprender os métodos de array e tenta aplicá-los direto na seleção.",
            "A conversão para array de verdade é simples e abre todas as ferramentas que você já conhece: Array.from(lista) ou o espalhamento [...lista] criam um array com os mesmos elementos. A partir daí, map pode extrair os textos, filter pode selecionar os visíveis e reduce pode somar valores guardados nos elementos. Uma NodeList vazia, quando nenhum elemento combina, não é null: é uma lista com comprimento zero, sobre a qual forEach simplesmente não executa nada, sem erro. Testar lista.length é a forma de saber quantos elementos foram encontrados e de decidir se vale a pena prosseguir.",
            "Existe ainda uma diferença importante entre a NodeList do querySelectorAll e as coleções de métodos mais antigos, como getElementsByClassName, que devolvem HTMLCollection. A NodeList do querySelectorAll é estática: ela é uma fotografia dos elementos no momento da seleção, e elementos adicionados depois não entram nela. Já a HTMLCollection é viva: ela se atualiza sozinha quando a página muda, o que pode causar comportamentos surpreendentes ao remover itens durante uma travessia. Por previsibilidade, o padrão moderno é preferir querySelectorAll e, quando a página mudar, selecionar de novo para obter a fotografia atualizada.",
            "Na prática, selecionar vários elementos é o passo anterior a ações em lote: destacar todos os itens urgentes, somar os preços exibidos, esconder cartões que não combinam com uma busca, numerar linhas de uma tabela. O fluxo típico é selecionar, converter se precisar de métodos de array, e então percorrer aplicando a ação em cada elemento. Seletores mais específicos reduzem o trabalho: '.produto .preco' pega só os preços dentro de cartões, e 'li.concluida' pega apenas os itens concluídos de uma lista. Combinar bons seletores com travessia segura é a base de qualquer tela que manipula coleções de elementos.",
        ],
        "code": """// HTML pressuposto:
// <ul id="tarefas">
//   <li class="tarefa">Estudar JavaScript</li>
//   <li class="tarefa concluida">Revisar HTML</li>
//   <li class="tarefa">Praticar CSS</li>
// </ul>

const tarefas = document.querySelectorAll(".tarefa");
console.log(tarefas.length); // Saída: 3
console.log(tarefas[0].textContent); // Saída: Estudar JavaScript

tarefas.forEach((tarefa, indice) => {
  console.log(`${indice + 1}. ${tarefa.textContent}`);
});
// Saída:
// 1. Estudar JavaScript
// 2. Revisar HTML
// 3. Praticar CSS

const textos = [...tarefas].map(tarefa => tarefa.textContent);
console.log(textos); // Saída: ["Estudar JavaScript", "Revisar HTML", "Praticar CSS"]

const concluidas = document.querySelectorAll(".tarefa.concluida");
console.log(concluidas.length); // Saída: 1""",
        "code_explanation": [
            "`document.querySelectorAll(\".tarefa\")` — seleciona todos os elementos com a classe tarefa e devolve uma NodeList com os três itens.",
            "`tarefas.length` e `tarefas[0]` — a NodeList tem comprimento e acesso por índice, como um array, embora não seja um array.",
            "`tarefas.forEach(...)` — a NodeList aceita forEach diretamente, entregando elemento e índice para numerar a lista.",
            "`[...tarefas].map(...)` — o espalhamento converte a NodeList em array, liberando o map para extrair os textos.",
            "`document.querySelectorAll(\".tarefa.concluida\")` — o seletor com duas classes juntas pega só os elementos que têm as duas, aqui um único item.",
        ],
        "example2_title": "Aplicando na soma dos preços de um cardápio",
        "example2_context": "A página de um restaurante exibe os pratos com os preços guardados num atributo de dados de cada cartão. O script precisa selecionar todos os cartões, extrair os preços como números e somar o valor de um pedido com um item de cada, usando os métodos de array após a conversão.",
        "code2": """// HTML pressuposto:
// <div class="prato" data-preco="32.90">Risoto</div>
// <div class="prato" data-preco="45.00">Salmão</div>
// <div class="prato" data-preco="18.50">Salada</div>

const pratos = document.querySelectorAll(".prato");
console.log(`Pratos no cardápio: ${pratos.length}`); // Saída: Pratos no cardápio: 3

const precos = Array.from(pratos).map(prato => Number(prato.dataset.preco));
console.log(precos); // Saída: [32.9, 45, 18.5]

const total = precos.reduce((soma, preco) => soma + preco, 0);
console.log(`Um de cada: R$ ${total.toFixed(2)}`); // Saída: Um de cada: R$ 96.40""",
        "example2_explanation": "A seleção traz os três cartões numa NodeList, convertida em array com Array.from para liberar o map. Cada preço é lido do atributo data-preco pela propriedade dataset e convertido com Number, pois atributos são sempre textos, aplicando a conversão na fronteira que você já conhece. O reduce soma os valores e o toFixed formata o total para exibição. Esse fluxo, selecionar vários, converter, transformar e acumular, é o esqueleto de carrinhos, relatórios e qualquer tela que resume uma coleção de elementos da página.",
        "hands_on": [
            "Numa página com uma lista de pelo menos quatro itens com a mesma classe, selecione todos com querySelectorAll e exiba o comprimento da NodeList.",
            "Percorra a seleção com forEach exibindo cada texto numerado a partir de 1.",
            "Converta a NodeList em array com [...lista] e use map para gerar um array só com os textos, exibindo o resultado.",
            "Tente chamar map direto na NodeList, observe o erro, e depois corrija convertendo antes; anote a diferença entre NodeList e array.",
            "Selecione elementos com um seletor que não combina com nada e confirme que o retorno é uma lista vazia, com comprimento zero, e não null.",
            "Adicione um novo item à página pelo console e confirme que a NodeList antiga não o inclui, selecionando de novo para ver a lista atualizada.",
        ],
        "exercise": "Numa página com três parágrafos de classe aviso, sendo o segundo também com a classe urgente, escreva o JavaScript que seleciona todos os avisos, exibe quantos são, percorre exibindo o texto de cada um numerado e, convertendo para array, gera uma lista apenas com os textos dos avisos que não são urgentes usando filter e map encadeados. Pressuponha os textos 'Reunião às 10h', 'Servidor fora do ar' e 'Novo material disponível'.",
        "solution_code": """// HTML pressuposto:
// <p class="aviso">Reunião às 10h</p>
// <p class="aviso urgente">Servidor fora do ar</p>
// <p class="aviso">Novo material disponível</p>

const avisos = document.querySelectorAll(".aviso");
console.log(avisos.length); // Saída: 3

avisos.forEach((aviso, indice) => {
  console.log(`${indice + 1}. ${aviso.textContent}`);
});
// Saída:
// 1. Reunião às 10h
// 2. Servidor fora do ar
// 3. Novo material disponível

const comuns = [...avisos]
  .filter(aviso => !aviso.classList.contains("urgente"))
  .map(aviso => aviso.textContent);
console.log(comuns); // Saída: ["Reunião às 10h", "Novo material disponível"]""",
        "solution_explanation": "A seleção traz os três avisos numa NodeList, cujo comprimento e forEach funcionam diretamente. Para filtrar e transformar, a conversão com espalhamento gera um array de verdade, e o filter usa classList.contains para excluir o aviso urgente antes de o map extrair os textos. O critério de acerto são a contagem, as três linhas numeradas e a lista final com os dois avisos comuns. Se o filter ou o map lançaram erro dizendo que não são funções, faltou converter a NodeList em array antes de encadear os métodos.",
        "challenge": "Numa página com cartões de produto contendo nome e preço em elementos internos, selecione todos os cartões, converta para array e gere uma lista de objetos com nome e preço numérico lidos de cada cartão. Depois, filtre os produtos abaixo de 100 reais e exiba apenas os nomes deles, encadeando filter e map.",
        "common_error": "O erro mais comum é chamar map, filter ou reduce direto na NodeList e receber o erro de que o método não é uma função, pois NodeList não é array. O diagnóstico é conferir o tipo da seleção e lembrar que só forEach e acesso por índice funcionam direto; a correção é converter com Array.from ou espalhamento antes de usar os métodos de array. O segundo deslize é esperar que a NodeList se atualize sozinha quando a página muda: ela é uma fotografia estática, e elementos novos só aparecem numa nova seleção. E há quem teste a seleção vazia comparando com null, quando o retorno é uma lista de comprimento zero; o teste certo é sobre o length.",
        "quiz": [
            {
                "question": "O que o querySelectorAll devolve?",
                "answer": "Uma NodeList com todos os elementos que combinam com o seletor, possivelmente vazia.",
                "explanation": "Ela tem comprimento, índices e forEach, mas não é um array e não tem map nem filter diretamente.",
            },
            {
                "question": "Como usar map sobre os elementos selecionados?",
                "answer": "Convertendo a NodeList em array com Array.from ou [...lista] antes do map.",
                "explanation": "Depois da conversão, todos os métodos de array ficam disponíveis sobre os elementos.",
            },
            {
                "question": "A NodeList se atualiza quando novos elementos entram na página?",
                "answer": "Não, ela é estática, uma fotografia do momento da seleção.",
                "explanation": "Para enxergar elementos novos, é preciso selecionar de novo; coleções vivas são as de métodos antigos.",
            },
        ],
        "summary": "Você aprendeu a selecionar vários elementos com querySelectorAll e a percorrer a NodeList resultante com forEach e índices. Viu que ela não é um array, que a conversão com Array.from ou espalhamento libera map, filter e reduce, e que a seleção é uma fotografia estática da página. Ações em lote sobre cartões, itens e avisos passam a ser diretas e seguras.",
        "next_bridge": "Selecionar é o começo; a página ganha vida quando o JavaScript altera o que está escrito nela. Na próxima aula, textContent e innerHTML vão mudar textos e estruturas, com o cuidado de segurança que separa uma alteração legítima de uma brecha de XSS.",
    },
    {
        "number": 50,
        "title": "textContent e innerHTML com segurança",
        "objective": "Ao final desta aula, você saberá ler e alterar o texto de elementos com textContent e montar estruturas com innerHTML apenas a partir de conteúdo confiável. Você também entenderá o risco de XSS ao inserir dados de usuários sem tratamento.",
        "explanation": [
            "Depois de selecionar um elemento, a alteração mais comum é trocar o que está escrito nele. A propriedade textContent lê ou define todo o texto do elemento, ignorando as tags internas na leitura e tratando o valor atribuído como texto puro na escrita: se você atribuir '<strong>oi</strong>' ao textContent, a página mostra literalmente esses caracteres, sem criar negrito algum. Essa é exatamente a proteção que torna o textContent a escolha padrão para exibir qualquer dado que veio de fora, como nomes, comentários e respostas de API. Ele é simples, rápido e seguro por construção, pois nunca interpreta o conteúdo como código HTML.",
            "A propriedade innerHTML trabalha no outro extremo: ela lê e define o HTML interno do elemento, interpretando as tags do texto atribuído e construindo os elementos correspondentes. Isso é poderoso para montar estruturas a partir de templates, como gerar os itens de uma lista com map e join e inseri-los de uma vez. O problema é a segurança: se o texto inserido contém dados fornecidos por uma pessoa usuária sem tratamento, ela pode embutir código malicioso, como uma tag de imagem com evento de erro ou um script, que será executado no navegador de quem visitar a página. Esse ataque se chama XSS, cross-site scripting, e é uma das brechas mais comuns e graves da web.",
            "A regra prática é clara: innerHTML apenas com conteúdo que você mesmo escreveu e controla, como templates fixos com valores já tratados; textContent para todo dado externo. Quando for preciso montar uma estrutura que mistura marcação sua com dados de fora, o caminho seguro é criar os elementos com createElement, preencher os textos com textContent e anexar com append, assunto de uma aula próxima, ou inserir a estrutura vazia com innerHTML e depois preencher cada campo de dado via textContent. Também existem bibliotecas de sanitização que limpam HTML de usuários quando exibir marcação rica é realmente necessário, mas a decisão padrão deve ser não interpretar dado externo como HTML.",
            "Há diferenças de comportamento que vale conhecer. O textContent inclui o texto de elementos escondidos e ignora a formatação visual, enquanto innerText, um parente próximo, respeita o que está visível e as quebras de linha renderizadas, ao custo de forçar o navegador a recalcular o layout. Atribuir innerHTML substitui todos os filhos do elemento de uma vez, destruindo event listeners que estivessem neles, outro motivo para preferir atualizações pontuais com textContent quando só um texto muda. Lido com atenção, o par textContent e innerHTML resume uma lição maior do desenvolvimento web: poder de montar estruturas pede responsabilidade proporcional sobre a origem de cada pedaço inserido.",
        ],
        "code": """// HTML pressuposto:
// <h1 id="titulo">Título antigo</h1>
// <p id="mensagem"></p>
// <ul id="lista"></ul>

const titulo = document.getElementById("titulo");
titulo.textContent = "Título novo";
console.log(titulo.textContent); // Saída: Título novo

const mensagem = document.getElementById("mensagem");
const nomeDoUsuario = "<strong>Ana</strong>";
mensagem.textContent = `Olá, ${nomeDoUsuario}!`;
console.log(mensagem.textContent); // Saída: Olá, <strong>Ana</strong>!
// Na página, as tags aparecem como texto, sem negrito e sem risco.

const lista = document.getElementById("lista");
const itens = ["Estudar", "Praticar", "Revisar"];
lista.innerHTML = itens.map(item => `<li>${item}</li>`).join("");
console.log(lista.children.length); // Saída: 3""",
        "code_explanation": [
            "`titulo.textContent = \"Título novo\"` — substitui o texto do elemento de forma direta e segura, sem interpretar marcação.",
            "`mensagem.textContent = ...` com um nome contendo tags — as tags são exibidas como texto literal, provando a proteção do textContent.",
            "Se o mesmo nome fosse inserido com innerHTML, o navegador criaria um elemento strong de verdade, e um dado malicioso poderia executar código.",
            "`lista.innerHTML = itens.map(...).join(\"\")` — monta os itens da lista a partir de um template controlado por você, uso legítimo do innerHTML.",
            "`lista.children.length` — confirma que três elementos li foram criados dentro da lista a partir do HTML inserido.",
        ],
        "example2_title": "Aplicando num mural de comentários seguro",
        "example2_context": "Um mural exibe comentários enviados por visitantes, um conteúdo totalmente externo e não confiável. A estrutura de cada comentário é montada pelo próprio código, mas o nome e o texto de quem comentou precisam entrar como texto puro, sem chance de executar código na página dos outros.",
        "code2": """// HTML pressuposto:
// <section id="mural"></section>

const comentarios = [
  { nome: "Ana", texto: "Adorei a aula!" },
  { nome: "Visitante", texto: "<img src=x onerror=alert('ataque')>" },
];

const mural = document.getElementById("mural");

comentarios.forEach(comentario => {
  const artigo = document.createElement("article");
  const autor = document.createElement("strong");
  const texto = document.createElement("p");

  autor.textContent = comentario.nome;
  texto.textContent = comentario.texto;

  artigo.append(autor, texto);
  mural.append(artigo);
});

console.log(mural.children.length); // Saída: 2
console.log(mural.textContent.includes("onerror")); // Saída: true (como texto inofensivo)""",
        "example2_explanation": "Cada comentário vira um artigo criado com createElement, e nome e texto entram exclusivamente via textContent, que nunca interpreta marcação. O segundo comentário, que tenta embutir uma imagem com código malicioso no atributo onerror, aparece na página como texto literal e inofensivo, em vez de executar o alerta. Se o mesmo conteúdo fosse montado com innerHTML interpolando os dados, o navegador criaria a imagem e dispararia o código no navegador de cada visitante, o clássico ataque XSS. Estrutura sua, dado externo como texto: essa separação é a defesa fundamental.",
        "hands_on": [
            "Numa página com um título e um parágrafo vazios, selecione os dois e altere os textos com textContent pelo console, observando a página mudar.",
            "Atribua ao parágrafo, via textContent, um texto contendo tags como <em>importante</em> e confirme que elas aparecem literalmente na página.",
            "Repita a atribuição usando innerHTML num elemento de teste e observe a diferença: agora a ênfase é renderizada de verdade.",
            "Monte uma lista de três itens com innerHTML a partir de um array usando map e join, e confira os itens criados na página.",
            "Simule um comentário malicioso com uma tag de imagem e onerror, insira primeiro com textContent e confirme que nada executa; não teste a versão com innerHTML fora de uma página descartável sua.",
            "Leia o textContent de um elemento com filhos e compare com o innerHTML dele, observando o que cada propriedade devolve.",
        ],
        "exercise": "Numa página com <h2 id='saudacao'></h2> e <ul id='frutas'></ul>, escreva o JavaScript que define a saudação como 'Olá, <visitante>!' usando textContent, de modo que as tags apareçam como texto, e monta a lista de frutas a partir do array ['maçã', 'banana', 'uva'] usando innerHTML com map e join, já que os itens são controlados por você. Exiba no console o textContent da saudação e a quantidade de filhos da lista.",
        "solution_code": """// HTML pressuposto:
// <h2 id="saudacao"></h2>
// <ul id="frutas"></ul>

const saudacao = document.getElementById("saudacao");
saudacao.textContent = "Olá, <visitante>!";
console.log(saudacao.textContent); // Saída: Olá, <visitante>!

const frutas = ["maçã", "banana", "uva"];
const listaFrutas = document.getElementById("frutas");
listaFrutas.innerHTML = frutas.map(fruta => `<li>${fruta}</li>`).join("");
console.log(listaFrutas.children.length); // Saída: 3""",
        "solution_explanation": "A saudação usa textContent, então o trecho entre sinais de menor e maior é exibido como texto literal, sem virar elemento. A lista usa innerHTML porque os itens vêm de um array controlado pelo próprio código, sem dados externos, e o map com join monta os três li de uma vez. O critério de acerto é a saudação exibida com as tags visíveis e a lista com três filhos. Se a saudação sumiu ou o visitante virou uma tag invisível, você usou innerHTML onde devia usar textContent, exatamente a troca que esta aula ensina a evitar.",
        "challenge": "Crie uma função exibirMensagem(elemento, textoDoUsuario) que sempre usa textContent, e outra montarCartao(titulo, descricao) que cria a estrutura com createElement e preenche os textos com textContent, devolvendo o elemento pronto para anexar. Teste as duas com um texto contendo tags maliciosas e confirme, pelo textContent final, que o conteúdo entrou como texto inofensivo.",
        "common_error": "O erro mais grave é montar HTML com innerHTML interpolando dados de usuários, como mural.innerHTML += `<p>${comentario}</p>`, abrindo a porta para XSS: um comentário com código embutido passa a executar no navegador de todos os visitantes, podendo roubar sessões e desfigurar a página. O diagnóstico é procurar innerHTML no código e perguntar de onde vem cada valor interpolado; se veio de fora, a correção é textContent ou criação de elementos com preenchimento seguro. O deslize menor, mas frequente, é usar innerHTML só para trocar um texto simples, destruindo filhos e listeners sem necessidade, quando textContent resolveria de forma direta e segura.",
        "quiz": [
            {
                "question": "O que acontece ao atribuir '<strong>oi</strong>' ao textContent de um elemento?",
                "answer": "O texto aparece literalmente na página, incluindo as tags, sem criar negrito.",
                "explanation": "O textContent trata o valor como texto puro e nunca interpreta marcação, o que o torna seguro para dados externos.",
            },
            {
                "question": "Qual o risco de usar innerHTML com dados de usuários?",
                "answer": "Permitir XSS: código embutido no dado é executado no navegador de quem visita a página.",
                "explanation": "Tags e atributos de evento inseridos via innerHTML viram elementos reais e podem disparar scripts maliciosos.",
            },
            {
                "question": "Quando o innerHTML é a escolha adequada?",
                "answer": "Para montar estruturas a partir de templates que você controla, sem dados externos não tratados.",
                "explanation": "Listas geradas de dados internos são o uso legítimo; dado de fora entra sempre como texto ou sanitizado.",
            },
        ],
        "summary": "Você aprendeu a alterar textos com textContent, que nunca interpreta marcação e é a escolha segura para dados externos, e a montar estruturas com innerHTML apenas a partir de conteúdo controlado por você. O risco de XSS ao interpolar dados de usuários ficou claro, junto com a defesa de criar elementos e preencher textos separadamente. Com seleção e alteração dominadas, a página deixou de ser estática.",
        "next_bridge": "Você já seleciona elementos, percorre coleções e altera textos com segurança. Na próxima aula, classList e estilos pelo JavaScript vão mudar a aparência da página dinamicamente, alternando classes e respondendo ao estado da interface sem reescrever o HTML.",
    },
]
