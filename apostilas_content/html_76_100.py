LESSONS = [
{
"number": 76,
"title": "Formulários longos e em etapas",
"objective": "Você vai organizar um formulário longo em etapas claras usando fieldset, legend e indicadores de progresso. Ao final, saberá reduzir o cansaço de quem preenche sem esconder informações importantes nem quebrar a validação nativa.",
"explanation": [
"Um formulário longo assusta quando aparece como uma parede de campos sem começo, meio e fim. Dividir em etapas resolve parte do problema, mas a divisão precisa ser real na marcação, e não apenas visual: cada bloco deve agrupar perguntas do mesmo assunto, como dados pessoais, endereço e pagamento. É para isso que servem fieldset e legend: o fieldset agrupa os campos relacionados e o legend nomeia o grupo, de modo que um leitor de tela anuncia, por exemplo, “Endereço, campo CEP”, em vez de apenas “campo CEP”. Essa orientação vale também para quem enxerga, porque o título do bloco funciona como um marco de leitura.",
"Etapas de verdade costumam mostrar uma parte de cada vez, com botões de continuar e voltar. Com HTML puro, sem JavaScript, você ainda pode estruturar tudo em uma única página com seções numeradas e um indicador de progresso no topo, deixando a navegação entre etapas para quando aprender JavaScript. O elemento progress comunica quanto já foi concluído, e uma lista ordenada com os nomes das etapas, marcando a atual com aria-current=\"step\", mostra onde a pessoa está e o que ainda falta. Transparência sobre o tamanho do caminho diminui o abandono no meio do preenchimento.",
"Outro cuidado é pedir somente o necessário em cada etapa e aproveitar o autocomplete para o navegador preencher nome, e-mail, telefone e endereço automaticamente. Campos obrigatórios devem ser poucos e sinalizados no rótulo, porque descobrir um erro só no envio final, depois de vinte campos, é a experiência mais frustrante de um formulário longo. Também ajuda colocar instruções curtas antes do grupo, e não escondidas em textos de ajuda que ninguém abre, e manter os botões de ação sempre no mesmo lugar ao fim de cada bloco.",
"Por fim, formulários em etapas precisam de uma revisão antes do envio definitivo: uma última seção que resume o que foi preenchido e permite voltar para corrigir. Mesmo sem JavaScript para montar esse resumo dinamicamente, você pode prever a estrutura dessa etapa no HTML e entender o fluxo completo. Pense no formulário como uma conversa: apresente um assunto por vez, confirme o que foi dito e só então peça a confirmação final. Essa lógica orienta tanto cadastros simples quanto inscrições em cursos e pedidos de orçamento.",
],
"code": """<form action="/inscricao" method="post">
  <ol>
    <li aria-current="step">Dados pessoais</li>
    <li>Endereço</li>
    <li>Revisão</li>
  </ol>
  <progress value="1" max="3">Etapa 1 de 3</progress>

  <fieldset>
    <legend>Etapa 1: dados pessoais</legend>
    <p>Usaremos estes dados apenas para a sua inscrição.</p>
    <label for="nome">Nome completo *</label>
    <input id="nome" name="nome" autocomplete="name" required>
    <label for="email">E-mail *</label>
    <input id="email" name="email" type="email" autocomplete="email" required>
  </fieldset>

  <fieldset>
    <legend>Etapa 2: endereço</legend>
    <label for="cep">CEP</label>
    <input id="cep" name="cep" autocomplete="postal-code" inputmode="numeric">
    <label for="cidade">Cidade</label>
    <input id="cidade" name="cidade" autocomplete="address-level2">
  </fieldset>

  <button type="submit">Enviar inscrição</button>
</form>""",
"code_explanation": [
"`<ol>` com `<li aria-current=\"step\">` — lista as etapas na ordem e indica qual é a atual para tecnologias assistivas.",
"`<progress value=\"1\" max=\"3\">` — mostra visualmente que a pessoa está na primeira de três etapas; o texto interno é a alternativa lida quando a barra não é percebida.",
"`<fieldset>` e `<legend>` — agrupam os campos de cada etapa e dão um nome ao grupo, anunciado junto de cada campo.",
"`autocomplete=\"name\"` e `autocomplete=\"postal-code\"` — permitem ao navegador preencher dados já conhecidos, encurtando o preenchimento.",
"`required` apenas nos campos essenciais — evita bloquear o envio por informações que poderiam ser opcionais.",
"`<button type=\"submit\">` — um único envio no fim; botões de “continuar” entre etapas, quando existirem, devem ser type=\"button\" para não enviar antes da hora.",
],
"example2_title": "Aplicando num pedido de orçamento de uma marcenaria",
"example2_context": "Uma marcenaria recebe pedidos com medidas, tipo de madeira, prazo e endereço de entrega. Em vez de um formulário único com quinze campos, ela separa o pedido em três blocos: o móvel desejado, medidas e materiais, e contato para retorno.",
"code2": """<form action="/orcamento" method="post">
  <fieldset>
    <legend>1. O móvel</legend>
    <label for="movel">O que você quer encomendar? *</label>
    <input id="movel" name="movel" required placeholder="Ex.: guarda-roupa de 3 portas">
  </fieldset>
  <fieldset>
    <legend>2. Medidas e material</legend>
    <label for="largura">Largura aproximada (cm)</label>
    <input id="largura" name="largura" type="number" min="10">
    <label for="madeira">Material preferido</label>
    <select id="madeira" name="madeira">
      <option>MDF</option>
      <option>Madeira maciça</option>
      <option>Ainda não sei</option>
    </select>
  </fieldset>
  <fieldset>
    <legend>3. Contato</legend>
    <label for="telefone">WhatsApp para retorno *</label>
    <input id="telefone" name="telefone" type="tel" autocomplete="tel" required>
  </fieldset>
  <button type="submit">Pedir orçamento</button>
</form>""",
"example2_explanation": "Aqui não há progress nem lista de etapas porque os três blocos aparecem juntos na mesma página; mesmo assim, os legends numerados criam a sensação de caminho e permitem à pessoa responder na ordem em que pensa no móvel. Repare que só dois campos são obrigatórios: o que é o móvel e como responder. Medidas e material podem ser refinados depois, numa conversa, sem travar o primeiro contato.",
"hands_on": [
"Crie o arquivo etapas.html com a estrutura básica e cole o primeiro exemplo dentro do body.",
"Abra no navegador e observe a lista de etapas, a barra de progresso e os dois blocos com legend.",
"Clique no rótulo “Nome completo” e confirme que o cursor vai para o campo correspondente.",
"Tente enviar com os campos vazios e veja como o navegador aponta o primeiro campo obrigatório.",
"Altere o progress para value=\"2\" e mova o aria-current=\"step\" para o segundo item da lista; recarregue e compare.",
"Adicione um terceiro fieldset de revisão com um parágrafo resumindo o fluxo e um botão type=\"button\" chamado “Voltar para corrigir”.",
],
"exercise": "Monte um formulário de matrícula em uma escola de música com três etapas agrupadas em fieldset: dados do aluno (nome e idade), instrumento desejado (select com pelo menos três opções e um campo de experiência anterior) e responsável (nome e telefone). Inclua lista de etapas com aria-current na primeira, progress coerente, autocomplete onde fizer sentido e no máximo três campos obrigatórios.",
"solution_code": """<form action="/matricula" method="post">
  <ol>
    <li aria-current="step">Aluno</li>
    <li>Instrumento</li>
    <li>Responsável</li>
  </ol>
  <progress value="1" max="3">Etapa 1 de 3</progress>
  <fieldset>
    <legend>Etapa 1: dados do aluno</legend>
    <label for="aluno">Nome do aluno *</label>
    <input id="aluno" name="aluno" autocomplete="name" required>
    <label for="idade">Idade *</label>
    <input id="idade" name="idade" type="number" min="4" max="99" required>
  </fieldset>
  <fieldset>
    <legend>Etapa 2: instrumento</legend>
    <label for="instrumento">Instrumento desejado</label>
    <select id="instrumento" name="instrumento">
      <option>Violão</option>
      <option>Piano</option>
      <option>Bateria</option>
      <option>Canto</option>
    </select>
    <label for="experiencia">Já estudou música antes?</label>
    <input id="experiencia" name="experiencia">
  </fieldset>
  <fieldset>
    <legend>Etapa 3: responsável</legend>
    <label for="responsavel">Nome do responsável</label>
    <input id="responsavel" name="responsavel">
    <label for="fone">Telefone *</label>
    <input id="fone" name="fone" type="tel" autocomplete="tel" required>
  </fieldset>
  <button type="submit">Enviar matrícula</button>
</form>""",
"solution_explanation": "A solução cumpre os critérios se cada etapa estiver em seu fieldset com legend numerado, se o progress e o aria-current apontarem para a mesma etapa e se os obrigatórios forem apenas nome, idade e telefone. O select dispensa required porque já nasce com uma opção válida. Confira também que todos os label usam for igual ao id do campo correspondente.",
"challenge": "Acrescente uma quarta etapa de revisão com uma lista de definição (dl) mostrando pares como “Aluno: —” e “Instrumento: —”, preparando o lugar onde, com JavaScript, os valores digitados serão exibidos antes do envio. Atualize a lista de etapas e o progress para quatro etapas.",
"common_error": "Usar div com título em negrito no lugar de fieldset e legend. Visualmente parece igual, mas o leitor de tela não anuncia o grupo ao entrar nos campos, e a pessoa perde o contexto de qual etapa está preenchendo. Para diagnosticar, navegue só com Tab e imagine ouvir apenas os rótulos: se não dá para saber a etapa, falta o agrupamento semântico. A correção é trocar a div por fieldset e o título por legend, que deve ser o primeiro filho do fieldset.",
"quiz": [
{"question": "Qual elemento nomeia um grupo de campos dentro de um fieldset?", "answer": "O legend.", "explanation": "O legend é o título do grupo e é anunciado junto dos campos por leitores de tela; ele deve ser o primeiro filho do fieldset."},
{"question": "Para que serve aria-current=\"step\" na lista de etapas?", "answer": "Indicar qual etapa é a atual.", "explanation": "Ele comunica programaticamente a posição no fluxo, algo que a cor ou o negrito sozinhos não transmitem a tecnologias assistivas."},
{"question": "Por que um botão “Continuar” entre etapas não deve ser type=\"submit\"?", "answer": "Porque ele enviaria o formulário antes do fim.", "explanation": "Botões de navegação entre etapas usam type=\"button\"; só o botão final, de confirmação, envia os dados."},
],
"summary": "Formulários longos ficam mais leves quando divididos em etapas com assunto claro, agrupadas em fieldset com legend. A lista de etapas com aria-current e o progress mostram onde a pessoa está, enquanto autocomplete e poucos campos obrigatórios reduzem o esforço. Uma etapa final de revisão fecha o fluxo com segurança.",
"next_bridge": "Na próxima aula, você vai lidar com um campo especial desses formulários: o upload de arquivos, com input file, accept e os cuidados de envio.",
},
{
"number": 77,
"title": "Upload de arquivos: input file",
"objective": "Você vai criar campos de envio de arquivos com input type=\"file\", limitando tipos com accept e permitindo vários arquivos com multiple. Também vai entender por que o formulário precisa de enctype=\"multipart/form-data\" para o arquivo realmente viajar.",
"explanation": [
"O campo de upload nasce com input type=\"file\": o navegador desenha um botão de escolher arquivo e mostra o nome do que foi selecionado. Por segurança, nenhum site pode preencher esse campo sozinho nem ler o caminho completo do arquivo no computador da pessoa; só ela escolhe o que enviar. Isso significa que o valor inicial é sempre vazio e que atributos como value não funcionam aqui. No celular, o mesmo campo pode abrir a galeria ou a câmera, o que torna o upload uma ponte natural entre a página e o aparelho.",
"O atributo accept orienta quais tipos de arquivo são esperados, usando extensões como .pdf ou tipos como image/* e application/pdf. Ele filtra a janela de escolha e evita envios errados, mas não é uma garantia: a pessoa pode forçar outro arquivo, então o servidor precisa conferir o tipo de verdade. Já o atributo multiple permite selecionar vários arquivos de uma vez, e o capture, em aparelhos móveis, pode sugerir abrir a câmera diretamente, por exemplo capture=\"environment\" para a câmera traseira. Use capture com cautela, pois ele pode impedir a escolha de um arquivo já existente.",
"O detalhe que mais quebra uploads de iniciantes é o enctype do form. Sem enctype=\"multipart/form-data\", o formulário envia apenas o nome do arquivo como texto, e o conteúdo se perde. Com multipart, cada campo viaja em uma parte separada da requisição, incluindo os bytes do arquivo. O método também precisa ser post, porque arquivos não cabem numa URL de get. Quando o upload “não chega” ao servidor, esses dois atributos são os primeiros suspeitos a verificar no código.",
"Por fim, um bom campo de upload explica antes o que aceita: formato, tamanho máximo e quantidade, em texto ligado ao campo com aria-describedby. Depois da escolha, mostrar o nome e o tamanho do arquivo selecionado dá confiança de que foi o arquivo certo; isso pede um pouco de JavaScript, mas a estrutura com uma área de retorno já pode ficar pronta no HTML. E lembre: enviar arquivo é pedir confiança, então diga para que ele será usado, como “usaremos seu currículo apenas para esta vaga”.",
],
"code": """<form action="/candidatura" method="post" enctype="multipart/form-data">
  <label for="nome">Nome completo *</label>
  <input id="nome" name="nome" autocomplete="name" required>

  <label for="curriculo">Currículo em PDF *</label>
  <input id="curriculo" name="curriculo" type="file"
         accept=".pdf,application/pdf" required
         aria-describedby="ajuda-curriculo">
  <p id="ajuda-curriculo">Arquivo PDF de até 5 MB. Usado apenas para esta vaga.</p>

  <button type="submit">Enviar candidatura</button>
</form>""",
"code_explanation": [
"`enctype=\"multipart/form-data\"` — faz o conteúdo do arquivo viajar de verdade, e não só o nome dele.",
"`method=\"post\"` — obrigatório para uploads, pois os dados vão no corpo da requisição.",
"`<input type=\"file\">` — cria o botão de escolher arquivo desenhado pelo navegador.",
"`accept=\".pdf,application/pdf\"` — filtra a janela de escolha para mostrar PDFs, reduzindo envios por engano.",
"`aria-describedby=\"ajuda-curriculo\"` — liga o texto de ajuda ao campo, para ser lido junto do rótulo.",
"`required` — impede o envio sem arquivo, com a mensagem padrão do navegador.",
],
"example2_title": "Aplicando numa gráfica que recebe artes para impressão",
"example2_context": "Uma gráfica rápida recebe os arquivos de arte dos clientes pelo site: podem ser vários arquivos de imagem ou PDF de uma vez. O formulário precisa deixar isso claro e aceitar múltiplos arquivos sem obrigar envios repetidos.",
"code2": """<form action="/pedido-impressao" method="post" enctype="multipart/form-data">
  <label for="artes">Arquivos da arte (PDF, PNG ou JPG)</label>
  <input id="artes" name="artes" type="file" multiple
         accept=".pdf,.png,.jpg,.jpeg,image/png,image/jpeg"
         aria-describedby="ajuda-artes">
  <p id="ajuda-artes">Você pode selecionar vários arquivos de uma vez,
     segurando Ctrl (ou Cmd no Mac) ao clicar.</p>

  <label for="obs">Observações do pedido</label>
  <textarea id="obs" name="obs" rows="3"></textarea>

  <button type="submit">Enviar para impressão</button>
</form>""",
"example2_explanation": "O multiple muda o comportamento da janela de escolha, permitindo selecionar vários arquivos, e o texto de ajuda ensina o atalho de seleção, que muita gente desconhece. O accept mistura extensões e tipos MIME para funcionar bem em sistemas diferentes. Como o campo não é required, o cliente pode enviar só as observações e mandar a arte depois, uma decisão de negócio refletida na marcação.",
"hands_on": [
"Crie upload.html com o primeiro exemplo e abra no navegador.",
"Clique no campo de arquivo e observe que a janela já filtra para PDFs; tente localizar um arquivo de outro tipo.",
"Selecione um PDF qualquer e veja o nome aparecer ao lado do botão.",
"Tente enviar sem escolher arquivo e leia a mensagem de validação do navegador.",
"Remova o enctype do form, salve e pense: o que o servidor receberia nesse caso? Depois restaure o atributo.",
"Adicione um segundo campo de foto com accept=\"image/*\" e capture=\"environment\" e, se puder, teste a página no celular.",
],
"exercise": "Crie um formulário de inscrição em um concurso de fotografia com nome do participante, e-mail e envio de até três fotos usando um único campo multiple com accept apenas para imagens. Inclua texto de ajuda com formato e tamanho máximo, enctype correto e botão de envio. O campo de fotos deve ser obrigatório.",
"solution_code": """<form action="/concurso" method="post" enctype="multipart/form-data">
  <label for="participante">Nome do participante *</label>
  <input id="participante" name="participante" autocomplete="name" required>

  <label for="email">E-mail *</label>
  <input id="email" name="email" type="email" autocomplete="email" required>

  <label for="fotos">Suas fotos (até 3) *</label>
  <input id="fotos" name="fotos" type="file" multiple required
         accept="image/jpeg,image/png"
         aria-describedby="ajuda-fotos">
  <p id="ajuda-fotos">Formatos JPG ou PNG, até 10 MB por foto.
     Selecione até três arquivos de uma vez.</p>

  <button type="submit">Enviar inscrição</button>
</form>""",
"solution_explanation": "Confira os pontos-chave: method post, enctype multipart, multiple no campo de fotos, accept restrito a imagens e ajuda ligada por aria-describedby. O limite de três fotos e de tamanho é apenas comunicado no texto; impor esse limite de verdade exige JavaScript ou conferência no servidor, e reconhecer esse limite do HTML faz parte do acerto.",
"challenge": "Acrescente uma área de retorno abaixo do campo de fotos: uma lista vazia com id=\"lista-fotos\" e um parágrafo aria-live=\"polite\" anunciando quantos arquivos foram escolhidos. Mesmo sem JavaScript ainda, deixe a estrutura pronta e comente no código onde a lista será preenchida.",
"common_error": "Esquecer o enctype=\"multipart/form-data\". O formulário parece funcionar, o envio acontece, mas o servidor recebe só o nome do arquivo como texto e nenhum conteúdo. Para diagnosticar, inspecione o form: se houver input type=\"file\" e o enctype estiver ausente ou diferente de multipart/form-data, achou o problema. A correção é adicionar o atributo ao form e garantir method=\"post\".",
"quiz": [
{"question": "O que acontece se o form de upload não tiver enctype=\"multipart/form-data\"?", "answer": "Só o nome do arquivo é enviado, sem o conteúdo.", "explanation": "Sem multipart, os campos viajam como texto comum; os bytes do arquivo ficam de fora da requisição."},
{"question": "O atributo accept garante que só arquivos daquele tipo serão enviados?", "answer": "Não, ele apenas filtra a janela de escolha.", "explanation": "A pessoa pode contornar o filtro; a conferência definitiva do tipo e do tamanho é responsabilidade do servidor."},
{"question": "Para que serve o atributo multiple num input file?", "answer": "Permitir selecionar vários arquivos de uma vez.", "explanation": "Sem multiple, cada envio carrega um único arquivo; com ele, a janela de escolha aceita seleção múltipla."},
],
"summary": "O input type=\"file\" cria o campo de upload, accept orienta os tipos esperados, multiple permite vários arquivos e capture pode sugerir a câmera no celular. Nada disso funciona sem method=\"post\" e enctype=\"multipart/form-data\" no form. Instruções claras de formato e tamanho, ligadas com aria-describedby, completam um upload confiável.",
"next_bridge": "Na próxima aula, o formulário passa a responder na hora: você vai usar o elemento output para mostrar resultados de cálculos enquanto a pessoa digita.",
},
{
"number": 78,
"title": "Saída de cálculos: output e formulários interativos",
"objective": "Você vai usar o elemento output para exibir resultados calculados a partir dos campos do formulário, ligando entradas e saída com o atributo for. Ao final, saberá montar calculadoras simples que reagem enquanto a pessoa digita.",
"explanation": [
"Nem todo formulário serve só para enviar dados: muitos calculam algo na hora, como o total de um pedido, a média de notas ou o valor de uma parcela. Para o resultado desse cálculo, o HTML tem um elemento próprio, o output. Diferente de um parágrafo comum, o output declara semanticamente “este valor foi produzido a partir daqueles campos”, e o atributo for lista os ids dos campos que participam do cálculo. Essa relação explícita ajuda tecnologias assistivas e deixa o código mais fácil de entender meses depois.",
"O cálculo em si pode ser feito com um pequeno script no atributo oninput do form, que dispara a cada alteração em qualquer campo interno. É uma das poucas situações em que um JavaScript inline, curto e legível, é aceitável para aprender o conceito; em projetos maiores, o script vai para um arquivo separado. Dentro do oninput, os campos são acessados pelos seus nomes, como quantidade.value, e o resultado é escrito em resultado.value. Converter textos para número com Number() evita surpresas, porque valores de campos nascem como texto.",
"Combinar input type=\"range\" com output é um clássico: a pessoa arrasta um controle deslizante e vê o número mudar ao lado. O problema é que o range sozinho não mostra o valor atual, então o output funciona como seu mostrador. Nesse caso, o output também pode ser ligado ao range pelo for, e um rótulo continua necessário para dizer o que aquele controle significa. Sempre que possível, ofereça também um campo numérico equivalente, pois arrastar com precisão é difícil para muita gente.",
"Cuidados de acessibilidade: o output já tem papel de status em muitos navegadores, o que pode fazer leitores de tela anunciarem mudanças; anúncios a cada tecla podem virar ruído, então em calculadoras complexas vale atualizar o resultado em momentos-chave ou deixar a pessoa pedir o cálculo com um botão. Também formate o resultado de forma legível, com unidade e casas decimais coerentes, em vez de despejar um número cru como 1234.5678. Resultado bem apresentado é metade da utilidade de um formulário interativo.",
],
"code": """<form oninput="total.value = (Number(preco.value) * Number(quantidade.value)).toFixed(2)">
  <label for="preco">Preço unitário (R$)</label>
  <input id="preco" name="preco" type="number" min="0" step="0.01" value="25">

  <label for="quantidade">Quantidade</label>
  <input id="quantidade" name="quantidade" type="number" min="1" value="2">

  <p>Total: R$
    <output name="total" for="preco quantidade">50.00</output>
  </p>
</form>""",
"code_explanation": [
"`oninput` no `<form>` — recalcula a cada digitação em qualquer campo interno, sem botão.",
"`Number(preco.value)` — converte o texto do campo em número antes de multiplicar.",
"`.toFixed(2)` — formata o total com duas casas decimais, como dinheiro pede.",
"`<output name=\"total\" for=\"preco quantidade\">` — declara que o resultado vem dos campos preco e quantidade.",
"`50.00` como conteúdo inicial — mostra um valor coerente antes de qualquer interação, mesmo se o script falhar.",
"`step=\"0.01\"` no preço — permite centavos ao usar as setinhas do campo numérico.",
],
"example2_title": "Aplicando numa calculadora de desconto de uma loja de roupas",
"example2_context": "Durante uma liquidação, a vendedora precisa saber o preço final conforme o desconto escolhido. Um controle deslizante de 0 a 50% com mostrador ao lado torna a conversa com o cliente rápida e visual.",
"code2": """<form oninput="final.value = (Number(valor.value) * (1 - Number(desconto.value) / 100)).toFixed(2);
               mostrador.value = desconto.value + '%'">
  <label for="valor">Preço da peça (R$)</label>
  <input id="valor" name="valor" type="number" min="0" step="0.01" value="200">

  <label for="desconto">Desconto</label>
  <input id="desconto" name="desconto" type="range" min="0" max="50" value="10">
  <output name="mostrador" for="desconto">10%</output>

  <p>Preço final: R$ <output name="final" for="valor desconto">180.00</output></p>
</form>""",
"example2_explanation": "Aqui há dois outputs com papéis diferentes: o mostrador exibe o percentual do range, que sozinho não mostraria número algum, e o final apresenta o preço calculado. O oninput atualiza os dois de uma vez, separados por ponto e vírgula. Repare que o desconto entra no cálculo dividido por 100, convertendo percentual em fração antes de aplicar ao preço.",
"hands_on": [
"Crie calculadora.html com o primeiro exemplo e abra no navegador.",
"Altere a quantidade para 3 e confirme que o total muda para 75.00 sem recarregar a página.",
"Apague o preço e observe o que acontece com o total; depois digite um novo valor.",
"Troque o toFixed(2) por toFixed(0) e veja o total perder os centavos; restaure em seguida.",
"Monte o segundo exemplo em outro arquivo e arraste o controle de desconto observando os dois outputs.",
"Adicione um campo de frete ao primeiro exemplo e inclua o valor dele na soma e no atributo for do output.",
],
"exercise": "Crie uma calculadora de média escolar com três campos numéricos de notas (0 a 10, aceitando uma casa decimal) e um output que mostre a média com uma casa decimal, atualizando ao digitar. Inclua rótulos claros, valor inicial coerente no output e o atributo for listando os três campos.",
"solution_code": """<form oninput="media.value = ((Number(n1.value) + Number(n2.value) + Number(n3.value)) / 3).toFixed(1)">
  <label for="n1">Nota 1</label>
  <input id="n1" name="n1" type="number" min="0" max="10" step="0.1" value="7">
  <label for="n2">Nota 2</label>
  <input id="n2" name="n2" type="number" min="0" max="10" step="0.1" value="8">
  <label for="n3">Nota 3</label>
  <input id="n3" name="n3" type="number" min="0" max="10" step="0.1" value="9">
  <p>Média: <output name="media" for="n1 n2 n3">8.0</output></p>
</form>""",
"solution_explanation": "A média soma as três notas convertidas com Number(), divide por três e formata com toFixed(1). Os parênteses em volta da soma são essenciais: sem eles, só a última nota seria dividida. O valor inicial 8.0 corresponde às notas 7, 8 e 9 já preenchidas, mantendo a página coerente antes de qualquer digitação.",
"challenge": "Transforme a calculadora de média para mostrar também, num segundo output, a situação do aluno: use uma expressão condicional no oninput para exibir “Aprovado” se a média for maior ou igual a 6 e “Recuperação” caso contrário. Dica: compare o valor calculado, não o texto formatado.",
"common_error": "Somar os valores sem converter com Number(): como os campos entregam texto, \"7\" + \"8\" vira \"78\" em vez de 15, e a média sai absurda. O sintoma clássico é o resultado crescer colando dígitos. A correção é envolver cada campo em Number() antes de somar; na multiplicação o JavaScript converte sozinho, por isso o erro aparece justamente nas somas.",
"quiz": [
{"question": "Para que serve o atributo for do elemento output?", "answer": "Listar os ids dos campos que geram aquele resultado.", "explanation": "Ele declara a relação entre entradas e saída, dando significado ao valor calculado para pessoas e tecnologias assistivas."},
{"question": "Por que converter os valores com Number() antes de somar?", "answer": "Porque campos entregam texto, e texto somado concatena.", "explanation": "Sem conversão, \"7\" + \"8\" produz \"78\"; com Number(), a soma é aritmética de verdade."},
{"question": "Qual é a vantagem de colocar oninput no form em vez de em cada campo?", "answer": "Um único lugar recalcula quando qualquer campo muda.", "explanation": "O evento de digitação borbulha dos campos até o form, então um só oninput cobre todos os participantes do cálculo."},
],
"summary": "O output exibe resultados calculados e declara sua origem com o atributo for. Um oninput curto no form recalcula ao digitar, desde que os valores sejam convertidos com Number() e formatados com toFixed(). Combinado ao range, o output vira o mostrador que o controle deslizante não tem.",
"next_bridge": "Na próxima aula, você vai conhecer o elemento search, a forma semântica moderna de marcar a área de busca de um site.",
},
{
"number": 79,
"title": "Busca no site: o elemento search",
"objective": "Você vai marcar a área de busca com o elemento search e um formulário com input type=\"search\". Ao final, saberá por que essa combinação dispensa roles manuais e como rotular a busca para todo mundo.",
"explanation": [
"Quase todo site tem uma caixinha de busca, mas por muito tempo ela foi marcada como uma div qualquer com um formulário dentro, e quem usa leitor de tela precisava caçar o campo no meio da página. O elemento search, incorporado ao HTML mais recentemente, resolve isso: ele delimita a região de busca e já carrega implicitamente o papel de landmark de busca, permitindo pular direto para ela pela navegação por regiões. É o mesmo espírito de header, nav e main, aplicado a um componente específico e muito comum.",
"Dentro do search vai um form comum, com método get, porque buscar é uma consulta: os termos podem ir na URL, virar link compartilhável e voltar no histórico do navegador. O campo usa type=\"search\", que em alguns navegadores ganha um botãozinho de limpar o texto e no celular ajusta o teclado com uma tecla de buscar. O name do campo, geralmente q ou busca, é o nome do parâmetro que aparecerá na URL, como ?q=bolo+de+cenoura, e é ele que o servidor ou a página de resultados vai ler.",
"O rótulo continua indispensável: um placeholder como “Buscar...” some ao digitar e não substitui o label. Quando o desenho não comporta um rótulo visível, use um label visualmente escondido com CSS ou aria-label no campo, mas nunca deixe a busca sem nome acessível. O botão de envio também precisa de texto ou nome acessível claro, como “Buscar”, mesmo que visualmente seja só uma lupa. Ícone sem nome é um mistério para quem não enxerga o desenho.",
"Um site pode ter mais de uma busca: a geral do cabeçalho e outra dentro de uma página de catálogo, por exemplo. Nesse caso, cada elemento search deve ser distinguível, com aria-label próprio, como “Busca do site” e “Busca no catálogo”, para a pessoa saber em qual região entrou. Também vale oferecer sugestões com datalist para termos frequentes e, na página de resultados, repetir o termo buscado num título, confirmando o que foi procurado. Busca boa é aquela em que ninguém se pergunta se funcionou.",
],
"code": """<header>
  <p class="logo">Receitas da Vó Lúcia</p>
  <search>
    <form action="/resultados" method="get">
      <label for="busca">Buscar receita</label>
      <input id="busca" name="q" type="search"
             placeholder="Ex.: bolo de cenoura" autocomplete="off">
      <button type="submit">Buscar</button>
    </form>
  </search>
</header>""",
"code_explanation": [
"`<search>` — delimita a região de busca e já funciona como landmark, sem precisar de role manual.",
"`method=\"get\"` — a busca vira uma URL compartilhável, como /resultados?q=bolo.",
"`type=\"search\"` — campo especializado, com botão de limpar em alguns navegadores e teclado adequado no celular.",
"`<label for=\"busca\">` — nome acessível permanente; o placeholder é só uma dica de exemplo.",
"`name=\"q\"` — nome do parâmetro enviado na URL e lido pela página de resultados.",
"`<button type=\"submit\">Buscar</button>` — botão com texto claro, compreensível sem depender de ícone.",
],
"example2_title": "Aplicando numa livraria com busca e sugestões",
"example2_context": "Uma livraria percebe que os clientes buscam sempre os mesmos títulos e autores. Ela adiciona sugestões com datalist para acelerar a digitação e um segundo campo de busca restrito ao catálogo de usados, cada um com seu nome próprio.",
"code2": """<search aria-label="Busca no catálogo">
  <form action="/catalogo" method="get">
    <label for="termo">Buscar por título ou autor</label>
    <input id="termo" name="termo" type="search" list="sugestoes">
    <datalist id="sugestoes">
      <option value="Dom Casmurro"></option>
      <option value="Machado de Assis"></option>
      <option value="Clarice Lispector"></option>
      <option value="Grande Sertão: Veredas"></option>
    </datalist>
    <button type="submit">Buscar no catálogo</button>
  </form>
</search>""",
"example2_explanation": "O aria-label no search diferencia esta busca de uma eventual busca geral do cabeçalho quando a pessoa navega por landmarks. O datalist oferece sugestões sem impedir termos livres: a pessoa pode aceitar uma sugestão ou digitar qualquer outra coisa. O botão repete o destino, “Buscar no catálogo”, reforçando onde a consulta será feita.",
"hands_on": [
"Crie busca.html com o primeiro exemplo e abra no navegador.",
"Digite um termo, envie e observe a URL gerada com o parâmetro q.",
"Clique no rótulo “Buscar receita” e confirme que o foco vai para o campo.",
"Teste no celular ou no modo responsivo do navegador e repare na tecla de busca do teclado virtual.",
"Adicione o datalist do segundo exemplo ao seu campo e digite as primeiras letras de uma sugestão.",
"Inspecione o elemento search nas ferramentas do desenvolvedor e procure o papel de landmark na árvore de acessibilidade.",
],
"exercise": "Monte o cabeçalho de um site de notícias com nome do jornal, navegação principal com três links e uma área de busca usando search, form get, label visível, input type=\"search\" com name=\"q\" e botão “Buscar”. A busca deve ficar fora do nav, como região própria do cabeçalho.",
"solution_code": """<header>
  <p class="logo">Jornal da Cidade</p>
  <nav aria-label="Seções do jornal">
    <ul>
      <li><a href="/cidade">Cidade</a></li>
      <li><a href="/esporte">Esporte</a></li>
      <li><a href="/cultura">Cultura</a></li>
    </ul>
  </nav>
  <search>
    <form action="/buscar" method="get">
      <label for="q">Buscar notícias</label>
      <input id="q" name="q" type="search" placeholder="Ex.: feira livre">
      <button type="submit">Buscar</button>
    </form>
  </search>
</header>""",
"solution_explanation": "O cabeçalho reúne três regiões distintas: a marca, a navegação com aria-label e a busca marcada com search. Cada uma pode ser alcançada diretamente por quem navega por landmarks. O formulário usa get e o parâmetro q, padrão reconhecível para páginas de resultados, e o label permanece visível mesmo com o placeholder presente.",
"challenge": "Adicione uma segunda busca na página, dentro de um aside de arquivo de notícias antigas, com aria-label=\"Busca no arquivo\" no search e botão “Buscar no arquivo”. Depois, liste mentalmente os landmarks da página e confira se cada busca se distingue pelo nome.",
"common_error": "Colocar role=\"search\" num form e, ao mesmo tempo, envolver tudo no elemento search, duplicando o landmark. O search já tem esse papel implicitamente; o role manual só era necessário antes de o elemento existir. Para diagnosticar, procure no código por role=\"search\": se ele estiver dentro de um search, remova o role e fique com a marcação nativa, mais simples e igualmente acessível.",
"quiz": [
{"question": "O que o elemento search oferece automaticamente?", "answer": "Um landmark de busca para navegação por regiões.", "explanation": "Ele já nasce com o papel de busca, dispensando role=\"search\" manual e permitindo pular direto para a área."},
{"question": "Por que o formulário de busca usa method=\"get\"?", "answer": "Porque a consulta pode ir na URL e ser compartilhada.", "explanation": "Buscas são consultas sem efeito colateral; a URL com o termo pode ser salva, compartilhada e revisitada pelo histórico."},
{"question": "O placeholder pode substituir o label do campo de busca?", "answer": "Não.", "explanation": "O placeholder some ao digitar e nem sempre é anunciado; o campo precisa de label ou nome acessível permanente."},
],
"summary": "O elemento search marca a região de busca como landmark nativo, sem roles manuais. Dentro dele, um form get com input type=\"search\", label de verdade e botão nomeado forma a busca completa. Havendo mais de uma busca na página, aria-labels distintos diferenciam cada região.",
"next_bridge": "Na próxima aula, saímos dos formulários para os títulos: você vai agrupar título e subtítulo com o elemento hgroup sem bagunçar a hierarquia.",
},
{
"number": 80,
"title": "Agrupando títulos: hgroup e subtítulos",
"objective": "Você vai usar o elemento hgroup para unir um título ao seu subtítulo ou linha de apoio sem criar cabeçalhos falsos. Ao final, saberá quando o subtítulo é um parágrafo e como manter a hierarquia de títulos limpa.",
"explanation": [
"Artigos, páginas de produto e chamadas de notícia vivem de um par clássico: título forte e, logo abaixo, uma frase de apoio que resume ou provoca. O erro comum é marcar essa frase como h2, só porque ela é grande ou está perto do título. Isso polui a hierarquia: quem navega por títulos com leitor de tela passa a ouvir subtítulos como se fossem seções novas, e o esboço do documento vira uma lista confusa de frases soltas. Tamanho de fonte não define nível de título; função no documento, sim.",
"O elemento hgroup foi criado exatamente para esse par. Dentro dele, vai um único cabeçalho, de h1 a h6, acompanhado de um ou mais parágrafos com o subtítulo, a linha fina ou metadados curtos de apresentação. Para o esboço do documento, o grupo conta como um título só, o do cabeçalho interno. Os parágrafos continuam sendo texto comum, lidos na sequência natural da página. É uma forma de dizer, na marcação, “estas linhas apresentam a mesma seção”.",
"O hgroup também serve para o padrão inverso, comum em sites de notícias e blogs: uma etiqueta curta acima do título, como o nome da editoria ou uma frase de contexto, seguida do título principal. Nesse caso, o parágrafo vem antes do cabeçalho dentro do grupo. O que o hgroup não deve conter é qualquer outro conteúdo: nada de imagens, listas ou vários cabeçalhos. Se o bloco tem mais do que título e linhas de apoio, provavelmente é um header de seção, e não um hgroup.",
"Vale comparar com as alternativas. Sem hgroup, um h1 seguido de um p com classe subtitulo também é HTML válido e acessível; o hgroup acrescenta a relação explícita entre as linhas, útil para estilos e para o futuro da semântica. O que não se deve fazer é usar dois cabeçalhos seguidos para título e subtítulo, nem transformar o subtítulo em h2 só para aproveitar o estilo padrão. Hierarquia limpa é um presente para quem navega por títulos, para mecanismos de busca e para você mesmo ao revisar a página.",
],
"code": """<article>
  <hgroup>
    <h1>Feira livre volta à praça central</h1>
    <p>Depois de dois anos de reforma, os feirantes retomam
       o ponto tradicional aos sábados de manhã.</p>
  </hgroup>
  <p>A prefeitura confirmou nesta segunda-feira que a feira...</p>
</article>""",
"code_explanation": [
"`<hgroup>` — agrupa título e linha de apoio como uma unidade de apresentação.",
"`<h1>` único dentro do grupo — é ele que entra no esboço do documento como título do artigo.",
"`<p>` do subtítulo — frase de apoio marcada como parágrafo, não como cabeçalho falso.",
"`<article>` em volta — o grupo apresenta este conteúdo independente, e não a página inteira.",
"O parágrafo seguinte, fora do hgroup — já é o corpo do texto, separado da apresentação.",
],
"example2_title": "Aplicando numa página de curso com etiqueta e subtítulo",
"example2_context": "A página de um curso de fotografia quer mostrar a categoria acima do título e uma frase de promessa abaixo. Com hgroup, as três linhas formam uma unidade sem inventar títulos extras na hierarquia.",
"code2": """<section>
  <hgroup>
    <p class="etiqueta">Curso de fotografia</p>
    <h2>Fotografia com o celular</h2>
    <p>Do automático ao manual: composição, luz e edição
       em quatro semanas, sem equipamento caro.</p>
  </hgroup>
  <p>Neste curso você aprende a enxergar a cena antes de tocar no botão...</p>
</section>""",
"example2_explanation": "A etiqueta antes do h2 e a promessa depois dele são parágrafos de apresentação, e o único cabeçalho do grupo é o nome do curso. Se a etiqueta virasse h3 e a promessa outro h3, a navegação por títulos mostraria três “seções” onde existe uma só. Com o hgroup, o esboço registra apenas “Fotografia com o celular”, exatamente o que interessa.",
"hands_on": [
"Crie hgroup.html com o primeiro exemplo e abra no navegador.",
"Observe que, sem CSS, o subtítulo aparece como parágrafo comum abaixo do título.",
"Use a extensão ou o painel de acessibilidade do navegador para listar os títulos da página e confirme que só o h1 aparece.",
"Troque temporariamente o p do subtítulo por h2, recarregue e veja a lista de títulos ganhar um item indevido; desfaça a troca.",
"Monte o segundo exemplo e estilize a etiqueta com letras maiúsculas via CSS para sentir o papel visual de cada linha.",
"Adicione um hgroup ao topo de uma página sua antiga que tenha título e frase de apoio soltos.",
],
"exercise": "Crie a abertura de uma página de receita com hgroup contendo etiqueta “Receitas rápidas”, título h1 “Bolo de cenoura com cobertura” e subtítulo em parágrafo prometendo o tempo de preparo. Depois do grupo, escreva um parágrafo de introdução e um h2 “Ingredientes” com uma lista de três itens, mantendo a hierarquia correta.",
"solution_code": """<article>
  <hgroup>
    <p class="etiqueta">Receitas rápidas</p>
    <h1>Bolo de cenoura com cobertura</h1>
    <p>Fofinho, com cobertura de chocolate, pronto em 40 minutos.</p>
  </hgroup>
  <p>Este é o bolo que salva o café da tarde...</p>
  <h2>Ingredientes</h2>
  <ul>
    <li>3 cenouras médias</li>
    <li>2 xícaras de açúcar</li>
    <li>2 e meia xícaras de farinha de trigo</li>
  </ul>
</article>""",
"solution_explanation": "O grupo reúne etiqueta, título e promessa com um único h1, e o próximo cabeçalho da página é o h2 de ingredientes, uma seção de verdade. Se o subtítulo fosse marcado como h2, ele apareceria no esboço como se fosse uma seção irmã de “Ingredientes”, o que não é. A hierarquia final conta a história certa da página.",
"challenge": "Reescreva a abertura de uma página de produto usando hgroup com o nome do produto em h1 e, no parágrafo de apoio, preço e condição de pagamento. Depois reflita: o preço é linha de apresentação ou informação que merece lugar próprio no corpo? Justifique sua escolha num comentário no código.",
"common_error": "Marcar o subtítulo como h2 apenas para ele ficar grande e em negrito. O visual se resolve com CSS sobre um parágrafo; o h2 falso entra no esboço do documento e confunde quem navega por títulos. Para diagnosticar, liste os títulos da página: se algum item da lista é uma frase de apoio e não uma seção, ele está marcado errado. A correção é trocar o cabeçalho por p dentro de um hgroup junto do título verdadeiro.",
"quiz": [
{"question": "O que pode existir dentro de um hgroup?", "answer": "Um único cabeçalho e parágrafos de apoio.", "explanation": "O grupo reúne título e subtítulo ou etiqueta; imagens, listas e outros cabeçalhos ficam de fora."},
{"question": "Por que o subtítulo não deve ser um h2?", "answer": "Porque ele não é uma seção do documento.", "explanation": "Cabeçalhos formam o esboço da página; frases de apoio marcadas como título poluem a navegação por títulos."},
{"question": "O hgroup é obrigatório para ter subtítulo?", "answer": "Não, um p após o título também é válido.", "explanation": "O hgroup torna a relação explícita, mas h1 seguido de parágrafo já é marcação correta e acessível."},
],
"summary": "O hgroup une título e linhas de apoio, como subtítulo e etiqueta, mantendo um único cabeçalho no esboço do documento. Subtítulo é parágrafo, não título disfarçado, e o tamanho visual se resolve com CSS. Hierarquia limpa ajuda leitores de tela, buscadores e a manutenção da página.",
"next_bridge": "Na próxima aula, você vai conhecer o elemento menu, o parente semântico das listas usado para comandos e ações.",
},
{
"number": 81,
"title": "Menus e listas de comandos: menu",
"objective": "Você vai usar o elemento menu para agrupar comandos e ações, entendendo a diferença entre menu, ul e nav. Ao final, saberá montar barras de ações semânticas com botões dentro de itens de lista.",
"explanation": [
"O HTML tem três elementos que muita gente confunde porque todos aparecem como listas de itens clicáveis. O nav guarda a navegação principal, com links para outras páginas ou seções. O ul é a lista comum, para qualquer enumeração sem ordem. E o menu é uma lista de comandos: ações que a pessoa pode executar ali mesmo, como salvar, compartilhar, imprimir ou excluir. A diferença não é visual, é de intenção, e ela orienta tanto quem lê o código quanto as tecnologias assistivas.",
"Na prática, o menu se comporta como uma lista: contém li, e dentro de cada li vai um button ou um link, conforme a ação. Se o item executa algo na própria página, como abrir um diálogo ou copiar um texto, o correto é button. Se ele leva para outro endereço, é link. Essa escolha, que você já conhece dos formulários, continua valendo dentro do menu. O menu apenas declara que aqueles itens formam um conjunto de comandos relacionados, como uma barra de ferramentas de um editor ou as ações de um cartão de produto.",
"Vale conhecer a história para não cair em armadilhas: o menu já teve uma proposta de menus de contexto abertos com o botão direito, que os navegadores abandonaram. Hoje, o uso consolidado é o de lista de comandos, com suporte equivalente ao de uma lista comum. Isso significa que trocar um ul de ações por menu não quebra nada visualmente, mas comunica melhor a função do bloco. Em compensação, não espere comportamento mágico: abrir e fechar painéis, mover o foco com setas e fechar com Esc continuam sendo trabalho de JavaScript e CSS.",
"Quando usar cada um? Links de navegação do site: nav com ul dentro, como você já faz. Ingredientes, características, etapas: ul ou ol. Ações sobre um item, como editar, duplicar e excluir: menu com botões. Misturar tudo num nav gigante, incluindo botões de ação, enfraquece o significado do landmark de navegação. Separar comandos de navegação deixa a página mais previsível para quem navega por regiões e por listas, e o código mais fácil de manter.",
],
"code": """<article>
  <h2>Relatório de vendas de novembro</h2>
  <p>Resumo mensal gerado pela equipe comercial.</p>
  <menu>
    <li><button type="button">Baixar PDF</button></li>
    <li><button type="button">Imprimir</button></li>
    <li><button type="button">Compartilhar</button></li>
    <li><a href="/relatorios/novembro/editar">Editar relatório</a></li>
  </menu>
</article>""",
"code_explanation": [
"`<menu>` — declara que os itens formam um conjunto de comandos sobre o relatório.",
"`<li>` em cada item — o menu é uma lista, então cada comando mora num item de lista.",
"`<button type=\"button\">` — baixar, imprimir e compartilhar são ações na página, não navegação.",
"`<a href=\"...\">Editar relatório</a>` — quando o item leva a outro endereço, continua sendo link, mesmo dentro do menu.",
"O menu fica dentro do `<article>` — as ações pertencem àquele conteúdo específico.",
],
"example2_title": "Aplicando nas ações de um cartão de tarefa",
"example2_context": "Num aplicativo de tarefas, cada cartão tem ações rápidas: concluir, adiar e excluir. Marcar esse conjunto como menu deixa claro que são comandos sobre a tarefa, e não links de navegação do aplicativo.",
"code2": """<li class="tarefa">
  <p>Enviar proposta para o cliente</p>
  <menu aria-label="Ações da tarefa Enviar proposta">
    <li><button type="button">Concluir</button></li>
    <li><button type="button">Adiar para amanhã</button></li>
    <li><button type="button">Excluir</button></li>
  </menu>
</li>""",
"example2_explanation": "O aria-label nomeia o menu com a tarefa correspondente, o que importa quando há vários cartões iguais na tela: quem navega por listas ouve a qual tarefa cada conjunto de ações pertence. Todos os itens são botões porque executam ações sem sair da página. Se “Excluir” abrisse uma página de confirmação, viraria link; se abre um diálogo ali mesmo, continua botão.",
"hands_on": [
"Crie menu.html com o primeiro exemplo e abra no navegador, observando que o menu se parece com uma lista comum.",
"Navegue com Tab pelos itens e confirme que botões e link recebem foco na ordem visual.",
"Troque o menu por ul, recarregue e note que nada muda visualmente; a diferença é semântica.",
"Adicione um item “Arquivar” ao menu, seguindo o mesmo padrão de li e button.",
"Monte três cartões de tarefa com o segundo exemplo, ajustando o aria-label de cada menu.",
"Inspecione a árvore de acessibilidade e veja como o menu é anunciado como lista de itens.",
],
"exercise": "Monte o bloco de ações de uma foto numa galeria: título da foto, imagem com texto alternativo e um menu com os comandos “Ampliar”, “Baixar original” e um link “Ver detalhes da foto”. Nomeie o menu com aria-label referente à foto e use button ou link conforme a natureza de cada item.",
"solution_code": """<figure>
  <img src="por-do-sol.jpg" alt="Pôr do sol sobre o rio, com céu laranja">
  <figcaption>Pôr do sol no rio — foto de Ana</figcaption>
</figure>
<menu aria-label="Ações da foto Pôr do sol no rio">
  <li><button type="button">Ampliar</button></li>
  <li><button type="button">Baixar original</button></li>
  <li><a href="/fotos/por-do-sol">Ver detalhes da foto</a></li>
</menu>""",
"solution_explanation": "Ampliar e baixar são ações executadas na página, por isso botões; ver detalhes leva a outra página, por isso link. O aria-label amarra o menu à foto específica, essencial numa galeria com dezenas de imagens. A figura com figcaption mantém a foto e sua legenda como unidade, separada do conjunto de comandos.",
"challenge": "Numa página com menu de ações e navegação principal, escreva os dois blocos lado a lado: nav com links das seções e menu com comandos da página. Depois, comente no código por que cada item ficou em seu bloco, citando a diferença entre navegar e executar.",
"common_error": "Usar nav para qualquer conjunto de itens clicáveis, incluindo botões de ação como excluir e compartilhar. O landmark de navegação passa a anunciar comandos como se fossem destinos, e quem pula para a navegação encontra ações inesperadas. Para diagnosticar, pergunte de cada item: ele leva a outro lugar ou faz algo aqui? Destinos vão para o nav; ações vão para um menu com botões.",
"quiz": [
{"question": "Qual é a diferença entre menu e ul?", "answer": "O menu é uma lista de comandos; o ul, uma lista comum.", "explanation": "Visualmente são parecidos, mas o menu declara que os itens são ações executáveis relacionadas."},
{"question": "Dentro de um menu, quando usar link em vez de botão?", "answer": "Quando o item leva a outro endereço.", "explanation": "Ações na própria página pedem button; navegação para outra página ou seção pede link, mesmo dentro do menu."},
{"question": "O elemento menu abre painéis e gerencia foco sozinho?", "answer": "Não.", "explanation": "Ele apenas marca semanticamente o conjunto de comandos; comportamento interativo continua sendo papel de CSS e JavaScript."},
],
"summary": "O menu agrupa comandos relacionados, como ações sobre um relatório, uma tarefa ou uma foto. Cada item vive num li, com button para ações e link para destinos. Separar menu de nav mantém a navegação limpa e a página previsível para todos.",
"next_bridge": "Na próxima aula, você vai preparar suas páginas para outros idiomas e direções de escrita, com dir, bdi e textos bidirecionais.",
},
{
"number": 82,
"title": "Internacionalização: dir e textos bidirecionais",
"objective": "Você vai declarar a direção de escrita com dir=\"rtl\" e isolar trechos em outros idiomas com bdi e bdo. Ao final, saberá exibir nomes e frases em árabe ou hebraico sem embaralhar a pontuação da frase em português.",
"explanation": [
"Nem todo idioma se escreve da esquerda para a direita. Árabe, hebraico, persa e urdu fluem da direita para a esquerda, e quando um trecho desses idiomas aparece dentro de uma frase em português, o navegador precisa decidir a ordem visual de cada pedaço. Esse mecanismo se chama algoritmo bidirecional, e ele acerta quase sempre, mas tropeça em pontos previsíveis: números, pontuação no fim da frase e nomes estrangeiros inseridos no meio de um texto podem parar no lugar errado, gerando frases visualmente embaralhadas.",
"O atributo dir declara a direção de um trecho: dir=\"ltr\" para esquerda-para-direita e dir=\"rtl\" para direita-para-esquerda. Ele pode ir no html, quando a página inteira é num idioma RTL, ou num elemento específico, como um blockquote com uma citação em árabe. Declarar a direção também afeta o alinhamento padrão e a ordem de elementos em linha, então é uma informação estrutural, não um enfeite. Junto do dir, declare o lang do trecho, para o leitor de tela trocar a pronúncia corretamente.",
"Para trechos curtos e imprevisíveis, como nomes de usuários vindos de um banco de dados, existe o elemento bdi, de isolamento bidirecional. Ele envolve o nome e impede que a direção dele vaze para o restante da frase: a pontuação e os números ao redor ficam onde deveriam. Já o bdo força uma direção específica, ignorando o algoritmo, e é raro no dia a dia; serve para casos especiais, como exibir um texto propositalmente invertido. Na dúvida entre os dois, quase sempre a resposta é bdi.",
"Pense em situações reais: uma lista de comentários com autores de vários países, uma página de produto com avaliações internacionais, um placar com nomes de atletas estrangeiros. Em todos esses casos, o conteúdo inserido é desconhecido na hora de escrever o HTML, e o bdi protege o layout da frase. Internacionalização não é só traduzir textos: é garantir que a página continue legível quando o mundo inteiro couber nela, com direções, idiomas e formatos diferentes convivendo na mesma tela.",
],
"code": """<p lang="pt-BR">Os comentários mais recentes:</p>
<ul>
  <li><bdi>سارة</bdi> comentou: adorei a receita, fiz ontem!</li>
  <li><bdi>Carlos</bdi> comentou: ficou ótimo com menos açúcar.</li>
  <li><bdi>דנה</bdi> comentou: obrigada por compartilhar.</li>
</ul>

<blockquote dir="rtl" lang="ar">
  <p>العلم في الصغر كالنقش على الحجر</p>
</blockquote>
<p>Provérbio árabe: aprender na juventude é como gravar na pedra.</p>""",
"code_explanation": [
"`<bdi>` em volta de cada nome — isola a direção do nome para não embaralhar o restante da frase.",
"`dir=\"rtl\"` no blockquote — declara que a citação se escreve da direita para a esquerda.",
"`lang=\"ar\"` junto do dir — informa o idioma para pronúncia correta em leitores de tela.",
"O texto em português fora do blockquote — a tradução fica no fluxo normal, sem herdar a direção da citação.",
"A lista mistura nomes em árabe, português e hebraico — cada item continua legível graças ao isolamento.",
],
"example2_title": "Aplicando numa página de resultados de corrida de rua",
"example2_context": "Uma corrida internacional publica o resultado com atletas de vários países. Sem isolamento, um nome em árabe seguido do tempo poderia exibir o número do lado errado da frase, confundindo a leitura do pódio.",
"code2": """<ol>
  <li><bdi>يوسف حسن</bdi> — 2h09min41s</li>
  <li><bdi>Marina Duarte</bdi> — 2h11min03s</li>
  <li><bdi>אורי לוי</bdi> — 2h12min57s</li>
</ol>
<p>Tempos oficiais da maratona, conferidos pela organização.</p>""",
"example2_explanation": "Cada nome está isolado com bdi, então o travessão e o tempo permanecem à direita do nome, na ordem esperada de leitura da lista em português. Sem o bdi, o algoritmo bidirecional poderia posicionar o número antes do nome árabe, quebrando o padrão visual das linhas. O custo é uma tag a mais por item; o ganho é uma lista consistente para qualquer origem de nome.",
"hands_on": [
"Crie bidi.html com o primeiro exemplo, salve em UTF-8 e abra no navegador.",
"Observe a citação em árabe alinhada à direita e a lista de comentários legível.",
"Remova os bdi da lista, recarregue e compare a posição da pontuação e dos textos.",
"Restaure os bdi e adicione um quarto comentário com um nome em hebraico inventado por você.",
"Troque o dir=\"rtl\" por dir=\"ltr\" na citação e veja o alinhamento mudar; depois volte ao original.",
"Adicione lang=\"he\" num nome em hebraico e reflita sobre como o leitor de tela usaria essa informação.",
],
"exercise": "Monte uma lista de três depoimentos de alunos de um curso de idiomas, com nomes em português, árabe e hebraico isolados com bdi, cada um seguido de uma frase curta em português. Inclua também uma citação em árabe com dir e lang corretos e sua tradução logo abaixo.",
"solution_code": """<ul>
  <li><bdi>Beatriz</bdi>: finalmente consigo conversar em viagem.</li>
  <li><bdi>ليلى</bdi>: as aulas ao vivo fazem toda a diferença.</li>
  <li><bdi>נועה</bdi>: o material é claro e direto.</li>
</ul>
<blockquote dir="rtl" lang="ar">
  <p>من جد وجد</p>
</blockquote>
<p>Provérbio árabe: quem se esforça, encontra.</p>""",
"solution_explanation": "Os nomes estão isolados com bdi, então os dois-pontos e as frases em português ficam na posição esperada. A citação declara dir=\"rtl\" e lang=\"ar\" juntos: direção para o layout e idioma para a pronúncia. A tradução fora do blockquote permanece no fluxo da página em português.",
"challenge": "Crie uma página inteira em árabe simulada: html com lang=\"ar\" dir=\"rtl\", um título, um parágrafo e um formulário simples com rótulo e botão. Observe como o alinhamento e a ordem dos elementos se invertem, e anote o que precisaria mudar no CSS para acompanhar essa direção.",
"common_error": "Colocar dir=\"rtl\" na página inteira só porque um trecho está em árabe. Isso inverte o layout todo, incluindo navegação e formulários em português. A direção deve ser declarada no menor trecho possível: no blockquote da citação ou no parágrafo estrangeiro. Para diagnosticar, se a página inteira espelhou por causa de uma frase, o dir está no elemento errado; desça-o até o trecho certo e use bdi para nomes soltos.",
"quiz": [
{"question": "Para que serve o elemento bdi?", "answer": "Isolar a direção de um trecho, como um nome estrangeiro.", "explanation": "Ele impede que a direção do trecho embaralhe pontuação e números da frase ao redor."},
{"question": "Quais atributos acompanham uma citação em árabe?", "answer": "dir=\"rtl\" e lang=\"ar\".", "explanation": "O dir cuida da direção de escrita e do alinhamento; o lang informa o idioma para pronúncia e ferramentas de tradução."},
{"question": "Quando o dir=\"rtl\" vai no elemento html?", "answer": "Quando a página inteira é num idioma da direita para a esquerda.", "explanation": "Para trechos isolados, o dir vai no elemento do trecho, sem inverter o restante da página."},
],
"summary": "O atributo dir declara a direção de escrita, o bdi isola nomes e trechos imprevisíveis e o bdo força uma direção em casos raros. Junto do lang, eles mantêm frases mistas legíveis e pronunciáveis. Internacionalização bem feita é invisível: a página simplesmente continua fazendo sentido.",
"next_bridge": "Na próxima aula, o foco muda para segurança: você vai proteger links e formulários com rel e autocomplete bem usados.",
},
{
"number": 83,
"title": "Segurança em links e formulários: rel e autocomplete",
"objective": "Você vai proteger links que abrem em nova aba com rel=\"noopener\" e orientar o preenchimento seguro com autocomplete. Ao final, saberá quais valores usar para senhas, cartões e dados pessoais sem expor quem navega.",
"explanation": [
"Links com target=\"_blank\" abrem uma nova aba, mas historicamente davam à página de destino um acesso perigoso à página de origem, por meio do objeto window.opener. Uma página maliciosa poderia trocar o conteúdo da aba original por uma imitação de banco, por exemplo, enquanto a pessoa olha para a aba nova. A proteção é o rel=\"noopener\", que corta essa ligação. Navegadores modernos já aplicam essa proteção por padrão em muitos casos, mas declarar o noopener explicitamente continua sendo a prática correta e funciona em qualquer navegador.",
"O rel também carrega outros significados úteis. O noreferrer, além de proteger, impede o envio do endereço da página de origem ao destino, algo desejável em links para sites externos sensíveis. Já o nofollow indica aos buscadores que aquele link não é um endosso, usado em comentários e conteúdo de usuários. E o ugc e o sponsored marcam, respectivamente, conteúdo gerado por usuários e links pagos. Escolher o rel certo é comunicar a natureza da relação com o destino, para navegadores e buscadores.",
"Nos formulários, o autocomplete é ao mesmo tempo conforto e segurança. Valores como name, email, tel e street-address dizem ao navegador e aos gerenciadores de senha o que cada campo significa, permitindo preencher com precisão e sem digitar dados sensíveis em qualquer lugar. Para senhas, a distinção importa: current-password é a senha existente, no login; new-password é a senha sendo criada, no cadastro, e sinaliza ao gerenciador para sugerir uma senha forte e salvá-la. Trocar esses valores quebra o fluxo de quem usa gerenciador, que é justamente quem se protege melhor.",
"Também há campos que não devem ser autocompletados nem salvos: códigos de uso único pedem autocomplete=\"one-time-code\", para o celular sugerir o código recebido por mensagem sem guardá-lo como senha. E desligar o autocomplete de tudo com autocomplete=\"off\" costuma piorar a segurança, porque empurra as pessoas para senhas fracas e reutilizadas, fáceis de digitar. A regra prática é rotular cada campo com seu significado real e deixar o navegador e o gerenciador fazerem o trabalho deles.",
],
"code": """<p>Veja a <a href="https://exemplo.org/guia" target="_blank" rel="noopener noreferrer">
  documentação completa</a> em uma nova aba.</p>

<form action="/entrar" method="post">
  <label for="email">E-mail</label>
  <input id="email" name="email" type="email" autocomplete="username" required>
  <label for="senha">Senha</label>
  <input id="senha" name="senha" type="password"
         autocomplete="current-password" required>
  <button type="submit">Entrar</button>
</form>""",
"code_explanation": [
"`target=\"_blank\"` — abre o destino numa nova aba, mantendo a página atual aberta.",
"`rel=\"noopener noreferrer\"` — corta o acesso da nova aba à origem e não envia o endereço de origem.",
"`autocomplete=\"username\"` no e-mail de login — identifica o campo como o nome de usuário da conta.",
"`autocomplete=\"current-password\"` — diz ao gerenciador que é a senha existente, para ele preencher a salva.",
"`type=\"password\"` — mascara a digitação, mas quem protege de verdade é a conexão segura e a senha forte.",
],
"example2_title": "Aplicando num cadastro com criação de senha",
"example2_context": "Numa tela de criar conta, a pessoa define uma senha nova. Marcar os campos corretamente faz o gerenciador sugerir uma senha forte, salvar com o usuário certo e preencher tudo nos próximos acessos.",
"code2": """<form action="/criar-conta" method="post">
  <label for="nome">Nome completo</label>
  <input id="nome" name="nome" autocomplete="name" required>
  <label for="novo-email">E-mail</label>
  <input id="novo-email" name="email" type="email" autocomplete="email" required>
  <label for="nova-senha">Crie uma senha</label>
  <input id="nova-senha" name="senha" type="password"
         autocomplete="new-password" minlength="10" required>
  <label for="codigo">Código enviado ao seu celular</label>
  <input id="codigo" name="codigo" inputmode="numeric"
         autocomplete="one-time-code">
  <button type="submit">Criar conta</button>
</form>""",
"example2_explanation": "O new-password é o sinal para o gerenciador propor uma senha forte e guardá-la associada ao e-mail do campo vizinho. O one-time-code permite ao celular sugerir o código recebido por mensagem sem tratá-lo como senha permanente. Cada campo declara seu significado, e é essa declaração que torna o preenchimento automático preciso e seguro.",
"hands_on": [
"Crie seguranca.html com o primeiro exemplo e abra no navegador.",
"Clique no link e confirme que ele abre em nova aba sem fechar a página atual.",
"Remova o rel, salve e reflita sobre o que a página de destino poderia fazer com a aba de origem.",
"Monte o formulário de cadastro do segundo exemplo e observe, se usar gerenciador de senhas, a sugestão de senha forte.",
"Troque new-password por current-password e note como o comportamento do gerenciador muda; restaure depois.",
"Adicione um link externo de comentário de usuário com rel=\"ugc nofollow noopener\" e justifique cada valor num comentário.",
],
"exercise": "Monte uma tela de login e um link de ajuda externa: o link abre em nova aba com a proteção completa de rel; o formulário tem campo de usuário com autocomplete adequado, senha atual corretamente marcada e um campo opcional de código de verificação com one-time-code. Todos os campos com label ligado por for e id.",
"solution_code": """<p>Precisa de ajuda? Consulte o
  <a href="https://exemplo.org/ajuda" target="_blank" rel="noopener noreferrer">
  guia de acesso</a>.</p>
<form action="/entrar" method="post">
  <label for="usuario">Usuário ou e-mail</label>
  <input id="usuario" name="usuario" autocomplete="username" required>
  <label for="senha-atual">Senha</label>
  <input id="senha-atual" name="senha" type="password"
         autocomplete="current-password" required>
  <label for="verificacao">Código de verificação (se pedido)</label>
  <input id="verificacao" name="verificacao" inputmode="numeric"
         autocomplete="one-time-code">
  <button type="submit">Entrar</button>
</form>""",
"solution_explanation": "O link combina target=\"_blank\" com noopener e noreferrer, a dupla de proteção padrão para destinos externos. No formulário, username e current-password permitem ao gerenciador preencher o login salvo, enquanto one-time-code trata o código temporário sem confundi-lo com senha. Nenhum campo usa autocomplete=\"off\", preservando o fluxo seguro de quem usa gerenciador.",
"challenge": "Crie um formulário de pagamento apenas estrutural, com campos de número do cartão, validade e código de segurança marcados com cc-number, cc-exp e cc-csc. Pesquise por que, num site real, esses dados não devem passar pelo seu servidor e anote a conclusão em comentário no código.",
"common_error": "Desligar o autocomplete em formulários de login e cadastro achando que isso aumenta a segurança. Na prática, impede gerenciadores de preencher e salvar senhas fortes, empurrando as pessoas para senhas curtas e repetidas. Para diagnosticar, procure autocomplete=\"off\" em campos de usuário e senha: quase sempre é o erro. A correção é declarar os significados certos, username, current-password e new-password, e deixar a ferramenta de segurança trabalhar.",
"quiz": [
{"question": "O que o rel=\"noopener\" protege num link com target=\"_blank\"?", "answer": "Impede a nova aba de acessar e alterar a página de origem.", "explanation": "Ele corta a referência window.opener, fechando o caminho para trocar o conteúdo da aba original."},
{"question": "Qual a diferença entre current-password e new-password?", "answer": "Um é a senha existente do login; o outro, a senha sendo criada.", "explanation": "Com new-password, o gerenciador sugere senha forte e salva; com current-password, ele preenche a já guardada."},
{"question": "Por que autocomplete=\"off\" em login costuma piorar a segurança?", "answer": "Porque bloqueia gerenciadores e favorece senhas fracas e repetidas.", "explanation": "Sem preenchimento automático, as pessoas escolhem senhas fáceis de digitar e reutilizam em vários sites."},
],
"summary": "Links em nova aba pedem rel=\"noopener\", muitas vezes acompanhado de noreferrer, e valores como nofollow, ugc e sponsored descrevem a relação com o destino. Nos formulários, autocomplete bem declarado ajuda gerenciadores de senha e o preenchimento seguro. Segurança, aqui, é declarar intenções com precisão.",
"next_bridge": "Na próxima aula, você vai conhecer a política de segurança de conteúdo, a CSP, e o que dá para declarar dela numa meta tag.",
},
{
"number": 84,
"title": "Política de segurança de conteúdo (CSP) em meta",
"objective": "Você vai declarar uma Content Security Policy numa meta tag para restringir de onde a página carrega scripts, estilos e imagens. Ao final, saberá ler as diretivas principais e reconhecer os limites da versão em meta.",
"explanation": [
"A política de segurança de conteúdo, CSP, é uma lista de permissões que a página entrega ao navegador: de quais origens podem vir scripts, estilos, imagens, fontes e outros recursos. Se algo tentar carregar fora da lista, o navegador bloqueia. Isso é uma rede de proteção poderosa contra ataques de injeção de script, o famoso XSS: mesmo que um invasor consiga inserir um script estranho na página, a CSP pode impedir sua execução se a origem dele não estiver autorizada. É defesa em profundidade, não substituto de escrever código seguro.",
"A CSP pode ser enviada num cabeçalho HTTP do servidor, que é a forma completa, ou declarada numa meta tag no head, que é o que você consegue fazer só com HTML. A meta usa http-equiv=\"Content-Security-Policy\" e o atributo content com as diretivas separadas por ponto e vírgula. Cada diretiva nomeia um tipo de recurso e as origens permitidas: default-src é a regra geral, script-src cuida dos scripts, style-src dos estilos, img-src das imagens. O valor 'self' significa a própria origem do site; 'none' bloqueia tudo daquele tipo.",
"Uma política inicial razoável para um site simples é default-src 'self', permitindo apenas recursos do próprio domínio, e ir abrindo exceções conforme a necessidade: img-src 'self' data: para imagens embutidas, por exemplo. O ponto delicado são os scripts e estilos inline, escritos direto no HTML: por padrão, uma CSP restritiva os bloqueia, o que pega muita gente de surpresa ao ver a página “quebrar” depois de adicionar a meta. A saída correta é mover scripts e estilos para arquivos externos do próprio site, e não afrouxar a política com 'unsafe-inline', que anula boa parte da proteção.",
"Há limites importantes da versão em meta. Algumas diretivas só funcionam via cabeçalho HTTP, como frame-ancestors, que controla quem pode embutir sua página num iframe, e report-uri, que recebe relatórios de violações. Além disso, a meta só vale para o que vem depois dela no documento, por isso ela deve ficar o mais cedo possível no head, antes de qualquer recurso. Entender esses limites evita a falsa sensação de proteção total: a meta é um bom começo, e o cabeçalho do servidor é o destino final de um site sério.",
],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta http-equiv="Content-Security-Policy"
        content="default-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'">
  <title>Página protegida</title>
  <link rel="stylesheet" href="estilo.css">
</head>
<body>
  <h1>Conteúdo do próprio site</h1>
  <img src="foto.jpg" alt="Fachada da loja">
  <script src="app.js"></script>
</body>
</html>""",
"code_explanation": [
"`<meta http-equiv=\"Content-Security-Policy\">` — declara a política dentro do próprio HTML, sem depender do servidor.",
"`default-src 'self'` — regra geral: recursos só do próprio domínio, salvo exceções declaradas.",
"`img-src 'self' data:` — imagens do próprio site e imagens embutidas em data URI são permitidas.",
"`object-src 'none'` — bloqueia objetos e plugins antigos, uma superfície de ataque desnecessária.",
"`base-uri 'self'` — impede que um base injetado redirecione os endereços relativos da página.",
"A meta vem logo após o charset — a política precisa estar declarada antes dos recursos que ela governa.",
],
"example2_title": "Aplicando num blog que usa fontes e vídeos externos",
"example2_context": "Um blog carrega fontes de um serviço externo e incorpora vídeos de uma plataforma. A política precisa abrir exceções nomeadas para esses serviços, sem liberar o resto da internet.",
"code2": """<meta http-equiv="Content-Security-Policy"
      content="default-src 'self';
               style-src 'self' https://fonts.googleapis.com;
               font-src https://fonts.gstatic.com;
               frame-src https://www.youtube-nocookie.com;
               img-src 'self' https: data:">""",
"example2_explanation": "Cada exceção é cirúrgica: estilos podem vir do serviço de fontes, os arquivos de fonte do domínio correspondente e iframes apenas da plataforma de vídeo em seu domínio reforçado de privacidade. Scripts continuam restritos ao próprio site pela regra geral, porque nenhuma diretiva os liberou. É assim que uma CSP cresce: exceção por exceção, sempre nomeando a origem exata.",
"hands_on": [
"Crie csp.html com o primeiro exemplo, um estilo.css simples e um app.js com um console.log, e abra no navegador.",
"Abra o console e confirme que não há erros de bloqueio com os arquivos locais.",
"Adicione uma imagem de um domínio externo qualquer e recarregue: observe o erro de CSP no console.",
"Acrescente um script inline com alert e veja a política bloqueá-lo; depois remova o script inline.",
"Libere a imagem externa adicionando o domínio dela ao img-src e confirme que o bloqueio some.",
"Mova a meta para depois do link de estilo e reflita sobre por que a posição dela no head importa.",
],
"exercise": "Escreva o head completo de uma página de portfólio com charset, viewport, título e uma CSP em meta que permita apenas recursos do próprio site, imagens também em data URI, bloqueie object-src e restrinja base-uri ao próprio domínio. O corpo deve ter um título, uma imagem local com alt e um script externo local.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy"
        content="default-src 'self'; img-src 'self' data:; object-src 'none'; base-uri 'self'">
  <title>Portfólio da Marina</title>
  <link rel="stylesheet" href="estilo.css">
</head>
<body>
  <h1>Marina Duarte</h1>
  <img src="retrato.jpg" alt="Retrato de Marina sorrindo">
  <script src="app.js"></script>
</body>
</html>""",
"solution_explanation": "A política parte de default-src 'self' e abre só o necessário: imagens em data URI, nenhum objeto embutido e base restrita. Como estilo e script são arquivos locais, nada é bloqueado. A meta aparece antes do link de estilo, garantindo que a política já esteja valendo quando os recursos forem pedidos.",
"challenge": "Pegue uma página sua com script ou estilo inline e torne-a compatível com default-src 'self' sem usar 'unsafe-inline': mova o código para arquivos externos e ajuste as referências. Anote, em comentário, o que a CSP bloqueava antes da mudança.",
"common_error": "Adicionar a CSP e, ao ver a página quebrar, liberar tudo com 'unsafe-inline' e asteriscos em todas as diretivas. Isso silencia o console, mas anula a proteção que motivou a política. O diagnóstico certo é ler as mensagens de bloqueio no console, que dizem exatamente qual recurso e qual diretiva estão em conflito, e então corrigir a origem do problema: mover código inline para arquivos e nomear exceções específicas.",
"quiz": [
{"question": "O que significa default-src 'self'?", "answer": "Recursos só podem vir do próprio domínio, salvo exceções.", "explanation": "É a regra geral da política; diretivas específicas, como img-src, podem abrir exceções nomeadas."},
{"question": "Por que scripts inline costumam ser bloqueados por uma CSP restritiva?", "answer": "Porque a política não os autoriza sem 'unsafe-inline'.", "explanation": "Bloquear inline é justamente a defesa contra scripts injetados; a saída é usar arquivos externos do próprio site."},
{"question": "Qual é um limite da CSP declarada em meta tag?", "answer": "Diretivas como frame-ancestors só funcionam via cabeçalho HTTP.", "explanation": "A meta cobre o essencial, mas a proteção completa pede o cabeçalho enviado pelo servidor."},
],
"summary": "A CSP lista de onde cada tipo de recurso pode vir, e o navegador bloqueia o resto, formando uma rede contra injeção de scripts. Em meta tag, ela deve abrir o head, partir de default-src 'self' e crescer com exceções nomeadas. O cabeçalho HTTP completa o que a meta não alcança.",
"next_bridge": "Na próxima aula, você vai escrever fórmulas matemáticas de verdade na página, com MathML, sem depender de imagens.",
},
{
"number": 85,
"title": "MathML e fórmulas na página",
"objective": "Você vai escrever fórmulas matemáticas com MathML usando elementos como mfrac, msup e msqrt. Ao final, saberá quando a fórmula deve ser marcação acessível e como oferecer uma alternativa em texto.",
"explanation": [
"Durante anos, fórmula matemática na web significava imagem: uma foto da equação colada na página. O problema é que imagem não é texto: não pode ser buscada, copiada, ampliada sem borrar nem lida por um leitor de tela com a estrutura correta. O MathML resolve isso marcando a fórmula como conteúdo de verdade, com elementos que descrevem sua estrutura: frações, potências, raízes, somatórios. O navegador desenha a fórmula com tipografia matemática, alinhando numeradores, denominadores e expoentes como num livro.",
"A estrutura básica é o elemento math, dentro do qual moram os elementos matemáticos. Identificadores e variáveis vão em mi, números em mn e operadores em mo, como +, = e parênteses. As construções compostas têm elementos próprios: mfrac recebe dois filhos, numerador e denominador; msup recebe a base e o expoente; msqrt envolve o conteúdo da raiz; msub faz o subscrito. Agrupar vários elementos numa linha pede o mrow, que funciona como uma caixa de agrupamento. A lógica é parecida com a do HTML: aninhar elementos até a estrutura da fórmula estar descrita.",
"Nem toda conta precisa de MathML: escrever 2 + 2 = 4 em texto comum é perfeitamente acessível. O MathML brilha quando a estrutura é bidimensional, como frações, raízes e somatórios, em que a posição dos símbolos carrega significado. Nesses casos, a marcação estruturada permite ao leitor de tela navegar pela fórmula parte a parte, em vez de ouvir uma descrição linear confusa. O atributo alttext no math pode oferecer uma leitura em texto puro, como “x igual a menos b mais ou menos raiz de b ao quadrado menos quatro a c, sobre dois a”.",
"Na prática, pouca gente escreve MathML longo à mão: geradores e editores de fórmulas produzem a marcação a partir de uma escrita mais simples, e o seu trabalho é colar, revisar e garantir o contexto ao redor. A fórmula deve vir acompanhada de explicação em texto, porque nem todo mundo lê notação matemática com fluidez. Trate a fórmula como trata uma tabela ou um gráfico: estrutura correta por dentro, legenda e interpretação por fora. Assim, a matemática da página fica bonita para quem vê e compreensível para quem ouve.",
],
"code": """<p>A fórmula de Bhaskara resolve equações do segundo grau:</p>
<math alttext="x igual a menos b mais ou menos raiz quadrada de b ao quadrado menos quatro a c, tudo sobre dois a">
  <mi>x</mi>
  <mo>=</mo>
  <mfrac>
    <mrow>
      <mo>−</mo><mi>b</mi>
      <mo>±</mo>
      <msqrt>
        <msup><mi>b</mi><mn>2</mn></msup>
        <mo>−</mo>
        <mn>4</mn><mi>a</mi><mi>c</mi>
      </msqrt>
    </mrow>
    <mrow>
      <mn>2</mn><mi>a</mi>
    </mrow>
  </mfrac>
</math>
<p>Nela, a, b e c são os coeficientes da equação.</p>""",
"code_explanation": [
"`<math alttext=\"...\">` — abre a fórmula e oferece uma leitura em texto puro da equação inteira.",
"`<mi>x</mi>` — identificador, usado para variáveis como x, a, b e c.",
"`<mo>=</mo>` — operador, como igual, menos e mais-ou-menos.",
"`<mfrac>` com dois `<mrow>` — o primeiro é o numerador, o segundo é o denominador da fração.",
"`<msqrt>` — envolve tudo o que fica sob a raiz quadrada.",
"`<msup><mi>b</mi><mn>2</mn></msup>` — base b com expoente 2, o famoso b ao quadrado.",
"`<mn>4</mn>` — número literal dentro da fórmula.",
],
"example2_title": "Aplicando numa página de física sobre energia",
"example2_context": "Uma página de divulgação científica apresenta a equação mais famosa da física e a fórmula da energia cinética. A primeira é simples o bastante para texto, mas a segunda, com fração e potência, pede estrutura de verdade.",
"code2": """<p>A relação entre massa e energia é E = mc², proposta por Einstein.</p>
<p>Já a energia cinética de um corpo em movimento é:</p>
<math alttext="energia cinética igual a um meio de m vezes v ao quadrado">
  <msub><mi>E</mi><mi>c</mi></msub>
  <mo>=</mo>
  <mfrac><mn>1</mn><mn>2</mn></mfrac>
  <mi>m</mi>
  <msup><mi>v</mi><mn>2</mn></msup>
</math>
<p>onde m é a massa e v é a velocidade do corpo.</p>""",
"example2_explanation": "A equação E = mc² aparece em texto comum porque sua estrutura é linear e o expoente pode ser o caractere ². Já a energia cinética combina subscrito, fração e potência, e o MathML desenha cada parte na posição certa, com alttext para leitura corrida. A explicação das variáveis logo abaixo completa o sentido para quem não domina a notação.",
"hands_on": [
"Crie formulas.html com o primeiro exemplo e abra no navegador para ver a fração desenhada.",
"Altere o denominador de 2a para 3a e observe a fórmula se redesenhar.",
"Troque o msqrt por mrow e veja a raiz desaparecer, restando só o conteúdo.",
"Adicione uma segunda fórmula simples, como a área do círculo, usando msup para o raio ao quadrado.",
"Escreva o alttext da sua nova fórmula como você a leria em voz alta para um colega.",
"Compare a fórmula em MathML com uma imagem da mesma equação ao ampliar muito o zoom da página.",
],
"exercise": "Monte um trecho de página de matemática com a fórmula da área do trapézio em MathML: A igual a (B mais b) vezes h, sobre 2. Use mfrac para a fração, mrow para agrupar o numerador e alttext com a leitura completa. Acompanhe com um parágrafo explicando o que são B, b e h.",
"solution_code": """<p>A área do trapézio é calculada por:</p>
<math alttext="área igual a base maior mais base menor, vezes a altura, tudo sobre dois">
  <mi>A</mi>
  <mo>=</mo>
  <mfrac>
    <mrow>
      <mo>(</mo><mi>B</mi><mo>+</mo><mi>b</mi><mo>)</mo>
      <mo>·</mo><mi>h</mi>
    </mrow>
    <mn>2</mn>
  </mfrac>
</math>
<p>onde B é a base maior, b é a base menor e h é a altura.</p>""",
"solution_explanation": "O numerador agrupa a soma das bases entre parênteses multiplicada pela altura, e o denominador é o número 2, formando a fração com mfrac. O alttext lê a fórmula em linguagem natural, e o parágrafo seguinte define cada variável. Estrutura, leitura alternativa e explicação juntas tornam a fórmula acessível de verdade.",
"challenge": "Escreva em MathML a fórmula dos juros compostos, M igual a C vezes (1 mais i) elevado a t, usando msup com um mrow como expoente quando necessário. Depois, acrescente um exemplo numérico em texto mostrando o cálculo passo a passo.",
"common_error": "Publicar a fórmula como imagem sem texto alternativo, ou com alt genérico como “fórmula”. Quem usa leitor de tela ouve só isso, e quem amplia a página vê a imagem borrar. Para diagnosticar, pergunte: consigo copiar esta fórmula como texto e ouvi-la parte a parte? Se não, ela está como imagem. A correção é marcar com MathML e alttext, ou, em fórmulas lineares simples, escrever em texto comum bem pontuado.",
"quiz": [
{"question": "Qual elemento do MathML cria uma fração?", "answer": "O mfrac, com numerador e denominador como filhos.", "explanation": "O primeiro filho fica sobre a linha da fração e o segundo, abaixo dela, com a tipografia ajustada pelo navegador."},
{"question": "Para que servem mi, mn e mo?", "answer": "Marcam variáveis, números e operadores, respectivamente.", "explanation": "Essa distinção permite ao navegador aplicar a tipografia matemática certa e ao leitor de tela interpretar cada símbolo."},
{"question": "Toda conta na página precisa de MathML?", "answer": "Não; contas lineares simples podem ser texto comum.", "explanation": "O MathML vale quando a estrutura é bidimensional, como frações, raízes e somatórios; 2 + 2 = 4 dispensa marcação especial."},
],
"summary": "O MathML marca fórmulas como estrutura de verdade, com mfrac, msup, msqrt e companhia, em vez de imagens ilegíveis para máquinas. O alttext oferece a leitura em texto, e a explicação ao redor traduz a notação para pessoas. Matemática acessível é estrutura por dentro e contexto por fora.",
"next_bridge": "Na próxima aula, começa a reta de revisões práticas: você vai auditar e corrigir um formulário completo, juntando tudo o que aprendeu sobre campos acessíveis.",
},
{
"number": 86,
"title": "Formulários acessíveis completos: revisão prática",
"objective": "Você vai revisar um formulário inteiro com uma lista de conferência: rótulos, agrupamentos, instruções, erros e autocomplete. Ao final, saberá auditar qualquer formulário e corrigir os problemas mais comuns sem depender de ferramentas caras.",
"explanation": [
"Revisar um formulário acessível é passar por camadas. A primeira é a estrutura: cada campo tem label ligado por for e id, grupos de escolhas estão em fieldset com legend e o formulário tem um título ou contexto claro. A segunda é a instrução: formato esperado, campos obrigatórios e regras de senha são explicados antes do preenchimento, em texto ligado ao campo com aria-describedby, e não só no placeholder. Se a pessoa só descobre a regra ao errar, a instrução chegou tarde.",
"A terceira camada é o erro. Quando o envio falha, a página deve dizer o que aconteceu em linguagem simples, apontar cada campo problemático e preservar o que já foi digitado, porque perder um formulário longo por um erro é uma punição desproporcional. Erros identificados só pela cor vermelha excluem quem não distingue cores e quem usa leitor de tela; o texto do erro precisa estar associado ao campo, idealmente com aria-describedby e aria-invalid=\"true\" no campo afetado. Um resumo de erros no topo, com links para cada campo, ajuda em formulários longos.",
"A quarta camada é o preenchimento em si: autocomplete declarado com os significados certos, tipos de input adequados para abrir o teclado certo no celular e áreas de toque confortáveis nos controles. Também entram aqui o foco visível ao navegar com Tab e a ordem de tabulação seguindo a ordem visual, sem tabindex positivos bagunçando o caminho. Um teste simples e revelador é preencher o formulário inteiro só com o teclado, sem tocar no mouse: qualquer ponto em que você se perde é um defeito real.",
"Por fim, revise a linguagem. Rótulos curtos e concretos, como “Telefone com DDD”, vencem rótulos vagos como “Contato”. O botão de envio deve dizer o que acontece, como “Enviar inscrição”, e não apenas “Enviar” ou “OK”. E todo campo obrigatório precisa ser identificável sem depender só do asterisco, com a explicação do símbolo no início do formulário. Acessibilidade de formulário é, em grande parte, clareza: se uma pessoa cansada, no celular, com pressa, consegue preencher sem adivinhar nada, você fez um bom trabalho.",
],
"code": """<form action="/inscricao-curso" method="post">
  <h2>Inscrição no curso de desenho</h2>
  <p>Campos marcados com * são obrigatórios.</p>

  <label for="nome">Nome completo *</label>
  <input id="nome" name="nome" autocomplete="name" required>

  <label for="email">E-mail *</label>
  <input id="email" name="email" type="email" autocomplete="email"
         required aria-describedby="ajuda-email">
  <p id="ajuda-email">Enviaremos a confirmação para este endereço.</p>

  <fieldset>
    <legend>Turno preferido *</legend>
    <label><input type="radio" name="turno" value="manha" required> Manhã</label>
    <label><input type="radio" name="turno" value="tarde"> Tarde</label>
    <label><input type="radio" name="turno" value="noite"> Noite</label>
  </fieldset>

  <label for="telefone">Telefone com DDD</label>
  <input id="telefone" name="telefone" type="tel" autocomplete="tel">

  <button type="submit">Enviar inscrição</button>
</form>""",
"code_explanation": [
"`<h2>` e o aviso de obrigatórios — contexto e regra do asterisco aparecem antes dos campos.",
"`<label for=\"nome\">` ligado ao `id=\"nome\"` — clicar no rótulo foca o campo e o leitor de tela anuncia o nome certo.",
"`aria-describedby=\"ajuda-email\"` — a explicação do e-mail é lida junto do campo, sem depender de placeholder.",
"`<fieldset>` com `<legend>` nos radios — a pergunta “Turno preferido” acompanha cada opção anunciada.",
"`autocomplete` em nome, e-mail e telefone — preenchimento rápido e correto pelo navegador.",
"`type=\"tel\"` e `type=\"email\"` — teclado adequado no celular e validação nativa do formato.",
"`<button type=\"submit\">Enviar inscrição</button>` — o botão diz exatamente o que vai acontecer.",
],
"example2_title": "Aplicando a revisão num formulário de reserva de restaurante",
"example2_context": "Um restaurante tinha um formulário de reserva com placeholders no lugar de rótulos e erros só em vermelho. A revisão troca placeholders por labels, adiciona instruções de formato e prepara a associação de mensagens de erro aos campos.",
"code2": """<form action="/reserva" method="post">
  <h2>Reserve sua mesa</h2>
  <label for="data">Data da reserva *</label>
  <input id="data" name="data" type="date" required
         aria-describedby="erro-data">
  <p id="erro-data" class="erro" hidden>Escolha uma data a partir de hoje.</p>

  <label for="pessoas">Número de pessoas *</label>
  <input id="pessoas" name="pessoas" type="number" min="1" max="12" required>

  <label for="obs">Observações (alergias, cadeira de bebê...)</label>
  <textarea id="obs" name="obs" rows="3"></textarea>

  <button type="submit">Confirmar reserva</button>
</form>""",
"example2_explanation": "Cada campo ganhou label permanente, e a mensagem de erro da data já nasce associada por aria-describedby, escondida com hidden até ser necessária. Quando o erro aparecer, basta remover o hidden e marcar o campo com aria-invalid; o texto explica a correção em vez de só pintar a borda de vermelho. O limite de pessoas está no próprio campo, com min e max, e poderia ser reforçado no rótulo.",
"hands_on": [
"Crie revisao-form.html com o primeiro exemplo e preencha usando apenas Tab, Shift+Tab e as setas nos radios.",
"Tente enviar vazio e observe como o navegador aponta o primeiro campo obrigatório.",
"Clique em cada rótulo e confirme que o foco vai para o campo correspondente.",
"Remova um label e tente adivinhar o campo só pelo placeholder ou pela posição; sinta a perda e restaure.",
"Adicione uma mensagem de erro associada ao e-mail, seguindo o padrão do segundo exemplo.",
"Revise os textos: troque o botão para “OK”, leia a página em voz alta e perceba a perda de clareza; volte ao original.",
],
"exercise": "Audite e corrija este formulário mentalmente, entregando a versão corrigida: um form com inputs de nome e e-mail usando só placeholder, três radios de tamanho de camiseta sem fieldset, um campo de telefone type=\"text\" sem autocomplete e um botão escrito “OK”. A versão final deve ter labels ligados, agrupamento com legend, tipos e autocomplete adequados, aviso de obrigatórios e botão descritivo.",
"solution_code": """<form action="/pedido-camiseta" method="post">
  <h2>Pedido de camiseta do evento</h2>
  <p>Campos marcados com * são obrigatórios.</p>
  <label for="nome">Nome completo *</label>
  <input id="nome" name="nome" autocomplete="name" required>
  <label for="email">E-mail *</label>
  <input id="email" name="email" type="email" autocomplete="email" required>
  <fieldset>
    <legend>Tamanho da camiseta *</legend>
    <label><input type="radio" name="tamanho" value="p" required> P</label>
    <label><input type="radio" name="tamanho" value="m"> M</label>
    <label><input type="radio" name="tamanho" value="g"> G</label>
  </fieldset>
  <label for="telefone">Telefone com DDD</label>
  <input id="telefone" name="telefone" type="tel" autocomplete="tel">
  <button type="submit">Enviar pedido</button>
</form>""",
"solution_explanation": "A correção ataca cada defeito: placeholders viraram labels ligados por for e id, os radios ganharam fieldset com legend, o telefone virou type=\"tel\" com autocomplete, e o botão passou a dizer “Enviar pedido”. O aviso sobre o asterisco aparece antes dos campos. Se a sua versão resolve esses cinco pontos, a auditoria está completa.",
"challenge": "Pegue um formulário real que você usa, como o de um site de compras, e audite com a lista desta aula: anote três problemas encontrados e escreva, para cada um, a correção em HTML. Não precisa enviar nada; o exercício é enxergar com olhos de revisor.",
"common_error": "Usar placeholder como único rótulo do campo. Ao começar a digitar, o placeholder some e a pessoa perde a referência do que aquele campo pede; leitores de tela também podem não anunciá-lo de forma confiável. Para diagnosticar, preencha o formulário e tente dizer, só olhando os campos cheios, o que cada um significa. Se não der, faltam labels. A correção é adicionar label ligado a cada campo e deixar o placeholder, quando existir, apenas como exemplo de formato.",
"quiz": [
{"question": "Por que erro indicado só com cor vermelha é um problema?", "answer": "Quem não distingue cores ou usa leitor de tela não percebe o erro.", "explanation": "O erro precisa de texto associado ao campo, com aria-describedby e aria-invalid, além de qualquer destaque visual."},
{"question": "Qual teste simples revela problemas de teclado num formulário?", "answer": "Preencher tudo só com Tab e setas, sem mouse.", "explanation": "Se o foco some, pula de ordem ou não alcança um controle, há um defeito que afeta quem navega por teclado."},
{"question": "Onde deve ficar a explicação do asterisco de obrigatório?", "answer": "No início do formulário, antes dos campos.", "explanation": "A regra precisa ser conhecida antes do preenchimento, e não descoberta no primeiro erro de envio."},
],
"summary": "Formulário acessível se revisa em camadas: estrutura com labels e fieldsets, instruções antes do erro, mensagens de erro em texto associado, autocomplete e tipos corretos, e linguagem clara nos rótulos e no botão. O teste do teclado, sem mouse, expõe a maioria dos defeitos em minutos.",
"next_bridge": "Na próxima aula, a revisão é da semântica geral da página: landmarks, títulos e o significado de cada região do documento.",
},
{
"number": 87,
"title": "Semântica avançada: revisão prática",
"objective": "Você vai auditar a semântica de uma página completa, conferindo landmarks, hierarquia de títulos e o uso correto de section, article e aside. Ao final, saberá transformar uma página de divs em um documento com significado.",
"explanation": [
"Semântica é o significado que a marcação carrega além da aparência. Duas páginas podem parecer idênticas na tela e ser opostas por dentro: uma feita de divs numeradas, outra com header, nav, main, article e footer. Para quem vê, tanto faz; para quem usa leitor de tela, para buscadores e para você daqui a seis meses, a segunda é um mapa, e a primeira é um labirinto. Revisar semântica é conferir se cada região da página declara o que é, com o elemento mais específico disponível.",
"A auditoria começa pelos landmarks, as grandes regiões: header para o topo, nav para navegações importantes, main para o conteúdo principal, único por página, aside para conteúdo complementar e footer para o rodapé. Se a página tem dois navs, cada um precisa de nome distinto com aria-label. Depois vêm os títulos: um h1 que nomeia a página, h2 para as grandes seções, h3 para subdivisões, sem pular níveis por estética. A lista de títulos, lida em sequência, deve funcionar como o sumário de um livro.",
"Em seguida, confira as escolhas finas. Conteúdo independente, que faria sentido sozinho num feed, é article: um post, um produto, um comentário. Agrupamento temático dentro da página é section, sempre com um título que o nomeie. Conteúdo tangencial, como uma caixa de relacionados ou um anúncio, é aside. E a div continua legítima para agrupar por estilo ou layout, sem significado próprio: o erro não é usar div, é usar div para tudo. A pergunta de auditoria é sempre a mesma: existe um elemento que diz melhor o que isto é?",
"Por fim, revise os detalhes que carregam significado escondido: listas marcadas como listas, e não como parágrafos com travessão; datas em time com datetime; endereços em address; citações em blockquote; ênfase com strong e em, e não só negrito visual. Cada troca dessas é pequena, mas somadas elas transformam a página num documento que máquinas e pessoas leem com a mesma compreensão. Semântica boa não aparece no visual, aparece na clareza com que a página se explica.",
],
"code": """<body>
  <header>
    <p class="logo">Padaria Trigo Real</p>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/">Início</a></li>
        <li><a href="/cardapio">Cardápio</a></li>
        <li><a href="/encomendas">Encomendas</a></li>
      </ul>
    </nav>
  </header>

  <main>
    <h1>Encomendas para festas</h1>
    <section>
      <h2>Bolos sob encomenda</h2>
      <p>Escolha o tamanho e o recheio com dois dias de antecedência.</p>
    </section>
    <section>
      <h2>Salgados por cento</h2>
      <p>Coxinhas, quibes e empadas assadas na hora da entrega.</p>
    </section>
  </main>

  <aside aria-label="Informações rápidas">
    <h2>Horários</h2>
    <p>Segunda a sábado, das 6h às 20h.</p>
  </aside>

  <footer>
    <address>Rua das Flores, 123 — Centro</address>
    <p><small>Padaria Trigo Real, desde 1998.</small></p>
  </footer>
</body>""",
"code_explanation": [
"`<header>` com logo e `<nav aria-label=\"Principal\">` — topo e navegação nomeados como regiões.",
"`<main>` único com o `<h1>` — o conteúdo principal da página, alcançável de imediato por landmarks.",
"`<section>` com `<h2>` próprio — cada agrupamento temático é nomeado pelo seu título.",
"`<aside aria-label=\"Informações rápidas\">` — conteúdo complementar identificado, fora do fluxo principal.",
"`<footer>` com `<address>` — rodapé com o endereço marcado como informação de contato.",
"A hierarquia h1, depois h2 — nenhum nível pulado, o sumário da página faz sentido lido em sequência.",
],
"example2_title": "Aplicando a revisão numa página de notícia cheia de divs",
"example2_context": "Uma página de notícia antiga era feita só de divs com classes como topo, menu, conteudo e rodape. A revisão troca cada div pelo elemento que declara sua função, sem mudar nada do visual.",
"code2": """<header>
  <p class="logo">Folha do Bairro</p>
  <nav aria-label="Editorias">
    <ul>
      <li><a href="/cidade">Cidade</a></li>
      <li><a href="/esporte">Esporte</a></li>
    </ul>
  </nav>
</header>
<main>
  <article>
    <h1>Mutirão de limpeza reúne 200 voluntários</h1>
    <p>Publicado em <time datetime="2026-12-10">10 de dezembro de 2026</time></p>
    <p>Moradores se reuniram na manhã de sábado...</p>
    <blockquote>
      <p>Em três horas, a praça era outra.</p>
    </blockquote>
  </article>
</main>
<footer>
  <p><small>Folha do Bairro — jornal comunitário.</small></p>
</footer>""",
"example2_explanation": "As classes visuais podem continuar existindo para o CSS, mas agora os elementos dizem o que são: a notícia é um article dentro do main, a data está em time com datetime legível por máquina e a fala de um morador virou blockquote. Quem navega por landmarks pula direto para a notícia, e quem lê o código entende a página sem decifrar nomes de classe.",
"hands_on": [
"Crie semantica.html com o primeiro exemplo e abra no navegador.",
"Liste os landmarks usando o painel de acessibilidade e confira header, nav, main, aside e footer.",
"Escreva num papel o sumário formado só pelos títulos e verifique se ele resume a página.",
"Troque um section por div, recarregue e observe o que some da árvore de acessibilidade; restaure depois.",
"Pegue uma página antiga sua e substitua três divs por elementos semânticos equivalentes.",
"Adicione um segundo nav no rodapé com aria-label próprio e confirme os dois nomes distintos.",
],
"exercise": "Reescreva semanticamente a estrutura de uma página de academia descrita assim: topo com nome e menu de links; conteúdo principal com título da página, uma seção de modalidades com título e lista, e um artigo de depoimento de aluno com citação; caixa lateral de horários; rodapé com endereço. Use landmarks nomeados quando houver repetição e hierarquia de títulos sem saltos.",
"solution_code": """<header>
  <p class="logo">Academia Corpo Livre</p>
  <nav aria-label="Principal">
    <ul>
      <li><a href="/modalidades">Modalidades</a></li>
      <li><a href="/planos">Planos</a></li>
      <li><a href="/contato">Contato</a></li>
    </ul>
  </nav>
</header>
<main>
  <h1>Treine no seu ritmo</h1>
  <section>
    <h2>Modalidades</h2>
    <ul>
      <li>Musculação</li>
      <li>Pilates</li>
      <li>Spinning</li>
    </ul>
  </section>
  <article>
    <h2>Depoimento da aluna Carla</h2>
    <blockquote>
      <p>Em seis meses, voltei a subir escadas sem dor.</p>
    </blockquote>
  </article>
</main>
<aside aria-label="Horários de funcionamento">
  <h2>Horários</h2>
  <p>Todos os dias, das 5h às 23h.</p>
</aside>
<footer>
  <address>Av. Central, 900 — Centro</address>
</footer>""",
"solution_explanation": "Cada região ganhou seu elemento: header e nav no topo, main com h1 único, section nomeada para modalidades, article para o depoimento independente, aside identificado para horários e footer com address. A lista de modalidades é uma lista de verdade, e a fala da aluna é blockquote. O sumário de títulos resume a página sem saltos de nível.",
"challenge": "Audite a página inicial de um site que você visita sempre, usando apenas o código-fonte ou o painel de acessibilidade: anote os landmarks encontrados, a sequência de títulos e dois lugares em que um elemento mais específico substituiria uma div. Guarde as anotações como referência do que evitar nos seus projetos.",
"common_error": "Usar section como substituto genérico de div, sem título dentro. Uma section sem cabeçalho não nomeia agrupamento algum e pode nem aparecer como região; é uma div com nome bonito. Para diagnosticar, procure sections sem h2 a h6 ou aria-label: ou ganham um título que as nomeie, ou voltam a ser div de agrupamento visual. Semântica é significado, não troca de etiqueta.",
"quiz": [
{"question": "Quantos elementos main uma página deve ter?", "answer": "Um único main visível por página.", "explanation": "O main marca o conteúdo principal; dois mains confundem a navegação por landmarks e o salto para o conteúdo."},
{"question": "Qual a diferença prática entre article e section?", "answer": "Article é conteúdo independente; section é agrupamento temático.", "explanation": "Um post ou produto faz sentido sozinho e é article; um bloco nomeado dentro da página é section com título."},
{"question": "Quando a div continua sendo a escolha certa?", "answer": "Para agrupar por layout ou estilo, sem significado próprio.", "explanation": "O problema não é a div, e sim usá-la onde existe elemento que declara melhor a função do conteúdo."},
],
"summary": "A revisão semântica confere landmarks únicos e nomeados, hierarquia de títulos que funciona como sumário e escolhas finas entre article, section, aside e div. Detalhes como time, address e blockquote completam o significado. A página passa a se explicar para pessoas, leitores de tela e buscadores.",
"next_bridge": "Na próxima aula, a revisão é da mídia: legendas, transcrições e audiodescrição para vídeos e áudios acessíveis.",
},
{
"number": 88,
"title": "Mídia acessível: legendas e transcrições",
"objective": "Você vai adicionar legendas e descrições a vídeos com o elemento track e oferecer transcrições completas para áudios e vídeos. Ao final, saberá a diferença entre captions, subtitles e descriptions e quando usar cada um.",
"explanation": [
"Vídeo sem legenda exclui quem não ouve, quem está num ambiente barulhento e quem assiste no silencioso do transporte público. O HTML resolve isso com o elemento track, filho do video ou do audio, que aponta para um arquivo de legendas no formato WebVTT, com extensão .vtt. Cada legenda tem tempos de entrada e saída e o texto correspondente, e o navegador exibe tudo sincronizado, com opção de ligar e desligar nos controles. A legenda deixa de ser queimada na imagem e vira texto de verdade, ajustável em tamanho e cor pela pessoa.",
"O atributo kind diz o tipo da faixa. Captions são legendas completas para quem não ouve: incluem falas e sons relevantes, como [porta bate] ou [música tensa]. Subtitles são a tradução das falas para outro idioma, presumindo que a pessoa ouve os sons. Descriptions trazem audiodescrição em texto, narrando o que acontece visualmente para quem não enxerga a cena. Completam o quadro srclang, com o idioma da faixa, label, com o nome exibido no menu de legendas, e default, que marca a faixa ativada de início.",
"A transcrição é o complemento indispensável: o texto completo do áudio ou vídeo, publicado na própria página, perto do reprodutor. Ela serve para quem prefere ler, para quem busca um trecho com Ctrl+F, para buscadores indexarem o conteúdo e para quem tem conexão lenta demais para o vídeo. Uma boa transcrição identifica quem fala, inclui os sons relevantes entre colchetes e, em vídeos, descreve ações importantes que só aparecem na imagem. Para podcasts e áudios, a transcrição costuma ser a principal via de acesso ao conteúdo.",
"Também fazem parte da mídia acessível os cuidados ao redor do reprodutor: controles nativos com controls, sem reprodução automática com som, título ou descrição do vídeo antes dele e nada de informação essencial apenas dentro da imagem do vídeo. Se um gráfico aparece na tela, seus dados precisam existir em texto na página ou na transcrição. Mídia acessível é pensar no conteúdo, e não só no arquivo: tudo o que o vídeo comunica por som ou imagem precisa de um caminho equivalente em texto.",
],
"code": """<figure>
  <video controls width="640" poster="capa-aula.jpg">
    <source src="aula-receita.mp4" type="video/mp4">
    <track kind="captions" src="aula-receita.pt.vtt"
           srclang="pt" label="Português (legendas completas)" default>
    <track kind="subtitles" src="aula-receita.en.vtt"
           srclang="en" label="English">
    <track kind="descriptions" src="aula-receita.desc.vtt"
           srclang="pt" label="Audiodescrição em texto">
    Seu navegador não reproduz vídeo. Leia a transcrição abaixo.
  </video>
  <figcaption>Aula: bolo de cenoura passo a passo (8 min)</figcaption>
</figure>

<section>
  <h2>Transcrição da aula</h2>
  <p><strong>Professora:</strong> Hoje vamos fazer o bolo de cenoura.
     [som da batedeira] Primeiro, bata as cenouras com os ovos...</p>
</section>""",
"code_explanation": [
"`<video controls>` — controles nativos, operáveis por teclado e conhecidos por quem usa leitor de tela.",
"`poster=\"capa-aula.jpg\"` — imagem de capa exibida antes da reprodução, sem baixar o vídeo inteiro.",
"`<track kind=\"captions\" ... default>` — legendas completas em português, já ativadas ao abrir.",
"`kind=\"subtitles\"` com `srclang=\"en\"` — tradução das falas para o inglês, como opção no menu.",
"`kind=\"descriptions\"` — faixa de audiodescrição em texto para quem não vê a cena.",
"`label` em cada track — é o nome que aparece no menu de legendas do reprodutor.",
"A seção de transcrição logo abaixo — texto completo e pesquisável do conteúdo do vídeo.",
],
"example2_title": "Aplicando num podcast com transcrição completa",
"example2_context": "Um podcast de história publica cada episódio com reprodutor de áudio e a transcrição integral na página. Quem não ouve, quem quer citar um trecho e quem chegou pelo buscador encontram o mesmo conteúdo.",
"code2": """<article>
  <h2>Episódio 12: A chegada do trem ao interior</h2>
  <audio controls src="episodio-12.mp3">
    <track kind="captions" src="episodio-12.vtt" srclang="pt"
           label="Português" default>
  </audio>
  <details>
    <summary>Transcrição completa do episódio</summary>
    <p><strong>Apresentadora:</strong> Bem-vindos ao episódio doze.
       [apito de trem ao fundo] Hoje voltamos a 1890...</p>
    <p><strong>Convidado:</strong> A ferrovia mudou tudo por aqui...</p>
  </details>
</article>""",
"example2_explanation": "O áudio ganha faixa de legendas para reprodutores que a exibem e, principalmente, a transcrição dentro de um details, que não ocupa a página inteira mas está a um clique de distância e é indexável. Identificar quem fala e anotar sons relevantes entre colchetes mantém na leitura o clima do episódio. É o mesmo conteúdo, em outro formato, sem resumir nem cortar.",
"hands_on": [
"Crie midia.html com o primeiro exemplo, usando qualquer vídeo curto seu, e abra no navegador.",
"Crie um arquivo legendas.vtt simples com duas falas cronometradas e ligue-o ao vídeo com track.",
"Ative e desative as legendas nos controles do reprodutor e observe o menu de faixas.",
"Altere o label da faixa e veja o nome mudar no menu de legendas.",
"Escreva a transcrição dos primeiros trinta segundos do seu vídeo, com quem fala e sons entre colchetes.",
"Teste a página só com o teclado: chegue ao reprodutor com Tab e opere play, pausa e volume.",
],
"exercise": "Monte a página de um vídeo de demonstração de produto com figure e figcaption, video com controls e poster, faixa de captions em português como padrão, faixa de subtitles em espanhol e uma seção de transcrição com pelo menos dois parágrafos identificados por quem fala. Inclua texto de reserva para navegadores sem suporte a vídeo.",
"solution_code": """<figure>
  <video controls width="640" poster="demonstracao.jpg">
    <source src="demonstracao.mp4" type="video/mp4">
    <track kind="captions" src="demonstracao.pt.vtt" srclang="pt"
           label="Português (legendas completas)" default>
    <track kind="subtitles" src="demonstracao.es.vtt" srclang="es"
           label="Español">
    Seu navegador não reproduz vídeo. Leia a transcrição abaixo.
  </video>
  <figcaption>Demonstração da panela elétrica (3 min)</figcaption>
</figure>
<section>
  <h2>Transcrição</h2>
  <p><strong>Apresentadora:</strong> Esta é a nossa panela elétrica.
     [clique do botão] Com um toque, ela começa o cozimento.</p>
  <p><strong>Apresentadora:</strong> Em vinte minutos, o arroz está pronto
     e a panela desliga sozinha. [sinal sonoro de pronto]</p>
</section>""",
"solution_explanation": "O vídeo tem controles nativos, capa, legendas completas em português ativadas por padrão e tradução em espanhol como opção, cada faixa com srclang e label corretos. A transcrição identifica a apresentadora e anota os sons relevantes. O texto de reserva dentro do video orienta quem estiver num navegador sem suporte.",
"challenge": "Pegue um vídeo curto que você gravou, gere ou escreva as legendas em WebVTT com pelo menos cinco falas cronometradas e monte a página completa com transcrição. Depois, assista sem som, só com as legendas, e corrija o que ficar incompreensível.",
"common_error": "Oferecer apenas subtitles traduzidos achando que isso resolve a acessibilidade de quem não ouve. Subtitles traduzem falas, mas omitem sons importantes e, muitas vezes, nem existem no idioma original. Para diagnosticar, assista ao vídeo sem som: se você perde informações como campainhas, risadas ou mudanças de música, faltam captions. A correção é adicionar a faixa kind=\"captions\" no idioma do vídeo, com sons relevantes entre colchetes, e manter as traduções como subtitles.",
"quiz": [
{"question": "Qual a diferença entre captions e subtitles?", "answer": "Captions incluem falas e sons; subtitles traduzem as falas.", "explanation": "Captions servem a quem não ouve, no idioma do vídeo; subtitles servem a quem ouve, mas não entende o idioma."},
{"question": "Para que serve o atributo default numa track?", "answer": "Marcar a faixa ativada desde o início.", "explanation": "A faixa com default já vem ligada quando o vídeo carrega, sem a pessoa precisar abrir o menu de legendas."},
{"question": "Por que publicar a transcrição além das legendas?", "answer": "Ela é pesquisável, indexável e legível sem reproduzir a mídia.", "explanation": "A transcrição atende quem prefere ler, quem busca um trecho e quem tem conexão lenta, além de ajudar buscadores."},
],
"summary": "O elemento track entrega captions, subtitles e descriptions sincronizados, cada um com seu papel, idioma e nome no menu. A transcrição completa na página garante o mesmo conteúdo em texto pesquisável. Controles nativos e nada de informação só na imagem completam a mídia acessível.",
"next_bridge": "Na próxima aula, a revisão é do SEO técnico: títulos, descrições, canonical e dados estruturados conferidos numa página real.",
},
{
"number": 89,
"title": "SEO técnico: revisão prática",
"objective": "Você vai auditar os elementos técnicos que ajudam buscadores a entender sua página: title, meta description, canonical, robots e títulos internos. Ao final, saberá montar um head completo e coerente para cada página do site.",
"explanation": [
"SEO técnico, na parte que cabe ao HTML, é deixar a página fácil de entender para máquinas sem prejudicar as pessoas. O ponto de partida é o title, único por página, descritivo e com o assunto principal no começo: ele vira o título azul nos resultados de busca e o nome da aba. Logo depois vem a meta description, um resumo de uma ou duas frases que frequentemente aparece sob o título no resultado. Ela não empurra posições por si só, mas influencia o clique, que é o que importa no fim das contas.",
"O link canonical declara qual é o endereço oficial da página quando o mesmo conteúdo pode ser alcançado por vários endereços, com parâmetros de campanha, por exemplo. Sem canonical, o buscador precisa adivinhar qual versão indexar, e pode dividir a força entre cópias. Já a meta robots controla a indexação página a página: index e follow são o padrão, enquanto noindex tira a página dos resultados, útil em páginas de obrigado, busca interna e áreas administrativas. Usar noindex por engano numa página importante é um clássico que some com o site do buscador.",
"Dentro do corpo, a estrutura semântica que você já revisou é também SEO: um h1 claro, h2 nomeando seções, textos alternativos descrevendo imagens e links com texto que diz o destino, em vez de “clique aqui”. Dados estruturados em JSON-LD acrescentam uma camada de significado, como receita, produto ou evento, que pode gerar resultados enriquecidos. E as metas de Open Graph controlam como a página aparece ao ser compartilhada em redes sociais e aplicativos de mensagem, com título, descrição e imagem próprios.",
"A revisão prática junta tudo numa conferência por página: title único e descritivo, description presente e honesta, canonical apontando para o endereço certo, robots sem noindex acidental, um h1 coerente com o title, imagens com alt, links descritivos e Open Graph completo. Quase nenhum item exige ferramenta paga: o código-fonte e o bom senso resolvem. SEO técnico bem feito é, no fundo, a mesma clareza que você pratica para acessibilidade, lida por outro tipo de visitante.",
],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Bolo de cenoura com cobertura | Receitas da Vó Lúcia</title>
  <meta name="description"
        content="Bolo de cenoura fofinho com cobertura de chocolate,
                 pronto em 40 minutos. Ingredientes simples e passo a passo completo.">
  <link rel="canonical" href="https://exemplo.com/receitas/bolo-de-cenoura">
  <meta property="og:title" content="Bolo de cenoura com cobertura">
  <meta property="og:description" content="Fofinho, com cobertura de chocolate, pronto em 40 minutos.">
  <meta property="og:image" content="https://exemplo.com/img/bolo-cenoura.jpg">
  <meta property="og:type" content="article">
</head>
<body>
  <main>
    <h1>Bolo de cenoura com cobertura</h1>
    <img src="bolo-cenoura.jpg" alt="Fatia de bolo de cenoura com cobertura de chocolate escorrendo">
    <p>Veja também o nosso <a href="/receitas/bolo-de-laranja">bolo de laranja sem glúten</a>.</p>
  </main>
</body>
</html>""",
"code_explanation": [
"`<title>` único e descritivo — assunto primeiro, nome do site depois, como aparecerá no resultado de busca.",
"`<meta name=\"description\">` — resumo honesto da página, escrito para convencer o clique certo.",
"`<link rel=\"canonical\">` — declara o endereço oficial, reunindo variações com parâmetros numa versão só.",
"`og:title`, `og:description` e `og:image` — controlam a prévia ao compartilhar em redes e mensagens.",
"`<h1>` coerente com o title — a página confirma, no corpo, o assunto prometido no head.",
"`alt` descritivo e link com texto significativo — imagens e destinos compreensíveis sem contexto visual.",
],
"example2_title": "Aplicando numa página que não deve aparecer na busca",
"example2_context": "Depois de uma compra, o cliente cai numa página de obrigado com o número do pedido. Essa página não deve ser indexada: ela só faz sentido para quem acabou de comprar e poderia expor endereços com dados do pedido.",
"code2": """<head>
  <meta charset="utf-8">
  <title>Pedido confirmado | Loja Exemplo</title>
  <meta name="robots" content="noindex, nofollow">
</head>""",
"example2_explanation": "O noindex mantém a página fora dos resultados de busca e o nofollow pede que os links dela não sejam seguidos para indexação. Repare que mesmo uma página fora da busca mantém title claro, porque ele nomeia a aba e ajuda quem usa leitor de tela. SEO técnico também é saber o que esconder do índice, e não só o que promover.",
"hands_on": [
"Crie seo.html com o primeiro exemplo e abra no navegador, conferindo o título da aba.",
"Veja o código-fonte e localize title, description, canonical e as metas og.",
"Altere o title para algo genérico como “Página” e reflita sobre o que um buscador entenderia; restaure.",
"Adicione um JSON-LD simples de receita com nome e tempo de preparo, reaproveitando a aula de dados estruturados.",
"Simule o compartilhamento: copie as metas og e imagine a prévia num aplicativo de mensagem.",
"Confira se o h1, o title e a description contam a mesma história sobre a página.",
],
"exercise": "Monte o head completo da página de um produto, uma mochila impermeável, com charset, viewport, title único com o nome do produto e da loja, meta description persuasiva e honesta, canonical com endereço absoluto, Open Graph com título, descrição, imagem e tipo product. No corpo, inclua h1, imagem com alt descritivo e um link interno com texto significativo.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Mochila impermeável urbana 20L | Loja Trilha</title>
  <meta name="description"
        content="Mochila impermeável de 20 litros com bolso para notebook
                 e capa de chuva embutida. Frete grátis para todo o Brasil.">
  <link rel="canonical" href="https://exemplo.com/produtos/mochila-impermeavel-20l">
  <meta property="og:title" content="Mochila impermeável urbana 20L">
  <meta property="og:description" content="Bolso para notebook, capa de chuva embutida e 20 litros de espaço.">
  <meta property="og:image" content="https://exemplo.com/img/mochila-20l.jpg">
  <meta property="og:type" content="product">
</head>
<body>
  <main>
    <h1>Mochila impermeável urbana 20L</h1>
    <img src="mochila-20l.jpg" alt="Mochila preta impermeável com bolso frontal e alças acolchoadas">
    <p>Combine com a nossa <a href="/produtos/garrafa-termica">garrafa térmica de 750 ml</a>.</p>
  </main>
</body>
</html>""",
"solution_explanation": "O head reúne os itens da auditoria: title único com produto e loja, description que resume benefícios reais, canonical absoluto, Open Graph completo com imagem em endereço absoluto e tipo product. O corpo confirma o assunto com h1 igual ao produto, alt descritivo e link interno nomeando o destino. Nenhum item promete o que a página não entrega.",
"challenge": "Audite o head de três páginas de um site real que você visita: anote title, description e canonical de cada uma e identifique um problema, como titles repetidos ou description ausente. Escreva a versão corrigida de um deles, mantendo o assunto da página.",
"common_error": "Repetir o mesmo title e a mesma description em todas as páginas do site, geralmente copiando o head da página inicial. Para o buscador, as páginas viram cópias umas das outras e competem entre si; para a pessoa, todos os resultados parecem iguais. Para diagnosticar, compare os titles das páginas principais: se não dá para distinguir uma da outra só pelo title, está errado. Cada página merece title e description próprios, descrevendo seu conteúdo específico.",
"quiz": [
{"question": "Para que serve o link canonical?", "answer": "Declarar o endereço oficial entre versões do mesmo conteúdo.", "explanation": "Ele reúne variações de endereço, como parâmetros de campanha, numa única versão indexada."},
{"question": "Quando usar noindex numa página?", "answer": "Quando ela não deve aparecer nos resultados de busca.", "explanation": "Páginas de obrigado, busca interna e áreas administrativas são candidatas típicas ao noindex."},
{"question": "A meta description garante melhor posição na busca?", "answer": "Não diretamente; ela influencia o clique no resultado.", "explanation": "Uma description clara e honesta atrai o clique certo, e é esse comportamento que importa."},
],
"summary": "A revisão de SEO técnico confere title único, description honesta, canonical correto, robots sem bloqueios acidentais e Open Graph completo. No corpo, h1 coerente, alt descritivo e links significativos completam o quadro. É a mesma clareza da acessibilidade, lida pelos buscadores.",
"next_bridge": "Na próxima aula, você vai juntar páginas numa estrutura de site completo, com navegação consistente e endereços bem pensados.",
},
{
"number": 90,
"title": "Estrutura de um site completo com várias páginas",
"objective": "Você vai planejar a estrutura de um site com várias páginas: mapa de endereços, cabeçalho e rodapé consistentes e navegação com página atual indicada. Ao final, saberá organizar arquivos e links relativos sem se perder.",
"explanation": [
"Um site de várias páginas é, antes de tudo, um mapa. Antes de escrever código, liste as páginas e seus endereços: página inicial, sobre, serviços, cada serviço, contato. Endereços legíveis, em minúsculas, sem acentos e com hífens entre palavras, como /servicos/corte-de-cabelo, ajudam pessoas e buscadores a entender onde estão. A estrutura de pastas no projeto costuma espelhar esses endereços, com um arquivo index.html por pasta ou arquivos nomeados, desde que a convenção seja consistente do começo ao fim.",
"A consistência visual e estrutural vem do esqueleto repetido: o mesmo header com a mesma navegação, o mesmo footer, o mesmo head com variações de title e description por página. Quem navega aprende o site uma vez e reconhece cada página nova. Dentro da navegação, o link da página atual recebe aria-current=\"page\" e um destaque visual, respondendo à pergunta “onde estou?” sem a pessoa precisar caçar. Pular esse detalhe é comum e deixa a navegação muda justamente onde ela mais ajuda.",
"Os links entre páginas pedem atenção aos caminhos. Caminhos relativos a partir da raiz, começando com barra, como /css/estilo.css, funcionam de qualquer profundidade de pasta e evitam o clássico erro do estilo que some nas páginas internas. Links relativos simples, como pagina.html ou ../index.html, dependem de onde a página está e quebram quando arquivos mudam de lugar. Para sites que serão publicados num domínio próprio, o caminho a partir da raiz é a escolha mais previsível; para abrir arquivos localmente, relativos simples podem ser necessários, e conhecer a diferença evita horas de depuração.",
"Por fim, um site completo pensa nas páginas de apoio: uma página de erro 404 amigável, com busca e links principais; um sitemap para os buscadores; e o robots.txt orientando a indexação. Também vale desenhar a hierarquia com profundidade rasa, para nenhuma página importante ficar a mais de dois ou três cliques da inicial. Estrutura boa é invisível: a pessoa encontra o que procura sem pensar no mapa, e você encontra qualquer arquivo sem pensar duas vezes.",
],
"code": """<!-- Trecho do cabeçalho, repetido em todas as páginas -->
<header>
  <a href="/" class="logo">Clínica Sorriso</a>
  <nav aria-label="Principal">
    <ul>
      <li><a href="/">Início</a></li>
      <li><a href="/tratamentos">Tratamentos</a></li>
      <li><a href="/equipe" aria-current="page">Equipe</a></li>
      <li><a href="/contato">Contato</a></li>
    </ul>
  </nav>
</header>

<!-- Rodapé, também repetido -->
<footer>
  <nav aria-label="Rodapé">
    <ul>
      <li><a href="/privacidade">Privacidade</a></li>
      <li><a href="/acessibilidade">Acessibilidade</a></li>
    </ul>
  </nav>
  <p><small>Clínica Sorriso — CRO 12345</small></p>
</footer>""",
"code_explanation": [
"`<a href=\"/\" class=\"logo\">` — a marca leva sempre à página inicial, convenção que todo mundo reconhece.",
"`aria-label=\"Principal\"` e `aria-label=\"Rodapé\"` — dois navs na mesma página, cada um com seu nome.",
"`aria-current=\"page\"` no link Equipe — indica a página atual para tecnologias assistivas, além do destaque visual.",
"`href=\"/tratamentos\"` — caminho a partir da raiz, válido de qualquer pasta do site.",
"O mesmo header e footer em todas as páginas — consistência que ensina a navegação uma única vez.",
],
"example2_title": "Aplicando no mapa de um site de escola de idiomas",
"example2_context": "Uma escola de idiomas planeja o site antes de codificar: página inicial, cursos com uma página por idioma, preços, sobre e contato. O mapa de endereços vira a lista de arquivos a criar e o roteiro da navegação.",
"code2": """<!-- Mapa do site (endereços planejados)
  /                     Página inicial
  /cursos               Lista de cursos
  /cursos/ingles        Curso de inglês
  /cursos/espanhol      Curso de espanhol
  /cursos/frances       Curso de francês
  /precos               Planos e preços
  /sobre                Sobre a escola
  /contato              Contato e matrícula
-->
<nav aria-label="Principal">
  <ul>
    <li><a href="/">Início</a></li>
    <li><a href="/cursos">Cursos</a></li>
    <li><a href="/precos">Preços</a></li>
    <li><a href="/sobre">Sobre</a></li>
    <li><a href="/contato">Contato</a></li>
  </ul>
</nav>""",
"example2_explanation": "O mapa mostra a hierarquia: os cursos individuais moram sob /cursos, a um clique da lista e a dois da inicial. A navegação principal traz só as grandes seções, sem despejar todos os endereços no menu. Planejar os endereços antes evita renomear páginas depois, o que quebraria links já compartilhados e indexados.",
"hands_on": [
"Desenhe num papel o mapa de um site de cinco páginas que você gostaria de construir, com os endereços de cada uma.",
"Crie a pasta do projeto e os arquivos HTML correspondentes ao mapa, mesmo que vazios de conteúdo.",
"Monte o header e o footer uma vez e copie para todas as páginas, ajustando só o aria-current.",
"Ligue as páginas com caminhos a partir da raiz e teste a navegação num servidor local simples.",
"Quebre um link de propósito, observe o erro e corrija conferindo o endereço no mapa.",
"Crie uma página 404 simples com mensagem amigável e links para as seções principais.",
],
"exercise": "Planeje e monte o esqueleto de um site de pet shop com quatro páginas: inicial, serviços, agendamento e contato. Entregue o mapa de endereços em comentário, o header com navegação nomeada e aria-current na página de serviços, e o footer com navegação própria e endereço em address. Os links devem usar caminhos a partir da raiz.",
"solution_code": """<!-- Mapa do site
  /              Página inicial
  /servicos      Banho, tosa e veterinário
  /agendamento   Agendar horário
  /contato       Contato e endereço
-->
<header>
  <a href="/" class="logo">Pet Shop Bicho Solto</a>
  <nav aria-label="Principal">
    <ul>
      <li><a href="/">Início</a></li>
      <li><a href="/servicos" aria-current="page">Serviços</a></li>
      <li><a href="/agendamento">Agendamento</a></li>
      <li><a href="/contato">Contato</a></li>
    </ul>
  </nav>
</header>
<footer>
  <nav aria-label="Rodapé">
    <ul>
      <li><a href="/privacidade">Privacidade</a></li>
      <li><a href="/trabalhe-conosco">Trabalhe conosco</a></li>
    </ul>
  </nav>
  <address>Rua dos Bichos, 45 — Vila Nova</address>
</footer>""",
"solution_explanation": "O mapa define quatro endereços curtos e legíveis, e o esqueleto repete header e footer com navegações nomeadas de forma distinta. O aria-current marca Serviços como página atual, e todos os links partem da raiz, funcionando de qualquer pasta. Nas outras páginas, só muda a posição do aria-current e o conteúdo do main.",
"challenge": "Acrescente ao mapa uma seção de blog com três artigos sob /blog e desenhe como a navegação principal e os links internos se conectam sem deixar nenhum artigo a mais de três cliques da inicial. Inclua no plano onde entraria a busca do site, usando o elemento search.",
"common_error": "Copiar o header para cada página e esquecer de mover o aria-current, deixando todas as páginas marcando “Início” como atual. Visualmente o destaque fica no lugar errado e o leitor de tela anuncia a página errada. Para diagnosticar, abra duas páginas e compare qual link está destacado. A correção, em sites maiores, é gerar o cabeçalho a partir de um modelo único; em sites manuais, é conferir o aria-current página a página antes de publicar.",
"quiz": [
{"question": "Para que serve aria-current=\"page\" na navegação?", "answer": "Indicar qual link corresponde à página atual.", "explanation": "Ele responde “onde estou?” para tecnologias assistivas, complementando o destaque visual do menu."},
{"question": "Qual a vantagem de caminhos começando com barra, como /css/estilo.css?", "answer": "Funcionam de qualquer profundidade de pasta.", "explanation": "O caminho a partir da raiz não depende de onde a página está, evitando estilos e links quebrados nas páginas internas."},
{"question": "Por que planejar os endereços antes de codificar?", "answer": "Para evitar renomear páginas e quebrar links depois.", "explanation": "Endereços compartilhados e indexados são compromissos; o mapa prévio mantém a estrutura estável e rasa."},
],
"summary": "Site completo começa com mapa de endereços legíveis e hierarquia rasa. Header e footer consistentes, navegações nomeadas e aria-current na página atual orientam quem navega. Caminhos a partir da raiz e páginas de apoio, como a 404, fecham uma estrutura previsível para pessoas e para quem mantém.",
"next_bridge": "Na próxima aula, você aplica tudo isso num projeto: um site pessoal completo, com várias páginas e conteúdo de verdade.",
},
{
"number": 91,
"title": "Projeto: site pessoal completo",
"objective": "Você vai construir um site pessoal com páginas inicial, sobre, projetos e contato, usando a semântica e os formulários aprendidos. Ao final, terá uma estrutura completa e publicável, pronta para receber CSS.",
"explanation": [
"Um site pessoal é o projeto perfeito para amarrar a trilha: ele pede apresentação, lista de projetos, talvez um blog e um formulário de contato, tudo com a sua cara. O planejamento segue o mapa da aula anterior: página inicial com resumo e destaques, página sobre com trajetória, página de projetos com cartões de trabalhos e página de contato com formulário. Quatro páginas bem feitas valem mais do que dez páginas vazias, e cada uma terá title e description próprios, como pede a revisão de SEO.",
"A página inicial precisa responder em segundos quem você é e o que faz. Um hgroup com seu nome e uma frase de apresentação, uma foto com texto alternativo honesto e links para as seções principais cumprem esse papel. Os projetos em destaque podem ser articles resumidos, cada um com título, descrição curta e link para o trabalho completo. Evite transformar a inicial num currículo inteiro: ela é a vitrine, e as páginas internas guardam os detalhes para quem quiser aprofundar.",
"A página sobre conta a trajetória com estrutura: seções de formação, experiência e habilidades, usando listas de verdade e datas em time. Habilidades merecem cuidado: em vez de barras de porcentagem sem significado, liste o que você sabe e, quando fizer sentido, o nível em palavras. A página de projetos detalha cada trabalho como article, com imagem, descrição do problema, o que você fez e link para ver o resultado. Projeto descrito assim convence muito mais do que uma grade de imagens sem contexto.",
"O contato fecha o site com um formulário acessível completo, nos moldes da revisão prática: labels, autocomplete, botão descritivo e instruções claras. Some a isso os links para redes profissionais com rel adequado quando abrirem em nova aba e um footer consistente com seu nome e o ano. Antes de considerar o projeto pronto, navegue por todas as páginas só com o teclado, confira os titles das abas e leia os textos em voz alta. Site pessoal é cartão de visitas: cada detalhe fala de você.",
],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Marina Duarte — Desenvolvedora front-end</title>
  <meta name="description"
        content="Portfólio de Marina Duarte: sites rápidos, acessíveis
                 e bem estruturados. Veja projetos e entre em contato.">
  <link rel="stylesheet" href="/css/estilo.css">
</head>
<body>
  <header>
    <a href="/" class="logo">Marina Duarte</a>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/" aria-current="page">Início</a></li>
        <li><a href="/sobre">Sobre</a></li>
        <li><a href="/projetos">Projetos</a></li>
        <li><a href="/contato">Contato</a></li>
      </ul>
    </nav>
  </header>
  <main>
    <hgroup>
      <h1>Marina Duarte</h1>
      <p>Desenvolvedora front-end apaixonada por sites acessíveis.</p>
    </hgroup>
    <img src="/img/marina.jpg" alt="Retrato de Marina sorrindo, de camiseta azul">
    <section>
      <h2>Projetos em destaque</h2>
      <article>
        <h3>Site da Padaria Trigo Real</h3>
        <p>Cardápio online e encomendas pelo site, com carregamento rápido.</p>
        <p><a href="/projetos/padaria">Ver o projeto da padaria</a></p>
      </article>
    </section>
  </main>
  <footer>
    <p><small>© 2026 Marina Duarte</small></p>
  </footer>
</body>
</html>""",
"code_explanation": [
"`<title>` e `description` próprios da inicial — cada página do site terá os seus, sem repetição.",
"`<nav aria-label=\"Principal\">` com `aria-current=\"page\"` no Início — navegação consistente e página atual indicada.",
"`<hgroup>` com nome e frase de apresentação — identidade e função numa unidade, com um único h1.",
"`<img>` com alt descritivo — a foto se apresenta também para quem não a vê.",
"`<section>` de destaques com `<article>` de projeto — cada trabalho é conteúdo independente e resumido.",
"Link “Ver o projeto da padaria” — texto que diz o destino, em vez de “clique aqui”.",
"`<footer>` simples e repetido — fecha todas as páginas do mesmo jeito.",
],
"example2_title": "Aplicando na página de contato do site pessoal",
"example2_context": "A página de contato recebe propostas de trabalho e dúvidas. Um formulário curto e bem rotulado, com assunto em select, organiza as mensagens que chegam e reduz o esforço de quem escreve.",
"code2": """<main>
  <h1>Contato</h1>
  <p>Conte sobre o seu projeto. Respondo em até dois dias úteis.</p>
  <form action="/enviar-mensagem" method="post">
    <label for="nome">Seu nome *</label>
    <input id="nome" name="nome" autocomplete="name" required>
    <label for="email">Seu e-mail *</label>
    <input id="email" name="email" type="email" autocomplete="email" required>
    <label for="assunto">Assunto</label>
    <select id="assunto" name="assunto">
      <option>Proposta de projeto</option>
      <option>Dúvida sobre um trabalho</option>
      <option>Outro assunto</option>
    </select>
    <label for="mensagem">Mensagem *</label>
    <textarea id="mensagem" name="mensagem" rows="6" required></textarea>
    <button type="submit">Enviar mensagem</button>
  </form>
</main>""",
"example2_explanation": "O formulário pede só o essencial: nome, e-mail, assunto e mensagem, com autocomplete nos dados pessoais e botão que diz o que faz. O prazo de resposta declarado antes do formulário gerencia a expectativa de quem escreve. É a revisão de formulários acessíveis aplicada a um caso real, sem nenhum campo decorativo.",
"hands_on": [
"Desenhe o mapa do seu site pessoal com quatro páginas e os endereços de cada uma.",
"Crie a página inicial a partir do exemplo, trocando nome, frase e projeto pelos seus dados.",
"Monte a página sobre com seções de trajetória e habilidades em listas e datas em time.",
"Crie a página de projetos com pelo menos dois articles completos, com imagem, descrição e link.",
"Monte a página de contato com o formulário do segundo exemplo, adaptado aos seus assuntos.",
"Navegue pelo site inteiro só com o teclado e confira titles, aria-current e textos alternativos.",
],
"exercise": "Entregue o esqueleto completo da página de projetos do seu site pessoal: head com title e description próprios, header com navegação e aria-current em Projetos, main com h1 e dois articles de projeto contendo título, imagem com alt, descrição do que foi feito e link descritivo, e footer consistente. Use caminhos a partir da raiz nos links internos.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Projetos | Marina Duarte</title>
  <meta name="description"
        content="Projetos de Marina Duarte: sites para padaria, clínica
                 e escola de idiomas, com foco em acessibilidade.">
  <link rel="stylesheet" href="/css/estilo.css">
</head>
<body>
  <header>
    <a href="/" class="logo">Marina Duarte</a>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/">Início</a></li>
        <li><a href="/sobre">Sobre</a></li>
        <li><a href="/projetos" aria-current="page">Projetos</a></li>
        <li><a href="/contato">Contato</a></li>
      </ul>
    </nav>
  </header>
  <main>
    <h1>Projetos</h1>
    <article>
      <h2>Site da Padaria Trigo Real</h2>
      <img src="/img/padaria.jpg" alt="Página inicial do site da padaria com foto de pães">
      <p>Cardápio online e encomendas pelo site. Reestruturei as páginas
         com HTML semântico e formulários acessíveis.</p>
      <p><a href="/projetos/padaria">Detalhes do projeto da padaria</a></p>
    </article>
    <article>
      <h2>Site da Clínica Sorriso</h2>
      <img src="/img/clinica.jpg" alt="Página de agendamento da clínica em um celular">
      <p>Agendamento de consultas com formulário em etapas e confirmação
         por e-mail, pensado para o celular.</p>
      <p><a href="/projetos/clinica">Detalhes do projeto da clínica</a></p>
    </article>
  </main>
  <footer>
    <p><small>© 2026 Marina Duarte</small></p>
  </footer>
</body>
</html>""",
"solution_explanation": "A página tem identidade própria no head, navegação consistente com aria-current em Projetos e dois articles completos, cada um com título, imagem descrita, o que foi feito e link que nomeia o destino. Troque os dados pelos seus mantendo a estrutura: o critério é a página se sustentar sozinha e combinar com o restante do site.",
"challenge": "Adicione uma página de blog ao site pessoal, com a lista de artigos em articles resumidos, datas em time e uma busca com o elemento search. Atualize o mapa do site e a navegação de todas as páginas, mantendo o aria-current correto em cada uma.",
"common_error": "Encher a página inicial com tudo: currículo inteiro, todos os projetos e formulário completo, deixando as outras páginas vazias ou inexistentes. A inicial vira um pergaminho confuso e os links do menu levam a becos. Para diagnosticar, pergunte de cada bloco da inicial: isto é vitrine ou detalhe? Vitrine fica, detalhe vai para a página própria, com link descritivo apontando para lá.",
"quiz": [
{"question": "Qual é o papel da página inicial num site pessoal?", "answer": "Apresentar quem você é e destacar o melhor, ligando aos detalhes.", "explanation": "Ela é a vitrine: identidade, frase de apresentação e destaques, com as páginas internas guardando o aprofundamento."},
{"question": "Por que cada projeto merece um article próprio?", "answer": "Porque é conteúdo independente, que faz sentido sozinho.", "explanation": "Título, imagem, descrição e link formam uma unidade completa, reutilizável na inicial e na página de projetos."},
{"question": "O que conferir antes de considerar o site pronto?", "answer": "Navegação por teclado, titles únicos e textos alternativos.", "explanation": "Esses três testes rápidos pegam a maioria dos problemas que um visitante real encontraria."},
],
"summary": "O site pessoal completo junta mapa de páginas, esqueleto consistente, apresentação com hgroup, projetos como articles e contato com formulário acessível. Cada página tem title e description próprios e aria-current no lugar certo. É a trilha inteira trabalhando a seu favor.",
"next_bridge": "Na próxima aula, o projeto cresce: você vai estruturar uma loja virtual, com catálogo, produto e carrinho em HTML semântico.",
},
{
"number": 92,
"title": "Projeto: loja virtual (estrutura)",
"objective": "Você vai estruturar as páginas de uma loja virtual: vitrine, página de produto, carrinho e finalização. Ao final, saberá marcar preços, avaliações e formulários de compra de forma semântica e acessível.",
"explanation": [
"Uma loja virtual é um conjunto de páginas com papéis bem definidos: a vitrine lista produtos, a página de produto detalha um item, o carrinho revisa a compra e a finalização coleta dados e pagamento. Mesmo sem JavaScript e sem servidor, a estrutura em HTML já precisa estar correta, porque é sobre ela que o comportamento será construído. Cada produto da vitrine é um article com imagem, nome, preço e link, e a lista de produtos é uma lista de verdade, para quem navega por itens saber quantos são.",
"O preço merece marcação cuidadosa: valor atual em destaque, preço antigo riscado com s ou del quando houver desconto e condições como parcelamento em texto claro. Nada de esconder o preço total em letras miúdas: frete e prazos aparecem antes da finalização, porque surpresa no fim do carrinho é o maior motivo de abandono. Avaliações podem usar meter para a nota média e texto com o número de avaliações, em vez de estrelas apenas desenhadas, que um leitor de tela não interpreta.",
"A página de produto concentra as decisões: galeria de imagens com textos alternativos que descrevem ângulos diferentes, opções de tamanho e cor como grupos de radio em fieldset com legend, quantidade e o botão de adicionar ao carrinho. Opções esgotadas devem ser comunicadas em texto, e não só com a cor cinza. O formulário de compra usa method post, porque adicionar ao carrinho muda o estado da loja, diferente de uma busca, que é consulta e usa get.",
"O carrinho é, no fundo, uma tabela ou lista de itens com quantidades editáveis e subtotais, fechando com o total bem identificado, talvez com output quando houver cálculo ao vivo. A finalização reaproveita o formulário em etapas: identificação, entrega e pagamento, com autocomplete completo para endereço e cartão. Estruturar a loja assim, página a página, mostra que comércio eletrônico é, em grande parte, formulários e listas bem marcados, com confiança construída em cada detalhe de clareza.",
],
"code": """<main>
  <h1>Camisetas</h1>
  <ul class="vitrine">
    <li>
      <article>
        <img src="/img/camiseta-azul.jpg" alt="Camiseta azul-marinho de algodão, vista frontal">
        <h2><a href="/produtos/camiseta-azul">Camiseta básica azul-marinho</a></h2>
        <p><s>R$ 89,90</s> <strong>R$ 69,90</strong></p>
        <p>em até 2x de R$ 34,95 sem juros</p>
        <p>
          <meter value="4.5" min="0" max="5">4,5 de 5</meter>
          4,5 (132 avaliações)
        </p>
      </article>
    </li>
    <li>
      <article>
        <img src="/img/camiseta-branca.jpg" alt="Camiseta branca de algodão, vista frontal">
        <h2><a href="/produtos/camiseta-branca">Camiseta básica branca</a></h2>
        <p><strong>R$ 69,90</strong></p>
        <p>em até 2x de R$ 34,95 sem juros</p>
        <p>
          <meter value="4.8" min="0" max="5">4,8 de 5</meter>
          4,8 (98 avaliações)
        </p>
      </article>
    </li>
  </ul>
</main>""",
"code_explanation": [
"`<ul class=\"vitrine\">` com `<li>` por produto — a grade é uma lista, e seu tamanho é anunciado a quem navega por itens.",
"`<article>` em cada produto — cada item é conteúdo independente, com imagem, nome e preço.",
"`<h2>` com link no nome do produto — o título leva à página do produto e entra no sumário da vitrine.",
"`<s>R$ 89,90</s>` e `<strong>R$ 69,90</strong>` — preço antigo riscado e preço atual em destaque, com significado além da cor.",
"`<meter value=\"4.5\" min=\"0\" max=\"5\">` — a nota média como medida, acompanhada do texto com o número de avaliações.",
"Parcelamento em texto claro — a condição de pagamento aparece junto do preço, sem letras miúdas.",
],
"example2_title": "Aplicando na página de produto com opções de tamanho",
"example2_context": "Na página da camiseta, a pessoa escolhe tamanho e quantidade antes de adicionar ao carrinho. Os tamanhos são um grupo de radios com um tamanho esgotado devidamente comunicado, e o formulário envia com post.",
"code2": """<main>
  <h1>Camiseta básica azul-marinho</h1>
  <img src="/img/camiseta-azul.jpg" alt="Camiseta azul-marinho de algodão, vista frontal">
  <p><strong>R$ 69,90</strong> em até 2x de R$ 34,95 sem juros</p>

  <form action="/carrinho/adicionar" method="post">
    <fieldset>
      <legend>Tamanho</legend>
      <label><input type="radio" name="tamanho" value="p"> P</label>
      <label><input type="radio" name="tamanho" value="m" checked> M</label>
      <label><input type="radio" name="tamanho" value="g"> G</label>
      <label><input type="radio" name="tamanho" value="gg" disabled> GG (esgotado)</label>
    </fieldset>
    <label for="quantidade">Quantidade</label>
    <input id="quantidade" name="quantidade" type="number" min="1" max="10" value="1">
    <button type="submit">Adicionar ao carrinho</button>
  </form>
</main>""",
"example2_explanation": "O fieldset com legend nomeia a pergunta do tamanho, e cada radio tem seu rótulo clicável. O tamanho esgotado está disabled e dito em texto, não apenas esmaecido. O formulário usa post porque adicionar ao carrinho altera o estado da compra, e o botão declara a ação completa, sem ambiguidade sobre o que acontece ao clicar.",
"hands_on": [
"Crie a pasta da loja e monte a vitrine com o primeiro exemplo, adicionando um terceiro produto.",
"Monte a página de produto com o segundo exemplo e ligue a vitrine a ela pelo nome do produto.",
"Desabilite um tamanho e confira, com Tab, como os radios se comportam no teclado.",
"Esboce a página do carrinho como uma tabela de itens com quantidades e subtotais.",
"Monte a finalização em três fieldsets: identificação, entrega e pagamento, com autocomplete em cada campo.",
"Revise preços e condições: algum valor importante está escondido ou só indicado por cor?",
],
"exercise": "Estruture a página de carrinho de uma livraria: título, tabela com colunas de livro, quantidade e subtotal, dois itens com campos numéricos de quantidade rotulados, linha de total em destaque e dois botões, “Continuar comprando” como link para a vitrine e “Finalizar compra” como botão de envio de um formulário post. Inclua cabeçalhos de tabela com scope.",
"solution_code": """<main>
  <h1>Seu carrinho</h1>
  <form action="/finalizar" method="post">
    <table>
      <caption>Livros no carrinho</caption>
      <thead>
        <tr>
          <th scope="col">Livro</th>
          <th scope="col">Quantidade</th>
          <th scope="col">Subtotal</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <th scope="row">Dom Casmurro</th>
          <td>
            <label for="qtd-dom">Quantidade de Dom Casmurro</label>
            <input id="qtd-dom" name="qtd-dom" type="number" min="1" value="1">
          </td>
          <td>R$ 39,90</td>
        </tr>
        <tr>
          <th scope="row">Grande Sertão: Veredas</th>
          <td>
            <label for="qtd-sertao">Quantidade de Grande Sertão: Veredas</label>
            <input id="qtd-sertao" name="qtd-sertao" type="number" min="1" value="2">
          </td>
          <td>R$ 119,80</td>
        </tr>
      </tbody>
      <tfoot>
        <tr>
          <th scope="row" colspan="2">Total</th>
          <td><strong>R$ 159,70</strong></td>
        </tr>
      </tfoot>
    </table>
    <p><a href="/livros">Continuar comprando</a></p>
    <button type="submit">Finalizar compra</button>
  </form>
</main>""",
"solution_explanation": "O carrinho é uma tabela com caption, cabeçalhos com scope e total no tfoot, então cada valor é lido com seu contexto. Os campos de quantidade têm labels que nomeiam o livro correspondente, essenciais quando há vários campos iguais. Continuar comprando é link, porque navega; finalizar é submit, porque envia a compra.",
"challenge": "Adicione à página de produto uma seção de avaliações com três comentários em articles, cada um com nota em meter, nome do autor e data em time. Depois, inclua um formulário de avaliação com radio de 1 a 5 estrelas em fieldset e campo de comentário, seguindo a revisão de formulários acessíveis.",
"common_error": "Marcar o botão “Comprar” como link para uma página genérica, sem formulário, ou usar div clicável no lugar de botão. Adicionar ao carrinho é uma ação que muda estado: pede form com post e button de envio, operável por teclado e anunciado corretamente. Para diagnosticar, tente comprar só com Tab e Enter: se algum passo exige mouse, a estrutura está errada. A correção é trocar o elemento clicável por botão de verdade dentro do formulário de compra.",
"quiz": [
{"question": "Por que a vitrine de produtos é uma lista de articles?", "answer": "Porque são itens independentes dentro de um conjunto.", "explanation": "A lista anuncia quantos produtos há e cada article reúne imagem, nome, preço e link como unidade."},
{"question": "Por que adicionar ao carrinho usa method=\"post\"?", "answer": "Porque a ação altera o estado da compra.", "explanation": "Consultas, como busca, usam get; ações que mudam dados, como comprar, usam post."},
{"question": "Como comunicar um tamanho esgotado de forma acessível?", "answer": "Com o radio disabled e o texto “esgotado” no rótulo.", "explanation": "Só esmaecer a cor exclui quem não a percebe; o estado precisa existir em texto e na marcação."},
],
"summary": "A loja virtual se estrutura em vitrine, produto, carrinho e finalização, cada página com seu papel. Produtos são articles numa lista, preços e avaliações têm marcação com significado e opções de compra vivem em fieldsets. Clareza de preço e ações como botões de verdade constroem a confiança da compra.",
"next_bridge": "Na próxima aula, o projeto é uma plataforma de curso: catálogo, página de aula e área do aluno em HTML semântico.",
},
{
"number": 93,
"title": "Projeto: plataforma de curso (estrutura)",
"objective": "Você vai estruturar uma plataforma de curso com catálogo, página de curso, página de aula com vídeo e progresso do aluno. Ao final, saberá marcar trilhas, módulos e estados de conclusão de forma acessível.",
"explanation": [
"Uma plataforma de curso organiza aprendizado em camadas: o catálogo lista cursos, cada curso se divide em módulos, cada módulo em aulas, e o aluno acompanha o próprio progresso. Essa hierarquia pede marcação à altura: cursos como articles no catálogo, módulos como sections com título, aulas como itens de lista ordenada, porque a ordem importa numa trilha. A lista ordenada comunica a sequência e a posição de cada aula, informação que uma grade de cartões soltos esconde.",
"O progresso do aluno tem elemento próprio: progress, com value e max, acompanhado de texto como “7 de 20 aulas concluídas”. Aulas concluídas, atuais e futuras precisam ser distinguíveis em texto, e não só por cor ou ícone: um aria-current na aula atual e um texto visualmente escondido ou visível dizendo “concluída” resolvem. Ícones de cadeado para aulas bloqueadas também pedem texto equivalente, porque o desenho sozinho não diz nada a quem usa leitor de tela.",
"A página de aula concentra o conteúdo: título, vídeo com legendas e transcrição, texto de apoio, materiais para baixar e navegação para aula anterior e próxima. Essa navegação de sequência pode ser um nav nomeado, com links que dizem o destino, como “Próxima aula: Listas ordenadas”. Exercícios e questionários da aula reaproveitam os formulários acessíveis que você já domina, com fieldsets para cada pergunta de múltipla escolha e feedback em texto, não só em verde e vermelho.",
"Ao redor disso, a plataforma tem as páginas de conta: cadastro, login e perfil, com os autocomplete corretos de usuário e senha. O catálogo pede busca com o elemento search e filtros como grupos de checkbox em fieldset. Estruturar tudo isso em HTML, antes de qualquer comportamento, revela a arquitetura do produto: se a hierarquia de cursos, módulos e aulas está clara na marcação, o restante do sistema nasce organizado. É o mesmo raciocínio do site pessoal e da loja, aplicado ao ensino.",
],
"code": """<main>
  <h1>HTML do zero</h1>
  <p>Progresso do curso:
    <progress value="7" max="20">7 de 20 aulas</progress>
    7 de 20 aulas concluídas
  </p>

  <section>
    <h2>Módulo 1: Primeiros passos</h2>
    <ol>
      <li><a href="/cursos/html/aulas/1">O que é HTML</a> (concluída)</li>
      <li><a href="/cursos/html/aulas/2">Estrutura de um documento</a> (concluída)</li>
      <li><a href="/cursos/html/aulas/3" aria-current="page">Títulos e parágrafos</a> (aula atual)</li>
      <li><a href="/cursos/html/aulas/4">Listas e links</a></li>
    </ol>
  </section>

  <section>
    <h2>Módulo 2: Formulários</h2>
    <ol start="5">
      <li><a href="/cursos/html/aulas/5">A tag form</a></li>
      <li><a href="/cursos/html/aulas/6">Rótulos e campos</a> (bloqueada até concluir o módulo 1)</li>
    </ol>
  </section>
</main>""",
"code_explanation": [
"`<progress value=\"7\" max=\"20\">` com texto ao lado — o avanço é visível, anunciado e legível sem a barra.",
"`<section>` por módulo, com `<h2>` — cada agrupamento da trilha é nomeado pelo seu título.",
"`<ol>` para as aulas — a ordem da trilha faz parte do significado, e a numeração continua com start no módulo seguinte.",
"`(concluída)` e `(aula atual)` em texto — estados comunicados sem depender de cor ou ícone.",
"`aria-current=\"page\"` na aula atual — a posição na trilha também é declarada para tecnologias assistivas.",
"`(bloqueada até concluir o módulo 1)` — a regra do bloqueio é explicada, não só desenhada com cadeado.",
],
"example2_title": "Aplicando na página de uma aula com vídeo e exercício",
"example2_context": "A página da aula reúne vídeo legendado, transcrição, um exercício de múltipla escolha e a navegação de sequência. Tudo o que o aluno precisa está numa página só, com cada parte nomeada.",
"code2": """<main>
  <h1>Aula 3: Títulos e parágrafos</h1>
  <video controls poster="/img/capa-aula-3.jpg">
    <source src="/videos/aula-3.mp4" type="video/mp4">
    <track kind="captions" src="/legendas/aula-3.pt.vtt" srclang="pt"
           label="Português (legendas completas)" default>
  </video>
  <details>
    <summary>Transcrição da aula</summary>
    <p>Nesta aula, você aprende a hierarquia de títulos...</p>
  </details>

  <form action="/cursos/html/aulas/3/responder" method="post">
    <fieldset>
      <legend>Qual elemento marca o título principal da página?</legend>
      <label><input type="radio" name="resposta" value="h1"> h1</label>
      <label><input type="radio" name="resposta" value="title"> title</label>
      <label><input type="radio" name="resposta" value="header"> header</label>
    </fieldset>
    <button type="submit">Responder</button>
  </form>

  <nav aria-label="Navegação entre aulas">
    <a href="/cursos/html/aulas/2">Aula anterior: Estrutura de um documento</a>
    <a href="/cursos/html/aulas/4">Próxima aula: Listas e links</a>
  </nav>
</main>""",
"example2_explanation": "O vídeo segue o padrão de mídia acessível, com captions em português e transcrição recolhida em details. A pergunta do exercício é um fieldset com legend, então cada alternativa é anunciada junto da pergunta. A navegação entre aulas é um nav nomeado com links que dizem o destino completo, sem depender de setas desenhadas.",
"hands_on": [
"Crie a página do curso com o primeiro exemplo e confira o progress e as listas de aulas.",
"Marque mais duas aulas como concluídas e ajuste o value do progress e o texto ao lado.",
"Monte a página de aula com o segundo exemplo, usando um vídeo qualquer e legendas simples.",
"Adicione ao catálogo um search e um filtro de nível com checkboxes em fieldset.",
"Crie as páginas de login e cadastro com autocomplete de usuário e senhas corretos.",
"Navegue pela trilha só com o teclado e verifique se estados e bloqueios fazem sentido sem ver cores.",
],
"exercise": "Estruture o catálogo de uma plataforma com busca e três cursos. Inclua search com formulário get e label, uma lista de cursos em que cada um é article com título linkado, descrição, carga horária em texto e nível, e um filtro de nível com checkboxes em fieldset com legend. A página deve ter h1 e navegação principal nomeada.",
"solution_code": """<header>
  <nav aria-label="Principal">
    <ul>
      <li><a href="/">Início</a></li>
      <li><a href="/cursos" aria-current="page">Cursos</a></li>
      <li><a href="/entrar">Entrar</a></li>
    </ul>
  </nav>
</header>
<main>
  <h1>Catálogo de cursos</h1>
  <search>
    <form action="/cursos" method="get">
      <label for="busca">Buscar curso</label>
      <input id="busca" name="q" type="search">
      <button type="submit">Buscar</button>
    </form>
  </search>

  <form action="/cursos" method="get">
    <fieldset>
      <legend>Nível</legend>
      <label><input type="checkbox" name="nivel" value="iniciante"> Iniciante</label>
      <label><input type="checkbox" name="nivel" value="intermediario"> Intermediário</label>
      <label><input type="checkbox" name="nivel" value="avancado"> Avançado</label>
    </fieldset>
    <button type="submit">Aplicar filtros</button>
  </form>

  <ul>
    <li>
      <article>
        <h2><a href="/cursos/html">HTML do zero</a></h2>
        <p>Estrutura e semântica de páginas, do primeiro arquivo ao projeto final.</p>
        <p>Carga horária: 20 horas · Nível: iniciante</p>
      </article>
    </li>
    <li>
      <article>
        <h2><a href="/cursos/css">CSS na prática</a></h2>
        <p>Layout, cores e responsividade para deixar suas páginas profissionais.</p>
        <p>Carga horária: 24 horas · Nível: iniciante</p>
      </article>
    </li>
    <li>
      <article>
        <h2><a href="/cursos/js">JavaScript essencial</a></h2>
        <p>Lógica, DOM e eventos para dar vida às suas páginas.</p>
        <p>Carga horária: 30 horas · Nível: intermediário</p>
      </article>
    </li>
  </ul>
</main>""",
"solution_explanation": "O catálogo combina busca marcada com search, filtro de nível como grupo de checkboxes nomeado e a lista de cursos como articles com título linkado, descrição, carga horária e nível em texto. Busca e filtro usam get, porque são consultas que podem virar endereço compartilhável. A navegação principal marca Cursos como página atual.",
"challenge": "Desenhe a área do aluno: uma página com os cursos em andamento, cada um com progress, última aula acessada e link para continuar de onde parou. Inclua também uma seção de certificados conquistados, com datas em time, e reflita sobre quais informações precisam estar em texto além dos ícones.",
"common_error": "Indicar aula concluída, atual e bloqueada apenas com cores e ícones, como um visto verde e um cadeado. Quem não enxerga cores ou usa leitor de tela perde o estado de cada aula e não sabe onde parou. Para diagnosticar, leia a lista de aulas como texto puro: se os estados somem, eles só existiam no desenho. A correção é escrever o estado em texto junto do link e usar aria-current na aula atual.",
"quiz": [
{"question": "Por que as aulas de um módulo vão numa lista ordenada?", "answer": "Porque a sequência da trilha faz parte do significado.", "explanation": "A ordem e a posição de cada aula são informação; a ol comunica isso, e o start continua a numeração entre módulos."},
{"question": "Como mostrar o progresso do aluno de forma acessível?", "answer": "Com progress acompanhado de texto, como “7 de 20 aulas”.", "explanation": "A barra sozinha não diz os números; o texto ao lado garante a informação para todos."},
{"question": "Por que busca e filtros do catálogo usam get?", "answer": "Porque são consultas que podem virar endereço compartilhável.", "explanation": "O resultado filtrado pode ser salvo e compartilhado pela URL, sem alterar dados da plataforma."},
],
"summary": "A plataforma de curso se estrutura em catálogo, curso com módulos e aulas ordenadas, página de aula com mídia acessível e exercícios em fieldsets. Progresso usa progress com texto, e estados das aulas são escritos, não só desenhados. A hierarquia clara na marcação organiza todo o produto.",
"next_bridge": "Na próxima aula, voltamos às revisões: semântica e landmarks conferidos com uma lista de auditoria enxuta e prática.",
},
{
"number": 94,
"title": "Revisão de semântica e landmarks",
"objective": "Você vai consolidar a revisão de semântica com uma lista de conferência rápida para qualquer página. Ao final, saberá identificar os cinco problemas estruturais mais comuns e corrigi-los em minutos.",
"explanation": [
"Esta revisão condensa o que você praticou na auditoria de semântica numa rotina rápida, daquelas que cabem antes de publicar qualquer página. O primeiro passo é listar os landmarks: deve haver um header, um main, um footer e os navs necessários, cada um nomeado se houver mais de um do mesmo tipo. Se a lista mostrar dois mains, nenhum main ou três navs sem nome, a estrutura já pede correção antes de qualquer outro detalhe.",
"O segundo passo é ler o sumário de títulos em sequência, do h1 aos h3, como se fosse o índice de um livro. Um único h1 nomeando a página, h2 abrindo as grandes seções e nenhum salto de nível por motivos visuais. Títulos vagos como “Saiba mais” ou frases de apoio marcadas como título aparecem nessa leitura como ruído. Se o sumário, sozinho, conta o que a página contém, a hierarquia está saudável; se ele confunde, é hora de renomear e reordenar.",
"O terceiro passo é caçar divs e spans que escondem significado: o bloco que é na verdade um article, a lista disfarçada de parágrafos com travessões, o botão que é uma div clicável, o menu de ações que virou nav. A pergunta continua sendo se existe um elemento que diz melhor o que aquilo é. Nem toda div é erro, mas toda div merece a pergunta. O mesmo vale para section sem título e aside sem relação com o conteúdo principal.",
"O quarto passo confere os significados finos: datas em time com datetime, endereços em address, citações em blockquote, ênfase com strong e em, imagens com alt que descreve função e não só aparência. Feche com o teste de navegação: pule pelos landmarks e pelos títulos usando o painel de acessibilidade ou um leitor de tela, e tente responder onde você está e o que a página oferece. Se as respostas vêm rápido, a semântica está cumprindo seu papel de mapa.",
],
"code": """<!-- Antes: tudo div, nenhum significado -->
<div class="topo">
  <div class="menu">Início | Produtos | Contato</div>
</div>
<div class="conteudo">
  <div class="titulo-grande">Nossos produtos</div>
  <div class="produto">Camiseta — R$ 69,90</div>
  <div class="produto">Boné — R$ 49,90</div>
</div>
<div class="rodape">Loja Exemplo, 2026</div>

<!-- Depois: cada região declara o que é -->
<header>
  <nav aria-label="Principal">
    <ul>
      <li><a href="/">Início</a></li>
      <li><a href="/produtos" aria-current="page">Produtos</a></li>
      <li><a href="/contato">Contato</a></li>
    </ul>
  </nav>
</header>
<main>
  <h1>Nossos produtos</h1>
  <ul>
    <li><article><h2>Camiseta</h2><p>R$ 69,90</p></article></li>
    <li><article><h2>Boné</h2><p>R$ 49,90</p></article></li>
  </ul>
</main>
<footer>
  <p><small>Loja Exemplo, 2026</small></p>
</footer>""",
"code_explanation": [
"A versão “antes” usa div para tudo — visualmente montável, mas sem mapa nenhum para tecnologias assistivas.",
"`<header>` e `<nav aria-label=\"Principal\">` — topo e navegação viram regiões nomeadas e alcançáveis.",
"`<main>` com `<h1>` — o conteúdo principal e o título da página aparecem no sumário e nos landmarks.",
"`<ul>` com `<article>` por produto — conjunto e itens independentes, cada um com seu h2.",
"`aria-current=\"page\"` em Produtos — a página atual é declarada, não só destacada por cor.",
"`<footer>` no lugar da div de rodapé — fecha o documento com a região esperada.",
],
"example2_title": "Aplicando a lista de conferência numa página de evento",
"example2_context": "Antes de publicar a página de um festival, a equipe roda a revisão rápida: landmarks, sumário de títulos, divs suspeitas e significados finos. Em quinze minutos, três problemas aparecem e são corrigidos.",
"code2": """<main>
  <h1>Festival de Inverno 2026</h1>
  <section>
    <h2>Programação</h2>
    <ul>
      <li>
        <article>
          <h3>Show de abertura</h3>
          <p><time datetime="2026-07-10T20:00">10 de julho, às 20h</time></p>
          <p>Palco principal, com a banda convidada.</p>
        </article>
      </li>
      <li>
        <article>
          <h3>Feira de artesanato</h3>
          <p><time datetime="2026-07-11T09:00">11 de julho, às 9h</time></p>
          <p>Praça central, entrada gratuita.</p>
        </article>
      </li>
    </ul>
  </section>
  <section>
    <h2>Como chegar</h2>
    <address>Praça Central, Centro — Cidade Exemplo</address>
  </section>
</main>""",
"example2_explanation": "A revisão confirmou um único h1, seções nomeadas por h2 e atrações como articles com h3, formando um sumário limpo: festival, programação, cada atração, como chegar. As datas ganharam time com datetime completo, incluindo a hora, e o endereço saiu do parágrafo comum para o address. Nenhuma mudança visual, toda a estrutura mais legível para máquinas e pessoas.",
"hands_on": [
"Pegue uma página sua e liste os landmarks pelo painel de acessibilidade do navegador.",
"Escreva o sumário de títulos em sequência e leia como índice: ele resume a página?",
"Procure no código por div e pergunte de cada uma se existe elemento mais específico.",
"Confira datas, endereços e citações: estão em time, address e blockquote?",
"Corrija os três problemas mais claros que encontrar e repita a lista de landmarks.",
"Guarde sua lista de conferência num arquivo de texto para reusar em todo projeto.",
],
"exercise": "Reescreva semanticamente este esqueleto descrito em palavras: uma div de topo com links soltos separados por barras; uma div de conteúdo com um texto grande fazendo papel de título, dois blocos de notícia com título menor e data escrita à mão; uma div lateral com avisos; e uma div de rodapé. Entregue a versão com landmarks, hierarquia de títulos, articles e time com datetime.",
"solution_code": """<header>
  <nav aria-label="Principal">
    <ul>
      <li><a href="/">Início</a></li>
      <li><a href="/noticias" aria-current="page">Notícias</a></li>
      <li><a href="/contato">Contato</a></li>
    </ul>
  </nav>
</header>
<main>
  <h1>Notícias do bairro</h1>
  <article>
    <h2>Praça ganha nova iluminação</h2>
    <p><time datetime="2026-12-08">8 de dezembro de 2026</time></p>
    <p>As luminárias de LED foram instaladas nesta semana.</p>
  </article>
  <article>
    <h2>Biblioteca amplia horário</h2>
    <p><time datetime="2026-12-09">9 de dezembro de 2026</time></p>
    <p>A partir de janeiro, a biblioteca abre também aos sábados.</p>
  </article>
</main>
<aside aria-label="Avisos">
  <h2>Avisos</h2>
  <p>Coleta de lixo especial na sexta-feira.</p>
</aside>
<footer>
  <p><small>Jornal do Bairro, 2026</small></p>
</footer>""",
"solution_explanation": "Os links soltos viraram nav nomeado com lista, o texto grande virou h1 dentro do main, cada notícia virou article com h2 e data em time com datetime, a lateral virou aside nomeado e o rodapé, footer. O sumário resultante, notícias, cada manchete e avisos, descreve a página sem esforço.",
"challenge": "Rode a lista de conferência completa na página inicial de um site grande que você usa e anote: quantos landmarks, qual o sumário de títulos e um exemplo de significado bem ou mal marcado. Compare com uma página sua e liste o que você faria diferente nos dois casos.",
"common_error": "Ter dois elementos main na mesma página, geralmente ao copiar um bloco de conteúdo de outra página sem ajustar a estrutura. O salto para o conteúdo principal fica ambíguo e a navegação por landmarks mostra duas regiões principais concorrentes. Para diagnosticar, conte as ocorrências de main no código: deve haver uma só visível. A correção é transformar o segundo em section ou article, conforme o conteúdo que ele guarda.",
"quiz": [
{"question": "Qual é o primeiro passo da revisão rápida de semântica?", "answer": "Listar os landmarks e conferir se estão únicos e nomeados.", "explanation": "Header, main, footer e navs nomeados formam o mapa da página; problemas aí afetam toda a navegação."},
{"question": "O que o sumário de títulos deve conseguir fazer sozinho?", "answer": "Resumir o conteúdo da página, como um índice.", "explanation": "Se a sequência de títulos conta a estrutura, a hierarquia está saudável; se confunde, há títulos vagos ou níveis pulados."},
{"question": "Toda div numa página é um erro de semântica?", "answer": "Não; div serve para agrupar sem significado próprio.", "explanation": "O erro é usar div onde existe elemento que declara melhor a função, como article, nav ou button."},
],
"summary": "A revisão rápida confere landmarks únicos e nomeados, sumário de títulos coerente, divs que escondem significado e detalhes como time e address. Quinze minutos dessa rotina antes de publicar evitam os problemas estruturais mais comuns. Semântica revisada é página que se explica sozinha.",
"next_bridge": "Na próxima aula, a revisão rápida é dos formulários: a lista de conferência enxuta para auditar qualquer campo em minutos.",
},
{
"number": 95,
"title": "Revisão de formulários",
"objective": "Você vai consolidar a revisão de formulários numa lista de conferência rápida: rótulos, tipos, agrupamentos, instruções, erros e envio. Ao final, saberá auditar um formulário desconhecido e priorizar as correções.",
"explanation": [
"A revisão rápida de um formulário começa pelo teste dos rótulos: clique em cada label e veja se o foco vai para o campo certo; depois, leia os rótulos em sequência e pergunte se eles, sozinhos, explicam o que preencher. Campo sem label, label sem for ou placeholder fazendo papel de rótulo são os defeitos mais frequentes e os mais fáceis de corrigir. Em seguida, confira os tipos: e-mail, telefone, data e número com seus tipos próprios, abrindo o teclado certo no celular e validando o formato de graça.",
"O segundo olhar é para os agrupamentos e instruções. Radios e checkboxes relacionados estão em fieldset com legend que faz a pergunta? Formatos esperados, regras de senha e campos obrigatórios são explicados antes, em texto associado com aria-describedby? O autocomplete declara o significado de cada dado pessoal, com current-password e new-password nos lugares certos? Um formulário que só explica as regras depois do erro está pedindo para ser abandonado no meio.",
"O terceiro olhar é para o erro e o envio. Tente enviar vazio, enviar com e-mail inválido e observe: a mensagem diz o que corrigir, em texto, associada ao campo, sem apagar o que já foi digitado? O botão de envio declara a ação, como “Enviar inscrição”, e botões secundários não enviam por acidente? Em formulários longos, há etapas agrupadas e revisão antes do envio final? Cada resposta negativa vira um item de correção, ordenado pelo impacto em quem preenche.",
"Feche com o teste do teclado e o teste do celular. Preencha tudo só com Tab, setas e Enter, conferindo foco visível e ordem lógica. Depois, imagine a tela pequena: campos com tamanho confortável, rótulos acima dos campos e nada essencial escondido. Essa rotina de poucos minutos, repetida em todo formulário que você construir, transforma acessibilidade de tarefa especial em hábito, que é onde ela realmente funciona.",
],
"code": """<!-- Formulário revisado: cada item da lista conferido -->
<form action="/cadastro-evento" method="post">
  <h2>Cadastro para o evento</h2>
  <p>Campos marcados com * são obrigatórios.</p>

  <label for="nome">Nome completo *</label>
  <input id="nome" name="nome" autocomplete="name" required>

  <label for="email">E-mail *</label>
  <input id="email" name="email" type="email" autocomplete="email" required>

  <fieldset>
    <legend>Você participará de qual forma? *</legend>
    <label><input type="radio" name="formato" value="presencial" required> Presencial</label>
    <label><input type="radio" name="formato" value="online"> Online</label>
  </fieldset>

  <label for="senha">Crie uma senha *</label>
  <input id="senha" name="senha" type="password" autocomplete="new-password"
         minlength="10" required aria-describedby="ajuda-senha">
  <p id="ajuda-senha">Pelo menos 10 caracteres, com letras e números.</p>

  <button type="submit">Concluir cadastro</button>
</form>""",
"code_explanation": [
"Aviso de obrigatórios antes dos campos — a regra do asterisco é conhecida desde o início.",
"`<label for>` em todos os campos — clique no rótulo foca o campo, e o nome acessível está garantido.",
"`type=\"email\"` e `type=\"password\"` — teclado adequado e validação nativa de formato.",
"`<fieldset>` com `<legend>` em forma de pergunta — cada opção de formato é anunciada com seu contexto.",
"`autocomplete=\"new-password\"` com ajuda associada — o gerenciador sugere senha forte e a regra aparece antes do erro.",
"`<button type=\"submit\">Concluir cadastro</button>` — o envio declara exatamente o que acontece.",
],
"example2_title": "Aplicando a revisão num formulário de agendamento de consulta",
"example2_context": "Uma clínica revisa o agendamento online e encontra três problemas: campo de telefone como texto comum, convênios como radios sem agrupamento e botão escrito apenas “OK”. A versão corrigida resolve os três sem mudar o visual.",
"code2": """<form action="/agendar" method="post">
  <h2>Agende sua consulta</h2>
  <label for="paciente">Nome do paciente *</label>
  <input id="paciente" name="paciente" autocomplete="name" required>

  <label for="telefone">Telefone com DDD *</label>
  <input id="telefone" name="telefone" type="tel" autocomplete="tel" required>

  <fieldset>
    <legend>Convênio</legend>
    <label><input type="radio" name="convenio" value="particular" checked> Particular</label>
    <label><input type="radio" name="convenio" value="plano-a"> Plano A</label>
    <label><input type="radio" name="convenio" value="plano-b"> Plano B</label>
  </fieldset>

  <label for="data">Data preferida *</label>
  <input id="data" name="data" type="date" required>

  <button type="submit">Solicitar agendamento</button>
</form>""",
"example2_explanation": "O telefone virou type=\"tel\" com autocomplete, abrindo o teclado numérico no celular. Os convênios ganharam fieldset com legend, então a pergunta acompanha cada opção. E o botão passou de “OK” para “Solicitar agendamento”, dizendo o que acontece ao clicar e combinando com o fato de a clínica confirmar depois.",
"hands_on": [
"Pegue um formulário seu e clique em cada rótulo, conferindo o foco campo a campo.",
"Envie o formulário vazio e com dados inválidos, anotando como os erros são comunicados.",
"Confira os tipos de cada campo e troque os que estiverem genéricos demais.",
"Procure grupos de radios e checkboxes sem fieldset e agrupe com legend em forma de pergunta.",
"Preencha tudo só com o teclado e anote qualquer ponto em que o foco se perde.",
"Reescreva os textos de botões vagos para declarar a ação completa.",
],
"exercise": "Audite e corrija um formulário de newsletter descrito assim: campo de e-mail só com placeholder, checkbox de aceite sem label ligado, campo de nome sem autocomplete e botão “OK”. Entregue a versão corrigida com labels, tipos, autocomplete, agrupamento se necessário e botão descritivo, mantendo o formulário curto.",
"solution_code": """<form action="/newsletter" method="post">
  <h2>Receba nossas novidades</h2>
  <label for="nome">Seu nome</label>
  <input id="nome" name="nome" autocomplete="name">
  <label for="email">Seu e-mail *</label>
  <input id="email" name="email" type="email" autocomplete="email" required>
  <label>
    <input type="checkbox" name="aceite" required>
    Aceito receber e-mails com novidades e promoções *
  </label>
  <button type="submit">Assinar newsletter</button>
</form>""",
"solution_explanation": "O placeholder virou label permanente, o nome ganhou autocomplete, o checkbox foi envolvido pelo seu label, tornando o texto clicável e associado, e o botão passou a dizer “Assinar newsletter”. O aceite obrigatório está marcado no texto e no atributo, sem depender só da caixa de seleção.",
"challenge": "Escolha um formulário real de um site que você usa e rode a lista de conferência completa, anotando um acerto e dois problemas, com a correção em HTML de cada problema. Guarde a auditoria junto da sua lista de conferência para comparar com revisões futuras.",
"common_error": "Deixar o botão principal como type=\"button\" ou usar um link estilizado como botão de envio, por medo do comportamento padrão do formulário. O resultado é um envio que não responde ao Enter, não dispara a validação nativa e confunde tecnologias assistivas. Para diagnosticar, aperte Enter dentro de um campo: se nada acontece num formulário que deveria enviar, suspeite do botão. A correção é button type=\"submit\" de verdade, deixando o navegador cuidar do envio e da validação.",
"quiz": [
{"question": "Qual é o teste mais rápido para conferir rótulos?", "answer": "Clicar em cada label e ver se o foco vai ao campo certo.", "explanation": "Se o clique não foca o campo, a ligação for e id está quebrada ou ausente, e o nome acessível pode estar comprometido."},
{"question": "Por que a regra da senha deve aparecer antes do campo ser preenchido?", "answer": "Para a pessoa acertar de primeira, sem descobrir pelo erro.", "explanation": "Instrução associada com aria-describedby evita tentativas frustradas e abandono no meio do cadastro."},
{"question": "O que o teste do teclado revela num formulário?", "answer": "Foco invisível, ordem ilógica e controles inalcançáveis.", "explanation": "Preencher só com Tab e setas expõe os mesmos obstáculos de quem navega sem mouse todos os dias."},
],
"summary": "A revisão rápida de formulários confere rótulos clicáveis, tipos adequados, agrupamentos com legend, instruções antes do erro, autocomplete correto e botão que declara a ação. Os testes de envio inválido e de teclado fecham a rotina. Repetida sempre, ela vira hábito e não tarefa especial.",
"next_bridge": "Na próxima aula, a revisão rápida é de mídia e acessibilidade: imagens, vídeos, foco e contraste conferidos numa passada só.",
},
{
"number": 96,
"title": "Revisão de mídia e acessibilidade",
"objective": "Você vai consolidar a revisão de mídia e acessibilidade: textos alternativos, legendas, foco visível, contraste e movimento. Ao final, saberá passar uma página pelo crivo completo em poucos minutos.",
"explanation": [
"A revisão de mídia começa pelas imagens. Cada img precisa de uma decisão consciente sobre o alt: imagem informativa ganha descrição da função ou do conteúdo essencial; imagem decorativa ganha alt vazio, para ser ignorada; imagem que é link descreve o destino, e não a aparência. O teste rápido é ler a página substituindo cada imagem pelo seu alt: se o texto continua fazendo sentido e nada importante some, as descrições estão boas. Alt genérico como “imagem” ou o nome do arquivo reprova nesse teste na hora.",
"Vídeos e áudios entram na segunda passada: controls nativos, captions no idioma do conteúdo, transcrição publicada e nada de reprodução automática com som. Se um gráfico ou texto importante aparece só dentro do vídeo, esse conteúdo precisa existir também em texto na página. Pergunte de cada mídia: o que ela comunica por som e por imagem, e onde está o equivalente em texto? Se a resposta for “em lugar nenhum”, a mídia está excluindo alguém.",
"A terceira passada é da interação: navegue pela página só com o teclado e observe se o foco está sempre visível, se a ordem acompanha o visual e se dá para operar menus, diálogos e reprodutores sem mouse. Confira também o link para pular ao conteúdo no início da página e se nenhum tabindex positivo bagunça a ordem natural. Elementos clicáveis devem ser links e botões de verdade; div com clique é um obstáculo esperando para ser encontrado por quem usa teclado.",
"Feche com a leitura visual: contraste suficiente entre texto e fundo, tamanho de fonte confortável, nada comunicado só por cor e respeito a quem prefere movimento reduzido, evitando animações e vídeos que se movem sozinhos sem controle. Embora contraste e movimento sejam temas de CSS, a estrutura em HTML prepara o terreno, com texto de verdade em vez de texto dentro de imagem. Essa passada completa, repetida a cada página, é o que separa acessibilidade de enfeite.",
],
"code": """<!-- Mídia revisada: cada imagem com decisão de alt -->
<article>
  <h2>Mutirão planta 100 mudas no parque</h2>
  <img src="/img/mutirao.jpg"
       alt="Voluntários plantando mudas em fileira no parque, com enxadas e regadores">
  <p>Moradores do bairro se reuniram no sábado para o plantio.</p>

  <img src="/img/divisor-folhas.png" alt="">

  <p>
    <a href="/galeria/mutirao">
      <img src="/img/miniatura-galeria.jpg" alt="Ver todas as fotos do mutirão">
    </a>
  </p>

  <video controls poster="/img/capa-mutirao.jpg">
    <source src="/videos/mutirao.mp4" type="video/mp4">
    <track kind="captions" src="/legendas/mutirao.pt.vtt" srclang="pt"
           label="Português (legendas completas)" default>
  </video>
  <details>
    <summary>Transcrição do vídeo</summary>
    <p>[sons de pás e conversas] Coordenadora: hoje plantamos cem mudas...</p>
  </details>
</article>""",
"code_explanation": [
"Primeira imagem com alt descritivo — comunica a cena essencial para quem não a vê.",
"`alt=\"\"` na imagem decorativa — o divisor de folhas é ignorado por leitores de tela, como deve ser.",
"Imagem-link com alt de destino — “Ver todas as fotos” diz para onde o clique leva, não o que a miniatura mostra.",
"`<video controls>` com captions em português — reprodução operável por teclado e legendas completas.",
"Transcrição em `<details>` — o conteúdo do vídeo existe em texto, a um clique de distância.",
"Nenhuma reprodução automática — quem visita decide quando o som e o movimento começam.",
],
"example2_title": "Aplicando a revisão numa página de produto com gráfico",
"example2_context": "Uma página de produto exibia um gráfico de economia apenas como imagem, sem dados em texto. A revisão mantém o gráfico para quem vê e acrescenta a tabela de dados equivalente logo abaixo, visível para todos.",
"code2": """<figure>
  <img src="/img/grafico-economia.png"
       alt="Gráfico de barras da economia mensal, detalhado na tabela a seguir">
  <figcaption>Economia estimada por mês de uso</figcaption>
</figure>
<table>
  <caption>Dados do gráfico de economia</caption>
  <thead>
    <tr><th scope="col">Mês</th><th scope="col">Economia</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">Janeiro</th><td>R$ 42</td></tr>
    <tr><th scope="row">Fevereiro</th><td>R$ 47</td></tr>
    <tr><th scope="row">Março</th><td>R$ 51</td></tr>
  </tbody>
</table>""",
"example2_explanation": "O alt do gráfico avisa que os dados estão na tabela seguinte, em vez de tentar descrever cada barra numa frase só. A tabela, com caption e cabeçalhos com scope, entrega os mesmos números de forma navegável e pesquisável. Gráfico e tabela contam a mesma história em formatos diferentes, e nenhum visitante fica com a versão resumida.",
"hands_on": [
"Pegue uma página sua com imagens e leia o texto substituindo cada imagem pelo seu alt.",
"Classifique cada imagem como informativa, decorativa ou link e ajuste os alts conforme a função.",
"Confira vídeos e áudios: controls, captions no idioma certo e transcrição publicada.",
"Navegue pela página só com Tab e anote onde o foco some ou a ordem confunde.",
"Procure informações comunicadas só por cor e acrescente o texto equivalente.",
"Verifique se há reprodução automática ou movimento sem controle e remova ou ofereça pausa.",
],
"exercise": "Revise e corrija a mídia de uma página de receita descrita assim: foto do prato com alt=\"foto\", imagem decorativa de talheres com alt=\"talheres decorativos\", vídeo do preparo sem legendas nem transcrição e um link só com imagem de seta sem texto. Entregue o trecho corrigido com alts adequados à função, captions, transcrição resumida e link nomeado.",
"solution_code": """<article>
  <h2>Bolo de cenoura com cobertura</h2>
  <img src="/img/bolo-pronto.jpg"
       alt="Bolo de cenoura fatiado, com cobertura de chocolate escorrendo">
  <img src="/img/talheres.png" alt="">
  <video controls poster="/img/capa-bolo.jpg">
    <source src="/videos/bolo.mp4" type="video/mp4">
    <track kind="captions" src="/legendas/bolo.pt.vtt" srclang="pt"
           label="Português (legendas completas)" default>
  </video>
  <details>
    <summary>Transcrição do vídeo</summary>
    <p>[som da batedeira] Hoje fazemos o bolo de cenoura...</p>
  </details>
  <p><a href="/receitas">Voltar para todas as receitas</a></p>
</article>""",
"solution_explanation": "A foto do prato ganhou descrição do conteúdo, a imagem decorativa ficou com alt vazio para ser ignorada, o vídeo recebeu captions em português e transcrição, e o link de seta virou texto que diz o destino. Cada correção segue a função do elemento, que é o critério central da revisão de mídia.",
"challenge": "Passe a revisão completa numa página real que você visita: anote uma imagem com alt bem resolvido, uma mídia sem equivalente em texto e um obstáculo de teclado, se houver. Para cada problema, escreva a correção em HTML como se a página fosse sua.",
"common_error": "Preencher o alt de imagem decorativa com descrição detalhada, como “divisor dourado com folhas e arabescos”. Quem usa leitor de tela é obrigado a ouvir enfeite no meio do conteúdo, e a leitura vira ruído. Para diagnosticar, pergunte de cada imagem: se ela sumisse, alguma informação se perderia? Se não, o alt é vazio. A correção é alt=\"\" nas decorativas e descrição caprichada apenas nas informativas.",
"quiz": [
{"question": "Qual alt deve ter uma imagem puramente decorativa?", "answer": "Alt vazio, alt=\"\".", "explanation": "Assim ela é ignorada por leitores de tela, em vez de interromper a leitura com descrição de enfeite."},
{"question": "O que o alt de uma imagem que é link deve descrever?", "answer": "O destino do link.", "explanation": "Quem navega precisa saber para onde o clique leva, e não a aparência da imagem clicável."},
{"question": "Qual pergunta resume a revisão de um vídeo?", "answer": "Onde está o equivalente em texto do que ele comunica?", "explanation": "Captions e transcrição garantem que som e imagem tenham caminho equivalente para quem não ouve ou não vê."},
],
"summary": "A revisão de mídia decide o alt pela função de cada imagem, exige captions e transcrição para vídeos e áudios e confere foco, teclado e informação só por cor. O teste de ler a página trocando imagens pelos alts expõe os problemas em minutos. Acessibilidade, aqui, é equivalente em texto para tudo o que é som e imagem.",
"next_bridge": "Na próxima aula, você junta todas as revisões numa auditoria completa de uma página real, do head ao rodapé.",
},
{
"number": 97,
"title": "Auditoria completa de uma página real",
"objective": "Você vai auditar uma página inteira com método: estrutura, títulos, formulários, mídia, links, desempenho e SEO. Ao final, saberá produzir um relatório de problemas priorizados, com correções concretas em HTML.",
"explanation": [
"Auditar uma página real é aplicar, em ordem, tudo o que as revisões anteriores treinaram isoladamente. Comece pelo documento: doctype, lang correto, charset no início do head, viewport para o celular e title único e descritivo. Depois, os landmarks e o sumário de títulos, que revelam a estrutura em um minuto. Essa primeira passada, só de leitura de código e painel de acessibilidade, já encontra a maioria dos problemas estruturais sem precisar de ferramenta alguma.",
"A segunda passada é de interação: navegue só com o teclado do início ao fim, opere menus, diálogos e formulários, e tente enviar dados inválidos para ver como os erros são comunicados. Confira rótulos, agrupamentos, autocomplete e botões. A terceira passada é de mídia e conteúdo: alts pela função, captions e transcrições, links com texto significativo, nada comunicado só por cor e linguagem clara nos títulos e chamadas. Cada problema encontrado ganha uma anotação curta: onde está, quem é afetado e como corrigir.",
"A quarta passada olha para fora da página: description e canonical coerentes, Open Graph completo, imagens com dimensões e carregamento preguiçoso onde fizer sentido, scripts e estilos em arquivos externos e, se houver, a política de segurança declarada. Também vale abrir a página no celular ou no modo responsivo e conferir se nada estoura a tela e se os alvos de toque são confortáveis. Desempenho e SEO entram na auditoria porque página lenta e invisível também exclui pessoas.",
"O relatório final organiza os achados por impacto, não por ordem de descoberta: primeiro o que impede o uso, como formulário sem rótulos ou foco invisível; depois o que atrapalha, como titles repetidos; por fim, refinamentos. Para cada item, a correção em HTML acompanha o diagnóstico, porque auditoria boa não é lista de reclamações, é plano de conserto. Quem recebe o relatório deve conseguir corrigir item a item, na ordem, e ver a página melhorar a cada passo.",
],
"code": """<!-- Trecho auditado: página de contato de uma clínica -->
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Contato | Clínica Sorriso</title>
  <meta name="description"
        content="Fale com a Clínica Sorriso: agende consultas,
                 tire dúvidas e veja como chegar.">
  <link rel="canonical" href="https://exemplo.com/contato">
</head>
<body>
  <a href="#conteudo">Pular para o conteúdo</a>
  <header>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/">Início</a></li>
        <li><a href="/contato" aria-current="page">Contato</a></li>
      </ul>
    </nav>
  </header>
  <main id="conteudo">
    <h1>Contato</h1>
    <form action="/contato" method="post">
      <label for="nome">Seu nome *</label>
      <input id="nome" name="nome" autocomplete="name" required>
      <label for="mensagem">Mensagem *</label>
      <textarea id="mensagem" name="mensagem" rows="5" required></textarea>
      <button type="submit">Enviar mensagem</button>
    </form>
  </main>
  <footer>
    <address>Av. Central, 900 — Centro</address>
  </footer>
</body>
</html>""",
"code_explanation": [
"`lang=\"pt-BR\"`, charset e viewport — a base do documento está declarada e correta.",
"`<title>` e `description` próprios da página de contato — nada de repetir o head da página inicial.",
"`<link rel=\"canonical\">` — endereço oficial declarado para os buscadores.",
"Link “Pular para o conteúdo” apontando para `#conteudo` — quem usa teclado chega direto ao main.",
"`<nav aria-label=\"Principal\">` com `aria-current=\"page\"` — navegação nomeada e página atual indicada.",
"Formulário com labels, autocomplete e botão descritivo — a revisão de formulários aprovada neste trecho.",
"`<address>` no footer — o endereço da clínica marcado como informação de contato.",
],
"example2_title": "Aplicando o relatório numa página de restaurante",
"example2_context": "A auditoria da página de um restaurante encontrou quatro problemas. O relatório os ordena por impacto e já entrega a correção de cada um, para a equipe consertar na sequência sem precisar interpretar diagnósticos vagos.",
"code2": """<!-- Relatório de auditoria (resumo)
1. CRÍTICO: formulário de reserva sem labels (só placeholder).
   Correção: label ligado por for/id em cada campo.
2. CRÍTICO: foco invisível ao navegar com Tab no menu.
   Correção: não remover o outline; estilizar :focus-visible no CSS.
3. IMPORTANTE: title repetido em todas as páginas ("Restaurante").
   Correção: title próprio por página, ex. "Cardápio | Restaurante Sabor".
4. REFINAMENTO: fotos dos pratos com alt="foto".
   Correção: descrever cada prato, ex. alt="Risoto de cogumelos servido em prato fundo".
-->""",
"example2_explanation": "O relatório separa o que impede o uso, formulário sem rótulos e foco invisível, do que atrapalha, titles repetidos, e do refinamento, alts genéricos. Cada item nomeia o problema, o lugar e a correção concreta. É esse formato que transforma auditoria em trabalho executável, em vez de uma lista de impressões.",
"hands_on": [
"Escolha uma página real, sua ou de um site que você usa, e abra o código-fonte.",
"Confira documento, landmarks e sumário de títulos, anotando o que encontrar.",
"Navegue pela página só com o teclado, do primeiro link ao rodapé, sem tocar no mouse.",
"Teste os formulários com envio vazio e dados inválidos, observando as mensagens de erro.",
"Revise imagens, vídeos e links: alts, captions, transcrições e textos de destino.",
"Escreva o relatório com os achados ordenados por impacto e a correção de cada um.",
],
"exercise": "Audite o trecho descrito e entregue as correções: uma página sem lang no html, com dois h1, imagem principal sem alt, formulário de busca sem label e três links escritos “clique aqui”. Reescreva o esqueleto corrigido, com lang, um único h1, alt descritivo, busca marcada com search e label, e links com textos significativos.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Notícias da cidade | Jornal Exemplo</title>
</head>
<body>
  <header>
    <search>
      <form action="/buscar" method="get">
        <label for="busca">Buscar notícias</label>
        <input id="busca" name="q" type="search">
        <button type="submit">Buscar</button>
      </form>
    </search>
  </header>
  <main>
    <h1>Notícias da cidade</h1>
    <img src="/img/praca.jpg" alt="Praça central reformada, com bancos e árvores novas">
    <ul>
      <li><a href="/noticias/praca">Praça central reabre após reforma</a></li>
      <li><a href="/noticias/feira">Feira livre muda de endereço</a></li>
      <li><a href="/noticias/onibus">Novos horários de ônibus</a></li>
    </ul>
  </main>
</body>
</html>""",
"solution_explanation": "Cada defeito foi corrigido na origem: lang declarado, um único h1 nomeando a página, imagem com alt que descreve a cena, busca com search e label ligado ao campo, e links que nomeiam o destino em vez de “clique aqui”. O relatório dessa auditoria listaria os cinco itens com a correção aplicada, prontos para conferência.",
"challenge": "Faça a auditoria completa da página inicial de um site que você admira e de um que você acha confuso, usando as quatro passadas desta aula. Compare os relatórios: o que o site admirado faz que o outro não faz, e quais dessas práticas você adotará nos seus projetos?",
"common_error": "Auditar só com ferramentas automáticas e tratar a nota delas como verdade completa. Ferramentas encontram alt ausente e contraste baixo, mas não julgam se o alt descreve bem, se o sumário de títulos faz sentido ou se o erro do formulário ajuda a corrigir. Para diagnosticar de verdade, combine a ferramenta com as passadas manuais: teclado, leitura do sumário e teste de envio. A correção é tratar a nota automática como ponto de partida, nunca como conclusão.",
"quiz": [
{"question": "Em que ordem o relatório de auditoria organiza os problemas?", "answer": "Por impacto em quem usa, do crítico ao refinamento.", "explanation": "Primeiro o que impede o uso, depois o que atrapalha, por fim os refinamentos, cada um com sua correção."},
{"question": "Por que ferramentas automáticas não bastam numa auditoria?", "answer": "Elas não julgam qualidade de textos, sumário nem clareza de erros.", "explanation": "Detectam ausência de alt, mas não se o alt descreve bem; as passadas manuais completam o diagnóstico."},
{"question": "Qual é a primeira passada de uma auditoria completa?", "answer": "Documento, landmarks e sumário de títulos.", "explanation": "Essa leitura estrutural revela a maioria dos problemas de base em poucos minutos."},
],
"summary": "A auditoria completa passa por documento e estrutura, interação por teclado e formulários, mídia e conteúdo, e por fim SEO e desempenho. Os achados viram relatório ordenado por impacto, cada um com a correção em HTML. É o método que junta todas as revisões da trilha numa rotina só.",
"next_bridge": "Na próxima aula, você se prepara para a avaliação de HTML: o que revisar, como praticar e como lidar com o relógio.",
},
{
"number": 98,
"title": "Preparação para a avaliação de HTML",
"objective": "Você vai organizar a revisão final para a avaliação de HTML, priorizando os temas que mais caem e praticando do jeito certo. Ao final, terá um plano de estudo enxuto e critérios para saber se está pronto.",
"explanation": [
"Preparar-se para uma avaliação de HTML é diferente de reler a trilha inteira. O que costuma ser cobrado é a capacidade de construir e corrigir: montar a estrutura de uma página, escolher o elemento certo para cada conteúdo, criar formulários acessíveis e encontrar erros numa marcação dada. Por isso, a revisão eficiente é ativa: escrever código de memória, auditar trechos com defeitos plantados e explicar em voz alta por que cada elemento foi escolhido. Quem só relê reconhece o conteúdo; quem pratica consegue produzi-lo sob pressão.",
"Os temas de maior peso são os alicerces: estrutura do documento e head completo, hierarquia de títulos, landmarks e semântica de section, article e aside, listas, links e imagens com alt pela função. Em seguida vêm os formulários, que concentram muitos detalhes cobráveis: label ligado, tipos de input, fieldset e legend, validação nativa, autocomplete e botões corretos. Tabelas acessíveis, mídia com captions e transcrição e os elementos de revisão, como search, hgroup, menu e output, completam o mapa do que revisar.",
"Uma técnica simples de estudo é a folha de decisões: para cada situação, anote o elemento e o porquê. Conteúdo independente, article; agrupamento nomeado, section com título; comandos, menu com botões; busca, search com form get; resultado de cálculo, output com for; nome estrangeiro, bdi. Revisar decisões é mais rápido e mais útil do que revisar definições, porque a avaliação apresenta situações, não perguntas de dicionário. Some a isso uma lista dos erros clássicos: placeholder como rótulo, subtítulo como h2, dois mains, alt genérico, enctype esquecido no upload.",
"Por fim, treine com relógio e com código quebrado. Monte páginas completas em tempo limitado, como faria na prova, e audite trechos com defeitos cronometrando quanto leva para encontrar cada um. No dia, leia o enunciado inteiro antes de codificar, monte primeiro o esqueleto semântico e só depois os detalhes, e reserve os minutos finais para a revisão rápida: landmarks, títulos, labels e alts. Preparação boa não é saber tudo de cor, é ter método para construir e conferir sem entrar em pânico.",
],
"code": """<!-- Esqueleto que você deve montar de memória -->
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Título único da página | Nome do site</title>
  <meta name="description" content="Resumo honesto da página em uma ou duas frases.">
  <link rel="stylesheet" href="/css/estilo.css">
</head>
<body>
  <a href="#conteudo">Pular para o conteúdo</a>
  <header>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/" aria-current="page">Início</a></li>
        <li><a href="/sobre">Sobre</a></li>
      </ul>
    </nav>
  </header>
  <main id="conteudo">
    <h1>Título principal da página</h1>
    <section>
      <h2>Primeira seção</h2>
      <p>Conteúdo da seção...</p>
    </section>
  </main>
  <footer>
    <p><small>Nome do site, 2026</small></p>
  </footer>
</body>
</html>""",
"code_explanation": [
"Doctype, `lang=\"pt-BR\"`, charset e viewport — a base que nenhuma página pode esquecer.",
"`<title>` único e `description` — o head mínimo que toda página entrega aos buscadores e às abas.",
"Link de pular para o conteúdo — primeiro elemento do body, apontando para o main.",
"`<header>` com `<nav aria-label>` e `aria-current` — navegação nomeada e página atual declarada.",
"`<main id=\"conteudo\">` com um único `<h1>` — o coração da página e do sumário de títulos.",
"`<section>` com `<h2>` — agrupamentos nomeados, sem saltos na hierarquia.",
"`<footer>` fechando o documento — o esqueleto completo, pronto para receber conteúdo.",
],
"example2_title": "Aplicando a folha de decisões num treino rápido",
"example2_context": "Antes da avaliação, um aluno monta sua folha de decisões com as situações que mais confundem. Revisar essa folha por dez minutos vale mais do que reler dez aulas, porque ela treina a escolha, não a definição.",
"code2": """<!-- Folha de decisões (resumo de estudo)
  Conteúdo independente (post, produto) .... article
  Agrupamento temático nomeado ............. section + h2
  Conteúdo complementar .................... aside
  Comandos e ações ......................... menu + button
  Área de busca ............................ search + form get
  Título + subtítulo ....................... hgroup + h1 + p
  Resultado de cálculo ..................... output for="..."
  Nome em outro idioma ..................... bdi
  Grupo de radios .......................... fieldset + legend
  Upload de arquivo ........................ form post + multipart
  Legendas completas de vídeo .............. track kind="captions"
  Página atual no menu ..................... aria-current="page"
-->""",
"example2_explanation": "Cada linha liga uma situação ao elemento e ao detalhe que costuma ser cobrado junto. Na avaliação, diante de um enunciado, o aluno reconhece a situação e a decisão vem pronta, sobrando tempo para os detalhes. Monte a sua folha com as situações em que você mais erra nos treinos; ela é um documento pessoal, não uma cópia do índice da trilha.",
"hands_on": [
"Monte o esqueleto completo de uma página de memória, sem consultar, e confira o que faltou.",
"Escreva sua folha de decisões com pelo menos doze situações e os elementos correspondentes.",
"Pegue um trecho de código com defeitos e audite cronometrando: landmarks, títulos, labels e alts.",
"Construa um formulário completo com fieldset, autocomplete e botão descritivo em quinze minutos.",
"Explique em voz alta, para você mesmo, a diferença entre article, section e aside com exemplos.",
"Refaça os exercícios das aulas de revisão e anote quais temas ainda geram dúvida.",
],
"exercise": "Sem consultar as aulas, monte a estrutura de uma página de evento com head completo, skip link, header com navegação nomeada, main com h1, seção de programação com dois articles de atrações com time, aside de informações práticas e footer com address. Depois, confira seu código com a lista de revisão de semântica e corrija o que faltar.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Festival de Inverno 2026 | Cidade Exemplo</title>
  <meta name="description"
        content="Programação, horários e como chegar ao Festival de Inverno 2026.">
  <link rel="stylesheet" href="/css/estilo.css">
</head>
<body>
  <a href="#conteudo">Pular para o conteúdo</a>
  <header>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/">Início</a></li>
        <li><a href="/festival" aria-current="page">Festival</a></li>
        <li><a href="/contato">Contato</a></li>
      </ul>
    </nav>
  </header>
  <main id="conteudo">
    <h1>Festival de Inverno 2026</h1>
    <section>
      <h2>Programação</h2>
      <article>
        <h3>Show de abertura</h3>
        <p><time datetime="2026-07-10T20:00">10 de julho, às 20h</time></p>
      </article>
      <article>
        <h3>Feira de artesanato</h3>
        <p><time datetime="2026-07-11T09:00">11 de julho, às 9h</time></p>
      </article>
    </section>
  </main>
  <aside aria-label="Informações práticas">
    <h2>Informações práticas</h2>
    <p>Entrada gratuita. Leve agasalho.</p>
  </aside>
  <footer>
    <address>Praça Central, Centro — Cidade Exemplo</address>
  </footer>
</body>
</html>""",
"solution_explanation": "O esqueleto reúne os pontos cobrados: head completo com title e description próprios, skip link, navegação nomeada com aria-current, main com h1 único, seção nomeada, atrações como articles com time e datetime, aside identificado e footer com address. Se o seu código tem esses elementos nos lugares certos, a base da avaliação está dominada.",
"challenge": "Simule uma questão de correção: peça a alguém, ou invente você mesmo, um trecho com cinco defeitos plantados entre semântica, formulário e mídia. Audite com a lista de conferência, corrija todos e anote quanto tempo levou. Repita com defeitos diferentes até a auditoria ficar rápida e completa.",
"common_error": "Estudar só relendo as aulas e reconhecendo o conteúdo, sem nunca escrever código de memória. Na avaliação, reconhecer não basta: é preciso produzir a estrutura, escolher elementos e encontrar defeitos sob pressão de tempo. Para diagnosticar, tente montar um formulário completo sem consultar nada; onde você travar é onde a revisão precisa ser prática. A correção é trocar parte da releitura por construção cronometrada e auditoria de código quebrado.",
"quiz": [
{"question": "Qual é a forma de revisão mais eficaz para a avaliação?", "answer": "Praticar construindo e corrigindo código, não só reler.", "explanation": "A avaliação cobra produção e correção; treinar decisões e montar estruturas de memória prepara para isso."},
{"question": "O que é a folha de decisões?", "answer": "Um resumo que liga situações ao elemento certo e ao porquê.", "explanation": "Ela treina a escolha diante de enunciados, que é como as questões costumam se apresentar."},
{"question": "Como usar os minutos finais da avaliação?", "answer": "Com a revisão rápida: landmarks, títulos, labels e alts.", "explanation": "Essa passada curta encontra os defeitos mais comuns antes da entrega, sem reescrever a página."},
],
"summary": "Preparação para a avaliação é prática ativa: montar estruturas de memória, auditar código com defeitos e revisar decisões, não definições. Os alicerces e os formulários concentram o maior peso. Com método e treino cronometrado, você chega à prova sabendo construir e conferir.",
"next_bridge": "Na próxima aula, você encara um simulado prático completo, com enunciado, tempo e gabarito comentado.",
},
{
"number": 99,
"title": "Simulado prático de HTML",
"objective": "Você vai resolver um simulado completo de HTML, construindo uma página com estrutura, formulário, tabela e mídia sob condições de prova. Ao final, saberá medir seu desempenho e identificar o que ainda revisar.",
"explanation": [
"O simulado reproduz a avaliação de verdade: um enunciado único, tempo limitado e a exigência de entregar uma página completa e coerente. O enunciado é este: construa a página de uma oficina de bicicletas com head completo, navegação, apresentação com título e subtítulo, lista de serviços com preços em tabela acessível, formulário de agendamento com etapas agrupadas, foto com texto alternativo, vídeo de demonstração com legendas e transcrição, e rodapé com endereço e horários. Reserve quarenta minutos e não consulte as aulas durante a resolução.",
"A estratégia de prova vale tanto quanto o conhecimento. Nos primeiros cinco minutos, leia o enunciado inteiro e monte o esqueleto: head, skip link, header, main, aside se houver e footer, com os títulos de cada seção. Depois preencha seção por seção, na ordem do enunciado, sem perfeccionismo nos textos. Deixe os detalhes finos, como autocomplete e aria-current, para uma passada final de revisão com a lista de conferência. Quem começa pelos detalhes costuma entregar página bonita pela metade; quem monta o esqueleto entrega a página inteira.",
"Os critérios de correção do simulado espelham os da avaliação: estrutura e landmarks corretos, hierarquia de títulos sem saltos, tabela com caption e scope, formulário com labels ligados, fieldsets nomeados, tipos e autocomplete adequados e botão descritivo, mídia com alt pela função, captions e transcrição, e links com texto significativo. Cada critério vale pontos, e nenhum item isolado reprova: o que conta é o conjunto coerente. Ao terminar, corrija seu próprio código com esses critérios, sendo honesto sobre cada falha.",
"O valor do simulado está no diagnóstico, não na nota. Anote onde você travou, o que esqueceu e o que levou tempo demais; esses três registros dizem exatamente o que revisar antes da avaliação real. Se o formulário consumiu metade do tempo, treine formulários; se esqueceu o skip link e o aria-current, acrescente-os à sua folha de decisões. Um simulado bem corrigido transforma ansiedade genérica em lista concreta de melhorias, que é o melhor estado para entrar numa prova.",
],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Oficina Pedal Livre — Revisão e consertos de bicicleta</title>
  <meta name="description"
        content="Revisão completa, troca de peças e agendamento online
                 na Oficina Pedal Livre.">
  <link rel="stylesheet" href="/css/estilo.css">
</head>
<body>
  <a href="#conteudo">Pular para o conteúdo</a>
  <header>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/" aria-current="page">Início</a></li>
        <li><a href="/servicos">Serviços</a></li>
        <li><a href="/agendamento">Agendamento</a></li>
      </ul>
    </nav>
  </header>
  <main id="conteudo">
    <hgroup>
      <h1>Oficina Pedal Livre</h1>
      <p>Sua bicicleta revisada em 24 horas, com garantia de 90 dias.</p>
    </hgroup>
    <img src="/img/oficina.jpg"
         alt="Mecânico ajustando os freios de uma bicicleta no suporte da oficina">

    <section>
      <h2>Serviços e preços</h2>
      <table>
        <caption>Preços dos serviços mais pedidos</caption>
        <thead>
          <tr><th scope="col">Serviço</th><th scope="col">Preço</th></tr>
        </thead>
        <tbody>
          <tr><th scope="row">Revisão completa</th><td>R$ 150</td></tr>
          <tr><th scope="row">Troca de corrente</th><td>R$ 60</td></tr>
          <tr><th scope="row">Regulagem de freios</th><td>R$ 45</td></tr>
        </tbody>
      </table>
    </section>
  </main>
  <footer>
    <address>Rua das Bicicletas, 77 — Centro</address>
    <p>Segunda a sábado, das 8h às 18h.</p>
  </footer>
</body>
</html>""",
"code_explanation": [
"Head completo com title e description próprios — primeiro critério do simulado cumprido logo de início.",
"Skip link e navegação nomeada com `aria-current` — estrutura e orientação desde o topo da página.",
"`<hgroup>` com nome e promessa da oficina — título e subtítulo sem cabeçalho falso.",
"Foto com alt que descreve a cena — mídia informativa tratada pela função.",
"`<table>` com caption e `scope` — preços legíveis com contexto em qualquer tecnologia.",
"`<address>` e horários no footer — informações práticas marcadas com significado.",
"Este é o esqueleto com a primeira metade do enunciado; formulário e vídeo completam a página no exemplo seguinte.",
],
"example2_title": "Aplicando a segunda metade do simulado: agendamento e vídeo",
"example2_context": "A segunda metade do enunciado pede o formulário de agendamento em etapas e o vídeo de demonstração acessível. É a parte que mais concentra critérios de correção, e onde a folha de decisões mais ajuda.",
"code2": """<section>
  <h2>Agende sua revisão</h2>
  <form action="/agendamento" method="post">
    <fieldset>
      <legend>Seus dados</legend>
      <label for="nome">Nome completo *</label>
      <input id="nome" name="nome" autocomplete="name" required>
      <label for="telefone">Telefone com DDD *</label>
      <input id="telefone" name="telefone" type="tel" autocomplete="tel" required>
    </fieldset>
    <fieldset>
      <legend>Sua bicicleta</legend>
      <label for="servico">Serviço desejado</label>
      <select id="servico" name="servico">
        <option>Revisão completa</option>
        <option>Troca de corrente</option>
        <option>Regulagem de freios</option>
      </select>
      <label for="data">Data preferida *</label>
      <input id="data" name="data" type="date" required>
    </fieldset>
    <button type="submit">Solicitar agendamento</button>
  </form>
</section>

<section>
  <h2>Veja como trabalhamos</h2>
  <video controls poster="/img/capa-video.jpg">
    <source src="/videos/revisao.mp4" type="video/mp4">
    <track kind="captions" src="/legendas/revisao.pt.vtt" srclang="pt"
           label="Português (legendas completas)" default>
  </video>
  <details>
    <summary>Transcrição do vídeo</summary>
    <p>[sons da oficina] Mecânico: primeiro, conferimos os freios...</p>
  </details>
</section>""",
"example2_explanation": "O agendamento se divide em dois fieldsets nomeados, dados da pessoa e dados da bicicleta, com labels ligados, tipos certos e autocomplete nos dados pessoais. O vídeo segue o padrão de mídia acessível, com captions em português e transcrição recolhida. Juntas, as duas metades cumprem o enunciado inteiro sem nenhum elemento decorativo fazendo papel de estrutura.",
"hands_on": [
"Separe quarenta minutos, feche as aulas e leia o enunciado do simulado por completo.",
"Monte o esqueleto da página nos primeiros cinco minutos, com títulos de todas as seções.",
"Preencha seção por seção na ordem do enunciado, sem voltar para polir textos.",
"Faça a passada final de revisão: landmarks, títulos, labels, alts, scope e autocomplete.",
"Corrija seu código com os critérios da aula e anote cada falha encontrada.",
"Registre onde travou e o que esqueceu; transforme isso na sua lista de revisão final.",
],
"exercise": "Resolva a variação do simulado: página de uma escola de natação com head completo, navegação nomeada, hgroup de apresentação, tabela de horários das turmas com caption e scope, formulário de matrícula com dois fieldsets, foto com alt descritivo e footer com address. Cronometre quarenta minutos e corrija com os critérios da aula.",
"solution_code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Escola de Natação Mergulho — Aulas para todas as idades</title>
  <meta name="description"
        content="Aulas de natação infantil e adulta, com matrícula online
                 e primeira aula experimental gratuita.">
  <link rel="stylesheet" href="/css/estilo.css">
</head>
<body>
  <a href="#conteudo">Pular para o conteúdo</a>
  <header>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/" aria-current="page">Início</a></li>
        <li><a href="/turmas">Turmas</a></li>
        <li><a href="/matricula">Matrícula</a></li>
      </ul>
    </nav>
  </header>
  <main id="conteudo">
    <hgroup>
      <h1>Escola de Natação Mergulho</h1>
      <p>Do primeiro mergulho ao treino de competição.</p>
    </hgroup>
    <img src="/img/piscina.jpg"
         alt="Crianças em aula de natação com pranchas, acompanhadas pela professora">

    <section>
      <h2>Horários das turmas</h2>
      <table>
        <caption>Turmas e horários semanais</caption>
        <thead>
          <tr><th scope="col">Turma</th><th scope="col">Dias</th><th scope="col">Horário</th></tr>
        </thead>
        <tbody>
          <tr><th scope="row">Infantil</th><td>Terça e quinta</td><td>16h</td></tr>
          <tr><th scope="row">Adulto iniciante</th><td>Segunda e quarta</td><td>19h</td></tr>
          <tr><th scope="row">Treino avançado</th><td>Todos os dias</td><td>6h</td></tr>
        </tbody>
      </table>
    </section>

    <section>
      <h2>Matrícula</h2>
      <form action="/matricula" method="post">
        <fieldset>
          <legend>Dados do aluno</legend>
          <label for="aluno">Nome do aluno *</label>
          <input id="aluno" name="aluno" autocomplete="name" required>
          <label for="idade">Idade *</label>
          <input id="idade" name="idade" type="number" min="3" max="99" required>
        </fieldset>
        <fieldset>
          <legend>Contato</legend>
          <label for="email">E-mail *</label>
          <input id="email" name="email" type="email" autocomplete="email" required>
          <label for="telefone">Telefone com DDD</label>
          <input id="telefone" name="telefone" type="tel" autocomplete="tel">
        </fieldset>
        <button type="submit">Enviar matrícula</button>
      </form>
    </section>
  </main>
  <footer>
    <address>Av. das Águas, 500 — Jardim Azul</address>
  </footer>
</body>
</html>""",
"solution_explanation": "A solução cumpre os critérios: head completo, skip link, navegação nomeada com página atual, hgroup de apresentação, foto descrita, tabela com caption e scope em colunas e linhas, matrícula em dois fieldsets com labels, tipos e autocomplete, e footer com address. Compare item a item com a sua versão e anote as diferenças como diagnóstico, não como derrota.",
"challenge": "Refaça o simulado original em metade do tempo, reaproveitando sua folha de decisões, e compare os dois códigos: o que ficou mais rápido, o que você esqueceu sob pressão e o que entrou para a sua lista de revisão definitiva antes da avaliação.",
"common_error": "Começar o simulado pelos detalhes, como textos perfeitos e classes de estilo, e deixar a estrutura para o fim. O tempo acaba com a página pela metade, sem formulário ou sem rodapé, e os critérios de estrutura, que valem mais, ficam zerados. Para diagnosticar, olhe onde o relógio foi gasto: se os primeiros minutos não foram de esqueleto, a estratégia falhou. A correção é montar primeiro o mapa completo da página e só então preencher cada seção.",
"quiz": [
{"question": "Qual é a primeira coisa a fazer no simulado?", "answer": "Ler o enunciado inteiro e montar o esqueleto da página.", "explanation": "O esqueleto garante a página completa; os detalhes entram depois, seção por seção."},
{"question": "Para que serve corrigir o próprio simulado com critérios?", "answer": "Transformar o resultado em diagnóstico do que revisar.", "explanation": "Onde você travou e o que esqueceu viram a lista concreta de estudo antes da avaliação real."},
{"question": "O que a passada final de revisão confere?", "answer": "Landmarks, títulos, labels, alts, scope e autocomplete.", "explanation": "São os detalhes cobráveis que escapam durante a construção e custam poucos minutos para corrigir."},
],
"summary": "O simulado junta enunciado completo, tempo limitado e critérios claros de correção. A estratégia vencedora é esqueleto primeiro, preenchimento por seções e revisão final com a lista de conferência. O diagnóstico honesto do resultado é o mapa da sua revisão definitiva.",
"next_bridge": "Na próxima e última aula, você constrói o projeto final integrador, reunindo toda a trilha de HTML num site completo e publicável.",
},
{
"number": 100,
"title": "Projeto final integrador de HTML",
"objective": "Você vai construir um site completo e publicável que integra toda a trilha: várias páginas, semântica, formulários, mídia acessível, SEO e segurança. Ao final, terá um projeto de portfólio e um roteiro claro dos próximos estudos.",
"explanation": [
"O projeto final é a prova de que a trilha virou habilidade: um site de verdade, com várias páginas, conteúdo real e todos os cuidados que você praticou. Escolha um tema que você conheça e de que goste, como um negócio do bairro, um hobby, um portfólio ou uma causa. O escopo mínimo é exigente de propósito: página inicial, página de conteúdo detalhado, página com tabela ou catálogo, página de contato com formulário completo e navegação consistente ligando tudo, com mapa de endereços planejado antes do código.",
"Cada página carrega o pacote completo: head com title e description próprios, canonical, Open Graph, skip link, landmarks nomeados, hierarquia de títulos limpa e footer consistente. A mídia segue o padrão acessível, com alts pela função, captions e transcrições onde houver vídeo ou áudio. Os formulários usam labels, fieldsets, tipos, autocomplete e botões descritivos, e os links externos em nova aba levam rel=\"noopener\". Se o site tiver busca, ela usa o elemento search; se tiver cálculo, output; se tiver comandos, menu. O projeto é um mostruário de decisões corretas.",
"Antes de publicar, rode a auditoria completa em cada página: documento e estrutura, teclado e formulários, mídia e conteúdo, SEO e desempenho. Valide o HTML, confira os links internos um a um e abra o site no celular para testar toque, leitura e formulários em tela pequena. Corrija por impacto, como no relatório de auditoria, e só então considere o projeto pronto. Publicar também faz parte do aprendizado: ver o site no ar, com endereço próprio, fecha o ciclo entre escrever código e entregar valor.",
"Este projeto encerra a trilha de HTML, mas o caminho continua. Com a estrutura dominada, o passo natural é o CSS, para dar forma, cor, layout e responsividade às páginas que você já sabe construir com significado. Depois dele, o JavaScript acrescenta comportamento: validação rica, busca instantânea, carrinhos e painéis interativos. Guarde este site como referência viva: cada nova tecnologia que aprender pode ser aplicada nele, e ele crescerá junto com você. HTML bem feito é a fundação sobre a qual todo o resto se apoia.",
],
"code": """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sebo Páginas Vivas — Livros usados com história</title>
  <meta name="description"
        content="Sebo de livros usados: catálogo online, encomendas
                 e clube de leitura mensal.">
  <link rel="canonical" href="https://exemplo.com/">
  <meta property="og:title" content="Sebo Páginas Vivas">
  <meta property="og:description" content="Livros usados com história, catálogo online e clube de leitura.">
  <meta property="og:image" content="https://exemplo.com/img/sebo.jpg">
  <meta property="og:type" content="website">
  <link rel="stylesheet" href="/css/estilo.css">
</head>
<body>
  <a href="#conteudo">Pular para o conteúdo</a>
  <header>
    <a href="/" class="logo">Sebo Páginas Vivas</a>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/" aria-current="page">Início</a></li>
        <li><a href="/catalogo">Catálogo</a></li>
        <li><a href="/clube">Clube de leitura</a></li>
        <li><a href="/contato">Contato</a></li>
      </ul>
    </nav>
    <search>
      <form action="/catalogo" method="get">
        <label for="busca">Buscar livro</label>
        <input id="busca" name="q" type="search">
        <button type="submit">Buscar</button>
      </form>
    </search>
  </header>
  <main id="conteudo">
    <hgroup>
      <h1>Sebo Páginas Vivas</h1>
      <p>Livros usados, preços justos e histórias que continuam.</p>
    </hgroup>
    <img src="/img/sebo.jpg"
         alt="Estantes de madeira cheias de livros usados no interior do sebo">
    <section>
      <h2>Destaques da semana</h2>
      <ul>
        <li>
          <article>
            <h3><a href="/catalogo/dom-casmurro">Dom Casmurro</a></h3>
            <p>Edição de 1998, em ótimo estado. <strong>R$ 25</strong></p>
          </article>
        </li>
        <li>
          <article>
            <h3><a href="/catalogo/grande-sertao">Grande Sertão: Veredas</a></h3>
            <p>Edição comemorativa, capa dura. <strong>R$ 60</strong></p>
          </article>
        </li>
      </ul>
    </section>
  </main>
  <footer>
    <address>Rua dos Livros, 12 — Centro</address>
    <p><small>Sebo Páginas Vivas, desde 2010.</small></p>
  </footer>
</body>
</html>""",
"code_explanation": [
"Head completo com canonical e Open Graph — a página inicial pronta para buscadores e compartilhamento.",
"Skip link, navegação nomeada com `aria-current` e busca com `<search>` — o topo reúne orientação e consulta.",
"`<hgroup>` de apresentação e foto com alt descritivo — identidade do negócio com significado e acessibilidade.",
"Destaques como lista de `<article>` com título linkado e preço — o catálogo resumido na vitrine da inicial.",
"`<footer>` com `<address>` — fechamento consistente, repetido nas demais páginas do projeto.",
"Cada elemento aqui veio de uma aula da trilha; o projeto final é a soma deliberada de todas elas.",
],
"example2_title": "Aplicando na página de contato e encomendas do projeto",
"example2_context": "A página de contato do sebo recebe encomendas de livros raros, com upload de foto da edição procurada. O formulário junta etapas agrupadas, autocomplete e o campo de arquivo com as proteções aprendidas.",
"code2": """<main>
  <h1>Encomende um livro</h1>
  <p>Procuramos o título para você e avisamos quando encontrarmos.</p>
  <form action="/encomenda" method="post" enctype="multipart/form-data">
    <fieldset>
      <legend>Seus dados</legend>
      <label for="nome">Nome completo *</label>
      <input id="nome" name="nome" autocomplete="name" required>
      <label for="email">E-mail *</label>
      <input id="email" name="email" type="email" autocomplete="email" required>
    </fieldset>
    <fieldset>
      <legend>O livro procurado</legend>
      <label for="titulo">Título e autor *</label>
      <input id="titulo" name="titulo" required>
      <label for="foto">Foto da edição (opcional)</label>
      <input id="foto" name="foto" type="file" accept="image/*"
             aria-describedby="ajuda-foto">
      <p id="ajuda-foto">Imagem JPG ou PNG de até 5 MB, se tiver uma referência.</p>
    </fieldset>
    <button type="submit">Enviar encomenda</button>
  </form>
</main>""",
"example2_explanation": "O formulário combina o que a trilha ensinou: fieldsets nomeados separando pessoa e pedido, labels ligados, autocomplete nos dados pessoais, upload com accept e ajuda associada, e o enctype multipart sem o qual a foto não viajaria. É um formulário de negócio real, construído só com decisões que você já sabe justificar uma a uma.",
"hands_on": [
"Escolha o tema do projeto e desenhe o mapa de páginas com os endereços planejados.",
"Monte o esqueleto comum: head modelo, header, footer e navegação, e replique nas páginas.",
"Construa cada página com conteúdo real, aplicando semântica, mídia acessível e formulários completos.",
"Rode a auditoria completa página a página e corrija os problemas por impacto.",
"Valide o HTML, confira todos os links internos e teste o site no celular.",
"Publique o site, compartilhe o endereço e anote o que você melhoraria na próxima versão.",
],
"exercise": "Entregue o plano e a página inicial do seu projeto final: mapa de pelo menos quatro páginas em comentário, head completo com canonical e Open Graph, skip link, navegação nomeada com busca em search, hgroup de apresentação, uma seção de destaques com articles e footer com address. O tema é livre, mas o conteúdo deve ser real, nada de texto de preenchimento.",
"solution_code": """<!-- Mapa do projeto: Confeitaria Doce Trilha
  /            Página inicial
  /cardapio    Cardápio e preços
  /encomendas  Encomendas para festas
  /contato     Contato e endereço
-->
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Confeitaria Doce Trilha — Bolos e doces artesanais</title>
  <meta name="description"
        content="Bolos artesanais, doces para festas e encomendas online
                 na Confeitaria Doce Trilha.">
  <link rel="canonical" href="https://exemplo.com/">
  <meta property="og:title" content="Confeitaria Doce Trilha">
  <meta property="og:description" content="Bolos artesanais e doces para festas, com encomenda online.">
  <meta property="og:image" content="https://exemplo.com/img/confeitaria.jpg">
  <meta property="og:type" content="website">
  <link rel="stylesheet" href="/css/estilo.css">
</head>
<body>
  <a href="#conteudo">Pular para o conteúdo</a>
  <header>
    <a href="/" class="logo">Doce Trilha</a>
    <nav aria-label="Principal">
      <ul>
        <li><a href="/" aria-current="page">Início</a></li>
        <li><a href="/cardapio">Cardápio</a></li>
        <li><a href="/encomendas">Encomendas</a></li>
        <li><a href="/contato">Contato</a></li>
      </ul>
    </nav>
    <search>
      <form action="/cardapio" method="get">
        <label for="busca">Buscar doce</label>
        <input id="busca" name="q" type="search">
        <button type="submit">Buscar</button>
      </form>
    </search>
  </header>
  <main id="conteudo">
    <hgroup>
      <h1>Confeitaria Doce Trilha</h1>
      <p>Bolos artesanais feitos sob encomenda, do jeitinho de casa.</p>
    </hgroup>
    <img src="/img/vitrine.jpg"
         alt="Vitrine da confeitaria com bolos confeitados coloridos">
    <section>
      <h2>Destaques</h2>
      <ul>
        <li>
          <article>
            <h3><a href="/cardapio/bolo-cenoura">Bolo de cenoura com cobertura</a></h3>
            <p>O clássico da casa, a partir de <strong>R$ 45</strong>.</p>
          </article>
        </li>
        <li>
          <article>
            <h3><a href="/cardapio/brigadeiros">Caixa de brigadeiros</a></h3>
            <p>Doze unidades artesanais por <strong>R$ 36</strong>.</p>
          </article>
        </li>
      </ul>
    </section>
  </main>
  <footer>
    <address>Rua do Açúcar, 210 — Centro</address>
    <p><small>Confeitaria Doce Trilha, desde 2015.</small></p>
  </footer>
</body>
</html>""",
"solution_explanation": "O plano abre com o mapa de quatro páginas e a inicial entrega o pacote completo: head com canonical e Open Graph, skip link, navegação e busca nomeadas, hgroup, foto descrita, destaques como articles e footer com address. Seu tema pode ser outro; os critérios são os mesmos, e o conteúdo real é o que transforma o exercício em projeto de portfólio.",
"challenge": "Depois de publicar, peça a três pessoas que usem o site no celular e observem onde elas hesitam: navegação, formulário ou leitura. Anote os atritos, corrija os dois mais importantes e registre o antes e o depois. Esse ciclo de uso real e correção é o trabalho de quem constrói para a web.",
"common_error": "Tratar o projeto final como coleção de truques, enfiando todos os elementos aprendidos em cada página, mesmo sem função: dialog sem diálogo, meter sem medida, menu sem comandos. O resultado é uma página confusa que demonstra menos domínio do que uma estrutura simples e coerente. Para diagnosticar, pergunte de cada elemento especial: que problema real ele resolve aqui? Se não houver resposta, retire. Domínio de HTML é escolher o elemento certo para cada conteúdo, inclusive o mais simples.",
"quiz": [
{"question": "Qual é o escopo mínimo do projeto final integrador?", "answer": "Site com várias páginas, navegação consistente e conteúdo real.", "explanation": "Inicial, conteúdo detalhado, catálogo ou tabela e contato com formulário, ligados por um mapa planejado."},
{"question": "O que fazer antes de publicar o projeto?", "answer": "Auditoria completa, validação e teste no celular.", "explanation": "Estrutura, teclado, mídia, SEO e links conferidos página a página, com correções por impacto."},
{"question": "Qual é o próximo passo natural depois da trilha de HTML?", "answer": "Estudar CSS e, depois, JavaScript.", "explanation": "O CSS dá forma e layout às estruturas semânticas; o JavaScript acrescenta comportamento e interatividade."},
],
"summary": "O projeto final integra a trilha inteira num site completo e publicável: mapa de páginas, semântica, formulários, mídia acessível, SEO e segurança, tudo auditado antes da publicação. Ele vira peça de portfólio e base viva para os próximos estudos. Você começou escrevendo sua primeira página e termina construindo um site de verdade.",
"next_bridge": "Você concluiu a trilha de HTML. Os próximos passos são o CSS, para dar forma, cor e layout às suas estruturas, e depois o JavaScript, para acrescentar comportamento e interatividade. Leve este projeto com você: aplique cada nova tecnologia nele e veja seu site, e sua habilidade, crescerem juntos. Parabéns pela jornada, e bons estudos!",
},
]
