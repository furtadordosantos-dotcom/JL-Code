LESSONS = [
{
"number": 76,
"title": "Botões e seus estados",
"objective": "Ao final desta aula, você saberá construir um sistema de botões reutilizável com variantes primária, secundária e de perigo, tamanhos diferentes e todos os estados de interação. Também aprenderá a manter foco visível, área de toque confortável e aparência coerente entre button e link estilizado como botão.",
"explanation": [
"Um botão profissional não é apenas um retângulo colorido: ele comunica que pode ser acionado, reage ao ponteiro e ao teclado e continua legível quando está desabilitado ou ocupado. Por isso, em vez de estilizar cada botão isoladamente, criamos uma classe base, como .btn, responsável por estrutura, espaçamento, tipografia, borda e transição, e classes modificadoras, como .btn--primario, responsáveis apenas pela identidade visual. Essa separação evita repetição e permite combinar, por exemplo, um botão primário grande ou um botão de perigo pequeno sem escrever regras novas para cada combinação.",
"Os estados contam a história da interação. O estado normal define a aparência de repouso; :hover responde à passagem do mouse e não deve ser a única forma de revelar informação, porque telas de toque não têm essa passagem; :active mostra o instante do clique, muitas vezes com um leve deslocamento ou escurecimento; e :focus-visible desenha o contorno quando a navegação é feita pelo teclado, sem poluir o clique do mouse. Já :disabled indica que a ação está indisponível naquele momento, reduzindo o contraste de forma controlada e trocando o cursor, mas sem apagar o texto a ponto de ninguém conseguir ler o rótulo.",
"Dimensionar bem faz parte da usabilidade. Um padding generoso, como 0.75rem na vertical e 1.25rem na horizontal, cria área clicável próxima dos 44 pixels recomendados para toque, enquanto line-height: 1 impede que fontes diferentes mudem a altura do componente. Usar display: inline-flex com align-items: center e gap permite alinhar um ícone e o texto sem margens improvisadas. A borda deve existir mesmo no botão primário, ainda que transparente, para que a variante secundária, que tem borda visível, não fique alguns pixels maior e desalinhe uma fileira de ações.",
"Por fim, pense no botão como parte de um sistema: cores vêm de variáveis, o raio de canto é o mesmo dos cartões e campos, e a transição anima apenas propriedades baratas, como background-color, transform e box-shadow. Evite remover o outline sem oferecer substituto e evite depender só da cor para diferenciar perigo de ação principal; o rótulo precisa dizer a verdade, como Excluir conta, e não apenas Confirmar. Quando esses cuidados viram padrão, qualquer tela nova nasce consistente e o aluno passa a pensar como quem constrói interfaces de verdade, e não páginas soltas.",
],
"code": """.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  padding: 0.75rem 1.25rem;
  border: 2px solid transparent;
  border-radius: 0.625rem;
  font: inherit;
  font-weight: 600;
  line-height: 1;
  text-decoration: none;
  cursor: pointer;
  transition: background-color 160ms ease, transform 160ms ease, box-shadow 160ms ease;
}
.btn--primario { background: #6d28d9; color: #fff; }
.btn--primario:hover { background: #5b21b6; }
.btn--secundario { background: #fff; color: #4c1d95; border-color: #c4b5fd; }
.btn--secundario:hover { background: #ede9fe; }
.btn--perigo { background: #b91c1c; color: #fff; }
.btn--perigo:hover { background: #991b1b; }
.btn:active { transform: translateY(1px); }
.btn:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
.btn:disabled { opacity: 0.55; cursor: not-allowed; transform: none; }
.btn--pequeno { padding: 0.5rem 0.875rem; font-size: 0.875rem; }
.btn--grande { padding: 1rem 1.75rem; font-size: 1.125rem; }""",
"code_explanation": [
"`display: inline-flex` — coloca ícone e texto lado a lado, centralizados, sem que o botão ocupe a largura toda como um bloco.",
"`border: 2px solid transparent` — reserva o espaço da borda em todas as variantes, evitando diferença de tamanho entre primário e secundário.",
"`font: inherit` — faz o elemento button herdar a fonte da página, corrigindo o comportamento padrão dos navegadores.",
"`.btn--primario:hover` — escurece apenas a variante principal na passagem do mouse, sem afetar as demais.",
"`.btn:focus-visible` — desenha contorno âmbar bem visível para quem navega com a tecla Tab.",
"`.btn:disabled` — reduz a opacidade, troca o cursor e cancela o deslocamento do clique enquanto a ação estiver indisponível.",
],
"example2_title": "Aplicando numa tela de assinatura de um aplicativo de música",
"example2_context": "Uma tela de planos precisa de três ações: assinar o plano premium, continuar no gratuito e cancelar a assinatura atual. As três usam a mesma base, mudando apenas a variante, para o usuário comparar sem confusão visual.",
"code2": """<div class="acoes-plano">
  <button class="btn btn--primario btn--grande" type="button">Assinar premium</button>
  <a class="btn btn--secundario" href="#gratuito">Continuar grátis</a>
  <button class="btn btn--perigo btn--pequeno" type="button" disabled>
    Cancelar assinatura
  </button>
</div>

<style>
.acoes-plano {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.75rem;
}
</style>""",
"example2_explanation": "Repare que o link Continuar grátis recebe as mesmas classes do botão, porque visualmente ele é uma ação equivalente, embora navegue para outra seção. O cancelar aparece menor e desabilitado, comunicando menor prioridade e indisponibilidade temporária, por exemplo enquanto um pagamento está sendo processado. Como todas as variantes compartilham a base, alinhamento, raio de canto e foco permanecem idênticos.",
"hands_on": [
"Crie botoes.html com um button primário, um secundário, um de perigo e um link com as classes da aula, ligando uma folha estilos.css.",
"Aplique a classe base e confira no navegador se os quatro elementos têm a mesma altura e o mesmo raio de canto.",
"Passe o mouse sobre cada variante e anote qual propriedade muda no hover; depois clique e segure para observar o translateY do estado ativo.",
"Pressione Tab repetidamente e verifique se o contorno âmbar aparece em cada ação focável, inclusive no link.",
"Adicione o atributo disabled ao botão de perigo e tente clicar e focar nele, observando cursor e opacidade.",
"Troque o padding do tamanho grande para 1.25rem 2rem, recarregue e avalie se a hierarquia entre as ações ficou mais clara ou exagerada.",
],
"exercise": "Construa uma barra de ações de um editor de texto com os botões Salvar (primário), Pré-visualizar (secundário) e Apagar rascunho (perigo, pequeno). Todos devem ter hover, foco visível e estado ativo; o botão Salvar deve aparecer desabilitado. A barra deve usar flex com espaçamento e quebra de linha em telas estreitas.",
"solution_code": """<div class="barra-acoes">
  <button class="btn btn--primario" type="button" disabled>Salvar</button>
  <button class="btn btn--secundario" type="button">Pré-visualizar</button>
  <button class="btn btn--perigo btn--pequeno" type="button">Apagar rascunho</button>
</div>

<style>
.barra-acoes { display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center; }
</style>""",
"solution_explanation": "A solução reaproveita integralmente o sistema da aula: só muda o agrupamento. Salvar desabilitado comunica que ainda não há alterações para gravar, Pré-visualizar mantém presença sem competir com a ação principal e Apagar rascunho, menor e vermelho, sinaliza risco sem dominar a barra. O critério de acerto é visual e de teclado: alturas coerentes, foco visível ao tabular e quebra elegante ao estreitar a janela.",
"challenge": "Adicione uma variante .btn--fantasma, sem fundo nem borda, que ganhe fundo suave no hover, e um estado de carregamento .btn--carregando com um círculo girando feito com border e animation, mantendo o texto legível e o botão desabilitado durante o carregamento.",
"common_error": "O erro clássico é escrever outline: none para deixar o botão mais bonito e esquecer o substituto, deixando quem usa teclado completamente perdido. Outro erro frequente é estilizar só o hover e ignorar foco e estado desabilitado. Diagnóstico: navegue pela página só com Tab; se você não souber onde está o foco, corrija com :focus-visible e outline-offset antes de qualquer outro ajuste estético.",
"quiz": [
{"question": "Por que a classe base reserva uma borda transparente mesmo no botão primário?", "answer": "Para todas as variantes terem exatamente o mesmo tamanho.", "explanation": "Sem isso, o botão secundário com borda visível ficaria maior e desalinharia a fileira de ações."},
{"question": "Qual pseudo-classe mostra o foco apenas na navegação por teclado?", "answer": ":focus-visible.", "explanation": "Ela evita o contorno no clique do mouse, mas mantém a indicação essencial para quem usa Tab."},
{"question": "Por que não devemos depender só do :hover para revelar ações importantes?", "answer": "Porque telas de toque não têm passagem de mouse.", "explanation": "Em celulares e tablets o primeiro toque já é o clique, então a informação precisa estar visível no estado normal."},
],
"summary": "Você construiu um sistema de botões com classe base, variantes de cor e tamanho e estados de hover, ativo, foco visível e desabilitado. Aprendeu que área de toque, borda reservada e rótulos honestos fazem parte do componente tanto quanto a cor. Esse padrão será reaproveitado em cartões, heróis, lojas e projetos finais.",
"next_bridge": "Com as ações dominadas, a próxima aula monta o componente que mais aparece em sites reais: o cartão, combinando imagem, texto, preço e justamente os botões que você acabou de criar.",
},
{
"number": 77,
"title": "Componente de cartão (card)",
"objective": "Ao final desta aula, você saberá construir um cartão completo e reutilizável, com imagem, categoria, título, descrição, preço e ação, usando Flexbox em coluna para alinhar o rodapé. Também aprenderá a dar profundidade com sombra, tratar imagens com object-fit e criar variações sem duplicar código.",
"explanation": [
"O cartão é a unidade visual mais repetida da web: cursos, produtos, notícias, imóveis e perfis são, no fundo, cartões com conteúdos diferentes. Um bom cartão tem estrutura previsível — mídia no topo, corpo com textos e rodapé com ação — e essa previsibilidade é o que permite exibi-lo em grade, com dezenas de itens alinhados. A técnica central é transformar o cartão em um contêiner flexível em coluna, de modo que o corpo cresça e empurre o rodapé para a base; assim, mesmo que um título ocupe duas linhas e outro apenas uma, os botões de todos os cartões ficam na mesma altura.",
"A imagem merece tratamento próprio. Em vez de deixar cada foto com sua proporção natural e deformar a grade, fixamos uma proporção com aspect-ratio: 16 / 9 e usamos object-fit: cover, que recorta as sobras sem distorcer. O contêiner da mídia pode ainda receber overflow: hidden e o mesmo raio de canto do cartão, para a foto não vazar pelos cantos arredondados. Um leve zoom da imagem no hover, com transform: scale(1.05) e transição, dá vida ao componente, desde que respeite quem prefere movimento reduzido.",
"Profundidade se constrói com camadas discretas: fundo branco ou de superfície, borda fina de um pixel em tom neutro e sombra suave e difusa, maior no hover acompanhada de uma pequena elevação com translateY(-4px). Sombras muito escuras ou deslocadas denunciam amadorismo; o segredo é sombra grande, clara e borrada. O espaçamento interno segue uma escala consistente, como 1.25rem no corpo, e a hierarquia tipográfica separa categoria pequena em caixa alta, título forte, descrição em tom secundário e preço em destaque.",
"Por fim, um cartão profissional prevê variações e estados: selo de desconto posicionado sobre a imagem, cartão inteiro clicável com cuidado para não aninhar links, versão horizontal para listas e estado de esqueleto enquanto carrega, que você verá em aula própria. Também é importante limitar a descrição com line-clamp quando os textos vêm de um banco de dados e podem ser longos demais. Dominar esse componente significa dominar metade dos layouts comerciais, porque grades de cartões sustentam vitrines, blogs e painéis inteiros.",
],
"code": """.cartao {
  display: flex;
  flex-direction: column;
  background: #fff;
  border: 1px solid #e5e7eb;
  border-radius: 1rem;
  overflow: hidden;
  box-shadow: 0 2px 8px rgb(15 23 42 / 0.06);
  transition: transform 200ms ease, box-shadow 200ms ease;
}
.cartao:hover {
  transform: translateY(-4px);
  box-shadow: 0 16px 32px rgb(15 23 42 / 0.12);
}
.cartao__midia { aspect-ratio: 16 / 9; overflow: hidden; }
.cartao__midia img {
  width: 100%; height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 300ms ease;
}
.cartao:hover .cartao__midia img { transform: scale(1.05); }
.cartao__corpo {
  display: flex; flex-direction: column; gap: 0.5rem;
  padding: 1.25rem; flex: 1;
}
.cartao__categoria {
  font-size: 0.75rem; font-weight: 700;
  letter-spacing: 0.08em; text-transform: uppercase; color: #6d28d9;
}
.cartao__titulo { font-size: 1.25rem; line-height: 1.3; margin: 0; }
.cartao__texto { color: #475569; margin: 0; }
.cartao__rodape {
  display: flex; align-items: center; justify-content: space-between;
  gap: 1rem; margin-top: auto; padding-top: 0.75rem;
}
.cartao__preco { font-size: 1.375rem; font-weight: 800; }""",
"code_explanation": [
"`.cartao { display: flex; flex-direction: column }` — empilha mídia, corpo e rodapé e prepara o alinhamento vertical dos cartões vizinhos.",
"`overflow: hidden` no cartão — recorta a imagem nos cantos arredondados, sem precisar arredondar a foto separadamente.",
"`aspect-ratio: 16 / 9` com `object-fit: cover` — todas as imagens ocupam a mesma proporção, recortadas sem distorção.",
"`.cartao:hover` — eleva o cartão em 4 pixels e aprofunda a sombra, sinalizando que ele é interativo.",
"`flex: 1` no corpo e `margin-top: auto` no rodapé — o espaço sobrando fica no meio e os preços e botões alinham na base.",
"`.cartao__categoria` — caixa alta, letras espaçadas e cor de destaque criam o rótulo visual acima do título.",
],
"example2_title": "Aplicando numa vitrine de cursos de confeitaria",
"example2_context": "Uma escola de confeitaria exibe cursos em grade; cada cartão traz foto do bolo, nível, nome do curso, descrição curta, preço e botão de matrícula. Um dos cursos está em promoção e ganha um selo sobre a imagem.",
"code2": """<article class="cartao">
  <div class="cartao__midia">
    <img src="bolo-red-velvet.jpg" alt="Fatia de bolo red velvet com cobertura branca">
    <span class="cartao__selo">-30%</span>
  </div>
  <div class="cartao__corpo">
    <span class="cartao__categoria">Intermediário</span>
    <h3 class="cartao__titulo">Bolos festivos sem mistério</h3>
    <p class="cartao__texto">Massas fofinhas, recheios firmes e montagem
    profissional em seis aulas práticas.</p>
    <div class="cartao__rodape">
      <span class="cartao__preco">R$ 97</span>
      <a class="btn btn--primario btn--pequeno" href="#matricula">Matricular</a>
    </div>
  </div>
</article>

<style>
.cartao__midia { position: relative; }
.cartao__selo {
  position: absolute; top: 0.75rem; left: 0.75rem;
  background: #b91c1c; color: #fff;
  font-weight: 700; font-size: 0.8125rem;
  padding: 0.25rem 0.625rem; border-radius: 999px;
}
</style>""",
"example2_explanation": "O selo de desconto usa posicionamento absoluto dentro da mídia, que vira referência com position: relative; assim ele flutua sobre a foto sem empurrar o texto. O botão reaproveita o sistema da aula anterior, mostrando como componentes se compõem. Se vários cartões forem colocados numa grade, o rodapé alinhado garante preços e botões na mesma linha, mesmo com descrições de tamanhos diferentes.",
"hands_on": [
"Crie cartao.html com três cartões de cursos usando a estrutura completa: mídia, categoria, título, texto, preço e botão.",
"Coloque os três numa grade simples com grid-template-columns: repeat(3, 1fr) e gap de 1.5rem, e observe o alinhamento dos rodapés.",
"Encurte a descrição de um cartão e alongue a de outro; confirme que os botões continuam alinhados graças ao margin-top: auto.",
"Troque uma imagem por outra bem vertical e verifique o recorte do object-fit: cover sem distorção.",
"Passe o mouse e observe elevação, sombra e zoom da imagem; depois reduza a sombra do hover pela metade e compare a sensação.",
"Adicione o selo de desconto a um cartão e mude sua posição para o canto superior direito alterando left para right.",
],
"exercise": "Monte um cartão de imóvel para uma imobiliária: foto, selo Novo, bairro como categoria, título com o tipo do imóvel, descrição com quartos e metragem, preço do aluguel e botão Agendar visita. O cartão deve ter hover com elevação e imagem em proporção 4/3.",
"solution_code": """<article class="cartao cartao--imovel">
  <div class="cartao__midia">
    <img src="apartamento.jpg" alt="Sala iluminada de apartamento com varanda">
    <span class="cartao__selo">Novo</span>
  </div>
  <div class="cartao__corpo">
    <span class="cartao__categoria">Pinheiros · São Paulo</span>
    <h3 class="cartao__titulo">Apartamento com varanda gourmet</h3>
    <p class="cartao__texto">3 quartos, 2 banheiros e 98 m² a duas quadras do metrô.</p>
    <div class="cartao__rodape">
      <span class="cartao__preco">R$ 4.200/mês</span>
      <a class="btn btn--primario btn--pequeno" href="#visita">Agendar visita</a>
    </div>
  </div>
</article>

<style>
.cartao--imovel .cartao__midia { aspect-ratio: 4 / 3; }
.cartao--imovel .cartao__selo { background: #047857; }
</style>""",
"solution_explanation": "A variação muda só o que é específico do contexto: proporção da foto e cor do selo, reaproveitando toda a estrutura. Isso é o sinal de um componente bem desenhado — o HTML continua o mesmo e o CSS novo cabe em duas regras. Confira se o selo não cobre parte importante da foto e se o preço com /mês continua legível ao lado do botão em telas estreitas.",
"challenge": "Crie a variação horizontal .cartao--horizontal, em que a imagem ocupa 40% da largura à esquerda e o corpo fica à direita, usando flex-direction: row e ajustando a mídia para preencher a altura. Depois faça ela voltar ao formato vertical abaixo de 560 pixels com uma media query.",
"common_error": "O erro mais comum é esquecer o overflow: hidden e ver a imagem quadrada vazando pelos cantos arredondados, ou definir altura fixa em pixels para o cartão inteiro, o que corta textos longos. Diagnóstico: aumente o título para três linhas; se algo vazar ou ficar cortado, o problema é altura rígida. A correção é deixar o conteúdo mandar na altura e usar flex com margin-top: auto para o alinhamento.",
"quiz": [
{"question": "Qual combinação alinha os rodapés de cartões com textos de tamanhos diferentes?", "answer": "Cartão em flex column, corpo com flex: 1 e rodapé com margin-top: auto.", "explanation": "O espaço extra é absorvido pelo corpo, empurrando preço e botão para a base de todos os cartões."},
{"question": "Para que serve object-fit: cover na imagem do cartão?", "answer": "Preencher a área da mídia recortando as sobras, sem distorcer a foto.", "explanation": "Junto do aspect-ratio, garante proporção uniforme mesmo com imagens originais diferentes."},
{"question": "Por que o selo de desconto exige position: relative na mídia?", "answer": "Para o selo absoluto se posicionar em relação à mídia, e não à página.", "explanation": "Sem um ancestral posicionado, o selo iria para o canto do documento ou de outro contêiner distante."},
],
"summary": "Você construiu um cartão completo com mídia proporcional, hierarquia tipográfica, sombra em camadas e rodapé sempre alinhado pelo Flexbox em coluna. Viu também selo sobre a imagem e variações econômicas que reaproveitam a estrutura. Esse componente será a peça central da vitrine de produtos e dos projetos finais.",
"next_bridge": "Cartões resolvem listas visuais, mas dados tabulares pedem outra estrutura. A próxima aula mostra como tornar tabelas legíveis e responsivas sem quebrar o layout no celular.",
},
{
"number": 78,
"title": "Tabelas responsivas",
"objective": "Ao final desta aula, você saberá estilizar tabelas de dados com cabeçalho destacado, linhas zebradas e alinhamento numérico, e torná-las responsivas com rolagem horizontal controlada e cabeçalho fixo. Também aprenderá quando transformar linhas em cartões empilhados no celular.",
"explanation": [
"Tabelas continuam insubstituíveis quando o usuário precisa comparar valores em linhas e colunas: preços de planos, extratos, horários, notas. O problema é que uma tabela larga não cabe numa tela de 360 pixels, e as soluções erradas — encolher a fonte até ficar ilegível ou deixar a página inteira rolar de lado — punem quem lê. A solução profissional mais simples e robusta é envolver a tabela num contêiner com overflow-x: auto: a página permanece firme e só a tabela desliza horizontalmente dentro da sua caixa, com uma sombra ou gradiente indicando que há mais conteúdo.",
"A estilização básica pede alguns cuidados: border-collapse: collapse elimina bordas duplicadas entre células; th e td recebem padding generoso para respiro; o cabeçalho ganha fundo contrastante e texto em caixa alta pequena; e as linhas pares recebem um fundo levemente diferente, o famoso zebrado, que ajuda o olho a atravessar a linha sem se perder. Números devem ser alinhados à direita e, idealmente, usar font-variant-numeric: tabular-nums, para que os algarismos tenham a mesma largura e as casas decimais fiquem alinhadas como numa planilha.",
"Quando a tabela é longa, o cabeçalho precisa acompanhar a leitura. Com position: sticky e top: 0 aplicado às células do thead, os títulos das colunas ficam grudados no topo da área de rolagem, e o usuário nunca esquece o que cada coluna significa. Esse truque funciona tanto na rolagem da página quanto dentro de um contêiner com altura máxima e overflow-y: auto. É importante dar fundo sólido ao cabeçalho fixo, senão as linhas que passam por baixo aparecem através dele e viram uma bagunça visual.",
"Em telas muito estreitas, outra estratégia é transformar cada linha num cartão empilhado, escondendo o cabeçalho e rotulando cada célula com um pseudo-elemento que lê o atributo data-rotulo. Essa abordagem funciona bem para poucos registros, como uma lista de pedidos, mas perde a capacidade de comparação entre linhas e exige duplicar os rótulos no HTML. A escolha depende do uso: comparar valores pede rolagem horizontal; consultar um registro por vez pede cartões. Saber decidir entre as duas é o que separa uma tabela responsiva de verdade de um improviso.",
],
"code": """.tabela-rolavel {
  overflow-x: auto;
  border: 1px solid #e5e7eb;
  border-radius: 0.75rem;
}
.tabela {
  width: 100%;
  border-collapse: collapse;
  font-variant-numeric: tabular-nums;
  min-width: 560px;
}
.tabela caption {
  text-align: left;
  font-weight: 700;
  padding: 1rem;
}
.tabela th, .tabela td {
  padding: 0.75rem 1rem;
  text-align: left;
  border-bottom: 1px solid #e5e7eb;
  white-space: nowrap;
}
.tabela thead th {
  background: #4c1d95;
  color: #fff;
  font-size: 0.8125rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  position: sticky;
  top: 0;
}
.tabela tbody tr:nth-child(even) { background: #f5f3ff; }
.tabela tbody tr:hover { background: #ede9fe; }
.tabela .numero { text-align: right; }""",
"code_explanation": [
"`.tabela-rolavel { overflow-x: auto }` — cria a área de rolagem só da tabela, protegendo o restante da página.",
"`min-width: 560px` na tabela — garante que as colunas não espremam; abaixo disso, quem aparece é a rolagem horizontal.",
"`border-collapse: collapse` — funde as bordas vizinhas numa linha única e limpa.",
"`font-variant-numeric: tabular-nums` — algarismos com largura igual, alinhando valores como numa planilha.",
"`.tabela thead th { position: sticky; top: 0 }` — cabeçalho gruda no topo durante a rolagem vertical.",
"`tbody tr:nth-child(even)` — o zebrado que guia o olho ao longo das linhas pares.",
],
"example2_title": "Aplicando no extrato de uma conta digital",
"example2_context": "Um aplicativo financeiro mostra o extrato do mês com data, descrição, categoria e valor. No celular, a tabela desliza de lado; os valores positivos e negativos ganham cores próprias, sem depender só da cor graças ao sinal.",
"code2": """<div class="tabela-rolavel">
  <table class="tabela tabela--extrato">
    <caption>Extrato de dezembro</caption>
    <thead>
      <tr><th>Data</th><th>Descrição</th><th>Categoria</th><th class="numero">Valor</th></tr>
    </thead>
    <tbody>
      <tr><td>02/12</td><td>Salário</td><td>Renda</td><td class="numero positivo">+ R$ 5.400,00</td></tr>
      <tr><td>03/12</td><td>Supermercado</td><td>Alimentação</td><td class="numero negativo">- R$ 612,35</td></tr>
      <tr><td>05/12</td><td>Internet fibra</td><td>Moradia</td><td class="numero negativo">- R$ 119,90</td></tr>
    </tbody>
  </table>
</div>

<style>
.tabela--extrato .positivo { color: #047857; font-weight: 700; }
.tabela--extrato .negativo { color: #b91c1c; }
</style>""",
"example2_explanation": "Os valores ficam alinhados à direita com algarismos tabulares, então vírgulas e centavos formam uma coluna visual perfeita. Verde e vermelho reforçam o sentido, mas o sinal de mais e menos garante a leitura para quem não distingue as cores. O caption nomeia a tabela para leitores de tela e também aparece como título visual discreto acima do cabeçalho.",
"hands_on": [
"Crie tabela.html com uma tabela de planos contendo plano, preço, usuários e suporte, envolvida pelo contêiner rolável.",
"Aplique o CSS da aula e confira zebrado, cabeçalho roxo e alinhamento dos preços à direita.",
"Estreite a janela até 360 pixels e verifique que só a tabela rola de lado, sem empurrar o restante da página.",
"Duplique as linhas até passar de 20 registros, limite a altura do contêiner com max-height e overflow-y: auto e role para ver o cabeçalho fixo.",
"Remova o fundo sólido do thead e role novamente para entender por que ele é indispensável no cabeçalho grudado.",
"Troque white-space: nowrap por normal nas células e observe como descrições longas passam a quebrar em várias linhas.",
],
"exercise": "Estilize uma tabela de horários de uma academia com colunas Horário, Aula, Professor e Vagas. Exigências: contêiner com rolagem horizontal, cabeçalho fixo ao rolar, zebrado, hover nas linhas e coluna Vagas alinhada ao centro, com destaque vermelho quando restarem menos de 5 vagas.",
"solution_code": """<div class="tabela-rolavel tabela-rolavel--alta">
  <table class="tabela">
    <caption>Grade de aulas de segunda-feira</caption>
    <thead>
      <tr><th>Horário</th><th>Aula</th><th>Professor</th><th class="centro">Vagas</th></tr>
    </thead>
    <tbody>
      <tr><td>06:00</td><td>Musculação livre</td><td>Equipe</td><td class="centro">18</td></tr>
      <tr><td>07:30</td><td>Spinning</td><td>Marina</td><td class="centro poucas">3</td></tr>
      <tr><td>12:15</td><td>Pilates</td><td>Rafael</td><td class="centro">9</td></tr>
    </tbody>
  </table>
</div>

<style>
.tabela-rolavel--alta { max-height: 320px; overflow-y: auto; }
.tabela .centro { text-align: center; }
.tabela .poucas { color: #b91c1c; font-weight: 800; }
</style>""",
"solution_explanation": "A solução reutiliza a base da aula e adiciona apenas o contêiner alto com rolagem vertical, o alinhamento central e o alerta de poucas vagas. Como o cabeçalho já era sticky, ele permanece visível dentro da caixa rolável. O critério de acerto: em 360 pixels a página não rola de lado, o cabeçalho não some ao descer a lista e o número 3 se destaca sem precisar de explicação extra.",
"challenge": "Implemente a versão em cartões para telas abaixo de 560 pixels: cada linha vira um bloco com borda, o thead some visualmente e cada célula mostra seu rótulo usando td::before com content: attr(data-rotulo). Lembre de manter o cabeçalho acessível a leitores de tela em vez de usar display: none puro.",
"common_error": "O erro mais comum é colocar overflow-x: auto direto na tabela ou esquecer o contêiner, fazendo a página inteira ganhar rolagem horizontal e quebrar todos os outros componentes. Outro deslize é usar display: block na tabela para tentar controlar a largura, o que destrói a semântica e o alinhamento das colunas. Diagnóstico: se o corpo da página desliza de lado no celular, falta o contêiner rolável ao redor da tabela.",
"quiz": [
{"question": "Por que a rolagem horizontal fica num contêiner ao redor da tabela?", "answer": "Para só a tabela deslizar, sem empurrar o restante da página.", "explanation": "A tabela mantém suas colunas legíveis e o layout ao redor permanece firme no celular."},
{"question": "O que font-variant-numeric: tabular-nums faz pelos valores?", "answer": "Dá a todos os algarismos a mesma largura.", "explanation": "Assim casas decimais e centavos alinham verticalmente, facilitando a comparação."},
{"question": "Quando a transformação em cartões empilhados é melhor que a rolagem?", "answer": "Quando o usuário consulta um registro por vez, sem comparar linhas.", "explanation": "Para comparar valores entre registros, a estrutura de colunas com rolagem continua superior."},
],
"summary": "Você estilizou tabelas com zebrado, cabeçalho destacado, números tabulares alinhados e cabeçalho fixo com sticky. A responsividade veio do contêiner com overflow-x: auto e da largura mínima, e você conheceu a alternativa de cartões empilhados para consultas individuais. Tabelas assim sustentam extratos, grades e painéis administrativos.",
"next_bridge": "Dados organizados, agora é a vez da estrutura que aparece em todas as páginas: a navegação. A próxima aula constrói um menu que funciona no desktop e se recolhe com elegância no celular.",
},
{
"number": 79,
"title": "Navegação responsiva",
"objective": "Ao final desta aula, você saberá construir um cabeçalho com logo, menu e ação principal que se adapta do desktop ao celular, usando Flexbox, media queries e o padrão de menu recolhível com checkbox ou details. Também aprenderá a indicar a página atual e a manter o foco visível nos links.",
"explanation": [
"A navegação é o componente que o visitante procura primeiro e o que mais denuncia um site malfeito quando quebra no celular. A estrutura clássica reúne três zonas: a marca à esquerda, os links principais no meio ou à direita e uma ação de destaque, como Entrar ou Começar agora. Com Flexbox, justify-content: space-between separa as zonas e align-items: center mantém tudo na mesma linha de base visual. O cabeçalho costuma ser sticky no topo, com fundo sólido e sombra leve ao rolar, para a navegação estar sempre a um toque de distância.",
"No desktop, os links vivem numa lista horizontal com espaçamento generoso e área clicável confortável, criada com padding nos próprios links e não só no texto. O link da página atual recebe destaque visual — cor, peso ou sublinhado deslocado — e o atributo aria-current='page' no HTML, para que leitores de tela anunciem onde a pessoa está. Um sublinhado animado no hover, feito com pseudo-elemento que cresce de 0 a 100% da largura, dá acabamento profissional sem custo de desempenho.",
"Quando a tela estreita, os links não cabem mais e precisam se recolher atrás de um botão de menu, o famoso hambúrguer. Sem JavaScript, duas técnicas puras funcionam: o checkbox oculto que, marcado, revela o painel com o seletor de irmão, e o elemento details com summary estilizado. O checkbox oferece mais controle de animação; o details é semanticamente mais honesto e já traz comportamento de abrir e fechar. Em ambos os casos, o painel móvel costuma ser uma coluna em largura total, com links grandes e fáceis de tocar, posicionada abaixo do cabeçalho.",
"Detalhes que separam o amador do profissional: o botão de menu precisa de rótulo acessível, como aria-label='Abrir menu', porque o ícone de três traços não diz nada a um leitor de tela; o foco do teclado deve percorrer os links em ordem lógica e permanecer visível; e o menu aberto não pode empurrar o conteúdo de forma brusca nem ficar atrás de outros elementos, o que pede atenção ao z-index. Por fim, teste sempre nos dois extremos: um monitor largo, onde o cabeçalho não deve se espalhar demais graças a um contêiner com largura máxima, e um celular estreito, onde nada pode vazar para fora da tela.",
],
"code": """.cabecalho {
  position: sticky;
  top: 0;
  z-index: 50;
  background: #fff;
  border-bottom: 1px solid #e5e7eb;
}
.cabecalho__interno {
  max-width: 72rem;
  margin-inline: auto;
  padding: 0.875rem 1.25rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1.5rem;
}
.marca { font-size: 1.375rem; font-weight: 800; color: #1e1b4b; text-decoration: none; }
.menu { display: flex; gap: 0.5rem; list-style: none; margin: 0; padding: 0; }
.menu a {
  position: relative;
  padding: 0.5rem 0.75rem;
  color: #334155;
  text-decoration: none;
  font-weight: 500;
  border-radius: 0.5rem;
}
.menu a::after {
  content: "";
  position: absolute;
  left: 0.75rem; right: 0.75rem; bottom: 0.25rem;
  height: 2px;
  background: #6d28d9;
  transform: scaleX(0);
  transform-origin: left;
  transition: transform 180ms ease;
}
.menu a:hover::after, .menu a[aria-current="page"]::after { transform: scaleX(1); }
.menu a[aria-current="page"] { color: #4c1d95; font-weight: 700; }
.menu a:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
.botao-menu { display: none; }

@media (max-width: 720px) {
  .botao-menu {
    display: inline-flex;
    padding: 0.625rem 0.875rem;
    border: 1px solid #cbd5e1;
    border-radius: 0.5rem;
    background: #fff;
    font: inherit;
    cursor: pointer;
  }
  .menu {
    position: absolute;
    top: 100%; left: 0; right: 0;
    flex-direction: column;
    background: #fff;
    padding: 0.75rem 1.25rem 1.25rem;
    border-bottom: 1px solid #e5e7eb;
    box-shadow: 0 16px 24px rgb(15 23 42 / 0.08);
    display: none;
  }
  .menu a { padding: 0.875rem 0.75rem; font-size: 1.0625rem; }
  .cabecalho.menu-aberto .menu { display: flex; }
}""",
"code_explanation": [
"`.cabecalho { position: sticky; top: 0; z-index: 50 }` — o cabeçalho gruda no topo e fica acima do conteúdo que rola por baixo.",
"`.cabecalho__interno` com `max-width` e `margin-inline: auto` — centraliza o conteúdo e impede que ele se espalhe em monitores largos.",
"`.menu a::after` com `transform: scaleX(0)` — cria o sublinhado invisível que cresce no hover e na página atual.",
"`.menu a[aria-current=\"page\"]` — estiliza o link da página atual pelo próprio atributo de acessibilidade, sem classe extra.",
"`@media (max-width: 720px)` — abaixo desse ponto o botão de menu aparece e a lista vira painel vertical oculto.",
"`.cabecalho.menu-aberto .menu { display: flex }` — uma classe no cabeçalho revela o painel; quem alterna a classe pode ser um clique simples ou o padrão checkbox.",
],
"example2_title": "Aplicando no site de uma clínica odontológica",
"example2_context": "A clínica precisa de logo, links para tratamentos, equipe e convênios, e um botão de agendamento sempre visível. No celular, os links se recolhem, mas o botão Agendar continua no cabeçalho, porque é a ação que gera receita.",
"code2": """<header class="cabecalho">
  <div class="cabecalho__interno">
    <a class="marca" href="#">Sorriso Vivo</a>
    <nav aria-label="Navegação principal">
      <ul class="menu">
        <li><a href="#tratamentos" aria-current="page">Tratamentos</a></li>
        <li><a href="#equipe">Equipe</a></li>
        <li><a href="#convenios">Convênios</a></li>
      </ul>
    </nav>
    <a class="btn btn--primario btn--pequeno" href="#agendar">Agendar</a>
    <button class="botao-menu" type="button" aria-label="Abrir menu">☰</button>
  </div>
</header>

<style>
@media (max-width: 720px) {
  .cabecalho__interno { gap: 0.75rem; }
  .marca { margin-right: auto; }
}
</style>""",
"example2_explanation": "O margin-right: auto na marca empurra botão de agendamento e hambúrguer para a direita no celular, mantendo a ação principal sempre visível mesmo com o menu fechado. O nav recebe aria-label porque páginas podem ter várias navegações, e o botão do menu ganha rótulo textual já que o símbolo ☰ não é anunciado de forma confiável. A estrutura reaproveita o CSS da aula sem alterações no desktop.",
"hands_on": [
"Crie navegacao.html com o cabeçalho completo: marca, quatro links, botão de ação e botão de menu.",
"Aplique o CSS e confira no desktop o sublinhado animado ao passar o mouse sobre cada link.",
"Marque um link com aria-current='page' e verifique o destaque permanente dele em relação aos demais.",
"Estreite a janela abaixo de 720 pixels e confirme que os links somem, o hambúrguer aparece e nada vaza da tela.",
"Adicione manualmente a classe menu-aberto ao cabeçalho no inspetor e observe o painel vertical surgindo abaixo da barra.",
"Role a página com conteúdo longo e confirme que o cabeçalho grudado não cobre o título da seção ao usar âncoras, ajustando scroll-margin-top se necessário.",
],
"exercise": "Construa a navegação de uma livraria com marca, links Catálogo, Lançamentos, Clube de leitura e Sobre, mais o botão Minha conta. No celular, os links devem virar painel vertical e o botão Minha conta deve permanecer visível. Indique Catálogo como página atual.",
"solution_code": """<header class="cabecalho">
  <div class="cabecalho__interno">
    <a class="marca" href="#">Página Virada</a>
    <nav aria-label="Navegação principal">
      <ul class="menu">
        <li><a href="#catalogo" aria-current="page">Catálogo</a></li>
        <li><a href="#lancamentos">Lançamentos</a></li>
        <li><a href="#clube">Clube de leitura</a></li>
        <li><a href="#sobre">Sobre</a></li>
      </ul>
    </nav>
    <a class="btn btn--secundario btn--pequeno" href="#conta">Minha conta</a>
    <button class="botao-menu" type="button" aria-label="Abrir menu">☰</button>
  </div>
</header>

<style>
@media (max-width: 720px) {
  .marca { margin-right: auto; }
  .cabecalho__interno { gap: 0.75rem; }
}
</style>""",
"solution_explanation": "A solução reaproveita o sistema inteiro e só ajusta o comportamento móvel: marca empurrando os demais itens para a direita e espaçamento menor. O critério de acerto é testar em três larguras — celular, tablet e monitor — garantindo que links, botão de conta e hambúrguer nunca se sobreponham e que a página atual continue identificável em todas elas.",
"challenge": "Implemente a abertura do menu sem JavaScript usando um checkbox oculto e o seletor de irmão geral, animando o painel com max-height ou transform. Depois compare com a versão usando details e summary e anote qual se comporta melhor com o teclado.",
"common_error": "O erro mais comum é esconder o menu no celular com display: none e esquecer de oferecer qualquer forma de abri-lo, deixando o site sem navegação no aparelho onde a maioria acessa. Outro deslize é o painel aberto ficar atrás do conteúdo por falta de z-index no cabeçalho. Diagnóstico: reduza a janela a 360 pixels e tente chegar a todas as páginas só com o que está visível e com a tecla Tab.",
"quiz": [
{"question": "Para que serve aria-current='page' no link do menu?", "answer": "Indicar a leitores de tela qual é a página atual.", "explanation": "E de quebra serve como gancho de estilo, dispensando uma classe separada para o destaque visual."},
{"question": "Por que o padding fica no link, e não no item da lista?", "answer": "Para a área clicável crescer junto com o espaçamento visual.", "explanation": "Padding no li cria respiro que não responde ao clique nem ao toque, frustrando o usuário."},
{"question": "Qual o papel do z-index no cabeçalho sticky?", "answer": "Garantir que ele e o painel do menu fiquem acima do conteúdo rolado.", "explanation": "Sem isso, cartões e imagens podem passar por cima do menu aberto durante a rolagem."},
],
"summary": "Você construiu um cabeçalho sticky com marca, menu horizontal com sublinhado animado, página atual destacada e painel recolhível no celular. Aprendeu a manter a ação principal visível, rotular o botão de menu e cuidar de foco e camadas. Essa navegação será a moldura de praticamente todos os layouts seguintes.",
"next_bridge": "Com a navegação pronta, a próxima aula cuida da primeira impressão da página: a seção hero, com título forte, chamada para ação e imagem ou gradiente de fundo.",
},
{
"number": 80,
"title": "Componente: seção hero",
"objective": "Ao final desta aula, você saberá construir uma seção hero completa, com título de impacto, subtítulo, dois botões de ação e prova social, em versões com gradiente, imagem de fundo e duas colunas. Também aprenderá a controlar altura, contraste e leitura em qualquer tela.",
"explanation": [
"A seção hero é o palco de abertura da página: em poucos segundos ela precisa dizer o que é aquilo, para quem serve e qual é o próximo passo. A receita clássica combina um rótulo curto de categoria, um título grande e direto, um parágrafo de apoio de duas ou três linhas, um botão primário com a ação principal e um secundário para quem ainda quer explorar. Abaixo, uma faixa de prova social — número de alunos, avaliação média, logotipos de clientes — reduz a desconfiança antes mesmo da rolagem. Cada elemento tem função; hero bonito sem mensagem clara é apenas enfeite caro.",
"O layout mais versátil usa duas colunas no desktop, texto de um lado e imagem ou ilustração do outro, empilhando no celular com o texto primeiro. Com Grid, grid-template-columns: 1.1fr 0.9fr dá um pouco mais de respiro ao texto, e align-items: center equilibra as alturas. A largura do parágrafo deve ser limitada com max-width em ch, cerca de 55 caracteres por linha, porque linhas longas demais cansam a leitura justamente no trecho mais importante da página. O título usa tipografia fluida com clamp, crescendo com a tela sem saltos bruscos.",
"Quando o fundo é imagem ou gradiente, o contraste vira o ponto crítico. Texto branco sobre foto clara some, então aplicamos uma camada de escurecimento com linear-gradient sobre a imagem ou um fundo sólido de cor profunda com detalhes decorativos em gradiente radial. A técnica de empilhar fundos — background-image com gradiente e url juntos — permite escurecer só o lado do texto, preservando a foto do outro lado. Nunca confie que a imagem escolhida hoje será a mesma amanhã; a camada de proteção garante leitura com qualquer foto.",
"Altura também é decisão de design: min-height em unidades de viewport, como 80svh, cria presença sem esconder todo o restante da página, e o padding vertical generoso separa o hero da navegação e da seção seguinte. Evite 100vh fixo com conteúdo maior que a tela, que corta botões em celulares baixos. Por fim, o hero deve nascer responsivo: título que não estoura, botões que quebram para a linha de baixo e imagem que não empurra a ação principal para fora da primeira dobra. Testar em 360 pixels de largura faz parte da entrega, não é etapa opcional.",
],
"code": """.hero {
  background:
    radial-gradient(60rem 30rem at 85% -10%, rgb(167 139 250 / 0.35), transparent 60%),
    linear-gradient(135deg, #2e1065, #4c1d95 55%, #6d28d9);
  color: #fff;
}
.hero__interno {
  max-width: 72rem;
  margin-inline: auto;
  padding: clamp(3rem, 8vw, 6rem) 1.25rem;
  display: grid;
  grid-template-columns: 1.1fr 0.9fr;
  gap: clamp(2rem, 5vw, 4rem);
  align-items: center;
}
.hero__rotulo {
  display: inline-block;
  padding: 0.375rem 0.875rem;
  border: 1px solid rgb(255 255 255 / 0.4);
  border-radius: 999px;
  font-size: 0.8125rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
}
.hero__titulo {
  font-size: clamp(2.25rem, 5.5vw, 3.75rem);
  line-height: 1.05;
  letter-spacing: -0.02em;
  margin: 1.25rem 0 1rem;
}
.hero__texto {
  font-size: 1.1875rem;
  line-height: 1.6;
  color: #ede9fe;
  max-width: 34rem;
  margin: 0 0 2rem;
}
.hero__acoes { display: flex; flex-wrap: wrap; gap: 0.875rem; }
.hero__prova { display: flex; gap: 2rem; margin-top: 2.5rem; flex-wrap: wrap; }
.hero__prova strong { display: block; font-size: 1.5rem; }
.hero__prova span { color: #ddd6fe; font-size: 0.9375rem; }
.hero__imagem { width: 100%; border-radius: 1.25rem; display: block; }

@media (max-width: 820px) {
  .hero__interno { grid-template-columns: 1fr; }
}""",
"code_explanation": [
"`background` com dois gradientes — o radial cria um brilho decorativo no canto e o linear forma a base roxa profunda.",
"`padding: clamp(3rem, 8vw, 6rem)` — o respiro vertical cresce com a tela, sem media queries extras.",
"`grid-template-columns: 1.1fr 0.9fr` — texto um pouco mais largo que a imagem, com alinhamento central vertical.",
"`.hero__titulo` com `clamp` e `letter-spacing` negativo — título grande e compacto, típico de páginas de produto.",
"`.hero__texto { max-width: 34rem }` — limita a linha de leitura do parágrafo de apoio.",
"`.hero__prova strong` em bloco — número grande sobre o rótulo, formando as estatísticas de confiança.",
],
"example2_title": "Aplicando na página de um curso de inglês para viagens",
"example2_context": "A escola quer matrículas para um curso intensivo de inglês voltado a quem vai viajar. O hero promete resultado concreto, mostra preço de entrada no botão e traz avaliação dos alunos como prova social.",
"code2": """<section class="hero">
  <div class="hero__interno">
    <div>
      <span class="hero__rotulo">Turmas de janeiro abertas</span>
      <h1 class="hero__titulo">Inglês para viajar sem travar no aeroporto</h1>
      <p class="hero__texto">Em 8 semanas você aprende as frases e a confiança
      para hotel, restaurante, transporte e imprevistos, com aulas ao vivo
      e prática diária de 15 minutos.</p>
      <div class="hero__acoes">
        <a class="btn btn--primario btn--grande" href="#matricula">Começar por R$ 49/mês</a>
        <a class="btn btn--secundario btn--grande" href="#programa">Ver o programa</a>
      </div>
      <div class="hero__prova">
        <div><strong>4,9/5</strong><span>avaliação dos alunos</span></div>
        <div><strong>+12 mil</strong><span>viajantes formados</span></div>
        <div><strong>7 dias</strong><span>de garantia total</span></div>
      </div>
    </div>
    <img class="hero__imagem" src="viajante.jpg"
         alt="Viajante sorrindo ao conversar no balcão de um hotel">
  </div>
</section>""",
"example2_explanation": "O título promete o resultado, não o método, e o botão já traz o preço para filtrar curiosos e reduzir surpresa na página de pagamento. As três estatísticas atacam objeções diferentes: qualidade, quantidade de alunos e risco zero com a garantia. No celular, o Grid empilha e a imagem vai para baixo dos botões, mantendo a ação principal na primeira dobra.",
"hands_on": [
"Crie hero.html com a estrutura completa: rótulo, título, texto, dois botões, prova social e imagem.",
"Aplique o CSS da aula e observe o gradiente duplo e o alinhamento das duas colunas no desktop.",
"Reduza a janela aos poucos e note o título encolhendo de forma contínua graças ao clamp, sem saltos.",
"Abaixo de 820 pixels, confirme o empilhamento com texto e botões antes da imagem.",
"Troque o fundo por uma foto com camada de escurecimento em linear-gradient e teste a leitura do texto branco.",
"Aumente o título para o dobro de palavras e verifique se o layout continua equilibrado ou pede ajuste de tamanho.",
],
"exercise": "Monte o hero de um aplicativo de controle financeiro pessoal: rótulo, título com promessa clara, parágrafo de apoio, botão primário Baixar grátis, botão secundário Ver demonstração, três estatísticas e imagem do aplicativo. Fundo em gradiente escuro e empilhamento no celular são obrigatórios.",
"solution_code": """<section class="hero">
  <div class="hero__interno">
    <div>
      <span class="hero__rotulo">Novo · Pix automático</span>
      <h1 class="hero__titulo">Seu dinheiro organizado em 5 minutos por semana</h1>
      <p class="hero__texto">Categorize gastos, acompanhe metas e receba alertas
      antes de estourar o orçamento, direto do celular.</p>
      <div class="hero__acoes">
        <a class="btn btn--primario btn--grande" href="#baixar">Baixar grátis</a>
        <a class="btn btn--secundario btn--grande" href="#demo">Ver demonstração</a>
      </div>
      <div class="hero__prova">
        <div><strong>4,8/5</strong><span>nas lojas de aplicativos</span></div>
        <div><strong>800 mil</strong><span>usuários ativos</span></div>
        <div><strong>R$ 0</strong><span>no plano essencial</span></div>
      </div>
    </div>
    <img class="hero__imagem" src="app-financas.jpg"
         alt="Tela do aplicativo mostrando gráfico de gastos do mês">
  </div>
</section>""",
"solution_explanation": "A estrutura é a mesma da aula, provando que um bom hero é um molde reutilizável: muda a promessa, mudam as provas, o esqueleto permanece. O título quantifica o esforço, cinco minutos por semana, o que torna a promessa crível. Confira se o botão secundário continua legível sobre o gradiente e se as estatísticas não quebram de forma feia em telas intermediárias.",
"challenge": "Crie a variação centralizada .hero--centro, com texto alinhado ao centro, botões centralizados e imagem larga abaixo em largura total com sombra profunda. Depois adicione um fundo decorativo de grade sutil usando dois linear-gradients repetidos com background-size.",
"common_error": "O erro mais comum é fixar height: 100vh e ver os botões cortados em celulares com barra de endereço ou telas baixas. Outro deslize é título gigante com palavra longa estourando a largura no mobile. Diagnóstico: teste em 360 por 640 pixels; se a ação principal não estiver visível sem rolar, reduza título e espaçamentos, troque altura fixa por min-height e deixe o conteúdo mandar no tamanho final.",
"quiz": [
{"question": "Qual é a função da prova social dentro do hero?", "answer": "Reduzir a desconfiança antes da primeira rolagem.", "explanation": "Avaliações, números de clientes e garantias respondem objeções logo na abertura da página."},
{"question": "Por que limitar a largura do parágrafo de apoio com max-width?", "answer": "Para manter linhas de leitura confortáveis.", "explanation": "Linhas longas demais cansam o olho justamente no texto que precisa convencer."},
{"question": "Como garantir leitura de texto branco sobre foto de fundo?", "answer": "Com uma camada de escurecimento em gradiente sobre a imagem.", "explanation": "A camada protege o contraste mesmo se a foto for trocada por outra mais clara."},
],
"summary": "Você construiu um hero completo com rótulo, título fluido, texto de apoio limitado, duas ações e prova social, em grade de duas colunas que empilha no celular. Aprendeu a usar gradientes em camadas, controlar contraste sobre imagens e evitar alturas rígidas. É a seção que abre landing pages, portfólios e lojas dos próximos projetos.",
"next_bridge": "Depois da abertura, a página precisa mostrar o que vende. A próxima aula monta a vitrine de produtos, combinando grade fluida, cartões e filtros visuais.",
},
{
"number": 81,
"title": "Componente: vitrine de produtos",
"objective": "Ao final desta aula, você saberá montar uma vitrine de produtos completa, com grade fluida que se adapta sem media queries, cartões com preço antigo e novo, selos, avaliação em estrelas e barra de filtros. Também aprenderá a manter alinhamento e ritmo visual com dezenas de itens.",
"explanation": [
"A vitrine é onde a loja ganha ou perde a venda: dezenas de produtos disputando atenção precisam de ordem visual absoluta. A ferramenta central é a grade fluida com repeat(auto-fill, minmax(240px, 1fr)), que cria quantas colunas couberem e estica cada uma para preencher a linha, sem você escrever media query para cada largura. A diferença entre auto-fill e auto-fit aparece na última linha incompleta: o auto-fit colapsa colunas vazias e estica os itens restantes, o que pode deixar dois produtos gigantes; na vitrine, auto-fill costuma manter o tamanho consistente dos cartões.",
"Cada produto reaproveita o cartão da aula 77, com acréscimos comerciais: preço antigo riscado ao lado do preço atual, valor da parcela em texto menor, selo de desconto ou de novidade sobre a foto e avaliação em estrelas com a quantidade de opiniões. A hierarquia precisa ser instantânea — foto, nome, avaliação, preço, botão — porque o olho varre a grade em zigue-zague procurando padrões. Se cada cartão organizar as informações numa ordem diferente, a comparação fica impossível e o visitante desiste.",
"A barra acima da grade organiza a exploração: contagem de resultados, botões de categoria em formato de pílula com estado ativo destacado e um seletor de ordenação. Esses controles são apenas visuais nesta etapa, mas já devem nascer com estados de hover e foco, porque depois o JavaScript vai ligá-los de verdade. Também vale prever o estado vazio, quando nenhum produto corresponde ao filtro, com mensagem amigável e botão para limpar a busca, em vez de uma página em branco que parece erro.",
"Por fim, a vitrine precisa de ritmo: espaçamento uniforme entre cartões, títulos com altura controlada para não desalinhar preços, imagens na mesma proporção e botão sempre na base do cartão. Em telas grandes, limitar a largura do contêiner evita linhas com oito produtos espremidos; em telas pequenas, duas colunas compactas ou uma coluna confortável dependem do tipo de produto. Produtos com muita informação pedem uma coluna; itens simples, como camisetas, funcionam bem em duas. Essa decisão é de conteúdo, não de gosto.",
],
"code": """.vitrine { max-width: 72rem; margin-inline: auto; padding: 2rem 1.25rem; }
.vitrine__cabecalho {
  display: flex; flex-wrap: wrap; align-items: center;
  justify-content: space-between; gap: 1rem; margin-bottom: 1.5rem;
}
.filtros { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.filtro {
  padding: 0.5rem 1rem;
  border: 1px solid #cbd5e1;
  border-radius: 999px;
  background: #fff;
  font: inherit; font-weight: 600;
  cursor: pointer;
}
.filtro:hover { border-color: #6d28d9; color: #4c1d95; }
.filtro--ativo { background: #4c1d95; border-color: #4c1d95; color: #fff; }
.vitrine__grade {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(240px, 1fr));
  gap: 1.5rem;
}
.produto__avaliacao { color: #f59e0b; font-size: 0.9375rem; letter-spacing: 0.1em; }
.produto__avaliacao span { color: #64748b; letter-spacing: normal; }
.produto__precos { display: flex; align-items: baseline; gap: 0.625rem; flex-wrap: wrap; }
.produto__preco-antigo { color: #94a3b8; text-decoration: line-through; }
.produto__parcela { color: #475569; font-size: 0.875rem; }""",
"code_explanation": [
"`repeat(auto-fill, minmax(240px, 1fr))` — cria colunas de no mínimo 240 pixels e distribui a sobra igualmente, sem media queries.",
"`.vitrine__cabecalho` com `justify-content: space-between` — título e contagem de um lado, filtros e ordenação do outro.",
"`.filtro` em formato de pílula — borda arredondada total comunica opção selecionável, como nas lojas reais.",
"`.filtro--ativo` — fundo roxo cheio marca a categoria escolhida, sem depender só de uma mudança sutil de cor.",
"`.produto__preco-antigo` riscado e apagado — o contraste com o preço atual conta a história do desconto.",
"`.produto__avaliacao` âmbar com a contagem em cinza — estrelas chamam atenção, o número de opiniões dá credibilidade.",
],
"example2_title": "Aplicando numa loja de plantas para apartamento",
"example2_context": "Uma loja de plantas vende espécies para interiores e precisa mostrar foto, nível de cuidado, avaliação, preço com desconto e parcela. A barra de filtros separa por ambiente: sala, varanda e banheiro.",
"code2": """<section class="vitrine">
  <div class="vitrine__cabecalho">
    <h2>Plantas para apartamento <small>(48 produtos)</small></h2>
    <div class="filtros">
      <button class="filtro filtro--ativo" type="button">Todas</button>
      <button class="filtro" type="button">Sala</button>
      <button class="filtro" type="button">Varanda</button>
      <button class="filtro" type="button">Banheiro</button>
    </div>
  </div>
  <div class="vitrine__grade">
    <article class="cartao">
      <div class="cartao__midia">
        <img src="jiboia.jpg" alt="Jiboia em vaso de cerâmica sobre prateleira">
        <span class="cartao__selo">-25%</span>
      </div>
      <div class="cartao__corpo">
        <span class="cartao__categoria">Cuidado fácil</span>
        <h3 class="cartao__titulo">Jiboia em vaso de cerâmica</h3>
        <p class="produto__avaliacao">★★★★★ <span>(312)</span></p>
        <div class="cartao__rodape">
          <div>
            <div class="produto__precos">
              <span class="produto__preco-antigo">R$ 79</span>
              <span class="cartao__preco">R$ 59</span>
            </div>
            <span class="produto__parcela">ou 2x de R$ 29,50 sem juros</span>
          </div>
          <button class="btn btn--primario btn--pequeno" type="button">Comprar</button>
        </div>
      </div>
    </article>
  </div>
</section>""",
"example2_explanation": "O cartão de produto é o mesmo componente da aula 77, enriquecido com avaliação, preços e parcela; nada foi reinventado. A contagem de produtos ao lado do título situa o visitante, e o filtro ativo em roxo cheio mostra onde ele está. Duplicando o article, a grade fluida reorganiza as colunas sozinha conforme a largura da tela.",
"hands_on": [
"Crie vitrine.html com a barra de filtros e pelo menos oito cartões de produto duplicados com nomes e preços variados.",
"Aplique a grade fluida e arraste a largura da janela observando as colunas nascerem e sumirem sem media queries.",
"Troque auto-fill por auto-fit, deixe só dois produtos na última linha e compare o comportamento dos dois modos.",
"Altere o mínimo da coluna de 240px para 180px e depois para 300px, avaliando qual combina com produtos simples e com produtos detalhados.",
"Marque um filtro como ativo e navegue pelos filtros com Tab para conferir o foco visível.",
"Estreite até 360 pixels e decida, pelo conteúdo, se uma coluna confortável funciona melhor que duas espremidas.",
],
"exercise": "Monte a vitrine de uma papelaria com filtros Papelaria, Escrita e Organização, seis produtos com foto, avaliação, preço antigo e novo em pelo menos dois deles, parcela e botão Comprar. A grade deve ser fluida e os rodapés dos cartões, alinhados.",
"solution_code": """<section class="vitrine">
  <div class="vitrine__cabecalho">
    <h2>Papelaria criativa <small>(6 produtos)</small></h2>
    <div class="filtros">
      <button class="filtro filtro--ativo" type="button">Todos</button>
      <button class="filtro" type="button">Papelaria</button>
      <button class="filtro" type="button">Escrita</button>
      <button class="filtro" type="button">Organização</button>
    </div>
  </div>
  <div class="vitrine__grade">
    <article class="cartao">
      <div class="cartao__midia">
        <img src="caderno.jpg" alt="Caderno pontilhado de capa amarela">
        <span class="cartao__selo">-20%</span>
      </div>
      <div class="cartao__corpo">
        <span class="cartao__categoria">Papelaria</span>
        <h3 class="cartao__titulo">Caderno pontilhado A5</h3>
        <p class="produto__avaliacao">★★★★★ <span>(189)</span></p>
        <div class="cartao__rodape">
          <div>
            <div class="produto__precos">
              <span class="produto__preco-antigo">R$ 45</span>
              <span class="cartao__preco">R$ 36</span>
            </div>
            <span class="produto__parcela">ou 2x de R$ 18 sem juros</span>
          </div>
          <button class="btn btn--primario btn--pequeno" type="button">Comprar</button>
        </div>
      </div>
    </article>
    <!-- repita o article variando nome, foto, avaliação e preços -->
  </div>
</section>""",
"solution_explanation": "A solução mostra o molde completo de um produto e a barra de filtros; os demais itens são repetições com dados trocados, exatamente como uma loja real gera a página a partir de um catálogo. O critério de acerto é a grade se reorganizar sozinha ao redimensionar, sem cartão esticado de forma estranha na última linha e com preços alinhados na base.",
"challenge": "Adicione uma faixa de promoção acima da vitrine com contagem regressiva visual e crie o estado vazio da grade: mensagem Nenhum produto encontrado, ilustração simples com CSS e botão Limpar filtros. Depois implemente a variação de lista, em que os produtos viram linhas horizontais.",
"common_error": "O erro clássico é usar auto-fit sem perceber e ver os dois últimos produtos esticarem até ocuparem meia tela cada um, quebrando o ritmo da vitrine. Outro deslize é título de produto com altura livre empurrando preços para alturas diferentes. Diagnóstico: olhe a última linha e a linha dos preços; se algo estiver desalinhado, ajuste para auto-fill e garanta o rodapé ancorado com margin-top: auto.",
"quiz": [
{"question": "Qual a diferença prática entre auto-fill e auto-fit na vitrine?", "answer": "O auto-fit colapsa colunas vazias e estica os itens da última linha; o auto-fill mantém o tamanho dos cartões.", "explanation": "Por isso o auto-fill costuma preservar melhor o ritmo visual de uma grade de produtos."},
{"question": "O que minmax(240px, 1fr) garante para cada coluna?", "answer": "Largura mínima de 240 pixels e crescimento igual para preencher a linha.", "explanation": "É essa combinação que dispensa media queries para cada número de colunas."},
{"question": "Por que mostrar a quantidade de avaliações ao lado das estrelas?", "answer": "Para dar credibilidade à nota exibida.", "explanation": "Cinco estrelas com 3 opiniões valem menos que 4,8 com 2 mil opiniões, e o usuário sabe disso."},
],
"summary": "Você montou uma vitrine com grade fluida auto-fill e minmax, filtros em pílula com estado ativo e cartões comerciais completos, com desconto, parcela e avaliação. Aprendeu a cuidar do ritmo visual e do estado vazio. Essa vitrine será o coração do layout de loja e do projeto final de e-commerce.",
"next_bridge": "Da loja para o escritório: a próxima aula usa Grid com áreas nomeadas para construir o layout de um painel administrativo, com menu lateral, topo e cartões de indicadores.",
},
{
"number": 82,
"title": "Layout de painel com Grid",
"objective": "Ao final desta aula, você saberá construir o layout de um painel administrativo com áreas nomeadas do Grid, menu lateral, barra superior, cartões de indicadores e tabela de dados. Também aprenderá a recolher o menu no celular e a organizar a densidade de informação típica de sistemas internos.",
"explanation": [
"Um painel administrativo, ou dashboard, é uma interface de trabalho: a pessoa passa horas nele, então clareza e densidade equilibrada valem mais que efeitos. A estrutura clássica tem quatro zonas — menu lateral de navegação, barra superior com busca e usuário, área de conteúdo com indicadores e, abaixo, tabelas ou gráficos. O Grid com áreas nomeadas é perfeito aqui porque o desenho do layout fica legível no próprio código: cada linha de grid-template-areas é uma fileira da tela, e mudar a disposição vira editar um desenho em texto.",
"O menu lateral costuma ter largura fixa, entre 240 e 280 pixels, fundo escuro ou de superfície e itens com ícone e rótulo, um deles marcado como ativo. A área de conteúdo usa fundo levemente cinza para os cartões brancos se destacarem, e os indicadores — vendas do dia, pedidos, novos clientes — formam uma grade fluida de cartões pequenos com número grande, variação percentual colorida e rótulo discreto. Abaixo, uma tabela responsiva, como a da aula 78, lista os registros recentes ocupando a largura toda.",
"No celular, o menu lateral não cabe ao lado do conteúdo, então ele se transforma: ou vira uma barra inferior de ícones, padrão dos aplicativos, ou se recolhe para fora da tela e desliza sobre o conteúdo quando o botão de menu é tocado, com uma camada escura atrás. A técnica do deslize usa transform: translateX(-100%) no estado fechado e translateX(0) no aberto, com transição suave e z-index alto. Os indicadores, por sua vez, empilham em uma ou duas colunas graças à grade fluida.",
"Detalhes profissionais fazem diferença no uso diário: o conteúdo principal rola independentemente do menu, que permanece fixo; a barra superior grudada mantém busca e ações sempre acessíveis; e os espaçamentos seguem uma escala consistente para nada parecer desalinhado. Também é comum prever um modo compacto do menu, só com ícones, para telas intermediárias. Dominar esse layout abre a porta para sistemas de verdade: qualquer ferramenta interna, área do cliente ou painel de loja usa exatamente esse esqueleto.",
],
"code": """.painel {
  display: grid;
  grid-template-columns: 260px 1fr;
  grid-template-rows: 64px 1fr;
  grid-template-areas:
    "menu topo"
    "menu conteudo";
  min-height: 100svh;
  background: #f1f5f9;
}
.painel__menu {
  grid-area: menu;
  background: #1e1b4b;
  color: #e0e7ff;
  padding: 1.5rem 1rem;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
}
.painel__menu a {
  color: inherit;
  text-decoration: none;
  padding: 0.75rem 1rem;
  border-radius: 0.625rem;
  font-weight: 500;
}
.painel__menu a:hover { background: rgb(255 255 255 / 0.08); }
.painel__menu a[aria-current="page"] { background: #6d28d9; color: #fff; }
.painel__topo {
  grid-area: topo;
  background: #fff;
  border-bottom: 1px solid #e2e8f0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 0 1.5rem;
}
.painel__conteudo { grid-area: conteudo; padding: 1.5rem; overflow-y: auto; }
.indicadores {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  margin-bottom: 1.5rem;
}
.indicador {
  background: #fff;
  border: 1px solid #e2e8f0;
  border-radius: 0.875rem;
  padding: 1.25rem;
}
.indicador__rotulo { color: #64748b; font-size: 0.875rem; font-weight: 600; }
.indicador__valor { font-size: 1.875rem; font-weight: 800; margin: 0.25rem 0; }
.indicador__variacao--alta { color: #047857; font-weight: 700; }
.indicador__variacao--baixa { color: #b91c1c; font-weight: 700; }

@media (max-width: 860px) {
  .painel {
    grid-template-columns: 1fr;
    grid-template-areas: "topo" "conteudo";
  }
  .painel__menu {
    position: fixed;
    inset: 0 auto 0 0;
    width: 260px;
    z-index: 60;
    transform: translateX(-100%);
    transition: transform 240ms ease;
  }
  .painel.menu-aberto .painel__menu { transform: translateX(0); }
}""",
"code_explanation": [
"`grid-template-areas` — o desenho do painel em texto: menu ocupando as duas linhas, topo e conteúdo à direita.",
"`grid-template-columns: 260px 1fr` — menu com largura fixa e conteúdo ocupando todo o restante.",
"`.painel__menu a[aria-current=\"page\"]` — item ativo em roxo cheio, usando o atributo de acessibilidade como gancho.",
"`.indicadores` com `auto-fit` e `minmax(200px, 1fr)` — cartões de indicadores que se rearranjam conforme a largura disponível.",
"`.painel__conteudo { overflow-y: auto }` — só o conteúdo rola; menu e topo permanecem parados.",
"Na media query, o menu vira gaveta fixa escondida com `translateX(-100%)`, pronta para deslizar sobre o conteúdo.",
],
"example2_title": "Aplicando no painel de uma escola de idiomas",
"example2_context": "A secretaria da escola acompanha matrículas, mensalidades e turmas num painel. Os indicadores mostram alunos ativos, receita do mês e inadimplência, e a tabela abaixo lista as matrículas mais recentes.",
"code2": """<div class="painel">
  <aside class="painel__menu">
    <strong class="marca" style="color:#fff">Escola Fluente</strong>
    <a href="#" aria-current="page">Visão geral</a>
    <a href="#">Alunos</a>
    <a href="#">Turmas</a>
    <a href="#">Financeiro</a>
    <a href="#">Configurações</a>
  </aside>
  <header class="painel__topo">
    <input type="search" placeholder="Buscar aluno..." aria-label="Buscar aluno">
    <span>Olá, Renata</span>
  </header>
  <main class="painel__conteudo">
    <section class="indicadores">
      <article class="indicador">
        <span class="indicador__rotulo">Alunos ativos</span>
        <p class="indicador__valor">1.284</p>
        <span class="indicador__variacao--alta">▲ 6,2% no mês</span>
      </article>
      <article class="indicador">
        <span class="indicador__rotulo">Receita do mês</span>
        <p class="indicador__valor">R$ 96,4 mil</p>
        <span class="indicador__variacao--alta">▲ 3,8% no mês</span>
      </article>
      <article class="indicador">
        <span class="indicador__rotulo">Inadimplência</span>
        <p class="indicador__valor">4,1%</p>
        <span class="indicador__variacao--baixa">▲ 0,6 ponto</span>
      </article>
    </section>
    <!-- tabela de matrículas recentes entra aqui -->
  </main>
</div>""",
"example2_explanation": "Repare que a variação da inadimplência sobe, o que é ruim, e por isso aparece em vermelho mesmo com a seta para cima: a cor comunica o juízo, não a direção. O campo de busca fica na barra superior porque é a ação mais frequente da secretaria. A estrutura usa aside, header e main com as áreas do Grid, mantendo a semântica correta para leitores de tela.",
"hands_on": [
"Crie painel.html com menu, topo, quatro indicadores e uma tabela de registros recentes usando as classes da aula.",
"Aplique o Grid de áreas nomeadas e confira se menu, topo e conteúdo ocupam exatamente as zonas desenhadas.",
"Role o conteúdo e verifique que menu e barra superior permanecem parados.",
"Estreite abaixo de 860 pixels e observe o menu sumir para fora da tela; adicione a classe menu-aberto no inspetor e veja a gaveta deslizar.",
"Troque a largura do menu de 260px para 200px e depois para 320px, avaliando o equilíbrio com o conteúdo.",
"Adicione um quinto indicador e observe a grade fluida redistribuir os cartões sem nenhuma regra nova.",
],
"exercise": "Construa o painel de uma clínica veterinária: menu com Agenda, Pacientes, Estoque e Financeiro; topo com busca e nome do usuário; indicadores de consultas hoje, pacientes novos e vacinas vencendo; e uma tabela com as próximas consultas. No celular, o menu deve virar gaveta deslizante.",
"solution_code": """<div class="painel">
  <aside class="painel__menu">
    <strong class="marca" style="color:#fff">VetCare</strong>
    <a href="#" aria-current="page">Agenda</a>
    <a href="#">Pacientes</a>
    <a href="#">Estoque</a>
    <a href="#">Financeiro</a>
  </aside>
  <header class="painel__topo">
    <input type="search" placeholder="Buscar paciente..." aria-label="Buscar paciente">
    <span>Dra. Paula</span>
  </header>
  <main class="painel__conteudo">
    <section class="indicadores">
      <article class="indicador">
        <span class="indicador__rotulo">Consultas hoje</span>
        <p class="indicador__valor">23</p>
        <span class="indicador__variacao--alta">5 já atendidas</span>
      </article>
      <article class="indicador">
        <span class="indicador__rotulo">Pacientes novos</span>
        <p class="indicador__valor">41</p>
        <span class="indicador__variacao--alta">▲ 12% na semana</span>
      </article>
      <article class="indicador">
        <span class="indicador__rotulo">Vacinas vencendo</span>
        <p class="indicador__valor">17</p>
        <span class="indicador__variacao--baixa">Avisar tutores</span>
      </article>
    </section>
    <div class="tabela-rolavel">
      <table class="tabela">
        <caption>Próximas consultas</caption>
        <thead><tr><th>Hora</th><th>Paciente</th><th>Tutor</th><th>Motivo</th></tr></thead>
        <tbody>
          <tr><td>09:00</td><td>Thor</td><td>Marcos</td><td>Vacina anual</td></tr>
          <tr><td>09:40</td><td>Mia</td><td>Juliana</td><td>Retorno cirúrgico</td></tr>
        </tbody>
      </table>
    </div>
  </main>
</div>""",
"solution_explanation": "O esqueleto é idêntico ao da aula, com a tabela responsiva encaixada no conteúdo, provando que painel é composição de componentes já conhecidos. O indicador de vacinas usa vermelho como alerta acionável, não como estatística neutra. Critério de acerto: menu gaveta no celular, indicadores se rearranjando e tabela sem empurrar a página de lado.",
"challenge": "Adicione um modo compacto do menu entre 861 e 1100 pixels, mostrando só ícones com largura de 76 pixels e rótulos ocultos visualmente, mas ainda acessíveis. Depois crie a camada escura atrás da gaveta móvel usando um pseudo-elemento do painel.",
"common_error": "O erro mais comum é montar o painel com margens e posicionamento absoluto em vez de Grid, gerando sobreposições quando o conteúdo cresce. Outro deslize é esquecer o z-index da gaveta móvel e vê-la deslizar atrás dos cartões. Diagnóstico: redimensione a janela devagar, de 1400 até 360 pixels, e anote qualquer largura em que algo se sobreponha ou vaze; painel bom não tem largura quebrada.",
"quiz": [
{"question": "Qual a vantagem das áreas nomeadas no layout do painel?", "answer": "O desenho das zonas fica legível no próprio código.", "explanation": "Cada linha de grid-template-areas corresponde a uma fileira da tela, facilitando manutenção."},
{"question": "Como o menu lateral se comporta no celular nesta aula?", "answer": "Vira uma gaveta fixa escondida fora da tela, que desliza sobre o conteúdo.", "explanation": "O translateX(-100%) esconde e a classe menu-aberto traz de volta com transição."},
{"question": "Por que a variação da inadimplência aparece em vermelho mesmo subindo?", "answer": "Porque a cor comunica se a mudança é boa ou ruim, não a direção.", "explanation": "Inadimplência maior é notícia ruim; a seta mostra direção e a cor mostra o juízo."},
],
"summary": "Você construiu um painel administrativo com áreas nomeadas do Grid, menu lateral com item ativo, barra superior, indicadores fluidos e tabela integrada. No celular, o menu vira gaveta deslizante e os cartões se rearranjam. Esse esqueleto sustenta sistemas internos, áreas do cliente e painéis de loja.",
"next_bridge": "Painéis e lojas precisam de diálogos de confirmação e formulários sobrepostos. A próxima aula constrói a janela modal com CSS, incluindo fundo escurecido e centralização perfeita.",
},
{
"number": 83,
"title": "Janela modal com CSS",
"objective": "Ao final desta aula, você saberá construir uma janela modal completa só com CSS, com fundo escurecido, caixa centralizada, animação de entrada e variações de confirmação e formulário. Também aprenderá os cuidados de acessibilidade e quando o elemento dialog é a melhor escolha.",
"explanation": [
"A janela modal interrompe o fluxo para pedir uma decisão: confirmar uma exclusão, preencher um formulário curto, ver uma foto ampliada. Visualmente, ela tem duas camadas — o fundo escurecido e semitransparente que cobre a tela inteira e a caixa de diálogo centralizada sobre ele. A centralização moderna dispensa truques: o fundo vira um contêiner flexível com align-items e justify-content no centro, e a caixa simplesmente aparece no meio, em qualquer tamanho de tela. Um padding no fundo garante que a caixa nunca encoste nas bordas do celular.",
"A caixa em si segue a linguagem dos cartões: fundo de superfície, raio de canto generoso, sombra profunda e largura máxima em torno de 28rem para diálogos de confirmação, maior para formulários. A entrada ganha vida com uma animação curta de opacidade e escala, de 0.96 para 1, que sugere a caixa surgindo em direção ao usuário. O botão de fechar, um × no canto superior, precisa de área de toque confortável e rótulo acessível, e as ações principais ficam no rodapé, alinhadas à direita, com a ação destrutiva em vermelho quando for o caso.",
"Controlar abertura e fechamento só com CSS é possível com o padrão do checkbox oculto ou com a pseudo-classe :target, em que o modal aparece quando seu id está na URL. São técnicas úteis para protótipos e páginas sem JavaScript, mas têm limites sérios: não prendem o foco do teclado dentro do diálogo, não fecham com a tecla Esc e não devolvem o foco ao botão que abriu. Por isso, em produção, o elemento dialog nativo com showModal resolve tudo isso de graça, e o CSS apenas o estiliza, incluindo o pseudo-elemento ::backdrop para o fundo escurecido.",
"Acessibilidade é o coração de um modal bem-feito: o diálogo precisa de título claro ligado por aria-labelledby, o foco inicial deve cair no elemento certo — geralmente o botão seguro, não o destrutivo — e a rolagem da página atrás deve travar enquanto ele estiver aberto. Também é preciso decidir se clicar no fundo fecha o modal: em confirmações destrutivas, fechar por clique acidental pode ser perigoso; em visualizações de foto, é o comportamento esperado. Um modal que ignora essas decisões é só uma caixa bonita; um que as respeita é um componente profissional.",
],
"code": """.modal-fundo {
  position: fixed;
  inset: 0;
  z-index: 100;
  background: rgb(15 23 42 / 0.6);
  backdrop-filter: blur(2px);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 1rem;
}
.modal {
  background: #fff;
  border-radius: 1rem;
  box-shadow: 0 24px 48px rgb(15 23 42 / 0.25);
  width: 100%;
  max-width: 28rem;
  max-height: calc(100svh - 2rem);
  overflow-y: auto;
  padding: 1.75rem;
  position: relative;
  animation: modal-entrar 200ms ease-out;
}
@keyframes modal-entrar {
  from { opacity: 0; transform: translateY(12px) scale(0.97); }
  to { opacity: 1; transform: none; }
}
.modal__fechar {
  position: absolute;
  top: 0.75rem; right: 0.75rem;
  width: 2.5rem; height: 2.5rem;
  border: none; border-radius: 999px;
  background: transparent;
  font-size: 1.25rem;
  cursor: pointer;
}
.modal__fechar:hover { background: #f1f5f9; }
.modal__titulo { margin: 0 2rem 0.75rem 0; font-size: 1.375rem; }
.modal__texto { color: #475569; line-height: 1.6; margin: 0 0 1.5rem; }
.modal__acoes {
  display: flex; justify-content: flex-end;
  gap: 0.75rem; flex-wrap: wrap;
}
.modal-fundo[hidden] { display: none; }""",
"code_explanation": [
"`.modal-fundo { position: fixed; inset: 0 }` — cobre a tela inteira, independente da rolagem da página.",
"`display: flex` com centro nos dois eixos — centraliza a caixa sem contas de margem ou transform.",
"`backdrop-filter: blur(2px)` — desfoca levemente o fundo, reforçando o foco no diálogo.",
"`.modal { max-height: calc(100svh - 2rem); overflow-y: auto }` — diálogos longos rolam por dentro, sem vazar da tela.",
"`@keyframes modal-entrar` — entrada suave com subida e escala, curta o bastante para não irritar.",
"`.modal-fundo[hidden] { display: none }` — garante que o atributo hidden vença o display flex do fundo.",
],
"example2_title": "Aplicando na confirmação de exclusão de uma foto",
"example2_context": "Num aplicativo de fotos, excluir um álbum é irreversível e pede confirmação. O modal nomeia o álbum, explica a consequência e oferece Cancelar como ação segura ao lado do botão vermelho de exclusão.",
"code2": """<div class="modal-fundo">
  <div class="modal" role="alertdialog" aria-labelledby="titulo-excluir"
       aria-describedby="texto-excluir">
    <button class="modal__fechar" type="button" aria-label="Fechar">×</button>
    <h2 class="modal__titulo" id="titulo-excluir">Excluir o álbum Viagem 2025?</h2>
    <p class="modal__texto" id="texto-excluir">
      As 248 fotos deste álbum serão apagadas definitivamente e não poderão
      ser recuperadas. Os álbuns compartilhados perderão o acesso imediatamente.
    </p>
    <div class="modal__acoes">
      <button class="btn btn--secundario" type="button">Cancelar</button>
      <button class="btn btn--perigo" type="button">Excluir álbum</button>
    </div>
  </div>
</div>""",
"example2_explanation": "O role alertdialog e os atributos aria-labelledby e aria-describedby fazem o leitor de tela anunciar título e consequência assim que o diálogo abre. O texto quantifica o estrago, 248 fotos, em vez de um genérico tem certeza, e o botão seguro vem antes do destrutivo na ordem de leitura. Visualmente, tudo reaproveita o sistema de botões e a caixa da aula.",
"hands_on": [
"Crie modal.html com um botão Abrir e o modal de confirmação escondido com o atributo hidden.",
"Aplique o CSS e remova o hidden no inspetor para ver a caixa centralizada com a animação de entrada.",
"Estreite a janela até 360 pixels e confira se a caixa mantém respiro nas bordas graças ao padding do fundo.",
"Alongue o texto do modal até passar da altura da tela e verifique a rolagem interna da caixa.",
"Troque o blur do fundo por um escurecimento mais forte e compare qual combina melhor com uma foto atrás.",
"Navegue com Tab e observe para onde o foco vai; anote por que prender o foco dentro do modal exige dialog ou JavaScript.",
],
"exercise": "Construa um modal de cadastro rápido para uma newsletter: título, texto curto, campo de e-mail com rótulo, botão primário Quero receber e botão de fechar. A caixa deve ter no máximo 26rem, animação de entrada e fundo escurecido com leve desfoque.",
"solution_code": """<div class="modal-fundo">
  <div class="modal modal--newsletter" role="dialog" aria-labelledby="titulo-news">
    <button class="modal__fechar" type="button" aria-label="Fechar">×</button>
    <h2 class="modal__titulo" id="titulo-news">Receba as novidades</h2>
    <p class="modal__texto">Um e-mail por semana com lançamentos e cupons,
    sem spam e com cancelamento em um clique.</p>
    <form>
      <label for="email-news">Seu e-mail</label>
      <input id="email-news" type="email" required
             placeholder="voce@exemplo.com" autocomplete="email">
      <div class="modal__acoes">
        <button class="btn btn--primario" type="submit">Quero receber</button>
      </div>
    </form>
  </div>
</div>

<style>
.modal--newsletter { max-width: 26rem; }
.modal--newsletter label { display: block; font-weight: 600; margin-bottom: 0.375rem; }
.modal--newsletter input {
  width: 100%; padding: 0.75rem 1rem; margin-bottom: 1.25rem;
  border: 1px solid #cbd5e1; border-radius: 0.625rem; font: inherit;
  box-sizing: border-box;
}
</style>""",
"solution_explanation": "A variação só ajusta largura e o campo de formulário, reaproveitando fundo, caixa, fechar e ações. O rótulo visível e o autocomplete de e-mail tornam o preenchimento rápido e acessível. Critério de acerto: centralização perfeita em qualquer tela, foco visível no campo e no botão, e caixa sem encostar nas bordas do celular.",
"challenge": "Reescreva o modal usando o elemento dialog nativo: estilize dialog e dialog::backdrop, abra com showModal num clique mínimo e comprove que Esc fecha e o foco fica preso. Depois crie a variação de folha inferior, em que no celular o modal sobe da base da tela como nos aplicativos.",
"common_error": "O erro mais comum é esquecer que o display: flex do fundo vence o atributo hidden, deixando o modal visível mesmo escondido no HTML — por isso a regra .modal-fundo[hidden] existe. Outro deslize é z-index baixo e o cabeçalho sticky aparecendo sobre o fundo escurecido. Diagnóstico: abra o modal e role a página; se qualquer elemento atravessar o fundo, o problema é camada, não posicionamento.",
"quiz": [
{"question": "Como a caixa do modal é centralizada nesta aula?", "answer": "Com flex no fundo, alinhando e justificando ao centro.", "explanation": "O fundo cobre a tela e o flex coloca a caixa no meio nos dois eixos, sem contas manuais."},
{"question": "Por que a regra .modal-fundo[hidden] é necessária?", "answer": "Porque o display flex sobrescreveria o comportamento padrão do hidden.", "explanation": "Sem ela, o modal continuaria visível mesmo com o atributo hidden no HTML."},
{"question": "O que o elemento dialog com showModal oferece que o CSS puro não oferece?", "answer": "Foco preso no diálogo, fechamento com Esc e retorno do foco.", "explanation": "São comportamentos de acessibilidade difíceis de reproduzir só com checkbox ou :target."},
],
"summary": "Você construiu um modal com fundo escurecido e desfoque, caixa centralizada por flex, animação de entrada, rolagem interna e ações bem hierarquizadas. Aprendeu os limites do CSS puro e as vantagens do dialog nativo para foco e Esc. É o componente de confirmações, formulários rápidos e visualizações ampliadas.",
"next_bridge": "Nem toda ajuda precisa interromper a tela. A próxima aula cria tooltips, aquelas dicas flutuantes que aparecem ao passar o mouse ou focar um elemento, sem bloquear a página.",
},
{
"number": 84,
"title": "Dicas flutuantes: tooltip",
"objective": "Ao final desta aula, você saberá criar tooltips acessíveis com CSS puro, usando pseudo-elementos, atributo de dados e posicionamento absoluto, com seta, animação suave e exibição também pelo foco do teclado. Também aprenderá quando um tooltip ajuda e quando ele atrapalha.",
"explanation": [
"O tooltip é a etiqueta que aparece ao passar o mouse sobre um ícone ou termo, explicando em poucas palavras o que aquilo faz. Ele é ideal para botões só com ícone, abreviações e ajudas pontuais de formulário. A técnica clássica usa um pseudo-elemento ::after cujo conteúdo vem de um atributo de dados, content: attr(data-dica), posicionado acima do elemento com position: absolute. O elemento pai vira referência com position: relative, e o tooltip nasce invisível com opacity: 0 e visibility: hidden, aparecendo no hover com uma transição curta e um leve deslocamento para cima.",
"A setinha que aponta para o elemento é outro pseudo-elemento, ::before, desenhado com bordas transparentes e uma borda colorida, truque clássico do CSS. Posicionar tudo exige atenção: centralizar com left: 50% e transform: translateX(-50%) funciona bem, mas perto das bordas da tela o tooltip pode vazar para fora, e o CSS puro não detecta colisão. Por isso, tooltips em elementos encostados nas laterais pedem variações alinhadas à esquerda ou à direita, decisão que o desenvolvedor toma conhecendo o layout.",
"Acessibilidade separa o tooltip decorativo do profissional. Ele deve aparecer também no :focus-visible, para quem navega por teclado, e o texto não pode ser a única fonte da informação essencial, porque em telas de toque não há hover e o primeiro toque já aciona o botão. Botões de ícone precisam de aria-label próprio; o tooltip é reforço visual, não substituto do rótulo. Também é importante que o tooltip não capture cliques, com pointer-events: none, e não desapareça rápido demais quando o mouse se move em sua direção.",
"Por fim, saiba quando não usar: textos longos pedem modal ou página de ajuda; informações que o usuário precisa copiar não combinam com algo que some; e esconder instruções essenciais de um formulário dentro de um tooltip condena quem está no celular. O tooltip brilha no esclarecimento rápido e descartável — o que este ícone faz, o que esta sigla significa, por que este campo pede o CPF. Usado com parcimônia, ele deixa a interface limpa sem deixar o usuário no escuro.",
],
"code": """.dica {
  position: relative;
}
.dica::after {
  content: attr(data-dica);
  position: absolute;
  bottom: calc(100% + 10px);
  left: 50%;
  transform: translate(-50%, 4px);
  background: #1e293b;
  color: #f8fafc;
  font-size: 0.8125rem;
  font-weight: 500;
  line-height: 1.4;
  padding: 0.5rem 0.75rem;
  border-radius: 0.5rem;
  width: max-content;
  max-width: 14rem;
  text-align: center;
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
  transition: opacity 160ms ease, transform 160ms ease, visibility 160ms;
  z-index: 40;
}
.dica::before {
  content: "";
  position: absolute;
  bottom: calc(100% + 4px);
  left: 50%;
  transform: translate(-50%, 4px);
  border: 6px solid transparent;
  border-top-color: #1e293b;
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
  transition: opacity 160ms ease, transform 160ms ease, visibility 160ms;
  z-index: 40;
}
.dica:hover::after, .dica:focus-visible::after,
.dica:hover::before, .dica:focus-visible::before {
  opacity: 1;
  visibility: visible;
  transform: translate(-50%, 0);
}
.dica--abaixo::after { bottom: auto; top: calc(100% + 10px); }
.dica--abaixo::before {
  bottom: auto; top: calc(100% + 4px);
  border-top-color: transparent;
  border-bottom-color: #1e293b;
}""",
"code_explanation": [
"`content: attr(data-dica)` — o texto do tooltip mora no atributo data-dica do HTML, sem elemento extra.",
"`bottom: calc(100% + 10px)` — posiciona a caixa 10 pixels acima do elemento, qualquer que seja a altura dele.",
"`left: 50%` com `translateX(-50%)` — centraliza o tooltip em relação ao elemento, mesmo com textos de larguras diferentes.",
"`width: max-content` com `max-width: 14rem` — a caixa abraça textos curtos e quebra os longos em várias linhas.",
"`opacity` mais `visibility` na transição — some de verdade ao esconder, sem bloquear cliques nem leitores de tela.",
"`.dica::before` com bordas — a setinha desenhada só com bordas transparentes e uma colorida.",
],
"example2_title": "Aplicando nos ícones de um editor de fotos",
"example2_context": "Um editor de fotos tem uma barra de ferramentas só com ícones para economizar espaço. Cada botão ganha tooltip com o nome da ferramenta e o atalho de teclado, aparecendo acima da barra.",
"code2": """<div class="ferramentas" role="toolbar" aria-label="Ferramentas de edição">
  <button class="ferramenta dica" type="button"
          data-dica="Cortar (C)" aria-label="Cortar">✂</button>
  <button class="ferramenta dica" type="button"
          data-dica="Girar 90° (R)" aria-label="Girar">⟳</button>
  <button class="ferramenta dica" type="button"
          data-dica="Ajustar brilho (B)" aria-label="Ajustar brilho">☀</button>
  <button class="ferramenta dica dica--abaixo" type="button"
          data-dica="Baixar imagem (Ctrl+S)" aria-label="Baixar imagem">⬇</button>
</div>

<style>
.ferramentas {
  display: flex; gap: 0.5rem;
  padding: 0.75rem;
  background: #0f172a;
  border-radius: 0.875rem;
  width: max-content;
}
.ferramenta {
  width: 2.75rem; height: 2.75rem;
  border: none; border-radius: 0.625rem;
  background: rgb(255 255 255 / 0.08);
  color: #f8fafc;
  font-size: 1.125rem;
  cursor: pointer;
}
.ferramenta:hover { background: rgb(255 255 255 / 0.18); }
.ferramenta:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
</style>""",
"example2_explanation": "Cada botão carrega três informações coerentes: o ícone visual, o aria-label para leitores de tela e o data-dica com nome e atalho para quem usa mouse ou teclado. O último botão usa a variação abaixo para demonstrar a inversão da seta e da posição. Como o tooltip aparece também no foco, tabular pela barra ensina os atalhos sem precisar do mouse.",
"hands_on": [
"Crie tooltip.html com três botões de ícone usando a classe dica e textos diferentes em data-dica.",
"Passe o mouse devagar e observe a subida suave de 4 pixels junto com o surgimento da setinha.",
"Navegue com Tab entre os botões e confirme que o tooltip aparece também no foco do teclado.",
"Coloque um botão encostado na borda esquerda da tela e observe o vazamento do tooltip centralizado.",
"Alongue um texto de dica para três linhas e verifique a quebra dentro do max-width de 14rem.",
"Aplique a variação dica--abaixo num botão do topo da página e confira a seta apontando para cima.",
],
"exercise": "Adicione tooltips a um formulário de cadastro: um ícone de ajuda ao lado do campo CPF explicando por que ele é pedido, e outro ao lado da senha resumindo as regras. Os tooltips devem aparecer no hover e no foco, com seta e animação suave.",
"solution_code": """<form class="cadastro">
  <label for="cpf">CPF
    <button class="ajuda dica" type="button" aria-label="Por que pedimos o CPF"
      data-dica="Usamos o CPF apenas para emitir a nota fiscal da sua compra.">?</button>
  </label>
  <input id="cpf" name="cpf" inputmode="numeric" autocomplete="off">
  <label for="senha">Senha
    <button class="ajuda dica" type="button" aria-label="Regras da senha"
      data-dica="Mínimo de 8 caracteres, com letras e números.">?</button>
  </label>
  <input id="senha" name="senha" type="password" autocomplete="new-password">
</form>

<style>
.ajuda {
  width: 1.375rem; height: 1.375rem;
  border-radius: 999px;
  border: 1px solid #94a3b8;
  background: #f8fafc;
  color: #475569;
  font-size: 0.8125rem;
  font-weight: 700;
  cursor: help;
  vertical-align: middle;
}
.ajuda:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
.cadastro label { display: block; font-weight: 600; margin: 1rem 0 0.375rem; }
.cadastro input {
  width: 100%; max-width: 22rem;
  padding: 0.75rem 1rem;
  border: 1px solid #cbd5e1; border-radius: 0.625rem;
  font: inherit; box-sizing: border-box;
}
</style>""",
"solution_explanation": "Os ícones de ajuda são botões de verdade, focáveis e com rótulo próprio, então o tooltip funciona para mouse e teclado. O texto explica o motivo do CPF, que é a dúvida real do usuário, em vez de repetir o nome do campo. Critério de acerto: tooltip legível sem vazar da tela, aparecendo no foco e sem empurrar o layout ao surgir.",
"challenge": "Crie as variações de alinhamento .dica--esquerda e .dica--direita para elementos perto das bordas, ajustando left, transform e a posição da seta. Depois faça uma versão com atraso de 300 milissegundos para aparecer, usando transition-delay apenas na entrada.",
"common_error": "O erro mais comum é o tooltip ser cortado por um ancestral com overflow: hidden, como um cartão ou uma barra de ferramentas rolável, e o aluno culpar o z-index. Outro deslize é esquecer o pointer-events: none e o tooltip roubar o hover, piscando sem parar. Diagnóstico: se o tooltip aparece cortado em linha reta, procure overflow hidden nos ancestrais; se pisca, o problema é a captura do ponteiro.",
"quiz": [
{"question": "De onde vem o texto exibido pelo tooltip nesta técnica?", "answer": "Do atributo data-dica, lido por content: attr(data-dica).", "explanation": "Assim nenhum elemento extra é necessário no HTML para cada dica."},
{"question": "Por que o tooltip também aparece no :focus-visible?", "answer": "Para quem navega por teclado ter acesso à mesma ajuda.", "explanation": "Sem isso, a explicação existiria só para quem usa mouse."},
{"question": "Qual propriedade impede o tooltip de roubar cliques e hover?", "answer": "pointer-events: none.", "explanation": "Ela torna a caixa transparente ao ponteiro, evitando piscadas e cliques bloqueados."},
],
"summary": "Você criou tooltips com pseudo-elementos, texto vindo de data-dica, setinha de bordas, animação suave e exibição no hover e no foco. Aprendeu os limites perto das bordas da tela e quando a dica flutuante é a ferramenta errada. É o acabamento que explica ícones sem poluir a interface.",
"next_bridge": "Enquanto o conteúdo não chega, a interface também precisa se comunicar. A próxima aula constrói o esqueleto de carregamento, o skeleton que imita o layout final com blocos pulsantes.",
},
{
"number": 85,
"title": "Esqueleto de carregamento (skeleton)",
"objective": "Ao final desta aula, você saberá construir telas de esqueleto que imitam o layout final enquanto os dados carregam, com blocos, linhas de texto e efeito de brilho animado. Também aprenderá a evitar saltos de layout e a respeitar quem prefere movimento reduzido.",
"explanation": [
"Quando uma página busca dados numa rede lenta, mostrar uma tela em branco ou um girador solitário faz a espera parecer maior e a interface, quebrada. O esqueleto de carregamento, ou skeleton, resolve desenhando a silhueta do conteúdo que está vindo: retângulos onde ficarão a foto, o título e as linhas de texto, todos em cinza suave e pulsando discretamente. O cérebro interpreta aquilo como quase pronto, a espera percebida diminui e, quando o conteúdo real chega, ele ocupa exatamente o mesmo espaço, sem empurrar nada de lugar.",
"A construção é simples e reaproveita os componentes que você já conhece: um cartão esqueleto tem a mesma estrutura do cartão de verdade, trocando imagem e textos por blocos com classe própria. Linhas de texto viram barras arredondadas com alturas próximas às da fonte real, e a última linha costuma ser mais curta, imitando um parágrafo de verdade. Círculos representam avatares, e a proporção da imagem é reservada com aspect-ratio, a mesma do cartão final, para a grade não mudar de altura quando as fotos chegarem.",
"O efeito de vida vem da animação: um gradiente claro que atravessa os blocos em loop, conhecido como shimmer, ou um simples pulsar de opacidade. O shimmer usa background-size maior que o elemento e anima background-position, criando a onda de luz característica dos grandes aplicativos. A duração em torno de 1.4 segundo mantém o ritmo calmo; rápido demais vira ansiedade, lento demais parece travado. E como toda animação decorativa, ela deve parar para quem ativou prefers-reduced-motion, restando apenas os blocos estáticos.",
"Por fim, o esqueleto é um estado temporário e precisa de disciplina: ele aparece só onde o conteúdo realmente demora, some assim que os dados chegam e nunca deve ser anunciado como conteúdo por leitores de tela — use aria-hidden nos blocos e um aviso de carregando com role status para quem usa tecnologia assistiva. Também evite esqueleto para carregamentos instantâneos, que piscam e confundem; nesses casos, um pequeno atraso antes de exibir resolve. Bem usado, o skeleton é o sinal mais claro de que uma interface foi pensada para a rede real, e não só para o computador do desenvolvedor.",
],
"code": """.esqueleto {
  background: #e2e8f0;
  border-radius: 0.5rem;
  position: relative;
  overflow: hidden;
}
.esqueleto::after {
  content: "";
  position: absolute;
  inset: 0;
  background: linear-gradient(
    90deg,
    transparent,
    rgb(255 255 255 / 0.65),
    transparent
  );
  transform: translateX(-100%);
  animation: brilho 1.4s infinite;
}
@keyframes brilho {
  to { transform: translateX(100%); }
}
.esqueleto--imagem { aspect-ratio: 16 / 9; border-radius: 0; }
.esqueleto--titulo { height: 1.5rem; width: 80%; }
.esqueleto--linha { height: 0.875rem; }
.esqueleto--linha-curta { height: 0.875rem; width: 55%; }
.esqueleto--avatar {
  width: 3rem; height: 3rem;
  border-radius: 999px;
  flex: none;
}
.esqueleto--botao { height: 2.5rem; width: 7rem; border-radius: 0.625rem; }

@media (prefers-reduced-motion: reduce) {
  .esqueleto::after { animation: none; }
}""",
"code_explanation": [
"`.esqueleto` com fundo cinza e `overflow: hidden` — o bloco base que recorta a onda de brilho nas bordas arredondadas.",
"`.esqueleto::after` com gradiente transparente-branco-transparente — a faixa de luz que atravessa o bloco.",
"`transform: translateX(-100%)` até `100%` — a animação move a faixa da esquerda para a direita em loop de 1.4 segundo.",
"`.esqueleto--imagem { aspect-ratio: 16 / 9 }` — reserva exatamente o espaço da foto do cartão final.",
"`.esqueleto--linha-curta { width: 55% }` — a última linha menor imita o fim natural de um parágrafo.",
"A media query de movimento reduzido desliga o brilho, mantendo apenas os blocos estáticos.",
],
"example2_title": "Aplicando na grade de cursos enquanto a lista carrega",
"example2_context": "A página de cursos busca o catálogo numa API e, enquanto espera, mostra seis cartões esqueleto na mesma grade da vitrine. Quando os dados chegam, cada esqueleto é substituído pelo cartão real sem mudar a altura da página.",
"code2": """<p role="status" class="somente-leitor">Carregando cursos...</p>
<div class="vitrine__grade" aria-hidden="true">
  <article class="cartao">
    <div class="esqueleto esqueleto--imagem"></div>
    <div class="cartao__corpo">
      <div class="esqueleto esqueleto--linha" style="width:35%"></div>
      <div class="esqueleto esqueleto--titulo"></div>
      <div class="esqueleto esqueleto--linha"></div>
      <div class="esqueleto esqueleto--linha-curta"></div>
      <div class="cartao__rodape">
        <div class="esqueleto esqueleto--linha" style="width:4rem;height:1.5rem"></div>
        <div class="esqueleto esqueleto--botao"></div>
      </div>
    </div>
  </article>
  <!-- repita o cartão esqueleto até completar a grade -->
</div>

<style>
.somente-leitor {
  position: absolute;
  width: 1px; height: 1px;
  overflow: hidden;
  clip-path: inset(50%);
  white-space: nowrap;
}
</style>""",
"example2_explanation": "O esqueleto mora dentro da mesma estrutura de cartão e da mesma grade da vitrine, então a troca pelo conteúdo real não desloca nada. O aria-hidden esconde os blocos decorativos dos leitores de tela, enquanto o parágrafo com role status anuncia o carregamento de forma educada. Repetir o cartão seis vezes preenche a primeira dobra e comunica a quantidade aproximada de resultados.",
"hands_on": [
"Crie skeleton.html com uma grade de seis cartões esqueleto usando a estrutura da vitrine.",
"Observe a onda de brilho atravessando todos os blocos e ajuste a duração para 0.8s e depois para 2s, comparando a sensação.",
"Substitua um cartão esqueleto pelo cartão real da aula 77 e confira se a altura da linha da grade não muda.",
"Ative a emulação de prefers-reduced-motion nas ferramentas do navegador e verifique que o brilho para.",
"Troque o shimmer por um pulsar de opacidade simples e decida qual combina mais com uma interface escura.",
"Reduza o contraste dos blocos para um cinza bem claro e avalie se o esqueleto continua perceptível sem gritar.",
],
"exercise": "Monte o esqueleto de uma lista de notícias: três itens horizontais com miniatura quadrada à esquerda, título de duas linhas, linha de resumo e linha curta com data. Inclua o aviso acessível de carregamento e a pausa da animação para movimento reduzido.",
"solution_code": """<p role="status" class="somente-leitor">Carregando notícias...</p>
<div class="lista-esqueleto" aria-hidden="true">
  <article class="noticia-esqueleto">
    <div class="esqueleto noticia-esqueleto__foto"></div>
    <div class="noticia-esqueleto__textos">
      <div class="esqueleto esqueleto--titulo"></div>
      <div class="esqueleto esqueleto--linha"></div>
      <div class="esqueleto esqueleto--linha"></div>
      <div class="esqueleto esqueleto--linha-curta"></div>
    </div>
  </article>
  <!-- repita o item mais duas vezes -->
</div>

<style>
.lista-esqueleto { display: grid; gap: 1.25rem; max-width: 44rem; }
.noticia-esqueleto { display: flex; gap: 1rem; }
.noticia-esqueleto__foto { width: 7rem; height: 7rem; flex: none; }
.noticia-esqueleto__textos {
  display: flex; flex-direction: column; gap: 0.625rem; flex: 1;
}
</style>""",
"solution_explanation": "Cada item imita a notícia real: miniatura quadrada fixa, título mais alto e linhas de resumo com a última curta. O flex com a foto em flex: none impede que ela encolha em telas estreitas, igual ao layout final. Critério de acerto: ao trocar pelos itens reais, nada salta de posição, e o aviso de carregamento existe para leitores de tela.",
"challenge": "Crie o esqueleto completo de um perfil de usuário, com capa larga, avatar circular sobreposto, nome, bio de três linhas e grade de fotos. Depois sincronize o brilho de todos os blocos usando o mesmo atraso negativo para a onda parecer única na página inteira.",
"common_error": "O erro mais comum é o esqueleto ter tamanho diferente do conteúdo final, causando um salto de layout quando os dados chegam — justamente o problema que ele deveria evitar. Outro deslize é deixar o esqueleto visível para leitores de tela como dezenas de elementos vazios. Diagnóstico: alterne entre esqueleto e conteúdo real algumas vezes; se qualquer elemento mudar de lugar, ajuste proporções e alturas até a troca ficar invisível.",
"quiz": [
{"question": "Por que o esqueleto reduz a espera percebida?", "answer": "Porque mostra a silhueta do conteúdo, sinalizando que a página está quase pronta.", "explanation": "Em vez de tela em branco, o usuário vê a estrutura chegando e tolera melhor a espera."},
{"question": "Como o efeito shimmer é construído?", "answer": "Com um gradiente claro animado atravessando o bloco em loop.", "explanation": "O pseudo-elemento com translateX cria a onda de luz característica."},
{"question": "Como leitores de tela devem tratar o esqueleto?", "answer": "Ignorar os blocos com aria-hidden e ouvir um aviso de carregamento.", "explanation": "O role status anuncia o estado sem despejar elementos decorativos na leitura."},
],
"summary": "Você construiu esqueletos de carregamento com blocos, linhas e avatar, efeito shimmer animado e respeito a movimento reduzido. Aprendeu a espelhar o layout final para evitar saltos e a comunicar o carregamento com acessibilidade. É o estado que separa interfaces pensadas para a rede real das que só funcionam no ambiente do desenvolvedor.",
"next_bridge": "Componentes dominados, hora de compor páginas inteiras. A próxima aula monta o layout de um blog completo, com artigo, barra lateral e lista de posts.",
},
{
"number": 86,
"title": "Layout de blog",
"objective": "Ao final desta aula, você saberá montar o layout completo de um blog, com página inicial de posts em destaque, grade de artigos, página de leitura confortável e barra lateral. Também aprenderá tipografia editorial, largura de linha ideal e navegação entre artigos.",
"explanation": [
"Um blog vive de leitura, então o layout precisa servir ao texto antes de qualquer enfeite. A página inicial costuma abrir com um post em destaque largo, seguido de uma grade de cartões de artigos com capa, categoria, título, resumo e metadados de autor e data. A página do artigo, por sua vez, estreita a coluna para algo entre 65 e 75 caracteres por linha, com fonte um pouco maior, altura de linha generosa e espaçamento consistente entre parágrafos, títulos internos, citações e imagens. Quem lê por dez minutos agradece cada um desses cuidados.",
"A estrutura clássica usa Grid de duas colunas: conteúdo principal ocupando cerca de dois terços e barra lateral com busca, categorias, posts populares e caixa de newsletter. A lateral pode ficar grudada com position: sticky enquanto o artigo rola, mantendo a assinatura da newsletter sempre visível sem interromper a leitura. No celular, tudo empilha numa coluna só e a lateral vai para depois do artigo, porque ninguém abre um post para ver a barra lateral primeiro. A ordem visual precisa respeitar a intenção de quem chegou.",
"A tipografia editorial tem regras próprias: títulos com hierarquia clara e respiro maior acima do que abaixo, para agrupar cada título ao texto que ele introduz; citações destacadas com borda lateral colorida e fonte maior; código e listas com espaçamento próprio; e imagens com legenda discreta. Um índice de tópicos no início de artigos longos, com links âncora, ajuda a navegar e ainda melhora a experiência de quem chega pelo buscador procurando um trecho específico. Detalhes como a capitular, a primeira letra grande, são opcionais e pedem moderação.",
"Por fim, o blog precisa de caminhos de continuidade: ao final do artigo, caixa do autor com foto e bio curta, botões de compartilhamento, artigos relacionados em grade e navegação para o post anterior e o próximo. Esses blocos transformam uma leitura isolada em sessão longa, que é o objetivo de qualquer publicação. Comentários, quando existirem, seguem o mesmo ritmo visual do artigo para não parecerem um site diferente colado no fim da página.",
],
"code": """.blog {
  max-width: 72rem;
  margin-inline: auto;
  padding: 2rem 1.25rem 4rem;
  display: grid;
  grid-template-columns: minmax(0, 1fr) 320px;
  gap: clamp(2rem, 5vw, 4rem);
  align-items: start;
}
.artigo { max-width: 42rem; font-size: 1.125rem; line-height: 1.75; color: #1e293b; }
.artigo h1 {
  font-size: clamp(2rem, 4.5vw, 3rem);
  line-height: 1.15;
  letter-spacing: -0.02em;
  margin: 0.5rem 0 1rem;
}
.artigo h2 { font-size: 1.625rem; margin: 2.5rem 0 0.75rem; line-height: 1.3; }
.artigo p { margin: 0 0 1.375rem; }
.artigo blockquote {
  margin: 2rem 0;
  padding: 0.25rem 0 0.25rem 1.5rem;
  border-left: 4px solid #6d28d9;
  font-size: 1.375rem;
  line-height: 1.5;
  color: #334155;
}
.artigo figure { margin: 2rem 0; }
.artigo img { width: 100%; border-radius: 1rem; display: block; }
.artigo figcaption { font-size: 0.875rem; color: #64748b; margin-top: 0.625rem; text-align: center; }
.meta { display: flex; align-items: center; gap: 0.75rem; color: #64748b; font-size: 0.9375rem; }
.meta img { width: 2.75rem; height: 2.75rem; border-radius: 999px; object-fit: cover; }
.lateral { position: sticky; top: 6rem; display: grid; gap: 1.5rem; }
.lateral__caixa {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 1rem;
  padding: 1.5rem;
}
.lateral__caixa h2 { font-size: 1.0625rem; margin: 0 0 1rem; }
.relacionados {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 1.5rem;
  margin-top: 3rem;
}

@media (max-width: 920px) {
  .blog { grid-template-columns: 1fr; }
  .lateral { position: static; }
  .artigo { max-width: none; }
}""",
"code_explanation": [
"`.blog` com `minmax(0, 1fr) 320px` — conteúdo flexível ao lado da lateral fixa, sem estourar por causa de textos longos.",
"`.artigo { max-width: 42rem; line-height: 1.75 }` — coluna de leitura confortável, com respiro entre linhas.",
"`.artigo h2 { margin: 2.5rem 0 0.75rem }` — mais espaço acima que abaixo, agrupando o título ao texto seguinte.",
"`.artigo blockquote` com borda roxa — citação destacada sem caixa pesada ao redor.",
"`.lateral { position: sticky; top: 6rem }` — a barra lateral acompanha a rolagem do artigo sem sair da tela.",
"Na media query, uma coluna só e lateral estática depois do artigo, respeitando a intenção de leitura no celular.",
],
"example2_title": "Aplicando num blog de receitas da família",
"example2_context": "Um blog de receitas publica histórias e pratos da família. A página do artigo traz foto grande, tempo de preparo em destaque, ingredientes em caixa própria e a barra lateral com as receitas mais acessadas.",
"code2": """<div class="blog">
  <main class="artigo">
    <span class="cartao__categoria">Receitas de domingo</span>
    <h1>O frango assado da vó Cida, sem segredo</h1>
    <p class="meta">
      <img src="cida.jpg" alt="Retrato de dona Cida sorrindo na cozinha">
      <span>Por <strong>Cida Almeida</strong> · 14 de dezembro · 6 min de leitura</span>
    </p>
    <figure>
      <img src="frango.jpg" alt="Frango assado dourado numa travessa de barro">
      <figcaption>O ponto certo: pele dourada e crocante, carne soltando do osso.</figcaption>
    </figure>
    <p>Todo domingo, a casa da vó Cida acordava com cheiro de alho e alecrim...</p>
    <aside class="receita-caixa">
      <h2>Ingredientes</h2>
      <ul>
        <li>1 frango inteiro de cerca de 2 kg</li>
        <li>6 dentes de alho amassados</li>
        <li>2 colheres de manteiga em ponto de pomada</li>
      </ul>
    </aside>
  </main>
  <aside class="lateral">
    <section class="lateral__caixa">
      <h2>Mais acessadas</h2>
      <ol>
        <li><a href="#">Bolo de cenoura com cobertura</a></li>
        <li><a href="#">Feijoada leve de sábado</a></li>
        <li><a href="#">Pão de queijo da fazenda</a></li>
      </ol>
    </section>
  </aside>
</div>

<style>
.receita-caixa {
  background: #fffbeb;
  border: 1px solid #fde68a;
  border-radius: 1rem;
  padding: 1.5rem;
  margin: 2rem 0;
}
.receita-caixa h2 { margin-top: 0; }
</style>""",
"example2_explanation": "A caixa de ingredientes em tom quente se separa visualmente da narrativa, porque quem cozinha volta a ela várias vezes com as mãos ocupadas. Os metadados com foto e tempo de leitura criam confiança e ajudam a decidir se o artigo cabe no momento. A lateral de mais acessadas reaproveita a caixa padrão e fica grudada durante a leitura da receita.",
"hands_on": [
"Crie blog.html com artigo completo: categoria, título, metadados, foto com legenda, três parágrafos, citação e subtítulos.",
"Adicione a barra lateral com busca, categorias e newsletter, e confira o comportamento grudado ao rolar o artigo.",
"Meça a largura da coluna de texto e ajuste o max-width até ficar entre 65 e 75 caracteres por linha.",
"Estreite abaixo de 920 pixels e confirme que a lateral vai para depois do artigo, sem apertar a leitura.",
"Adicione a grade de artigos relacionados ao final usando os cartões da aula 77.",
"Aumente a fonte do artigo para 1.25rem e avalie o impacto na leitura em telas grandes e pequenas.",
],
"exercise": "Monte a página inicial de um blog de viagens: post em destaque largo com foto e título sobreposto ou ao lado, grade com seis cartões de artigos e barra lateral com sobre o autor e categorias. No celular, tudo deve empilhar numa coluna.",
"solution_code": """<div class="blog blog--inicio">
  <main>
    <article class="destaque">
      <img src="lencois.jpg" alt="Lagoas azuis entre dunas de areia branca">
      <div class="destaque__texto">
        <span class="cartao__categoria">Brasil</span>
        <h1>Lençóis Maranhenses: o roteiro de 4 dias</h1>
        <p>Quando ir, onde dormir e quais lagoas valem a caminhada.</p>
        <a class="btn btn--primario" href="#artigo">Ler o roteiro</a>
      </div>
    </article>
    <section class="relacionados">
      <!-- seis cartões de artigo com capa, categoria, título e resumo -->
    </section>
  </main>
  <aside class="lateral">
    <section class="lateral__caixa">
      <h2>Sobre a autora</h2>
      <p>Marina viaja pelo Brasil há dez anos e conta o que os guias não contam.</p>
    </section>
    <section class="lateral__caixa">
      <h2>Categorias</h2>
      <ul>
        <li><a href="#">Praias</a></li>
        <li><a href="#">Montanhas</a></li>
        <li><a href="#">Cidades históricas</a></li>
      </ul>
    </section>
  </aside>
</div>

<style>
.destaque { display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 2rem; align-items: center; }
.destaque img { width: 100%; height: 100%; object-fit: cover; border-radius: 1rem; }
.destaque h1 { font-size: clamp(1.75rem, 3.5vw, 2.5rem); line-height: 1.2; margin: 0.5rem 0; }
@media (max-width: 720px) { .destaque { grid-template-columns: 1fr; } }
</style>""",
"solution_explanation": "O destaque usa grade de duas colunas com a foto maior que o texto, criando o ponto focal da página inicial, e empilha no celular. A grade de relacionados e a lateral reaproveitam integralmente os componentes da aula. Critério de acerto: hierarquia clara entre destaque e demais posts e nenhuma coluna apertada em telas intermediárias.",
"challenge": "Adicione um índice de tópicos grudado dentro do artigo longo, com links âncora e destaque do tópico atual apenas com CSS usando :target. Depois crie o modo de leitura noturna do blog com variáveis de cor trocadas por uma classe no elemento raiz.",
"common_error": "O erro mais comum é deixar a coluna de texto larga demais, com 100 caracteres por linha, porque o contêiner do blog é largo e ninguém limitou o artigo. Outro deslize é a barra lateral aparecer antes do artigo no celular por causa da ordem no HTML. Diagnóstico: leia um parágrafo inteiro no celular e no desktop; se o olho se perde ao voltar para a linha seguinte, a coluna está larga ou a altura de linha está curta.",
"quiz": [
{"question": "Qual largura de linha é considerada confortável para leitura longa?", "answer": "Entre 65 e 75 caracteres por linha.", "explanation": "É a faixa em que o olho encontra a linha seguinte sem esforço, adotada por jornais e livros digitais."},
{"question": "Por que a barra lateral fica depois do artigo no celular?", "answer": "Porque quem abriu o post quer ler o artigo primeiro.", "explanation": "A ordem visual deve respeitar a intenção de quem chegou à página."},
{"question": "Por que o título interno tem mais margem acima do que abaixo?", "answer": "Para agrupar visualmente o título ao texto que ele introduz.", "explanation": "Proximidade comunica pertencimento; o respiro maior separa da seção anterior."},
],
"summary": "Você montou o layout de blog com artigo em coluna de leitura confortável, tipografia editorial, citação destacada, barra lateral grudada e grade de relacionados. Aprendeu a ordenar o empilhamento no celular pela intenção do leitor. É a base de qualquer publicação de conteúdo, do blog pessoal ao portal de notícias.",
"next_bridge": "Do conteúdo para o comércio: a próxima aula monta o layout completo de uma loja virtual, unindo navegação, hero promocional, vitrine, página de produto e carrinho visual.",
},
{
"number": 87,
"title": "Layout de loja virtual",
"objective": "Ao final desta aula, você saberá compor o layout completo de uma loja virtual, com barra de anúncio, navegação com busca e carrinho, hero promocional, categorias, vitrine, página de produto e rodapé. Também aprenderá a hierarquia visual que conduz da descoberta à compra.",
"explanation": [
"Uma loja virtual é uma máquina de conduzir decisões: cada seção empurra o visitante um passo adiante, da descoberta do produto até o botão de comprar. O topo reúne barra de anúncio com frete grátis ou cupom, navegação com busca em destaque e ícone de carrinho com contador de itens. A busca merece largura generosa porque quem procura um produto específico já está perto de comprar; escondê-la atrás de um ícone pequeno no desktop é desperdiçar intenção de compra. No celular, a busca costuma descer para uma linha própria abaixo da marca.",
"Abaixo do topo, o hero promocional apresenta a campanha da estação com chamada e botão para a coleção, seguido de uma faixa de benefícios — frete, troca fácil, parcelamento, compra segura — que responde às objeções clássicas antes que elas apareçam. Depois vêm as categorias em cartões ou círculos clicáveis e a vitrine de produtos em destaque, reaproveitando a grade fluida da aula 81. Seções de prova social, como avaliações de clientes, e uma caixa de newsletter fecham a página inicial antes do rodapé completo com links institucionais e formas de pagamento.",
"A página de produto tem layout próprio e crítico: galeria de fotos à esquerda com miniaturas, e à direita título, avaliação, preço com parcela, seletores de tamanho e cor, campo de quantidade, botão de comprar grande e informações de frete e troca. O botão principal precisa ser o elemento mais visível da tela, e em lojas mobile ele frequentemente gruda na base da tela enquanto a pessoa rola as descrições, para a compra estar sempre a um toque. Abaixo, descrição detalhada, especificações em tabela e produtos relacionados completam a página.",
"Todo esse conjunto precisa de consistência absoluta: mesmos botões, mesmos cartões, mesmos espaçamentos e mesma cor de destaque em todas as telas, porque inconsistência visual gera desconfiança justamente onde o usuário vai digitar o cartão de crédito. Também é essencial prever os estados vazios e de erro — carrinho vazio com convite para continuar comprando, busca sem resultados com sugestões — porque é nesses momentos que a loja perde o cliente ou o reconquista. Montar esse layout é, no fundo, aplicar todos os componentes do curso numa única experiência coerente.",
],
"code": """.anuncio {
  background: #1e1b4b;
  color: #e0e7ff;
  text-align: center;
  padding: 0.625rem 1rem;
  font-size: 0.9375rem;
  font-weight: 600;
}
.loja-topo {
  display: flex; align-items: center; gap: 1.5rem;
  max-width: 80rem; margin-inline: auto;
  padding: 1rem 1.25rem;
}
.busca {
  flex: 1;
  display: flex;
  border: 2px solid #e2e8f0;
  border-radius: 999px;
  overflow: hidden;
}
.busca input {
  flex: 1; border: none; padding: 0.75rem 1.25rem;
  font: inherit; min-width: 0;
}
.busca input:focus { outline: none; }
.busca:focus-within { border-color: #6d28d9; }
.busca button {
  border: none; background: #6d28d9; color: #fff;
  padding: 0 1.5rem; font: inherit; font-weight: 700; cursor: pointer;
}
.carrinho { position: relative; text-decoration: none; font-size: 1.5rem; }
.carrinho__contador {
  position: absolute; top: -0.5rem; right: -0.75rem;
  background: #b91c1c; color: #fff;
  font-size: 0.75rem; font-weight: 800;
  min-width: 1.375rem; height: 1.375rem;
  border-radius: 999px;
  display: grid; place-items: center;
  padding: 0 0.25rem;
}
.beneficios {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  max-width: 80rem; margin-inline: auto;
  padding: 1.5rem 1.25rem;
}
.beneficio {
  display: flex; gap: 0.875rem; align-items: center;
  background: #f8fafc; border: 1px solid #e2e8f0;
  border-radius: 0.875rem; padding: 1rem 1.25rem;
}
.produto-pagina {
  max-width: 80rem; margin-inline: auto;
  padding: 2rem 1.25rem;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: clamp(2rem, 5vw, 4rem);
  align-items: start;
}
.galeria__principal { width: 100%; aspect-ratio: 1; object-fit: cover; border-radius: 1rem; }
.galeria__miniaturas { display: flex; gap: 0.75rem; margin-top: 0.75rem; }
.galeria__miniaturas img {
  width: 4.5rem; height: 4.5rem; object-fit: cover;
  border-radius: 0.625rem; cursor: pointer;
  border: 2px solid transparent;
}
.galeria__miniaturas img.ativa { border-color: #6d28d9; }
.opcoes { display: flex; gap: 0.5rem; flex-wrap: wrap; margin: 0.75rem 0 1.25rem; }
.opcao {
  padding: 0.625rem 1rem;
  border: 1px solid #cbd5e1; border-radius: 0.625rem;
  background: #fff; font: inherit; font-weight: 600; cursor: pointer;
}
.opcao--ativa { border-color: #4c1d95; background: #ede9fe; color: #4c1d95; }
.opcao:disabled { opacity: 0.4; text-decoration: line-through; cursor: not-allowed; }

@media (max-width: 860px) {
  .produto-pagina { grid-template-columns: 1fr; }
  .loja-topo { flex-wrap: wrap; }
  .busca { order: 3; flex-basis: 100%; }
}""",
"code_explanation": [
"`.anuncio` — a faixa superior escura com a oferta ou o frete grátis, primeira coisa que o visitante lê.",
"`.busca` com `border-radius: 999px` e `overflow: hidden` — campo e botão unidos numa pílula só, com foco destacado via `:focus-within`.",
"`.carrinho__contador` absoluto — a bolinha vermelha com a quantidade de itens sobre o ícone do carrinho.",
"`.beneficios` em grade fluida — frete, troca, parcela e segurança se rearranjam conforme a tela.",
"`.produto-pagina` em duas colunas — galeria à esquerda, decisão de compra à direita, empilhando no celular.",
"`.opcao:disabled` riscada — tamanho esgotado continua visível, mas claramente indisponível.",
],
"example2_title": "Aplicando numa loja de tênis de corrida",
"example2_context": "Uma loja especializada em corrida monta a página de um tênis: galeria com quatro ângulos, avaliação, preço com parcela, seletor de numeração com tamanhos esgotados e botão de compra em destaque.",
"code2": """<main class="produto-pagina">
  <section class="galeria">
    <img class="galeria__principal" src="tenis-lateral.jpg"
         alt="Tênis de corrida azul visto de lado">
    <div class="galeria__miniaturas">
      <img class="ativa" src="tenis-lateral.jpg" alt="Vista lateral">
      <img src="tenis-cima.jpg" alt="Vista de cima">
      <img src="tenis-sola.jpg" alt="Detalhe da sola">
      <img src="tenis-pe.jpg" alt="Tênis no pé de um corredor">
    </div>
  </section>
  <section>
    <span class="cartao__categoria">Corrida de rua</span>
    <h1>Tênis Velocity Pro 2</h1>
    <p class="produto__avaliacao">★★★★★ <span>(1.204 avaliações)</span></p>
    <div class="produto__precos">
      <span class="produto__preco-antigo">R$ 899</span>
      <span class="cartao__preco" style="font-size:2rem">R$ 719</span>
    </div>
    <p class="produto__parcela">ou 10x de R$ 71,90 sem juros no cartão</p>
    <p><strong>Numeração</strong></p>
    <div class="opcoes">
      <button class="opcao" type="button">39</button>
      <button class="opcao opcao--ativa" type="button">40</button>
      <button class="opcao" type="button">41</button>
      <button class="opcao" type="button" disabled>42</button>
      <button class="opcao" type="button">43</button>
    </div>
    <button class="btn btn--primario btn--grande" type="button"
            style="width:100%">Adicionar ao carrinho</button>
    <p class="produto__parcela">Frete grátis · Troca em até 30 dias · Envio em 24h</p>
  </section>
</main>""",
"example2_explanation": "A numeração esgotada aparece riscada em vez de sumir, porque o cliente que calça 42 precisa saber que o produto existe e pode voltar ao estoque. O preço grande, a parcela logo abaixo e o botão ocupando a largura toda criam uma coluna de decisão sem distrações. As miniaturas com borda ativa indicam qual foto está ampliada, padrão que qualquer comprador reconhece.",
"hands_on": [
"Crie loja.html com barra de anúncio, topo com marca, busca e carrinho com contador, e a faixa de quatro benefícios.",
"Adicione o hero promocional da aula 80 e a vitrine da aula 81 com oito produtos, formando a página inicial completa.",
"Crie produto.html com galeria, miniaturas, preços, seletor de tamanhos e botão de compra largo.",
"Estreite a janela e confirme que a busca desce para a própria linha e a página de produto empilha com a galeria primeiro.",
"Marque dois tamanhos como esgotados e verifique a leitura do estado riscado e desabilitado.",
"Role a página de produto no celular e avalie se um botão de compra grudado na base ajudaria a conversão.",
],
"exercise": "Monte a página inicial de uma loja de cosméticos naturais: anúncio de frete grátis, topo com busca e carrinho, hero da campanha, faixa de benefícios, categorias em círculos e vitrine com oito produtos. Reaproveite os componentes das aulas anteriores sem reescrever o CSS deles.",
"solution_code": """<p class="anuncio">Frete grátis em compras acima de R$ 149 · Cupom NATURAL10</p>
<header class="loja-topo">
  <a class="marca" href="#">Botânica</a>
  <form class="busca" role="search">
    <input type="search" placeholder="Buscar sérum, sabonete, óleo..."
           aria-label="Buscar produtos">
    <button type="submit">Buscar</button>
  </form>
  <a class="carrinho" href="#carrinho" aria-label="Carrinho com 2 itens">
    🛒<span class="carrinho__contador">2</span>
  </a>
</header>
<section class="beneficios">
  <div class="beneficio"><span>🚚</span><span><strong>Frete grátis</strong><br>acima de R$ 149</span></div>
  <div class="beneficio"><span>↩</span><span><strong>Troca fácil</strong><br>em até 30 dias</span></div>
  <div class="beneficio"><span>💳</span><span><strong>Até 6x</strong><br>sem juros</span></div>
  <div class="beneficio"><span>🔒</span><span><strong>Compra segura</strong><br>dados protegidos</span></div>
</section>
<!-- hero da aula 80, categorias e vitrine da aula 81 entram aqui -->""",
"solution_explanation": "A solução compõe a loja a partir de peças já prontas: anúncio, busca em pílula, carrinho com contador acessível e benefícios que respondem objeções. O aria-label do carrinho inclui a quantidade de itens, porque o número na bolinha sozinho não é anunciado. Critério de acerto: a hierarquia conduz o olho do anúncio à vitrine sem nenhum elemento competindo com o botão de compra.",
"challenge": "Construa a página do carrinho visual: lista de itens com foto, quantidade e subtotal, resumo do pedido grudado ao lado, campo de cupom e botão de finalizar. Depois crie o estado de carrinho vazio com ilustração em CSS e convite para voltar à vitrine.",
"common_error": "O erro mais comum é dar o mesmo peso visual a tudo: anúncio, hero, benefícios e produtos gritando juntos, sem hierarquia, e o botão de comprar sumindo no meio. Outro deslize é esconder a busca no desktop atrás de um ícone. Diagnóstico: afaste-se da tela e aperte os olhos; se você não identificar em dois segundos onde compra e onde busca, a hierarquia precisa ser refeita.",
"quiz": [
{"question": "Por que a busca ganha largura generosa no topo da loja?", "answer": "Porque quem busca um produto específico está perto de comprar.", "explanation": "Facilitar a busca é facilitar a conversão de quem já tem intenção."},
{"question": "Qual a função da faixa de benefícios logo após o hero?", "answer": "Responder objeções clássicas como frete, troca e parcelamento.", "explanation": "Ela remove dúvidas antes que elas virem abandono de carrinho."},
{"question": "Por que o tamanho esgotado continua visível e riscado?", "answer": "Para o cliente saber que o produto existe e pode voltar ao estoque.", "explanation": "Esconder a opção gera dúvida; mostrar indisponível gera espera ou cadastro de aviso."},
],
"summary": "Você compôs o layout de uma loja virtual completa, do anúncio e da busca à vitrine e à página de produto com galeria e seletores. Aprendeu a hierarquia que conduz à compra e a importância dos estados vazios. É a integração de todos os componentes comerciais do curso numa experiência única.",
"next_bridge": "Tantos componentes pedem organização para não virar bagunça. A próxima aula apresenta design tokens e sistema de design, a base que mantém cores, espaços e tipografia coerentes em qualquer tamanho de projeto.",
},
{
"number": 88,
"title": "Design tokens e sistema de design",
"objective": "Ao final desta aula, você saberá organizar cores, espaçamentos, tipografia, raios e sombras em design tokens com variáveis CSS, e entender como um sistema de design mantém componentes coerentes. Também aprenderá a criar temas trocando apenas os valores dos tokens.",
"explanation": [
"Design tokens são os valores fundamentais de uma interface guardados com nome e significado: em vez de espalhar o código hexadecimal do roxo por duzentas regras, você define --cor-primaria uma única vez e todos os componentes apontam para ela. Quando a marca muda o roxo, muda um lugar só. O mesmo vale para espaçamentos, tamanhos de fonte, raios de canto e sombras: uma escala nomeada, como --espaco-1 até --espaco-8, substitui números mágicos sorteados a cada tela e cria o ritmo visual que separa um produto profissional de um conjunto de páginas parecidas.",
"Tokens bem desenhados têm camadas. Na base ficam os valores crus, a paleta completa de roxos e cinzas; acima, os tokens semânticos dizem para que servem: --cor-fundo, --cor-superficie, --cor-texto, --cor-texto-suave, --cor-borda. Os componentes usam apenas a camada semântica, e é isso que torna o tema escuro quase gratuito: basta redefinir os tokens semânticos dentro de uma classe ou media query, e botões, cartões e painéis inteiros trocam de aparência sem que nenhuma regra de componente seja tocada. Você já viu variáveis e temas antes; agora eles viram arquitetura.",
"Um sistema de design é mais que tokens: é o catálogo vivo dos componentes construídos sobre eles, com estados, variações e regras de uso documentadas. Botões, cartões, campos, modais e tabelas das aulas anteriores formam exatamente esse catálogo. A documentação, mesmo que seja uma página simples mostrando cada componente em todos os estados, impede que cada tela nova reinvente o botão e garante que uma correção num lugar beneficie o produto inteiro. Times grandes mantêm bibliotecas assim; times de uma pessoa ganham o mesmo benefício em escala menor.",
"Adotar tokens exige disciplina inicial: resistir ao valor solto, nomear pelo significado e não pela aparência — --cor-perigo em vez de --vermelho, porque um dia o perigo pode ser laranja — e manter as escalas curtas, pois token demais vira outra bagunça. O retorno aparece na primeira mudança global: ajustar o raio de canto de todos os componentes, escurecer o texto suave para passar num teste de contraste ou lançar o tema escuro viram tarefas de minutos. É a diferença entre manter um site e manter um sistema.",
],
"code": """:root {
  /* Paleta crua */
  --roxo-100: #ede9fe;
  --roxo-600: #6d28d9;
  --roxo-800: #4c1d95;
  --cinza-100: #f1f5f9;
  --cinza-300: #cbd5e1;
  --cinza-600: #475569;
  --cinza-900: #0f172a;

  /* Tokens semânticos */
  --cor-primaria: var(--roxo-600);
  --cor-primaria-forte: var(--roxo-800);
  --cor-fundo: #ffffff;
  --cor-superficie: #ffffff;
  --cor-superficie-suave: var(--cinza-100);
  --cor-texto: var(--cinza-900);
  --cor-texto-suave: var(--cinza-600);
  --cor-borda: #e2e8f0;
  --cor-perigo: #b91c1c;
  --cor-sucesso: #047857;

  /* Espaçamento e forma */
  --espaco-1: 0.25rem;
  --espaco-2: 0.5rem;
  --espaco-3: 0.75rem;
  --espaco-4: 1rem;
  --espaco-6: 1.5rem;
  --espaco-8: 2rem;
  --raio-p: 0.5rem;
  --raio-m: 0.75rem;
  --raio-g: 1rem;
  --sombra-cartao: 0 2px 8px rgb(15 23 42 / 0.06);
  --sombra-elevada: 0 16px 32px rgb(15 23 42 / 0.12);
}

.tema-escuro {
  --cor-fundo: #0f172a;
  --cor-superficie: #1e293b;
  --cor-superficie-suave: #1e293b;
  --cor-texto: #f1f5f9;
  --cor-texto-suave: #94a3b8;
  --cor-borda: #334155;
  --sombra-cartao: 0 2px 8px rgb(0 0 0 / 0.4);
}

body { background: var(--cor-fundo); color: var(--cor-texto); }
.cartao {
  background: var(--cor-superficie);
  border: 1px solid var(--cor-borda);
  border-radius: var(--raio-g);
  box-shadow: var(--sombra-cartao);
}
.cartao__texto { color: var(--cor-texto-suave); }
.btn--primario { background: var(--cor-primaria); }
.btn--primario:hover { background: var(--cor-primaria-forte); }""",
"code_explanation": [
"A paleta crua guarda os valores; nenhum componente deveria apontar direto para --roxo-600.",
"Os tokens semânticos traduzem intenção: --cor-texto-suave diz onde usar, não qual é a cor.",
"A escala de espaçamento em múltiplos cria ritmo: todo respiro da interface sai de oito valores conhecidos.",
"`.tema-escuro` redefine só os tokens semânticos — nenhum componente precisa de regra nova para o tema funcionar.",
"`body`, `.cartao` e `.btn--primario` consomem tokens, provando que a troca de tema atravessa o sistema inteiro.",
"Sombras também são tokens, porque no tema escuro elas precisam ficar mais profundas para continuar visíveis.",
],
"example2_title": "Aplicando na identidade de uma rede de academias",
"example2_context": "Uma rede de academias usa verde-limão energético sobre fundo escuro no aplicativo e fundo claro no site institucional. Com tokens, os mesmos componentes atendem aos dois contextos trocando apenas a camada semântica.",
"code2": """:root {
  --lima-400: #a3e635;
  --lima-500: #84cc16;
  --cor-primaria: var(--lima-500);
  --cor-primaria-forte: var(--lima-400);
  --cor-sobre-primaria: #1a2e05;
  --raio-g: 1.25rem;
}
.btn--primario {
  background: var(--cor-primaria);
  color: var(--cor-sobre-primaria);
  border-radius: var(--raio-g);
}
.btn--primario:hover { background: var(--cor-primaria-forte); }
.indicador__valor { color: var(--cor-primaria-forte); }""",
"example2_explanation": "O token --cor-sobre-primaria resolve um problema real: sobre verde-limão claro, texto branco some, então o botão usa texto verde bem escuro com contraste alto. Como a decisão mora no token, nenhum componente precisa lembrar dessa exceção. O raio maior, definido uma vez, deixa botões e cartões com a cara esportiva da marca em todas as telas.",
"hands_on": [
"Crie tokens.css com a paleta, os tokens semânticos e as escalas de espaçamento e raio da aula.",
"Refatore o botão e o cartão das aulas anteriores para consumirem apenas tokens, sem nenhum valor de cor solto.",
"Adicione a classe tema-escuro ao body e confira se botões, cartões e textos trocam de aparência juntos.",
"Troque --cor-primaria de roxo para azul e observe a interface inteira mudar com uma única edição.",
"Procure no seu CSS valores repetidos de padding e margin e substitua cada um pelo token de espaçamento correspondente.",
"Monte uma página de catálogo mostrando botões, cartão, campo e alerta em todos os estados, como documentação do sistema.",
],
"exercise": "Defina os tokens de uma cafeteria artesanal: paleta quente de marrons e creme, tokens semânticos de fundo, superfície, texto e primária, escala de espaçamento e raios. Aplique nos botões e cartões e crie a variação de tema escuro noturno do cardápio digital.",
"solution_code": """:root {
  --cafe-100: #f5efe6;
  --cafe-500: #92400e;
  --cafe-700: #78350f;
  --creme: #fffaf3;
  --cor-primaria: var(--cafe-500);
  --cor-primaria-forte: var(--cafe-700);
  --cor-fundo: var(--creme);
  --cor-superficie: #ffffff;
  --cor-texto: #292524;
  --cor-texto-suave: #78716c;
  --cor-borda: #e7ddd0;
  --espaco-2: 0.5rem;
  --espaco-4: 1rem;
  --espaco-6: 1.5rem;
  --raio-m: 0.75rem;
  --raio-g: 1rem;
}
.tema-noturno {
  --cor-fundo: #1c1917;
  --cor-superficie: #292524;
  --cor-texto: #f5f0e8;
  --cor-texto-suave: #a8a29e;
  --cor-borda: #44403c;
  --cor-primaria: #d97706;
  --cor-primaria-forte: #f59e0b;
}
body { background: var(--cor-fundo); color: var(--cor-texto); }
.btn--primario { background: var(--cor-primaria); border-radius: var(--raio-m); }
.cartao {
  background: var(--cor-superficie);
  border: 1px solid var(--cor-borda);
  border-radius: var(--raio-g);
  padding: var(--espaco-6);
}""",
"solution_explanation": "A paleta quente sustenta a identidade da cafeteria e o tema noturno clareia a cor primária, porque marrom escuro sobre fundo escuro perderia contraste. Todos os componentes consomem tokens semânticos, então a troca de tema é só trocar a classe. Critério de acerto: nenhum valor de cor solto fora da definição dos tokens.",
"challenge": "Adicione tokens de tipografia, com escala de tamanhos e pesos, e tokens de movimento, com durações e curvas de transição. Depois documente o sistema numa página de catálogo com amostras de cor, escala de espaçamento e cada componente em seus estados.",
"common_error": "O erro mais comum é nomear tokens pela aparência, como --azul-claro, e depois não saber onde usar cada um quando o tema muda. Outro deslize é criar token para cada valor que aparece uma única vez, inflando o sistema. Diagnóstico: se você precisa abrir o arquivo de tokens para decidir qual usar num botão novo, os nomes semânticos estão fracos; renomeie pelo papel que cada valor cumpre.",
"quiz": [
{"question": "Qual a diferença entre token cru e token semântico?", "answer": "O cru guarda o valor da paleta; o semântico diz para que ele serve.", "explanation": "Componentes usam o semântico, e é isso que permite trocar temas sem tocar nos componentes."},
{"question": "Por que nomear --cor-perigo em vez de --vermelho?", "answer": "Porque o nome deve descrever o significado, não a aparência atual.", "explanation": "Se a marca trocar o perigo para laranja, o nome continua fazendo sentido em todo o código."},
{"question": "O que um sistema de design tem além dos tokens?", "answer": "O catálogo de componentes com estados, variações e regras de uso.", "explanation": "Tokens são a base; o sistema é o conjunto documentado que impede reinvenções a cada tela."},
],
"summary": "Você organizou a interface em design tokens com camadas crua e semântica, escalas de espaçamento, raio e sombra, e tema escuro por redefinição de valores. Entendeu o sistema de design como catálogo vivo de componentes sobre essa base. É a arquitetura que mantém projetos grandes coerentes e fáceis de mudar.",
"next_bridge": "Tokens organizam os valores; falta organizar os nomes e os arquivos. A próxima aula apresenta a nomenclatura BEM e a estrutura de CSS que escala sem virar guerra de seletores.",
},
{
"number": 89,
"title": "Organização do CSS e nomenclatura BEM",
"objective": "Ao final desta aula, você saberá nomear classes com a metodologia BEM, organizar o CSS em arquivos e camadas previsíveis e evitar os conflitos de especificidade que travam projetos grandes. Também aprenderá a refatorar um CSS bagunçado sem quebrar a página.",
"explanation": [
"Todo projeto começa com um arquivo de estilos pequeno e termina, se ninguém cuidar, num labirinto onde ninguém ousa apagar nada com medo de quebrar uma tela distante. A nomenclatura BEM ataca a raiz do problema dando a cada classe um nome que declara seu papel: Bloco, o componente independente, como .cartao; Elemento, a parte interna ligada ao bloco por dois sublinhados, como .cartao__titulo; e Modificador, a variação ligada por dois hífens, como .cartao--destaque. Você já usou esse padrão nas aulas de componentes; agora ele vira método consciente.",
"A grande virtude do BEM é a especificidade plana: quase tudo é uma única classe, então nenhuma regra vence outra por ser mais específica, e a ordem no arquivo volta a ser previsível. Some isso à regra de nunca estilizar por elemento solto dentro de componente — nada de .cartao h3, prefira .cartao__titulo — e o CSS de um componente pode ser movido, reutilizado ou apagado sem efeitos colaterais. Quando um elemento aparece em contextos diferentes, ele ganha sua própria classe de bloco, em vez de herdar estilos por acidente de um ancestral.",
"A organização dos arquivos segue a mesma lógica de camadas: primeiro os tokens e a base, com reset e tipografia; depois os componentes, um arquivo por componente em projetos grandes; por fim utilitários pontuais e ajustes de página. Em projetos pequenos, um único arquivo com seções comentadas nessa ordem já resolve. Ferramentas de camadas da cascata, o @layer que você viu antes, formalizam essa ordem e protegem os componentes de serem atropelados por utilitários, ou o contrário, conforme a intenção do time.",
"Refatorar um CSS herdado pede método: inventarie as classes usadas no HTML, identifique componentes que se repetem, renomeie um de cada vez seguindo BEM e teste a página a cada passo, em vez de reescrever tudo de uma vez. Regras mortas, que não casam com nenhum elemento, podem ser removidas com ajuda das ferramentas do navegador. O objetivo não é pureza teórica, é poder mudar uma tela sem medo. Um CSS organizado é o que permite ao projeto crescer de uma landing page para uma loja inteira sem recomeçar do zero.",
],
"code": """/* ===== Base e tokens ===== */
:root {
  --cor-primaria: #6d28d9;
  --cor-texto: #0f172a;
  --cor-texto-suave: #475569;
  --cor-borda: #e2e8f0;
}
* { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; color: var(--cor-texto); }

/* ===== Bloco: cartão ===== */
.cartao {
  display: flex;
  flex-direction: column;
  background: #fff;
  border: 1px solid var(--cor-borda);
  border-radius: 1rem;
  overflow: hidden;
}
.cartao__midia { aspect-ratio: 16 / 9; }
.cartao__midia img { width: 100%; height: 100%; object-fit: cover; display: block; }
.cartao__corpo { padding: 1.25rem; display: flex; flex-direction: column; gap: 0.5rem; flex: 1; }
.cartao__titulo { font-size: 1.25rem; margin: 0; }
.cartao__texto { color: var(--cor-texto-suave); margin: 0; }
.cartao__rodape { margin-top: auto; display: flex; justify-content: space-between; align-items: center; }

/* Modificadores do bloco */
.cartao--destaque { border-color: var(--cor-primaria); box-shadow: 0 16px 32px rgb(109 40 217 / 0.15); }
.cartao--horizontal { flex-direction: row; }
.cartao--horizontal .cartao__midia { aspect-ratio: auto; width: 40%; }

/* ===== Bloco: botão ===== */
.btn {
  display: inline-flex; align-items: center; justify-content: center;
  padding: 0.75rem 1.25rem; border-radius: 0.625rem;
  font: inherit; font-weight: 600; cursor: pointer;
  border: 2px solid transparent; text-decoration: none;
}
.btn--primario { background: var(--cor-primaria); color: #fff; }
.btn--secundario { background: #fff; color: var(--cor-primaria); border-color: var(--cor-borda); }

/* ===== Utilitários ===== */
.texto-centro { text-align: center; }
.oculto-visualmente {
  position: absolute; width: 1px; height: 1px;
  overflow: hidden; clip-path: inset(50%); white-space: nowrap;
}""",
"code_explanation": [
"As seções comentadas declaram a ordem do arquivo: base, componentes e utilitários, sempre nessa sequência.",
"`.cartao__titulo` em vez de `.cartao h3` — o estilo pertence à classe, não à posição no HTML, e sobrevive a mudanças de marcação.",
"`.cartao--destaque` e `.cartao--horizontal` — modificadores alteram só o que muda, sem duplicar o bloco inteiro.",
"`.cartao--horizontal .cartao__midia` — uma das poucas descendências aceitáveis: o modificador ajustando seu próprio elemento.",
"`.btn--primario` segue o mesmo padrão, então quem lê o HTML prevê o CSS sem abrir o arquivo.",
"`.oculto-visualmente` como utilitário nomeado evita repetir o truque de acessibilidade em cada componente.",
],
"example2_title": "Refatorando o menu de um restaurante",
"example2_context": "O site de um restaurante tinha classes como .item1, .preco-vermelho e regras do tipo div ul li span. A refatoração para BEM nomeia o bloco cardápio, seus elementos e o modificador de prato do chef.",
"code2": """<!-- Antes: nomes sem significado e seletores frágeis -->
<!-- <div class="item1"><span class="preco-vermelho">R$ 58</span></div> -->

<ul class="cardapio">
  <li class="cardapio__prato cardapio__prato--chef">
    <div>
      <h3 class="cardapio__nome">Risoto de cogumelos</h3>
      <p class="cardapio__descricao">Arroz arbóreo, parmesão e azeite trufado.</p>
    </div>
    <span class="cardapio__preco">R$ 58</span>
  </li>
  <li class="cardapio__prato">
    <div>
      <h3 class="cardapio__nome">Peixe do dia grelhado</h3>
      <p class="cardapio__descricao">Com legumes da estação e molho de limão.</p>
    </div>
    <span class="cardapio__preco">R$ 64</span>
  </li>
</ul>

<style>
.cardapio { list-style: none; margin: 0; padding: 0; display: grid; gap: 1rem; }
.cardapio__prato {
  display: flex; justify-content: space-between; gap: 1.5rem;
  padding: 1.25rem; border: 1px solid var(--cor-borda); border-radius: 0.875rem;
}
.cardapio__prato--chef { border-color: #d97706; background: #fffbeb; }
.cardapio__nome { margin: 0 0 0.25rem; font-size: 1.125rem; }
.cardapio__descricao { margin: 0; color: var(--cor-texto-suave); }
.cardapio__preco { font-weight: 800; font-size: 1.125rem; white-space: nowrap; }
</style>""",
"example2_explanation": "Cada nome agora conta onde o elemento vive e o que ele é: cardapio__preco dispensa comentários e sobrevive a qualquer reorganização do HTML. O prato do chef é um modificador que só muda borda e fundo, sem duplicar o layout do item. Se o cardápio for reutilizado numa página de delivery, o bloco inteiro viaja junto, sem depender de ancestrais.",
"hands_on": [
"Pegue o CSS de um exercício antigo e liste todas as classes, marcando quais são blocos, elementos e modificadores.",
"Renomeie um componente inteiro para BEM, atualizando HTML e CSS juntos, e teste a página em seguida.",
"Procure seletores com descendência de elementos, como .cartao h3, e substitua por classes de elemento.",
"Reorganize seu arquivo nas seções base, componentes e utilitários, movendo regras sem alterá-las.",
"Apague temporariamente o CSS de um componente e confirme que nenhum outro componente quebra junto.",
"Crie um modificador novo para um componente existente usando só a classe --variacao, sem tocar nas regras originais.",
],
"exercise": "Refatore o CSS de uma lista de depoimentos que usa classes como .box, .nome-azul e seletores div p. Reescreva com BEM: bloco depoimento, elementos foto, texto, nome e cargo, e modificador destaque para o depoimento principal.",
"solution_code": """<figure class="depoimento depoimento--destaque">
  <img class="depoimento__foto" src="marina.jpg" alt="Retrato de Marina Souza">
  <blockquote class="depoimento__texto">
    <p>Em três meses saí do zero e consegui meu primeiro trabalho como
    desenvolvedora. As aulas práticas fizeram toda a diferença.</p>
  </blockquote>
  <figcaption>
    <span class="depoimento__nome">Marina Souza</span>
    <span class="depoimento__cargo">Desenvolvedora júnior</span>
  </figcaption>
</figure>

<style>
.depoimento {
  display: grid; gap: 1rem; justify-items: center; text-align: center;
  padding: 2rem; border: 1px solid var(--cor-borda); border-radius: 1rem;
  margin: 0;
}
.depoimento--destaque { background: #f5f3ff; border-color: #c4b5fd; }
.depoimento__foto {
  width: 4.5rem; height: 4.5rem; border-radius: 999px; object-fit: cover;
}
.depoimento__texto { margin: 0; font-size: 1.125rem; line-height: 1.65; }
.depoimento__texto p { margin: 0; }
.depoimento__nome { display: block; font-weight: 800; }
.depoimento__cargo { color: var(--cor-texto-suave); font-size: 0.9375rem; }
</style>""",
"solution_explanation": "Os nomes antigos descreviam aparência e posição; os novos descrevem papel dentro do bloco, e o destaque virou modificador econômico. A estrutura semântica com figure, blockquote e figcaption acompanha a organização visual. Critério de acerto: mover o depoimento para outra página, levando só seu bloco de CSS, sem quebrar nem ser quebrado por nada.",
"challenge": "Divida um CSS grande em arquivos por camada — tokens, base, componentes e utilitários — e importe todos com @import ou camadas @layer na ordem certa. Depois documente as convenções de nome do projeto num arquivo LEIAME curto, como um time faria.",
"common_error": "O erro mais comum é criar elementos de elementos, como .cartao__corpo__titulo, que amarra o nome à estrutura exata do HTML e quebra na primeira reorganização. No BEM, elemento é sempre filho direto do bloco no nome, mesmo que no HTML esteja aninhado. Outro deslize é usar modificador sozinho, sem a classe base, e o componente perder todos os estilos estruturais.",
"quiz": [
{"question": "O que cada parte de .cartao__titulo--grande significa?", "answer": "Bloco cartao, elemento titulo, modificador grande.", "explanation": "Dois sublinhados ligam o elemento e dois hífens ligam o modificador, sempre nessa leitura."},
{"question": "Por que o BEM evita guerras de especificidade?", "answer": "Porque quase todas as regras usam uma única classe.", "explanation": "Com especificidade plana, quem vence é a ordem no arquivo, que é previsível."},
{"question": "Qual o problema de .cartao__corpo__titulo?", "answer": "Elemento de elemento amarra o nome à estrutura do HTML.", "explanation": "O correto é .cartao__titulo, filho do bloco no nome mesmo se aninhado na marcação."},
],
"summary": "Você aprendeu a nomear com BEM, manter especificidade plana, organizar o CSS em camadas e refatorar código herdado um componente por vez. O resultado é um CSS que pode crescer, ser movido e ser apagado sem medo. É a disciplina que sustenta os projetos finais e qualquer trabalho em equipe.",
"next_bridge": "Organizado, o CSS também precisa ser leve e rápido. A próxima aula trata de performance e manutenção: o que pesa, o que bloqueia a renderização e como enxugar sem perder o visual.",
},
{
"number": 90,
"title": "Performance e manutenção do CSS",
"objective": "Ao final desta aula, você saberá identificar o que torna o CSS lento ou pesado, reduzir arquivo e regras mortas, carregar fontes e estilos sem bloquear a página e animar apenas propriedades baratas. Também aprenderá rotinas de manutenção para o CSS não apodrecer com o tempo.",
"explanation": [
"CSS raramente é o maior peso de uma página, mas ele tem um poder especial: enquanto a folha de estilos principal não chega, o navegador não pinta nada, porque não sabe como a página deve parecer. Por isso, a primeira regra de performance é manter o CSS crítico pequeno e no caminho rápido: um arquivo enxuto, sem importar dezenas de outros com @import em cadeia, que serializa os downloads. Em páginas grandes, técnicas de CSS crítico embutem no HTML apenas os estilos da primeira dobra e carregam o restante depois, mas para a maioria dos projetos um arquivo bem organizado e comprimido resolve.",
"O peso morto é o segundo vilão. Projetos acumulam regras de componentes que não existem mais, frameworks inteiros importados para usar três classes e seletores duplicados escritos por pessoas diferentes. A manutenção periódica remove o que não casa com nenhum elemento, usando a cobertura de código das ferramentas do navegador, e a compressão automática no servidor reduz o arquivo a uma fração do tamanho. Fontes também pesam: cada peso e estilo de uma família é um arquivo a mais, então carregue só os que a página realmente usa e declare font-display: swap para o texto aparecer com fonte substituta enquanto a definitiva baixa.",
"Na hora de animar, nem toda propriedade custa o mesmo. Animar transform e opacity é barato, porque o navegador resolve na placa gráfica sem recalcular o layout; animar width, height, top ou margin força o recálculo da página inteira a cada quadro e produz aquela animação travada em aparelhos modestos. O mesmo raciocínio vale para sombras gigantes e desfoques em áreas enormes, que custam pintura cara. A regra prática: movimento com transform, surgimento com opacity e o restante, só com motivo muito bom e teste em aparelho fraco.",
"Manutenção é o outro lado da performance: um CSS que ninguém entende apodrece, ganha remendos com !important e especificidade crescente até ficar impossível de mudar. As defesas você já conhece — tokens, BEM, camadas e componentes isolados — somadas a hábitos simples: apagar o CSS junto quando um componente sai da página, revisar o arquivo a cada funcionalidade nova e resistir ao !important, que quase sempre indica um problema de organização disfarçado de solução rápida. Performance e manutenção são a mesma virtude vista de dois ângulos: respeito por quem usa e por quem vai manter.",
],
"code": """/* 1. Fontes: só os pesos usados, com troca imediata */
@font-face {
  font-family: "Inter";
  src: url("inter-var.woff2") format("woff2");
  font-weight: 400 800;
  font-display: swap;
}

/* 2. Animação barata: transform e opacity */
.cartao { transition: transform 200ms ease, box-shadow 200ms ease; }
.cartao:hover { transform: translateY(-4px); }

/* Evite: animar width, height, top, margin em loop ou hover */

/* 3. Imagens e mídia sem salto de layout */
img, video { max-width: 100%; height: auto; }
.cartao__midia { aspect-ratio: 16 / 9; background: #e2e8f0; }

/* 4. Contenção: isola o custo de renderização de listas longas */
.item-lista { content-visibility: auto; contain-intrinsic-size: auto 120px; }

/* 5. Movimento respeitoso e barato */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
  }
}""",
"code_explanation": [
"`@font-face` com fonte variável e `font-display: swap` — um arquivo só para vários pesos e texto visível desde o início.",
"A transição do cartão usa `transform`, resolvido na placa gráfica sem recalcular o layout a cada quadro.",
"`aspect-ratio` na mídia reserva o espaço da imagem e elimina o salto de layout quando ela carrega.",
"`content-visibility: auto` faz o navegador pular a renderização de itens fora da tela em listas muito longas.",
"A media query de movimento reduzido encurta animações para quem pediu menos movimento no sistema.",
"O comentário sobre width e margin registra a regra para o próximo desenvolvedor, que pode ser você daqui a seis meses.",
],
"example2_title": "Aplicando na faxina do site de uma pousada",
"example2_context": "O site de uma pousada acumulou anos de remendos: três arquivos de estilo, fontes com seis pesos e animações de largura no menu. A faxina reduziu o CSS pela metade sem mudar um pixel do visual.",
"code2": """<!-- Antes: três arquivos e fontes pesadas -->
<!-- <link rel="stylesheet" href="estilo.css"> -->
<!-- <link rel="stylesheet" href="novo.css"> -->
<!-- <link rel="stylesheet" href="ajustes-final2.css"> -->

<!-- Depois: um arquivo organizado, fontes enxutas -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="css/principal.css">

<style>
/* Menu que deslizava animando width: caro e travado */
.menu-lateral {
  transform: translateX(-100%);
  transition: transform 240ms ease;
}
.menu-lateral.aberto { transform: translateX(0); }
</style>""",
"example2_explanation": "Unir os três arquivos eliminou downloads em série e regras duplicadas que se anulavam; o preconnect aquece a conexão com o servidor de fontes antes do pedido. Trocar a animação de width por transform acabou com o travamento do menu em celulares modestos. Nada mudou visualmente, mas a página passou a pintar muito mais cedo.",
"hands_on": [
"Abra as ferramentas do navegador, aba de rede, recarregue sua página e anote o tamanho e o tempo do CSS.",
"Use a cobertura de código para listar regras não utilizadas numa página e remova as de componentes inexistentes.",
"Conte quantos pesos de fonte seu projeto carrega e elimine os que nenhuma regra utiliza.",
"Troque uma animação de width ou margin por transform equivalente e compare a fluidez no celular.",
"Adicione aspect-ratio às imagens de uma grade e observe o fim dos saltos durante o carregamento.",
"Procure por !important no seu CSS e tente resolver cada caso com organização em vez de força bruta.",
],
"exercise": "Faça a auditoria de performance do CSS de um projeto seu ou de exercício: liste tamanho do arquivo, regras mortas encontradas, fontes carregadas, animações caras e usos de !important. Corrija pelo menos três itens e registre o antes e o depois.",
"solution_code": """/* Auditoria — página inicial da loja
   Antes: 3 arquivos, 148 KB, 6 pesos de fonte, 14 !important
   Depois: 1 arquivo, 61 KB, 2 pesos, 0 !important            */

/* Correção 1: fonte variável única com swap */
@font-face {
  font-family: "Inter";
  src: url("inter-var.woff2") format("woff2");
  font-weight: 400 800;
  font-display: swap;
}

/* Correção 2: banner animava height; agora usa transform */
.banner { transform: translateY(-8px); opacity: 0; transition: transform 240ms ease, opacity 240ms ease; }
.banner.visivel { transform: none; opacity: 1; }

/* Correção 3: preço não precisa mais de !important,
   porque o componente ganhou classe própria */
.produto__preco { color: #b91c1c; font-weight: 800; }""",
"solution_explanation": "O relatório mostra o método: medir antes, corrigir os itens de maior impacto e medir depois, sem tocar no visual. Fonte variável, animação por transform e o fim do !important atacam peso, fluidez e manutenção ao mesmo tempo. Critério de acerto: números registrados e nenhuma mudança visual indesejada nas páginas auditadas.",
"challenge": "Separe o CSS crítico da primeira dobra de uma landing page, embuta esse trecho no HTML e carregue o restante de forma assíncrona. Meça o tempo até a primeira pintura antes e depois nas ferramentas do navegador e compare os resultados.",
"common_error": "O erro mais comum é otimizar no escuro, apagando regras por achismo e quebrando páginas que ninguém testou, ou importar um framework inteiro para usar dois componentes. Outro deslize é animar propriedades de layout e culpar o aparelho do usuário pelo travamento. Diagnóstico: meça primeiro com as ferramentas do navegador, corrija o maior item e meça de novo; performance sem medição é superstição.",
"quiz": [
{"question": "Por que o CSS bloqueia a primeira pintura da página?", "answer": "Porque o navegador espera os estilos para saber como desenhar o conteúdo.", "explanation": "Sem o CSS, ele mostraria a página sem formatação e depois redesenharia tudo, causando um salto feio."},
{"question": "Quais propriedades são baratas de animar e por quê?", "answer": "Transform e opacity, resolvidas na placa gráfica.", "explanation": "Elas não forçam recálculo de layout nem repintura completa a cada quadro."},
{"question": "O que o uso frequente de !important geralmente indica?", "answer": "Um problema de organização e especificidade no CSS.", "explanation": "Ele força a vitória de uma regra em vez de corrigir a estrutura que causou o conflito."},
],
"summary": "Você aprendeu a manter o CSS leve e rápido: arquivo enxuto sem cadeias de importação, fontes mínimas com swap, regras mortas removidas e animações apenas com transform e opacity. Viu também que manutenção e performance caminham juntas, sustentadas por tokens, BEM e componentes isolados. É o cuidado que mantém o projeto saudável por anos.",
"next_bridge": "Quando algo sai do lugar, é preciso investigar com método. A próxima aula ensina auditoria de layout e depuração no navegador, usando o inspetor como ferramenta principal de trabalho.",
},
{
"number": 91,
"title": "Auditoria de layout e depuração no navegador",
"objective": "Ao final desta aula, você saberá investigar problemas de layout com as ferramentas do navegador: inspecionar elementos, ler o modelo de caixa, descobrir qual regra vence, testar larguras e encontrar o culpado por rolagem horizontal. Também aprenderá um roteiro de auditoria repetível.",
"explanation": [
"Depurar layout é trabalho de detetive, e o inspetor do navegador é o laboratório. Ao selecionar um elemento, o painel de estilos mostra todas as regras que casam com ele, com as sobrescritas riscadas, e o painel calculado revela o valor final de cada propriedade e de onde ele veio. O diagrama do modelo de caixa desenha conteúdo, padding, borda e margem com números exatos, respondendo em segundos à pergunta mais comum do CSS: por que este elemento está maior do que eu pedi. Quem aprende a ler esses painéis para de chutar e começa a diagnosticar.",
"Os suspeitos habituais formam uma lista curta. Rolagem horizontal indesejada quase sempre nasce de um elemento mais largo que a tela: imagem sem max-width, grade com colunas fixas, elemento posicionado para fora ou largura de 100vw somada à barra de rolagem. Espaçamento misterioso costuma ser margem colapsada, espaço em branco entre elementos inline ou um gap esquecido. Elemento sobreposto aponta para z-index sem contexto de empilhamento ou pai sem position relative. E estilo que não aplica geralmente é especificidade, regra posterior vencendo ou simples erro de digitação no nome da classe.",
"As ferramentas oferecem atalhos poderosos: o modo de dispositivo simula larguras de celular e tablet; o realce de grade e flex desenha as trilhas e os espaços sobre a página; a régua e as guias medem distâncias; e editar valores ao vivo, com setas do teclado para ajustar pixel a pixel, permite testar a correção antes de tocar no arquivo. Também dá para forçar estados como hover e foco num elemento, para inspecionar estilos que só aparecem na interação, e desativar declarações uma a uma com as caixas de seleção, isolando a regra culpada por eliminação.",
"Uma auditoria completa segue roteiro: percorrer a página nas larguras de celular, tablet e desktop procurando vazamentos e sobreposições; navegar só com o teclado conferindo foco visível e ordem lógica; testar com zoom de 200 por cento, como faz quem tem baixa visão; verificar contraste dos textos principais; e simular movimento reduzido e tema escuro quando existirem. Registrar cada achado com largura, elemento e regra responsável transforma a auditoria em lista de correções objetivas, em vez de uma sensação vaga de que algo está errado. Esse método é o que separa o amador que remenda do profissional que resolve.",
],
"code": """/* Kit de diagnóstico temporário — remova depois de usar */

/* 1. Revela todos os elementos e seus limites */
* { outline: 1px solid rgb(255 0 0 / 0.35) !important; }

/* 2. Caça o culpado da rolagem horizontal:
      aplique e procure quem vaza da borda direita */
html, body { overflow-x: hidden; } /* só para confirmar o sintoma */

/* 3. Destaca imagens sem tamanho reservado */
img:not([width]):not([height]) { outline: 3px dashed orange !important; }

/* 4. Mostra áreas clicáveis pequenas demais */
a, button { outline: 1px dashed rgb(0 0 255 / 0.5); }

/* Correções típicas encontradas na auditoria */
img, video, iframe { max-width: 100%; }
body { overflow-x: clip; }
.secao { scroll-margin-top: 5rem; } /* âncoras sob o cabeçalho fixo */""",
"code_explanation": [
"O contorno vermelho em tudo desenha o limite de cada caixa e revela na hora quem está maior que o pai.",
"Esconder o overflow horizontal confirma o sintoma, mas a correção de verdade é achar e consertar o elemento que vaza.",
"Imagens sem width e height ganham contorno laranja, porque são candidatas a causar salto de layout.",
"Contornar links e botões expõe áreas clicáveis pequenas demais para o dedo no celular.",
"`overflow-x: clip` no body é a rede de segurança final, sem criar contêiner de rolagem como o hidden faz.",
"`scroll-margin-top` impede que o cabeçalho fixo cubra o título ao navegar por âncoras.",
],
"example2_title": "Aplicando na caça a uma rolagem horizontal fantasma",
"example2_context": "A página inicial de uma imobiliária ganhava rolagem horizontal só no celular. O roteiro de auditoria encontrou um selo posicionado para fora do cartão e uma grade com coluna fixa larga demais.",
"code2": """/* Antes: o selo vazava 12px para fora da tela */
.cartao__selo { position: absolute; right: -12px; top: 12px; }

/* Antes: grade fixa estourava em telas de 360px */
.grade-imoveis { display: grid; grid-template-columns: 340px 340px; }

/* Depois da auditoria */
.cartao { overflow: hidden; }
.cartao__selo { position: absolute; right: 12px; top: 12px; }
.grade-imoveis {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(min(320px, 100%), 1fr));
  gap: 1.5rem;
}
body { overflow-x: clip; }""",
"example2_explanation": "O selo com right negativo foi desenhado para o desktop e ninguém testou no celular, onde ele empurrava a página 12 pixels para o lado. A grade de colunas fixas somava 680 pixels mais o espaço, impossível numa tela de 360. As correções tratam a causa, selo para dentro e grade fluida com teto de 100 por cento, e o overflow-x: clip fica apenas como cinto de segurança.",
"hands_on": [
"Abra uma página sua, clique com o botão direito num elemento e escolha inspecionar; localize o diagrama do modelo de caixa.",
"No painel de estilos, desative e reative declarações com as caixas de seleção e observe o efeito ao vivo.",
"Force o estado hover num botão pelo inspetor e leia quais regras mudam sem precisar do mouse.",
"Ative o modo de dispositivo em 360 pixels e percorra a página procurando vazamentos e textos apertados.",
"Aplique temporariamente o contorno vermelho universal e identifique o elemento mais largo da página.",
"Use o realce de grade numa seção com Grid e confira trilhas, espaços e áreas desenhados sobre o layout.",
],
"exercise": "Faça a auditoria completa de uma página de exercício em três larguras, 360, 768 e 1280 pixels, registrando pelo menos cinco achados com elemento, problema e correção aplicada. Inclua um teste de navegação só com teclado e um de zoom em 200 por cento.",
"solution_code": """/* Relatório de auditoria — página da vitrine
   360px: grade de produtos vazava 24px (coluna fixa de 384px)
          -> trocada por minmax(min(240px, 100%), 1fr)
   360px: botão Comprar com 32px de altura (toque difícil)
          -> padding vertical aumentado para 0.75rem
   768px: menu e busca se sobrepunham
          -> busca desce para linha própria abaixo de 860px
   1280px: título do hero com linha de 95 caracteres
          -> max-width de 18ch no título
   Teclado: foco invisível nos filtros
          -> outline âmbar em :focus-visible
   Zoom 200%: tabela empurrava a página de lado
          -> contêiner com overflow-x: auto                */

.vitrine__grade {
  grid-template-columns: repeat(auto-fill, minmax(min(240px, 100%), 1fr));
}
.filtro:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
.hero__titulo { max-width: 18ch; }""",
"solution_explanation": "O relatório amarra cada achado à largura em que ele aparece e à correção correspondente, que é o formato útil para quem vai consertar depois. Repare que nenhum problema exigiu redesenhar a página: eram ajustes pontuais de grade, padding, foco e contêiner. Critério de acerto: repetir a auditoria depois das correções e não encontrar nenhum dos cinco itens.",
"challenge": "Audite um site real que você usa, sem alterar nada, e produza um relatório com capturas mentais dos problemas em celular e desktop, classificando cada um por gravidade. Depois escolha o mais grave e escreva a correção em CSS como se fosse enviar ao time do site.",
"common_error": "O erro mais comum é corrigir o sintoma em vez da causa: esconder o overflow horizontal com hidden no body e declarar vitória, enquanto o elemento continua vazando e cortando conteúdo. Outro deslize é testar só na largura do próprio monitor. Diagnóstico: se a correção envolve esconder algo, provavelmente o culpado continua lá; encontre o elemento, entenda por que ele vaza e corrija a origem.",
"quiz": [
{"question": "Onde o inspetor mostra qual regra venceu e quais foram sobrescritas?", "answer": "No painel de estilos, com as declarações perdedoras riscadas.", "explanation": "E o painel calculado mostra o valor final e a origem de cada propriedade."},
{"question": "Quais são os culpados mais comuns da rolagem horizontal?", "answer": "Elemento mais largo que a tela, grade fixa, imagem sem max-width ou item posicionado para fora.", "explanation": "A lista curta de suspeitos acelera o diagnóstico antes de qualquer chute."},
{"question": "Por que testar com zoom de 200 por cento faz parte da auditoria?", "answer": "Porque é como muitas pessoas com baixa visão usam a página.", "explanation": "Nesse zoom, o layout precisa se comportar como numa tela estreita, sem perda de conteúdo."},
],
"summary": "Você aprendeu a depurar layout com o inspetor: modelo de caixa, regras vencedoras e riscadas, estados forçados, modo de dispositivo e realce de grade e flex. Montou um roteiro de auditoria em várias larguras, com teclado, zoom e contraste. É o método que transforma problemas misteriosos em correções objetivas.",
"next_bridge": "Com as ferramentas dominadas, as próximas três aulas revisam os pilares do curso. A primeira revisita seletores e cascata, a base sobre a qual todo o resto se apoia.",
},
{
"number": 92,
"title": "Revisão de seletores e cascata",
"objective": "Nesta revisão, você consolidará seletores de elemento, classe, id e atributo, combinadores, pseudo-classes e pseudo-elementos, e o funcionamento da cascata com origem, camadas, especificidade e ordem. O objetivo é prever, sem testar, qual regra vence em qualquer disputa.",
"explanation": [
"Seletores são o sistema de endereçamento do CSS: eles dizem a quais elementos cada regra se aplica. O repertório completo inclui elemento, classe, id e atributo, combinadores de descendente, filho, irmão adjacente e irmãos gerais, e as pseudo-classes que descrevem estado e posição, como hover, focus, nth-child, not, is, where e has. A escolha do seletor é também uma decisão de manutenção: classes nomeadas pelo papel, no espírito do BEM, vencem seletores longos que descrevem a árvore inteira, porque sobrevivem a reorganizações do HTML e mantêm a especificidade baixa e previsível.",
"Quando duas regras disputam a mesma propriedade no mesmo elemento, a cascata decide em etapas. Primeiro a origem e a importância: estilos do autor vencem os do navegador, e o !important inverte prioridades dentro da mesma origem. Depois vêm as camadas declaradas com @layer, em que a ordem das camadas vence a especificidade das regras dentro delas. Só então entra a especificidade clássica, contada em três colunas — ids, classes e atributos e pseudo-classes, elementos e pseudo-elementos — e, em caso de empate total, vence a regra que aparece por último no arquivo.",
"A herança completa o quadro: propriedades de texto, como cor, fonte e altura de linha, descem dos pais para os filhos automaticamente, enquanto propriedades de caixa, como margem, borda e fundo, não herdam. Saber disso explica por que definir a fonte no body resolve a página inteira e por que o fundo de um cartão não vaza para os filhos. As palavras-chave inherit, initial, unset e revert permitem forçar ou desfazer a herança pontualmente, ferramentas úteis ao integrar componentes de terceiros.",
"Dominar esse conjunto é o que permite ler um CSS desconhecido e prever o resultado antes de abrir o navegador, habilidade central de quem mantém sistemas. O exercício mental é sempre o mesmo: quais regras casam com este elemento, em que camadas estão, qual a especificidade de cada uma e quem aparece por último. Se você responde a essas quatro perguntas sem hesitar, a cascata deixou de ser mistério e virou instrumento. As próximas revisões aplicam a mesma consolidação ao layout e à responsividade.",
],
"code": """/* Especificidade em disputa: quem vence? */
p { color: #334155; }                    /* 0 ids, 0 classes, 1 elemento */
.texto { color: #475569; }               /* 0, 1, 0 */
.artigo .texto { color: #1e293b; }       /* 0, 2, 0 */
#introducao { color: #4c1d95; }          /* 1, 0, 0 — vence todos acima */

/* :where tem especificidade zero; :is assume a do argumento maior */
:where(.artigo, .pagina) p { line-height: 1.7; }
:is(.artigo, #destaque) p { margin-bottom: 1.25rem; }

/* Camadas: a ordem das camadas vence a especificidade interna */
@layer base, componentes, utilitarios;
@layer componentes {
  .cartao .cartao__titulo { color: #0f172a; }
}
@layer utilitarios {
  .titulo-roxo { color: #6d28d9; } /* vence, mesmo menos específica */
}

/* Seletores modernos em uso real */
.menu a[aria-current="page"] { font-weight: 700; }
.lista li:nth-child(odd) { background: #f8fafc; }
.campo:has(input:invalid) { border-color: #b91c1c; }
.botao:not(:disabled):hover { filter: brightness(1.08); }
.artigo p:first-of-type::first-line { font-weight: 600; }""",
"code_explanation": [
"A escada de cores mostra a contagem de especificidade: um único id vence qualquer quantidade de classes.",
"`:where` não soma especificidade, ideal para regras de base fáceis de sobrescrever depois.",
"`:is` assume a especificidade do argumento mais forte, detalhe que surpreende quem não conhece a regra.",
"Nas camadas, `.titulo-roxo` vence `.cartao .cartao__titulo` porque utilitarios foi declarada depois de componentes.",
"`:has(input:invalid)` estiliza o pai a partir do estado do filho, o antigo seletor impossível do CSS.",
"`:not(:disabled):hover` combina negação e estado para o hover só valer em botões ativos.",
],
"example2_title": "Aplicando na disputa de um título de promoção",
"example2_context": "Numa loja, o título de um cartão em promoção precisava ficar vermelho, mas continuava roxo. A investigação revelou uma regra antiga com id vencendo a classe nova, e a correção foi reorganizar, não forçar.",
"code2": """/* Regra antiga, escondida no arquivo */
#vitrine .cartao__titulo { color: #4c1d95; }

/* Tentativa nova, que perdia a disputa */
.cartao--promocao .cartao__titulo { color: #b91c1c; }

/* Correção: remover o id da regra antiga e usar camadas */
@layer componentes, promocoes;
@layer componentes {
  .cartao__titulo { color: #0f172a; }
}
@layer promocoes {
  .cartao--promocao .cartao__titulo { color: #b91c1c; }
}""",
"example2_explanation": "O id na regra antiga dava a ela especificidade inalcançável para a classe de promoção, e a tentação seria responder com !important, escalando a guerra. A correção profissional remove a causa: seletor simples na camada de componentes e a variação numa camada posterior, que vence pela ordem declarada. O próximo desenvolvedor entende a intenção sem precisar contar especificidade.",
"hands_on": [
"Escreva cinco regras disputando a cor de um mesmo parágrafo e preveja a vencedora antes de abrir o navegador.",
"Confira sua previsão no inspetor, observando quais declarações aparecem riscadas.",
"Reescreva a disputa usando @layer e veja a ordem das camadas inverter o resultado.",
"Teste :where e :is com os mesmos argumentos e compare a especificidade no painel de estilos.",
"Use :has para destacar um cartão que contém um selo de desconto, sem adicionar classe extra.",
"Pegue um CSS antigo seu e elimine todos os seletores com id, substituindo por classes equivalentes.",
],
"exercise": "Dado um menu em que o link ativo deveria ficar roxo e negrito, mas permanece cinza por causa de regras antigas com id e descendência longa, reescreva o CSS usando classes BEM e camadas, sem nenhum !important, e explique por que a nova versão vence.",
"solution_code": """/* Antes: guerra de especificidade
   #topo nav ul li a { color: #64748b; }
   #topo nav ul li a.ativo { color: #64748b; }  */

/* Depois: classes planas e camadas declaradas */
@layer base, componentes;
@layer base {
  .menu__link { color: #64748b; text-decoration: none; font-weight: 500; }
}
@layer componentes {
  .menu__link[aria-current="page"] { color: #4c1d95; font-weight: 700; }
}""",
"solution_explanation": "A versão nova troca a cadeia de ancestrais por uma classe de elemento e usa o atributo aria-current como gancho do estado ativo, que já existia por acessibilidade. A camada de componentes, declarada depois da base, garante a vitória sem contar especificidade. Critério de acerto: nenhum id, nenhum !important e o link ativo roxo e negrito em qualquer página que reuse o menu.",
"challenge": "Monte uma página de laboratório com dez disputas de cascata diferentes, incluindo herança, camadas, :is, :where e ordem no arquivo, cada uma com sua previsão escrita em comentário. Depois confira todas no inspetor e corrija as previsões erradas explicando o motivo.",
"common_error": "O erro mais comum nesta revisão é responder a uma regra que perde com especificidade maior ou !important, em vez de encontrar e corrigir a regra antiga que está vencendo. Cada escalada torna a próxima correção mais difícil. Diagnóstico: no inspetor, olhe a declaração vencedora e pergunte se ela deveria existir daquele jeito; quase sempre a correção é enfraquecer a vencedora, não fortalecer a perdedora.",
"quiz": [
{"question": "Qual é a ordem de decisão da cascata?", "answer": "Origem e importância, camadas, especificidade e, por fim, ordem no arquivo.", "explanation": "A especificidade só entra depois que origem e camadas já decidiram o que puderam."},
{"question": "Por que :where é útil em regras de base?", "answer": "Porque tem especificidade zero e é fácil de sobrescrever.", "explanation": "Componentes e utilitários vencem a base sem precisar de seletores fortes."},
{"question": "Quais propriedades herdam automaticamente dos pais?", "answer": "As de texto, como cor, fonte e altura de linha.", "explanation": "Propriedades de caixa, como margem e borda, não herdam e precisam ser declaradas em cada elemento."},
],
"summary": "Você revisou o repertório de seletores, a contagem de especificidade, o papel das camadas e da herança, e o método de prever a regra vencedora. Reforçou também a disciplina de corrigir a regra forte demais em vez de escalar a guerra. Essa base sustenta todo o layout que vem a seguir.",
"next_bridge": "Seletores revisados, a próxima revisão consolida as duas grandes ferramentas de layout: Flexbox para uma dimensão e Grid para duas, e o critério para escolher entre elas.",
},
{
"number": 93,
"title": "Revisão de Flexbox e Grid",
"objective": "Nesta revisão, você consolidará Flexbox e Grid, sabendo escolher a ferramenta certa para cada problema, alinhar em qualquer eixo e combinar os dois no mesmo layout. Também revisará os padrões mais usados: barra de navegação, grade de cartões, painel e centralização.",
"explanation": [
"A pergunta que organiza esta revisão é simples: o layout é de uma dimensão ou de duas? Flexbox distribui itens ao longo de um eixo, linha ou coluna, e brilha quando o conteúdo manda no tamanho: barras de navegação, fileiras de botões, listas de etiquetas, o interior de um cartão. Grid controla linhas e colunas ao mesmo tempo e brilha quando a estrutura manda: grades de produtos, painéis com áreas nomeadas, páginas com lateral. Na prática, os dois se combinam o tempo todo — um Grid de cartões em que cada cartão é um Flexbox em coluna, dentro de uma página cujo esqueleto é Grid.",
"No Flexbox, os conceitos que precisam estar na ponta da língua são o eixo principal e o transversal, que trocam de lugar conforme flex-direction; justify-content distribuindo no eixo principal; align-items alinhando no transversal; gap substituindo margens entre itens; flex-wrap permitindo a quebra; e o trio grow, shrink e basis decidindo como cada item cresce, encolhe e parte de qual tamanho. A margem automática continua sendo o truque elegante para empurrar um item para a extremidade ou ancorar o rodapé do cartão, sem contas.",
"No Grid, o essencial é definir trilhas com fr, minmax e repeat, posicionar itens por linhas ou áreas nomeadas e alinhar com as mesmas propriedades de justify e align, agora também na forma de conteúdo inteiro com place-items. A grade fluida com auto-fill e minmax dispensa media queries para o número de colunas, e as áreas nomeadas tornam layouts complexos legíveis. Saber que fr distribui o espaço que sobra depois dos tamanhos fixos e dos gaps evita a surpresa clássica de colunas que não somam o esperado.",
"Os padrões que você deve reconhecer de imediato: centralização perfeita com grid e place-items: center ou flex nos dois eixos; barra com itens nas extremidades usando space-between; cartão com rodapé ancorado usando coluna flexível e margin-top: auto; grade de produtos fluida; painel com áreas; e página com lateral fixa e conteúdo fluido usando minmax(0, 1fr). Se diante de um desenho novo você classifica cada região como fluxo de uma dimensão ou estrutura de duas, a escolha da ferramenta deixa de ser tentativa e erro e vira leitura do problema.",
],
"code": """/* Padrão 1: centralização perfeita */
.centralizado { display: grid; place-items: center; min-height: 60svh; }

/* Padrão 2: barra com extremidades (Flexbox, uma dimensão) */
.barra {
  display: flex; align-items: center;
  justify-content: space-between; gap: 1rem;
}
.barra__acoes { display: flex; gap: 0.75rem; margin-left: auto; }

/* Padrão 3: grade fluida de cartões (Grid, duas dimensões) */
.grade {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(min(260px, 100%), 1fr));
  gap: 1.5rem;
}

/* Padrão 4: cartão flexível dentro da grade */
.cartao { display: flex; flex-direction: column; }
.cartao__corpo { flex: 1; display: flex; flex-direction: column; }
.cartao__rodape { margin-top: auto; }

/* Padrão 5: página com lateral (Grid com áreas) */
.pagina {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 320px;
  grid-template-areas: "conteudo lateral";
  gap: 3rem;
}
.pagina__conteudo { grid-area: conteudo; }
.pagina__lateral { grid-area: lateral; }

/* Padrão 6: itens que crescem na proporção certa */
.campo-busca { flex: 1 1 16rem; min-width: 0; }
.botao-fixo { flex: none; }""",
"code_explanation": [
"`place-items: center` resolve a centralização nos dois eixos numa declaração só, o padrão mais pedido do CSS.",
"A barra usa Flexbox porque os itens têm tamanhos próprios e só precisam se distribuir numa linha.",
"`margin-left: auto` empurra as ações para a direita mesmo se a barra ganhar itens novos no meio.",
"A grade fluida com `minmax(min(260px, 100%), 1fr)` nunca estoura em telas menores que 260 pixels.",
"Grid por fora e Flexbox por dentro é a combinação padrão: estrutura da página em grade, interior do cartão em coluna flexível.",
"`flex: 1 1 16rem` com `min-width: 0` deixa o campo crescer e encolher sem empurrar o botão para fora.",
],
"example2_title": "Aplicando na página de um evento com agenda",
"example2_context": "A página de um congresso combina hero centralizado, agenda em grade de dois dias, palestrantes em grade fluida e barra de inscrição grudada. Cada região pede uma ferramenta, e a leitura do problema decide.",
"code2": """<section class="centralizado evento-hero">
  <div>
    <h1>Congresso de Design 2026</h1>
    <p>Dois dias, 24 palestras, uma comunidade inteira.</p>
    <a class="btn btn--primario btn--grande" href="#inscricao">Garantir vaga</a>
  </div>
</section>
<section class="agenda">
  <article class="agenda__dia">
    <h2>Sexta-feira</h2>
    <ul>
      <li><time>09:00</time> Abertura e boas-vindas</li>
      <li><time>10:30</time> Sistemas de design na prática</li>
    </ul>
  </article>
  <article class="agenda__dia">
    <h2>Sábado</h2>
    <ul>
      <li><time>09:00</time> Acessibilidade sem desculpas</li>
      <li><time>11:00</time> Encerramento e premiação</li>
    </ul>
  </article>
</section>

<style>
.evento-hero { text-align: center; background: #2e1065; color: #fff; }
.agenda {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(320px, 100%), 1fr));
  gap: 1.5rem;
  max-width: 72rem; margin-inline: auto; padding: 3rem 1.25rem;
}
.agenda__dia {
  background: #f8fafc; border: 1px solid #e2e8f0;
  border-radius: 1rem; padding: 1.5rem;
}
.agenda__dia li {
  display: flex; gap: 1rem; padding: 0.625rem 0;
  border-bottom: 1px solid #e2e8f0;
}
.agenda__dia time { font-weight: 800; color: #4c1d95; flex: none; }
</style>""",
"example2_explanation": "O hero é centralização pura, resolvida com Grid de um item; a agenda é estrutura de duas colunas que empilha sozinha, resolvida com grade fluida; e cada linha de horário é fluxo de uma dimensão, hora fixa e título fluido, resolvida com Flexbox. Nenhuma escolha foi gosto pessoal: cada região declarou sua natureza e a ferramenta seguiu.",
"hands_on": [
"Desenhe no papel três telas conhecidas e classifique cada região como uma ou duas dimensões antes de codar.",
"Reimplemente a barra de navegação e a grade de produtos usando só os padrões desta revisão.",
"Centralize um cartão de login na tela com Grid e depois com Flexbox, comparando o código dos dois.",
"Monte um cartão com rodapé ancorado e coloque quatro deles numa grade com textos de tamanhos diferentes.",
"Crie uma página com lateral usando áreas nomeadas e mova a lateral para a esquerda trocando só o desenho das áreas.",
"Force um item flexível a não encolher além do conteúdo e corrija com min-width: 0, entendendo o motivo.",
],
"exercise": "Construa a seção de planos de um serviço com três cartões lado a lado no desktop e empilhados no celular, o do meio destacado e mais alto, cada um com lista de recursos e botão ancorado na base. Use Grid por fora e Flexbox por dentro, justificando a escolha em comentários.",
"solution_code": """<section class="planos">
  <article class="plano">
    <h3>Essencial</h3>
    <p class="plano__preco">R$ 29<span>/mês</span></p>
    <ul class="plano__recursos">
      <li>Até 3 projetos</li>
      <li>Suporte por e-mail</li>
    </ul>
    <a class="btn btn--secundario" href="#assinar">Assinar</a>
  </article>
  <article class="plano plano--destaque">
    <h3>Profissional</h3>
    <p class="plano__preco">R$ 59<span>/mês</span></p>
    <ul class="plano__recursos">
      <li>Projetos ilimitados</li>
      <li>Suporte prioritário</li>
      <li>Relatórios avançados</li>
    </ul>
    <a class="btn btn--primario" href="#assinar">Assinar</a>
  </article>
  <article class="plano">
    <h3>Equipe</h3>
    <p class="plano__preco">R$ 119<span>/mês</span></p>
    <ul class="plano__recursos">
      <li>Tudo do Profissional</li>
      <li>Até 10 membros</li>
    </ul>
    <a class="btn btn--secundario" href="#assinar">Assinar</a>
  </article>
</section>

<style>
/* Grid por fora: estrutura de colunas iguais que empilha sozinha */
.planos {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr));
  gap: 1.5rem;
  align-items: stretch;
  max-width: 64rem; margin-inline: auto; padding: 3rem 1.25rem;
}
/* Flexbox por dentro: coluna com botão ancorado na base */
.plano {
  display: flex; flex-direction: column; gap: 1rem;
  background: #fff; border: 1px solid #e2e8f0;
  border-radius: 1rem; padding: 2rem;
}
.plano--destaque {
  border-color: #6d28d9;
  box-shadow: 0 20px 40px rgb(109 40 217 / 0.18);
}
.plano__preco { font-size: 2.25rem; font-weight: 800; margin: 0; }
.plano__preco span { font-size: 1rem; color: #64748b; }
.plano__recursos { margin: 0; padding-left: 1.25rem; display: grid; gap: 0.5rem; }
.plano .btn { margin-top: auto; }
</style>""",
"solution_explanation": "A grade garante colunas iguais e empilhamento automático; a coluna flexível interna ancora os botões na mesma altura apesar das listas diferentes, e o destaque vem de borda e sombra, sem quebrar o alinhamento. Critério de acerto: em qualquer largura, os três botões alinhados e nenhum cartão esticado de forma estranha.",
"challenge": "Recrie a página inicial de um aplicativo de música usando apenas os seis padrões da revisão, nomeando em comentários qual padrão cada região usa. Depois inverta: tente resolver tudo só com Flexbox e anote onde o código ficou mais frágil.",
"common_error": "O erro mais comum é usar Grid para fileiras simples, criando trilhas que brigam com o conteúdo, ou Flexbox para grades, com larguras percentuais e margens calculadas na mão. Outro clássico é esquecer que itens flexíveis não encolhem abaixo do conteúdo sem min-width: 0, causando vazamentos misteriosos. Diagnóstico: pergunte se o layout é de uma ou duas dimensões; a resposta escolhe a ferramenta quase sempre.",
"quiz": [
{"question": "Qual pergunta decide entre Flexbox e Grid?", "answer": "Se o layout é de uma dimensão ou de duas.", "explanation": "Fluxo ao longo de um eixo pede Flexbox; linhas e colunas ao mesmo tempo pedem Grid."},
{"question": "Como ancorar o rodapé de um cartão na base?", "answer": "Coluna flexível com margin-top: auto no rodapé.", "explanation": "A margem automática absorve o espaço sobrando e empurra o rodapé para baixo."},
{"question": "Por que itens flexíveis às vezes vazam do contêiner?", "answer": "Porque não encolhem abaixo do tamanho do conteúdo sem min-width: 0.", "explanation": "O tamanho mínimo automático protege o conteúdo; zerá-lo permite o encolhimento."},
],
"summary": "Você revisou Flexbox e Grid como ferramentas complementares, os padrões mais usados de cada um e o critério de uma versus duas dimensões para escolher. Combinou grade por fora com coluna flexível por dentro, o arranjo mais comum das interfaces reais. Layout deixou de ser tentativa e erro para virar leitura do problema.",
"next_bridge": "A terceira revisão consolida a responsividade: mobile-first, media e container queries, imagens fluidas e tipografia que acompanha a tela.",
},
{
"number": 94,
"title": "Revisão de responsividade",
"objective": "Nesta revisão, você consolidará a estratégia mobile-first, media queries, container queries, unidades fluidas, imagens responsivas e pontos de quebra baseados no conteúdo. O objetivo é uma página que funcione com dignidade de 320 pixels a um monitor ultrawide.",
"explanation": [
"Responsividade não é fazer a página caber no celular; é ela se reorganizar com intenção em cada tamanho. A estratégia mobile-first escreve primeiro o layout da tela estreita, que é o mais simples e o mais usado, e adiciona complexidade com media queries de largura mínima conforme o espaço cresce. Isso inverte o trabalho: em vez de desfazer um layout de desktop apertado, você constrói camadas sobre uma base sólida, e aparelhos fracos baixam e processam menos regras desnecessárias. Os pontos de quebra nascem do conteúdo — quando a linha de texto fica longa demais ou os cartões apertam — e não dos tamanhos de aparelhos da moda.",
"As unidades fluidas fazem o ajuste fino entre os pontos de quebra: porcentagens e fr distribuem espaço, clamp limita tamanhos de fonte e espaçamentos entre um mínimo e um máximo, e as unidades de viewport, com suas variantes modernas svh e dvh, medem a tela real dos celulares com barras dinâmicas. Tipografia fluida com clamp dispensa media queries para títulos, e espaçamentos com clamp mantêm o ritmo proporcional. O resultado é um layout que respira continuamente, sem saltos bruscos a cada ponto de quebra.",
"As container queries mudaram o jogo dos componentes: em vez de responder à largura da janela, o cartão responde à largura do espaço onde ele está, então o mesmo componente aparece horizontal na área principal e vertical na barra lateral, sem classes extras. Somadas às media queries, que continuam cuidando do esqueleto da página, elas completam o sistema: a página responde à tela, o componente responde ao seu contêiner. Imagens acompanham com max-width, aspect-ratio e object-fit, e vídeos e tabelas ganham seus contêineres próprios de proporção e rolagem.",
"Por fim, responsividade também é entrada e contexto: áreas de toque de pelo menos 44 pixels, nada essencial escondido atrás de hover, orientação paisagem testada, zoom de 200 por cento sem perda e preferências do usuário respeitadas, como movimento reduzido, tema escuro e contraste. A auditoria da aula 91 é o instrumento que verifica tudo isso. Quem revisa esses pontos entrega páginas que funcionam no aparelho real das pessoas, e não só no monitor de quem desenvolveu.",
],
"code": """/* Mobile-first: base estreita, camadas com min-width */
.pagina { padding: 1rem; }
.grade { display: grid; gap: 1rem; }
.titulo { font-size: clamp(1.75rem, 6vw, 3.25rem); line-height: 1.1; }
.secao { padding-block: clamp(2.5rem, 8vw, 5rem); }

@media (min-width: 640px) {
  .grade { grid-template-columns: repeat(2, 1fr); }
}
@media (min-width: 1024px) {
  .pagina { max-width: 72rem; margin-inline: auto; padding-inline: 1.5rem; }
  .grade { grid-template-columns: repeat(3, 1fr); gap: 1.5rem; }
}

/* Componente que responde ao contêiner, não à janela */
.area-cartao { container-type: inline-size; }
.cartao { display: flex; flex-direction: column; }
@container (min-width: 480px) {
  .cartao { flex-direction: row; }
  .cartao__midia { width: 40%; aspect-ratio: auto; }
}

/* Mídia fluida e altura de tela real */
img, video { max-width: 100%; height: auto; }
.hero { min-height: 80svh; display: grid; align-items: center; }

/* Preferências do usuário */
@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; transition: none !important; }
}""",
"code_explanation": [
"A base sem media query já é o layout do celular; cada min-width adiciona uma camada para telas maiores.",
"`clamp` no título e no espaçamento faz o ajuste contínuo entre os pontos de quebra, sem saltos.",
"Os pontos de 640 e 1024 pixels nasceram do conteúdo: quando os cartões apertam ou sobram, não de modelos de aparelho.",
"`container-type: inline-size` transforma a área do cartão em referência para a container query.",
"O mesmo cartão vira horizontal quando seu espaço passa de 480 pixels, esteja ele onde estiver na página.",
"`80svh` mede a altura visível real do celular, descontando as barras do navegador.",
],
"example2_title": "Aplicando na página de um restaurante com cardápio",
"example2_context": "O site de um restaurante precisa funcionar no celular de quem está na rua procurando onde jantar e no computador de quem planeja uma reserva. A mesma página se reorganiza sem perder o botão de reservar.",
"code2": """.restaurante { padding: 1rem; display: grid; gap: 2rem; }
.pratos { display: grid; gap: 1rem; }
.reserva {
  position: sticky; bottom: 1rem;
  display: flex; gap: 0.75rem;
}
.reserva .btn { flex: 1; padding-block: 1rem; }

@media (min-width: 768px) {
  .pratos { grid-template-columns: repeat(2, 1fr); }
  .reserva { position: static; }
  .reserva .btn { flex: none; padding-inline: 2rem; }
}
@media (min-width: 1100px) {
  .restaurante {
    max-width: 72rem; margin-inline: auto;
    grid-template-columns: minmax(0, 1fr) 340px;
    align-items: start;
  }
  .pratos { grid-template-columns: repeat(2, 1fr); }
}""",
"example2_explanation": "No celular, o botão de reserva gruda na base da tela, sempre ao alcance do polegar enquanto a pessoa lê o cardápio; no desktop, ele volta ao fluxo normal porque há espaço e mouse. Os pratos ganham duas colunas quando cabem, e a página inteira só vira duas colunas com lateral de reservas em telas largas. Cada mudança responde a um problema concreto de uso, não a um número mágico.",
"hands_on": [
"Pegue uma página sua e reescreva o CSS em mobile-first, começando pela largura de 360 pixels.",
"Arraste a largura da janela devagar e anote os pontos em que o conteúdo pede mudança; esses são seus pontos de quebra.",
"Substitua os tamanhos fixos de título e espaçamento por clamp e observe a fluidez entre os pontos.",
"Transforme um cartão em componente de container query e coloque-o na área principal e na lateral ao mesmo tempo.",
"Teste a página com zoom de 200 por cento e corrija qualquer perda de conteúdo ou sobreposição.",
"Confira todas as áreas clicáveis no celular e aumente as que tiverem menos de 44 pixels de altura.",
],
"exercise": "Torne responsiva a página de um curso com hero, grade de módulos, depoimentos e preço: mobile-first, dois pontos de quebra baseados no conteúdo, título fluido com clamp, grade que vai de uma a três colunas e botão de matrícula grudado na base apenas no celular.",
"solution_code": """.curso { padding: 1rem; display: grid; gap: 2.5rem; }
.curso__titulo { font-size: clamp(1.875rem, 6vw, 3.5rem); line-height: 1.1; margin: 0; }
.modulos { display: grid; gap: 1rem; }
.depoimentos { display: grid; gap: 1rem; }
.matricula {
  position: sticky; bottom: 1rem;
  display: flex; align-items: center; gap: 1rem;
  background: #fff; border: 1px solid #e2e8f0; border-radius: 1rem;
  padding: 0.875rem 1rem;
  box-shadow: 0 16px 32px rgb(15 23 42 / 0.14);
}
.matricula .btn { flex: 1; }

@media (min-width: 700px) {
  .modulos { grid-template-columns: repeat(2, 1fr); }
  .depoimentos { grid-template-columns: repeat(2, 1fr); }
}
@media (min-width: 1080px) {
  .curso { max-width: 72rem; margin-inline: auto; padding-inline: 1.5rem; }
  .modulos { grid-template-columns: repeat(3, 1fr); gap: 1.5rem; }
  .depoimentos { grid-template-columns: repeat(3, 1fr); gap: 1.5rem; }
  .matricula { position: static; box-shadow: none; }
  .matricula .btn { flex: none; padding-inline: 2.5rem; }
}""",
"solution_explanation": "A base mobile empilha tudo e gruda a matrícula na base; os pontos de 700 e 1080 pixels aparecem quando módulos e depoimentos pedem mais colunas, não por modelo de aparelho. O título fluido dispensa ajustes intermediários. Critério de acerto: nenhuma largura entre 320 e 1600 pixels com vazamento, aperto ou botão de matrícula inacessível.",
"challenge": "Adicione suporte a orientação paisagem baixa, reduzindo o hero e reorganizando a grade, e uma versão para telas ultrawide que limite a largura de leitura sem deixar faixas vazias estranhas. Depois teste tudo com fontes aumentadas no sistema operacional.",
"common_error": "O erro mais comum é escolher pontos de quebra por modelo de aparelho e descobrir que um tablet novo ou um celular dobrável quebra o layout. Outro deslize é esconder conteúdo essencial no celular com display: none em vez de reorganizar. Diagnóstico: arraste a largura continuamente de 320 a 1600 pixels; qualquer largura em que a página pareça quebrada ou apertada é um ponto de quebra que o conteúdo está pedindo.",
"quiz": [
{"question": "Por que escrever mobile-first em vez de adaptar o desktop?", "answer": "Porque a base simples e mais usada vem primeiro e as camadas só adicionam.", "explanation": "Desfazer um layout largo apertado é mais difícil e gera mais regras que construir sobre a base estreita."},
{"question": "De onde devem nascer os pontos de quebra?", "answer": "Do conteúdo, quando ele aperta, sobra ou perde legibilidade.", "explanation": "Aparelhos mudam todo ano; o comportamento do conteúdo é o critério estável."},
{"question": "Qual a diferença entre media query e container query?", "answer": "A media responde à janela; a container responde ao espaço do componente.", "explanation": "Assim o mesmo cartão se adapta na área principal e na lateral sem classes extras."},
],
"summary": "Você revisou mobile-first, pontos de quebra pelo conteúdo, unidades e tipografia fluidas, container queries, mídia adaptável e respeito às preferências do usuário. O critério final é a página íntegra em qualquer largura, zoom e orientação. Com isso, os três pilares estão consolidados para os projetos.",
"next_bridge": "Revisões concluídas, hora de construir de verdade. A próxima aula é o projeto de uma landing page completa, do cabeçalho ao rodapé, usando tudo o que você aprendeu.",
},
{
"number": 95,
"title": "Projeto: landing page completa",
"objective": "Neste projeto, você construirá uma landing page completa e responsiva, com navegação, hero, benefícios, como funciona, depoimentos, planos, perguntas frequentes e chamada final. O objetivo é integrar componentes, tokens e responsividade numa página pronta para publicar.",
"explanation": [
"Uma landing page tem uma única missão: transformar visitante em cadastro, compra ou contato. Cada seção existe para avançar essa missão ou remover uma objeção. A estrutura clássica que você vai construir começa com navegação enxuta, sem menu cheio de distrações, seguida do hero com promessa, prova social imediata e botão principal. Depois vêm os benefícios traduzidos em resultados para o cliente, a explicação de como funciona em três passos, depoimentos que emprestam credibilidade, os planos com o destaque no recomendado, as perguntas frequentes que desarmam as últimas dúvidas e a chamada final repetindo a ação principal.",
"O projeto integra tudo o que o curso construiu: tokens definem a identidade, botões e cartões são os componentes conhecidos, a grade fluida organiza benefícios e planos, a navegação recolhe no celular e o hero usa tipografia fluida. A disciplina aqui é não inventar componente novo para cada seção: se a página inteira pode ser montada com o sistema existente, ela nasce coerente e rápida de manter. Quando algo realmente novo aparecer, como a faixa de logotipos ou o acordeão de perguntas, ele entra para o catálogo como componente reutilizável.",
"Os detalhes que convertem merecem atenção especial: o botão principal repete o mesmo texto em todas as aparições, para o visitante reconhecer a ação; o preço aparece com a parcela e a garantia ao lado, atacando a objeção do risco; os depoimentos trazem nome, foto e resultado concreto, não elogios genéricos; e as perguntas frequentes respondem às dúvidas reais de quem está quase comprando, como forma de pagamento, prazo e cancelamento. No celular, um botão de ação grudado na base mantém a conversão a um toque durante toda a leitura.",
"Ao final, a página passa pela auditoria da aula 91: larguras de celular a desktop, navegação por teclado, contraste, zoom e movimento reduzido. Também vale medir o peso total e conferir se as imagens têm proporção reservada para não empurrar o conteúdo. Uma landing page aprovada nessa revisão está pronta para receber tráfego de verdade, e o mesmo esqueleto servirá para qualquer produto trocando textos, cores dos tokens e imagens.",
],
"code": """/* Estrutura da landing page — tokens e seções */
:root {
  --cor-primaria: #6d28d9;
  --cor-primaria-forte: #4c1d95;
  --cor-fundo: #ffffff;
  --cor-superficie: #f8fafc;
  --cor-texto: #0f172a;
  --cor-texto-suave: #475569;
  --cor-borda: #e2e8f0;
  --raio-g: 1rem;
}
.secao { padding-block: clamp(3rem, 8vw, 5.5rem); }
.secao__interno { max-width: 72rem; margin-inline: auto; padding-inline: 1.25rem; }
.secao--suave { background: var(--cor-superficie); }
.secao__titulo {
  font-size: clamp(1.75rem, 4vw, 2.625rem);
  line-height: 1.15; letter-spacing: -0.02em;
  text-align: center; margin: 0 auto 0.75rem; max-width: 22ch;
}
.secao__subtitulo {
  text-align: center; color: var(--cor-texto-suave);
  font-size: 1.125rem; max-width: 38rem; margin: 0 auto 3rem;
}
.grade-3 {
  display: grid; gap: 1.5rem;
  grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr));
}
.beneficio {
  background: #fff; border: 1px solid var(--cor-borda);
  border-radius: var(--raio-g); padding: 1.75rem;
}
.beneficio__icone {
  width: 3rem; height: 3rem; border-radius: 0.875rem;
  background: #ede9fe; display: grid; place-items: center;
  font-size: 1.375rem; margin-bottom: 1rem;
}
.passos { counter-reset: passo; }
.passo { position: relative; padding-top: 1rem; }
.passo::before {
  counter-increment: passo;
  content: counter(passo);
  display: grid; place-items: center;
  width: 2.75rem; height: 2.75rem; border-radius: 999px;
  background: var(--cor-primaria); color: #fff;
  font-weight: 800; font-size: 1.125rem; margin-bottom: 1rem;
}
.faq details {
  border: 1px solid var(--cor-borda); border-radius: 0.875rem;
  padding: 1.25rem 1.5rem; background: #fff;
}
.faq { display: grid; gap: 0.875rem; max-width: 48rem; margin-inline: auto; }
.faq summary { font-weight: 700; cursor: pointer; }
.faq details p { color: var(--cor-texto-suave); line-height: 1.65; }
.chamada-final {
  background: linear-gradient(135deg, #2e1065, #6d28d9);
  color: #fff; text-align: center;
  border-radius: 1.5rem;
  padding: clamp(2.5rem, 6vw, 4rem) 1.5rem;
}
.acao-fixa { display: none; }
@media (max-width: 720px) {
  .acao-fixa {
    display: block; position: sticky; bottom: 1rem;
    margin: 0 1rem; z-index: 40;
  }
  .acao-fixa .btn { width: 100%; box-shadow: 0 16px 32px rgb(76 29 149 / 0.35); }
}""",
"code_explanation": [
"Os tokens no topo definem a identidade inteira; trocar o produto é trocar meia dúzia de valores.",
"`.secao` e `.secao__interno` criam o ritmo vertical e a largura consistentes de todas as faixas da página.",
"`.grade-3` fluida serve benefícios, passos, depoimentos e planos sem nenhuma regra nova por seção.",
"Os passos numerados usam contador CSS, então reordenar os itens renumera sozinho, sem editar números no HTML.",
"O acordeão de perguntas usa details e summary nativos, acessíveis e sem JavaScript.",
"A ação fixa só existe no celular, grudada na base, mantendo a conversão ao alcance do polegar.",
],
"example2_title": "Aplicando numa plataforma de aulas particulares",
"example2_context": "Uma plataforma que conecta alunos a professores particulares precisa de cadastros de famílias. A landing page promete o professor certo em 48 horas e organiza a página inteira em torno dessa promessa.",
"code2": """<header class="cabecalho">
  <div class="cabecalho__interno">
    <a class="marca" href="#">Aprende+</a>
    <nav aria-label="Navegação principal">
      <ul class="menu">
        <li><a href="#beneficios">Benefícios</a></li>
        <li><a href="#planos">Planos</a></li>
        <li><a href="#faq">Dúvidas</a></li>
      </ul>
    </nav>
    <a class="btn btn--primario btn--pequeno" href="#cadastro">Encontrar professor</a>
    <button class="botao-menu" type="button" aria-label="Abrir menu">☰</button>
  </div>
</header>

<section class="hero">
  <div class="hero__interno">
    <div>
      <span class="hero__rotulo">Primeira aula gratuita</span>
      <h1 class="hero__titulo">O professor certo para o seu filho, em 48 horas</h1>
      <p class="hero__texto">Conectamos sua família a professores verificados
      de matemática, português, inglês e ciências, com aulas online ou em casa.</p>
      <div class="hero__acoes">
        <a class="btn btn--primario btn--grande" href="#cadastro">Encontrar professor</a>
        <a class="btn btn--secundario btn--grande" href="#como-funciona">Como funciona</a>
      </div>
      <div class="hero__prova">
        <div><strong>4,9/5</strong><span>avaliação das famílias</span></div>
        <div><strong>+38 mil</strong><span>aulas realizadas</span></div>
        <div><strong>48h</strong><span>para a primeira aula</span></div>
      </div>
    </div>
    <img class="hero__imagem" src="aula-online.jpg"
         alt="Professora sorrindo durante aula online com um aluno">
  </div>
</section>

<section class="secao" id="beneficios">
  <div class="secao__interno">
    <h2 class="secao__titulo">Por que as famílias escolhem a Aprende+</h2>
    <p class="secao__subtitulo">Menos preocupação com a escola, mais tempo
    de qualidade em casa.</p>
    <div class="grade-3">
      <article class="beneficio">
        <div class="beneficio__icone">✓</div>
        <h3>Professores verificados</h3>
        <p>Formação, experiência e referências conferidas antes da primeira aula.</p>
      </article>
      <article class="beneficio">
        <div class="beneficio__icone">◷</div>
        <h3>Horários flexíveis</h3>
        <p>Aulas de manhã, à tarde ou à noite, com remarcação gratuita.</p>
      </article>
      <article class="beneficio">
        <div class="beneficio__icone">↗</div>
        <h3>Progresso visível</h3>
        <p>Relatório mensal com evolução, pontos fortes e próximos passos.</p>
      </article>
    </div>
  </div>
</section>""",
"example2_explanation": "A promessa do hero é concreta e mensurável, professor em 48 horas, e o botão principal repete o mesmo texto no cabeçalho e na abertura, criando reconhecimento imediato da ação. As estatísticas atacam qualidade, volume e velocidade. Os benefícios falam de resultados para a família, não de características da plataforma, que é a diferença entre texto que converte e texto que só descreve.",
"hands_on": [
"Escolha um produto ou serviço e escreva a promessa principal em uma frase antes de abrir o editor.",
"Monte o esqueleto com navegação, hero, benefícios, como funciona, depoimentos, planos, perguntas e chamada final.",
"Defina os tokens da identidade e construa cada seção reaproveitando botões, cartões e grades conhecidos.",
"Escreva os textos pensando em objeções: cada seção deve responder a uma dúvida de quem quase comprou.",
"Adicione o botão de ação grudado na base apenas no celular e teste a leitura completa da página.",
"Rode a auditoria da aula 91 em três larguras, com teclado e zoom, e corrija todos os achados.",
],
"exercise": "Construa a landing page completa de um aplicativo de meditação guiada: navegação, hero com prova social, três benefícios, como funciona em três passos, dois depoimentos, planos mensal e anual com destaque, três perguntas frequentes e chamada final. Página responsiva e auditada.",
"solution_code": """<!-- Estrutura completa da landing page de meditação -->
<header class="cabecalho"><!-- marca, menu enxuto, botão Começar grátis --></header>

<section class="hero">
  <div class="hero__interno">
    <div>
      <span class="hero__rotulo">7 dias grátis</span>
      <h1 class="hero__titulo">Durma melhor em 10 minutos por noite</h1>
      <p class="hero__texto">Meditações guiadas em português para acalmar a
      mente, reduzir a ansiedade e acordar com energia.</p>
      <div class="hero__acoes">
        <a class="btn btn--primario btn--grande" href="#comecar">Começar grátis</a>
      </div>
      <div class="hero__prova">
        <div><strong>4,8/5</strong><span>nas lojas de aplicativos</span></div>
        <div><strong>1,2 milhão</strong><span>de noites melhores</span></div>
      </div>
    </div>
    <img class="hero__imagem" src="meditacao.jpg"
         alt="Pessoa meditando ao entardecer diante de uma janela">
  </div>
</section>

<section class="secao" id="beneficios">
  <div class="secao__interno">
    <h2 class="secao__titulo">O que muda na sua rotina</h2>
    <p class="secao__subtitulo">Pequenos minutos, efeito acumulado.</p>
    <div class="grade-3">
      <article class="beneficio"><div class="beneficio__icone">☾</div>
        <h3>Sono profundo</h3><p>Histórias e sons que desaceleram o corpo.</p></article>
      <article class="beneficio"><div class="beneficio__icone">✿</div>
        <h3>Menos ansiedade</h3><p>Respiração guiada para os momentos difíceis.</p></article>
      <article class="beneficio"><div class="beneficio__icone">☀</div>
        <h3>Mais foco</h3><p>Práticas curtas para começar o dia presente.</p></article>
    </div>
  </div>
</section>

<section class="secao secao--suave" id="como-funciona">
  <div class="secao__interno">
    <h2 class="secao__titulo">Como funciona</h2>
    <div class="grade-3 passos">
      <article class="passo"><h3>Escolha o objetivo</h3>
        <p>Dormir, relaxar ou focar: conte o que você procura.</p></article>
      <article class="passo"><h3>Receba seu plano</h3>
        <p>Sessões diárias montadas para a sua rotina.</p></article>
      <article class="passo"><h3>Acompanhe o progresso</h3>
        <p>Veja sua sequência e como seu sono evolui.</p></article>
    </div>
  </div>
</section>

<!-- depoimentos, planos, perguntas frequentes e chamada final
     seguem os mesmos padrões de grade, cartão e acordeão -->
<div class="acao-fixa">
  <a class="btn btn--primario btn--grande" href="#comecar">Começar grátis</a>
</div>""",
"solution_explanation": "A página inteira nasce do sistema: hero conhecido, grade fluida para benefícios e passos, contadores automáticos e ação fixa no celular. Os textos vendem resultado, dormir melhor, e não características técnicas. Critério de acerto: uma única ação principal repetida com o mesmo texto, seções que respondem objeções e auditoria limpa em celular e desktop.",
"challenge": "Adicione uma faixa de logotipos de parceiros em tons de cinza, um comparativo antes e depois em duas colunas e um cronômetro visual de oferta com CSS. Depois crie a variação da página para outro público trocando apenas tokens, textos e imagens.",
"common_error": "O erro mais comum é transformar a landing page num site completo, com menu cheio de saídas e cinco ações diferentes disputando atenção, diluindo a conversão. Outro deslize é escrever benefícios como características técnicas em vez de resultados. Diagnóstico: mostre a página por cinco segundos a alguém e pergunte o que ela oferece e o que deve ser clicado; se a resposta hesitar, a hierarquia falhou.",
"quiz": [
{"question": "Qual é a missão única de uma landing page?", "answer": "Transformar visitante em cadastro, compra ou contato.", "explanation": "Cada seção existe para avançar essa missão ou remover uma objeção do caminho."},
{"question": "Por que repetir o mesmo texto no botão principal?", "answer": "Para o visitante reconhecer a ação em qualquer ponto da página.", "explanation": "Textos diferentes para a mesma ação geram dúvida sobre serem coisas distintas."},
{"question": "Por que a navegação da landing page é enxuta?", "answer": "Para não oferecer saídas que distraiam da conversão.", "explanation": "Menu completo pertence ao site institucional; a landing page conduz a um único destino."},
],
"summary": "Você construiu uma landing page completa integrando navegação, hero, benefícios, passos, depoimentos, planos, perguntas frequentes e chamada final, tudo sobre tokens e componentes conhecidos. Aplicou os princípios de conversão e a auditoria final. É uma página pronta para publicar e reaproveitar em qualquer produto.",
"next_bridge": "O próximo projeto muda o foco da conversão para a apresentação pessoal: um portfólio responsivo que mostra trabalhos, habilidades e contato com a mesma disciplina visual.",
},
{
"number": 96,
"title": "Projeto: portfólio responsivo",
"objective": "Neste projeto, você construirá um portfólio pessoal completo e responsivo, com apresentação, grade de projetos, habilidades, sobre, depoimentos e contato. O objetivo é mostrar trabalho com hierarquia visual forte e identidade própria usando o sistema de componentes do curso.",
"explanation": [
"O portfólio é a página em que você é o produto: em poucos segundos, quem visita precisa entender o que você faz, ver prova do que já fez e encontrar como falar com você. A estrutura clássica abre com uma apresentação direta — nome, especialidade e uma frase de valor — acompanhada de foto ou ilustração e botões para ver projetos e entrar em contato. Depois vem a grade de projetos, o coração da página, com capas grandes, título, descrição curta do problema resolvido e as tecnologias usadas. Habilidades aparecem como etiquetas ou cartões, nunca como barras de porcentagem inventadas que ninguém acredita.",
"Cada projeto merece tratamento de estudo de caso resumido: o que era o desafio, o que você construiu e qual foi o resultado, mesmo que seja um projeto de estudo. A grade fluida de cartões resolve a listagem, e um projeto em destaque pode ocupar duas colunas para criar ritmo visual e guiar o olho ao trabalho mais forte. Filtros por categoria, como sites, aplicativos e identidade visual, ajudam quando há muitos itens, usando as pílulas da vitrine. O clique num projeto pode abrir uma página de detalhes ou um modal com imagens maiores e o relato completo.",
"A seção sobre humaniza sem virar currículo: foto, trajetória em poucos parágrafos, valores de trabalho e o que você procura atualmente. Depoimentos de clientes ou colegas emprestam credibilidade, e a seção de contato fecha com formulário simples, e-mail visível e links para redes profissionais, porque esconder o contato atrás de um formulário único perde oportunidades. O rodapé repete a navegação e assina a página. Em todo o percurso, a identidade visual — cores dos tokens, tipografia, tom dos textos — precisa ser coerente com o tipo de trabalho que você quer atrair.",
"Tecnicamente, o projeto exercita o repertório inteiro: navegação grudada com página atual, hero pessoal, grade fluida, cartões com hover, etiquetas de habilidade, modal de projeto, formulário estilizado e responsividade auditada. Também é a página ideal para caprichar nos detalhes que demonstram ofício: foco visível impecável, movimento respeitoso, imagens com proporção reservada e carregamento rápido. Um portfólio bem construído é, ele mesmo, a primeira peça do portfólio.",
],
"code": """/* Portfólio — identidade e seções próprias */
:root {
  --cor-primaria: #0f766e;
  --cor-primaria-forte: #115e59;
  --cor-fundo: #ffffff;
  --cor-superficie: #f0fdfa;
  --cor-texto: #0f172a;
  --cor-texto-suave: #475569;
  --cor-borda: #e2e8f0;
}
.apresentacao {
  max-width: 72rem; margin-inline: auto;
  padding: clamp(3rem, 8vw, 6rem) 1.25rem;
  display: grid; gap: 2.5rem; align-items: center;
  grid-template-columns: 1.2fr 0.8fr;
}
.apresentacao__cargo {
  color: var(--cor-primaria); font-weight: 800;
  letter-spacing: 0.08em; text-transform: uppercase; font-size: 0.875rem;
}
.apresentacao__nome {
  font-size: clamp(2.5rem, 6vw, 4.25rem);
  line-height: 1.05; letter-spacing: -0.03em; margin: 0.75rem 0 1rem;
}
.apresentacao__resumo {
  font-size: 1.25rem; line-height: 1.65;
  color: var(--cor-texto-suave); max-width: 34rem; margin: 0 0 2rem;
}
.apresentacao__foto {
  width: 100%; aspect-ratio: 4 / 5; object-fit: cover;
  border-radius: 1.5rem;
  box-shadow: 1.5rem 1.5rem 0 var(--cor-superficie);
}
.projetos {
  display: grid; gap: 1.5rem;
  grid-template-columns: repeat(auto-fill, minmax(min(320px, 100%), 1fr));
}
.projeto--destaque { grid-column: span 2; }
.etiquetas { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.etiqueta {
  padding: 0.375rem 0.875rem;
  background: var(--cor-superficie);
  border: 1px solid #99f6e4;
  color: var(--cor-primaria-forte);
  border-radius: 999px;
  font-size: 0.875rem; font-weight: 600;
}
.sobre {
  display: grid; gap: 2.5rem; align-items: start;
  grid-template-columns: 0.8fr 1.2fr;
}
.contato { display: grid; gap: 2.5rem; grid-template-columns: 1fr 1fr; }
.contato input, .contato textarea {
  width: 100%; padding: 0.875rem 1rem;
  border: 1px solid var(--cor-borda); border-radius: 0.75rem;
  font: inherit; box-sizing: border-box;
}
.contato label { display: block; font-weight: 600; margin: 1.25rem 0 0.375rem; }

@media (max-width: 860px) {
  .apresentacao, .sobre, .contato { grid-template-columns: 1fr; }
  .projeto--destaque { grid-column: auto; }
  .apresentacao__foto { aspect-ratio: 16 / 10; }
}""",
"code_explanation": [
"Os tokens trocam a identidade inteira para verde-azulado sem tocar em nenhum componente.",
"`.apresentacao` em duas colunas desiguais dá protagonismo ao nome e à frase de valor, com a foto como apoio.",
"A sombra deslocada sólida atrás da foto cria assinatura visual barata e memorável, sem imagem extra.",
"`.projeto--destaque { grid-column: span 2 }` faz o melhor trabalho ocupar o dobro de largura e guiar o olho.",
"As etiquetas de habilidade substituem as barras de porcentagem por informação honesta e escaneável.",
"No celular, o destaque volta a uma coluna e a foto muda de proporção para não dominar a primeira tela.",
],
"example2_title": "Aplicando no portfólio de uma desenvolvedora front-end",
"example2_context": "Uma desenvolvedora em transição de carreira monta o portfólio com três projetos de estudo tratados como casos reais, habilidades em etiquetas e contato direto. A página precisa convencer recrutadores em menos de um minuto.",
"code2": """<section class="apresentacao">
  <div>
    <span class="apresentacao__cargo">Desenvolvedora front-end</span>
    <h1 class="apresentacao__nome">Olá, eu sou a Camila Duarte</h1>
    <p class="apresentacao__resumo">Construo interfaces rápidas e acessíveis
    com HTML, CSS e JavaScript. Nos últimos dois anos, transformei estudos
    em projetos completos, do layout ao deploy.</p>
    <div class="hero__acoes">
      <a class="btn btn--primario btn--grande" href="#projetos">Ver projetos</a>
      <a class="btn btn--secundario btn--grande" href="#contato">Falar comigo</a>
    </div>
    <div class="etiquetas" style="margin-top:1.75rem">
      <span class="etiqueta">HTML semântico</span>
      <span class="etiqueta">CSS moderno</span>
      <span class="etiqueta">JavaScript</span>
      <span class="etiqueta">Acessibilidade</span>
    </div>
  </div>
  <img class="apresentacao__foto" src="camila.jpg"
       alt="Retrato de Camila Duarte sorrindo, de óculos e camisa verde">
</section>

<section class="secao" id="projetos">
  <div class="secao__interno">
    <h2 class="secao__titulo">Projetos selecionados</h2>
    <p class="secao__subtitulo">Cada projeto conta um problema, uma solução
    e um resultado.</p>
    <div class="projetos">
      <article class="cartao projeto--destaque">
        <div class="cartao__midia">
          <img src="loja-flores.jpg" alt="Página inicial de uma floricultura online">
        </div>
        <div class="cartao__corpo">
          <span class="cartao__categoria">Loja virtual</span>
          <h3 class="cartao__titulo">Flor &amp; Companhia</h3>
          <p class="cartao__texto">Vitrine completa com filtros e carrinho visual.
          Resultado: pedidos pelo site triplicaram no primeiro mês.</p>
          <div class="etiquetas">
            <span class="etiqueta">Grid</span>
            <span class="etiqueta">Responsivo</span>
          </div>
        </div>
      </article>
      <!-- demais projetos seguem o mesmo cartão -->
    </div>
  </div>
</section>""",
"example2_explanation": "A apresentação responde em segundos quem é, o que faz e como falar com ela, e as etiquetas resumem as habilidades sem porcentagens inventadas. O projeto em destaque ocupa duas colunas e conta resultado concreto, pedidos triplicados, em vez de listar tecnologias soltas. Mesmo sendo projetos de estudo, o tratamento de caso real demonstra pensamento profissional.",
"hands_on": [
"Escreva sua frase de valor em uma linha: o que você faz, para quem e com que diferencial.",
"Monte a apresentação com nome, cargo, resumo, foto e dois botões de ação.",
"Crie a grade de projetos com pelo menos quatro cartões, um deles em destaque ocupando duas colunas.",
"Escreva cada projeto como mini caso: problema, solução e resultado em duas ou três frases.",
"Adicione sobre, depoimentos e contato com formulário e e-mail visível, sem esconder os canais diretos.",
"Audite a página em celular e desktop, com teclado e zoom, e ajuste a identidade pelos tokens até ficar coerente.",
],
"exercise": "Construa o portfólio completo de um fotógrafo de casamentos: apresentação com foto, grade de álbuns em destaque, pacotes de serviço em cartões de preço, depoimentos de casais e contato com formulário de data do evento. Identidade visual própria via tokens.",
"solution_code": """<section class="apresentacao">
  <div>
    <span class="apresentacao__cargo">Fotografia de casamentos</span>
    <h1 class="apresentacao__nome">Rafael Nogueira</h1>
    <p class="apresentacao__resumo">Fotografo casamentos com luz natural e
    discrição, para vocês reviverem o dia exatamente como ele foi.</p>
    <div class="hero__acoes">
      <a class="btn btn--primario btn--grande" href="#albuns">Ver álbuns</a>
      <a class="btn btn--secundario btn--grande" href="#contato">Consultar data</a>
    </div>
  </div>
  <img class="apresentacao__foto" src="rafael.jpg"
       alt="Rafael segurando uma câmera durante um casamento ao ar livre">
</section>

<section class="secao" id="albuns">
  <div class="secao__interno">
    <h2 class="secao__titulo">Casamentos recentes</h2>
    <p class="secao__subtitulo">Histórias reais, sem poses forçadas.</p>
    <div class="projetos">
      <article class="cartao projeto--destaque">
        <div class="cartao__midia">
          <img src="casamento-praia.jpg" alt="Casal se abraçando na praia ao pôr do sol">
        </div>
        <div class="cartao__corpo">
          <span class="cartao__categoria">Praia do Forte · 2025</span>
          <h3 class="cartao__titulo">Marina e Thiago</h3>
          <p class="cartao__texto">Cerimônia ao entardecer com 80 convidados
          e festa sob as estrelas.</p>
        </div>
      </article>
      <!-- demais álbuns, pacotes, depoimentos e contato
           seguem os padrões de cartão, grade e formulário -->
    </div>
  </div>
</section>

<style>
:root {
  --cor-primaria: #9a3412;
  --cor-primaria-forte: #7c2d12;
  --cor-superficie: #fff7ed;
}
</style>""",
"solution_explanation": "A identidade quente de terracota combina com fotografia de casamento e nasce só da troca de tokens, sem tocar nos componentes. O álbum em destaque ocupa duas colunas e os demais seguem a grade fluida. Critério de acerto: em cinco segundos o visitante sabe quem é, o que faz e onde consultar a data, em qualquer tamanho de tela.",
"challenge": "Adicione filtros por categoria aos projetos usando apenas CSS com radio buttons e :has, e um modal de detalhes para o projeto em destaque. Depois crie a versão impressa do portfólio como currículo de uma página usando estilos de impressão.",
"common_error": "O erro mais comum é encher o portfólio de barras de habilidade com porcentagens inventadas e projetos sem contexto, só capturas de tela soltas. Outro deslize é esconder o contato no fim de uma página longa sem nenhum atalho. Diagnóstico: peça a alguém para olhar a página por um minuto e dizer o que você faz, qual seu melhor trabalho e como te contratar; qualquer hesitação aponta o ajuste necessário.",
"quiz": [
{"question": "O que a apresentação do portfólio precisa responder em segundos?", "answer": "Quem você é, o que faz e como falar com você.", "explanation": "Sem essas três respostas imediatas, o visitante não chega à grade de projetos."},
{"question": "Por que tratar projetos de estudo como casos reais?", "answer": "Porque problema, solução e resultado demonstram pensamento profissional.", "explanation": "Recrutadores e clientes avaliam raciocínio, não só capturas de tela bonitas."},
{"question": "Por que etiquetas vencem barras de porcentagem de habilidade?", "answer": "Porque informam sem inventar uma precisão que não existe.", "explanation": "Dizer 90 por cento de CSS não significa nada; listar o que você domina, sim."},
],
"summary": "Você construiu um portfólio completo com apresentação forte, grade de projetos com destaque, habilidades em etiquetas, sobre, depoimentos e contato acessível. A identidade própria nasceu dos tokens, e a página inteira reaproveitou o sistema de componentes. É a peça que apresenta você ao mercado e prova o que sabe fazer.",
"next_bridge": "Do portfólio pessoal para o comércio completo: a próxima aula é o projeto da loja virtual visual, integrando página inicial, vitrine, produto e carrinho numa experiência única.",
},
{
"number": 97,
"title": "Projeto: loja virtual (visual)",
"objective": "Neste projeto, você construirá a camada visual completa de uma loja virtual: página inicial, vitrine com filtros, página de produto, carrinho e finalização visual. O objetivo é integrar todos os componentes comerciais com consistência absoluta e responsividade auditada.",
"explanation": [
"Este projeto junta tudo o que a trilha construiu para o comércio: o layout de loja da aula 87 vira um conjunto de telas coerentes, compartilhando anúncio, topo com busca e carrinho, rodapé e o mesmo sistema de tokens, botões e cartões. A página inicial combina hero promocional, benefícios, categorias, vitrine de destaques e prova social. A página de categoria traz filtros laterais ou em pílulas, ordenação e a grade fluida de produtos. A página de produto concentra galeria, decisão de compra e relacionados. O carrinho lista itens, quantidades e resumo, e a finalização visual organiza endereço, entrega e pagamento em etapas claras.",
"A consistência é o requisito número um: o mesmo cartão de produto aparece na inicial, na categoria e nos relacionados sem mudar um pixel; o preço segue sempre o mesmo formato, com antigo riscado, atual em destaque e parcela abaixo; e o botão de comprar mantém cor, tamanho e texto em todas as telas. É essa repetição que constrói confiança para o momento do pagamento. Qualquer variação precisa ser decisão de sistema, registrada como modificador, e não improviso de página.",
"Os estados merecem o mesmo capricho das telas principais: carrinho vazio com convite para a vitrine, busca sem resultados com sugestões, produto esgotado com aviso de volta ao estoque, esqueleto de carregamento na grade enquanto os produtos chegam e mensagens de erro de formulário claras na finalização. São nesses momentos de atrito que a loja perde ou reconquista o cliente, e um projeto visual completo os desenha todos, mesmo sem a lógica por trás funcionando ainda.",
"No celular, a experiência se reorganiza em torno do polegar: busca em linha própria, filtros que viram painel deslizante, botão de comprar grudado na base da página de produto e resumo do carrinho depois dos itens, com finalizar sempre visível. A auditoria final percorre as cinco telas em três larguras, com teclado e zoom, e confere áreas de toque e contraste. Ao concluir, você terá o desenho completo de uma loja pronta para receber a lógica em JavaScript na próxima trilha.",
],
"code": """/* Loja completa — peças que faltavam: filtros laterais,
   carrinho e finalização */
.categoria {
  max-width: 80rem; margin-inline: auto;
  padding: 2rem 1.25rem;
  display: grid; gap: 2rem;
  grid-template-columns: 240px minmax(0, 1fr);
  align-items: start;
}
.filtros-laterais {
  position: sticky; top: 6rem;
  display: grid; gap: 1.5rem;
}
.filtros-laterais h3 { margin: 0 0 0.75rem; font-size: 1rem; }
.filtros-laterais label {
  display: flex; gap: 0.5rem; align-items: center;
  padding-block: 0.375rem; cursor: pointer;
}
.carrinho-pagina {
  max-width: 72rem; margin-inline: auto;
  padding: 2rem 1.25rem;
  display: grid; gap: 2rem;
  grid-template-columns: minmax(0, 1fr) 360px;
  align-items: start;
}
.item-carrinho {
  display: grid; gap: 1rem; align-items: center;
  grid-template-columns: 96px minmax(0, 1fr) auto auto;
  padding: 1.25rem;
  border: 1px solid var(--cor-borda); border-radius: 1rem;
  background: #fff;
}
.item-carrinho img {
  width: 96px; height: 96px; object-fit: cover; border-radius: 0.75rem;
}
.quantidade {
  display: inline-flex; align-items: center;
  border: 1px solid var(--cor-borda); border-radius: 999px;
}
.quantidade button {
  width: 2.25rem; height: 2.25rem; border: none;
  background: transparent; font-size: 1.125rem; cursor: pointer;
}
.resumo {
  position: sticky; top: 6rem;
  background: #f8fafc; border: 1px solid var(--cor-borda);
  border-radius: 1rem; padding: 1.5rem;
  display: grid; gap: 0.75rem;
}
.resumo__linha { display: flex; justify-content: space-between; }
.resumo__total {
  display: flex; justify-content: space-between;
  font-size: 1.25rem; font-weight: 800;
  border-top: 1px solid var(--cor-borda); padding-top: 0.75rem;
}
.etapas { display: flex; gap: 0.5rem; flex-wrap: wrap; margin-bottom: 2rem; }
.etapa {
  padding: 0.5rem 1rem; border-radius: 999px;
  background: #f1f5f9; color: #64748b; font-weight: 600;
}
.etapa--atual { background: #4c1d95; color: #fff; }
.etapa--feita { background: #ede9fe; color: #4c1d95; }

@media (max-width: 900px) {
  .categoria, .carrinho-pagina { grid-template-columns: 1fr; }
  .filtros-laterais, .resumo { position: static; }
  .item-carrinho { grid-template-columns: 72px minmax(0, 1fr); }
}""",
"code_explanation": [
"`.categoria` com lateral de 240 pixels e conteúdo fluido é o esqueleto clássico da página de listagem.",
"Os filtros laterais grudados acompanham a rolagem da grade, sempre ao alcance para refinar a busca.",
"`.item-carrinho` em grade de quatro colunas alinha foto, descrição, quantidade e subtotal de todos os itens.",
"O seletor de quantidade em pílula com botões de 36 pixels é tocável e dispensa digitar números.",
"`.resumo` grudado mantém total e botão de finalizar visíveis enquanto a lista de itens rola.",
"As etapas da finalização usam três estados visuais, atual, feita e futura, lidos num relance.",
],
"example2_title": "Aplicando numa loja de artigos para bebês",
"example2_context": "Uma loja de enxoval vende roupas e acessórios para bebês. A página de categoria filtra por tamanho e faixa de preço, e o carrinho mostra o resumo com frete grátis a partir de certo valor, incentivando completar a compra.",
"code2": """<main class="categoria">
  <aside class="filtros-laterais">
    <section>
      <h3>Tamanho</h3>
      <label><input type="checkbox" checked> RN a 3 meses</label>
      <label><input type="checkbox"> 3 a 6 meses</label>
      <label><input type="checkbox"> 6 a 9 meses</label>
      <label><input type="checkbox"> 9 a 12 meses</label>
    </section>
    <section>
      <h3>Preço</h3>
      <label><input type="radio" name="preco" checked> Todos</label>
      <label><input type="radio" name="preco"> Até R$ 50</label>
      <label><input type="radio" name="preco"> R$ 50 a R$ 100</label>
      <label><input type="radio" name="preco"> Acima de R$ 100</label>
    </section>
  </aside>
  <section>
    <div class="vitrine__cabecalho">
      <h1>Roupinhas de bebê <small>(128 produtos)</small></h1>
      <label>Ordenar por
        <select>
          <option>Mais vendidos</option>
          <option>Menor preço</option>
          <option>Maior preço</option>
          <option>Lançamentos</option>
        </select>
      </label>
    </div>
    <div class="vitrine__grade">
      <!-- cartões de produto da aula 81 -->
    </div>
  </section>
</main>

<aside class="resumo">
  <h2>Resumo do pedido</h2>
  <div class="resumo__linha"><span>Subtotal</span><span>R$ 186,70</span></div>
  <div class="resumo__linha"><span>Frete</span><span>Grátis</span></div>
  <p class="produto__parcela">Você ganhou frete grátis por passar de R$ 149.</p>
  <div class="resumo__total"><span>Total</span><span>R$ 186,70</span></div>
  <button class="btn btn--primario btn--grande" type="button">Finalizar compra</button>
  <a class="btn btn--secundario" href="#vitrine">Continuar comprando</a>
</aside>""",
"example2_explanation": "Os filtros usam checkbox para tamanhos, que podem combinar, e radio para faixas de preço, que são exclusivas — a escolha do controle já comunica a lógica. O resumo celebra o frete grátis conquistado, reforçando a decisão de compra, e oferece continuar comprando como ação secundária sem competir com finalizar. Tudo reaproveita vitrine, cartões e botões do sistema.",
"hands_on": [
"Defina os tokens da loja e monte a página inicial com anúncio, topo, hero, benefícios e vitrine de destaques.",
"Crie a página de categoria com filtros laterais grudados, ordenação e grade fluida de produtos.",
"Construa a página de produto com galeria, seletores, botão grudado no celular e relacionados.",
"Monte o carrinho com itens, seletor de quantidade, resumo grudado e o estado de carrinho vazio.",
"Desenhe a finalização visual com etapas, formulário de endereço e opções de pagamento.",
"Audite as cinco telas em três larguras, conferindo consistência de cartões, preços e botões entre elas.",
],
"exercise": "Construa as telas visuais de uma loja de papelaria criativa: inicial com hero e destaques, categoria com filtros, produto com galeria e opções, carrinho com resumo e finalização em etapas. Inclua carrinho vazio e busca sem resultados como estados desenhados.",
"solution_code": """<!-- Telas da loja de papelaria — estrutura e estados -->
<header class="loja-topo"><!-- marca, busca, carrinho com contador --></header>

<!-- 1. Inicial: hero, benefícios, categorias, vitrine de destaques -->
<!-- 2. Categoria: filtros laterais + grade fluida (aula 81) -->
<!-- 3. Produto: galeria, opções, comprar grudado no celular -->

<!-- 4. Carrinho -->
<main class="carrinho-pagina">
  <section>
    <h1>Seu carrinho</h1>
    <article class="item-carrinho">
      <img src="caderno.jpg" alt="Caderno pontilhado de capa amarela">
      <div>
        <h3>Caderno pontilhado A5</h3>
        <p class="produto__parcela">Capa amarela · 160 páginas</p>
        <button class="btn btn--secundario btn--pequeno" type="button">Remover</button>
      </div>
      <div class="quantidade">
        <button type="button" aria-label="Diminuir quantidade">−</button>
        <span>2</span>
        <button type="button" aria-label="Aumentar quantidade">+</button>
      </div>
      <strong>R$ 72,00</strong>
    </article>
  </section>
  <aside class="resumo">
    <h2>Resumo</h2>
    <div class="resumo__linha"><span>Subtotal</span><span>R$ 72,00</span></div>
    <div class="resumo__linha"><span>Frete</span><span>R$ 12,90</span></div>
    <div class="resumo__total"><span>Total</span><span>R$ 84,90</span></div>
    <button class="btn btn--primario btn--grande" type="button">Finalizar compra</button>
  </aside>
</main>

<!-- Estado: carrinho vazio -->
<section class="estado-vazio">
  <h2>Seu carrinho está vazio</h2>
  <p>Que tal começar pelos cadernos mais vendidos da semana?</p>
  <a class="btn btn--primario" href="#vitrine">Ver a vitrine</a>
</section>

<style>
.estado-vazio {
  text-align: center; padding: 4rem 1.5rem;
  border: 2px dashed var(--cor-borda); border-radius: 1rem;
  color: var(--cor-texto-suave);
}
.estado-vazio h2 { color: var(--cor-texto); }
</style>""",
"solution_explanation": "As cinco telas compartilham topo, tokens e componentes, e o carrinho mostra item completo com quantidade acessível e resumo grudado. O estado vazio transforma um beco sem saída em convite para a vitrine, com borda tracejada que comunica espaço esperando conteúdo. Critério de acerto: navegar pelas telas sem perceber mudança de linguagem visual e nenhum estado de atrito sem desenho próprio.",
"challenge": "Adicione a página de acompanhamento do pedido com linha do tempo de status, a área do cliente com menu lateral de painel e o modal de compra rápida a partir da vitrine. Depois crie o tema de campanha de fim de ano trocando apenas os tokens.",
"common_error": "O erro mais comum é cada tela nascer com seu próprio botão, cartão e formato de preço, destruindo a confiança que a consistência constrói. Outro deslize é desenhar só o caminho feliz e deixar carrinho vazio e busca sem resultados como páginas em branco. Diagnóstico: coloque as cinco telas lado a lado e procure qualquer elemento que mude de aparência sem motivo; cada diferença é um vazamento de confiança.",
"quiz": [
{"question": "Por que a consistência visual é crítica numa loja?", "answer": "Porque ela constrói a confiança necessária para o pagamento.", "explanation": "Botões e preços que mudam de tela em tela fazem o cliente desconfiar justamente ao digitar o cartão."},
{"question": "Por que desenhar estados vazios e de erro?", "answer": "Porque é nos momentos de atrito que a loja perde ou reconquista o cliente.", "explanation": "Carrinho vazio com convite para a vitrine converte um beco sem saída em nova chance de venda."},
{"question": "Como o celular reorganiza a página de produto?", "answer": "Com o botão de comprar grudado na base, sempre ao alcance do polegar.", "explanation": "A decisão de compra não pode exigir rolagem de volta ao topo depois de ler a descrição."},
],
"summary": "Você construiu a camada visual completa de uma loja: inicial, categoria com filtros, produto, carrinho, finalização e estados de atrito, tudo consistente sobre o mesmo sistema. O projeto integra praticamente todos os componentes da trilha. Falta só a lógica, que é o território da próxima trilha, a de JavaScript.",
"next_bridge": "Projetos entregues, é hora de se preparar para a avaliação da trilha. A próxima aula organiza a revisão final e as estratégias para demonstrar tudo o que você aprendeu.",
},
{
"number": 98,
"title": "Preparação para a avaliação de CSS",
"objective": "Nesta aula, você organizará a preparação para a avaliação de CSS: o que será cobrado, como revisar cada bloco da trilha com eficiência e quais erros mais custam pontos. O objetivo é chegar à prova sabendo demonstrar domínio prático, não apenas reconhecer conceitos.",
"explanation": [
"Uma avaliação bem feita de CSS não pede decoreba de propriedades; ela pede que você construa interfaces que funcionam, com código organizado e decisões justificadas. Os blocos cobrados espelham a trilha: seletores e cascata, modelo de caixa e posicionamento, Flexbox e Grid, responsividade, componentes e projetos, com acessibilidade e organização atravessando tudo. Preparar-se bem significa revisitar cada bloco produzindo algo pequeno e completo, em vez de reler anotações passivamente, porque é na hora de escrever a regra que as lacunas aparecem.",
"O método de revisão mais eficiente é o ciclo construir, quebrar e explicar. Para cada tema, construa um exemplo mínimo do zero, sem consultar; depois quebre de propósito, mudando valores e prevendo o efeito antes de recarregar; por fim, explique em voz alta ou por escrito por que aquilo funciona, como se ensinasse outra pessoa. Quem consegue explicar a cascata, a escolha entre Flexbox e Grid e a estratégia mobile-first com as próprias palavras domina o conteúdo em qualquer formato de prova, seja ela prática, teórica ou mista.",
"Os erros que mais custam pontos são conhecidos e evitáveis: esquecer o box-sizing e brigar com larguras; usar posicionamento absoluto para layout que pedia Flexbox ou Grid; fixar alturas e cortar conteúdo; ignorar o celular e entregar página que vaza de lado; remover o foco visível; e resolver disputa de cascata com !important em vez de organizar. Cada um deles tem correção simples que você já conhece; o segredo é transformar a lista em verificação automática ao terminar qualquer exercício da prova, como o roteiro de auditoria da aula 91.",
"Na véspera e no dia, cuide do básico que sustenta o desempenho: durma bem, chegue com o ambiente de trabalho testado, leia o enunciado inteiro antes de codar e divida o tempo entre construir, revisar e auditar. Comece pela estrutura e pelos componentes que você domina, deixando refinamentos para o fim, porque uma página completa e simples vale mais que uma seção perfeita e o resto em branco. E lembre: a avaliação mede o que você já fez dezenas de vezes nesta trilha; ela é só mais uma página para construir com calma e método.",
],
"code": """/* Folha de revisão rápida — os padrões que mais caem */

/* Base que evita metade dos problemas */
*, *::before, *::after { box-sizing: border-box; }
body { margin: 0; font-family: system-ui, sans-serif; line-height: 1.6; }
img, video { max-width: 100%; height: auto; display: block; }

/* Centralização */
.centro { display: grid; place-items: center; }

/* Barra com extremidades */
.barra { display: flex; align-items: center; justify-content: space-between; gap: 1rem; }

/* Grade fluida */
.grade {
  display: grid; gap: 1.5rem;
  grid-template-columns: repeat(auto-fill, minmax(min(260px, 100%), 1fr));
}

/* Cartão com rodapé ancorado */
.cartao { display: flex; flex-direction: column; }
.cartao__rodape { margin-top: auto; }

/* Mobile-first com ponto de quebra pelo conteúdo */
.pagina { padding: 1rem; }
@media (min-width: 768px) {
  .pagina { max-width: 72rem; margin-inline: auto; padding-inline: 1.5rem; }
}

/* Foco visível sempre */
:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }

/* Tokens mínimos de qualquer projeto */
:root {
  --cor-primaria: #6d28d9;
  --cor-texto: #0f172a;
  --cor-texto-suave: #475569;
  --cor-borda: #e2e8f0;
}""",
"code_explanation": [
"A base com box-sizing, margem zerada e mídia fluida é o ponto de partida que evita os erros mais comuns da prova.",
"Centralização, barra e grade fluida são os três padrões de layout que resolvem a maioria dos enunciados.",
"O cartão com rodapé ancorado demonstra Flexbox em coluna, presença garantida em qualquer avaliação prática.",
"O esqueleto mobile-first mostra a estratégia responsiva sem precisar de dezenas de media queries.",
"O foco visível global declara, numa linha, que acessibilidade faz parte do seu código por padrão.",
"Os tokens mínimos provam organização e facilitam qualquer ajuste de identidade pedido no enunciado.",
],
"example2_title": "Aplicando num plano de revisão de sete dias",
"example2_context": "Uma aluna com uma semana até a avaliação monta um plano que revisita um bloco por dia construindo exemplos, em vez de reler todas as apostilas de uma vez na véspera.",
"code2": """<!-- Plano de revisão — um bloco por dia, sempre construindo
  Dia 1: seletores e cascata — laboratório de disputas
  Dia 2: caixa, posicionamento e camadas — cartão com selo e modal
  Dia 3: Flexbox — navegação, barra de ações e cartão com rodapé
  Dia 4: Grid — vitrine fluida, painel com áreas e página com lateral
  Dia 5: responsividade — refazer uma página em mobile-first
  Dia 6: componentes — botões, tabela, tooltip e skeleton
  Dia 7: simulado completo com tempo marcado e auditoria final
-->
<section class="plano-revisao">
  <h2>Minha semana de revisão</h2>
  <ul>
    <li><strong>Construir</strong> um exemplo mínimo de cada tema, sem consultar.</li>
    <li><strong>Quebrar</strong> mudando valores e prevendo o efeito antes de recarregar.</li>
    <li><strong>Explicar</strong> o conceito em voz alta, como se ensinasse alguém.</li>
  </ul>
</section>""",
"example2_explanation": "O plano distribui os blocos pela semana e termina com um simulado em condições reais, que é onde o tempo de prova se aprende a administrar. Cada dia usa o ciclo construir, quebrar e explicar, atacando as lacunas que a leitura passiva esconde. Sete dias assim valem mais que um mês relendo anotações sem escrever código.",
"hands_on": [
"Liste os blocos da trilha e marque, com honestidade, quais você construiria hoje sem consultar nada.",
"Para o bloco mais fraco, construa um exemplo mínimo completo agora, cronometrando o tempo.",
"Quebre seu exemplo de propósito em três pontos e preveja o efeito de cada quebra antes de recarregar.",
"Explique em voz alta, em dois minutos, como a cascata decide uma disputa entre três regras.",
"Monte sua folha de revisão rápida com os padrões que você mais esquece, escrita com suas palavras.",
"Reserve um bloco de tempo para o simulado da próxima aula, sem interrupções, como no dia da prova.",
],
"exercise": "Monte seu plano pessoal de preparação: liste os seis blocos da trilha, classifique seu domínio em cada um, escolha um exercício de construção para os dois mais fracos e defina quando fará o simulado completo. Inclua sua lista de verificação final de auditoria.",
"solution_code": """<!-- Plano pessoal de preparação
  Blocos e domínio (1 a 5):
  - Seletores e cascata: 4
  - Caixa e posicionamento: 3  <- construir modal com selo
  - Flexbox: 5
  - Grid: 4
  - Responsividade: 3          <- refazer vitrine mobile-first
  - Componentes e projetos: 4
  Simulado completo: sábado, 9h, com tempo marcado.

  Verificação final de qualquer exercício:
  [ ] box-sizing aplicado e mídia fluida
  [ ] funciona em 360px sem rolagem horizontal
  [ ] foco visível navegando com Tab
  [ ] nenhum !important sem justificativa
  [ ] alturas flexíveis, nada cortado
  [ ] contraste dos textos principais conferido
-->""",
"solution_explanation": "O plano ataca os blocos fracos com construção, não com releitura, e agenda o simulado como compromisso concreto. A lista de verificação transforma os erros mais comuns em conferência automática ao fim de cada exercício. Critério de acerto: plano executável na sua rotina real, com datas e exercícios nomeados, não intenções genéricas de estudar mais.",
"challenge": "Ensine um conceito da trilha para alguém, ou grave um áudio de cinco minutos explicando Flexbox contra Grid. As perguntas e travamentos durante a explicação revelam exatamente o que ainda precisa de revisão antes da prova.",
"common_error": "O erro mais comum na preparação é reler passivamente todas as apostilas e confundir reconhecimento com domínio: na prova, ninguém mostra alternativas para reconhecer, é preciso produzir o código. Outro deslize é revisar só o que já sabe, porque é confortável. Diagnóstico: feche o material e construa; onde você travar é onde a revisão precisa acontecer.",
"quiz": [
{"question": "Qual ciclo de revisão revela as lacunas de verdade?", "answer": "Construir, quebrar e explicar.", "explanation": "Produzir sem consultar expõe o que a leitura passiva esconde, e explicar consolida o domínio."},
{"question": "Quais erros mais custam pontos numa avaliação prática?", "answer": "Vazamento no celular, foco invisível, alturas fixas cortando conteúdo e !important como remendo.", "explanation": "Todos têm correção simples e entram na lista de verificação final de cada exercício."},
{"question": "Por que começar a prova pela estrutura completa e simples?", "answer": "Porque página completa e simples vale mais que uma seção perfeita e o resto em branco.", "explanation": "Refinamentos vêm depois que o todo funciona; o tempo precisa ser administrado."},
],
"summary": "Você organizou a preparação com revisão ativa por blocos, ciclo de construir, quebrar e explicar, lista dos erros que mais custam pontos e estratégia de tempo para o dia da prova. O domínio já existe; agora é demonstrá-lo com método. A próxima aula coloca tudo à prova em condições reais.",
"next_bridge": "Preparação feita, chegou a hora do simulado prático: um enunciado completo, com tempo e critérios, para você executar como se fosse a avaliação de verdade.",
},
{
"number": 99,
"title": "Simulado prático de CSS",
"objective": "Neste simulado, você executará um enunciado completo de CSS em condições de avaliação: construir a página de um serviço com navegação, hero, benefícios, planos e contato, responsiva e acessível. Ao final, corrigirá o próprio trabalho com a grade de critérios apresentada.",
"explanation": [
"O simulado reproduz a avaliação de verdade: um enunciado único, tempo limitado e critérios de correção conhecidos desde o início. A tarefa é construir a página de apresentação de um serviço fictício, uma clínica de fisioterapia, com navegação responsiva, hero com chamada para agendamento, seção de tratamentos em grade, planos de sessões, depoimentos e formulário de contato. Nada aqui é novo; o desafio é integrar tudo sob pressão de tempo, tomando decisões rápidas e defensáveis, exatamente como num projeto real com prazo.",
"A estratégia de execução segue a preparação da aula anterior: primeiros minutos lendo o enunciado inteiro e listando as seções e requisitos; depois o esqueleto HTML semântico completo, mesmo sem estilo; em seguida os tokens e a base; então seção por seção, reutilizando componentes conhecidos; e os últimos minutos reservados à auditoria em celular e desktop, teclado e zoom. Quem inverte essa ordem, caprichando no hero por uma hora, entrega página incompleta. O relógio é parte do enunciado, e administrar o tempo é uma das habilidades avaliadas.",
"Os critérios de correção somam cem pontos distribuídos assim: estrutura e semântica, quinze; layout com Flexbox e Grid usados corretamente, vinte e cinco; responsividade sem vazamentos de 360 pixels ao desktop, vinte; componentes consistentes sobre tokens, quinze; acessibilidade com foco visível, contraste e áreas de toque, quinze; e organização do código com nomes claros e sem remendos, dez. Conhecer a grade muda decisões: vale mais garantir responsividade e acessibilidade completas que inventar um efeito visual arriscado nos minutos finais.",
"Ao terminar, a correção é feita por você mesmo, com a grade na mão e o roteiro de auditoria aberto, registrando onde perdeu pontos e por quê. Esse relatório honesto vale tanto quanto a página, porque transforma o simulado em diagnóstico: cada ponto perdido aponta um tema para a última revisão antes da avaliação ou do projeto final. Se o resultado ficar abaixo do esperado, repita o simulado com outro tema de serviço alguns dias depois; a segunda execução, com as lições aplicadas, costuma mostrar o salto de verdade.",
],
"code": """/* Simulado — esqueleto de partida sugerido (não obrigatório) */
:root {
  --cor-primaria: #0e7490;
  --cor-primaria-forte: #155e75;
  --cor-fundo: #ffffff;
  --cor-superficie: #ecfeff;
  --cor-texto: #0f172a;
  --cor-texto-suave: #475569;
  --cor-borda: #e2e8f0;
  --raio-g: 1rem;
}
*, *::before, *::after { box-sizing: border-box; }
body {
  margin: 0;
  font-family: system-ui, sans-serif;
  color: var(--cor-texto);
  line-height: 1.6;
}
img { max-width: 100%; height: auto; display: block; }
.secao { padding-block: clamp(3rem, 8vw, 5rem); }
.secao__interno { max-width: 72rem; margin-inline: auto; padding-inline: 1.25rem; }
.grade {
  display: grid; gap: 1.5rem;
  grid-template-columns: repeat(auto-fit, minmax(min(260px, 100%), 1fr));
}
:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }

/* Requisitos do enunciado:
   1. Navegação grudada, recolhível no celular, com botão Agendar
   2. Hero com promessa, dois botões e prova social
   3. Tratamentos em grade de cartões com ícone, título e texto
   4. Planos de sessões com destaque no recomendado
   5. Dois depoimentos com nome e resultado
   6. Formulário de contato com rótulos e foco visível
   7. Rodapé completo
   8. Sem rolagem horizontal em 360px; zoom de 200% íntegro   */""",
"code_explanation": [
"O esqueleto entrega tokens, base e grade fluida para você gastar o tempo nas decisões, não na digitação repetida.",
"Os requisitos listados em comentário funcionam como lista de conferência durante a execução cronometrada.",
"A cor primária azul-petróleo combina com saúde e pode ser trocada se o tema do seu simulado for outro.",
"O foco visível global já garante parte dos pontos de acessibilidade desde a primeira linha.",
"A grade fluida única atende tratamentos, planos e depoimentos, provando o valor do sistema de componentes.",
"Quem terminar antes do tempo usa a sobra na auditoria, não em enfeites novos.",
],
"example2_title": "Aplicando a grade de correção num trecho do simulado",
"example2_context": "Ao corrigir o próprio simulado, uma aluna percebe que a página estava bonita no desktop, mas o menu vazava no celular e o foco sumia nos links. A grade transforma essas observações em pontos e prioridades.",
"code2": """/* Correção comentada do simulado — Clínica Movimento
   Estrutura e semântica:        13/15  (faltou main envolvendo as seções)
   Layout Flexbox e Grid:        22/25  (planos desalinhados na base)
   Responsividade:               14/20  (menu vazava em 360px)
   Componentes e tokens:         14/15  (um botão fora do sistema)
   Acessibilidade:                9/15  (foco invisível no menu)
   Organização do código:         8/10  (dois !important sem motivo)
   Total: 80/100

   Correções aplicadas depois da correção:
   - menu com flex-wrap e busca em linha própria no celular
   - outline âmbar em :focus-visible para todos os links
   - botões dos planos ancorados com margin-top: auto        */

.menu { flex-wrap: wrap; }
.menu a:focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
.plano { display: flex; flex-direction: column; }
.plano .btn { margin-top: auto; }""",
"example2_explanation": "A nota de 80 mostra uma página boa com perdas concentradas em responsividade e acessibilidade, exatamente os blocos que a pressa costuma sacrificar. As três correções são pequenas e atacam os maiores descontos, o que orienta a última revisão com precisão. Sem a grade, a aluna teria apenas a sensação de que foi bem; com ela, sabe onde melhorar.",
"hands_on": [
"Separe noventa minutos sem interrupções, leia o enunciado inteiro e liste seções e requisitos antes de codar.",
"Monte o esqueleto HTML semântico completo da página em até quinze minutos, ainda sem estilo.",
"Aplique tokens, base e componentes seção por seção, reutilizando padrões conhecidos sem inventar novos.",
"Reserve os últimos quinze minutos exclusivamente para auditoria em 360 pixels, teclado e zoom de 200 por cento.",
"Corrija o próprio trabalho com a grade de cem pontos, registrando cada desconto e seu motivo.",
"Escreva três lições do simulado e o que você fará diferente na avaliação ou no projeto final.",
],
"exercise": "Execute o simulado completo: página da clínica de fisioterapia Movimento com navegação recolhível, hero com agendamento, seis tratamentos em grade, três planos de sessões com destaque, dois depoimentos, formulário de contato e rodapé. Tempo sugerido: noventa minutos. Entregue a página e sua autocorreção pela grade de critérios.",
"solution_code": """<!-- Gabarito comentado — decisões esperadas, não código único
  Navegação: cabeçalho sticky, menu que recolhe abaixo de 720px,
             botão Agendar sempre visível, foco âmbar nos links.
  Hero: duas colunas que empilham, título com clamp, prova social
        com avaliação e número de pacientes atendidos.
  Tratamentos: grade fluida de cartões com ícone, título e texto;
               rodapés alinhados quando houver ação.
  Planos: três cartões, destaque com borda e sombra, botões
          ancorados na base com margin-top: auto.
  Depoimentos: foto, texto com resultado concreto, nome e idade.
  Contato: rótulos visíveis, campos com foco destacado, botão
           primário largo e telefone clicável ao lado.
  Rodapé: navegação repetida, endereço e horários.
  Auditoria: 360px sem vazamento, Tab com foco visível,
             zoom de 200% íntegro, contraste conferido.      -->
<section class="secao">
  <div class="secao__interno">
    <h2 class="secao__titulo">Tratamentos</h2>
    <p class="secao__subtitulo">Cuidado para cada fase da recuperação.</p>
    <div class="grade">
      <article class="beneficio">
        <div class="beneficio__icone">✚</div>
        <h3>Fisioterapia ortopédica</h3>
        <p>Recuperação de lesões, cirurgias e dores articulares.</p>
      </article>
      <article class="beneficio">
        <div class="beneficio__icone">♡</div>
        <h3>Pilates clínico</h3>
        <p>Fortalecimento e postura com acompanhamento individual.</p>
      </article>
      <article class="beneficio">
        <div class="beneficio__icone">⚕</div>
        <h3>Reabilitação esportiva</h3>
        <p>Retorno seguro ao esporte, no seu ritmo e sem recaídas.</p>
      </article>
    </div>
  </div>
</section>""",
"solution_explanation": "O gabarito descreve decisões, não um código único, porque muitas páginas diferentes merecem nota máxima se cumprirem os requisitos com consistência. O trecho de tratamentos mostra o padrão esperado: seção com título e subtítulo, grade fluida e cartões do sistema. Critério de acerto: sua autocorreção honesta pela grade, com descontos justificados e correções aplicadas depois.",
"challenge": "Repita o simulado com outro tema, uma escola de música, reduzindo o tempo para setenta minutos e adicionando um requisito novo: tema escuro por tokens. Compare as duas autocorreções e meça sua evolução bloco a bloco.",
"common_error": "O erro mais comum no simulado é gastar metade do tempo no hero e entregar o restante corrido ou incompleto, perdendo pontos em blocos inteiros. Outro deslize é corrigir com generosidade, ignorando vazamentos e foco invisível que a grade desconta. Diagnóstico: se sua nota de responsividade e acessibilidade for perfeita sem você ter testado em 360 pixels e com Tab, a correção não foi honesta.",
"quiz": [
{"question": "Como o tempo do simulado deve ser dividido?", "answer": "Leitura do enunciado, esqueleto, construção por seções e auditoria final reservada.", "explanation": "Quem não reserva tempo para auditar entrega vazamentos e foco invisível que custam muitos pontos."},
{"question": "Quais blocos concentram mais pontos na grade?", "answer": "Layout com Flexbox e Grid e responsividade.", "explanation": "Juntos somam 45 dos 100 pontos, refletindo o coração prático da trilha."},
{"question": "Para que serve a autocorreção honesta depois do simulado?", "answer": "Para transformar pontos perdidos em diagnóstico de revisão.", "explanation": "Cada desconto aponta um tema concreto para a última preparação."},
],
"summary": "Você executou um simulado completo em condições de avaliação, com estratégia de tempo, grade de critérios e autocorreção honesta. O resultado mostra exatamente onde você está forte e o que revisar. Resta a peça final da trilha: o projeto integrador que amarra tudo numa entrega única.",
"next_bridge": "A última aula é o projeto final integrador de CSS: uma experiência completa, do planejamento à auditoria, que demonstra tudo o que a trilha construiu e aponta os próximos passos da sua jornada.",
},
{
"number": 100,
"title": "Projeto final integrador de CSS",
"objective": "Neste projeto final, você integrará toda a trilha de CSS numa experiência completa de várias páginas ou seções, com sistema de design próprio, componentes consistentes, responsividade e acessibilidade auditadas. Ao concluir, terá uma peça de portfólio e um mapa claro dos próximos passos.",
"explanation": [
"O projeto final integrador é a sua obra de formatura na trilha: um site completo, com tema escolhido por você, que demonstra em conjunto tudo o que foi construído aula a aula. Pode ser a loja de um negócio real, o site de um serviço, uma plataforma de cursos ou a evolução do seu portfólio. O que importa não é o tema, é a integração: navegação, hero, grades, cartões, formulários, tabelas ou painéis conforme o contexto, tudo sobre tokens próprios, com nomes organizados, responsividade mobile-first e acessibilidade tratada como requisito, não como enfeite final.",
"O trabalho começa no planejamento, como num projeto profissional: defina o público, as páginas ou seções, o conteúdo real ou realista e a identidade visual traduzida em tokens antes de escrever a primeira regra. Em seguida, monte o sistema mínimo de componentes que o site pede — botões, cartões, campos, navegação — e só então componha as páginas reaproveitando essas peças. Essa ordem, sistema antes de telas, é a diferença entre um conjunto de páginas parecidas e um produto coerente, e é exatamente a habilidade que o mercado procura.",
"Durante a construção, os critérios de qualidade são os da trilha inteira: nenhum vazamento em 360 pixels, foco visível em tudo que é interativo, contraste aprovado, áreas de toque confortáveis, imagens com proporção reservada, animações apenas com transform e opacity e respeito a movimento reduzido. O código precisa ser legível por outra pessoa: arquivos organizados em camadas, classes com significado, nenhum !important sem justificativa escrita. Ao final, a auditoria completa da aula 91 e uma passada de performance da aula 90 fecham o ciclo de entrega.",
"Concluir este projeto significa que você domina a camada visual da web moderna: sabe endereçar elementos com seletores precisos, prever a cascata, montar qualquer layout com Flexbox e Grid, adaptar a experiência a qualquer tela e organizar o código para crescer. Os próximos passos naturais são dar vida a essas interfaces com JavaScript, aprofundar acessibilidade e performance, e publicar seus projetos para receber retorno real de usuários. Guarde este site como peça central do portfólio: ele conta, melhor que qualquer certificado, o que você sabe construir.",
],
"code": """/* Projeto final — fundação do sistema (exemplo de partida) */
@layer tokens, base, componentes, paginas, utilitarios;

@layer tokens {
  :root {
    --cor-primaria: #6d28d9;
    --cor-primaria-forte: #4c1d95;
    --cor-fundo: #ffffff;
    --cor-superficie: #f8fafc;
    --cor-texto: #0f172a;
    --cor-texto-suave: #475569;
    --cor-borda: #e2e8f0;
    --cor-perigo: #b91c1c;
    --cor-sucesso: #047857;
    --espaco-2: 0.5rem;
    --espaco-4: 1rem;
    --espaco-6: 1.5rem;
    --espaco-8: 2rem;
    --raio-m: 0.75rem;
    --raio-g: 1rem;
    --sombra-cartao: 0 2px 8px rgb(15 23 42 / 0.06);
    --sombra-elevada: 0 16px 32px rgb(15 23 42 / 0.12);
  }
  .tema-escuro {
    --cor-fundo: #0f172a;
    --cor-superficie: #1e293b;
    --cor-texto: #f1f5f9;
    --cor-texto-suave: #94a3b8;
    --cor-borda: #334155;
  }
}

@layer base {
  *, *::before, *::after { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: system-ui, sans-serif;
    background: var(--cor-fundo);
    color: var(--cor-texto);
    line-height: 1.6;
  }
  img, video { max-width: 100%; height: auto; display: block; }
  :focus-visible { outline: 3px solid #f59e0b; outline-offset: 2px; }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
      animation-duration: 0.01ms !important;
      transition-duration: 0.01ms !important;
    }
  }
}

@layer componentes {
  /* botões, cartões, navegação, campos, modal, tabela... */
}

@layer paginas {
  /* ajustes específicos de cada página, sempre poucos */
}

@layer utilitarios {
  .texto-centro { text-align: center; }
  .oculto-visualmente {
    position: absolute; width: 1px; height: 1px;
    overflow: hidden; clip-path: inset(50%); white-space: nowrap;
  }
}""",
"code_explanation": [
"As camadas declaradas na primeira linha fixam a ordem da cascata do projeto inteiro: tokens, base, componentes, páginas e utilitários.",
"Os tokens incluem tema escuro pronto, porque um sistema bem nascido já prevê a variação.",
"A base resolve box-sizing, mídia fluida, foco visível e movimento reduzido antes de qualquer componente existir.",
"A camada de componentes recebe o catálogo construído na trilha, reutilizado em todas as páginas.",
"A camada de páginas deve ser a menor de todas; ajuste específico demais indica componente faltando no sistema.",
"Utilitários por último vencem sem especificidade alta, exatamente para os ajustes pontuais e honestos.",
],
"example2_title": "Aplicando no site completo de uma escola de programação",
"example2_context": "Como exemplo de integração, imagine o site de uma escola de programação com página inicial, catálogo de cursos com filtros, página de curso, área do aluno em painel e blog. Cada tela reaproveita o mesmo sistema, e a identidade se mantém do primeiro ao último clique.",
"code2": """<!-- Mapa do projeto final — escola de programação
  Páginas:
  1. Inicial: navegação, hero, trilhas em grade, depoimentos,
     planos e perguntas frequentes (landing page da aula 95)
  2. Catálogo: filtros laterais e vitrine de cursos (aulas 81 e 97)
  3. Curso: hero do curso, módulos, instrutor e matrícula grudada
  4. Área do aluno: painel com menu lateral e indicadores (aula 82)
  5. Blog: lista de artigos e página de leitura (aula 86)

  Sistema compartilhado:
  - Tokens de cor, espaço, raio e sombra, com tema escuro
  - Botões, cartões, campos, modal, tooltip e skeleton
  - Navegação recolhível e rodapé únicos
  - Auditoria em 360px, 768px e 1280px, teclado e zoom
-->
<header class="cabecalho">
  <div class="cabecalho__interno">
    <a class="marca" href="#">Código Vivo</a>
    <nav aria-label="Navegação principal">
      <ul class="menu">
        <li><a href="#cursos" aria-current="page">Cursos</a></li>
        <li><a href="#planos">Planos</a></li>
        <li><a href="#blog">Blog</a></li>
      </ul>
    </nav>
    <a class="btn btn--primario btn--pequeno" href="#entrar">Entrar</a>
    <button class="botao-menu" type="button" aria-label="Abrir menu">☰</button>
  </div>
</header>""",
"example2_explanation": "O mapa mostra a integração: cinco telas de naturezas diferentes, landing page, vitrine, página de curso, painel e blog, todas montadas com os componentes da trilha sobre os mesmos tokens. Nenhuma tela inventa seu próprio botão ou cartão, e a auditoria cobre o conjunto. É esse o retrato de um projeto final aprovado: variedade de telas, unidade de sistema.",
"hands_on": [
"Escolha o tema do projeto e escreva público, páginas ou seções e conteúdo principal antes de codar.",
"Defina os tokens da identidade, incluindo tema escuro, e monte o catálogo mínimo de componentes.",
"Componha as páginas reaproveitando o sistema, registrando qualquer componente novo que nascer no caminho.",
"Implemente os estados de atrito: carregamento com skeleton, vazio, erro e sucesso onde fizer sentido.",
"Rode a auditoria completa em três larguras, com teclado, zoom, contraste e movimento reduzido.",
"Publique o projeto ou prepare a pasta final organizada, com um texto curto contando decisões e aprendizados.",
],
"exercise": "Entregue seu projeto final integrador: um site completo com pelo menos quatro páginas ou seções principais, sistema de tokens próprio, componentes consistentes, responsividade mobile-first, acessibilidade auditada e código organizado em camadas. Acompanhe com um relatório breve das decisões de design e dos resultados da auditoria.",
"solution_code": """<!-- Relatório de entrega — modelo de referência
  Projeto: site da padaria artesanal Trigo & Fogo
  Páginas: inicial, cardápio com filtros, encomendas, sobre e contato
  Sistema: tokens quentes (marrom, creme, laranja), tema noturno
           para o cardápio digital, botões e cartões da trilha
  Decisões:
  - Grade fluida no cardápio, sem media queries por coluna
  - Botão de encomenda grudado na base apenas no celular
  - Modal de confirmação do pedido com dialog nativo
  - Skeleton enquanto o cardápio do dia carrega
  Auditoria:
  - 360px, 768px e 1280px sem vazamentos
  - Teclado com foco visível em todos os interativos
  - Zoom de 200% íntegro e contraste aprovado
  - Animações só com transform e opacity; movimento reduzido ok
  Próximos passos: ligar o formulário de encomendas com
  JavaScript e publicar para receber pedidos reais.          -->""",
"solution_explanation": "O relatório modelo mostra o que uma entrega profissional comunica: escopo, sistema, decisões justificadas, auditoria com resultados e próximos passos. O site em si pode ter qualquer tema, desde que a integração e a consistência estejam demonstradas. Critério de acerto: outra pessoa consegue navegar, entender o código e continuar o projeto a partir do seu relatório.",
"challenge": "Depois da entrega, evolua o projeto por uma semana como produto real: adicione uma página nova reutilizando só o sistema existente, meça o tempo gasto e compare com o início da trilha. Depois apresente o projeto a alguém e registre o retorno recebido e os ajustes feitos a partir dele.",
"common_error": "O erro mais comum no projeto final é começar pelas telas sem sistema, e terminar com cinco páginas parecidas mas inconsistentes, impossíveis de manter juntas. Outro deslize é deixar a auditoria para depois da entrega e descobrir vazamentos e foco invisível com o projeto já publicado. Diagnóstico: se trocar a cor primária exige editar mais de um lugar, o sistema não foi construído; volte aos tokens antes de adicionar telas.",
"quiz": [
{"question": "Qual é a ordem profissional de construção do projeto final?", "answer": "Planejamento, tokens, componentes e só então as páginas.", "explanation": "Sistema antes de telas é o que garante coerência e velocidade em todas as páginas."},
{"question": "O que demonstra integração de verdade no projeto?", "answer": "Telas de naturezas diferentes compartilhando o mesmo sistema sem inconsistências.", "explanation": "Landing page, vitrine, painel e blog com os mesmos botões, cartões e tokens provam o domínio."},
{"question": "Quais são os próximos passos naturais depois da trilha de CSS?", "answer": "Dar vida às interfaces com JavaScript e publicar os projetos.", "explanation": "A camada visual está dominada; comportamento, dados e retorno de usuários reais são a próxima fronteira."},
],
"summary": "Você concluiu a trilha de CSS integrando seletores, cascata, layout, responsividade, componentes e sistema de design num projeto completo e auditado. Do primeiro seletor ao site inteiro, construiu o repertório visual da web moderna. Guarde este projeto como peça central do seu portfólio.",
"next_bridge": "Esta é a conclusão da trilha de CSS. Os próximos passos são a trilha de JavaScript, para dar comportamento e dados às interfaces que você já sabe desenhar, e a publicação dos seus projetos para receber retorno de usuários reais. Parabéns pela jornada até aqui — o próximo nível começa quando suas páginas ganham vida.",
},
]
