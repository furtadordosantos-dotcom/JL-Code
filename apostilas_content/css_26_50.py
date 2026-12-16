# JL Code — CSS aulas 26 a 50
LESSONS = [
{
"number": 26,
"title": "Bordas e cantos arredondados",
"objective": "Ao final desta aula, você saberá desenhar bordas com espessura, estilo e cor, controlar cada lado separadamente e arredondar cantos com border-radius. Também entenderá como a borda participa do tamanho final da caixa.",
"explanation": [
"Uma borda é a linha que contorna a caixa de um elemento, entre o padding e a margem. A forma mais curta de criá-la é a propriedade abreviada border, que reúne três informações nesta ordem prática: espessura, estilo e cor, como em border: 2px solid #2563eb. O estilo é obrigatório na prática: sem solid, dashed, dotted, double ou outro estilo visível, o navegador usa none e a borda simplesmente não aparece, mesmo que você tenha declarado espessura e cor. Pense na borda como a moldura de um quadro: a espessura é a largura da madeira, o estilo é o acabamento e a cor é a tinta.",
"Você não é obrigado a tratar os quatro lados iguais. Com border-top, border-right, border-bottom e border-left, cada lado ganha vida própria, o que é perfeito para sublinhar um título, separar itens de uma lista ou destacar apenas a lateral de um aviso. Também existem propriedades separadas como border-width, border-style e border-color, que aceitam de um a quatro valores seguindo a ordem topo, direita, baixo e esquerda, a mesma lógica do relógio que você já viu em margin e padding. Dominar essa ordem evita o erro clássico de arredondar ou engrossar o lado errado.",
"O arredondamento vem de border-radius, que curva os cantos da caixa recortando visualmente fundo e borda. Um valor pequeno, como 8px, suaviza cartões e botões; um valor de 50% transforma um quadrado em círculo e um retângulo em pílula, truque muito usado em avatares e etiquetas. Você pode arredondar um canto só com border-top-left-radius e suas irmãs, útil quando só o topo de um cartão tem imagem. Se o conteúdo interno vazar pelos cantos curvos, combine com overflow: hidden no contêiner, assunto que volta na aula 31.",
"Por fim, lembre que a borda ocupa espaço. Sem box-sizing: border-box, uma caixa de 300px com borda de 5px em cada lado passa a medir 310px no total, e esse detalhe já quebrou muitos layouts. Com border-box, a largura declarada já inclui padding e borda, e o conteúdo encolhe para caber. Por isso, projetos profissionais costumam aplicar border-box em tudo logo no início da folha de estilos. Ao testar bordas, abra as ferramentas de desenvolvedor e passe o mouse sobre o elemento: o diagrama da caixa mostra exatamente quantos pixels a borda está consumindo."
],
"code": '''<div class="aviso">Entrega grátis acima de R$ 99</div>
<style>
  .aviso {
    border: 2px solid #16a34a;
    border-left: 8px solid #16a34a;
    border-radius: 12px;
    padding: 16px 20px;
    background: #f0fdf4;
    color: #14532d;
    font-family: Arial, sans-serif;
  }
</style>''',
"code_explanation": [
"`border: 2px solid #16a34a` — cria a moldura completa: 2 pixels de espessura, linha contínua e verde.",
"`border-left: 8px solid #16a34a` — engrossa só o lado esquerdo, criando a barra de destaque típica de avisos; ela vem depois e sobrescreve o lado esquerdo da regra anterior.",
"`border-radius: 12px` — arredonda os quatro cantos com raio de 12 pixels, suavizando a caixa.",
"`padding: 16px 20px` — afasta o texto da borda, para a moldura não encostar nas letras.",
"`background: #f0fdf4` — pinta o interior de verde bem claro, reforçando a ideia de sucesso sem pesar na leitura."
],
"example2_title": "Aplicando numa página de uma padaria",
"example2_context": "A padaria Pão Dourado quer destacar o preço do bolo do dia num cartão com foto no topo. O cartão precisa de cantos arredondados, e a foto deve acompanhar a curva sem vazar pelas pontas.",
"code2": '''<article class="bolo">
  <img src="bolo-cenoura.jpg" alt="Bolo de cenoura com cobertura de chocolate">
  <h3>Bolo de cenoura</h3>
  <p class="preco">R$ 32,90</p>
</article>
<style>
  .bolo {
    width: 260px;
    border: 1px solid #e7d8c9;
    border-radius: 16px;
    overflow: hidden;
    font-family: Georgia, serif;
    text-align: center;
  }
  .bolo img { width: 100%; display: block; }
  .preco {
    display: inline-block;
    border: 2px dashed #b45309;
    border-radius: 999px;
    padding: 4px 14px;
    color: #92400e;
    font-weight: bold;
  }
</style>''',
"example2_explanation": "Aqui o cartão usa borda fina e clara apenas para se separar do fundo da página, enquanto o preço ganha borda tracejada em formato de pílula, como um cupom recortável. O overflow: hidden faz a foto respeitar os cantos arredondados do cartão; sem ele, os cantos quadrados da imagem cobririam a curva. Repare que dois elementos da mesma página usam bordas com intenções diferentes: uma estrutural e discreta, outra decorativa e chamativa.",
"hands_on": [
"Crie o arquivo bordas.html com um div de classe aviso contendo um texto curto e ligue uma folha de estilos ou use a tag style.",
"Aplique border: 2px solid red e confirme no navegador que a moldura vermelha aparece ao redor do texto.",
"Troque solid por dashed, depois por dotted e double, recarregando a página a cada troca para memorizar cada estilo.",
"Adicione border-left com 10px e observe como só o lado esquerdo engrossa, criando efeito de barra lateral.",
"Aumente o border-radius de 0 para 8px, 24px e 50%, notando quando a caixa vira pílula ou elipse.",
"Remova o estilo da declaração, deixando só border: 4px red, e confirme que a borda some; depois corrija recolocando solid."
],
"exercise": "Crie um cartão de perfil com foto quadrada de 120px, nome e profissão. O cartão deve ter borda de 1px sólida cinza, cantos arredondados de 16px e padding interno. A foto deve virar um círculo perfeito com border-radius de 50% e borda de 3px colorida ao redor.",
"solution_code": '''<section class="perfil">
  <img src="foto.jpg" alt="Retrato de Marina sorrindo">
  <h2>Marina Lopes</h2>
  <p>Designer de interfaces</p>
</section>
<style>
  .perfil {
    width: 240px;
    padding: 24px;
    text-align: center;
    border: 1px solid #d1d5db;
    border-radius: 16px;
    font-family: Arial, sans-serif;
  }
  .perfil img {
    width: 120px;
    height: 120px;
    object-fit: cover;
    border: 3px solid #7c3aed;
    border-radius: 50%;
  }
</style>''',
"solution_explanation": "A solução acerta se a foto ficar circular sem deformar: largura e altura iguais garantem o quadrado, o raio de 50% recorta o círculo e object-fit: cover evita esticar o retrato. O cartão usa borda discreta e raio menor que o da foto, criando hierarquia visual. Se o círculo virar elipse, quase certamente largura e altura estão diferentes.",
"challenge": "Monte um botão de etiqueta em formato de pílula com borda tracejada e um pequeno círculo decorativo no canto usando um span arredondado. Depois tente arredondar só os cantos superiores de um cabeçalho de cartão, deixando os inferiores retos.",
"common_error": "O erro mais comum é declarar border: 3px #000 e não ver nada, porque faltou o estilo: sem solid ou similar, o estilo padrão é none e a borda fica invisível. Outro tropeço frequente é esquecer que a borda soma ao tamanho quando não há border-box, fazendo duas colunas de 50% não caberem lado a lado. Diagnostique inspecionando o elemento: o painel de estilos mostra se a declaração foi aceita e o diagrama da caixa revela o espaço da borda.",
"quiz": [
{"question": "Por que border: 5px red não mostra borda alguma?", "answer": "Porque falta o estilo; o padrão é none.", "explanation": "A forma abreviada aceita espessura e cor, mas sem um estilo como solid a borda não é desenhada."},
{"question": "Como transformar uma imagem quadrada em círculo?", "answer": "Com border-radius: 50% e largura igual à altura.", "explanation": "O raio de metade do lado curva os cantos até se encontrarem; se os lados diferem, o resultado é uma elipse."},
{"question": "Qual propriedade engrossa apenas o lado esquerdo?", "answer": "border-left.", "explanation": "Cada lado tem sua propriedade própria e pode sobrescrever a borda geral declarada antes."}
],
"summary": "Você aprendeu que a borda combina espessura, estilo e cor, que cada lado pode ser tratado separadamente e que border-radius arredonda de um canto até virar círculo. Também viu que a borda ocupa espaço no layout e que border-box evita surpresas de tamanho.",
"next_bridge": "Com a moldura pronta, a próxima aula adiciona profundidade: sombras com box-shadow e text-shadow para destacar cartões e títulos."
},
{
"number": 27,
"title": "Sombras: box-shadow e text-shadow",
"objective": "Você saberá criar sombras externas e internas com box-shadow, controlar deslocamento, desfoque e espalhamento, e aplicar text-shadow em títulos sem prejudicar a legibilidade.",
"explanation": [
"Uma sombra bem usada comunica elevação: quanto maior e mais desfocada, mais o elemento parece flutuar acima da página. A propriedade box-shadow recebe, nesta ordem, o deslocamento horizontal, o deslocamento vertical, o raio de desfoque, o espalhamento e a cor. Assim, box-shadow: 0 4px 12px rgba(0,0,0,0.15) projeta uma sombra quatro pixels abaixo da caixa, suavizada em doze pixels, em preto com 15% de opacidade. Usar cor com transparência, via rgba ou rgb com barra, é essencial: sombra preta sólida parece sujeira, enquanto sombra translúcida se mistura ao fundo como na vida real.",
"Cada número tem um papel visual claro. Deslocamento horizontal positivo joga a sombra para a direita, como se a luz viesse da esquerda; o vertical positivo joga para baixo, imitando luz vinda de cima, que é o padrão mais natural em interfaces. O desfoque amacia as bordas: zero gera sombra dura e recortada, valores altos geram névoa. O espalhamento aumenta ou encolhe a sombra antes do desfoque, útil para criar um contorno suave ao redor de um campo em foco. Experimentar um número por vez, observando o resultado, é a forma mais rápida de internalizar cada papel.",
"É possível empilhar várias sombras separando-as por vírgula, e designers fazem isso para imitar a luz real: uma sombra curta e um pouco mais escura perto da caixa, outra longa e clara mais afastada. Também existe a palavra-chave inset, que joga a sombra para dentro da caixa, criando efeito de botão pressionado ou campo escavado. Sombras internas combinam com fundos claros e bordas discretas em formulários, mas em excesso deixam a interface com aspecto antigo, então dose com moderação.",
"A prima text-shadow segue a mesma lógica, mas projeta a sombra das letras, não da caixa, e não aceita espalhamento nem inset. Ela brilha em títulos sobre fotos ou fundos coloridos, onde um leve escurecimento atrás do texto aumenta o contraste e a leitura. Em textos longos, porém, sombra atrapalha: o olho cansa e a página ganha aspecto borrado. Reserve text-shadow para títulos curtos e chamadas, com deslocamentos pequenos e desfoque generoso, e sempre confira se o texto continua legível para quem tem baixa visão."
],
"code": '''<article class="cartao">
  <h3>Plano Essencial</h3>
  <p>R$ 29/mês para começar.</p>
</article>
<style>
  .cartao {
    width: 280px;
    padding: 24px;
    border-radius: 16px;
    background: #ffffff;
    font-family: Arial, sans-serif;
    box-shadow: 0 2px 4px rgba(15, 23, 42, 0.08),
                0 12px 24px rgba(15, 23, 42, 0.12);
  }
</style>''',
"code_explanation": [
"`box-shadow: 0 2px 4px rgba(15, 23, 42, 0.08)` — primeira sombra, curta e clarinha, colada na base do cartão.",
"`0 12px 24px rgba(15, 23, 42, 0.12)` — segunda sombra, separada por vírgula, mais baixa e desfocada, simulando a luz ambiente.",
"`border-radius: 16px` — a sombra acompanha os cantos arredondados automaticamente, sem configuração extra.",
"`background: #ffffff` — fundo branco sobre página levemente cinza faz a elevação aparecer; sombra sobre fundo igual some.",
"`padding: 24px` — respiro interno para o texto não encostar nas bordas do cartão elevado."
],
"example2_title": "Aplicando numa página de uma academia",
"example2_context": "A academia Corpo Livre tem um banner com foto de alunos treinando e um título por cima. O título branco some nas áreas claras da foto, e o botão de matrícula precisa parecer clicável e elevado.",
"code2": '''<section class="banner">
  <h2>Treine sem filas, no seu ritmo</h2>
  <a class="botao" href="#planos">Ver planos</a>
</section>
<style>
  .banner {
    padding: 64px 24px;
    background: #1f2937 url(treino.jpg) center/cover;
    color: #ffffff;
    font-family: Arial, sans-serif;
  }
  .banner h2 {
    font-size: 2.2rem;
    text-shadow: 0 2px 10px rgba(0, 0, 0, 0.55);
  }
  .botao {
    display: inline-block;
    padding: 12px 28px;
    border-radius: 999px;
    background: #f97316;
    color: #ffffff;
    text-decoration: none;
    font-weight: bold;
    box-shadow: inset 0 -3px 0 rgba(0, 0, 0, 0.25),
                0 8px 16px rgba(0, 0, 0, 0.35);
  }
</style>''',
"example2_explanation": "O título ganha text-shadow escura e desfocada, que cria um halo atrás das letras e salva a leitura sobre a foto. O botão combina duas sombras: uma interna na parte de baixo, que simula a borda inferior de um botão físico, e uma externa que o levanta do fundo. O resultado visual é um banner onde o olhar vai primeiro ao título legível e depois ao botão laranja elevado.",
"hands_on": [
"Crie um cartão branco sobre fundo cinza claro e aplique box-shadow: 0 4px 12px rgba(0,0,0,0.2).",
"Mude o deslocamento horizontal para 12px e depois para -12px, observando a sombra trocar de lado como se a luz mudasse de posição.",
"Aumente o desfoque para 40px e depois reduza a 0, comparando a sombra névoa com a sombra dura e recortada.",
"Adicione um quarto valor de espalhamento, como 6px, e veja a sombra crescer para todos os lados antes de desfocar.",
"Troque a sombra por inset 0 2px 6px rgba(0,0,0,0.3) e note o efeito de caixa escavada.",
"Escreva um título sobre fundo colorido e aplique text-shadow pequena; depois exagere nos valores para sentir quando a leitura piora."
],
"exercise": "Crie um cartão de produto com nome, preço e botão. O cartão deve ter sombra externa suave em duas camadas, e o botão deve parecer pressionado usando sombra interna. Inclua um título de seção com text-shadow discreta sobre fundo azul.",
"solution_code": '''<h2 class="titulo">Ofertas da semana</h2>
<article class="produto">
  <h3>Tênis de corrida</h3>
  <p>R$ 349,90</p>
  <button>Comprar</button>
</article>
<style>
  .titulo {
    background: #1d4ed8;
    color: #ffffff;
    padding: 16px;
    font-family: Arial, sans-serif;
    text-shadow: 0 1px 4px rgba(0, 0, 0, 0.4);
  }
  .produto {
    width: 260px;
    padding: 20px;
    border-radius: 12px;
    font-family: Arial, sans-serif;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1), 0 10px 20px rgba(0,0,0,0.12);
  }
  .produto button {
    padding: 10px 22px;
    border: 0;
    border-radius: 8px;
    background: #e5e7eb;
    box-shadow: inset 0 2px 5px rgba(0,0,0,0.25);
    cursor: pointer;
  }
</style>''',
"solution_explanation": "O cartão flutua com duas sombras externas de intensidades diferentes, enquanto o botão usa inset para parecer afundado, contraste que o olho entende de imediato. O título sobre azul ganha apenas um véu escuro atrás das letras. Se a sombra do cartão parecer uma mancha preta, reduza a opacidade da cor em vez de diminuir o desfoque.",
"challenge": "Reproduza três níveis de elevação lado a lado: um cartão quase colado na página, um médio e um bem flutuante, ajustando deslocamento vertical, desfoque e opacidade de forma coerente, como se a luz viesse sempre do mesmo lugar.",
"common_error": "O erro clássico é usar sombra preta opaca e deslocamento grande, gerando um borrão pesado que rouba atenção do conteúdo. Outro é esquecer a vírgula entre sombras múltiplas, invalidando a declaração inteira sem aviso visual. Para diagnosticar, inspecione o elemento e veja se a propriedade aparece riscada no painel de estilos; depois reduza a opacidade para algo entre 0.08 e 0.2 e compare.",
"quiz": [
{"question": "O que cada valor significa em box-shadow: 0 8px 16px rgba(0,0,0,0.2)?", "answer": "Deslocamento horizontal 0, vertical 8px, desfoque 16px e cor preta com 20% de opacidade.", "explanation": "A ordem é horizontal, vertical, desfoque, espalhamento opcional e cor."},
{"question": "Para que serve a palavra inset?", "answer": "Para projetar a sombra dentro da caixa.", "explanation": "Ela cria efeito escavado ou pressionado, comum em campos e botões ativos."},
{"question": "text-shadow aceita espalhamento e inset?", "answer": "Não, só deslocamentos, desfoque e cor.", "explanation": "A sombra de texto é mais simples e segue o desenho das letras."}
],
"summary": "Você dominou a anatomia da box-shadow, aprendeu a empilhar camadas, usar inset e aplicar text-shadow com moderação em títulos. Sombras translúcidas e coerentes com uma fonte de luz imaginária deixam a interface profissional.",
"next_bridge": "Na próxima aula, o foco muda da decoração para a acessibilidade: outline, o contorno que mostra onde o teclado está."
},
{
"number": 28,
"title": "Contorno e foco: outline",
"objective": "Você saberá usar outline e outline-offset, diferenciar contorno de borda e, principalmente, garantir um foco visível e bonito para quem navega pelo teclado.",
"explanation": [
"O outline é uma linha desenhada ao redor do elemento, por fora da borda, que não ocupa espaço no layout. Essa é a diferença fundamental para a borda: aumentar a borda empurra os vizinhos ou encolhe o conteúdo, enquanto o outline simplesmente se sobrepõe ao redor, podendo até invadir a margem sem mover nada. A sintaxe imita a da borda, como outline: 3px solid #2563eb, e aceita os mesmos estilos. Como não afeta medidas, o outline é perfeito para destacar algo temporariamente sem fazer a página pular.",
"O uso mais importante do outline é indicar foco. Quando uma pessoa navega com a tecla Tab, o navegador desenha um contorno ao redor do link, botão ou campo atual; é esse anel que diz onde ela está na página. Remover esse indicador com outline: none sem oferecer substituto é um dos erros de acessibilidade mais graves e comuns, porque torna o site inutilizável para quem não usa mouse. A regra de ouro é simples: você pode redesenhar o foco à vontade, mas nunca apagá-lo sem colocar outro sinal igualmente visível no lugar.",
"Para redesenhar o foco, combine a pseudo-classe :focus com outline e outline-offset, que afasta o contorno da borda criando um respiro elegante. Um padrão moderno é outline: 3px solid com cor de alto contraste e offset de 2px ou 3px. Você também pode somar uma box-shadow suave como halo. Lembre de testar o contraste do anel tanto sobre fundos claros quanto escuros; um foco azul sobre botão azul desaparece. Muitos sistemas de design usam dois anéis, um claro e um escuro, para funcionar em qualquer fundo.",
"Além do foco, o outline serve como ferramenta de depuração rápida: aplicar outline: 1px solid red em todos os elementos revela caixas invisíveis e ajuda a encontrar o que está estourando a largura da página. Como não altera o layout, ele mostra a verdade sem distorcer as medidas, ao contrário de bordas temporárias. Guarde esse truque: quando um elemento misterioso cria rolagem horizontal, um contorno geral costuma apontar o culpado em segundos. Depois de depurar, lembre de remover a regra antes de publicar."
],
"code": '''<form class="busca">
  <label for="termo">Buscar produto</label>
  <input id="termo" type="search" placeholder="Ex.: caderno">
  <button>Buscar</button>
</form>
<style>
  .busca { font-family: Arial, sans-serif; display: flex; gap: 8px; align-items: end; }
  .busca input {
    padding: 10px 12px;
    border: 1px solid #9ca3af;
    border-radius: 8px;
  }
  .busca input:focus {
    outline: 3px solid #2563eb;
    outline-offset: 2px;
    border-color: #2563eb;
  }
  .busca button {
    padding: 10px 18px;
    border: 0;
    border-radius: 8px;
    background: #2563eb;
    color: #ffffff;
    cursor: pointer;
  }
  .busca button:focus {
    outline: 3px solid #111827;
    outline-offset: 3px;
  }
</style>''',
"code_explanation": [
"`outline: 3px solid #2563eb` — anel azul espesso ao redor do campo quando ele recebe foco pelo teclado ou clique.",
"`outline-offset: 2px` — afasta o anel dois pixels da borda, criando respiro e deixando o foco mais elegante.",
"`border-color: #2563eb` — a borda também muda de cor, reforçando o estado sem alterar o tamanho da caixa.",
"`.busca button:focus` — o botão azul recebe anel quase preto, porque azul sobre azul não teria contraste.",
"`border: 1px solid #9ca3af` — a borda cinza define o campo em repouso; o outline só aparece no foco e não empurra os vizinhos."
],
"example2_title": "Aplicando numa página de uma biblioteca",
"example2_context": "O catálogo da Biblioteca Central é muito usado por leitores que navegam só pelo teclado. Os links dos livros precisam de um foco inconfundível, e a equipe quer um truque rápido para depurar o layout das prateleiras virtuais.",
"code2": '''<nav class="catalogo">
  <a href="#romance">Romances</a>
  <a href="#poesia">Poesia</a>
  <a href="#historia">História</a>
</nav>
<style>
  .catalogo { display: flex; gap: 16px; font-family: Georgia, serif; }
  .catalogo a {
    padding: 8px 14px;
    border-radius: 8px;
    color: #7c2d12;
    background: #fff7ed;
    text-decoration: none;
  }
  .catalogo a:focus {
    outline: 3px dashed #7c2d12;
    outline-offset: 3px;
  }
  /* Depuração temporária: descomente para enxergar todas as caixas */
  /* * { outline: 1px solid red; } */
</style>''',
"example2_explanation": "Os links ganham foco tracejado em marrom escuro, bem visível sobre o fundo creme e com personalidade própria da biblioteca. Como o outline não ocupa espaço, os links vizinhos não se mexem quando o foco anda pela lista. A regra comentada no final é o truque de depuração: ativada por instantes, ela contorna tudo em vermelho e revela caixas problemáticas sem distorcer medidas.",
"hands_on": [
"Crie uma página com três links e um botão, sem nenhum estilo de foco, e navegue com a tecla Tab observando o anel padrão do navegador.",
"Aplique outline: none nos links e tente navegar de novo para sentir na pele como o foco some e a página fica inutilizável pelo teclado.",
"Restaure um foco próprio com outline de 3px sólido colorido e outline-offset de 3px dentro de :focus.",
"Teste o contraste do seu anel sobre fundo claro e sobre fundo escuro, ajustando a cor até ficar evidente nos dois.",
"Adicione temporariamente * { outline: 1px solid red; } e observe todas as caixas da página sem que nada mude de lugar.",
"Remova a regra de depuração e faça uma última volta completa com Tab, conferindo se cada parada é fácil de localizar."
],
"exercise": "Estilize um formulário de login com campos de e-mail e senha e um botão Entrar. Todos os elementos interativos devem ter foco visível com outline de pelo menos 2px, offset e cor contrastante com o fundo. É proibido usar outline: none sem substituto.",
"solution_code": '''<form class="login">
  <label>E-mail <input type="email" required></label>
  <label>Senha <input type="password" required></label>
  <button>Entrar</button>
</form>
<style>
  .login { display: grid; gap: 14px; width: 300px; font-family: Arial, sans-serif; }
  .login input {
    display: block; width: 100%; margin-top: 6px;
    padding: 10px; border: 1px solid #6b7280; border-radius: 8px;
    box-sizing: border-box;
  }
  .login button {
    padding: 12px; border: 0; border-radius: 8px;
    background: #065f46; color: #ffffff; font-weight: bold; cursor: pointer;
  }
  .login input:focus, .login button:focus {
    outline: 3px solid #f59e0b;
    outline-offset: 2px;
  }
</style>''',
"solution_explanation": "O anel âmbar aparece tanto nos campos brancos quanto no botão verde, porque a cor foi escolhida para contrastar com os dois fundos. Agrupar os seletores de foco numa regra só garante consistência e facilita manutenção. O teste de aprovação é navegar só com Tab e Shift+Tab sem nunca perder de vista onde o foco está.",
"challenge": "Crie um foco em anel duplo combinando outline com box-shadow de cor oposta, de modo que ele funcione sobre qualquer fundo, e aplique em links, botões e campos de uma mesma página.",
"common_error": "O erro mais grave é apagar o foco com outline: none só porque o anel padrão parecia feio, deixando usuários de teclado completamente perdidos. Outro deslize é desenhar foco com a mesma cor do fundo ou fino demais, como 1px pontilhado claro. Diagnostique navegando pela página inteira apenas com Tab: se em algum momento você não souber onde está, o foco precisa ser reforçado.",
"quiz": [
{"question": "Qual a diferença prática entre border e outline?", "answer": "A borda ocupa espaço no layout; o outline é desenhado por fora sem mover nada.", "explanation": "Por isso o outline é ideal para foco e depuração temporária."},
{"question": "O que outline-offset faz?", "answer": "Afasta o contorno da borda do elemento.", "explanation": "Valores positivos criam um respiro entre a caixa e o anel de foco."},
{"question": "Por que outline: none sozinho é um problema?", "answer": "Porque apaga o indicador de foco de quem navega pelo teclado.", "explanation": "Sem substituto visível, a pessoa não sabe qual elemento está ativo."}
],
"summary": "Você aprendeu que outline contorna sem ocupar espaço, que outline-offset dá respiro ao anel e que foco visível é requisito de acessibilidade, não enfeite. Também ganhou um truque de depuração para enxergar todas as caixas da página.",
"next_bridge": "A próxima aula muda o comportamento das caixas em si: display block, inline e inline-block, a base de todo layout."
},
{
"number": 29,
"title": "Display: block, inline e inline-block",
"objective": "Você saberá diferenciar elementos de bloco, em linha e inline-block, prever como cada um ocupa espaço e transformar o comportamento de links, imagens e caixas com a propriedade display.",
"explanation": [
"Todo elemento HTML nasce com um comportamento de exibição padrão. Elementos de bloco, como div, p, h1 e section, ocupam toda a largura disponível e empurram o próximo conteúdo para a linha de baixo, como parágrafos num livro. Eles aceitam largura, altura, margens e paddings em todos os lados. Visualmente, pense em caixas empilhadas: mesmo que o texto seja curto, a caixa de bloco estica até as bordas do contêiner, e é por isso que um fundo colorido num parágrafo pinta a linha inteira, não só atrás das palavras.",
"Elementos em linha, como span, a, strong e em, comportam-se como palavras dentro de uma frase: ocupam apenas o espaço do conteúdo e fluem lado a lado, quebrando para a próxima linha quando necessário. Em troca dessa fluidez, eles ignoram largura e altura declaradas, e margens verticais não empurram os vizinhos de cima e de baixo. É por isso que tentar dar width e height a um link comum não surte efeito, e que padding vertical num span pode pintar por cima das linhas vizinhas sem afastá-las, gerando sobreposição confusa.",
"O inline-block é o meio-termo: o elemento flui lado a lado como palavra, mas aceita largura, altura e margens completas como bloco. Ele foi, por anos, a forma de montar grades de cartões, menus horizontais e botões com tamanho controlado, antes de Flexbox e Grid dominarem. Ainda hoje é útil para etiquetas, botões e miniaturas alinhadas em sequência. Um detalhe famoso: espaços em branco no HTML entre elementos inline-block viram um espacinho visual entre eles, como entre palavras, o que surpreende quem espera caixas coladas.",
"Com a propriedade display você troca o comportamento de qualquer elemento: um link vira bloco para preencher um cartão clicável inteiro, uma lista vira linha de menu, um span ganha dimensões. Também existe display: none, que remove o elemento do layout como se não existisse, tema aprofundado na próxima aula. A escolha do display é a primeira decisão de qualquer layout: antes de alinhar com Flexbox ou Grid, pergunte se cada peça deve empilhar, fluir com o texto ou formar uma fileira de caixas dimensionáveis."
],
"code": '''<nav class="menu">
  <a href="#inicio">Início</a>
  <a href="#cursos">Cursos</a>
  <a href="#contato">Contato</a>
</nav>
<style>
  .menu { font-family: Arial, sans-serif; background: #111827; padding: 12px; }
  .menu a {
    display: inline-block;
    padding: 10px 18px;
    margin-right: 8px;
    border-radius: 8px;
    background: #1f2937;
    color: #ffffff;
    text-decoration: none;
  }
</style>''',
"code_explanation": [
"`display: inline-block` — transforma os links, que nascem em linha, em caixinhas lado a lado que aceitam padding e margem completos.",
"`padding: 10px 18px` — agora o respiro interno empurra de verdade, aumentando a área clicável do link em todas as direções.",
"`margin-right: 8px` — separa os itens do menu de forma previsível, somando-se ao espaço natural entre elementos em linha.",
"`background: #1f2937` — o fundo pinta a caixa inteira do link, mostrando visualmente o tamanho real de cada item.",
"`text-decoration: none` — remove o sublinhado padrão, já que o fundo e o formato de botão comunicam que é clicável."
],
"example2_title": "Aplicando numa página de uma loja de roupas",
"example2_context": "A vitrine da loja Trama tem etiquetas de tamanho, P, M e G, que precisam ficar lado a lado com tamanho fixo e texto centralizado. Sem o display certo, as etiquetas ficam tortas e com larguras diferentes.",
"code2": '''<p class="tamanhos">
  <span>P</span><span>M</span><span>G</span><span>GG</span>
</p>
<style>
  .tamanhos { font-family: Arial, sans-serif; }
  .tamanhos span {
    display: inline-block;
    width: 44px;
    height: 44px;
    line-height: 44px;
    margin-right: 8px;
    border: 1px solid #9ca3af;
    border-radius: 8px;
    text-align: center;
    font-weight: bold;
  }
</style>''',
"example2_explanation": "Cada span vira um quadradinho de 44 pixels, todos alinhados na mesma fileira, com a letra centralizada pela combinação de text-align e line-height igual à altura. Se o display continuasse inline, largura e altura seriam ignoradas e cada etiqueta teria o tamanho da letra. Repare que os spans foram escritos colados no HTML para não surgir espaço extra entre eles além da margem planejada.",
"hands_on": [
"Crie uma página com um parágrafo, um link e um span, todos com fundo colorido, e observe quem ocupa a linha inteira e quem abraça só o texto.",
"Tente aplicar width: 200px e height: 80px no link e confirme que nada acontece enquanto ele for inline.",
"Mude o link para display: inline-block e veja as dimensões passarem a valer, com o link virando uma caixa na linha.",
"Transforme o parágrafo em display: inline e observe o fundo encolher até o texto e o conteúdo seguinte subir para a mesma linha.",
"Monte quatro spans como etiquetas lado a lado, primeiro com quebras de linha no HTML entre eles, depois colados, e compare o espaçamento.",
"Por fim, aplique display: block a um link dentro de um cartão e confirme que ele passa a ocupar toda a largura, ótimo para área clicável grande."
],
"exercise": "Construa um menu horizontal com quatro links em formato de botão usando inline-block, e abaixo um aviso em bloco ocupando toda a largura. Cada botão deve ter largura mínima igual, padding confortável e margem entre itens, sem usar Flexbox.",
"solution_code": '''<nav class="acoes">
  <a href="#comprar">Comprar</a>
  <a href="#trocar">Trocar</a>
  <a href="#devolver">Devolver</a>
  <a href="#ajuda">Ajuda</a>
</nav>
<p class="aviso">Frete grátis em pedidos acima de R$ 199.</p>
<style>
  .acoes { font-family: Arial, sans-serif; }
  .acoes a {
    display: inline-block;
    min-width: 110px;
    padding: 12px 0;
    margin-right: 10px;
    border-radius: 8px;
    background: #0f766e;
    color: #ffffff;
    text-align: center;
    text-decoration: none;
    font-weight: bold;
  }
  .aviso {
    display: block;
    margin-top: 16px;
    padding: 12px;
    background: #fef3c7;
    font-family: Arial, sans-serif;
  }
</style>''',
"solution_explanation": "Os links viram botões uniformes porque inline-block respeita min-width e padding, enquanto o aviso em bloco estica pela largura toda e empurra o que vier depois. Se os botões ficarem com larguras diferentes, provavelmente faltou min-width; se quebrarem para a linha de baixo cedo demais, some as margens e o espaço entre elementos em linha.",
"challenge": "Recrie uma fileira de três cartões de produto apenas com inline-block e vertical-align: top, lidando com o espaço em branco entre eles e com cartões de alturas diferentes sem desalinhar o topo.",
"common_error": "O erro clássico é declarar largura e altura num elemento inline e concluir que o CSS não funciona, quando na verdade o display é que ignora dimensões. Outro é estranhar o espacinho entre caixas inline-block, que vem das quebras de linha no HTML. Diagnostique inspecionando o display computado do elemento e, para o espaço, cole as tags ou controle com margem consciente.",
"quiz": [
{"question": "Por que width não funciona num span comum?", "answer": "Porque span é inline e elementos em linha ignoram largura e altura.", "explanation": "É preciso mudar para inline-block ou block para dimensionar a caixa."},
{"question": "O que inline-block combina?", "answer": "Fluxo lado a lado com dimensões e margens de bloco.", "explanation": "Ele flui como palavra, mas aceita width, height e margens verticais."},
{"question": "De onde vem o espaço entre caixas inline-block?", "answer": "Dos espaços e quebras de linha no HTML entre as tags.", "explanation": "O navegador trata esse branco como espaço entre palavras."}
],
"summary": "Você aprendeu que blocos empilham e esticam, elementos em linha fluem como palavras ignorando dimensões, e inline-block une os dois mundos. Trocar o display é a ferramenta básica para transformar links em botões e spans em etiquetas.",
"next_bridge": "Na próxima aula, veremos como esconder elementos de verdade: visibilidade, opacidade e display none, cada um com um efeito diferente no layout."
},
{
"number": 30,
"title": "Visibilidade e opacidade",
"objective": "Você saberá esconder elementos com display: none, visibility: hidden e opacity, entendendo o que acontece com o espaço, os cliques e os leitores de tela em cada caso.",
"explanation": [
"Existem três formas principais de fazer algo sumir da tela, e cada uma trata o espaço de um jeito. Com display: none, o elemento é removido do layout por completo: não ocupa espaço, não recebe cliques e some também para leitores de tela, como se o HTML não estivesse lá. É a escolha certa para painéis fechados, abas inativas e conteúdo que só deve existir em outro estado da interface. Quando o elemento volta, os vizinhos se rearranjam, o que pode causar um salto visual se você não planejar.",
"Com visibility: hidden, o elemento fica invisível, mas o buraco dele permanece: o espaço continua reservado e os vizinhos não se mexem. Pense numa cadeira vazia guardando lugar na mesa. Isso é útil quando algo vai aparecer e desaparecer repetidamente e você não quer a página tremendo, ou para manter alinhamento de grade. O elemento escondido assim não recebe cliques nem foco, e leitores de tela também o ignoram. Existe ainda visibility: collapse, pensado para linhas de tabela, pouco usado fora desse contexto.",
"A opacidade trabalha em outra camada: opacity aceita valores de 0 a 1 e torna o elemento translúcido, incluindo texto, fundo e filhos, como um vidro fosco. Com opacity: 0 o elemento some da vista, mas continua ocupando espaço, recebendo cliques e sendo lido por tecnologias assistivas, o que pode criar botões invisíveis clicáveis, um pesadelo de usabilidade. Em compensação, a opacidade é animável: transições suaves de fade usam opacity porque o navegador consegue interpolar os valores intermediários, ao contrário de display, que liga e desliga de uma vez.",
"Escolher entre os três é decidir o que deve acontecer com espaço, interação e acessibilidade. Para esconder de todos e liberar espaço, display: none. Para guardar o lugar sem mostrar, visibility: hidden. Para efeitos visuais e animações de aparecer e sumir, opacity, combinada com visibility ou pointer-events quando o elemento invisível não deve ser clicável. Um padrão profissional de fade combina opacity com transition e alterna visibility no fim, garantindo beleza visual sem armadilhas invisíveis para mouse e teclado."
],
"code": '''<div class="galeria">
  <figure>
    <img src="praia.jpg" alt="Praia ao entardecer">
    <figcaption>Praia do Forte</figcaption>
  </figure>
</div>
<style>
  .galeria figure { position: relative; width: 320px; margin: 0; font-family: Arial, sans-serif; }
  .galeria img { width: 100%; display: block; border-radius: 12px; }
  .galeria figcaption {
    position: absolute;
    left: 0; right: 0; bottom: 0;
    padding: 12px;
    background: rgba(0, 0, 0, 0.65);
    color: #ffffff;
    border-radius: 0 0 12px 12px;
    opacity: 0;
    transition: opacity 0.3s ease;
  }
  .galeria figure:hover figcaption,
  .galeria figure:focus-within figcaption { opacity: 1; }
</style>''',
"code_explanation": [
"`opacity: 0` — a legenda começa totalmente transparente sobre a foto, mas continua existindo no layout.",
"`transition: opacity 0.3s ease` — anima a mudança de opacidade em 0,3 segundo, criando o efeito fade suave.",
"`.galeria figure:hover figcaption` — ao passar o mouse sobre a foto, a legenda aparece gradualmente.",
"`:focus-within` — garante o mesmo aparecimento para quem navega pelo teclado e foca algo dentro da figura.",
"`background: rgba(0, 0, 0, 0.65)` — fundo preto translúcido só na legenda, sem afetar a opacidade do texto, diferente de usar opacity no bloco todo."
],
"example2_title": "Aplicando numa página de uma clínica",
"example2_context": "A página da Clínica Vida Plena tem abas de convênios, horários e equipe. Só uma aba aparece por vez, e um selo de vagas abertas precisa piscar discretamente sem empurrar o texto ao redor.",
"code2": '''<section class="abas">
  <div class="painel ativo"><h3>Convênios</h3><p>Aceitamos os principais planos.</p></div>
  <div class="painel"><h3>Horários</h3><p>Segunda a sábado, das 7h às 19h.</p></div>
  <p>Agende sua consulta <span class="selo">vagas abertas</span></p>
</section>
<style>
  .abas { font-family: Arial, sans-serif; }
  .painel { display: none; padding: 16px; border: 1px solid #d1d5db; border-radius: 12px; }
  .painel.ativo { display: block; }
  .selo {
    background: #dcfce7;
    color: #166534;
    padding: 2px 10px;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: bold;
  }
</style>''',
"example2_explanation": "Os painéis inativos usam display: none, liberando espaço e sumindo também para leitores de tela, enquanto o painel ativo volta a ser bloco. Se fosse usado visibility: hidden, a página teria buracos enormes onde estão as abas fechadas. O selo, por outro lado, é apenas um destaque visual permanente; se ele fosse escondido com opacity zero, continuaria ocupando espaço e sendo lido, o que não faria sentido aqui.",
"hands_on": [
"Crie três caixas coloridas empilhadas e esconda a do meio com display: none, observando a terceira subir e ocupar o lugar.",
"Troque para visibility: hidden e note o buraco vazio mantendo as vizinhas exatamente onde estavam.",
"Use opacity: 0.5 na caixa do meio e veja texto e fundo ficarem translúcidos juntos; depois teste opacity: 0.",
"Com opacity: 0, tente clicar e selecionar o texto invisível para comprovar que ele continua interativo.",
"Adicione um botão dentro da caixa invisível e navegue com Tab até ele, percebendo o risco de foco invisível.",
"Combine opacity com transition e hover para criar um fade de entrada e saída suave numa legenda ou cartão."
],
"exercise": "Monte um cartão de aviso com um botão Fechar apenas visual: ao passar o mouse sobre o cartão, um texto extra aparece com fade usando opacity e transition. Inclua também uma mensagem de sucesso escondida com display: none e outra com visibility: hidden, e comente no código a diferença de espaço entre elas.",
"solution_code": '''<article class="aviso">
  <h3>Manutenção programada</h3>
  <p class="extra">O sistema ficará fora do ar no domingo, das 2h às 4h.</p>
  <!-- display none: não ocupa espaço; visibility hidden: guarda o lugar -->
  <p class="sucesso">Tudo certo por aqui.</p>
  <p class="reserva">Espaço reservado.</p>
</article>
<style>
  .aviso { width: 320px; padding: 20px; border: 1px solid #f59e0b; border-radius: 12px; font-family: Arial, sans-serif; }
  .extra { opacity: 0; transition: opacity 0.35s ease; }
  .aviso:hover .extra { opacity: 1; }
  .sucesso { display: none; }
  .reserva { visibility: hidden; }
</style>''',
"solution_explanation": "O texto extra surge com fade porque opacity é animável, enquanto a mensagem de sucesso some sem deixar rastro e a de reserva mantém um buraco visível no cartão. Se o fade não acontecer, confira se a transition está no estado inicial e se o hover está aplicado ao contêiner certo. O exercício é aprovado quando você consegue explicar, olhando a tela, qual técnica escondeu cada parte.",
"challenge": "Crie um tooltip que aparece com fade e, quando invisível, não pode ser clicado nem focado, combinando opacity, visibility e transition com atraso para a visibilidade só mudar no fim do fade de saída.",
"common_error": "O erro mais perigoso é esconder com opacity: 0 um botão ou link que continua clicável e focável, criando armadilhas invisíveis. Outro é usar visibility: hidden esperando liberar espaço e estranhar o buraco na página. Para diagnosticar, inspecione o elemento e confira display, visibility e opacity computados; depois teste clique e Tab na área aparentemente vazia.",
"quiz": [
{"question": "Qual técnica libera o espaço do elemento escondido?", "answer": "display: none.", "explanation": "O elemento sai do layout e os vizinhos ocupam o lugar."},
{"question": "O que acontece com cliques num elemento com opacity: 0?", "answer": "Ele continua recebendo cliques normalmente.", "explanation": "Opacidade é só visual; espaço e interação permanecem."},
{"question": "Por que fades usam opacity e não display?", "answer": "Porque opacity tem valores intermediários animáveis.", "explanation": "Display liga e desliga de uma vez, sem transição suave."}
],
"summary": "Você aprendeu a diferença entre sumir do layout, ficar invisível guardando lugar e ficar transparente mantendo interação. A escolha certa depende de espaço, clique e acessibilidade, e fades profissionais combinam opacity com visibility.",
"next_bridge": "Na próxima aula, o problema é o contrário: conteúdo demais para a caixa, e como controlar o transbordamento com overflow."
},
{
"number": 31,
"title": "Transbordamento: overflow",
"objective": "Você saberá controlar o que acontece quando o conteúdo é maior que a caixa usando overflow visible, hidden, scroll e auto, e evitará rolagem indesejada na página.",
"explanation": [
"Transbordamento acontece quando o conteúdo não cabe na caixa: um texto longo numa altura fixa, uma imagem maior que o cartão, uma palavra gigante sem espaços. Por padrão, overflow: visible deixa o conteúdo vazar para fora e pintar por cima dos vizinhos, o que pode parecer bagunça, mas é a escolha segura do navegador para não esconder informação. Entender esse padrão explica muitos mistérios visuais, como textos sobrepostos e fundos que não acompanham o conteúdo que escapou.",
"Com overflow: hidden, tudo que passa da borda é cortado e some, sem barra de rolagem. É a ferramenta por trás de cantos arredondados com foto dentro, de animações de revelar conteúdo e de máscaras visuais. O risco é cortar informação importante sem aviso, principalmente quando o usuário aumenta a fonte ou a tela é menor que o previsto. Use hidden quando o corte for intencional e decorativo, nunca como forma de esconder texto essencial que a pessoa precisa ler.",
"As opções scroll e auto criam uma área rolável dentro da caixa. Scroll mostra barras sempre, mesmo sem necessidade; auto mostra só quando o conteúdo realmente transborda, e por isso é quase sempre a melhor escolha. Você pode controlar cada eixo com overflow-x e overflow-y, por exemplo permitindo rolagem vertical numa lista de mensagens e proibindo a horizontal. Áreas roláveis internas são comuns em chats, tabelas largas no celular e painéis de código, mas exigem cuidado: rolagem dentro de rolagem confunde, e no toque pode prender o dedo do usuário.",
"Um caso especial merece atenção: palavras ou URLs muito longas sem espaços não quebram sozinhas e estouram a caixa mesmo sem altura fixa. Para isso existem overflow-wrap: break-word e word-break, que autorizam a quebra quando necessário. Também vale lembrar que overflow diferente de visible cria um novo contexto de formatação, o que afeta floats e margens internas, e que ele pode cortar sombras e outlines de filhos posicionados. Ao depurar uma sombra cortada ou um menu suspenso invisível, suspeite sempre de um ancestral com overflow: hidden."
],
"code": '''<div class="conversa">
  <p><strong>Ana:</strong> Bom dia! Vocês entregam no sábado?</p>
  <p><strong>Loja:</strong> Entregamos sim, das 9h às 13h.</p>
  <p><strong>Ana:</strong> Perfeito, vou finalizar o pedido agora.</p>
  <p><strong>Loja:</strong> Obrigado! Qualquer dúvida é só chamar.</p>
  <p><strong>Ana:</strong> Combinado, até sábado.</p>
</div>
<style>
  .conversa {
    width: 320px;
    height: 160px;
    overflow-y: auto;
    overflow-x: hidden;
    padding: 16px;
    border: 1px solid #d1d5db;
    border-radius: 12px;
    font-family: Arial, sans-serif;
    background: #f9fafb;
  }
</style>''',
"code_explanation": [
"`height: 160px` — altura fixa cria o limite; sem limite, não haveria transbordamento para controlar.",
"`overflow-y: auto` — a barra vertical aparece só porque as mensagens passam da altura; se coubessem, nenhuma barra surgiria.",
"`overflow-x: hidden` — proíbe rolagem horizontal, cortando qualquer vazamento lateral indesejado.",
"`border-radius: 12px` — a área rolável respeita os cantos arredondados do contêiner.",
"`padding: 16px` — respiro interno para as mensagens não colarem nas bordas nem na barra de rolagem."
],
"example2_title": "Aplicando numa página de uma escola de música",
"example2_context": "A Escola Som Livre lista os horários das turmas numa tabela larga. No celular, a tabela estoura a tela e cria rolagem horizontal na página inteira, arruinando a leitura de todo o site.",
"code2": '''<div class="tabela-rolavel">
  <table>
    <thead>
      <tr><th>Instrumento</th><th>Segunda</th><th>Terça</th><th>Quarta</th><th>Quinta</th><th>Sexta</th></tr>
    </thead>
    <tbody>
      <tr><td>Violão</td><td>14h</td><td>—</td><td>14h</td><td>—</td><td>16h</td></tr>
      <tr><td>Piano</td><td>—</td><td>15h</td><td>—</td><td>15h</td><td>—</td></tr>
    </tbody>
  </table>
</div>
<style>
  .tabela-rolavel { overflow-x: auto; font-family: Arial, sans-serif; }
  .tabela-rolavel table { border-collapse: collapse; min-width: 560px; }
  .tabela-rolavel th, .tabela-rolavel td {
    border: 1px solid #d1d5db;
    padding: 10px 14px;
    text-align: left;
  }
</style>''',
"example2_explanation": "A tabela mantém uma largura mínima confortável, e quem rola horizontalmente é só o contêiner dela, não a página inteira. No computador, onde tudo cabe, nenhuma barra aparece graças ao auto. Visualmente, no celular a pessoa desliza a tabela para o lado com o dedo, enquanto título e textos ao redor ficam firmes, que é exatamente o comportamento esperado.",
"hands_on": [
"Crie uma caixa de 200px de altura com texto bem longo e observe o vazamento padrão por cima do conteúdo seguinte.",
"Aplique overflow: hidden e veja o texto ser cortado na borda inferior, sem nenhuma forma de alcançar o restante.",
"Troque para overflow: auto e role dentro da caixa com mouse e teclado, notando a barra que surge só por necessidade.",
"Teste overflow: scroll numa caixa com pouco texto e compare as barras sempre presentes, mesmo sem transbordamento.",
"Coloque uma URL gigante sem espaços numa caixa estreita e corrija o estouro com overflow-wrap: break-word.",
"Crie um cartão com cantos arredondados e imagem no topo, removendo e recolocando overflow: hidden para ver a foto vazar e ser recortada."
],
"exercise": "Construa uma lista de notificações com altura máxima de 220px e rolagem vertical automática, sem rolagem horizontal. Inclua pelo menos oito itens e um item com uma palavra muito longa que não pode estourar a largura da lista.",
"solution_code": '''<ul class="notificacoes">
  <li>Seu pedido foi enviado.</li>
  <li>Pagamento confirmado.</li>
  <li>Nova mensagem da loja.</li>
  <li>Cupom de aniversário disponível.</li>
  <li>Endereço atualizado com sucesso.</li>
  <li>Produto voltou ao estoque.</li>
  <li>Acompanhe em https://exemplo.com/rastreio/pedido-muito-longo-sem-espacos</li>
  <li>Avalie sua última compra.</li>
</ul>
<style>
  .notificacoes {
    max-height: 220px;
    overflow-y: auto;
    overflow-x: hidden;
    width: 340px;
    margin: 0;
    padding: 16px 16px 16px 36px;
    border: 1px solid #d1d5db;
    border-radius: 12px;
    font-family: Arial, sans-serif;
    overflow-wrap: break-word;
  }
  .notificacoes li { margin-bottom: 10px; }
</style>''',
"solution_explanation": "A lista rola por dentro quando passa de 220 pixels, a página ao redor fica parada e a URL longa quebra em vez de empurrar a largura. Usar max-height em vez de height permite que listas curtas encolham naturalmente. Se surgir rolagem horizontal, procure um item sem quebra ou padding somando além da largura sem border-box.",
"challenge": "Faça um carrossel simples de cartões com overflow-x: auto e cartões de largura fixa que não encolhem, e observe como a rolagem horizontal se comporta no mouse e no toque.",
"common_error": "O erro mais frustrante é um menu suspenso ou sombra cortados por um ancestral com overflow: hidden esquecido no código. Outro é usar hidden para esconder texto que transborda em telas pequenas, apagando conteúdo importante. Diagnostique subindo pela árvore de ancestrais no inspetor, procurando overflow diferente de visible, e teste sempre com fonte ampliada e janela estreita.",
"quiz": [
{"question": "Qual a diferença entre overflow scroll e auto?", "answer": "Scroll mostra barras sempre; auto, só quando há transbordamento.", "explanation": "Por isso auto é a escolha padrão em áreas roláveis."},
{"question": "Para que serve overflow: hidden num cartão com foto?", "answer": "Para recortar a foto nos cantos arredondados do cartão.", "explanation": "O conteúdo que passa da borda é cortado seguindo a curva."},
{"question": "Como evitar que uma URL longa estoure a caixa?", "answer": "Com overflow-wrap: break-word.", "explanation": "A propriedade autoriza quebrar a palavra quando ela não cabe."}
],
"summary": "Você aprendeu os quatro comportamentos de overflow, a controlar cada eixo separadamente e a domar palavras longas com overflow-wrap. Também viu que hidden recorta menus e sombras, então merece suspeita em qualquer depuração visual.",
"next_bridge": "A próxima aula entra no posicionamento: static e relative, o primeiro passo para tirar elementos do fluxo com controle."
},
{
"number": 32,
"title": "Posicionamento estático e relativo",
"objective": "Você entenderá o fluxo normal do documento, o que position: static significa e como position: relative desloca um elemento sem afetar os vizinhos, servindo de âncora para filhos absolutos.",
"explanation": [
"Por padrão, todo elemento é position: static, ou seja, segue o fluxo normal do documento: blocos empilham de cima para baixo, elementos em linha fluem como palavras, e cada caixa ocupa seu lugar reservado. Nesse estado, as propriedades top, right, bottom e left são simplesmente ignoradas, o que confunde iniciantes que tentam mover uma caixa com top: 20px e nada acontece. O fluxo normal é um grande aliado: ele garante que textos não se sobreponham e que a página se adapte a qualquer largura sem esforço.",
"Com position: relative, o elemento continua ocupando exatamente o mesmo espaço no fluxo, mas passa a aceitar deslocamentos visuais com top, right, bottom e left. Top positivo empurra a pintura para baixo, left positivo para a direita, e os vizinhos nem percebem: eles continuam alinhados como se o elemento não tivesse se mexido, podendo até ficar um buraco onde ele estava. Visualmente, é como levantar um adesivo e colá-lo um pouco ao lado, deixando a marca original vazia na página.",
"Deslocamentos relativos pequenos têm usos práticos: alinhar um ícone com o texto, dar um empurrãozinho num selo, criar efeito de botão que afunda ao ser clicado. Mas o papel mais importante do relative é outro: ele transforma o elemento em referência para descendentes com position: absolute, assunto da próxima aula. Sem um ancestral posicionado, o filho absoluto se ancora na página inteira; com um pai relative, ele se ancora no pai, que é quase sempre o que você quer para selos, legendas sobre fotos e menus suspensos.",
"Vale comparar relative com margin, porque os dois movem coisas de jeitos opostos. Margem empurra o elemento e todos os vizinhos, reorganizando o layout; deslocamento relativo move só a pintura daquele elemento, podendo sobrepor vizinhos sem empurrar ninguém. Se a intenção é dar respiro permanente, use margem ou padding. Se é um ajuste visual fino ou uma sobreposição temporária, relative é a ferramenta. Confundir os dois gera layouts que quebram quando o conteúdo muda de tamanho."
],
"code": '''<p class="preco">R$ 89<span class="centavos">,90</span></p>
<style>
  .preco {
    font-family: Arial, sans-serif;
    font-size: 2.4rem;
    font-weight: bold;
    color: #065f46;
  }
  .centavos {
    position: relative;
    top: -14px;
    font-size: 1.1rem;
  }
</style>''',
"code_explanation": [
"`position: relative` — tira os centavos do comportamento estático e habilita o deslocamento com top.",
"`top: -14px` — sobe a pintura dos centavos catorze pixels, alinhando-os ao topo do número grande, como em etiquetas de preço.",
"`font-size: 1.1rem` — centavos menores reforçam a hierarquia: o olho lê primeiro os reais, depois os centavos.",
"Sem o relative, o top seria ignorado e os centavos ficariam na linha de base, no mesmo nível inferior do preço.",
"O espaço original dos centavos continua reservado, então nada ao redor se mexe por causa do deslocamento."
],
"example2_title": "Aplicando numa página de uma papelaria",
"example2_context": "A papelaria Traço Fino quer um cartão de produto preparado para receber um selo de desconto no canto. Antes do selo, é preciso transformar o cartão na âncora certa e ajustar o ícone de estrela da avaliação.",
"code2": '''<article class="produto">
  <h3>Caderno pautado</h3>
  <p class="avaliacao"><span class="estrela">★</span> 4,8 (212 avaliações)</p>
  <p>R$ 24,90</p>
</article>
<style>
  .produto {
    position: relative;
    width: 260px;
    padding: 20px;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    font-family: Arial, sans-serif;
  }
  .estrela {
    position: relative;
    top: 1px;
    color: #f59e0b;
    font-size: 1.15rem;
  }
</style>''',
"example2_explanation": "O cartão recebe position: relative sem nenhum deslocamento: ele não se move um pixel, mas vira a referência para qualquer filho absoluto que venha depois, como o selo de desconto da próxima aula. Já a estrela usa um deslocamento de apenas um pixel para alinhar opticamente com o texto, ajuste fino que margem não faria sem empurrar a linha. São os dois usos clássicos do relative lado a lado: âncora invisível e empurrãozinho visual.",
"hands_on": [
"Crie três caixas empilhadas e tente mover a do meio com top: 30px sem mudar o position, confirmando que nada acontece no modo estático.",
"Aplique position: relative à caixa do meio e repita o top, observando ela descer por cima da terceira sem empurrá-la.",
"Note o buraco deixado no lugar original e como os vizinhos continuam alinhados como se nada tivesse mudado.",
"Experimente left negativo e positivo para sentir a direção de cada deslocamento em relação à posição original.",
"Compare com margin-top: 30px na mesma caixa e veja todos os vizinhos descerem juntos, reorganizando o layout.",
"Faça um preço com centavos elevados usando relative e ajuste o top até o alinhamento ficar bonito."
],
"exercise": "Crie um botão que parece afundar ao passar o mouse: em repouso ele tem sombra inferior; no hover, desloca-se 2px para baixo com position: relative e a sombra diminui. Inclua também um título com um asterisco elevado como nota de rodapé visual.",
"solution_code": '''<button class="comprar">Comprar agora</button>
<p class="nota">Frete calculado no carrinho<span class="asterisco">*</span></p>
<style>
  .comprar {
    position: relative;
    top: 0;
    padding: 14px 28px;
    border: 0;
    border-radius: 10px;
    background: #2563eb;
    color: #ffffff;
    font-weight: bold;
    cursor: pointer;
    box-shadow: 0 4px 0 #1e40af;
    transition: top 0.1s ease, box-shadow 0.1s ease;
  }
  .comprar:hover { top: 2px; box-shadow: 0 2px 0 #1e40af; }
  .nota { font-family: Arial, sans-serif; }
  .asterisco { position: relative; top: -6px; color: #dc2626; font-weight: bold; }
</style>''',
"solution_explanation": "O botão desce dois pixels e perde metade da sombra, simulando o pressionar de um botão físico, sem empurrar o texto abaixo porque o deslocamento relativo não reorganiza o fluxo. O asterisco sobe como sobrescrito. Se o layout ao redor pular durante o hover, provavelmente você usou margem em vez de deslocamento relativo.",
"challenge": "Monte uma fileira de três cartões e desloque o do meio para cima com relative, sobrepondo levemente os vizinhos, e depois explique por escrito por que o espaço original dele continua vazio.",
"common_error": "O erro mais comum é usar top e left em elemento estático e achar que o CSS quebrou, quando na verdade essas propriedades só funcionam em elementos posicionados. Outro é usar deslocamento relativo grande para montar layout inteiro, deixando buracos e sobreposições que quebram em telas diferentes. Diagnostique conferindo o position computado no inspetor antes de culpar os valores de top e left.",
"quiz": [
{"question": "Por que top: 20px não move um elemento comum?", "answer": "Porque ele é static por padrão e ignora top, right, bottom e left.", "explanation": "É preciso um position diferente de static para deslocar."},
{"question": "O que acontece com os vizinhos quando um elemento relative se desloca?", "answer": "Nada: eles ficam onde estavam e o espaço original permanece reservado.", "explanation": "Só a pintura do elemento se move, podendo sobrepor vizinhos."},
{"question": "Qual o papel mais importante do relative em layouts reais?", "answer": "Servir de âncora para filhos com position: absolute.", "explanation": "O filho absoluto se posiciona em relação ao ancestral posicionado mais próximo."}
],
"summary": "Você aprendeu que static é o fluxo normal que ignora deslocamentos, e que relative move só a pintura sem reorganizar vizinhos. Também viu seu papel de âncora para elementos absolutos e a diferença para margens.",
"next_bridge": "Na próxima aula, o filho absoluto entra em cena: selos sobre fotos, legendas e menus posicionados com precisão dentro do pai relative."
},
{
"number": 33,
"title": "Posicionamento absoluto",
"objective": "Você saberá tirar elementos do fluxo com position: absolute, ancorá-los num pai relative usando top, right, bottom e left, e centralizar elementos sobrepostos com transform.",
"explanation": [
"Um elemento com position: absolute sai completamente do fluxo: os vizinhos se fecham como se ele não existisse, e ele passa a flutuar sobre a página. Suas coordenadas top, right, bottom e left são medidas em relação ao ancestral posicionado mais próximo, isto é, o primeiro pai ou avô com position diferente de static. Se nenhum ancestral for posicionado, a referência vira a área inicial da página, e o elemento pode parar num canto inesperado, longe de onde você imaginava. Por isso a dupla pai relative e filho absolute é um dos padrões mais repetidos do CSS.",
"Você pode ancorar por qualquer combinação de lados. Top e left prendem no canto superior esquerdo; bottom e right, no inferior direito; declarar left e right ao mesmo tempo estica o elemento entre os dois lados, truque usado em barras e legendas que ocupam toda a largura do pai. Declarar top e bottom estica na vertical. Quando só um lado é declarado, o outro fica automático e o tamanho vem do conteúdo. Visualize o pai como uma moldura e o filho como um adesivo que você cola encostado em bordas específicas dessa moldura.",
"Centralizar um elemento absoluto exige um truque clássico: left: 50% e top: 50% colocam o canto superior esquerdo do filho exatamente no centro do pai, e transform: translate(-50%, -50%) puxa o filho de volta metade do próprio tamanho, centralizando de verdade. Esse padrão serve para textos sobre banners, botões de play sobre vídeos e janelas modais. Sem o translate, o elemento fica deslocado para baixo e para a direita do centro, erro que todo iniciante comete uma vez e nunca mais esquece depois de ver.",
"Como o absoluto flutua, ele pode cobrir textos e botões, e não empurra nada para abrir espaço. Use-o para elementos decorativos ou sobrepostos por natureza: selos de desconto, ícones dentro de campos, legendas sobre fotos, menus suspensos e dicas flutuantes. Evite montar o layout principal com absolutos, porque alturas variáveis e telas diferentes fazem tudo se sobrepor. A pergunta de controle é: se o conteúdo vizinho crescer, este elemento deve acompanhar o fluxo ou continuar flutuando? Se deve acompanhar, ele não é absoluto."
],
"code": '''<article class="produto">
  <span class="selo">-30%</span>
  <img src="mochila.jpg" alt="Mochila azul de costas">
  <h3>Mochila urbana</h3>
  <p>R$ 139,90</p>
</article>
<style>
  .produto {
    position: relative;
    width: 260px;
    padding: 16px;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    font-family: Arial, sans-serif;
  }
  .produto img { width: 100%; display: block; border-radius: 8px; }
  .selo {
    position: absolute;
    top: 24px;
    right: 24px;
    background: #dc2626;
    color: #ffffff;
    padding: 4px 10px;
    border-radius: 999px;
    font-weight: bold;
    font-size: 0.85rem;
  }
</style>''',
"code_explanation": [
"`.produto { position: relative; }` — o cartão vira a moldura de referência; sem isso, o selo iria para o canto da página.",
"`position: absolute` — o selo sai do fluxo e flutua sobre a foto, sem empurrar título nem preço.",
"`top: 24px; right: 24px` — cola o selo a 24 pixels do topo e da direita do cartão, sobre o canto da imagem.",
"`border-radius: 999px` — formato de pílula, típico de etiquetas de desconto.",
"Se a foto mudar de altura, o selo continua no canto do cartão, porque está ancorado nele, não no conteúdo."
],
"example2_title": "Aplicando numa página de um cinema",
"example2_context": "O Cine Aurora quer um botão de play bem no centro do cartaz do filme e uma legenda com o horário colada na parte inferior da imagem, ocupando toda a largura.",
"code2": '''<figure class="cartaz">
  <img src="filme.jpg" alt="Cena do filme com a protagonista olhando o mar">
  <button class="play" aria-label="Assistir ao trailer">▶</button>
  <figcaption>Hoje às 19h30 · Sala 2</figcaption>
</figure>
<style>
  .cartaz { position: relative; width: 420px; margin: 0; font-family: Arial, sans-serif; }
  .cartaz img { width: 100%; display: block; border-radius: 12px; }
  .play {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    width: 64px; height: 64px;
    border: 0; border-radius: 50%;
    background: rgba(0, 0, 0, 0.6);
    color: #ffffff; font-size: 1.4rem; cursor: pointer;
  }
  .cartaz figcaption {
    position: absolute;
    left: 0; right: 0; bottom: 0;
    padding: 12px 16px;
    background: rgba(0, 0, 0, 0.65);
    color: #ffffff;
    border-radius: 0 0 12px 12px;
  }
</style>''',
"example2_explanation": "O botão de play usa o truque dos 50% com translate para ficar exatamente no centro do cartaz, qualquer que seja o tamanho da imagem. A legenda declara left e right zerados, esticando-se por toda a largura, e bottom zerado para colar na base. Visualmente, o cartaz ganha camadas: foto embaixo, faixa de horário embaixo e círculo de play flutuando no meio, sem que nenhum elemento empurre o outro.",
"hands_on": [
"Crie um cartão com foto e um selo absoluto, primeiro sem position: relative no cartão, e observe o selo fugir para o canto da página.",
"Adicione relative ao cartão e veja o selo voltar para dentro dele, ancorado nas coordenadas declaradas.",
"Mova o selo trocando top e right por bottom e left, conferindo cada canto do cartão.",
"Faça uma legenda esticar declarando left: 0 e right: 0 ao mesmo tempo, colada na base com bottom: 0.",
"Centralize um botão com top e left em 50% sem translate, veja o deslocamento, e depois corrija com translate(-50%, -50%).",
"Aumente o texto do cartão e confirme que o selo não acompanha o crescimento do conteúdo, pois está fora do fluxo."
],
"exercise": "Monte um campo de busca com um ícone de lupa posicionado dentro dele, à esquerda, e o texto digitado começando depois do ícone. Inclua também um contador de caracteres absoluto no canto inferior direito do contêiner.",
"solution_code": '''<div class="busca">
  <span class="icone" aria-hidden="true">🔍</span>
  <input type="search" placeholder="Buscar cursos">
  <span class="contador">0/40</span>
</div>
<style>
  .busca { position: relative; width: 340px; font-family: Arial, sans-serif; }
  .busca input {
    width: 100%;
    box-sizing: border-box;
    padding: 12px 52px 12px 42px;
    border: 1px solid #9ca3af;
    border-radius: 999px;
    font-size: 1rem;
  }
  .icone {
    position: absolute;
    left: 14px;
    top: 50%;
    transform: translateY(-50%);
    pointer-events: none;
  }
  .contador {
    position: absolute;
    right: 16px;
    bottom: -20px;
    font-size: 0.75rem;
    color: #6b7280;
  }
</style>''',
"solution_explanation": "O contêiner relative ancora o ícone e o contador; o padding esquerdo do campo reserva espaço para o texto não passar por baixo da lupa, e pointer-events: none faz o clique atravessar o ícone até o campo. O contador fica abaixo do campo com bottom negativo. Se o ícone desalinhar na vertical, confira o translateY de -50% combinado com top de 50%.",
"challenge": "Crie um menu suspenso puramente visual: um item de navegação relative com uma lista absoluta abaixo dele, alinhada à esquerda, com sombra e largura maior que o item pai.",
"common_error": "O erro número um é esquecer o relative no pai e ver o elemento absoluto parar no canto da página ou de um ancestral distante. O segundo é centralizar com 50% e esquecer o translate, deixando tudo torto para baixo e para a direita. Diagnostique inspecionando os ancestrais em busca de position diferente de static e conferindo se o transform de correção está presente.",
"quiz": [
{"question": "Em relação a quem o elemento absoluto se posiciona?", "answer": "Ao ancestral posicionado mais próximo.", "explanation": "Sem ancestral posicionado, a referência é a área inicial da página."},
{"question": "Como esticar uma legenda por toda a largura do pai?", "answer": "Declarando left: 0 e right: 0 ao mesmo tempo.", "explanation": "Com os dois lados presos, o elemento estica entre eles."},
{"question": "Para que serve translate(-50%, -50%) na centralização?", "answer": "Para puxar o elemento metade do próprio tamanho de volta ao centro.", "explanation": "Top e left em 50% posicionam o canto do elemento no centro; o translate corrige."}
],
"summary": "Você aprendeu que absolute sai do fluxo e se ancora no ancestral posicionado, que declarar lados opostos estica o elemento e que o truque dos 50% com translate centraliza sobreposições. Selo, legenda e ícone interno já fazem parte do seu repertório.",
"next_bridge": "Na próxima aula, dois posicionamentos que acompanham a rolagem: fixed, preso na tela, e sticky, que gruda ao chegar no topo."
},
{
"number": 34,
"title": "Fixo e pegajoso: fixed e sticky",
"objective": "Você saberá fixar barras e botões na tela com position: fixed, criar cabeçalhos que grudam com position: sticky e evitar que conteúdo fique escondido atrás de barras fixas.",
"explanation": [
"O position: fixed prende o elemento na janela do navegador, a viewport, e ele permanece no mesmo lugar enquanto a página rola por baixo. É o comportamento de barras superiores de aplicativos, botões de voltar ao topo e chats flutuantes no canto da tela. Como o absoluto, o fixo sai do fluxo e não reserva espaço, então o conteúdo pode passar por baixo dele. Visualmente, imagine um adesivo colado no vidro do monitor: a página desliza atrás, o adesivo nunca se move.",
"Essa permanência tem custo: um cabeçalho fixo cobre o topo do conteúdo, e ao pular para uma âncora interna, o título da seção pode ficar escondido atrás da barra. As soluções são reservar espaço com padding no topo do corpo da página e usar scroll-margin-top nas seções ancoradas, para o navegador parar a rolagem um pouco antes. Também é preciso dosar: em telas pequenas, barras fixas grandes roubam uma fatia enorme da área útil e cansam quem lê textos longos.",
"O position: sticky é o meio-termo inteligente: o elemento se comporta como relative até atingir um limite, geralmente top: 0, e então gruda e acompanha a rolagem, mas só dentro do contêiner pai. Quando o pai acaba, o elemento vai embora junto com ele. É perfeito para cabeçalhos de tabela que ficam visíveis durante a rolagem das linhas, títulos de seção que grudam enquanto o conteúdo passa e barras laterais que acompanham o artigo. Para funcionar, ele precisa do limite declarado, como top: 0, e de um pai mais alto que ele.",
"Um detalhe que quebra muito sticky: qualquer ancestral com overflow hidden, auto ou scroll vira a caixa de rolagem de referência e pode impedir a grudagem na janela. Se o seu cabeçalho pegajoso não gruda, investigue os ancestrais antes de mexer nos valores. Também lembre que sticky mantém o espaço original reservado, diferente de fixed, então o layout não pula quando ele gruda. Escolher entre os dois é decidir: o elemento deve estar sempre visível na tela inteira, fixed; ou só enquanto sua seção estiver em cena, sticky."
],
"code": '''<header class="topo">
  <strong>JL Code</strong>
  <nav><a href="#cursos">Cursos</a> <a href="#precos">Preços</a></nav>
</header>
<main>
  <section id="cursos"><h2>Cursos</h2><p>Conteúdo longo da página...</p></section>
  <section id="precos"><h2>Preços</h2><p>Mais conteúdo...</p></section>
</main>
<a class="voltar" href="#topo">↑ Topo</a>
<style>
  body { margin: 0; padding-top: 64px; font-family: Arial, sans-serif; }
  .topo {
    position: fixed;
    top: 0; left: 0; right: 0;
    height: 64px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0 20px;
    background: #111827;
    color: #ffffff;
  }
  .topo a { color: #ffffff; }
  section { scroll-margin-top: 80px; padding: 20px; min-height: 90vh; }
  .voltar {
    position: fixed;
    right: 20px;
    bottom: 20px;
    padding: 12px 16px;
    border-radius: 999px;
    background: #2563eb;
    color: #ffffff;
    text-decoration: none;
    font-weight: bold;
  }
</style>''',
"code_explanation": [
"`position: fixed; top: 0; left: 0; right: 0` — a barra fica colada no topo da janela, esticada por toda a largura, enquanto a página rola atrás.",
"`padding-top: 64px` no body — reserva o espaço da barra para o primeiro conteúdo não nascer escondido atrás dela.",
"`scroll-margin-top: 80px` nas seções — ao pular por âncora, a rolagem para 80 pixels antes, deixando o título visível abaixo da barra.",
"`.voltar` com right e bottom — botão flutuante preso no canto inferior direito da tela, sempre alcançável.",
"`min-height: 90vh` — seções altas o bastante para você testar a rolagem e ver a barra permanecer."
],
"example2_title": "Aplicando numa página de um jornal local",
"example2_context": "O Jornal do Bairro publica matérias longas com várias seções. O título de cada seção deve grudar no topo enquanto o texto daquela seção passa, e depois dar lugar ao título seguinte.",
"code2": '''<article class="materia">
  <section>
    <h2 class="titulo-secao">O bairro</h2>
    <p>Texto longo sobre a história do bairro...</p>
    <p>Mais parágrafos...</p>
  </section>
  <section>
    <h2 class="titulo-secao">O que muda</h2>
    <p>Texto longo sobre as obras...</p>
    <p>Mais parágrafos...</p>
  </section>
</article>
<style>
  .materia { font-family: Georgia, serif; max-width: 680px; margin: auto; }
  .titulo-secao {
    position: sticky;
    top: 0;
    background: #ffffff;
    padding: 12px 0;
    border-bottom: 2px solid #111827;
  }
  .materia p { line-height: 1.7; min-height: 60vh; }
</style>''',
"example2_explanation": "Cada título rola normalmente até encostar no topo da janela, então gruda e acompanha a leitura da sua seção; quando a seção termina, o título é empurrado para fora pelo próximo, como fichas de um fichário. O fundo branco é essencial para o texto que passa por baixo não aparecer através do título grudado. Se fosse fixed, todos os títulos disputariam o topo ao mesmo tempo, o que mostra por que sticky é a ferramenta certa aqui.",
"hands_on": [
"Crie uma página bem longa com um cabeçalho fixed no topo e role até o fim, confirmando que ele nunca sai da tela.",
"Remova o padding-top do body e recarregue para ver o primeiro conteúdo nascer escondido atrás da barra; depois restaure a reserva de espaço.",
"Adicione um botão voltar ao topo fixed no canto inferior e teste em janela estreita se ele cobre texto importante.",
"Monte duas seções longas com títulos sticky em top: 0 e role devagar, observando um título empurrar o outro para fora.",
"Coloque overflow: hidden num ancestral do título sticky e veja a grudagem parar de funcionar; remova e confirme a volta.",
"Teste âncoras internas com e sem scroll-margin-top para sentir a diferença ao pular para uma seção."
],
"exercise": "Construa uma página de documentação com barra superior fixa de 56px, botão flutuante de ajuda no canto inferior direito e títulos de seção sticky que grudam logo abaixo da barra fixa, sem ficar escondidos atrás dela.",
"solution_code": '''<header class="barra"><strong>Documentação</strong></header>
<main class="doc">
  <section><h2 class="secao">Instalação</h2><p>Texto longo...</p></section>
  <section><h2 class="secao">Configuração</h2><p>Texto longo...</p></section>
</main>
<a class="ajuda" href="#ajuda">Ajuda</a>
<style>
  body { margin: 0; padding-top: 56px; font-family: Arial, sans-serif; }
  .barra {
    position: fixed; top: 0; left: 0; right: 0; height: 56px;
    display: flex; align-items: center; padding: 0 20px;
    background: #0f172a; color: #ffffff; z-index: 10;
  }
  .doc { max-width: 720px; margin: auto; padding: 0 20px; }
  .doc p { min-height: 80vh; line-height: 1.7; }
  .secao {
    position: sticky;
    top: 56px;
    background: #ffffff;
    padding: 10px 0;
    border-bottom: 1px solid #d1d5db;
  }
  .ajuda {
    position: fixed; right: 20px; bottom: 20px;
    padding: 12px 20px; border-radius: 999px;
    background: #059669; color: #ffffff; text-decoration: none; font-weight: bold;
  }
</style>''',
"solution_explanation": "O truque está no top: 56px do título sticky, exatamente a altura da barra fixa, para ele grudar logo abaixo dela em vez de deslizar para trás. O padding-top do body reserva o espaço inicial, e o botão de ajuda flutua sempre visível. Se o título sumir atrás da barra, o top do sticky está menor que a altura da barra; se houver um vão, está maior.",
"challenge": "Faça uma tabela longa com o cabeçalho sticky grudando no topo durante a rolagem das linhas, e uma barra lateral sticky que acompanha um artigo apenas enquanto ele estiver na tela.",
"common_error": "Os erros clássicos são conteúdo escondido atrás do cabeçalho fixo, âncora que para com o título coberto e sticky que não gruda por causa de overflow num ancestral ou por falta do top declarado. Diagnostique conferindo a reserva de espaço no topo, o scroll-margin das seções e a cadeia de ancestrais do elemento pegajoso.",
"quiz": [
{"question": "Qual a diferença entre fixed e sticky?", "answer": "Fixed prende na janela para sempre; sticky gruda só dentro do pai e só após atingir o limite.", "explanation": "Sticky começa no fluxo e acompanha a rolagem até o pai acabar."},
{"question": "Por que o sticky precisa de top declarado?", "answer": "Para saber em que ponto da rolagem deve grudar.", "explanation": "Sem limite, ele nunca sabe quando parar de rolar junto."},
{"question": "Como evitar que uma âncora fique atrás da barra fixa?", "answer": "Com scroll-margin-top na seção de destino.", "explanation": "A rolagem para antes, deixando o título visível abaixo da barra."}
],
"summary": "Você aprendeu que fixed cola na janela e exige reserva de espaço, enquanto sticky gruda dentro do pai após atingir o limite, mantendo seu lugar no layout. Também conheceu scroll-margin-top e o vilão overflow que quebra a grudagem.",
"next_bridge": "Com tantos elementos flutuando, surge a pergunta: quem fica por cima de quem? A próxima aula responde com z-index e contexto de empilhamento."
},
{
"number": 35,
"title": "Camadas: z-index e contexto de empilhamento",
"objective": "Você saberá controlar quem fica por cima de quem com z-index, entenderá por que ele só funciona em elementos posicionados e como contextos de empilhamento limitam essa disputa.",
"explanation": [
"Quando elementos se sobrepõem, o navegador precisa decidir a ordem de pintura, como folhas de papel empilhadas sobre a mesa. Sem nenhuma instrução, vale a ordem natural: fundos primeiro, depois blocos, floats, elementos em linha e, por último, elementos posicionados, que ficam acima dos não posicionados. Dentro do mesmo grupo, quem aparece depois no HTML pinta por cima de quem veio antes. Muitos mistérios de sobreposição se resolvem só lembrando dessa ordem padrão, sem precisar de nenhum número mágico.",
"O z-index permite declarar explicitamente a camada de um elemento posicionado, isto é, com position relative, absolute, fixed ou sticky, além de itens de Flexbox e Grid. Valores maiores ficam por cima dos menores, e valores negativos podem jogar o elemento para trás do fundo do pai. O detalhe que mais confunde: z-index em elemento static comum é ignorado, assim como top e left. Se você colocou z-index: 999 e nada mudou, quase certamente falta o position, ou o problema está num contexto de empilhamento ancestral.",
"Contexto de empilhamento é o conceito que explica por que um z-index gigante às vezes perde para um z-index pequeno. Certas propriedades, como position com z-index, opacity menor que 1, transform e filter, criam um grupo fechado: os filhos disputam camadas apenas entre si, e o grupo inteiro é tratado como uma folha única na disputa com o restante da página. Assim, um filho com z-index 9999 dentro de um pai com z-index 1 continua abaixo de um tio com z-index 2. Visualize pastas sobre a mesa: não importa a ordem dos papéis dentro da pasta, a pasta inteira está embaixo da outra.",
"Na prática profissional, z-index vira uma escala planejada, não uma guerra de números. Sistemas de design definem faixas: conteúdo em 0, cabeçalho fixo em 100, menus suspensos em 200, janelas modais em 300 e avisos temporários em 400. Documentar essa escala evita o clássico z-index: 999999 desesperado. Ao depurar uma sobreposição errada, suba pela árvore de ancestrais procurando quem cria contexto e compare os grupos no nível certo, em vez de aumentar o número do elemento final infinitamente."
],
"code": '''<div class="palco">
  <div class="caixa azul">Azul</div>
  <div class="caixa rosa">Rosa</div>
  <div class="caixa verde">Verde</div>
</div>
<style>
  .palco { position: relative; height: 220px; font-family: Arial, sans-serif; }
  .caixa {
    position: absolute;
    width: 150px; height: 150px;
    display: grid; place-items: center;
    color: #ffffff; font-weight: bold; border-radius: 12px;
  }
  .azul  { background: #2563eb; top: 0;   left: 0;   z-index: 1; }
  .rosa  { background: #db2777; top: 40px; left: 90px; z-index: 3; }
  .verde { background: #059669; top: 80px; left: 180px; z-index: 2; }
</style>''',
"code_explanation": [
"`position: absolute` nas três caixas — só elementos posicionados aceitam z-index e disputam camadas.",
"`z-index: 3` na rosa — ela fica por cima das outras duas, mesmo estando no meio do HTML.",
"`z-index: 2` na verde — fica acima da azul e abaixo da rosa, formando uma escada visual da esquerda para a direita.",
"`z-index: 1` na azul — a camada mais baixa do trio, parcialmente coberta pelas vizinhas.",
"Sem os z-index, valeria a ordem do HTML e a verde, última, ficaria por cima de todas."
],
"example2_title": "Aplicando numa página de uma loja de eletrônicos",
"example2_context": "A loja Volt tem cabeçalho fixo, menu suspenso de categorias e um aviso de cookies. O menu estava abrindo atrás do banner promocional, e o aviso precisa ficar acima de tudo, menos de uma eventual janela modal.",
"code2": '''<header class="topo">
  <strong>Volt</strong>
  <nav class="categorias">
    <button>Categorias</button>
    <ul class="menu">
      <li>TVs</li><li>Celulares</li><li>Áudio</li>
    </ul>
  </nav>
</header>
<div class="cookies">Usamos cookies para melhorar sua visita. <button>Aceitar</button></div>
<style>
  body { margin: 0; padding-top: 60px; font-family: Arial, sans-serif; }
  .topo {
    position: fixed; top: 0; left: 0; right: 0; height: 60px;
    display: flex; align-items: center; gap: 24px; padding: 0 20px;
    background: #111827; color: #ffffff; z-index: 100;
  }
  .categorias { position: relative; }
  .menu {
    position: absolute; top: 100%; left: 0;
    margin: 8px 0 0; padding: 12px 20px; list-style: none;
    background: #ffffff; color: #111827; border-radius: 12px;
    box-shadow: 0 16px 32px rgba(0,0,0,0.18); z-index: 200;
  }
  .cookies {
    position: fixed; left: 20px; right: 20px; bottom: 20px;
    padding: 16px 20px; border-radius: 12px;
    background: #1f2937; color: #ffffff; z-index: 300;
  }
</style>''',
"example2_explanation": "A escala planejada resolve a disputa: cabeçalho em 100, menu em 200 dentro dele e aviso de cookies em 300 sobre a página. Repare que o menu vive dentro do cabeçalho, então o z-index dele disputa primeiro dentro desse contexto; como o cabeçalho já está acima do conteúdo, o menu abre sobre o banner. Se amanhã surgir uma janela modal, ela entra em 400, sem precisar caçar números espalhados pelo código.",
"hands_on": [
"Crie três caixas absolutas sobrepostas sem z-index e observe a última do HTML ficar por cima das anteriores.",
"Atribua z-index diferentes e inverta a ordem visual sem tocar no HTML, confirmando que número maior fica por cima.",
"Remova o position de uma caixa mantendo o z-index e veja o valor ser ignorado.",
"Crie dois grupos: um pai com z-index 1 contendo um filho com z-index 999, e um tio com z-index 2 sobrepondo o filho, e observe o tio vencer.",
"Adicione opacity: 0.99 a um pai sem z-index e perceba que ele também cria contexto e muda a disputa dos filhos.",
"Monte uma escala simples para cabeçalho, menu e modal numa página de teste e documente os valores em comentário no CSS."
],
"exercise": "Construa uma foto com três camadas: imagem de fundo, faixa de legenda sobre ela e selo de novo por cima de tudo. Depois adicione um cabeçalho fixo que deve ficar acima da foto ao rolar, usando uma escala de z-index comentada no código.",
"solution_code": '''<!-- Escala: foto 0, legenda 10, selo 20, cabeçalho 100 -->
<header class="topo">Galeria</header>
<figure class="foto">
  <img src="montanha.jpg" alt="Montanha nevada ao amanhecer">
  <figcaption>Serra ao amanhecer</figcaption>
  <span class="novo">Novo</span>
</figure>
<style>
  body { margin: 0; padding-top: 56px; font-family: Arial, sans-serif; }
  .topo {
    position: fixed; top: 0; left: 0; right: 0; height: 56px;
    display: flex; align-items: center; padding: 0 20px;
    background: #111827; color: #ffffff; z-index: 100;
  }
  .foto { position: relative; width: 420px; margin: 20px; }
  .foto img { width: 100%; display: block; border-radius: 12px; }
  .foto figcaption {
    position: absolute; left: 0; right: 0; bottom: 0; z-index: 10;
    padding: 12px 16px; background: rgba(0,0,0,0.6); color: #ffffff;
    border-radius: 0 0 12px 12px;
  }
  .novo {
    position: absolute; top: 14px; right: 14px; z-index: 20;
    background: #f59e0b; color: #111827; font-weight: bold;
    padding: 4px 12px; border-radius: 999px;
  }
</style>''',
"solution_explanation": "Cada camada tem seu número na escala comentada, então qualquer pessoa entende a intenção sem adivinhar. O selo vence a legenda, e o cabeçalho vence a foto inteira ao rolar. Se algo ficar atrás do esperado, confira primeiro se o elemento é posicionado e depois se algum pai criou um contexto que limita a disputa.",
"challenge": "Reproduza o paradoxo do contexto: um filho com z-index 9999 perdendo para um elemento com z-index 2, e depois corrija elevando o pai, explicando a mudança em comentário.",
"common_error": "O erro clássico é travar uma guerra de z-index cada vez maiores sem perceber que o elemento é static ou está preso num contexto de empilhamento ancestral. Outro é criar contextos sem querer com opacity ou transform e estranhar a nova ordem. Diagnostique subindo a árvore de ancestrais e comparando os contextos no nível em que a disputa realmente acontece.",
"quiz": [
{"question": "Por que z-index: 999 às vezes não faz efeito?", "answer": "Porque o elemento é static ou está preso num contexto ancestral.", "explanation": "Z-index exige elemento posicionado e disputa dentro do seu contexto."},
{"question": "O que é um contexto de empilhamento?", "answer": "Um grupo fechado cujos filhos disputam camadas só entre si.", "explanation": "O grupo inteiro é tratado como uma folha única diante do resto da página."},
{"question": "Quais propriedades criam contexto além de position com z-index?", "answer": "Opacity menor que 1, transform e filter, entre outras.", "explanation": "Por isso animações e transparências podem mudar sobreposições de surpresa."}
],
"summary": "Você aprendeu a ordem natural de pintura, o papel do z-index em elementos posicionados e o conceito de contexto de empilhamento, que explica números gigantes perdendo disputas. Escalas planejadas substituem a guerra de noves.",
"next_bridge": "Na próxima aula, um veterano do CSS que ainda tem seu lugar: float e clear, hoje usados principalmente para texto contornando imagens."
},
{
"number": 36,
"title": "Float e clear: uso atual",
"objective": "Você saberá usar float para texto contornar imagens, limpar a flutuação com clear e reconhecer por que float não deve mais montar o layout principal da página.",
"explanation": [
"O float nasceu para imitar revistas impressas: uma foto flutua à esquerda ou à direita e o texto do artigo contorna a imagem, preenchendo o espaço ao lado dela. Com float: left, o elemento sai parcialmente do fluxo, encosta na borda indicada e as linhas de texto seguintes se ajustam ao redor. Visualmente, é exatamente o que acontece numa matéria de jornal, com a foto encaixada no meio das colunas de texto. Esse continua sendo o uso legítimo e insubstituível do float hoje.",
"Durante anos, na falta de ferramentas melhores, float foi usado para montar colunas inteiras de sites, com truques de porcentagem e limpezas constantes. Isso gerava layouts frágeis: alturas diferentes desalinhavam tudo e contêineres colapsavam. Hoje Flexbox e Grid fazem esse trabalho com muito mais controle, então usar float para layout principal é sinal de código antigo. Saber reconhecer float em sites legados, porém, continua valioso, porque muito código em produção ainda depende dele e você pode precisar mantê-lo.",
"O parceiro do float é o clear, que proíbe um elemento de ficar ao lado de flutuantes anteriores. Com clear: both, um título ou rodapé desce para baixo de todas as imagens flutuantes, começando limpo em largura total. Sem clear, um elemento seguinte pode subir e grudar ao lado da foto, bagunçando a leitura. A regra prática: depois de um trecho com imagem flutuante, o próximo bloco importante geralmente pede clear para retomar o fluxo normal da página.",
"Outro efeito famoso é o colapso do contêiner: se todos os filhos flutuam, o pai encolhe até altura zero, porque flutuantes não contam para a altura dele, e fundos e bordas somem. As soluções clássicas são aplicar overflow: hidden ou auto no pai, que o obriga a envolver os flutuantes, ou a técnica clearfix com pseudo-elemento. Hoje, display: flow-root no pai resolve de forma limpa e foi criado exatamente para isso. Conhecer o colapso evita horas de depuração ao mexer em código antigo."
],
"code": '''<article class="materia">
  <img src="rio.jpg" alt="Rio cercado de mata ao entardecer">
  <h2>Parque das Águas reabre no sábado</h2>
  <p>Depois de três meses de reforma, o parque volta a receber visitantes com trilhas recuperadas, mirante novo e área de piquenique ampliada para as famílias do bairro.</p>
  <p>A prefeitura promete programação gratuita durante todo o fim de semana, com oficinas de plantio e passeios guiados pela mata ciliar do rio.</p>
  <p class="assinatura">Por Equipe do Jornal do Bairro</p>
</article>
<style>
  .materia { max-width: 720px; margin: auto; font-family: Georgia, serif; line-height: 1.7; }
  .materia img {
    float: left;
    width: 280px;
    margin: 6px 20px 12px 0;
    border-radius: 12px;
  }
  .assinatura { clear: both; border-top: 1px solid #d1d5db; padding-top: 12px; font-style: italic; }
</style>''',
"code_explanation": [
"`float: left` — a foto encosta na esquerda e os parágrafos contornam a imagem, como numa revista.",
"`margin: 6px 20px 12px 0` — respiro entre a foto e o texto que a contorna, para as palavras não colarem na imagem.",
"`width: 280px` — tamanho controlado para sobrar coluna de texto confortável ao lado da foto.",
"`clear: both` na assinatura — ela desce para baixo da foto e ocupa a largura total, fechando a matéria com linha separadora.",
"Sem o clear, a assinatura subiria para o espaço livre ao lado da imagem, quebrando o fechamento visual."
],
"example2_title": "Aplicando numa página de uma ONG",
"example2_context": "A ONG Mãos à Obra publica histórias de voluntários com retrato ao lado do depoimento. Em telas estreitas, porém, o retrato flutuante espreme o texto numa coluna fina e ilegível.",
"code2": '''<section class="historia">
  <img src="voluntaria.jpg" alt="Retrato de Dona Cida sorrindo">
  <h3>Dona Cida, voluntária há 10 anos</h3>
  <p>Comecei ajudando na cozinha comunitária aos sábados e nunca mais parei. Hoje coordeno a equipe que prepara duzentas refeições por semana para famílias do bairro.</p>
  <p>Quem quiser participar pode aparecer no sábado de manhã: sempre há uma tarefa esperando por mãos novas.</p>
</section>
<style>
  .historia { font-family: Arial, sans-serif; line-height: 1.65; display: flow-root; }
  .historia img {
    float: right;
    width: 200px;
    margin: 4px 0 12px 20px;
    border-radius: 50%;
  }
  @media (max-width: 560px) {
    .historia img { float: none; display: block; margin: 0 auto 16px; }
  }
</style>''',
"example2_explanation": "No computador, o retrato circular flutua à direita e o depoimento o contorna; no celular, a media query desliga o float e centraliza a foto acima do texto, preservando a leitura. O display: flow-root no contêiner impede o colapso de altura caso o texto seja curto. É o uso moderno do float: efeito editorial pontual, com plano de fuga para telas pequenas.",
"hands_on": [
"Crie um artigo com foto e três parágrafos longos, aplique float: left na imagem e observe o texto contornar a foto.",
"Troque para float: right e veja o texto se reorganizar do outro lado automaticamente.",
"Remova as margens da imagem e note o texto colando nela; restaure margens generosas do lado do contorno.",
"Adicione um rodapé sem clear e veja ele subir ao lado da foto; depois aplique clear: both e compare.",
"Coloque só a imagem flutuante dentro de uma caixa com fundo colorido e observe o colapso da altura do pai.",
"Corrija o colapso com display: flow-root no pai e confirme que o fundo volta a envolver a imagem."
],
"exercise": "Monte uma matéria curta com imagem flutuante à direita, pelo menos três parágrafos contornando e um bloco de créditos com clear abaixo de tudo. Em telas de até 560px, a imagem deve deixar de flutuar e ficar centralizada acima do texto.",
"solution_code": '''<article class="materia">
  <img src="feira.jpg" alt="Barracas coloridas da feira livre">
  <h2>Feira livre completa 40 anos</h2>
  <p>A feira do bairro nasceu com doze barracas e hoje reúne mais de cem feirantes todos os sábados, atraindo moradores de toda a região em busca de produtos frescos.</p>
  <p>Para comemorar, a associação de feirantes preparou degustações, música ao vivo e uma exposição de fotos antigas da praça.</p>
  <p>Moradores mais antigos lembram que, no início, as barracas eram de madeira e o movimento começava ainda de madrugada.</p>
  <footer class="creditos">Foto: arquivo da associação · Texto: redação local</footer>
</article>
<style>
  .materia { max-width: 700px; margin: auto; font-family: Georgia, serif; line-height: 1.7; display: flow-root; }
  .materia img { float: right; width: 260px; margin: 6px 0 14px 22px; border-radius: 12px; }
  .creditos { clear: both; border-top: 1px solid #d1d5db; padding-top: 10px; font-size: 0.9rem; color: #4b5563; }
  @media (max-width: 560px) {
    .materia img { float: none; display: block; width: 100%; margin: 0 0 16px; }
  }
</style>''',
"solution_explanation": "A imagem flutua à direita com margem só do lado do texto, os créditos limpam a flutuação e o flow-root evita colapso do artigo. Na tela estreita, o float é desligado e a foto vira bloco de largura total. Se o texto ficar espremido no celular, a media query não foi aplicada ou o float continua ativo nela.",
"challenge": "Recrie uma página de revista com duas imagens flutuantes, uma de cada lado em trechos diferentes do texto, e um título intermediário com clear para separar as seções.",
"common_error": "Os erros clássicos são o contêiner colapsar porque todos os filhos flutuam, o bloco seguinte subir ao lado da imagem por falta de clear e usar float para montar colunas de layout que Flexbox ou Grid fariam melhor. Diagnostique inspecionando a altura do pai e procurando flutuantes sem limpeza no trecho problemático.",
"quiz": [
{"question": "Qual o uso atual recomendado do float?", "answer": "Fazer texto contornar imagens, como em revistas.", "explanation": "Layout principal hoje é trabalho de Flexbox e Grid."},
{"question": "O que clear: both faz?", "answer": "Impede o elemento de ficar ao lado de flutuantes anteriores.", "explanation": "Ele desce para baixo de todos os floats e retoma a largura total."},
{"question": "Como resolver o colapso do pai com filhos flutuantes?", "answer": "Com display: flow-root no pai.", "explanation": "Ele obriga o contêiner a envolver os flutuantes; overflow também funciona."}
],
"summary": "Você aprendeu que float serve para contorno editorial de imagens, que clear retoma o fluxo abaixo dos flutuantes e que flow-root resolve o colapso do contêiner. Layout principal, daqui em diante, é com ferramentas modernas.",
"next_bridge": "A próxima aula abre o módulo mais esperado: Flexbox, o contêiner flexível que alinha itens em linha ou coluna com facilidade."
},
{
"number": 37,
"title": "Flexbox: o contêiner flexível",
"objective": "Você saberá transformar um elemento em contêiner flexível com display: flex, entenderá eixos principal e cruzado e preverá como os itens se organizam visualmente.",
"explanation": [
"Flexbox é um modelo de layout unidimensional: ele organiza itens ao longo de uma linha ou de uma coluna, distribuindo espaço e alinhando com precisão. Tudo começa no pai, o contêiner flexível, com display: flex; os filhos diretos viram itens flexíveis automaticamente, sem precisar de classes neles. Ao ativar o flex, os itens que antes empilhavam como blocos passam a ficar lado a lado numa fileira, todos com a mesma altura da linha, como livros alinhados numa prateleira. Só essa mudança já resolve menus, barras de ferramentas e fileiras de cartões.",
"Para raciocinar em Flexbox, imagine dois eixos. O eixo principal é a direção em que os itens se enfileiram, horizontal por padrão; o eixo cruzado é o perpendicular, vertical no padrão. Quase todas as propriedades de alinhamento se referem a esses eixos, e não a horizontal e vertical fixos, porque ao mudar a direção os eixos trocam de lugar. Quem decora esquerda e topo sem entender os eixos se perde na primeira coluna flexível; quem entende os eixos prevê qualquer combinação.",
"Os itens flexíveis têm comportamentos próprios: por padrão, eles não quebram para a próxima linha, podendo encolher para caber, e esticam na altura para igualar o item mais alto. Margens entre itens podem ser substituídas por gap, propriedade que cria espaçamento uniforme entre eles sem sobrar nas bordas, muito mais limpa que margens individuais. O contêiner também pode ser inline-flex, fluindo como palavra na linha, mas com itens flexíveis dentro, útil para grupos de botões no meio de um texto.",
"Flexbox brilha em componentes: barra de navegação com logo de um lado e menu do outro, cartão com foto e texto lado a lado, fileira de botões, centralização perfeita de um elemento no meio da tela. Para grades bidimensionais, com linhas e colunas ao mesmo tempo, o Grid das próximas aulas é a ferramenta certa. A pergunta que decide é: estou organizando uma fileira ou uma coluna de cada vez? Se sim, Flexbox; se preciso controlar linhas e colunas juntas, Grid."
],
"code": '''<nav class="barra">
  <strong class="logo">Trama</strong>
  <a href="#novidades">Novidades</a>
  <a href="#masculino">Masculino</a>
  <a href="#feminino">Feminino</a>
  <a href="#sale">Sale</a>
</nav>
<style>
  .barra {
    display: flex;
    gap: 24px;
    align-items: center;
    padding: 16px 24px;
    background: #111827;
    font-family: Arial, sans-serif;
  }
  .barra a { color: #ffffff; text-decoration: none; }
  .logo { color: #fbbf24; font-size: 1.3rem; margin-right: auto; }
</style>''',
"code_explanation": [
"`display: flex` — a navegação vira contêiner flexível e logo e links, que empilhariam, formam uma fileira horizontal.",
"`gap: 24px` — espaçamento uniforme entre os itens, sem margem sobrando nas pontas da barra.",
"`align-items: center` — centraliza os itens no eixo cruzado, alinhando logo e links pela altura.",
"`margin-right: auto` na logo — a margem automática devora todo o espaço livre e empurra os links para a direita, truque clássico de barra de navegação.",
"Visualmente, você vê logo dourada à esquerda, links brancos agrupados à direita, todos na mesma linha e centralizados na altura."
],
"example2_title": "Aplicando numa página de uma cafeteria",
"example2_context": "O Café Aroma quer um cartão de item do cardápio com foto à esquerda, nome e descrição no meio e preço à direita, tudo alinhado sem tabelas nem floats.",
"code2": '''<article class="item">
  <img src="capuccino.jpg" alt="Xícara de capuccino com desenho na espuma">
  <div class="detalhes">
    <h3>Capuccino clássico</h3>
    <p>Espresso, leite vaporizado e canela.</p>
  </div>
  <strong class="preco">R$ 14</strong>
</article>
<style>
  .item {
    display: flex;
    gap: 16px;
    align-items: center;
    padding: 16px;
    border: 1px solid #e7d8c9;
    border-radius: 16px;
    font-family: Arial, sans-serif;
    max-width: 520px;
  }
  .item img { width: 72px; height: 72px; object-fit: cover; border-radius: 12px; }
  .preco { margin-left: auto; color: #92400e; font-size: 1.2rem; }
</style>''',
"example2_explanation": "Foto, textos e preço viram três itens numa fileira, centralizados na altura, com respiro uniforme do gap. A margem automática à esquerda do preço empurra o valor para a borda direita, mesmo que a descrição mude de tamanho. O resultado visual é um item de cardápio limpo e alinhado, que se adapta se o nome do café for mais longo, sem quebrar a estrutura.",
"hands_on": [
"Crie uma barra com logo e três links sem flex e observe o empilhamento; depois aplique display: flex e veja a fileira se formar.",
"Adicione gap de 24px e compare com margens individuais, notando que o gap não sobra nas bordas.",
"Coloque itens de alturas diferentes e observe todos esticarem para a altura do maior; depois centralize com align-items: center.",
"Use margin-left: auto num item para empurrá-lo para a direita, explorando o espaço livre do contêiner.",
"Reduza a janela e veja os itens encolherem em vez de quebrar de linha, comportamento padrão que a próxima aula vai controlar.",
"Troque para inline-flex e perceba o contêiner encolher até o tamanho do conteúdo, fluindo na linha do texto."
],
"exercise": "Monte uma barra de ferramentas com três botões à esquerda e um botão de perfil à direita, usando display: flex, gap e margem automática. Os botões devem ficar centralizados na altura da barra, que terá fundo colorido e padding confortável.",
"solution_code": '''<div class="ferramentas">
  <button>Novo</button>
  <button>Abrir</button>
  <button>Salvar</button>
  <button class="perfil">Meu perfil</button>
</div>
<style>
  .ferramentas {
    display: flex;
    gap: 12px;
    align-items: center;
    padding: 14px 20px;
    background: #e0e7ff;
    border-radius: 12px;
    font-family: Arial, sans-serif;
  }
  .ferramentas button {
    padding: 10px 18px;
    border: 0;
    border-radius: 8px;
    background: #ffffff;
    font-weight: bold;
    cursor: pointer;
  }
  .perfil { margin-left: auto; background: #3730a3; color: #ffffff; }
</style>''',
"solution_explanation": "Os três primeiros botões agrupam à esquerda com gap uniforme, e a margem automática do perfil consome o espaço livre, colando-o à direita. Se todos ficarem juntos à esquerda, a margem automática foi esquecida ou aplicada no item errado. O align-items garante que botões de alturas diferentes fiquem centrados na barra.",
"challenge": "Centralize um cartão exatamente no meio da tela usando um contêiner flexível de altura total da janela, sem margens nem posicionamento absoluto.",
"common_error": "O erro mais comum é aplicar propriedades de alinhamento nos itens em vez de no contêiner, ou esperar que netos virem itens flexíveis, quando só filhos diretos participam. Outro é confundir os eixos ao mudar a direção. Diagnostique inspecionando quem tem display: flex e desenhando mentalmente o eixo principal antes de ajustar qualquer alinhamento.",
"quiz": [
{"question": "Quem vira item flexível ao aplicar display: flex?", "answer": "Apenas os filhos diretos do contêiner.", "explanation": "Netos seguem o fluxo normal dentro de cada item."},
{"question": "Qual a vantagem do gap sobre margens entre itens?", "answer": "Espaçamento uniforme sem sobra nas bordas.", "explanation": "O gap só aparece entre itens, nunca nas extremidades."},
{"question": "O que margin-left: auto faz num item flexível?", "answer": "Consome o espaço livre e empurra o item para a direita.", "explanation": "Margens automáticas absorvem todo o espaço disponível daquele lado."}
],
"summary": "Você aprendeu que display: flex transforma filhos diretos em itens de uma fileira, que os eixos principal e cruzado comandam o alinhamento e que gap e margens automáticas distribuem o espaço com elegância.",
"next_bridge": "Na próxima aula, direção e quebra: como empilhar em coluna, inverter a ordem e permitir que itens pulem para a próxima linha."
},
{
"number": 38,
"title": "Direção e quebra no Flexbox",
"objective": "Você saberá mudar a direção do Flexbox com flex-direction, permitir quebra de linha com flex-wrap e combinar os dois com flex-flow para galerias e pilhas responsivas.",
"explanation": [
"A propriedade flex-direction decide para onde aponta o eixo principal. O padrão, row, enfileira os itens da esquerda para a direita; row-reverse inverte, começando da direita. Com column, os itens empilham de cima para baixo, como blocos, mas com todos os poderes de alinhamento e espaçamento do Flexbox; column-reverse empilha de baixo para cima. Ao trocar para coluna, os eixos trocam de papel: o principal vira vertical e o cruzado, horizontal, o que muda o significado prático de justify-content e align-items, como você verá na próxima aula.",
"Coluna flexível é perfeita para cartões verticais com foto, título, texto e botão, porque o gap espaça tudo uniformemente e uma margem automática pode empurrar o botão para o rodapé, igualando cartões de textos diferentes. Também é a base de formulários empilhados, menus laterais e layouts mobile que viram fileira em telas maiores. Visualmente, uma coluna flexível se parece com o fluxo normal de blocos, mas com controle fino de espaçamento e alinhamento que margens sozinhas não entregam com a mesma limpeza.",
"Por padrão, flex-wrap vale nowrap: todos os itens ficam numa linha só, encolhendo ou até transbordando se não couberem. Com flex-wrap: wrap, os itens que não cabem pulam para a linha seguinte, formando várias fileiras como palavras num parágrafo. Isso transforma o Flexbox numa galeria simples: cartões de largura fixa se acomodam em quantas colunas couberem, e ao estreitar a janela as fileiras se reorganizam sozinhas. Existe ainda wrap-reverse, que empilha as linhas de baixo para cima, raramente necessário.",
"Direção e quebra se combinam na forma abreviada flex-flow, como flex-flow: row wrap. Ao usar wrap, lembre que cada linha é alinhada de forma independente e que o gap vale tanto entre itens quanto entre linhas. Também vale cuidar da largura dos itens: com base fixa ou porcentagem, você controla quantos cabem por linha; sem largura definida, o conteúdo manda e as fileiras ficam irregulares. Para grades com colunas rigorosamente alinhadas entre linhas, o Grid continua superior; para fileiras fluidas de etiquetas e cartões, wrap resolve com pouquíssimo código."
],
"code": '''<div class="etiquetas">
  <span>HTML</span><span>CSS</span><span>JavaScript</span>
  <span>Flexbox</span><span>Grid</span><span>Responsivo</span>
  <span>Acessibilidade</span><span>Tipografia</span>
</div>
<style>
  .etiquetas {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    max-width: 420px;
    font-family: Arial, sans-serif;
  }
  .etiquetas span {
    background: #e0e7ff;
    color: #3730a3;
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 0.9rem;
    font-weight: bold;
  }
</style>''',
"code_explanation": [
"`flex-wrap: wrap` — as etiquetas que não cabem na largura de 420 pixels pulam para a linha seguinte, em vez de encolher ou transbordar.",
"`gap: 10px` — respiro uniforme entre etiquetas e também entre as linhas formadas pela quebra.",
"`max-width: 420px` — limita o contêiner para a quebra acontecer de forma visível e previsível.",
"Cada etiqueta mantém o tamanho do seu texto, então as linhas ficam com quantidades diferentes de itens, como palavras num parágrafo.",
"Visualmente, você vê duas ou três fileiras de pílulas azuis claras, alinhadas à esquerda, com espaçamento regular."
],
"example2_title": "Aplicando numa página de uma livraria",
"example2_context": "A Livraria Capítulo quer cartões de livros em fileiras que se reorganizem conforme a largura da tela, e dentro de cada cartão o botão Comprar sempre colado no rodapé, mesmo com títulos de tamanhos diferentes.",
"code2": '''<section class="prateleira">
  <article class="livro">
    <h3>Dom Casmurro</h3>
    <p>Machado de Assis</p>
    <button>Comprar</button>
  </article>
  <article class="livro">
    <h3>Grande Sertão: Veredas</h3>
    <p>João Guimarães Rosa</p>
    <button>Comprar</button>
  </article>
  <article class="livro">
    <h3>Vidas Secas</h3>
    <p>Graciliano Ramos</p>
    <button>Comprar</button>
  </article>
</section>
<style>
  .prateleira { display: flex; flex-wrap: wrap; gap: 16px; font-family: Georgia, serif; }
  .livro {
    display: flex;
    flex-direction: column;
    gap: 8px;
    width: 200px;
    padding: 18px;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
  }
  .livro h3, .livro p { margin: 0; }
  .livro button {
    margin-top: auto;
    padding: 10px;
    border: 0;
    border-radius: 8px;
    background: #7c2d12;
    color: #ffffff;
    font-weight: bold;
    cursor: pointer;
  }
</style>''',
"example2_explanation": "Dois Flexbox trabalham juntos: a prateleira em linha com quebra acomoda os cartões em fileiras fluidas, e cada cartão em coluna empilha título, autor e botão. A margem automática no topo do botão consome o espaço livre vertical e cola o botão no rodapé, então todos os botões alinham mesmo com títulos de alturas diferentes. Ao estreitar a janela, os cartões pulam de linha sem media query nenhuma.",
"hands_on": [
"Crie uma fileira de seis caixas numeradas e troque flex-direction entre row, row-reverse, column e column-reverse, observando a ordem visual mudar sem tocar no HTML.",
"Numa coluna flexível, use gap para espaçar os itens e perceba que não precisa mais de margens verticais em cada um.",
"Coloque oito cartões de 160px num contêiner estreito sem wrap e veja o encolhimento ou transbordamento; depois ative wrap e observe as fileiras se formarem.",
"Redimensione a janela devagar com wrap ativo e note quantos cartões cabem por linha em cada largura.",
"Combine direção e quebra com flex-flow: row wrap e confirme o mesmo resultado das propriedades separadas.",
"Monte um cartão em coluna com botão empurrado ao rodapé por margin-top: auto e compare com um cartão de texto mais longo ao lado."
],
"exercise": "Construa uma galeria de etiquetas de categorias com quebra de linha e, abaixo, um cartão vertical de curso com título, descrição e botão sempre no rodapé. A galeria deve se reorganizar ao estreitar a janela sem rolagem horizontal.",
"solution_code": '''<div class="categorias">
  <span>Programação</span><span>Design</span><span>Dados</span>
  <span>Marketing</span><span>Idiomas</span><span>Negócios</span>
</div>
<article class="curso">
  <h3>CSS do zero ao layout</h3>
  <p>Flexbox, Grid e responsividade com projetos práticos e exercícios comentados.</p>
  <button>Ver curso</button>
</article>
<style>
  .categorias { display: flex; flex-wrap: wrap; gap: 10px; font-family: Arial, sans-serif; margin-bottom: 20px; }
  .categorias span { background: #dcfce7; color: #166534; padding: 6px 14px; border-radius: 999px; font-weight: bold; font-size: 0.9rem; }
  .curso {
    display: flex; flex-direction: column; gap: 10px;
    width: 280px; min-height: 220px; padding: 20px;
    border: 1px solid #d1d5db; border-radius: 14px; font-family: Arial, sans-serif;
  }
  .curso h3, .curso p { margin: 0; }
  .curso button {
    margin-top: auto; padding: 12px; border: 0; border-radius: 8px;
    background: #065f46; color: #ffffff; font-weight: bold; cursor: pointer;
  }
</style>''',
"solution_explanation": "As etiquetas quebram de linha conforme a largura, e o cartão em coluna mantém o botão no rodapé graças à margem automática, mesmo com altura mínima maior que o conteúdo. Se as etiquetas encolherem em vez de quebrar, faltou o flex-wrap: wrap; se o botão subir junto do texto, a margem automática não foi aplicada.",
"challenge": "Faça um menu que é coluna no celular e vira fileira em telas largas usando media query apenas para trocar o flex-direction, mantendo o mesmo HTML.",
"common_error": "Os erros frequentes são esquecer o wrap e ver itens espremidos ou transbordando, e confundir os eixos depois de mudar para coluna, ajustando a propriedade errada. Outro é esperar colunas perfeitamente alinhadas entre linhas quebradas, tarefa do Grid. Diagnostique desenhando o eixo principal da direção atual e conferindo se wrap está ativo quando há quebra esperada.",
"quiz": [
{"question": "O que flex-direction: column muda nos eixos?", "answer": "O eixo principal vira vertical e o cruzado, horizontal.", "explanation": "Por isso justify e align trocam de significado prático na coluna."},
{"question": "Qual a diferença entre nowrap e wrap?", "answer": "Nowrap força uma linha só; wrap permite pular para linhas seguintes.", "explanation": "Com wrap, itens que não cabem formam novas fileiras."},
{"question": "Como colar o botão no rodapé de um cartão em coluna?", "answer": "Com margin-top: auto no botão.", "explanation": "A margem automática consome o espaço livre vertical acima dele."}
],
"summary": "Você aprendeu as quatro direções do Flexbox, a quebra de linha com wrap e a combinação flex-flow. Galerias fluidas e cartões com botão no rodapé já estão ao seu alcance.",
"next_bridge": "Na próxima aula, o alinhamento fino: justify-content e align-items para distribuir e centrar itens com precisão."
},
{
"number": 39,
"title": "Alinhamento no Flexbox: justify e align",
"objective": "Você dominará justify-content no eixo principal, align-items e align-self no eixo cruzado, e align-content entre linhas, prevendo o resultado visual de cada valor.",
"explanation": [
"O justify-content distribui os itens ao longo do eixo principal, usando o espaço livre do contêiner. Com flex-start, os itens agrupam no início; flex-end, no fim; center, no meio. Os valores com space distribuem o respiro: space-between cola o primeiro e o último nas bordas e reparte o restante entre os itens, clássico em barras com logo e menu; space-around dá respiro igual ao redor de cada item, com metades nas bordas; space-evenly iguala todos os espaços, inclusive as bordas. Visualizar onde o espaço livre vai é a chave: justify não muda o tamanho dos itens, só a posição do grupo e dos vãos.",
"O align-items cuida do eixo cruzado, decidindo como cada item se posiciona na altura da linha quando a direção é row. O padrão stretch estica os itens para a altura do maior, ótimo para cartões iguais; center centraliza na altura; flex-start e flex-end encostam no topo ou na base; baseline alinha pela linha de base do texto, ideal quando fontes de tamanhos diferentes dividem a fileira. Se um item específico precisa fugir da regra, align-self sobrescreve o alinhamento só para ele, como um selo que fica no topo enquanto o resto centraliza.",
"Quando há quebra de linha com wrap, surge uma terceira pergunta: como as linhas se distribuem no eixo cruzado? Quem responde é align-content, com valores parecidos aos do justify: center agrupa as linhas no meio, space-between espalha as linhas pelas bordas, stretch estica as linhas para preencher. Sem quebra ou sem altura sobrando no contêiner, align-content não tem efeito visível, o que confunde quem o aplica esperando alinhar itens de uma linha só. Para uma linha, o comando é align-items; para várias linhas, align-content entra em cena.",
"Combinando justify e align em center num contêiner com altura definida, você centraliza qualquer elemento perfeitamente nos dois eixos, o famoso santo graal do CSS que antigamente exigia truques. Lembre apenas que, em flex-direction: column, os papéis visuais trocam: justify passa a distribuir na vertical e align, na horizontal. Antes de ajustar, desenhe mentalmente o eixo principal; metade dos erros de alinhamento nasce de girar a direção e continuar pensando como se fosse linha."
],
"code": '''<div class="palco">
  <div class="caixa">A</div>
  <div class="caixa">B</div>
  <div class="caixa">C</div>
</div>
<style>
  .palco {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 180px;
    padding: 0 20px;
    background: #f3f4f6;
    border-radius: 12px;
    font-family: Arial, sans-serif;
  }
  .caixa {
    width: 70px; height: 70px;
    display: grid; place-items: center;
    background: #2563eb; color: #ffffff;
    font-weight: bold; border-radius: 12px;
  }
</style>''',
"code_explanation": [
"`justify-content: space-between` — a primeira caixa cola na esquerda, a última na direita e a do meio fica com vãos iguais dos dois lados.",
"`align-items: center` — as caixas centralizam na altura dos 180 pixels do palco, em vez de esticarem ou colarem no topo.",
"`height: 180px` — sem altura sobrando no contêiner, não haveria espaço livre vertical para o align distribuir.",
"Visualmente, três quadrados azuis flutuam na mesma linha imaginária central, espalhados pela largura com respiro generoso entre eles.",
"Trocando para space-evenly, surgiriam vãos também nas bordas, todos do mesmo tamanho."
],
"example2_title": "Aplicando numa página de uma imobiliária",
"example2_context": "A imobiliária Lar Certo mostra cartões de imóveis com foto, preço e um selo de exclusivo que precisa ficar no topo do cartão, enquanto o restante do conteúdo se alinha pela base do texto.",
"code2": '''<article class="imovel">
  <div class="info">
    <h3>Apartamento no Centro</h3>
    <p>2 quartos · 68 m²</p>
  </div>
  <strong class="preco">R$ 420 mil</strong>
  <span class="selo">Exclusivo</span>
</article>
<style>
  .imovel {
    display: flex;
    align-items: baseline;
    gap: 16px;
    padding: 20px;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    font-family: Arial, sans-serif;
    max-width: 560px;
  }
  .info h3, .info p { margin: 0; }
  .preco { margin-left: auto; font-size: 1.4rem; color: #065f46; }
  .selo {
    align-self: flex-start;
    background: #fef3c7;
    color: #92400e;
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: bold;
  }
</style>''',
"example2_explanation": "O align-items: baseline alinha título, preço grande e textos pela linha de base das letras, dando sensação de tipografia bem composta mesmo com tamanhos diferentes. O selo foge da regra com align-self: flex-start e fica encostado no topo do cartão. A margem automática empurra preço e selo para a direita, mostrando como margem e alinhamento trabalham juntos sem conflito.",
"hands_on": [
"Crie três caixas num contêiner largo e percorra justify-content por flex-start, center, flex-end, space-between, space-around e space-evenly, desenhando onde o espaço livre vai em cada caso.",
"Dê altura generosa ao contêiner e varie align-items entre stretch, center, flex-start, flex-end e baseline com textos de tamanhos diferentes.",
"Faça um item fugir da regra com align-self e confirme que só ele muda de posição no eixo cruzado.",
"Ative wrap com muitas caixas e altura sobrando, e distribua as linhas com align-content: space-between e center.",
"Centralize um cartão no meio da tela combinando justify e align em center num contêiner de altura total da janela.",
"Mude a direção para column e repita os ajustes, percebendo justify agir na vertical e align na horizontal."
],
"exercise": "Monte uma barra de ações com botões distribuídos pelas bordas usando space-between e, abaixo, uma área de destaque de 240px de altura com um título perfeitamente centralizado nos dois eixos. Inclua um item com align-self diferente dos demais na barra.",
"solution_code": '''<div class="acoes">
  <button>Voltar</button>
  <span class="passo">Passo 2 de 4</span>
  <button class="continuar">Continuar</button>
</div>
<section class="destaque">
  <h2>Comece hoje mesmo</h2>
</section>
<style>
  .acoes {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 14px 20px;
    background: #f3f4f6;
    border-radius: 12px;
    font-family: Arial, sans-serif;
  }
  .acoes button { padding: 10px 20px; border: 0; border-radius: 8px; font-weight: bold; cursor: pointer; }
  .continuar { background: #2563eb; color: #ffffff; }
  .passo { align-self: flex-end; color: #4b5563; font-size: 0.9rem; }
  .destaque {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 240px;
    margin-top: 20px;
    background: #1e3a8a;
    color: #ffffff;
    border-radius: 16px;
    font-family: Arial, sans-serif;
  }
</style>''',
"solution_explanation": "A barra espalha voltar, passo e continuar pelas bordas e pelo meio, com o passo encostado na base por align-self. A área de destaque centraliza o título nos dois eixos porque o contêiner tem altura e os dois alinhamentos estão em center. Se o título colar no topo, falta altura no contêiner ou o align-items não foi aplicado nele.",
"challenge": "Recrie um teclado numérico simples com linhas flexíveis de botões distribuídos com space-evenly e alinhados ao centro, sem usar Grid.",
"common_error": "Os erros clássicos são usar align-content esperando alinhar uma linha só, esquecer a altura do contêiner e não ver efeito do align, e confundir os eixos em coluna. Diagnostique perguntando: há espaço livre no eixo que estou ajustando? Sem espaço livre, nenhum valor de justify ou align produz mudança visível.",
"quiz": [
{"question": "Qual a diferença entre space-between e space-evenly?", "answer": "Between cola os extremos nas bordas; evenly iguala todos os vãos, inclusive as bordas.", "explanation": "Space-around fica no meio-termo, com metades de vão nas bordas."},
{"question": "Quando align-content tem efeito?", "answer": "Quando há várias linhas por quebra e espaço livre no eixo cruzado.", "explanation": "Para uma linha só, quem manda é align-items."},
{"question": "Como centralizar um elemento nos dois eixos com Flexbox?", "answer": "justify-content: center e align-items: center num contêiner com altura.", "explanation": "Sem altura definida, não há espaço vertical para centralizar."}
],
"summary": "Você dominou justify no eixo principal, align-items e align-self no cruzado e align-content entre linhas. Centralizar qualquer coisa deixou de ser mistério e virou duas declarações.",
"next_bridge": "Na próxima aula, o tamanho dos itens: flex-grow, shrink e basis decidem quem cresce, quem encolhe e a partir de que medida."
},
{
"number": 40,
"title": "Itens flexíveis: grow, shrink e basis",
"objective": "Você saberá controlar como itens flexíveis crescem e encolhem com flex-grow, flex-shrink e flex-basis, usando a forma abreviada flex para layouts proporcionais.",
"explanation": [
"Até aqui, os itens tinham tamanho do conteúdo ou largura fixa. As propriedades flex-grow, flex-shrink e flex-basis decidem como eles dividem o espaço quando sobra ou falta. O flex-basis é o tamanho inicial do item antes da distribuição, parecido com a largura em linha ou altura em coluna; o padrão auto usa o tamanho do conteúdo ou a largura declarada. Pense no basis como o ponto de partida de cada item antes de o contêiner repartir o espaço livre ou cobrar o excesso.",
"O flex-grow define quanto cada item cresce quando sobra espaço, em proporção aos irmãos. Com grow 1 para todos, o espaço livre é dividido igualmente e os itens ficam do mesmo tamanho final, se partirem do mesmo basis. Se um item tem grow 2 e outro grow 1, o primeiro recebe o dobro do espaço extra. O padrão é grow 0, ou seja, ninguém cresce e o espaço livre fica parado no fim ou é distribuído pelo justify-content. É o grow que faz uma coluna de conteúdo ocupar tudo que a barra lateral não usa.",
"O flex-shrink é o outro lado: quando falta espaço, quanto cada item encolhe em relação aos irmãos. O padrão é 1, todos encolhem proporcionalmente ao seu tamanho, e é por isso que itens flexíveis raramente transbordam. Com shrink 0, o item se recusa a encolher e mantém seu tamanho, útil para ícones, avatares e botões que não podem deformar, enquanto o texto vizinho absorve o aperto. Cuidado: texto longo dentro de item que encolhe pode transbordar se não houver min-width: 0, truque importante que você verá no exemplo.",
"A forma abreviada flex reúne os três valores: flex: 1 significa grow 1, shrink 1 e basis 0%, ou seja, itens que dividem o espaço igualmente ignorando o conteúdo inicial, perfeito para colunas iguais. Flex: none equivale a 0 0 auto, tamanho rígido do conteúdo. Na prática, a maioria dos layouts usa apenas flex: 1 no item que deve esticar, shrink 0 no que não pode deformar e basis com porcentagem ou pixels quando uma proporção inicial importa. Dominar esse trio é o que separa fileiras que apenas funcionam de layouts que se adaptam com elegância a qualquer largura."
],
"code": '''<div class="layout">
  <aside class="lateral">Menu lateral</aside>
  <main class="conteudo">
    <h2>Conteúdo principal</h2>
    <p>Este bloco ocupa todo o espaço que sobra ao lado do menu.</p>
  </main>
</div>
<style>
  .layout { display: flex; gap: 20px; font-family: Arial, sans-serif; }
  .lateral {
    flex: 0 0 220px;
    background: #111827;
    color: #ffffff;
    padding: 20px;
    border-radius: 12px;
  }
  .conteudo {
    flex: 1;
    min-width: 0;
    background: #f3f4f6;
    padding: 20px;
    border-radius: 12px;
  }
</style>''',
"code_explanation": [
"`flex: 0 0 220px` no menu — não cresce, não encolhe e parte de 220 pixels: largura fixa e confiável.",
"`flex: 1` no conteúdo — cresce para ocupar todo o espaço restante, seja a janela larga ou estreita.",
"`min-width: 0` — permite ao conteúdo encolher abaixo do tamanho do texto mais longo, evitando transbordamento com palavras ou tabelas internas.",
"`gap: 20px` — o respiro entre as colunas é descontado antes da distribuição, sem contas manuais.",
"Visualmente, menu escuro fixo à esquerda e área clara elástica à direita, que estica e encolhe com a janela."
],
"example2_title": "Aplicando numa página de um aplicativo de mensagens",
"example2_context": "A tela de conversa tem avatar redondo que não pode deformar, nome e última mensagem que devem truncar com reticências e horário fixo à direita, tudo numa linha que precisa caber no celular.",
"code2": '''<div class="conversa">
  <img class="avatar" src="ana.jpg" alt="">
  <div class="textos">
    <strong>Ana Paula</strong>
    <p>Você viu as fotos da viagem? Ficaram lindas, principalmente as da praia no fim da tarde.</p>
  </div>
  <span class="hora">14:32</span>
</div>
<style>
  .conversa {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 16px;
    border-bottom: 1px solid #e5e7eb;
    font-family: Arial, sans-serif;
    max-width: 420px;
  }
  .avatar { flex-shrink: 0; width: 52px; height: 52px; border-radius: 50%; object-fit: cover; }
  .textos { flex: 1; min-width: 0; }
  .textos p {
    margin: 2px 0 0;
    color: #6b7280;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .hora { flex-shrink: 0; color: #9ca3af; font-size: 0.85rem; }
</style>''',
"example2_explanation": "Avatar e horário têm shrink zero e nunca deformam; o bloco de textos cresce com flex: 1 e, graças ao min-width: 0, consegue encolher o bastante para a mensagem truncar com reticências em vez de empurrar o horário para fora. Sem o min-width: 0, o texto longo forçaria a linha a transbordar, erro clássico em listas de conversa. O resultado visual é exatamente a linha de aplicativo de mensagens que você conhece.",
"hands_on": [
"Crie três caixas com flex: 1 e confirme que dividem a largura igualmente, mesmo com textos de tamanhos diferentes dentro.",
"Mude uma caixa para flex: 2 e observe ela ficar com o dobro do espaço extra em relação às irmãs.",
"Monte menu fixo de 220px com flex: 0 0 220px e conteúdo com flex: 1, redimensionando a janela para ver quem absorve a mudança.",
"Coloque um avatar e um texto longo numa linha estreita, primeiro sem shrink 0 no avatar, e veja ele deformar; depois corrija.",
"Retire o min-width: 0 de um item com texto longo e reticências e observe o transbordamento; restaure e compare.",
"Teste flex-basis em porcentagem, como 30%, com grow 0, e perceba a diferença para largura comum quando o contêiner muda."
],
"exercise": "Construa uma linha de produto com miniatura fixa de 64px que não encolhe, nome e descrição ocupando o espaço restante com truncamento de uma linha e botão de preço fixo à direita. A linha deve funcionar de 320px até telas largas sem transbordar.",
"solution_code": '''<div class="linha-produto">
  <img src="fone.jpg" alt="">
  <div class="info">
    <strong>Fone Bluetooth com cancelamento de ruído</strong>
    <p>Bateria de 40 horas, estojo de carga rápida e microfone embutido.</p>
  </div>
  <button>R$ 499</button>
</div>
<style>
  .linha-produto {
    display: flex; align-items: center; gap: 14px;
    padding: 14px; border: 1px solid #e5e7eb; border-radius: 14px;
    font-family: Arial, sans-serif;
  }
  .linha-produto img { flex-shrink: 0; width: 64px; height: 64px; object-fit: cover; border-radius: 10px; }
  .info { flex: 1; min-width: 0; }
  .info p {
    margin: 4px 0 0; color: #6b7280;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }
  .linha-produto button {
    flex-shrink: 0; padding: 10px 16px; border: 0; border-radius: 8px;
    background: #065f46; color: #ffffff; font-weight: bold; cursor: pointer;
  }
</style>''',
"solution_explanation": "Miniatura e botão rígidos com shrink zero protegem os extremos, enquanto o meio elástico com min-width zero absorve o aperto e trunca a descrição. Em telas largas, o meio simplesmente estica e tudo continua alinhado. Se o botão sair da caixa no celular, quase certamente falta min-width: 0 no item flexível do meio.",
"challenge": "Crie uma barra de progresso segmentada com três trechos proporcionais usando flex-grow em razões 1, 2 e 1, com cores diferentes e sem larguras fixas.",
"common_error": "Os erros mais comuns são texto longo transbordando por falta de min-width: 0, avatar deformando sem shrink 0 e esperar que flex: 1 respeite o conteúdo inicial, quando o basis zero iguala tudo. Diagnostique inspecionando grow, shrink e basis computados de cada item e testando a linha na largura mais estreita prevista.",
"quiz": [
{"question": "O que flex: 1 significa por extenso?", "answer": "flex-grow 1, flex-shrink 1 e flex-basis 0%.", "explanation": "Os itens dividem o espaço igualmente, ignorando o tamanho do conteúdo."},
{"question": "Para que serve flex-shrink: 0?", "answer": "Para o item se recusar a encolher quando falta espaço.", "explanation": "Ideal para avatares, ícones e botões que não podem deformar."},
{"question": "Por que min-width: 0 é necessário com texto longo?", "answer": "Porque, sem ele, o item não encolhe abaixo do conteúdo e transborda.", "explanation": "Com min-width zero, o truncamento com reticências passa a funcionar."}
],
"summary": "Você aprendeu que basis é o ponto de partida, grow distribui a sobra em proporção e shrink decide quem encolhe na falta. Com flex: 1, shrink 0 e min-width: 0, suas fileiras se adaptam sem deformar nem transbordar.",
"next_bridge": "Flexbox dominado, a próxima aula apresenta o Grid, o contêiner de grade para controlar linhas e colunas ao mesmo tempo."
},
{
"number": 41,
"title": "Grid: o contêiner de grade",
"objective": "Você saberá criar um contêiner de grade com display: grid, definir colunas e linhas básicas e prever como os itens ocupam as células.",
"explanation": [
"Se o Flexbox organiza uma fileira ou uma coluna de cada vez, o Grid controla linhas e colunas simultaneamente, como uma planilha ou uma página de jornal. Tudo começa com display: grid no pai, que vira contêiner de grade, e os filhos diretos viram itens de grade. Você declara a estrutura com grid-template-columns para as colunas e grid-template-rows para as linhas, e os itens se acomodam nas células na ordem do HTML, preenchendo linha por linha. Visualmente, é como desenhar a prateleira antes de colocar os objetos: primeiro a estrutura, depois o conteúdo.",
"As trilhas, nome dado a colunas e linhas, aceitam tamanhos fixos em pixels, porcentagens, a unidade flexível fr da próxima aula e auto, que se ajusta ao conteúdo. A função repeat evita repetição: repeat(3, 1fr) cria três colunas iguais sem escrever três vezes. O espaçamento entre trilhas vem do gap, que pode ter valores diferentes para linhas e colunas. Sem declarar linhas, o Grid cria linhas automáticas conforme os itens chegam, com altura do conteúdo ou do que você definir em grid-auto-rows.",
"Um poder importante é posicionar itens explicitamente: grid-column e grid-row dizem em que linhas de grade o item começa e termina, permitindo que um destaque ocupe duas colunas ou duas linhas, como manchete de jornal. As linhas de grade são numeradas a partir de 1 e também podem ser contadas de trás para frente com números negativos, sendo -1 a última. Com a sintaxe span, você diz quantas trilhas o item atravessa, sem precisar calcular a linha final.",
"Grid e Flexbox não competem: eles se completam. Use Grid para a estrutura da página e para galerias e vitrines bidimensionais, e Flexbox dentro dos componentes, como barras e cartões. Um item de grade pode ser, ele mesmo, um contêiner flexível por dentro, combinação que você já viu com cartões. A pergunta de decisão continua simples: preciso alinhar linhas e colunas ao mesmo tempo? Se sim, Grid; se é uma fileira ou pilha, Flexbox resolve com menos cerimônia."
],
"code": '''<section class="vitrine">
  <article>Camiseta</article>
  <article>Calça jeans</article>
  <article>Tênis</article>
  <article>Boné</article>
  <article>Mochila</article>
  <article>Relógio</article>
</section>
<style>
  .vitrine {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    font-family: Arial, sans-serif;
  }
  .vitrine article {
    background: #f3f4f6;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    padding: 28px 16px;
    text-align: center;
    font-weight: bold;
  }
</style>''',
"code_explanation": [
"`display: grid` — a seção vira contêiner de grade e os artigos viram itens posicionados em células.",
"`grid-template-columns: repeat(3, 1fr)` — três colunas de largura igual, dividindo o espaço disponível em três partes.",
"`gap: 16px` — respiro uniforme entre colunas e entre linhas, sem margens nos itens.",
"Os seis produtos preenchem a primeira linha com três e descem para a segunda linha automaticamente, alinhados em colunas perfeitas.",
"Visualmente, uma vitrine de três colunas e duas linhas, com cartões do mesmo tamanho e espaçamento regular."
],
"example2_title": "Aplicando numa página de um portal de notícias",
"example2_context": "A página inicial do portal Cidade Hoje tem uma manchete principal larga e notícias menores ao redor. A manchete precisa ocupar duas colunas e duas linhas, como nos jornais impressos.",
"code2": '''<section class="capa">
  <article class="manchete"><h2>Parque central ganha nova iluminação</h2><p>Obra termina antes do aniversário da cidade.</p></article>
  <article><h3>Feira de artesanato no sábado</h3></article>
  <article><h3>Time local vence fora de casa</h3></article>
  <article><h3>Biblioteca amplia horário</h3></article>
  <article><h3>Mutirão de vacinação</h3></article>
</section>
<style>
  .capa {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
    font-family: Georgia, serif;
  }
  .capa article {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    padding: 18px;
  }
  .manchete {
    grid-column: span 2;
    grid-row: span 2;
    background: #111827;
    color: #ffffff;
  }
</style>''',
"example2_explanation": "A manchete atravessa duas colunas e duas linhas com span, virando um bloco grande à esquerda, enquanto as notícias menores preenchem as células restantes ao redor. O Grid reorganiza o fluxo automaticamente, sem floats nem contas de largura. Visualmente, é a capa de jornal clássica: destaque dominante e chamadas menores alinhadas numa grade invisível e precisa.",
"hands_on": [
"Crie seis caixas numeradas num contêiner e aplique display: grid com três colunas iguais, observando o preenchimento linha por linha.",
"Mude para duas e depois quatro colunas com repeat e veja os itens se redistribuírem sem tocar no HTML.",
"Defina gap com dois valores diferentes para linhas e colunas e identifique qual é qual na tela.",
"Faça o primeiro item ocupar duas colunas com grid-column: span 2 e observe os vizinhos se rearranjarem.",
"Posicione um item explicitamente com grid-column: 2 / 4 e grid-row: 1 / 3, conferindo as linhas de grade numeradas.",
"Remova a declaração de linhas e adicione mais itens, percebendo as linhas automáticas surgindo conforme a necessidade."
],
"exercise": "Monte uma galeria de oito fotos em grade de quatro colunas com gap de 12px, onde a primeira foto é destaque ocupando duas colunas e duas linhas. As demais devem preencher as células restantes de forma alinhada.",
"solution_code": '''<section class="galeria">
  <figure class="destaque"><img src="foto1.jpg" alt="Vista aérea da cidade"></figure>
  <figure><img src="foto2.jpg" alt="Praça central"></figure>
  <figure><img src="foto3.jpg" alt="Mercado municipal"></figure>
  <figure><img src="foto4.jpg" alt="Ponte sobre o rio"></figure>
  <figure><img src="foto5.jpg" alt="Teatro antigo"></figure>
  <figure><img src="foto6.jpg" alt="Parque das flores"></figure>
  <figure><img src="foto7.jpg" alt="Estação de trem"></figure>
  <figure><img src="foto8.jpg" alt="Mirante do morro"></figure>
</section>
<style>
  .galeria {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
  }
  .galeria figure { margin: 0; }
  .galeria img { width: 100%; height: 100%; object-fit: cover; display: block; border-radius: 10px; }
  .destaque { grid-column: span 2; grid-row: span 2; }
</style>''',
"solution_explanation": "A foto destaque atravessa duas colunas e duas linhas, e as outras sete preenchem o restante da grade de quatro colunas com alinhamento perfeito. O object-fit: cover faz cada imagem preencher sua célula sem deformar. Se surgirem buracos inesperados, confira se o destaque está no início do HTML e se os spans estão corretos.",
"challenge": "Recrie o layout de um painel com barra lateral estreita e área principal larga usando Grid, e dentro da área principal uma grade de três colunas de cartões.",
"common_error": "Os erros comuns são declarar colunas e esquecer que os itens só preenchem o que a estrutura permite, confundir linhas de grade com trilhas ao posicionar, e usar Grid para uma fileira simples que Flexbox resolveria. Diagnostique ativando a sobreposição de grade das ferramentas de desenvolvedor, que desenha trilhas e números sobre a página.",
"quiz": [
{"question": "Qual a diferença central entre Grid e Flexbox?", "answer": "Grid controla linhas e colunas ao mesmo tempo; Flexbox, um eixo por vez.", "explanation": "Por isso Grid serve a estruturas bidimensionais e Flexbox a componentes em fileira ou pilha."},
{"question": "O que repeat(3, 1fr) faz?", "answer": "Cria três colunas iguais dividindo o espaço disponível.", "explanation": "Repeat evita escrever o mesmo tamanho várias vezes."},
{"question": "Como fazer um item ocupar duas colunas?", "answer": "Com grid-column: span 2.", "explanation": "Span indica quantas trilhas o item atravessa a partir da posição atual."}
],
"summary": "Você aprendeu a criar a grade, declarar colunas com repeat, espaçar com gap e fazer itens atravessarem trilhas com span. A estrutura bidimensional de páginas e vitrines agora tem ferramenta própria.",
"next_bridge": "Na próxima aula, a unidade fr em profundidade e como dimensionar linhas e colunas com proporções e limites."
},
{
"number": 42,
"title": "Colunas e linhas do Grid com fr",
"objective": "Você dominará a unidade fr para repartir espaço em proporções, combinará trilhas fixas, automáticas e flexíveis e usará minmax para limites seguros.",
"explanation": [
"A unidade fr representa uma fração do espaço livre da grade, depois de descontados tamanhos fixos e gaps. Com grid-template-columns: 1fr 2fr, a segunda coluna recebe o dobro do espaço livre da primeira, qualquer que seja a largura total. Isso é diferente de porcentagem, que calcula sobre o contêiner inteiro e pode estourar somando gaps. O fr foi desenhado para grades: ele reparte apenas o que sobra, então 1fr 1fr 1fr sempre fecha a conta exatamente, sem sobra nem falta.",
"Trilhas podem misturar naturezas: uma barra lateral fixa de 240px, uma coluna automática do tamanho do conteúdo e o restante flexível com 1fr formam o layout clássico de aplicativo. A ordem importa e a leitura é da esquerda para a direita, como as colunas aparecem. Para linhas, a mesma lógica vale quando o contêiner tem altura definida: cabeçalho automático, conteúdo 1fr e rodapé automático criam a estrutura de tela cheia em que só o meio estica, padrão de painéis e aplicativos web.",
"A função minmax coloca piso e teto numa trilha: minmax(200px, 1fr) significa nunca menor que 200 pixels, mas podendo crescer até sua fração do espaço. Isso protege colunas de ficarem estreitas demais em telas pequenas, ao custo de possível transbordamento se o piso for maior que a tela. Combinar minmax com repeat e auto-fit, tema da aula 45, gera grades que mudam o número de colunas sozinhas. Por enquanto, use minmax para dar limites sensatos a colunas flexíveis importantes.",
"Também vale conhecer o dimensionamento pelo conteúdo: auto se ajusta ao maior item da trilha, min-content encolhe até a maior palavra e max-content estica até o conteúdo sem quebra. Essas opções são úteis para colunas de rótulos e botões, mas perigosas com textos longos, que podem roubar espaço das vizinhas. A prática segura é: estrutura principal em fr, laterais fixas ou limitadas com minmax e auto apenas onde o conteúdo é curto e previsível, como ícones e preços."
],
"code": '''<div class="painel">
  <aside>Menu</aside>
  <main>Conteúdo principal que estica</main>
  <aside>Detalhes</aside>
</div>
<style>
  .painel {
    display: grid;
    grid-template-columns: 220px 1fr 300px;
    gap: 20px;
    min-height: 320px;
    font-family: Arial, sans-serif;
  }
  .painel aside, .painel main {
    background: #f3f4f6;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    padding: 20px;
  }
  .painel main { background: #dbeafe; }
</style>''',
"code_explanation": [
"`grid-template-columns: 220px 1fr 300px` — menu fixo à esquerda, detalhes fixos à direita e o meio recebendo todo o espaço que sobra.",
"`gap: 20px` — os vãos são descontados antes de o fr calcular sua fração, sem estourar a largura.",
"Ao redimensionar a janela, só a coluna central muda de tamanho; as laterais permanecem exatamente como declaradas.",
"Visualmente, é o esqueleto de um aplicativo: navegação, conteúdo elástico e painel de detalhes alinhados numa grade.",
"Se a tela ficar estreita demais, as colunas fixas apertam o meio, sinal de que uma media query deve reorganizar o painel."
],
"example2_title": "Aplicando numa página de um banco digital",
"example2_context": "A tela inicial do Banco Aurora tem saldo em destaque ocupando o dobro da largura dos atalhos, e uma linha de extrato em que descrição estica, data se ajusta e valor fica alinhado à direita.",
"code2": '''<section class="resumo">
  <article class="saldo"><h3>Saldo</h3><p>R$ 8.420,00</p></article>
  <article><h3>Pix</h3><p>Transferir</p></article>
  <article><h3>Cartão</h3><p>Fatura aberta</p></article>
</section>
<ul class="extrato">
  <li><span>Supermercado Boa Praça</span><time>12 dez</time><strong>- R$ 342,10</strong></li>
  <li><span>Salário</span><time>05 dez</time><strong>+ R$ 6.500,00</strong></li>
</ul>
<style>
  .resumo {
    display: grid;
    grid-template-columns: 2fr 1fr 1fr;
    gap: 16px;
    font-family: Arial, sans-serif;
  }
  .resumo article { background: #ecfdf5; border-radius: 14px; padding: 20px; }
  .extrato { list-style: none; padding: 0; font-family: Arial, sans-serif; }
  .extrato li {
    display: grid;
    grid-template-columns: 1fr auto auto;
    gap: 16px;
    padding: 12px 4px;
    border-bottom: 1px solid #e5e7eb;
  }
</style>''',
"example2_explanation": "O cartão de saldo recebe o dobro do espaço livre dos atalhos graças à proporção 2fr contra 1fr, mantendo a hierarquia em qualquer largura. Nas linhas do extrato, a descrição flexível empurra data e valor para a direita, e as colunas automáticas se ajustam ao conteúdo mais largo, alinhando os valores entre linhas. É a grade trabalhando em dois níveis: estrutura da seção e alinhamento fino de lista.",
"hands_on": [
"Crie três colunas 1fr 1fr 1fr e depois mude para 1fr 2fr 1fr, observando a do meio dobrar em relação às laterais.",
"Monte o esqueleto menu fixo, conteúdo 1fr e detalhes fixos, redimensionando a janela para ver só o meio mudar.",
"Compare colunas em porcentagem somando 100% com gap e veja o transbordamento; troque por fr e confirme que fecha exato.",
"Aplique minmax(200px, 1fr) a uma coluna e estreite a janela até ela parar de encolher nos 200 pixels.",
"Faça linhas com cabeçalho auto, conteúdo 1fr e rodapé auto num contêiner de altura total da janela.",
"Teste uma coluna auto com textos curtos e depois com um texto longo, percebendo como o conteúdo manda no tamanho."
],
"exercise": "Construa um painel com barra lateral de 240px, conteúdo flexível e coluna de avisos com minmax(220px, 320px). Dentro do conteúdo, crie uma grade de dois cartões em proporção 3fr para 2fr. Descreva em comentário o que acontece ao estreitar a janela.",
"solution_code": '''<!-- Ao estreitar, o conteúdo central encolhe; laterais mantêm limites até precisar de media query -->
<div class="painel">
  <aside>Menu</aside>
  <main>
    <section class="cartoes">
      <article>Destaque principal</article>
      <article>Secundário</article>
    </section>
  </main>
  <aside>Avisos</aside>
</div>
<style>
  .painel {
    display: grid;
    grid-template-columns: 240px 1fr minmax(220px, 320px);
    gap: 20px;
    font-family: Arial, sans-serif;
  }
  .painel > * { background: #f3f4f6; border-radius: 12px; padding: 20px; }
  .cartoes { display: grid; grid-template-columns: 3fr 2fr; gap: 16px; }
  .cartoes article { background: #ffffff; border: 1px solid #e5e7eb; border-radius: 10px; padding: 24px; }
</style>''',
"solution_explanation": "O menu é fixo, os avisos variam entre 220 e 320 pixels e o centro absorve o restante; dentro dele, os cartões dividem o espaço em três quintos e dois quintos. Se o painel transbordar em telas médias, os pisos somados passaram da largura disponível e é hora de reorganizar com media query, assunto das próximas aulas de responsividade.",
"challenge": "Recrie a estrutura de um aplicativo de e-mail: lista de pastas fixa, lista de mensagens com minmax e leitura flexível, tudo numa grade só.",
"common_error": "Os erros frequentes são usar porcentagens que somam 100% e estouram com o gap, esperar que fr respeite o conteúdo mínimo sem minmax e colocar piso de minmax maior que a tela, gerando rolagem horizontal. Diagnostique somando trilhas fixas, pisos e gaps e comparando com a menor largura que você pretende atender.",
"quiz": [
{"question": "O que 1fr 2fr significa?", "answer": "O espaço livre é dividido em três partes: uma para a primeira coluna e duas para a segunda.", "explanation": "Fr reparte apenas o que sobra depois de fixos e gaps."},
{"question": "Qual a vantagem do fr sobre porcentagem?", "answer": "Ele desconta gaps e trilhas fixas antes de repartir.", "explanation": "Porcentagens somando 100% com gap transbordam; fr fecha exato."},
{"question": "Para que serve minmax(200px, 1fr)?", "answer": "Para a trilha nunca ficar menor que 200px, podendo crescer até sua fração.", "explanation": "É piso e teto combinados numa trilha flexível."}
],
"summary": "Você aprendeu que fr reparte o espaço livre em proporções, que trilhas fixas, automáticas e flexíveis convivem na mesma grade e que minmax impõe limites seguros. Esqueletos de aplicativo ficaram simples de desenhar.",
"next_bridge": "Na próxima aula, áreas nomeadas do Grid: desenhar o layout com palavras e reorganizar tudo trocando só o mapa."
},
{
"number": 43,
"title": "Áreas nomeadas do Grid",
"objective": "Você saberá desenhar layouts com grid-template-areas, posicionar itens por nome e reorganizar a página inteira apenas redefinindo o mapa de áreas.",
"explanation": [
"As áreas nomeadas permitem desenhar o layout como um mapa de texto: cada linha entre aspas representa uma linha da grade, e cada palavra representa uma célula. Ao declarar grid-template-areas com nomes como topo, menu, conteudo e rodape repetidos nas células que ocupam, você literalmente enxerga a página no código. Depois, cada item se posiciona com grid-area: nome, sem números de linha. Para quem está aprendendo, é a forma mais legível de Grid, e para equipes, é documentação viva da estrutura.",
"As regras do mapa são simples e rígidas: todas as linhas precisam ter o mesmo número de células, cada área deve formar um retângulo e um ponto representa célula vazia. Se uma área formar um L ou linhas tiverem quantidades diferentes, a declaração inteira é invalidada e o layout desmorona sem aviso óbvio, então atenção redobrada à digitação. Os nomes são escolhidos por você, sem aspas no grid-area do item, e devem ser descritivos do papel, não da posição, para sobreviverem a reorganizações.",
"O grande poder das áreas aparece na responsividade: para mudar o layout no celular, basta redefinir o mapa dentro de uma media query, empilhando as áreas em uma coluna, sem tocar no HTML nem nos itens. O menu que ficava à esquerda desce para baixo do topo, a barra lateral some para o fim, e tudo continua nomeado e compreensível. Essa separação entre estrutura do conteúdo e desenho do layout é exatamente o que o CSS promete desde o início.",
"Áreas nomeadas combinam com os tamanhos de trilha que você já conhece: grid-template-columns e rows continuam definindo larguras e alturas, enquanto o mapa decide quem ocupa cada região. Também é possível misturar itens nomeados com itens posicionados por linha, mas a clareza costuma valer mais que a esperteza. Para layouts de página inteira, painéis e artigos com elementos laterais, o mapa de áreas é geralmente a primeira escolha de quem mantém o código depois."
],
"code": '''<div class="pagina">
  <header>Topo</header>
  <nav>Menu</nav>
  <main>Conteúdo principal</main>
  <aside>Barra lateral</aside>
  <footer>Rodapé</footer>
</div>
<style>
  .pagina {
    display: grid;
    gap: 16px;
    grid-template-columns: 220px 1fr 260px;
    grid-template-areas:
      "topo topo topo"
      "menu conteudo lateral"
      "rodape rodape rodape";
    font-family: Arial, sans-serif;
  }
  .pagina > * { background: #f3f4f6; border-radius: 12px; padding: 20px; }
  .pagina header { grid-area: topo; background: #111827; color: #ffffff; }
  .pagina nav { grid-area: menu; }
  .pagina main { grid-area: conteudo; background: #dbeafe; min-height: 240px; }
  .pagina aside { grid-area: lateral; }
  .pagina footer { grid-area: rodape; }
</style>''',
"code_explanation": [
"`grid-template-areas` — o mapa desenhado em texto: topo ocupando as três colunas, meio dividido em menu, conteúdo e lateral, rodapé inteiro embaixo.",
"`grid-template-columns: 220px 1fr 260px` — as larguras de cada coluna do mapa, com o conteúdo flexível no centro.",
"`grid-area: topo` e irmãos — cada elemento se encaixa na região nomeada, independente da ordem no HTML.",
"Repetir o nome em células vizinhas é o que faz a área atravessar colunas, como o topo e o rodapé fazem.",
"Visualmente, o clássico layout de portal: barra superior, três colunas no meio e rodapé, tudo alinhado pela grade."
],
"example2_title": "Aplicando numa página de uma revista digital",
"example2_context": "A revista digital Prisma tem matéria com título largo, texto principal e uma caixa de destaques ao lado. No celular, tudo precisa empilhar numa coluna só, com destaques depois do texto.",
"code2": '''<article class="materia">
  <h1 class="titulo">A cidade que pedala</h1>
  <div class="texto"><p>Texto da matéria...</p><p>Mais parágrafos...</p></div>
  <aside class="destaques"><h2>Em números</h2><p>120 km de ciclovias.</p></aside>
</article>
<style>
  .materia {
    display: grid;
    gap: 20px;
    grid-template-columns: 1fr 300px;
    grid-template-areas:
      "titulo titulo"
      "texto destaques";
    font-family: Georgia, serif;
    max-width: 960px;
    margin: auto;
  }
  .titulo { grid-area: titulo; margin: 0; }
  .texto { grid-area: texto; line-height: 1.7; }
  .destaques { grid-area: destaques; background: #fef3c7; border-radius: 12px; padding: 18px; }
  @media (max-width: 700px) {
    .materia {
      grid-template-columns: 1fr;
      grid-template-areas:
        "titulo"
        "texto"
        "destaques";
    }
  }
</style>''',
"example2_explanation": "No computador, o título atravessa as duas colunas e os destaques ficam ao lado do texto; no celular, a media query redesenha apenas o mapa, empilhando título, texto e destaques em uma coluna. Nenhum item mudou de nome e o HTML ficou intacto, o que mostra a força das áreas: o layout vira um desenho editável. Visualmente, a matéria respira no desktop e vira leitura linear confortável no telefone.",
"hands_on": [
"Desenhe no papel o mapa de uma página com topo, menu, conteúdo e rodapé antes de escrever qualquer código.",
"Implemente o mapa com grid-template-areas e posicione cada item com grid-area, conferindo o desenho na tela.",
"Troque duas áreas de lugar apenas editando o mapa e observe a página se reorganizar sem tocar no HTML.",
"Deixe uma célula vazia com ponto no mapa e veja o buraco correspondente no layout.",
"Quebre o mapa de propósito, com uma área em formato de L, e observe a declaração ser invalidada; depois corrija para retângulo.",
"Adicione uma media query que empilha todas as áreas em uma coluna e teste estreitando a janela."
],
"exercise": "Construa o layout de um painel com áreas topo, lateral, principal e rodape em telas largas. Em telas de até 760px, reorganize só o mapa para uma coluna, com a lateral virando uma faixa abaixo do topo e antes do principal.",
"solution_code": '''<div class="painel">
  <header>Topo</header>
  <nav>Lateral</nav>
  <main>Principal</main>
  <footer>Rodapé</footer>
</div>
<style>
  .painel {
    display: grid;
    gap: 16px;
    grid-template-columns: 240px 1fr;
    grid-template-areas:
      "topo topo"
      "lateral principal"
      "rodape rodape";
    font-family: Arial, sans-serif;
  }
  .painel > * { background: #f3f4f6; border-radius: 12px; padding: 20px; }
  .painel header { grid-area: topo; background: #111827; color: #ffffff; }
  .painel nav { grid-area: lateral; }
  .painel main { grid-area: principal; min-height: 260px; background: #dbeafe; }
  .painel footer { grid-area: rodape; }
  @media (max-width: 760px) {
    .painel {
      grid-template-columns: 1fr;
      grid-template-areas:
        "topo"
        "lateral"
        "principal"
        "rodape";
    }
  }
</style>''',
"solution_explanation": "Em telas largas, a lateral ocupa a coluna esquerda e o principal estica ao lado; no celular, o novo mapa empilha tudo em uma coluna na ordem desejada. Só o mapa e as colunas mudaram dentro da media query. Se o layout desmoronar, confira se cada linha do mapa tem o mesmo número de células e se cada área forma um retângulo.",
"challenge": "Desenhe a capa de um jornal com manchete, duas colunas de notícias e uma faixa de publicidade usando apenas áreas nomeadas, incluindo uma célula vazia intencional.",
"common_error": "Os erros clássicos são área em formato não retangular, linhas do mapa com quantidades diferentes de células e nome digitado diferente entre mapa e grid-area, todos invalidando ou desencontrando o layout em silêncio. Diagnostique comparando o mapa linha a linha e usando a sobreposição de grade do navegador para ver os nomes das áreas.",
"quiz": [
{"question": "Como um item se posiciona numa área nomeada?", "answer": "Com grid-area: nome, sem aspas.", "explanation": "O nome precisa coincidir exatamente com o do mapa."},
{"question": "Qual regra geométrica cada área deve obedecer?", "answer": "Formar um retângulo no mapa.", "explanation": "Áreas em L invalidam a declaração inteira de grid-template-areas."},
{"question": "Como reorganizar o layout no celular com áreas?", "answer": "Redefinindo apenas o mapa dentro de uma media query.", "explanation": "HTML e nomes dos itens permanecem intactos."}
],
"summary": "Você aprendeu a desenhar layouts como mapas de texto, posicionar por nome e reorganizar a página inteira redefinindo o mapa em media queries. É a forma mais legível e manutenível de estruturar páginas com Grid.",
"next_bridge": "Na próxima aula, espaçamentos e alinhamento no Grid: gap, justify e align aplicados a trilhas e itens da grade."
},
{
"number": 44,
"title": "Espaçamentos e alinhamento no Grid",
"objective": "Você saberá usar gap entre trilhas, alinhar a grade inteira e cada item dentro da célula com justify e align, inclusive centralizar conteúdo com place-items.",
"explanation": [
"O gap cria os vãos entre trilhas da grade, sem margens nos itens e sem sobra nas bordas externas. Ele aceita um valor para tudo ou dois, primeiro entre linhas e depois entre colunas, e também pode ser declarado separadamente com row-gap e column-gap. Como o gap é descontado antes do cálculo das frações fr, a grade fecha exata na largura do contêiner. Visualmente, é a argamassa entre os azulejos: regular, previsível e só entre as peças, nunca ao redor do painel inteiro, papel que cabe ao padding do contêiner.",
"Quando a grade é menor que o contêiner, por exemplo colunas fixas num espaço largo, justify-content distribui as colunas na horizontal e align-content distribui as linhas na vertical, com os mesmos valores do Flexbox: start, center, end, space-between, space-around e space-evenly. Sem espaço sobrando, essas propriedades não têm efeito visível, o que explica muita confusão. A forma abreviada place-content define os dois de uma vez. Pense nesse nível como posicionar o tabuleiro inteiro dentro da mesa.",
"Dentro de cada célula, quem manda é justify-items na horizontal e align-items na vertical, decidindo se o item estica para preencher a célula, padrão stretch, ou se encolhe para o tamanho do conteúdo encostado no início, centro ou fim. A forma abreviada place-items: center centraliza todos os itens nas duas direções, perfeita para ícones e números em células de calendário. Para um item específico fugir da regra, justify-self e align-self, ou place-self, sobrescrevem só ele.",
"Combinar os dois níveis resolve quase todo alinhamento de grade: tabuleiro centrado na página com place-content e conteúdo centrado nas células com place-items. Lembre que itens de grade também podem ser contêineres flexíveis por dentro, e muitas vezes alinhar o conteúdo interno com Flexbox é mais simples que lutar com a célula. A pergunta de diagnóstico é sempre em que nível está o problema: entre trilhas é gap, da grade no contêiner é content, do item na célula é items ou self."
],
"code": '''<section class="calendario">
  <span>Seg</span><span>Ter</span><span>Qua</span><span>Qui</span><span>Sex</span>
  <span>1</span><span>2</span><span>3</span><span>4</span><span>5</span>
  <span>8</span><span>9</span><span class="hoje">10</span><span>11</span><span>12</span>
</section>
<style>
  .calendario {
    display: grid;
    grid-template-columns: repeat(5, 64px);
    gap: 8px;
    justify-content: center;
    font-family: Arial, sans-serif;
  }
  .calendario span {
    display: grid;
    place-items: center;
    height: 48px;
    background: #f3f4f6;
    border-radius: 10px;
    font-weight: bold;
  }
  .calendario .hoje { background: #2563eb; color: #ffffff; }
</style>''',
"code_explanation": [
"`grid-template-columns: repeat(5, 64px)` — cinco colunas fixas de dias úteis, formando um tabuleiro de largura conhecida.",
"`justify-content: center` — como a grade é mais estreita que a página, o tabuleiro inteiro centraliza na horizontal.",
"`gap: 8px` — argamassa regular entre as células, sem sobra nas bordas do calendário.",
"`place-items: center` dentro de cada célula — o número fica exatamente no meio da caixinha, nos dois eixos.",
"Visualmente, um mini calendário alinhado e centrado, com o dia atual destacado em azul."
],
"example2_title": "Aplicando numa página de uma academia de dança",
"example2_context": "A grade de aulas da Academia Ritmo tem horários em colunas e dias em linhas. As aulas ocupam células de tamanhos diferentes e os nomes precisam ficar centrados, com a aula de sábado destacada e alinhada ao fim da célula.",
"code2": '''<section class="grade-aulas">
  <div>Balé<br>18h</div>
  <div>Jazz<br>19h</div>
  <div>Hip hop<br>20h</div>
  <div>Contemporâneo<br>18h</div>
  <div class="destaque">Mostra de sábado<br>16h</div>
  <div>Alongamento<br>17h</div>
</section>
<style>
  .grade-aulas {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-auto-rows: 110px;
    gap: 14px 20px;
    font-family: Arial, sans-serif;
  }
  .grade-aulas div {
    display: grid;
    place-items: center;
    text-align: center;
    background: #fdf2f8;
    border: 1px solid #fbcfe8;
    border-radius: 14px;
    padding: 12px;
  }
  .grade-aulas .destaque {
    align-self: end;
    background: #db2777;
    color: #ffffff;
    font-weight: bold;
  }
</style>''',
"example2_explanation": "O gap com dois valores dá respiro maior entre colunas do que entre linhas, combinando com a leitura da grade de horários. Cada aula centraliza seu texto na célula com place-items, enquanto a mostra de sábado usa align-self: end para encostar na base da sua célula, criando um destaque visual sutil. As linhas automáticas de altura fixa garantem células uniformes mesmo com nomes de aulas de tamanhos diferentes.",
"hands_on": [
"Crie uma grade de colunas fixas mais estreita que a página e distribua o tabuleiro com justify-content em start, center, end e space-between.",
"Varie o gap com um e dois valores e identifique o que muda entre linhas e entre colunas.",
"Coloque itens menores que as células e percorra justify-items e align-items entre stretch, start, center e end.",
"Centralize o conteúdo de cada célula com place-items: center e compare com o padrão stretch.",
"Faça um item específico fugir da regra com place-self e confirme que só ele se move dentro da célula.",
"Dê altura sobrando ao contêiner e distribua as linhas com align-content, percebendo quando a propriedade passa a ter efeito."
],
"exercise": "Monte uma grade de três colunas de cartões de planos com gap de 20px, tabuleiro centralizado quando houver sobra de largura e conteúdo de cada cartão centralizado. O plano do meio deve ter um selo alinhado ao topo da célula com align-self.",
"solution_code": '''<section class="planos">
  <article><h3>Básico</h3><p>R$ 19</p></article>
  <article class="popular"><span class="selo">Popular</span><h3>Pro</h3><p>R$ 39</p></article>
  <article><h3>Equipe</h3><p>R$ 79</p></article>
</section>
<style>
  .planos {
    display: grid;
    grid-template-columns: repeat(3, 220px);
    gap: 20px;
    justify-content: center;
    font-family: Arial, sans-serif;
  }
  .planos article {
    display: grid;
    place-items: center;
    gap: 8px;
    padding: 28px 16px;
    border: 1px solid #e5e7eb;
    border-radius: 16px;
    text-align: center;
  }
  .planos h3, .planos p { margin: 0; }
  .popular { border-color: #2563eb; }
  .selo {
    align-self: start;
    background: #dbeafe;
    color: #1e40af;
    padding: 4px 12px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: bold;
  }
</style>''',
"solution_explanation": "O tabuleiro de colunas fixas centraliza na página com justify-content, cada cartão centraliza seu conteúdo com place-items e o selo encosta no topo da sua área com align-self. Se os cartões esticarem até as bordas, as colunas provavelmente estão em fr em vez de fixas, e aí não sobra espaço para o justify-content distribuir.",
"challenge": "Recrie um teclado de calculadora com grade de quatro colunas, botões centrados nas células e a tecla de igual ocupando duas linhas, alinhada ao centro da área dela.",
"common_error": "Os erros frequentes são esperar efeito de justify-content sem espaço sobrando, confundir alinhar a grade com alinhar o item na célula e usar margens nos itens em vez de gap, gerando vãos irregulares nas bordas. Diagnostique identificando o nível do problema: vãos entre trilhas, tabuleiro no contêiner ou item na célula.",
"quiz": [
{"question": "Qual a diferença entre justify-content e justify-items no Grid?", "answer": "Content distribui as colunas no contêiner; items posiciona cada item dentro da sua célula.", "explanation": "Um trata do tabuleiro inteiro, o outro de cada peça na casa."},
{"question": "O que place-items: center faz?", "answer": "Centraliza os itens nas células nos dois eixos.", "explanation": "É a forma abreviada de align-items e justify-items em center."},
{"question": "Por que gap é melhor que margens entre itens?", "answer": "Porque só aparece entre trilhas, sem sobra nas bordas.", "explanation": "E é descontado antes do cálculo das frações fr."}
],
"summary": "Você aprendeu os três níveis de espaçamento e alinhamento do Grid: gap entre trilhas, content para o tabuleiro e items ou self para cada célula. Centralizar grades e conteúdos virou rotina.",
"next_bridge": "Na próxima aula, a grade que se adapta sozinha: auto-fit e minmax para vitrines que mudam de colunas sem media query."
},
{
"number": 45,
"title": "Grade fluida com auto-fit e minmax",
"objective": "Você saberá criar grades que ajustam o número de colunas à largura disponível combinando repeat, auto-fit, auto-fill e minmax, sem media queries.",
"explanation": [
"Até aqui, o número de colunas era fixo e a responsividade dependia de media queries. A combinação repeat(auto-fit, minmax(240px, 1fr)) muda o jogo: ela diz ao navegador para criar quantas colunas couberem, cada uma com no mínimo 240 pixels e no máximo uma fração igual do espaço. Numa tela larga, surgem quatro ou cinco colunas; no celular, uma só, com os cartões empilhados em largura total. Visualmente, a vitrine se reorganiza sozinha ao redimensionar a janela, como prateleiras que se multiplicam conforme a parede.",
"O minmax é o coração da técnica: o piso garante que o cartão nunca fique estreito demais para ler, e o teto em fr faz as colunas esticarem para preencher a linha sem buracos. Se o piso for grande demais para a tela, como 400 pixels num celular de 360, a grade transborda; por isso pisos entre 220 e 280 pixels funcionam bem para cartões, e um truque avançado usa minmax(min(240px, 100%), 1fr) para o piso nunca passar da largura disponível. Escolher o piso é decidir a partir de que largura o conteúdo ainda respira.",
"Existe uma irmã chamada auto-fill, e a diferença aparece quando há poucos itens. Com auto-fit, trilhas vazias colapsam e os itens existentes esticam para ocupar a linha inteira; com auto-fill, as trilhas vazias são mantidas e os itens mantêm o tamanho que teriam numa linha cheia, deixando espaço vazio ao lado. Para vitrines de produtos, auto-fit costuma ser o desejado, porque poucos itens não ficam perdidos num canto. Para grades em que o tamanho da célula deve ser consistente, auto-fill preserva o ritmo.",
"Essa grade fluida resolve a maioria das vitrines, galerias e listas de cartões sem uma única media query, e combina bem com gap e com cartões em coluna flexível por dentro. Suas limitações são o controle fino: você não decide exatamente quantas colunas em cada largura, apenas o tamanho mínimo, e itens de destaque com span podem criar buracos em certas larguras. Quando o design exige precisão por faixa de tela, media queries voltam a entrar, mas como complemento, não como muleta para cada componente."
],
"code": '''<section class="produtos">
  <article><h3>Teclado mecânico</h3><p>R$ 349</p></article>
  <article><h3>Mouse sem fio</h3><p>R$ 149</p></article>
  <article><h3>Monitor 27 polegadas</h3><p>R$ 1.299</p></article>
  <article><h3>Cadeira ergonômica</h3><p>R$ 1.899</p></article>
  <article><h3>Suporte de notebook</h3><p>R$ 119</p></article>
  <article><h3>Headset</h3><p>R$ 279</p></article>
</section>
<style>
  .produtos {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 18px;
    font-family: Arial, sans-serif;
  }
  .produtos article {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 14px;
    padding: 22px;
  }
  .produtos h3 { margin-top: 0; }
</style>''',
"code_explanation": [
"`repeat(auto-fit, minmax(240px, 1fr))` — quantas colunas couberem, cada uma entre 240 pixels e uma fração igual do espaço.",
"`gap: 18px` — o respiro entre cartões é considerado no cálculo de quantas colunas cabem.",
"Numa janela larga, você vê três ou quatro cartões por linha; estreitando, eles pulam para duas colunas e depois uma, sem media query.",
"Na última linha com menos itens, os cartões esticam para preencher a largura, comportamento típico do auto-fit.",
"Nenhum cartão fica mais estreito que 240 pixels, protegendo a leitura do nome e do preço."
],
"example2_title": "Aplicando numa página de uma escola de idiomas",
"example2_context": "A página de cursos da Escola Poliglota lista idiomas em cartões. A equipe quer que a grade funcione do celular ao monitor grande sem manter várias media queries, e que poucos cursos em destaque não fiquem espremidos num canto.",
"code2": '''<section class="cursos">
  <article><h3>Inglês</h3><p>Do básico à conversação.</p></article>
  <article><h3>Espanhol</h3><p>Turmas manhã e noite.</p></article>
  <article><h3>Francês</h3><p>Preparatório para exames.</p></article>
</section>
<style>
  .cursos {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr));
    gap: 18px;
    font-family: Arial, sans-serif;
  }
  .cursos article {
    background: #fff7ed;
    border: 1px solid #fed7aa;
    border-radius: 14px;
    padding: 24px;
  }
  .cursos h3 { margin-top: 0; color: #9a3412; }
</style>''',
"example2_explanation": "Com apenas três cursos, o auto-fit colapsa as trilhas vazias e os cartões esticam para dividir a linha inteira, sem buraco à direita. O piso protegido com min(260px, 100%) garante que, num celular muito estreito, a coluna nunca passe da largura da tela. Visualmente, a seção parece desenhada sob medida em qualquer tamanho, embora seja uma única declaração fazendo todo o trabalho.",
"hands_on": [
"Monte seis cartões com a grade fluida e redimensione a janela devagar, contando as colunas em cada largura.",
"Altere o piso do minmax para 160px e depois 340px, percebendo como ele decide quando as colunas quebram.",
"Deixe só dois cartões na grade e compare auto-fit, que estica os itens, com auto-fill, que mantém o ritmo e deixa vazio ao lado.",
"Teste um piso maior que a tela do celular no emulador e observe o transbordamento; corrija com min(240px, 100%).",
"Combine a grade fluida com cartões em coluna flexível e botão no rodapé, conferindo alturas iguais por linha.",
"Adicione um cartão de destaque com span 2 e veja em quais larguras surgem buracos na grade."
],
"exercise": "Crie uma vitrine de oito itens com grade fluida de piso 220px, gap de 16px e cartões com título, descrição curta e preço. A vitrine deve mostrar várias colunas no desktop, duas em largura média e uma no celular, sem nenhuma media query e sem rolagem horizontal.",
"solution_code": '''<section class="vitrine">
  <article><h3>Item 1</h3><p>Descrição curta do produto.</p><strong>R$ 99</strong></article>
  <article><h3>Item 2</h3><p>Descrição curta do produto.</p><strong>R$ 129</strong></article>
  <article><h3>Item 3</h3><p>Descrição curta do produto.</p><strong>R$ 79</strong></article>
  <article><h3>Item 4</h3><p>Descrição curta do produto.</p><strong>R$ 199</strong></article>
  <article><h3>Item 5</h3><p>Descrição curta do produto.</p><strong>R$ 149</strong></article>
  <article><h3>Item 6</h3><p>Descrição curta do produto.</p><strong>R$ 89</strong></article>
  <article><h3>Item 7</h3><p>Descrição curta do produto.</p><strong>R$ 119</strong></article>
  <article><h3>Item 8</h3><p>Descrição curta do produto.</p><strong>R$ 169</strong></article>
</section>
<style>
  .vitrine {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(220px, 100%), 1fr));
    gap: 16px;
    font-family: Arial, sans-serif;
  }
  .vitrine article { border: 1px solid #e5e7eb; border-radius: 14px; padding: 20px; }
  .vitrine h3 { margin-top: 0; }
</style>''',
"solution_explanation": "A única declaração de colunas cuida de todas as larguras: o piso de 220 pixels decide a quebra e o teto em fr preenche cada linha. O min interno protege telas menores que o piso. Se surgir rolagem horizontal, o piso está maior que a tela sem a proteção, ou algum conteúdo interno está forçando largura maior que a célula.",
"challenge": "Faça uma galeria de fotos fluida com piso de 160px e imagens que preenchem as células com object-fit, e compare o comportamento com auto-fill quando restam poucas fotos.",
"common_error": "Os erros clássicos são piso grande demais transbordando no celular, confundir auto-fit com auto-fill quando há poucos itens e esperar controle exato de colunas por largura, que pede media queries. Diagnostique testando a grade nas larguras extremas e com poucos e muitos itens, os dois cenários que revelam a escolha errada.",
"quiz": [
{"question": "O que repeat(auto-fit, minmax(240px, 1fr)) faz?", "answer": "Cria quantas colunas couberem, cada uma com no mínimo 240px e crescendo em frações iguais.", "explanation": "É a receita da grade fluida sem media queries."},
{"question": "Qual a diferença entre auto-fit e auto-fill com poucos itens?", "answer": "Auto-fit colapsa trilhas vazias e estica os itens; auto-fill mantém as trilhas e o tamanho das células.", "explanation": "A escolha muda o visual de linhas incompletas."},
{"question": "Como evitar transbordamento quando o piso é maior que a tela?", "answer": "Usando minmax(min(240px, 100%), 1fr).", "explanation": "O piso nunca passa da largura disponível do contêiner."}
],
"summary": "Você aprendeu a grade fluida com auto-fit e minmax, a diferença para auto-fill e a proteção do piso em telas estreitas. Vitrines responsivas agora cabem numa declaração.",
"next_bridge": "A próxima aula organiza a filosofia por trás disso tudo: responsividade mobile-first, desenhando primeiro para a tela pequena."
},
{
"number": 46,
"title": "Responsividade mobile-first",
"objective": "Você entenderá a abordagem mobile-first, escreverá estilos base para telas pequenas e os ampliará progressivamente para telas maiores.",
"explanation": [
"Responsividade é a capacidade de uma página funcionar bem em qualquer largura de tela, do celular estreito ao monitor largo. A abordagem mobile-first inverte o hábito antigo: em vez de desenhar para desktop e depois espremer para o celular, você escreve primeiro os estilos da tela pequena, em uma coluna, com o essencial, e depois adiciona regras para telas maiores conforme o espaço permite. O resultado é código mais enxuto, porque o mobile, sendo o mais restrito, obriga a priorizar conteúdo e elimina enfeites que depois precisariam ser desfeitos.",
"Na prática, os estilos base, fora de qualquer media query, valem para todas as telas e descrevem a experiência móvel: uma coluna, fontes legíveis, botões grandes o bastante para o dedo, imagens de largura total. Conforme a largura cresce, media queries com min-width acrescentam colunas, aumentam respiros e revelam elementos secundários. Cada camada só declara o que muda, herdando todo o resto da base. Visualmente, a página nasce como uma pilha confortável de blocos e vai se abrindo em colunas à medida que a janela alarga, sem nunca quebrar no caminho.",
"Essa ordem também combina com desempenho e acessibilidade: aparelhos simples recebem primeiro o essencial, e a hierarquia de conteúdo fica clara porque o que aparece primeiro no celular é o que realmente importa. Alvos de toque de pelo menos cerca de 44 pixels, texto que não exige zoom e nada de rolagem horizontal são requisitos desde a base, não remendos posteriores. Quem começa pelo desktop tende a esconder problemas no mobile com display: none em massa, prejudicando justamente a maioria dos visitantes de muitos sites.",
"Mobile-first não significa mobile apenas: o desktop continua merecendo capricho, com larguras máximas para linhas de texto não ficarem longas demais, grades com mais colunas e navegação completa. A diferença é a direção do raciocínio, do restrito para o amplo, somando capacidades em vez de subtrair. Com Flexbox, Grid fluido e unidades relativas, boa parte da adaptação acontece sozinha, e as media queries entram apenas nos pontos em que o layout realmente precisa mudar de estrutura, tema da próxima aula."
],
"code": '''<main class="pagina">
  <article class="conteudo">
    <h1>Como funciona nosso curso</h1>
    <p>Texto principal da página, legível em qualquer tela.</p>
    <a class="botao" href="#inscricao">Quero me inscrever</a>
  </article>
  <aside class="lateral">
    <h2>Próximas turmas</h2>
    <p>Turma de março com vagas abertas.</p>
  </aside>
</main>
<style>
  .pagina {
    display: grid;
    gap: 24px;
    padding: 20px;
    max-width: 1100px;
    margin: auto;
    font-family: Arial, sans-serif;
    line-height: 1.65;
  }
  .botao {
    display: inline-block;
    padding: 14px 26px;
    border-radius: 10px;
    background: #065f46;
    color: #ffffff;
    text-decoration: none;
    font-weight: bold;
  }
  .lateral { background: #ecfdf5; border-radius: 14px; padding: 20px; }
  @media (min-width: 820px) {
    .pagina { grid-template-columns: 1fr 320px; padding: 40px 20px; }
  }
</style>''',
"code_explanation": [
"Os estilos base descrevem o celular: uma coluna, respiro de 20 pixels e botão grande para o dedo, sem nenhuma media query.",
"`max-width: 1100px` com margin auto — em monitores largos, o conteúdo não estica infinitamente e as linhas de texto continuam legíveis.",
"`@media (min-width: 820px)` — a partir de 820 pixels, a grade ganha a segunda coluna de 320 pixels para a barra lateral.",
"Dentro da media query só entra o que muda; fontes, cores e botão são herdados da base móvel.",
"Visualmente, no celular a lateral aparece abaixo do texto; no desktop, ela se encaixa à direita, sem duplicar conteúdo."
],
"example2_title": "Aplicando numa página de um restaurante",
"example2_context": "O restaurante Sabor de Casa recebe a maioria das visitas pelo celular, de pessoas procurando cardápio e botão de pedir. A página precisa nascer rápida e direta no telefone e ganhar respiro e colunas no computador.",
"code2": '''<section class="cardapio">
  <h2>Cardápio do dia</h2>
  <article><h3>Feijoada completa</h3><p>Arroz, couve, laranja e farofa.</p><strong>R$ 38</strong></article>
  <article><h3>Peixe grelhado</h3><p>Legumes da estação e pirão.</p><strong>R$ 44</strong></article>
  <article><h3>Salada da casa</h3><p>Folhas, grãos e molho de ervas.</p><strong>R$ 29</strong></article>
  <a class="pedir" href="#pedido">Pedir agora</a>
</section>
<style>
  .cardapio {
    display: grid;
    gap: 16px;
    padding: 20px;
    font-family: Arial, sans-serif;
  }
  .cardapio article { border: 1px solid #e7d8c9; border-radius: 14px; padding: 18px; }
  .cardapio h3 { margin-top: 0; }
  .pedir {
    display: block;
    text-align: center;
    padding: 16px;
    border-radius: 12px;
    background: #b45309;
    color: #ffffff;
    text-decoration: none;
    font-weight: bold;
    font-size: 1.05rem;
  }
  @media (min-width: 720px) {
    .cardapio { grid-template-columns: repeat(3, 1fr); max-width: 1000px; margin: auto; }
    .cardapio h2, .pedir { grid-column: 1 / -1; }
    .pedir { justify-self: center; padding: 14px 40px; }
  }
</style>''',
"example2_explanation": "No celular, os pratos empilham em uma coluna e o botão de pedir ocupa a largura toda, fácil de tocar com o polegar. A partir de 720 pixels, os pratos viram três colunas e o botão encolhe para o centro, proporcional ao mouse. Repare que nenhum conteúdo foi escondido na versão móvel: a prioridade foi ordem e tamanho de toque, não remoção, que é a essência do mobile-first bem feito.",
"hands_on": [
"Pegue uma página sua e reduza a janela até 360 pixels, anotando tudo que quebra, aperta ou exige rolagem horizontal.",
"Reescreva a base pensando no celular: uma coluna, padding generoso, botões altos e imagens de largura total.",
"Adicione uma media query de min-width para telas médias, introduzindo duas colunas onde fizer sentido.",
"Adicione outra para telas largas, com largura máxima do contêiner e respiros maiores, declarando só o que muda.",
"Teste alvos de toque com o dedo no emulador do navegador, garantindo botões e links confortáveis.",
"Confira se nada importante ficou escondido no mobile e se a ordem de leitura continua fazendo sentido sem o layout de desktop."
],
"exercise": "Construa uma página de evento mobile-first: base em uma coluna com título, descrição, lista de informações e botão de inscrição de largura total. A partir de 800px, o conteúdo vira duas colunas, com informações na lateral e botão em tamanho natural.",
"solution_code": '''<main class="evento">
  <section class="principal">
    <h1>Feira de tecnologia do bairro</h1>
    <p>Um dia de oficinas, demonstrações e troca de experiências para todas as idades.</p>
    <a class="inscrever" href="#inscricao">Inscrever-se</a>
  </section>
  <aside class="infos">
    <h2>Informações</h2>
    <p>Sábado, das 9h às 17h</p>
    <p>Ginásio municipal</p>
    <p>Entrada gratuita</p>
  </aside>
</main>
<style>
  .evento {
    display: grid;
    gap: 24px;
    padding: 20px;
    max-width: 1080px;
    margin: auto;
    font-family: Arial, sans-serif;
    line-height: 1.65;
  }
  .inscrever {
    display: block;
    text-align: center;
    padding: 16px;
    border-radius: 12px;
    background: #1d4ed8;
    color: #ffffff;
    text-decoration: none;
    font-weight: bold;
  }
  .infos { background: #eff6ff; border-radius: 14px; padding: 20px; }
  @media (min-width: 800px) {
    .evento { grid-template-columns: 1fr 320px; padding: 44px 20px; }
    .inscrever { display: inline-block; padding: 14px 34px; }
  }
</style>''',
"solution_explanation": "A base móvel empilha tudo com botão de largura total, e a camada de telas largas só adiciona a segunda coluna e ajusta o botão. Se a lateral aparecer acima do título no celular, a ordem do HTML está errada para a prioridade móvel. O teste de aprovação é começar em 360 pixels e alargar devagar sem nenhum salto ou quebra no caminho.",
"challenge": "Transforme uma página desktop-first antiga, com media queries de max-width escondendo elementos, numa versão mobile-first equivalente e compare a quantidade de regras.",
"common_error": "Os erros clássicos são desenhar para desktop e espremer depois, esconder conteúdo importante no mobile e criar botões pequenos demais para o dedo. Outro é esquecer a meta viewport no HTML, sem a qual o celular finge ser uma tela larga e encolhe tudo. Diagnostique sempre começando o teste pela menor largura e subindo.",
"quiz": [
{"question": "O que significa mobile-first no CSS?", "answer": "Escrever a base para telas pequenas e ampliar com min-width.", "explanation": "As camadas seguintes só declaram o que muda em telas maiores."},
{"question": "Por que começar pelo restrito gera código mais enxuto?", "answer": "Porque o essencial vem primeiro e nada precisa ser desfeito depois.", "explanation": "Somar capacidades é mais limpo que subtrair enfeites."},
{"question": "Qual tamanho mínimo confortável para alvos de toque?", "answer": "Cerca de 44 pixels de altura e largura.", "explanation": "Botões menores que isso geram toques errados no celular."}
],
"summary": "Você aprendeu a filosofia mobile-first: base enxuta para a tela pequena, camadas com min-width para telas maiores e prioridade de conteúdo desde o início. Responsividade vira construção progressiva, não remendo.",
"next_bridge": "Na próxima aula, a ferramenta que executa essas camadas: media queries em profundidade, com pontos de quebra bem escolhidos."
},
{
"number": 47,
"title": "Media queries",
"objective": "Você saberá escrever media queries com min-width e max-width, combinar condições, escolher pontos de quebra pelo conteúdo e testar em várias larguras.",
"explanation": [
"Uma media query é uma condição que liga ou desliga um bloco de CSS conforme características do ambiente, principalmente a largura da janela. A sintaxe @media (min-width: 720px) { ... } significa: aplique estas regras apenas quando a largura for de pelo menos 720 pixels. Dentro do bloco vai CSS comum, com seletores normais, e as regras se somam às de fora respeitando a cascata. É o interruptor que executa as camadas do mobile-first: base para todos, acréscimos quando há espaço.",
"Min-width e max-width apontam em direções opostas. Min-width combina com mobile-first, somando layout conforme a tela cresce; max-width combina com desktop-first, removendo ou ajustando conforme a tela encolhe. Misturar os dois sem critério gera faixas sobrepostas e regras que se anulam de forma confusa. Escolha uma direção principal, de preferência min-width, e use a outra só em ajustes pontuais bem delimitados. Também é possível combinar condições com and, como largura mínima e orientação paisagem, e negar com not, embora o uso deva continuar legível.",
"O ponto de quebra ideal não vem de um aparelho específico, e sim do conteúdo: estreite a janela devagar e observe onde o layout começa a sofrer, com colunas apertadas, linhas longas demais ou menu espremido. Esse ponto, e não o nome de um celular famoso, é onde a media query deve entrar. Aparelhos mudam todo ano; o conteúdo da sua página é a referência estável. Poucos pontos bem escolhidos, geralmente dois ou três, vencem uma coleção de ajustes para cada modelo de telefone.",
"Além da largura, media queries enxergam outras características: orientation para retrato e paisagem, prefers-color-scheme para tema escuro, prefers-reduced-motion para reduzir animações e print para impressão, temas que voltam em aulas futuras. Unidades em media queries merecem atenção: usar em ou rem faz os pontos de quebra respeitarem o tamanho de fonte do usuário, um ganho de acessibilidade. E lembre da meta viewport no HTML, sem a qual o celular ignora a largura real e suas consultas nunca disparam como esperado."
],
"code": '''<nav class="menu">
  <a href="#inicio">Início</a>
  <a href="#cursos">Cursos</a>
  <a href="#sobre">Sobre</a>
  <a href="#contato">Contato</a>
</nav>
<style>
  .menu {
    display: flex;
    flex-direction: column;
    gap: 8px;
    padding: 16px;
    background: #111827;
    font-family: Arial, sans-serif;
  }
  .menu a {
    color: #ffffff;
    text-decoration: none;
    padding: 12px;
    border-radius: 8px;
    background: #1f2937;
  }
  @media (min-width: 720px) {
    .menu { flex-direction: row; align-items: center; padding: 16px 24px; }
    .menu a { background: transparent; padding: 10px 16px; }
  }
</style>''',
"code_explanation": [
"A base móvel empilha os links em coluna, cada um com área de toque generosa e fundo próprio, fácil de tocar.",
"`@media (min-width: 720px)` — a partir de 720 pixels de largura, o bloco de regras passa a valer.",
"`flex-direction: row` — o menu vira fileira horizontal, aproveitando a largura do tablet e do desktop.",
"Os links perdem o fundo de botão no desktop, onde o mouse dispensa alvos tão grandes.",
"Visualmente, o mesmo menu é lista vertical no celular e barra horizontal no computador, sem duplicar HTML."
],
"example2_title": "Aplicando numa página de uma editora",
"example2_context": "A editora Horizonte publica artigos longos. No celular, o texto ocupa a tela com fonte confortável; em telas largas, surge uma coluna lateral de notas e a fonte cresce um pouco, sem as linhas ficarem longas demais.",
"code2": '''<main class="artigo">
  <article>
    <h1>O futuro das bibliotecas</h1>
    <p>Texto longo do artigo, pensado para leitura confortável em qualquer largura de tela, com linhas nem curtas nem longas demais.</p>
    <p>Segundo parágrafo do artigo, seguindo o mesmo ritmo de leitura.</p>
  </article>
  <aside>
    <h2>Notas</h2>
    <p>Referências e leituras complementares.</p>
  </aside>
</main>
<style>
  .artigo {
    display: grid;
    gap: 24px;
    padding: 20px;
    max-width: 1120px;
    margin: auto;
    font-family: Georgia, serif;
    font-size: 1.05rem;
    line-height: 1.75;
  }
  .artigo aside { background: #fffbeb; border-radius: 12px; padding: 18px; }
  @media (min-width: 900px) {
    .artigo { grid-template-columns: minmax(0, 68ch) 300px; font-size: 1.15rem; }
  }
  @media (min-width: 900px) and (orientation: landscape) {
    .artigo aside { position: sticky; top: 24px; align-self: start; }
  }
</style>''',
"example2_explanation": "A partir de 900 pixels, o artigo ganha a coluna de notas e a largura do texto é limitada a cerca de 68 caracteres por linha, medida confortável de leitura, em vez de esticar até a borda do monitor. A segunda consulta combina largura e orientação para só fixar as notas com sticky quando há espaço vertical de sobra. No celular, nada disso pesa: uma coluna, fonte legível e notas ao final.",
"hands_on": [
"Escreva um menu em coluna e transforme-o em fileira com uma media query de min-width, testando o ponto exato da virada ao redimensionar.",
"Estreite uma página sua devagar e anote em quais larguras o layout começa a sofrer, usando esses pontos como quebra.",
"Combine duas condições com and, como largura mínima e orientação paisagem, e gire o emulador para ver o efeito.",
"Reescreva um ponto de quebra em em em vez de pixels e aumente a fonte do navegador para perceber a adaptação.",
"Remova temporariamente a meta viewport e veja o celular emulado ignorar suas consultas; restaure e compare.",
"Conte quantas media queries sua página tem e tente reduzir para dois ou três pontos realmente necessários."
],
"exercise": "Construa uma página de produto mobile-first com foto acima e informações abaixo. A partir de 760px, foto e informações ficam lado a lado em duas colunas; a partir de 1100px, a fonte do título cresce e o respiro da página aumenta. Use apenas min-width.",
"solution_code": '''<main class="produto">
  <img src="bicicleta.jpg" alt="Bicicleta urbana vermelha encostada numa parede">
  <section class="info">
    <h1>Bicicleta urbana</h1>
    <p>Quadro leve, câmbio de sete marchas e pneus antifuro para o dia a dia na cidade.</p>
    <strong>R$ 1.899</strong>
    <a class="comprar" href="#comprar">Comprar</a>
  </section>
</main>
<style>
  .produto {
    display: grid;
    gap: 20px;
    padding: 20px;
    max-width: 1140px;
    margin: auto;
    font-family: Arial, sans-serif;
    line-height: 1.65;
  }
  .produto img { width: 100%; border-radius: 16px; display: block; }
  .comprar {
    display: inline-block; margin-top: 14px; padding: 14px 30px;
    border-radius: 10px; background: #b91c1c; color: #ffffff;
    text-decoration: none; font-weight: bold;
  }
  @media (min-width: 760px) {
    .produto { grid-template-columns: 1fr 1fr; align-items: center; }
  }
  @media (min-width: 1100px) {
    .produto { padding: 48px 20px; gap: 40px; }
    .info h1 { font-size: 2.6rem; }
  }
</style>''',
"solution_explanation": "Cada camada adiciona apenas o que a largura permite: duas colunas aos 760 pixels e mais respiro e título maior aos 1100. Como tudo usa min-width, as regras se acumulam sem conflito. Se a foto e o texto não ficarem lado a lado, confira se a media query está depois da base no arquivo, para vencer na cascata com a mesma especificidade.",
"challenge": "Adapte um painel de três colunas para duas e depois uma usando dois pontos de quebra escolhidos pelo sofrimento do conteúdo, documentando cada escolha em comentário.",
"common_error": "Os erros clássicos são pontos de quebra copiados de aparelhos específicos, mistura confusa de min e max-width e esquecer a meta viewport, fazendo o celular ignorar as consultas. Outro é colocar a media query antes da base e ver a base sobrescrever o ajuste. Diagnostique redimensionando devagar e conferindo a ordem das regras no arquivo.",
"quiz": [
{"question": "O que @media (min-width: 720px) significa?", "answer": "Aplique as regras quando a largura for de pelo menos 720 pixels.", "explanation": "É a direção natural do mobile-first, somando layout ao crescer."},
{"question": "Como escolher um ponto de quebra?", "answer": "Observando onde o conteúdo começa a sofrer ao estreitar a janela.", "explanation": "O conteúdo é referência estável; modelos de aparelho mudam sempre."},
{"question": "Para que serve a meta viewport?", "answer": "Para o celular usar a largura real da tela nas media queries.", "explanation": "Sem ela, o aparelho finge uma tela larga e encolhe a página."}
],
"summary": "Você aprendeu a sintaxe das media queries, a diferença entre min e max-width, a combinar condições e a escolher pontos de quebra pelo conteúdo. As camadas do mobile-first agora têm interruptor confiável.",
"next_bridge": "Na próxima aula, imagens e vídeos responsivos: como fazer a mídia acompanhar a tela sem distorcer nem pesar."
},
{
"number": 48,
"title": "Imagens e vídeos responsivos",
"objective": "Você saberá fazer imagens e vídeos se adaptarem ao contêiner sem distorcer, reservar espaço para evitar saltos de layout e lidar com incorporações em proporção fixa.",
"explanation": [
"A regra de ouro da mídia responsiva é simples: max-width: 100% e height: auto. Com isso, a imagem nunca passa da largura do contêiner e a altura acompanha proporcionalmente, sem achatar nem esticar. Sem essa regra, uma foto de 1600 pixels estoura a tela do celular e cria rolagem horizontal, um dos defeitos mais visíveis de páginas não responsivas. Aplicar a regra globalmente a img, video e outros elementos de mídia, logo no início da folha, previne a maioria dos acidentes.",
"Reservar espaço antes de a imagem carregar evita o salto de layout, aquele empurrão no texto quando a foto finalmente aparece. Declarar width e height no HTML permite ao navegador calcular a proporção e guardar o retângulo certo, e a propriedade aspect-ratio faz o mesmo pelo CSS, como aspect-ratio: 16 / 9 para vídeos e miniaturas. Combinado com object-fit, tema da próxima aula, você controla caixas de mídia previsíveis em grades e cartões, sem depender do tamanho original de cada arquivo.",
"Vídeos incorporados, como players externos em iframe, pedem um contêiner com proporção fixa: o truque moderno é aspect-ratio: 16 / 9 no contêiner e o iframe ocupando 100% de largura e altura dele. Assim, o player encolhe e cresce com a coluna, mantendo o formato widescreen sem barras ou cortes. Para vídeos nativos, as mesmas regras de imagem valem, somadas a max-width e altura automática. Em telas pequenas, também vale repensar se o vídeo precisa carregar de imediato ou pode esperar a interação.",
"Responsivo também é desempenho: servir uma foto gigante para um celular desperdiça dados e tempo. O HTML oferece srcset e sizes para o navegador escolher o arquivo adequado à largura e à densidade da tela, assunto que você viu na trilha de HTML e que o CSS complementa controlando o tamanho de exibição. Do lado do CSS, sua parte é garantir que o espaço de exibição seja bem definido, para o navegador calcular qual arquivo baixar. Mídia bem comportada é metade da sensação de qualidade de uma página."
],
"code": '''<figure class="foto">
  <img src="parque.jpg" width="1200" height="800" alt="Parque com lago e árvores ao entardecer">
  <figcaption>Parque central ao entardecer</figcaption>
</figure>
<style>
  img, video { max-width: 100%; height: auto; }
  .foto { max-width: 760px; margin: auto; font-family: Arial, sans-serif; }
  .foto img { display: block; border-radius: 16px; }
  .foto figcaption { padding: 10px 4px; color: #4b5563; font-size: 0.95rem; }
</style>''',
"code_explanation": [
"`max-width: 100%` — a imagem nunca ultrapassa a largura do contêiner, eliminando rolagem horizontal no celular.",
"`height: auto` — a altura acompanha a largura proporcionalmente, sem achatar a foto.",
"`width` e `height` no HTML — o navegador reserva o retângulo na proporção 3:2 antes de a foto carregar, evitando salto de layout.",
"`display: block` — remove o espacinho fantasma abaixo da imagem, típico de elementos em linha.",
"Visualmente, a foto preenche a coluna até 760 pixels e encolhe suavemente em telas menores, sempre inteira e sem distorção."
],
"example2_title": "Aplicando numa página de um curso de culinária",
"example2_context": "A página da receita tem foto do prato e um vídeo incorporado com o passo a passo. No celular, o vídeo precisa encolher mantendo a proporção, e a foto não pode empurrar o texto ao carregar.",
"code2": '''<article class="receita">
  <h1>Bolo de cenoura com cobertura</h1>
  <img src="bolo.jpg" width="1200" height="675" alt="Fatia de bolo de cenoura com cobertura de chocolate">
  <div class="video">
    <iframe src="https://www.youtube.com/embed/exemplo" title="Vídeo da receita passo a passo" allowfullscreen></iframe>
  </div>
  <p>Ingredientes e modo de preparo...</p>
</article>
<style>
  .receita { max-width: 820px; margin: auto; padding: 20px; font-family: Georgia, serif; line-height: 1.7; }
  .receita img { max-width: 100%; height: auto; display: block; border-radius: 16px; }
  .video {
    aspect-ratio: 16 / 9;
    margin: 24px 0;
    border-radius: 16px;
    overflow: hidden;
    background: #111827;
  }
  .video iframe { width: 100%; height: 100%; border: 0; display: block; }
</style>''',
"example2_explanation": "A foto segue a regra de ouro e reserva espaço pela proporção declarada no HTML, então o texto nasce no lugar certo. O vídeo vive num contêiner 16:9 que encolhe com a coluna, e o iframe preenche esse retângulo inteiro, mantendo o formato de cinema em qualquer largura. No celular, a receita vira uma coluna confortável, sem rolagem lateral e sem saltos enquanto a mídia carrega.",
"hands_on": [
"Coloque uma imagem grande numa página sem nenhuma regra e reduza a janela, observando o estouro e a rolagem horizontal.",
"Aplique max-width: 100% e height: auto e confirme a imagem encolhendo proporcionalmente até caber.",
"Force uma altura fixa sem object-fit e veja a distorção; depois restaure a altura automática.",
"Recarregue a página com rede lenta simulada, com e sem width e height no HTML, e compare o salto do texto.",
"Monte um contêiner de vídeo com aspect-ratio: 16 / 9 e um iframe dentro, redimensionando para conferir a proporção mantida.",
"Teste miniaturas com aspect-ratio: 1 / 1 numa grade e veja as caixas quadradas reservadas antes das fotos chegarem."
],
"exercise": "Construa uma página de destino turístico com foto principal responsiva, legenda e vídeo incorporado em proporção 16:9. A mídia não pode gerar rolagem horizontal em 360px nem salto de layout perceptível ao carregar.",
"solution_code": '''<main class="destino">
  <h1>Chapada dos Guimarães</h1>
  <figure>
    <img src="chapada.jpg" width="1400" height="900" alt="Paredões de arenito e cachoeira ao fundo">
    <figcaption>Portão do Inferno ao amanhecer</figcaption>
  </figure>
  <div class="video">
    <iframe src="https://www.youtube.com/embed/exemplo" title="Vídeo sobre a Chapada" allowfullscreen></iframe>
  </div>
  <p>Roteiros, trilhas e melhores épocas para visitar...</p>
</main>
<style>
  .destino { max-width: 860px; margin: auto; padding: 20px; font-family: Arial, sans-serif; line-height: 1.65; }
  .destino figure { margin: 0; }
  .destino img { max-width: 100%; height: auto; display: block; border-radius: 16px; }
  .destino figcaption { padding: 10px 4px; color: #4b5563; }
  .video { aspect-ratio: 16 / 9; margin: 24px 0; border-radius: 16px; overflow: hidden; background: #111827; }
  .video iframe { width: 100%; height: 100%; border: 0; display: block; }
</style>''',
"solution_explanation": "Foto e vídeo acompanham a coluna sem estourar, e as proporções reservadas evitam que o texto pule durante o carregamento. Se aparecer rolagem horizontal, procure mídia sem max-width ou contêiner com largura fixa maior que a tela. O fundo escuro do contêiner de vídeo disfarça o instante antes de o player carregar.",
"challenge": "Monte uma grade de miniaturas quadradas com aspect-ratio e imagens de proporções diferentes, garantindo caixas uniformes antes e depois do carregamento.",
"common_error": "Os erros clássicos são imagem estourando a tela por falta de max-width, distorção por altura fixa sem object-fit e salto de layout por não reservar proporção. Outro é iframe de vídeo com largura fixa em pixels. Diagnostique testando em 360 pixels e recarregando com rede lenta nas ferramentas de desenvolvedor.",
"quiz": [
{"question": "Qual é a regra de ouro da imagem responsiva?", "answer": "max-width: 100% e height: auto.", "explanation": "A imagem cabe no contêiner e mantém a proporção original."},
{"question": "Como evitar o salto de layout ao carregar a foto?", "answer": "Declarando width e height no HTML ou aspect-ratio no CSS.", "explanation": "O navegador reserva o retângulo na proporção certa desde o início."},
{"question": "Como manter um vídeo incorporado em 16:9 responsivo?", "answer": "Contêiner com aspect-ratio: 16 / 9 e iframe ocupando 100% dele.", "explanation": "O retângulo encolhe com a coluna e o player acompanha."}
],
"summary": "Você aprendeu a regra de ouro da mídia, a reservar proporção para evitar saltos e a embutir vídeos que mantêm o formato em qualquer largura. Páginas sem rolagem horizontal e sem empurrões viraram padrão.",
"next_bridge": "Na próxima aula, object-fit e object-position: controlar como a imagem preenche a caixa sem deformar e onde fica o foco do corte."
},
{
"number": 49,
"title": "object-fit e object-position",
"objective": "Você saberá preencher caixas de tamanho fixo com imagens sem distorção usando object-fit e escolher o ponto focal do corte com object-position.",
"explanation": [
"Quando uma imagem precisa preencher uma caixa de proporção diferente da sua, como miniaturas quadradas de fotos horizontais, o navegador por padrão estica o conteúdo e distorce tudo. A propriedade object-fit resolve decidindo como o conteúdo se encaixa na caixa, de forma parecida com background-size para imagens de fundo. Ela vale para img, video e outros elementos substituídos, e só tem efeito quando a caixa tem dimensões definidas diferentes da proporção natural do arquivo.",
"Os valores principais são quatro. Cover preenche a caixa inteira cortando o excesso, sem distorcer e sem deixar sobras, e é o favorito para cartões, banners e avatares. Contain mostra a imagem inteira dentro da caixa, sem cortar nada, mas pode deixar faixas vazias nas laterais ou em cima e embaixo, ideal para logotipos e produtos que não podem ser cortados. Fill é o padrão que distorce. None mantém o tamanho natural e corta o que passar, e scale-down escolhe entre none e contain o que deixar a imagem menor.",
"Quando o cover corta, quem decide o que sobra é o object-position, que posiciona o conteúdo dentro da caixa com valores como center, top, bottom, left, right ou porcentagens. Por padrão, o corte é centrado, o que pode decapitar pessoas em fotos verticais colocadas em banners largos. Com object-position: top, o topo da foto é preservado e o corte acontece embaixo, salvando rostos. Porcentagens finas, como 50% 20%, ajustam o ponto focal com precisão quando o assunto não está no centro da imagem.",
"Na prática, object-fit destrava grades uniformes: todas as miniaturas com a mesma caixa, fotos de proporções variadas preenchendo sem deformar e sem buracos. Combinado com aspect-ratio no contêiner ou na própria imagem, você define a caixa pela proporção e deixa o corte por conta do cover. O cuidado é editorial: cortar pode remover informação importante, então para fotos de produto, documentos e logotipos, prefira contain com fundo neutro. Escolher entre cobrir e conter é decidir entre impacto visual e fidelidade total."
],
"code": '''<section class="galeria">
  <figure><img src="retrato.jpg" alt="Retrato de mulher sorrindo"></figure>
  <figure><img src="paisagem.jpg" alt="Vale verde entre montanhas"></figure>
  <figure><img src="produto.jpg" alt="Tênis vermelho de perfil"></figure>
</section>
<style>
  .galeria {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
  }
  .galeria figure { margin: 0; }
  .galeria img {
    width: 100%;
    aspect-ratio: 4 / 3;
    object-fit: cover;
    display: block;
    border-radius: 14px;
  }
</style>''',
"code_explanation": [
"`aspect-ratio: 4 / 3` — todas as miniaturas ganham a mesma caixa proporcional, independente do arquivo original.",
"`object-fit: cover` — cada foto preenche a caixa cortando o excesso, sem distorcer e sem deixar faixas vazias.",
"`width: 100%` — a imagem acompanha a coluna da grade fluida em qualquer largura de tela.",
"Um retrato vertical perde um pouco do topo e da base; uma paisagem larga perde as laterais; o centro de cada foto é preservado.",
"Visualmente, uma galeria perfeitamente alinhada, como se todas as fotos tivessem sido tiradas no mesmo formato."
],
"example2_title": "Aplicando numa página de uma clínica veterinária",
"example2_context": "A página de adoção da Clínica Bicho Solto mostra fotos de animais em cartões iguais, mas os arquivos vêm de celulares em proporções variadas e os focinhos não podem ser cortados. O logotipo da clínica, por outro lado, precisa aparecer inteiro.",
"code2": '''<section class="adocao">
  <article>
    <img class="pet" src="cachorro.jpg" alt="Cachorro caramelo olhando para a câmera">
    <h3>Thor, 2 anos</h3>
  </article>
  <article>
    <img class="pet" src="gata.jpg" alt="Gata cinza sentada na janela">
    <h3>Luna, 1 ano</h3>
  </article>
</section>
<img class="logo" src="logo-clinica.png" alt="Logotipo da Clínica Bicho Solto">
<style>
  .adocao { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; font-family: Arial, sans-serif; }
  .pet {
    width: 100%;
    aspect-ratio: 1 / 1;
    object-fit: cover;
    object-position: 50% 25%;
    display: block;
    border-radius: 16px;
  }
  .logo {
    width: 180px;
    height: 80px;
    object-fit: contain;
    background: #ffffff;
  }
</style>''',
"example2_explanation": "As fotos dos animais preenchem cartões quadrados com cover, e o object-position deslocado para cima preserva cabeças e focinhos, cortando mais da parte inferior. O logotipo usa contain para aparecer inteiro dentro da caixa, sem corte nem distorção, mesmo com proporção diferente. São os dois usos opostos lado a lado: impacto e uniformidade para fotos, fidelidade total para a marca.",
"hands_on": [
"Coloque uma foto horizontal numa caixa quadrada sem object-fit e observe a distorção do padrão fill.",
"Aplique cover e veja a caixa preencher com corte nas laterais, sem deformar o conteúdo.",
"Troque para contain e note a foto inteira com faixas vazias; pinte o fundo da caixa para enxergar as sobras.",
"Use um retrato vertical num banner largo com cover e ajuste object-position entre top, center e bottom, observando o que é cortado.",
"Refine o ponto focal com porcentagens, como 50% 20%, até o rosto ficar bem enquadrado.",
"Monte uma grade de miniaturas com aspect-ratio uniforme e fotos de proporções variadas, conferindo o alinhamento final."
],
"exercise": "Crie cartões de equipe com fotos quadradas usando cover e ponto focal no topo, e uma faixa de logotipos de parceiros com contain em caixas iguais. Nenhuma imagem pode distorcer e nenhum rosto pode ser cortado.",
"solution_code": '''<section class="equipe">
  <figure><img src="pessoa1.jpg" alt="Retrato de Carla"><figcaption>Carla · Direção</figcaption></figure>
  <figure><img src="pessoa2.jpg" alt="Retrato de Diego"><figcaption>Diego · Design</figcaption></figure>
  <figure><img src="pessoa3.jpg" alt="Retrato de Elisa"><figcaption>Elisa · Suporte</figcaption></figure>
</section>
<section class="parceiros">
  <img src="parceiro1.png" alt="Logotipo do parceiro um">
  <img src="parceiro2.png" alt="Logotipo do parceiro dois">
  <img src="parceiro3.png" alt="Logotipo do parceiro três">
</section>
<style>
  .equipe { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; font-family: Arial, sans-serif; }
  .equipe figure { margin: 0; text-align: center; }
  .equipe img {
    width: 100%; aspect-ratio: 1 / 1; object-fit: cover; object-position: top;
    display: block; border-radius: 16px;
  }
  .parceiros { display: flex; gap: 24px; align-items: center; margin-top: 28px; }
  .parceiros img { width: 140px; height: 64px; object-fit: contain; }
</style>''',
"solution_explanation": "As fotos da equipe preenchem quadrados com cover ancorado no topo, preservando os rostos, enquanto os logotipos aparecem inteiros com contain em caixas uniformes. Se algum rosto for cortado, ajuste o object-position para porcentagens mais altas; se um logotipo ficar pequeno demais, a caixa está desproporcional ao arquivo e vale rever suas dimensões.",
"challenge": "Faça um banner largo com foto vertical de pessoa, usando cover e object-position preciso para manter o rosto visível em telas largas e estreitas.",
"common_error": "Os erros clássicos são esquecer de definir a caixa e estranhar o object-fit sem efeito, cortar rostos com o corte centrado padrão e usar cover em logotipos, amputando a marca. Diagnostique conferindo largura, altura ou aspect-ratio da caixa e olhando o ponto focal de cada foto cortada.",
"quiz": [
{"question": "Qual a diferença entre cover e contain?", "answer": "Cover preenche cortando o excesso; contain mostra tudo, podendo deixar sobras.", "explanation": "Cover prioriza preenchimento; contain, fidelidade total."},
{"question": "Para que serve object-position?", "answer": "Para escolher o ponto focal preservado quando há corte.", "explanation": "Top preserva o topo da foto; porcentagens refinam o enquadramento."},
{"question": "Quando object-fit não tem efeito?", "answer": "Quando a caixa não tem dimensões definidas diferentes da proporção natural.", "explanation": "Sem caixa definida, a imagem usa o próprio tamanho e nada é cortado."}
],
"summary": "Você aprendeu a preencher caixas sem distorção com cover, a preservar conteúdo inteiro com contain e a controlar o corte com object-position. Grades uniformes e banners bem enquadrados ficaram simples.",
"next_bridge": "Para fechar o bloco, a próxima aula traz vida à interface: pseudo-classes de estado hover, focus e active."
},
{
"number": 50,
"title": "Pseudo-classes de estado: hover, focus e active",
"objective": "Você saberá reagir à interação com hover, focus, focus-visible e active, criando estados claros para links e botões sem prejudicar quem usa toque ou teclado.",
"explanation": [
"Pseudo-classes de estado aplicam estilos quando o elemento está numa situação específica de interação. O hover vale enquanto o ponteiro está sobre o elemento, e é o feedback clássico de que algo é clicável: mudar cor, sublinhar, elevar um cartão. Em telas de toque, porém, não há ponteiro pairando, e o hover pode grudar após o toque ou simplesmente não existir. Por isso, nenhuma informação essencial pode depender só do hover; ele é tempero visual, nunca o único caminho para um conteúdo ou ação.",
"O focus vale quando o elemento está selecionado para receber entrada, seja por clique, toque ou tecla Tab, e é a base do foco visível que você estudou com outline. A variação focus-visible é mais esperta: o navegador a aplica quando o foco precisa ser mostrado, tipicamente na navegação por teclado, e não após um clique de mouse num botão. Isso permite anéis de foco fortes para quem usa teclado sem poluir a experiência de quem clica, resolvendo a antiga desculpa para apagar o outline. Na prática moderna, estilize focus-visible com capricho e mantenha um focus básico como rede de segurança.",
"O active vale no instante em que o elemento está sendo acionado, com o botão do mouse pressionado ou a tecla Enter segurada, e dura uma fração de segundo. Ele comunica que o clique foi registrado: o botão afunda, escurece ou encolhe levemente. Combinado com o deslocamento relativo e a sombra que você já conhece, o active cria a sensação física de pressionar. A ordem das regras importa: para links, a sequência link, visited, hover e active precisa ser respeitada para os estados não se anularem, o famoso mnemônico em inglês que todo desenvolvedor já decorou.",
"Estados bem desenhados formam um sistema: repouso, hover, foco, ativo e, quando aplicável, desabilitado, cada um reconhecível sem depender só de cor. Transições suaves entre estados, assunto de aulas futuras, deixam a mudança elegante em vez de brusca. Também vale estender o hover ao contêiner, como destacar o cartão inteiro quando o mouse passa sobre qualquer parte dele, e usar focus-within para reagir quando qualquer filho recebe foco. Interação clara é usabilidade: a pessoa sempre sabe onde está, o que pode clicar e se o clique funcionou."
],
"code": '''<nav class="acoes">
  <a class="botao principal" href="#comecar">Começar agora</a>
  <a class="botao" href="#saber">Saber mais</a>
</nav>
<style>
  .acoes { display: flex; gap: 14px; font-family: Arial, sans-serif; }
  .botao {
    padding: 13px 26px;
    border: 2px solid #065f46;
    border-radius: 10px;
    color: #065f46;
    text-decoration: none;
    font-weight: bold;
    transition: background 0.2s ease, color 0.2s ease, transform 0.1s ease;
  }
  .botao:hover { background: #ecfdf5; }
  .botao:focus-visible {
    outline: 3px solid #f59e0b;
    outline-offset: 3px;
  }
  .botao:active { transform: translateY(2px); }
  .principal { background: #065f46; color: #ffffff; }
  .principal:hover { background: #047857; color: #ffffff; }
</style>''',
"code_explanation": [
"`.botao:hover` — ao passar o mouse, o fundo claro aparece, sinalizando que o botão responde à presença do ponteiro.",
"`.botao:focus-visible` — anel âmbar espesso só quando o foco precisa ser visível, como na navegação por Tab.",
"`.botao:active` — no instante do clique, o botão desce dois pixels, simulando o pressionar físico.",
"`transition` — suaviza as mudanças de cor e posição entre estados, sem saltos bruscos.",
"O botão principal inverte as cores em repouso e escurece no hover, mantendo hierarquia clara entre as duas ações."
],
"example2_title": "Aplicando numa página de uma loja de plantas",
"example2_context": "A loja Verde Vivo tem cartões de plantas clicáveis por inteiro. O cartão deve se elevar no hover, mostrar foco claro quando o link interno é alcançado pelo teclado e afundar levemente no clique.",
"code2": '''<article class="planta">
  <img src="jiboia.jpg" alt="Vaso de jiboia com folhas verdes">
  <h3><a href="#jiboia">Jiboia</a></h3>
  <p>Planta resistente para ambientes internos.</p>
  <strong>R$ 39</strong>
</article>
<style>
  .planta {
    width: 260px;
    padding: 18px;
    border: 1px solid #d1fae5;
    border-radius: 16px;
    font-family: Arial, sans-serif;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
  }
  .planta img { width: 100%; aspect-ratio: 4 / 3; object-fit: cover; border-radius: 12px; display: block; }
  .planta a { color: #065f46; text-decoration: none; }
  .planta:hover {
    transform: translateY(-4px);
    box-shadow: 0 14px 28px rgba(6, 95, 70, 0.18);
  }
  .planta:focus-within {
    outline: 3px solid #065f46;
    outline-offset: 3px;
  }
  .planta:active { transform: translateY(-1px); }
</style>''',
"example2_explanation": "O hover eleva o cartão inteiro com sombra, mesmo que o mouse esteja sobre a foto ou o preço, porque o estado está no contêiner. O focus-within desenha o anel ao redor do cartão quando o link do título recebe foco pelo teclado, deixando claro qual planta está selecionada. No clique, o active reduz a elevação, como se o cartão fosse pressionado de volta. Mouse, teclado e toque recebem feedback coerente do mesmo componente.",
"hands_on": [
"Crie um botão e estilize hover, focus-visible e active com mudanças bem distintas, testando cada estado com mouse e teclado.",
"Navegue com Tab até o botão e confirme o anel de foco; depois clique com o mouse e note a diferença do focus-visible.",
"Simule o toque no emulador e observe como o hover se comporta, garantindo que nada essencial dependa dele.",
"Faça um cartão inteiro reagir ao hover com elevação e sombra, e ao foco interno com focus-within.",
"Teste a ordem das regras de link colocando active antes de hover e veja o estado de clique ser anulado; depois corrija a ordem.",
"Adicione transições suaves entre estados e compare com a troca instantânea, ajustando durações curtas e discretas."
],
"exercise": "Construa um menu de navegação e um botão de ação com estados completos: repouso, hover, focus-visible com anel contrastante e active com sensação de pressionar. Nenhuma informação pode depender só do hover e o foco de teclado deve ser inconfundível.",
"solution_code": '''<nav class="menu">
  <a href="#inicio">Início</a>
  <a href="#planos">Planos</a>
  <a href="#contato">Contato</a>
  <a class="acao" href="#assinar">Assinar</a>
</nav>
<style>
  .menu { display: flex; gap: 10px; align-items: center; font-family: Arial, sans-serif; }
  .menu a {
    padding: 11px 18px;
    border-radius: 9px;
    color: #1f2937;
    text-decoration: none;
    font-weight: bold;
    transition: background 0.18s ease, transform 0.1s ease;
  }
  .menu a:hover { background: #e5e7eb; }
  .menu a:focus-visible { outline: 3px solid #2563eb; outline-offset: 2px; }
  .menu a:active { transform: translateY(1px); background: #d1d5db; }
  .menu .acao { background: #2563eb; color: #ffffff; margin-left: auto; }
  .menu .acao:hover { background: #1d4ed8; }
  .menu .acao:active { background: #1e40af; }
</style>''',
"solution_explanation": "Cada estado tem sinal próprio: fundo no hover, anel azul no foco de teclado e afundamento com escurecimento no active, sem depender apenas de cor. A ordem das regras preserva o active por último entre os estados de ponteiro. Se o anel não aparecer com Tab, confira se o focus-visible está declarado e se nenhum outline none antigo o está anulando.",
"challenge": "Crie um cartão de produto em que hover revela um botão de ação, mas o mesmo botão também aparece com focus-within, garantindo acesso completo pelo teclado e pelo toque.",
"common_error": "Os erros clássicos são esconder ações só no hover, invisíveis no toque e no teclado, apagar o foco sem substituto e declarar active antes de hover, anulando o estado de clique. Diagnostique testando o componente de três formas: mouse, Tab até o fim e emulador de toque, sem aceitar que funcione só num deles.",
"quiz": [
{"question": "Qual a diferença entre focus e focus-visible?", "answer": "Focus vale sempre que o elemento está focado; focus-visible, quando o navegador julga necessário mostrar o foco, como no teclado.", "explanation": "Isso permite anéis fortes para teclado sem poluir o clique de mouse."},
{"question": "Por que nada essencial pode depender só do hover?", "answer": "Porque telas de toque não têm ponteiro pairando.", "explanation": "Ações escondidas no hover ficam inacessíveis no celular e no teclado."},
{"question": "O que o estado active comunica?", "answer": "Que o clique ou tecla está sendo acionado naquele instante.", "explanation": "Um afundamento ou escurecimento rápido confirma o registro da ação."}
],
"summary": "Você aprendeu os estados de interação hover, focus, focus-visible e active, a ordem correta das regras e o uso de focus-within em componentes. Feedback claro para mouse, teclado e toque fecha este bloco do curso.",
"next_bridge": "Na próxima aula, pseudo-classes estruturais como nth-child, para estilizar itens pela posição na lista, como zebrar tabelas e destacar o primeiro elemento."
},
]
