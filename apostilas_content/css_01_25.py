# -*- coding: utf-8 -*-
"""JL Code — CSS, aulas 1 a 25."""

LESSONS = [
{
"number": 1,
"title": "O que é CSS",
"objective": "Ao final desta aula, você saberá explicar o papel do CSS na construção de páginas, diferenciar conteúdo de apresentação e reconhecer o efeito visual de uma regra simples aplicada a títulos e parágrafos.",
"explanation": [
"CSS é a sigla de Cascading Style Sheets, ou Folhas de Estilo em Cascata. Se o HTML diz o que existe na página — um título, um parágrafo, um botão, uma foto —, o CSS diz como cada coisa aparece: cor, tamanho, espaçamento, posição e até movimento. Sem CSS, o navegador usa apenas seus estilos padrão, e todas as páginas teriam a mesma cara cinzenta e sem identidade.",
"Pense numa casa: o HTML é a estrutura, as paredes e os cômodos; o CSS é a pintura, o piso, a iluminação e a disposição dos móveis. Você pode reformar a decoração inteira sem derrubar parede alguma. É exatamente essa separação que permite trocar o visual de um site inteiro alterando um único arquivo, sem tocar no conteúdo de cada página.",
"Na prática, escrever CSS é declarar intenções visuais: quero os títulos em azul-marinho, quero o texto com respiro entre as linhas, quero os botões arredondados. O navegador lê essas declarações, encontra os elementos correspondentes no HTML e pinta a tela seguindo suas instruções. Quando uma declaração não é entendida, ela é simplesmente ignorada, e o restante continua funcionando.",
"Essa tolerância a erros é uma faca de dois gumes: a página nunca quebra por causa de uma linha errada, mas um erro de digitação pode passar despercebido. Por isso, desde o início, vale criar o hábito de mudar uma coisa de cada vez e olhar o resultado no navegador. CSS se aprende observando: alterou, salvou, recarregou, conferiu.",
],
"code": """/* HTML mínimo:
<h1>Padaria Trigo Dourado</h1>
<p>Pães artesanais todos os dias, a partir das 6h.</p>
*/
h1 {
  color: #8a4b12;
  font-size: 40px;
}
p {
  color: #444444;
  line-height: 1.6;
}""",
"code_explanation": [
"`h1 { ... }` — a regra mira todos os títulos de nível 1 da página.",
"`color: #8a4b12;` — pinta o texto do título num marrom dourado, cor da marca.",
"`font-size: 40px;` — define o tamanho da fonte do título em 40 pixels.",
"`p { ... }` — segunda regra, agora mirando os parágrafos.",
"`line-height: 1.6;` — aumenta o respiro entre as linhas do parágrafo, facilitando a leitura.",
],
"example2_title": "Aplicando numa página de uma clínica veterinária",
"example2_context": "Uma clínica veterinária tem uma página simples, só com título e parágrafo, mas quer transmitir calma e confiança. Com duas regras de CSS, o título ganha um verde sereno e o texto fica mais espaçado e legível para tutores que leem pelo celular.",
"code2": """/* HTML mínimo:
<h1>Clínica Vet Amigo Fiel</h1>
<p>Consultas, vacinas e banho com hora marcada.</p>
*/
h1 {
  color: #1e6f5c;
  font-family: Georgia, serif;
}
p {
  font-size: 18px;
  color: #333333;
}""",
"example2_explanation": "Aqui a estrutura HTML é idêntica à da padaria, mas a identidade muda por completo: verde em vez de marrom, fonte serifada em vez do padrão e texto maior. Isso mostra o poder da separação entre conteúdo e apresentação: o mesmo esqueleto veste marcas diferentes só trocando as declarações de estilo.",
"hands_on": [
"Crie uma pasta chamada minha-pagina e, dentro dela, um arquivo index.html com um h1 e um p sobre um tema que você goste.",
"Abra o arquivo no navegador e observe o visual padrão: fonte, cores e espaçamentos que o navegador escolheu sozinho.",
"Adicione uma tag style dentro do head e copie as regras do primeiro exemplo, adaptando as cores ao seu tema.",
"Salve, recarregue a página e compare: o que mudou no título e no parágrafo?",
"Troque o valor de color do h1 para uma cor bem diferente, salve e recarregue para confirmar que a mudança veio do seu CSS.",
"Apague temporariamente a regra do p, recarregue e note como o parágrafo volta ao padrão; depois restaure a regra.",
],
"exercise": "Crie uma página sobre um hobby seu com um h1 e dois parágrafos. Usando CSS, deixe o título numa cor à sua escolha com fonte de 36px e os parágrafos com cor cinza-escura e line-height de 1.7. O resultado deve ser visível ao recarregar o navegador.",
"solution_code": """/* HTML mínimo:
<h1>Meu hobby: fotografia</h1>
<p>Comecei fotografando o bairro onde moro.</p>
<p>Hoje registro paisagens em viagens.</p>
*/
h1 {
  color: #20509e;
  font-size: 36px;
}
p {
  color: #3a3a3a;
  line-height: 1.7;
}""",
"solution_explanation": "A solução usa duas regras simples: uma para o h1, com cor e tamanho, e outra para o p, que atinge os dois parágrafos de uma vez. O critério de acerto é visual e imediato: título azul e grande, texto espaçado e mais suave que o preto puro. Se algo não mudar, confira se a tag style está dentro do head e se salvou o arquivo.",
"challenge": "Adicione um segundo título h2 à página e crie uma regra para ele com cor diferente da do h1 e tamanho de 24px, mantendo harmonia com o restante. Observe como a hierarquia visual fica clara só com tamanho e cor.",
"common_error": "Um erro comum é escrever a regra de CSS solta no corpo da página, fora da tag style ou de um arquivo .css; o navegador então mostra o código como texto comum. Se você vir chaves e dois-pontos impressos na tela, o CSS está no lugar errado: mova-o para dentro de <style> no head. Outro deslize frequente é esquecer de salvar o arquivo antes de recarregar.",
"quiz": [
{"question": "Qual é a função principal do CSS numa página?", "answer": "Definir a apresentação visual dos elementos definidos pelo HTML.", "explanation": "O HTML estrutura o conteúdo; o CSS controla cores, tamanhos, espaçamentos e posições."},
{"question": "O que acontece se uma declaração de CSS tiver um erro de digitação?", "answer": "O navegador ignora aquela declaração e aplica o restante normalmente.", "explanation": "O CSS é tolerante a falhas, por isso erros passam despercebidos e exigem conferência visual."},
{"question": "Na regra p { color: #444444; }, o que o p representa?", "answer": "O seletor: ele indica que a regra vale para os parágrafos.", "explanation": "Antes das chaves fica quem recebe o estilo; dentro delas, o que muda."},
],
"summary": "Você viu que o CSS é a camada de apresentação da web: ele pinta, dimensiona e organiza visualmente o conteúdo que o HTML estrutura. Uma regra combina um seletor com declarações entre chaves, e o navegador aplica o que entende, ignorando o resto. Com poucas linhas, a mesma página ganha identidades completamente diferentes.",
"next_bridge": "Agora que você sabe para que serve o CSS, a próxima aula mostra as três formas de conectar estilos a uma página e quando usar cada uma.",
},
{
"number": 2,
"title": "Conectando uma folha de estilos",
"objective": "Ao final desta aula, você saberá ligar um arquivo CSS externo ao HTML com a tag link, usar a tag style interna e o atributo style inline, e escolher a forma adequada para cada situação.",
"explanation": [
"Existem três maneiras de entregar CSS ao navegador. A primeira é o arquivo externo: um arquivo separado, como estilos.css, ligado ao HTML pela tag link dentro do head. É a forma profissional, porque o mesmo arquivo serve para todas as páginas do site e pode ficar guardado no cache do navegador, acelerando visitas seguintes.",
"A segunda é a folha interna: as regras ficam dentro de uma tag style, também no head da própria página. Ela serve bem para páginas únicas, testes rápidos e exemplos de estudo, mas tem um custo: se dez páginas repetem as mesmas regras, qualquer ajuste precisa ser feito dez vezes, com risco de esquecer alguma.",
"A terceira é o estilo inline, escrito direto no atributo style de um elemento específico, como <p style=\"color: red\">. Ele vence quase todas as outras regras, o que parece prático, mas vira armadilha: espalha a apresentação pelo HTML inteiro e dificulta manutenção. Use inline só em casos pontuais e temporários, como um teste rápido.",
"A regra de bolso é simples: projeto de verdade usa arquivo externo; experimento de uma página só pode usar style interno; inline é exceção. E atenção ao caminho do arquivo: o href do link é relativo à página, então estilos.css na mesma pasta funciona, mas se o CSS estiver numa subpasta, o caminho precisa indicar isso, como css/estilos.css.",
],
"code": """<!-- index.html -->
<!DOCTYPE html>
<html lang=\"pt-BR\">
<head>
  <meta charset=\"UTF-8\">
  <title>Loja Flor de Lis</title>
  <link rel=\"stylesheet\" href=\"estilos.css\">
</head>
<body>
  <h1>Loja Flor de Lis</h1>
  <p>Arranjos para todas as ocasiões.</p>
</body>
</html>

/* estilos.css */
h1 {
  color: #7a1f4d;
}
p {
  font-size: 18px;
}""",
"code_explanation": [
"`<link rel=\"stylesheet\" href=\"estilos.css\">` — liga o arquivo externo; rel diz o tipo da relação e href, onde o arquivo está.",
"`<meta charset=\"UTF-8\">` — garante que acentos apareçam corretamente na página.",
"`h1 { color: #7a1f4d; }` — regra que mora no arquivo estilos.css, não no HTML.",
"Os dois arquivos ficam na mesma pasta, por isso o href é só o nome do arquivo.",
],
"example2_title": "Testando um aviso urgente com estilo inline",
"example2_context": "A mesma loja precisa destacar, só hoje, um aviso de horário especial. Em vez de criar uma regra nova no arquivo externo para algo passageiro, a pessoa usa estilo inline naquele parágrafo específico — e remove depois, sem deixar resíduo na folha de estilos.",
"code2": """<!-- trecho do index.html -->
<p>Funcionamos de segunda a sábado.</p>
<p style=\"color: #b00020; font-weight: bold;\">
  Hoje fechamos mais cedo, às 16h.
</p>""",
"example2_explanation": "O atributo style carrega as declarações direto no elemento, sem seletor nem chaves, separadas por ponto e vírgula. É rápido para um destaque temporário, mas repare no custo: se amanhã houver outro aviso, será preciso repetir o código. Para algo recorrente, uma classe no arquivo externo é o caminho certo, como veremos adiante.",
"hands_on": [
"Na pasta do exercício anterior, crie um arquivo estilos.css ao lado do index.html.",
"Mova as regras que estavam na tag style para dentro de estilos.css e apague a tag style do HTML.",
"Adicione no head a tag link apontando para estilos.css, salve os dois arquivos e recarregue: o visual deve continuar igual.",
"Renomeie temporariamente o arquivo para estilo.css, recarregue e veja a página perder todo o visual; depois desfaça e confirme que voltou.",
"Num parágrafo qualquer, adicione um style inline com uma cor chamativa e observe que só ele muda.",
"Remova o inline e, no arquivo externo, mude a cor do h1 para confirmar que o arquivo externo comanda o visual geral.",
],
"exercise": "Monte uma página de duas páginas (inicio.html e sobre.html) que compartilhem o mesmo estilos.css com regras para h1 e p. Altere uma cor no CSS e confirme que as duas páginas mudam juntas ao recarregar.",
"solution_code": """<!-- inicio.html e sobre.html têm no head: -->
<link rel=\"stylesheet\" href=\"estilos.css\">

/* estilos.css */
h1 {
  color: #14532d;
  font-size: 34px;
}
p {
  color: #333333;
  line-height: 1.6;
}""",
"solution_explanation": "O ponto do exercício é o compartilhamento: as duas páginas apontam para o mesmo arquivo, então uma única edição atualiza o site inteiro. Se só uma página mudar, provavelmente a outra está sem a tag link ou com o caminho errado. Confira também se os três arquivos estão na mesma pasta, para o href simples funcionar.",
"challenge": "Organize o projeto: crie uma subpasta css, mova o estilos.css para dentro dela e ajuste o href das páginas para css/estilos.css. Recarregue e confirme que o visual se mantém, provando que você domina caminhos relativos.",
"common_error": "O erro mais comum é a página aparecer sem estilo nenhum por causa do caminho: o href aponta para um lugar onde o arquivo não está, seja por nome digitado errado, extensão esquecida ou pasta diferente. Para diagnosticar, abra as ferramentas do navegador com F12 e veja na aba Rede (Network) se o arquivo CSS retornou erro 404; se retornou, o problema é o caminho, não o código.",
"quiz": [
{"question": "Qual forma de conectar CSS é recomendada para um site com várias páginas?", "answer": "Arquivo externo ligado com a tag link.", "explanation": "Um único arquivo serve a todas as páginas e pode ser reaproveitado pelo cache do navegador."},
{"question": "Onde fica a tag link que conecta a folha de estilos?", "answer": "Dentro do head do documento HTML.", "explanation": "O navegador carrega o CSS antes de desenhar o corpo da página, evitando um flash sem estilo."},
{"question": "Por que o estilo inline deve ser exceção?", "answer": "Porque espalha a apresentação pelo HTML e dificulta a manutenção.", "explanation": "Cada ajuste exigiria caçar atributos em vários elementos, em vez de editar uma regra central."},
],
"summary": "Você conheceu as três formas de entregar CSS: arquivo externo com link, folha interna com style e estilo inline no atributo. O arquivo externo é o padrão profissional por compartilhar regras entre páginas e aproveitar o cache. Caminhos relativos corretos são o detalhe que decide se o estilo aparece ou não.",
"next_bridge": "Com a folha conectada, a próxima aula destrincha a sintaxe de uma regra: seletores, propriedades, valores e a pontuação que mantém tudo funcionando.",
},
{
"number": 3,
"title": "Sintaxe: seletores, propriedades e valores",
"objective": "Ao final desta aula, você saberá ler e escrever regras de CSS identificando seletor, propriedade e valor, agrupar seletores e comentar o código sem quebrar a folha de estilos.",
"explanation": [
"Toda regra de CSS segue o mesmo molde: um seletor, abre-chaves, uma ou mais declarações e fecha-chaves. Cada declaração tem uma propriedade, dois-pontos, um valor e ponto e vírgula, como color: red;. O seletor responde quem recebe o estilo; as declarações respondem o que muda. Dominar esse molde é dominar a gramática inteira da linguagem.",
"As propriedades têm nomes em inglês e valores com formatos próprios: cores aceitam nomes, hexadecimais e funções; tamanhos pedem unidades como px ou rem; algumas propriedades aceitam palavras-chave, como bold ou center. Valor inválido para a propriedade faz o navegador descartar só aquela declaração, silenciosamente — por isso conferir visualmente é parte do trabalho.",
"Quando vários elementos compartilham o mesmo estilo, você pode agrupar seletores separando-os por vírgula: h1, h2, h3 { color: navy; }. Isso evita repetir o bloco três vezes e deixa claro que aqueles elementos formam um grupo visual. Já declarações dentro do mesmo bloco são separadas por ponto e vírgula; o último pode ser omitido, mas manter todos facilita editar depois.",
"Comentários em CSS usam /* e */ e podem ocupar várias linhas. Eles servem para explicar intenções, marcar seções da folha e desativar temporariamente uma regra durante um teste. Um bom hábito é comentar o porquê, não o óbvio: em vez de /* cor azul */, escreva /* azul da identidade visual, aprovado em janeiro */.",
],
"code": """/* Títulos da página de receitas */
h1, h2 {
  color: #6b3410;
  font-family: Georgia, serif;
}

p {
  font-size: 17px;
  line-height: 1.65;
  margin-bottom: 16px;
}""",
"code_explanation": [
"`h1, h2 { ... }` — seletores agrupados por vírgula: a regra vale para os dois títulos.",
"`color: #6b3410;` — propriedade color, valor hexadecimal, ponto e vírgula encerrando a declaração.",
"`font-family: Georgia, serif;` — lista de fontes em ordem de preferência, separadas por vírgula.",
"`margin-bottom: 16px;` — espaço abaixo de cada parágrafo, separando blocos de texto.",
"`/* Títulos ... */` — comentário ignorado pelo navegador, útil para quem lê o código.",
],
"example2_title": "Estilizando um cartão de visita digital",
"example2_context": "Um designer freelancer monta um cartão digital simples: nome, profissão e contato. Com seletores agrupados e declarações bem pontuadas, ele centraliza tudo e cria hierarquia sem repetir código.",
"code2": """/* HTML mínimo:
<h1>Marina Duarte</h1>
<h2>Designer de marcas</h2>
<p>contato@marinaduarte.exemplo</p>
*/
h1, h2, p {
  text-align: center;
  font-family: Arial, sans-serif;
}
h1 {
  font-size: 32px;
  margin-bottom: 4px;
}
h2 {
  font-size: 18px;
  color: #555555;
}""",
"example2_explanation": "A primeira regra agrupa os três elementos para o que eles têm em comum: centralização e fonte. Depois, regras individuais ajustam tamanho e cor de cada um. Esse padrão — base compartilhada, ajustes específicos — deixa a folha curta e fácil de manter, e você o usará o tempo todo.",
"hands_on": [
"Crie uma página com h1, h2 e dois parágrafos sobre um tema livre e conecte um arquivo estilos.css.",
"Escreva uma regra agrupando h1 e h2 com a mesma cor e fonte; salve e confira o resultado.",
"Adicione ao p três declarações: font-size, line-height e margin-bottom, cada uma terminada com ponto e vírgula.",
"Apague propositalmente um ponto e vírgula do meio do bloco, recarregue e observe qual declaração parou de funcionar.",
"Corrija a pontuação e confirme que tudo voltou; depois comente uma declaração com /* */ e veja o efeito sumir sem apagar a linha.",
"Descomente a declaração e escreva um comentário de seção no topo do arquivo explicando o que aquela parte faz.",
],
"exercise": "Escreva CSS para uma página de evento com h1, h2 e p: agrupe h1 e h2 com fonte Georgia e cor #243b6b; dê ao p font-size de 16px, line-height de 1.6 e color #333333. Inclua um comentário no topo do bloco.",
"solution_code": """/* Página do evento — títulos e texto */
h1, h2 {
  font-family: Georgia, serif;
  color: #243b6b;
}
p {
  font-size: 16px;
  line-height: 1.6;
  color: #333333;
}""",
"solution_explanation": "A solução agrupa o que é comum aos títulos e separa o parágrafo, com todas as declarações pontuadas. Para conferir, verifique se os dois títulos têm a mesma cor e fonte serifada e se o texto está espaçado. Se só o h1 mudar, provavelmente faltou a vírgula entre os seletores ou um deles foi digitado errado.",
"challenge": "Reescreva o exercício usando também h3 no grupo dos títulos e adicione uma declaração letter-spacing: 1px apenas ao h1. Observe como regras posteriores complementam a regra agrupada sem precisar repeti-la.",
"common_error": "Esquecer o ponto e vírgula entre declarações faz o navegador juntar duas declarações numa só inválida, e ambas somem: por exemplo, color: red font-size: 20px; não aplica nem a cor nem o tamanho. Outro erro clássico é usar vírgula decimal ou sinal de igual no lugar dos dois-pontos. Ao depurar, leia o bloco declaração por declaração, conferindo a pontuação.",
"quiz": [
{"question": "Numa declaração como font-size: 20px;, qual parte é a propriedade e qual é o valor?", "answer": "font-size é a propriedade; 20px é o valor.", "explanation": "A propriedade diz o que muda e o valor diz para quanto ou para qual opção."},
{"question": "Para que serve a vírgula entre seletores, como em h1, h2?", "answer": "Agrupar seletores para que a mesma regra valha para todos eles.", "explanation": "Sem a vírgula, o significado muda e vira outro tipo de seletor, que você verá em breve."},
{"question": "Como se escreve um comentário em CSS?", "answer": "Entre /* e */, podendo ocupar várias linhas.", "explanation": "Comentários são ignorados pelo navegador e servem para documentar e testar o código."},
],
"summary": "Você aprendeu o molde de toda regra: seletor, chaves e declarações no formato propriedade, dois-pontos, valor e ponto e vírgula. Agrupar seletores evita repetição, e comentários documentam intenções. Com a gramática dominada, o próximo passo é conhecer os tipos de seletores.",
"next_bridge": "A próxima aula aprofunda o seletor mais básico, o de elemento, e mostra quando ele basta e quando começa a atrapalhar.",
},
{
"number": 4,
"title": "Seletores de elemento",
"objective": "Ao final desta aula, você saberá usar seletores de elemento para criar a base visual de uma página, entender seu alcance global e reconhecer quando eles são amplos demais para o que você quer.",
"explanation": [
"O seletor de elemento usa o nome da tag, como p, h1, a ou img, e atinge todos os elementos daquele tipo na página, sem exceção. É a ferramenta ideal para a base do design: definir a fonte dos parágrafos, a cor dos links, o tamanho dos títulos. Uma única regra p { line-height: 1.6; } melhora a leitura de todos os textos do site de uma vez.",
"Esse alcance total é também o limite do seletor de elemento. Se a página tem um parágrafo de introdução que deveria ser maior que os demais, a regra p não distingue um do outro. Tentar resolver com regras cada vez mais específicas baseadas só em tags vira um emaranhado frágil, que quebra quando a estrutura do HTML muda.",
"Um uso muito comum é o chamado reset ou base: zerar margens padrão de body, h1 e p para partir de um ponto previsível, já que cada navegador traz espaçamentos próprios. Muitos projetos começam com regras de elemento para body, títulos, parágrafos, listas e links, e só depois refinam componentes com classes.",
"Vale lembrar que o seletor de elemento é o mais fraco na disputa entre regras, tema que veremos na aula de especificidade. Isso é uma vantagem para a base: qualquer classe aplicada depois consegue sobrescrever o padrão sem briga. Pense nos seletores de elemento como o acabamento padrão da casa; as classes serão a decoração de cada cômodo.",
],
"code": """/* Base tipográfica de um blog */
body {
  font-family: Arial, sans-serif;
  color: #222222;
}
h1 {
  font-size: 36px;
}
h2 {
  font-size: 26px;
}
p {
  line-height: 1.65;
}
a {
  color: #0b5cad;
}""",
"code_explanation": [
"`body { ... }` — define fonte e cor padrão que os demais elementos herdam.",
"`h1` e `h2` — tamanhos distintos criam a hierarquia dos títulos em todo o blog.",
"`p { line-height: 1.65; }` — todos os parágrafos ganham o mesmo respiro de leitura.",
"`a { color: #0b5cad; }` — todos os links ficam azuis, sinal visual de que são clicáveis.",
],
"example2_title": "Base visual de uma página de receitas",
"example2_context": "Um site de receitas quer consistência: toda foto com cantos arredondados, toda lista de ingredientes espaçada e todo título com a mesma cor quente. Seletores de elemento resolvem isso de uma vez, sem marcar cada item no HTML.",
"code2": """img {
  border-radius: 12px;
  max-width: 100%;
}
ul {
  line-height: 1.8;
}
h1, h2, h3 {
  color: #7c2d12;
}""",
"example2_explanation": "Aqui cada regra de elemento padroniza um tipo de conteúdo em todas as receitas: fotos sempre arredondadas e sem estourar a largura, listas sempre arejadas, títulos sempre no mesmo tom. Quando uma receita específica precisar fugir do padrão, uma classe fará o ajuste pontual sem desfazer a base.",
"hands_on": [
"Crie uma página de blog simples com h1, h2, três parágrafos e um link, conectando um estilos.css.",
"Aplique a base do primeiro exemplo e recarregue, observando fonte, tamanhos e cor do link.",
"Adicione um segundo h2 e mais dois parágrafos ao HTML, sem tocar no CSS, e veja como já nascem estilizados.",
"Mude o line-height do p para 1.2 e depois para 2, comparando a legibilidade em cada caso.",
"Adicione uma imagem à página e crie a regra img com border-radius e max-width do segundo exemplo.",
"Tente deixar só o primeiro parágrafo maior usando apenas seletor de elemento e perceba a limitação: todos mudam juntos.",
],
"exercise": "Crie a base visual de uma página de notícias usando apenas seletores de elemento: body com fonte Georgia e cor #1a1a1a; h1 com 38px; p com line-height 1.7; a com cor #8c1d40 e sem sublinhado (text-decoration: none).",
"solution_code": """body {
  font-family: Georgia, serif;
  color: #1a1a1a;
}
h1 {
  font-size: 38px;
}
p {
  line-height: 1.7;
}
a {
  color: #8c1d40;
  text-decoration: none;
}""",
"solution_explanation": "Cada regra mira um tipo de elemento e vale para a página inteira, que é exatamente o papel da base. Confira se o título está grande, o texto espaçado e os links na cor vinho sem sublinhado. Se o link continuar azul sublinhado, verifique se escreveu text-decoration corretamente e se a regra do a vem depois de qualquer outra que o afete.",
"challenge": "Adicione regras de elemento para blockquote (citação) com font-style: italic e cor #555555, e para small com font-size: 13px. Inclua esses elementos na página e veja a base crescer de forma organizada.",
"common_error": "Um erro frequente é escrever o seletor com sinais que não pertencem a ele, como .p ou #p, esperando atingir parágrafos: o ponto indica classe e a cerquilha indica id, então a regra simplesmente não encontra alvo e nada acontece. Se uma regra de elemento não surtir efeito, confira primeiro se o nome da tag está puro, sem ponto, sem cerquilha e sem erro de digitação como paragrafo em vez de p.",
"quiz": [
{"question": "O que um seletor de elemento como p atinge?", "answer": "Todos os parágrafos da página, sem exceção.", "explanation": "Ele mira pelo tipo da tag, não por características individuais de cada elemento."},
{"question": "Para que tipo de decisão o seletor de elemento é ideal?", "answer": "Para a base visual: padrões que valem para o site inteiro.", "explanation": "Fonte do corpo, tamanhos de título e cor de links são decisões globais típicas."},
{"question": "Por que .p não estiliza parágrafos?", "answer": "Porque o ponto indica seletor de classe, não de elemento.", "explanation": ".p procuraria elementos com class=\"p\", que provavelmente não existem na página."},
],
"summary": "Seletores de elemento miram pelo nome da tag e atingem todos os elementos daquele tipo, sendo perfeitos para a base visual do site. Seu alcance total é força e limite: não distinguem um parágrafo especial dos demais. Para ajustes pontuais e reutilizáveis, entram as classes.",
"next_bridge": "Na próxima aula, você aprende a criar classes para estilizar apenas os elementos que você marcar, reaproveitando o mesmo estilo onde quiser.",
},
{
"number": 5,
"title": "Seletores de classe",
"objective": "Ao final desta aula, você saberá criar classes no HTML, estilizá-las com o seletor de ponto, combinar várias classes num mesmo elemento e reutilizar estilos em diferentes partes da página.",
"explanation": [
"Uma classe é um rótulo que você coloca em elementos do HTML com o atributo class, como <p class=\"destaque\">. No CSS, o seletor de classe é o nome precedido de ponto: .destaque { ... }. Diferente do seletor de elemento, a classe atinge só quem carrega aquele rótulo, seja um parágrafo, um título ou um botão — a classe descreve o papel visual, não a tag.",
"É essa liberdade que torna as classes a ferramenta principal do CSS moderno. Você cria uma classe .botao e a aplica a links e a botões de verdade; cria .cartao e a usa em produtos, depoimentos e notícias. O estilo nasce uma vez e é reaproveitado em toda a página, e mudar a classe muda todos os lugares ao mesmo tempo.",
"Um elemento pode carregar várias classes separadas por espaço, como class=\"botao botao-primario\". Assim você compõe estilos: uma classe cuida da estrutura comum e outra, da variação. Essa composição é a base de sistemas de design inteiros, em que componentes são montados combinando peças pequenas e previsíveis.",
"Nomear bem as classes é metade do trabalho. Prefira nomes que descrevem o papel ou o componente — .aviso, .preco, .menu-item — em vez da aparência momentânea, como .texto-vermelho, porque a cor pode mudar amanhã e o nome viraria mentira. Use letras minúsculas e hífens para separar palavras, como .cartao-produto, e evite acentos e espaços dentro do nome.",
],
"code": """/* HTML mínimo:
<p>Texto comum da página.</p>
<p class=\"destaque\">Inscrições abertas até sexta!</p>
<a class=\"botao\" href=\"#\">Quero participar</a>
*/
.destaque {
  background-color: #fff3cd;
  padding: 12px;
  border-radius: 8px;
}
.botao {
  background-color: #0b5cad;
  color: #ffffff;
  padding: 10px 18px;
  border-radius: 999px;
  text-decoration: none;
}""",
"code_explanation": [
"`.destaque { ... }` — o ponto indica classe; só o parágrafo marcado recebe o fundo amarelo.",
"`padding: 12px;` — respiro interno para o texto não colar nas bordas do destaque.",
"`.botao { ... }` — transforma um link comum em botão visual, com fundo, cor e cantos bem arredondados.",
"`text-decoration: none;` — remove o sublinhado padrão do link dentro do botão.",
],
"example2_title": "Cartões de produto numa loja de plantas",
"example2_context": "Uma loja de plantas exibe vários produtos com o mesmo visual de cartão, mas um deles está em promoção e precisa de um selo de preço diferente. Classes compostas resolvem: .cartao para todos, .preco para os valores e .preco-promocao só para o item em oferta.",
"code2": """/* HTML mínimo:
<div class=\"cartao\">
  <h3>Samambaia</h3>
  <p class=\"preco\">R$ 45,00</p>
</div>
<div class=\"cartao\">
  <h3>Jiboia</h3>
  <p class=\"preco preco-promocao\">R$ 29,90</p>
</div>
*/
.cartao {
  border: 1px solid #d8e2d0;
  border-radius: 12px;
  padding: 16px;
}
.preco {
  font-weight: bold;
  color: #2e5e2e;
}
.preco-promocao {
  color: #b00020;
}""",
"example2_explanation": "Os dois cartões compartilham .cartao e .preco, garantindo consistência. O preço promocional carrega duas classes: herda o negrito de .preco e troca só a cor com .preco-promocao. É a composição em ação: cada classe faz uma parte do trabalho, e nenhuma precisa repetir o que a outra já fez.",
"hands_on": [
"Crie uma página com três parágrafos e marque apenas o segundo com class=\"destaque\".",
"No CSS, escreva a regra .destaque do primeiro exemplo e confirme que só o parágrafo marcado muda.",
"Adicione um link com class=\"botao\" e aplique a regra correspondente; compare com um link comum ao lado.",
"Marque outro parágrafo também como destaque e veja o estilo se repetir sem nenhuma linha nova de CSS.",
"Num dos destaques, adicione uma segunda classe, como class=\"destaque grande\", e crie .grande com font-size maior.",
"Remova a classe de um elemento e recarregue para confirmar que o estilo some junto com o rótulo.",
],
"exercise": "Numa página de curso, crie as classes .aviso (fundo #fdecea, cor #7a1f1f, padding 12px) e .preco (font-size 28px, negrito, cor #14532d). Aplique .aviso a um parágrafo e .preco a outro, mantendo um terceiro parágrafo sem classe para comparar.",
"solution_code": """/* HTML mínimo:
<p class=\"aviso\">Turma de março com vagas limitadas.</p>
<p class=\"preco\">R$ 197,00</p>
<p>Pagamento em até 3 vezes.</p>
*/
.aviso {
  background-color: #fdecea;
  color: #7a1f1f;
  padding: 12px;
}
.preco {
  font-size: 28px;
  font-weight: bold;
  color: #14532d;
}""",
"solution_explanation": "Cada classe carrega um papel visual claro e atinge só o elemento marcado, enquanto o parágrafo sem classe mantém o padrão. O acerto se confere visualmente: aviso avermelhado com respiro, preço grande e verde, texto comum intacto. Se tudo mudar junto, provavelmente você usou seletor de elemento em vez de classe.",
"challenge": "Crie uma classe .botao e uma variação .botao-secundario que mude apenas fundo e cor do texto. Aplique as duas juntas num link e só .botao em outro, comparando o resultado da composição.",
"common_error": "O erro clássico é esquecer o ponto no CSS ou colocá-lo no HTML: no HTML escreve-se class=\"destaque\", sem ponto; no CSS, .destaque, com ponto. Outro deslize é usar nomes diferentes nos dois lados, como destaque no HTML e .destaques no CSS. Quando uma classe não funciona, compare os dois nomes letra por letra, incluindo maiúsculas, pois CSS diferencia maiúsculas de minúsculas nos nomes de classe.",
"quiz": [
{"question": "Como se escreve no CSS o seletor da classe aviso?", "answer": ".aviso, com um ponto antes do nome.", "explanation": "O ponto é o sinal que indica seletor de classe; no HTML, o nome vai sem ponto."},
{"question": "Um elemento pode ter mais de uma classe?", "answer": "Sim, separando os nomes por espaço no atributo class.", "explanation": "Isso permite compor estilos, como class=\"preco preco-promocao\"."},
{"question": "Por que nomear a classe pelo papel, e não pela cor?", "answer": "Porque a aparência pode mudar e o nome passaria a mentir.", "explanation": ".aviso continua fazendo sentido mesmo se o fundo deixar de ser vermelho."},
],
"summary": "Classes são rótulos reutilizáveis: você marca elementos no HTML e os estiliza com o seletor de ponto, atingindo só quem carrega o rótulo. Combinar várias classes num elemento permite compor componentes sem repetir código. Bons nomes descrevem o papel, não a aparência do momento.",
"next_bridge": "Se a classe é para muitos elementos, a próxima aula apresenta o id, o seletor pensado para um único elemento da página — e seus cuidados.",
},
{
"number": 6,
"title": "Seletores de id",
"objective": "Ao final desta aula, você saberá usar o atributo id e o seletor de cerquilha para estilizar um elemento único, entender por que ids são fortes demais para o uso cotidiano e quando eles realmente fazem sentido.",
"explanation": [
"O id é um identificador único: cada valor de id só pode aparecer uma vez na página, como o número de um documento. No HTML, escreve-se <header id=\"topo\">; no CSS, o seletor usa a cerquilha: #topo { ... }. Ele mira exatamente aquele elemento, e nenhum outro pode compartilhar o mesmo id sem quebrar a regra de unicidade.",
"Essa unicidade tem usos legítimos: âncoras de navegação, como links que rolam até #contato; ligação entre label e campo de formulário; e ganchos para JavaScript encontrar um elemento específico. Para estilização pura, porém, o id costuma ser exagero, porque seu peso na cascata é muito alto e dificulta sobrescrever o estilo depois.",
"Imagine que o cabeçalho foi estilizado com #topo e, meses depois, você quer uma variação dele numa página especial usando uma classe. A classe perde a disputa para o id, e a saída tentadora é empilhar regras cada vez mais fortes, criando uma guerra de especificidade. Com classes desde o início, variações são simples e previsíveis.",
"A recomendação prática da indústria é: estilize com classes; reserve ids para âncoras, formulários e JavaScript. Se você se pegar criando #titulo1, #titulo2 e #titulo3 para coisas parecidas, isso é sinal de que uma classe .titulo resolveria melhor, com menos código e mais flexibilidade.",
],
"code": """/* HTML mínimo:
<header id=\"topo\">
  <h1>Consultório Sorriso</h1>
</header>
<main>
  <p>Bem-vindo ao nosso consultório.</p>
</main>
*/
#topo {
  background-color: #0e4d64;
  color: #ffffff;
  padding: 24px;
}""",
"code_explanation": [
"`#topo { ... }` — a cerquilha indica seletor de id, mirando o único elemento com id=\"topo\".",
"`background-color: #0e4d64;` — fundo azul-petróleo só no cabeçalho identificado.",
"`color: #ffffff;` — texto branco para contrastar com o fundo escuro.",
"`padding: 24px;` — respiro interno generoso, típico de um cabeçalho de página.",
],
"example2_title": "Âncora para a seção de contato",
"example2_context": "Uma página longa de um escritório de advocacia tem um menu com link para Contato. O id na seção permite o salto direto, e uma regra com o mesmo id dá destaque visual à área quando ela é o destino da navegação.",
"code2": """/* HTML mínimo:
<nav><a href=\"#contato\">Contato</a></nav>
<section id=\"contato\">
  <h2>Contato</h2>
  <p>contato@escritorio.exemplo</p>
</section>
*/
#contato {
  background-color: #f4f1ea;
  padding: 20px;
  border-top: 4px solid #8a6d3b;
}""",
"example2_explanation": "Aqui o id cumpre duas funções: é o destino do link href=\"#contato\", que faz a página rolar até a seção, e o gancho do estilo. Mesmo assim, note que o visual poderia vir de uma classe .secao-contato; o id entra principalmente pela âncora. Separar essas responsabilidades deixa o código mais fácil de evoluir.",
"hands_on": [
"Crie uma página com header id=\"topo\", um main com parágrafos e uma section id=\"contato\" no final.",
"Aplique a regra #topo do primeiro exemplo e confirme que só o cabeçalho ganha o fundo escuro.",
"Adicione no topo um link href=\"#contato\" e clique nele para ver a página rolar até a seção.",
"Estilize #contato com fundo claro e padding, como no segundo exemplo.",
"Duplique o id=\"topo\" em outro elemento, recarregue e observe que o navegador estiliza os dois, mas o HTML fica inválido; remova a duplicação.",
"Tente mudar a cor do cabeçalho com uma classe aplicada a ele e note que o id vence a disputa; guarde essa observação para a aula de especificidade.",
],
"exercise": "Numa página de evento, crie uma section id=\"inscricao\" com título e parágrafo, um link no topo apontando para #inscricao e a regra #inscricao com fundo #eef4ff, padding de 20px e borda esquerda de 4px sólida na cor #20509e.",
"solution_code": """/* HTML mínimo:
<a href=\"#inscricao\">Inscreva-se</a>
<section id=\"inscricao\">
  <h2>Inscrição</h2>
  <p>Preencha o formulário para garantir sua vaga.</p>
</section>
*/
#inscricao {
  background-color: #eef4ff;
  padding: 20px;
  border-left: 4px solid #20509e;
}""",
"solution_explanation": "A solução usa o id como âncora e como gancho de estilo da seção única de inscrição. Confira clicando no link: a página deve rolar até a seção destacada em azul claro. Se o clique não rolar, compare o href com o id letra por letra; se o estilo não aparecer, confira a cerquilha no seletor.",
"challenge": "Reescreva o exercício movendo o visual para uma classe .secao-inscricao, mantendo o id apenas para a âncora. Compare: o resultado visual é o mesmo, mas agora o estilo poderia ser reaproveitado em outra página ou seção.",
"common_error": "Dois erros se repetem: repetir o mesmo id em vários elementos, o que invalida o HTML e torna âncoras e JavaScript imprevisíveis; e confundir os sinais, escrevendo .topo para um id ou #destaque para uma classe. Lembre o par: ponto é classe, cerquilha é id. Se a regra não encontra o alvo, o sinal trocado é o primeiro suspeito.",
"quiz": [
{"question": "Quantas vezes um mesmo id pode aparecer numa página?", "answer": "Uma única vez; ele é um identificador único.", "explanation": "Repetir ids invalida o HTML e quebra âncoras e buscas por JavaScript."},
{"question": "Qual sinal indica seletor de id no CSS?", "answer": "A cerquilha, como em #topo.", "explanation": "Ponto indica classe; cerquilha indica id."},
{"question": "Por que preferir classes para estilizar?", "answer": "Porque são reutilizáveis e mais fáceis de sobrescrever.", "explanation": "O id tem peso alto na cascata e só serve para um elemento, gerando rigidez."},
],
"summary": "O id identifica um único elemento e é selecionado com cerquilha, sendo ótimo para âncoras, formulários e JavaScript. Para apresentação, seu peso excessivo atrapalha variações e manutenção, por isso classes são a escolha padrão. Saber separar identidade de aparência é um marco de maturidade no CSS.",
"next_bridge": "Até aqui, cada seletor mirava um alvo simples. A próxima aula combina seletores para mirar elementos dentro de outros, com os combinadores descendente e filho.",
},
{
"number": 7,
"title": "Combinadores: descendente e filho",
"objective": "Ao final desta aula, você saberá mirar elementos dentro de outros usando o combinador descendente (espaço) e o combinador filho (sinal de maior), escolhendo o alcance certo para cada regra.",
"explanation": [
"Combinadores ligam dois seletores para descrever uma relação na árvore do HTML. O mais usado é o descendente, representado por um espaço: .menu a significa qualquer link dentro de um elemento com a classe menu, em qualquer profundidade. É assim que você estiliza os links do menu sem afetar os links do texto, sem precisar de classe em cada link.",
"O combinador filho usa o sinal de maior: .menu > li atinge apenas os itens que são filhos diretos do menu, ignorando itens de submenus aninhados mais fundo. A diferença parece sutil, mas decide resultados: descendente é amplo e tolerante a mudanças de estrutura; filho é preciso e protege níveis internos de receberem o estilo do nível externo.",
"Combinar seletores também reduz a necessidade de classes repetidas no HTML. Em vez de marcar cada parágrafo de um artigo, .artigo p cuida de todos. O cuidado é não exagerar na profundidade: seletores como body main section article p são frágeis, porque qualquer mudança na estrutura quebra a regra, e difíceis de ler. Dois ou três níveis costumam bastar.",
"Uma boa prática é ancorar o combinador numa classe de componente: .cartao h3, .rodape a, .formulario label. Assim o estilo fica contido no componente e não vaza para o resto da página. Se o componente for movido para outro lugar do HTML, as regras continuam funcionando, pois dependem da classe, não da posição na página.",
],
"code": """/* HTML mínimo:
<nav class=\"menu\">
  <a href=\"#\">Início</a>
  <a href=\"#\">Cursos</a>
</nav>
<p>Veja também <a href=\"#\">nossos artigos</a>.</p>
*/
.menu a {
  color: #ffffff;
  background-color: #14532d;
  padding: 8px 14px;
  text-decoration: none;
}""",
"code_explanation": [
"`.menu a` — o espaço é o combinador descendente: links dentro do menu, em qualquer profundidade.",
"Os links do menu viram botões verdes; o link dentro do parágrafo não é atingido.",
"`padding: 8px 14px;` — respiro vertical de 8px e horizontal de 14px em cada link do menu.",
"Nenhuma classe foi necessária nos links: o contexto .menu já os identifica.",
],
"example2_title": "Lista de ingredientes com subitens",
"example2_context": "Uma receita tem uma lista principal de ingredientes e, dentro de um item, uma sublista de temperos. O combinador filho garante que só os itens principais fiquem em negrito, sem destacar os temperos internos.",
"code2": """/* HTML mínimo:
<ul class=\"ingredientes\">
  <li>Farinha de trigo</li>
  <li>Temperos
    <ul>
      <li>Sal</li>
      <li>Páprica</li>
    </ul>
  </li>
  <li>Ovos</li>
</ul>
*/
.ingredientes > li {
  font-weight: bold;
  margin-bottom: 8px;
}
.ingredientes li li {
  font-weight: normal;
  color: #555555;
}""",
"example2_explanation": "Com .ingredientes > li, apenas os filhos diretos recebem negrito e espaçamento; os itens da sublista ficam de fora. A segunda regra usa descendente encadeado para alcançar justamente esses itens internos e deixá-los mais discretos. Trocar o sinal de maior por espaço na primeira regra faria todos os itens, inclusive temperos, ficarem em negrito.",
"hands_on": [
"Crie uma página com um nav class=\"menu\" contendo três links e um parágrafo com um link no meio do texto.",
"Aplique a regra .menu a do exemplo e confirme que só os links do menu viram botões.",
"Envolva um dos links do menu num span extra e recarregue: o estilo continua, pois descendente aceita qualquer profundidade.",
"Monte a lista de ingredientes do segundo exemplo, com a sublista de temperos.",
"Aplique .ingredientes > li e observe que os temperos não ficam em negrito.",
"Troque o sinal de maior por espaço, recarregue, compare o resultado e depois restaure a versão com filho direto.",
],
"exercise": "Numa página com um artigo class=\"artigo\" contendo h2, parágrafos e uma citação com parágrafo dentro, estilize .artigo p com line-height 1.7 e .artigo > p com font-size 18px. Explique no comentário do CSS por que a citação recebe só uma das regras.",
"solution_code": """/* .artigo p atinge todos os parágrafos do artigo,
   inclusive o da citação.
   .artigo > p atinge só os filhos diretos,
   deixando a citação com tamanho padrão. */
.artigo p {
  line-height: 1.7;
}
.artigo > p {
  font-size: 18px;
}""",
"solution_explanation": "O parágrafo da citação é descendente do artigo, mas não filho direto, pois está dentro do blockquote; por isso recebe o espaçamento de linha, mas não o tamanho maior. O critério de acerto é exatamente essa diferença visível entre o texto principal e a citação. Se ambos ficarem grandes, o sinal de maior provavelmente foi trocado por espaço.",
"challenge": "Crie um rodapé class=\"rodape\" com links e uma lista de redes sociais aninhada. Use combinadores para deixar os links do rodapé brancos e apenas os itens diretos da lista em linha de destaque, sem classes adicionais nos itens.",
"common_error": "Confundir espaço com vírgula é o erro clássico: .menu, a estiliza o menu e todos os links da página, enquanto .menu a estiliza só os links dentro do menu. Um caractere muda completamente o alcance. Se uma regra atingir elementos demais, procure uma vírgula indevida; se atingir de menos, talvez o combinador filho esteja barrando níveis que você queria alcançar.",
"quiz": [
{"question": "O que significa o espaço em .menu a?", "answer": "Combinador descendente: links dentro do menu, em qualquer profundidade.", "explanation": "O espaço descreve relação de ancestralidade, não uma lista de seletores."},
{"question": "Qual a diferença entre .lista li e .lista > li?", "answer": "O primeiro atinge todos os itens internos; o segundo, só filhos diretos.", "explanation": "O sinal de maior restringe a um nível; o espaço aceita qualquer profundidade."},
{"question": "Por que evitar seletores muito longos, como body main section article p?", "answer": "Porque ficam frágeis a mudanças de estrutura e difíceis de ler.", "explanation": "Ancorar numa classe de componente, como .artigo p, é mais resistente e claro."},
],
"summary": "Combinadores descrevem relações: espaço para descendente em qualquer profundidade e sinal de maior para filho direto. Eles permitem estilizar por contexto, sem classes repetidas, desde que ancorados em componentes e sem exagero de profundidade. Dominar o alcance de cada um evita vazamentos de estilo.",
"next_bridge": "Além de pai e filho, elementos vizinhos também podem ser mirados. A próxima aula apresenta os combinadores de irmãos.",
},
{
"number": 8,
"title": "Combinadores de irmãos",
"objective": "Ao final desta aula, você saberá usar os combinadores de irmão adjacente (+) e de irmãos em geral (~) para estilizar elementos conforme o vizinho que vem antes deles.",
"explanation": [
"Irmãos são elementos que compartilham o mesmo pai e aparecem lado a lado no HTML, como um título seguido de parágrafos. O combinador de irmão adjacente, representado pelo sinal de mais, mira o elemento imediatamente seguinte: h2 + p atinge apenas o primeiro parágrafo depois de cada h2. É perfeito para dar destaque à abertura de cada seção.",
"O combinador de irmãos em geral, representado pelo til, é mais amplo: h2 ~ p atinge todos os parágrafos que vêm depois de um h2, dentro do mesmo pai, não importa quantos elementos existam entre eles. A diferença é de alcance: o mais é cirúrgico, o til é abrangente. Ambos só olham para frente; CSS não seleciona o irmão anterior com esses combinadores.",
"Um uso clássico do adjacente é espaçamento entre itens: li + li { margin-top: 8px; } coloca espaço entre itens da lista sem sobrar margem antes do primeiro. O mesmo truque serve para botões lado a lado, cartões empilhados e parágrafos: p + p cria respiro entre parágrafos sem afetar o primeiro após um título.",
"Esses combinadores brilham quando o estilo depende da vizinhança, algo que classes sozinhas exigiriam marcação manual repetida. O cuidado é lembrar que eles dependem da ordem no HTML: se alguém inserir um elemento entre o título e o parágrafo, o adjacente deixa de casar. Para relações estáveis e previsíveis, como título e abertura, isso é aceitável e até desejável.",
],
"code": """/* HTML mínimo:
<article>
  <h2>Como começar a correr</h2>
  <p>Os primeiros quilômetros pedem paciência.</p>
  <p>Depois, o corpo se adapta ao ritmo.</p>
</article>
*/
h2 + p {
  font-size: 20px;
  color: #333333;
}
p + p {
  margin-top: 14px;
}""",
"code_explanation": [
"`h2 + p` — só o parágrafo imediatamente após o h2 ganha fonte maior, como abertura da seção.",
"`p + p` — parágrafos que seguem outro parágrafo recebem margem superior, criando respiro entre eles.",
"O primeiro parágrafo não recebe a margem de p + p, pois antes dele há um título, não um parágrafo.",
"Ambas as regras dependem da ordem dos elementos dentro do mesmo pai, o article.",
],
"example2_title": "Espaçando itens de uma lista de tarefas",
"example2_context": "Uma lista de tarefas precisa de separação visual entre itens, mas sem espaço extra antes do primeiro nem depois do último. O combinador adjacente resolve com uma única regra que se adapta a qualquer quantidade de itens.",
"code2": """/* HTML mínimo:
<ul class=\"tarefas\">
  <li>Revisar o relatório</li>
  <li>Responder e-mails</li>
  <li>Preparar a apresentação</li>
</ul>
*/
.tarefas li {
  background-color: #f6f6f6;
  padding: 10px 14px;
  border-radius: 8px;
}
.tarefas li + li {
  margin-top: 10px;
}""",
"example2_explanation": "Cada item ganha fundo e respiro interno pela primeira regra. A segunda adiciona margem superior apenas a itens precedidos por outro item, ou seja, todos menos o primeiro. Se a lista crescer para vinte tarefas, o espaçamento continua correto sem tocar no CSS — é a vizinhança trabalhando por você.",
"hands_on": [
"Crie um artigo com h2 seguido de três parágrafos e aplique as regras do primeiro exemplo.",
"Observe que só o primeiro parágrafo fica maior e que o respiro aparece entre o segundo e o terceiro.",
"Insira um span entre o h2 e o primeiro parágrafo, recarregue e veja o destaque sumir; depois remova o span.",
"Monte a lista de tarefas do segundo exemplo com cinco itens e confira o espaçamento uniforme.",
"Troque li + li por li ~ li na regra de margem e perceba que o resultado, neste caso, é o mesmo; reflita sobre o porquê.",
"Crie uma situação em que o til e o mais diferem: h2 seguido de p, div e outro p, testando h2 + p e h2 ~ p.",
],
"exercise": "Numa página com h3 seguido de parágrafo, imagem e outro parágrafo, use h3 ~ p para deixar todos os parágrafos após o h3 com cor #444444 e h3 + p para deixar apenas o primeiro em negrito. Verifique visualmente a diferença de alcance.",
"solution_code": """/* HTML mínimo:
<h3>Destino da viagem</h3>
<p>Chegamos ao amanhecer.</p>
<img src=\"praia.jpg\" alt=\"Praia ao amanhecer\">
<p>O mar estava calmo.</p>
*/
h3 ~ p {
  color: #444444;
}
h3 + p {
  font-weight: bold;
}""",
"solution_explanation": "O til alcança os dois parágrafos posteriores ao h3, mesmo com a imagem no meio, enquanto o mais atinge só o parágrafo colado no título. O acerto aparece quando ambos estão cinza, mas apenas o primeiro está em negrito. Se os dois ficarem em negrito, provavelmente o mais foi trocado pelo til.",
"challenge": "Use o padrão de espaçamento entre irmãos para uma fileira de botões: .acoes button + button com margin-left de 12px. Adicione e remova botões do HTML e confirme que o espaçamento se ajusta sozinho, sem margem sobrando nas pontas.",
"common_error": "Esperar que o combinador olhe para trás é o erro mais comum: p + h2 não estiliza o parágrafo antes do título, e sim um h2 que venha depois de um parágrafo — a leitura é da esquerda para a direita, e quem recebe o estilo é o elemento da direita. Outro deslize é esquecer que os irmãos precisam ter o mesmo pai; elementos em contêineres diferentes não são irmãos, mesmo visualmente vizinhos.",
"quiz": [
{"question": "O que h2 + p seleciona?", "answer": "Apenas o parágrafo imediatamente seguinte a um h2, dentro do mesmo pai.", "explanation": "O sinal de mais é o combinador de irmão adjacente, cirúrgico e dependente da ordem."},
{"question": "Qual a diferença entre + e ~?", "answer": "O + exige vizinhança imediata; o ~ aceita qualquer irmão posterior.", "explanation": "Com o til, elementos entre os irmãos não impedem o casamento do seletor."},
{"question": "Por que li + li é útil para espaçamento?", "answer": "Porque coloca margem entre itens sem sobrar antes do primeiro.", "explanation": "Só itens precedidos por outro item recebem a margem, em qualquer tamanho de lista."},
],
"summary": "Os combinadores de irmãos estilizam conforme a vizinhança: o mais mira o irmão imediatamente seguinte e o til, todos os irmãos posteriores. Eles resolvem aberturas de seção e espaçamentos entre itens com elegância. Lembre que só olham para frente e exigem o mesmo pai.",
"next_bridge": "A próxima aula mira elementos pelos seus atributos, como links que abrem em nova aba ou campos de um tipo específico.",
},
{
"number": 9,
"title": "Seletores de atributo",
"objective": "Ao final desta aula, você saberá selecionar elementos por atributos e valores, usando presença, igualdade, prefixo, sufixo e trecho, para estilizar links, campos e itens marcados com dados.",
"explanation": [
"Seletores de atributo usam colchetes para mirar elementos conforme seus atributos do HTML. A forma mais simples testa apenas a presença: [disabled] atinge qualquer elemento desativado, e [title] atinge quem tem dica de título. É uma maneira de estilizar pelo estado ou pela marcação que já existe, sem inventar classes novas.",
"A forma com igualdade testa o valor exato: input[type=\"email\"] atinge só campos de e-mail, e a[target=\"_blank\"] atinge links que abrem em nova aba. As aspas em volta do valor são recomendadas sempre, e o valor precisa casar exatamente, incluindo maiúsculas e minúsculas, salvo se você adicionar a letra i antes do fecha-colchetes para ignorar caixa.",
"Existem variações por trecho do valor: [href^=\"https\"] casa valores que começam com https, [href$=\".pdf\"] casa os que terminam em .pdf e [href*=\"promocao\"] casa os que contêm o trecho em qualquer posição. Com isso dá para marcar links externos, arquivos para baixar e endereços especiais com ícones ou cores próprias, de forma automática.",
"Atributos data-* também entram no jogo: [data-status=\"pago\"] pode pintar pedidos pagos de verde e [data-status=\"pendente\"] de âmbar, ligando o visual diretamente ao dado. O cuidado é o desempenho e a clareza: seletores de atributo muito genéricos, como [class*=\"bot\"], são frágeis e difíceis de entender; prefira valores claros e combinados com o elemento ou a classe do componente.",
],
"code": """/* HTML mínimo:
<form>
  <input type=\"text\" placeholder=\"Seu nome\">
  <input type=\"email\" placeholder=\"Seu e-mail\">
  <input type=\"submit\" value=\"Enviar\" disabled>
</form>
*/
input[type=\"email\"] {
  border: 2px solid #0b5cad;
}
input[disabled] {
  opacity: 0.5;
  cursor: not-allowed;
}""",
"code_explanation": [
"`input[type=\"email\"]` — só o campo de e-mail ganha a borda azul, destacando onde digitar o endereço.",
"`input[disabled]` — presença do atributo: o botão desativado fica translúcido.",
"`cursor: not-allowed;` — o ponteiro comunica visualmente que aquele botão não pode ser clicado.",
"`opacity: 0.5;` — metade de opacidade reforça a ideia de indisponibilidade.",
],
"example2_title": "Marcando links de download e externos",
"example2_context": "Uma página de materiais de estudo mistura links comuns, arquivos PDF e sites externos. Com seletores por sufixo e prefixo, cada tipo ganha uma cor própria automaticamente, sem que quem escreve o conteúdo precise lembrar de classes.",
"code2": """/* HTML mínimo:
<a href=\"aula1.html\">Aula 1</a>
<a href=\"apostila.pdf\">Apostila em PDF</a>
<a href=\"https://exemplo.com\" target=\"_blank\">Site parceiro</a>
*/
a[href$=\".pdf\"] {
  color: #b00020;
  font-weight: bold;
}
a[target=\"_blank\"] {
  color: #6a1b9a;
}""",
"example2_explanation": "O seletor com $= reconhece links terminados em .pdf e os destaca em vermelho negrito, sinalizando download. Já o de igualdade em target marca links que abrem em nova aba com roxo. Quem publica um novo PDF não precisa fazer nada: o estilo acompanha o atributo, não a memória de quem edita.",
"hands_on": [
"Crie um formulário com campos de texto, e-mail, senha e um botão de envio desativado.",
"Aplique input[type=\"email\"] com borda colorida e confirme que só o campo de e-mail muda.",
"Adicione a regra input[disabled] e observe o botão translúcido com cursor de proibido ao passar o mouse.",
"Crie três links: um interno, um terminado em .pdf e um com target=\"_blank\", aplicando as regras do segundo exemplo.",
"Teste o prefixo: adicione a[href^=\"https\"] com sublinhado pontilhado e veja quais links são atingidos.",
"Troque o valor de um atributo no HTML, por exemplo de .pdf para .docx, e confirme que o estilo acompanha a mudança.",
],
"exercise": "Numa lista de pedidos, cada item tem data-status com valores pago, pendente ou cancelado. Escreva regras com seletores de atributo para pintar pagos de verde (#14532d), pendentes de âmbar (#8a6d00) e cancelados de cinza (#777777) com texto riscado.",
"solution_code": """/* HTML mínimo:
<li data-status=\"pago\">Pedido 101</li>
<li data-status=\"pendente\">Pedido 102</li>
<li data-status=\"cancelado\">Pedido 103</li>
*/
[data-status=\"pago\"] {
  color: #14532d;
}
[data-status=\"pendente\"] {
  color: #8a6d00;
}
[data-status=\"cancelado\"] {
  color: #777777;
  text-decoration: line-through;
}""",
"solution_explanation": "Cada regra casa o valor exato de data-status, ligando o visual diretamente ao estado do pedido. Para conferir, mude o status de um item no HTML e veja a cor acompanhar sem tocar no CSS. Se nada mudar, verifique aspas e ortografia do valor, pois a igualdade é exata e diferencia maiúsculas de minúsculas.",
"challenge": "Combine seletores: estilize apenas links externos que também sejam PDF, usando a[href^=\"https\"][href$=\".pdf\"]. Crie links de teste que satisfaçam uma, outra e as duas condições para provar que só o último recebe o estilo.",
"common_error": "Esquecer os colchetes ou trocar o operador é o erro típico: a href=\".pdf\" não significa nada, e usar = quando queria $= faz a regra procurar um href exatamente igual a .pdf, que nunca existe. Outro deslize é omitir as aspas em valores com caracteres especiais, como pontos e barras, o que invalida o seletor. Na dúvida, sempre use aspas e confira o operador: ^ começo, $ fim, * trecho.",
"quiz": [
{"question": "O que o seletor [disabled] seleciona?", "answer": "Qualquer elemento que possua o atributo disabled, seja qual for o valor.", "explanation": "Sem igualdade, o teste é apenas de presença do atributo."},
{"question": "Qual operador casa valores que terminam com um trecho, como .pdf?", "answer": "O operador $=, como em a[href$=\".pdf\"].", "explanation": "O cifrão lembra o fim, como em expressões regulares; ^ é começo e * é trecho."},
{"question": "Para que servem seletores com data-*?", "answer": "Ligar o visual a dados do elemento, como status ou categoria.", "explanation": "Mudando o dado no HTML, o estilo acompanha automaticamente."},
],
"summary": "Seletores de atributo miram pela marcação que já existe: presença, valor exato, prefixo, sufixo ou trecho. Eles automatizam destaques para campos, links especiais e estados guardados em data-*. Usados com valores claros, reduzem classes desnecessárias e mantêm o visual sincronizado com os dados.",
"next_bridge": "Com vários seletores mirando o mesmo elemento, surge a pergunta: quem vence? A próxima aula explica a cascata, o coração do CSS.",
},
{
"number": 10,
"title": "Cascata: quem vence quando regras disputam",
"objective": "Ao final desta aula, você saberá explicar a cascata do CSS, prever o resultado quando várias regras miram o mesmo elemento e usar a ordem do código a seu favor sem apelar para soluções brutas.",
"explanation": [
"Cascata é o mecanismo que decide qual declaração vence quando várias regras tentam definir a mesma propriedade no mesmo elemento. O nome vem da ideia de camadas que descem: estilos do navegador, estilos do usuário e estilos do autor da página se sobrepõem, e dentro dos estilos do autor, outros critérios desempatam. Entender a cascata é entender por que seu CSS às vezes parece não obedecer.",
"O critério mais visível no dia a dia é a ordem de aparição: entre duas regras de mesma força, a que aparece depois no arquivo vence. É por isso que folhas bem organizadas colocam a base primeiro e os ajustes depois — o que vem por último refina o que veio antes. Trocar a ordem das regras pode mudar o visual sem mudar nenhuma declaração.",
"Antes da ordem, porém, a cascata considera a origem e a importância. Declarações marcadas com !important vencem as comuns, e estilos inline vencem os da folha externa. O !important é uma ferramenta de emergência: resolve na hora, mas cria dívidas, porque depois só outro !important mais forte consegue sobrescrevê-lo. Use-o raramente e de forma consciente.",
"Na prática, depurar a cascata é perguntar, nesta ordem: a regra está sendo aplicada ao elemento certo? Existe outra regra mais forte ou posterior definindo a mesma propriedade? As ferramentas do navegador, na aba Elementos, mostram exatamente quais declarações venceram e quais foram riscadas, o que transforma adivinhação em leitura direta.",
],
"code": """/* HTML mínimo:
<p class=\"aviso\">Manutenção programada para domingo.</p>
*/
p {
  color: #333333;
}
.aviso {
  color: #8a6d00;
}
p {
  color: #555555;
}""",
"code_explanation": [
"`p { color: #333333; }` — regra base para parágrafos, a primeira da folha.",
"`.aviso { color: #8a6d00; }` — a classe tem mais força que o elemento e vence a disputa pela cor.",
"`p { color: #555555; }` — mesmo vindo depois, continua sendo seletor de elemento e perde para a classe.",
"O resultado final do aviso é o âmbar da classe, não o cinza da última regra.",
],
"example2_title": "Ajuste de última hora numa campanha",
"example2_context": "Durante uma campanha, o botão principal precisa ficar verde em vez de azul, só nesta página. Em vez de editar a regra original e afetar o site inteiro, a equipe adiciona uma regra posterior de mesma força no fim da folha da campanha, aproveitando a ordem da cascata.",
"code2": """/* regra original do site */
.botao {
  background-color: #0b5cad;
  color: #ffffff;
}
/* ajuste da campanha, depois na folha */
.botao {
  background-color: #1e7a34;
}""",
"example2_explanation": "As duas regras têm exatamente a mesma força, então a ordem decide: o fundo verde, declarado depois, vence o azul. A cor do texto, definida só na primeira regra, continua valendo, porque a cascata decide propriedade por propriedade, não regra inteira contra regra inteira. Esse detalhe explica muitos resultados que parecem mágica.",
"hands_on": [
"Crie uma página com um parágrafo class=\"aviso\" e aplique as três regras do primeiro exemplo, na mesma ordem.",
"Recarregue e confirme que o texto aparece âmbar, apesar da última regra pedir cinza.",
"Mova a regra .aviso para o topo do arquivo, antes das regras p, e veja que o resultado não muda: a classe continua vencendo.",
"Adicione uma segunda regra .aviso no fim com outra cor e observe que, entre classes iguais, a última vence.",
"Teste o !important numa regra p e veja ela derrotar a classe; depois remova e reflita sobre o custo dessa força bruta.",
"Abra as ferramentas do navegador com F12, selecione o parágrafo e leia na aba de estilos quais declarações estão riscadas.",
],
"exercise": "Dado um h1 com class=\"titulo\", escreva três regras em ordem: h1 com cor #222222, .titulo com cor #20509e e h1 com cor #777777. Antes de testar, preveja a cor final e justifique; depois confirme no navegador.",
"solution_code": """h1 {
  color: #222222;
}
.titulo {
  color: #20509e;
}
h1 {
  color: #777777;
}
/* Cor final: #20509e, porque a classe tem
   mais força que o seletor de elemento,
   independentemente da ordem. */""",
"solution_explanation": "A previsão correta é o azul da classe: a cascata compara primeiro a força dos seletores e só usa a ordem para desempatar forças iguais. Se você previu o cinza da última regra, o exercício cumpriu o papel de mostrar que ordem não é tudo. Confira nas ferramentas do navegador quais declarações aparecem riscadas.",
"challenge": "Crie uma folha com base, componente e ajuste, nessa ordem, para um cartão: regras de elemento, depois .cartao, depois .cartao-destaque. Mostre que reorganizar a ordem entre .cartao e .cartao-destaque muda o resultado quando ambas definem a mesma propriedade.",
"common_error": "O erro mais comum é concluir que o CSS não funciona quando, na verdade, outra regra está vencendo a disputa. Antes de reescrever tudo, inspecione o elemento nas ferramentas do navegador e veja as declarações riscadas: elas contam exatamente quem perdeu e para quem. Outro deslize é espalhar !important para forçar resultados, criando uma folha em que nada mais pode ser ajustado com calma.",
"quiz": [
{"question": "Entre duas regras de mesma força que definem a mesma propriedade, qual vence?", "answer": "A que aparece depois no código.", "explanation": "A ordem de aparição é o critério de desempate da cascata."},
{"question": "A cascata decide regra inteira contra regra inteira ou propriedade por propriedade?", "answer": "Propriedade por propriedade.", "explanation": "Uma regra pode perder o fundo e ainda fornecer a cor do texto, como no exemplo da campanha."},
{"question": "Por que evitar !important no dia a dia?", "answer": "Porque ele só pode ser vencido por outro !important mais forte, gerando dívida de manutenção.", "explanation": "É ferramenta de emergência, não de organização."},
],
"summary": "A cascata decide disputas entre declarações considerando origem, importância, força do seletor e ordem de aparição. Entre forças iguais, vence a última; entre forças diferentes, vence a mais forte. Inspecionar o elemento no navegador revela quem venceu e quem foi riscado.",
"next_bridge": "A força de cada seletor tem nome e cálculo próprios. A próxima aula detalha a especificidade e como mantê-la sob controle.",
},
{
"number": 11,
"title": "Especificidade na prática",
"objective": "Ao final desta aula, você saberá calcular a especificidade de seletores, prever vencedores em disputas reais e escrever seletores com a força mínima necessária para manter o CSS flexível.",
"explanation": [
"Especificidade é a medida de força de um seletor, calculada em três colunas: ids, classes (incluindo atributos e pseudo-classes) e elementos (incluindo pseudo-elementos). Um seletor #topo vale 1-0-0; .menu a vale 0-1-1; p vale 0-0-1. A comparação é coluna por coluna, da esquerda para a direita, sem somar tudo num número só: um único id vence qualquer quantidade de classes.",
"Na prática, isso explica situações cotidianas: .aviso vence p, #topo vence .cabecalho, e .menu .item vence .item porque tem duas classes contra uma. Quando as especificidades empatam, a ordem no arquivo desempata, como vimos na aula de cascata. Estilo inline fica acima de tudo isso, e !important acima do inline comum.",
"O problema surge quando a especificidade cresce sem controle: para sobrescrever #conteudo .artigo p, alguém escreve #conteudo .artigo .texto, e o próximo ajuste precisa de ainda mais força. Essa escalada torna a folha rígida. A defesa é escrever seletores com a força mínima que resolve: geralmente uma classe, no máximo duas, sem ids para apresentação.",
"Ferramentas do navegador ajudam a enxergar a disputa: declarações perdedoras aparecem riscadas, e passar o mouse sobre um seletor em alguns editores mostra sua especificidade. Criar o hábito de perguntar qual é a força deste seletor antes de escrevê-lo evita a maioria das guerras de CSS que consomem horas de depuração.",
],
"code": """/* HTML mínimo:
<p id=\"resumo\" class=\"texto destaque\">Resumo da aula.</p>
*/
p {
  color: #333333; /* 0-0-1 */
}
.texto {
  color: #20509e; /* 0-1-0 */
}
p.destaque {
  color: #1e7a34; /* 0-1-1 */
}
#resumo {
  color: #b00020; /* 1-0-0 : vence */
}""",
"code_explanation": [
"`p` — especificidade 0-0-1: um elemento, a força mais baixa do grupo.",
"`.texto` — 0-1-0: uma classe vence qualquer seletor só de elementos.",
"`p.destaque` — 0-1-1: classe mais elemento, vence a classe sozinha.",
"`#resumo` — 1-0-0: um id vence todas as anteriores, mesmo aparecendo em qualquer posição.",
],
"example2_title": "Corrigindo um botão sem guerra de seletores",
"example2_context": "Um botão de compra precisa ser verde, mas a regra geral .botao o deixa azul. Em vez de mirar com um seletor gigante cheio de ancestrais, a solução limpa é uma classe de variação com a mesma força, aplicada depois na folha.",
"code2": """/* HTML mínimo:
<a class=\"botao botao-compra\" href=\"#\">Comprar</a>
*/
.botao {
  background-color: #0b5cad;
  color: #ffffff;
  padding: 10px 18px;
}
.botao-compra {
  background-color: #1e7a34;
}""",
"example2_explanation": "As duas classes têm especificidade idêntica, 0-1-0, então a ordem decide e o verde vence por vir depois. Nenhum id, nenhum ancestral, nenhuma escalada: amanhã, outra variação pode ser criada do mesmo jeito. Especificidade baixa e uniforme é o que mantém um sistema de estilos agradável de evoluir.",
"hands_on": [
"Monte o parágrafo do primeiro exemplo com id e duas classes, aplicando as quatro regras de cor.",
"Recarregue e confirme que o vermelho do id vence, mesmo com as outras regras presentes.",
"Comente a regra do id e veja o verde de p.destaque assumir; comente essa também e veja o azul de .texto vencer.",
"Reordene as regras colocando #resumo no topo do arquivo e confirme que ele continua vencendo.",
"Crie o botão do segundo exemplo e troque a ordem das duas classes no CSS para ver o azul voltar a vencer.",
"Inspecione o botão nas ferramentas do navegador e identifique qual declaração de fundo está riscada e por quê.",
],
"exercise": "Calcule a especificidade de cada seletor e ordene do mais fraco ao mais forte: div p, .cartao .preco, #cabecalho, a.botao, .menu > li. Depois monte um teste no navegador com um elemento atingido por dois deles para confirmar sua previsão.",
"solution_code": """/* Especificidades:
   div p        -> 0-0-2
   a.botao      -> 0-1-1
   .menu > li   -> 0-1-1 (empate com a.botao)
   .cartao .preco -> 0-2-0
   #cabecalho   -> 1-0-0
   Ordem: div p < a.botao = .menu > li
          < .cartao .preco < #cabecalho */""",
"solution_explanation": "A contagem separa ids, classes e elementos em colunas comparadas da esquerda para a direita; combinadores como espaço e sinal de maior não contam. O empate entre a.botao e .menu > li seria resolvido pela ordem no arquivo. Se sua ordem diferiu, revise se contou pseudo-classes como classe e se não somou as colunas num número único.",
"challenge": "Pegue uma regra forte, como #conteudo .artigo p.intro, e reescreva o componente usando uma única classe .artigo-intro, ajustando o HTML. Compare a facilidade de criar uma variação nos dois cenários e anote a diferença.",
"common_error": "Somar a especificidade como um número só leva a previsões erradas: onze classes não vencem um id, porque a comparação é por coluna, não por soma. Outro erro é tentar vencer uma regra forte empilhando ancestrais sem necessidade, iniciando a escalada. Ao perder uma disputa, primeiro inspecione quem venceu; muitas vezes basta igualar a força e usar a ordem a seu favor.",
"quiz": [
{"question": "Qual a especificidade de .menu .item a?", "answer": "0-2-1: duas classes e um elemento.", "explanation": "Classes contam na coluna do meio; o elemento a, na última; o combinador não conta."},
{"question": "Dez classes juntas vencem um id?", "answer": "Não; a comparação é por coluna e um id já vence na primeira.", "explanation": "Especificidade não é soma: 1-0-0 é maior que 0-10-0."},
{"question": "Qual a estratégia para manter a especificidade sob controle?", "answer": "Usar a força mínima necessária, geralmente uma classe, sem ids para apresentação.", "explanation": "Força baixa e uniforme facilita variações e evita guerras de seletores."},
],
"summary": "Especificidade mede a força do seletor em três colunas — ids, classes e elementos — comparadas da esquerda para a direita. Empates são resolvidos pela ordem, e inline e !important ficam acima. Escrever seletores fracos e uniformes mantém o CSS flexível e previsível.",
"next_bridge": "Nem todo estilo vem de uma regra direta: muitos são herdados dos ancestrais. A próxima aula explica a herança e seus limites.",
},
{
"number": 12,
"title": "Herança de estilos",
"objective": "Ao final desta aula, você saberá quais propriedades são herdadas pelos filhos, como aproveitar a herança para definir padrões e como usar inherit, initial e unset quando precisar controlar esse comportamento.",
"explanation": [
"Herança é o mecanismo pelo qual certos estilos definidos num elemento passam automaticamente aos seus descendentes. Se você define color e font-family no body, todos os textos da página nascem com essa cor e fonte, sem regra para cada um. É por isso que a base tipográfica funciona com tão pouco código: a herança distribui o padrão pela árvore inteira.",
"Nem tudo é herdado. Propriedades ligadas a texto e leitura costumam herdar: color, font-family, font-size, line-height, text-align e visibility, entre outras. Já propriedades de caixa e layout não herdam: margin, padding, border, background e width valem só para o elemento onde foram declaradas. Imagine se a borda de um cartão fosse herdada por cada parágrafo dentro dele: seria um caos visual.",
"Quando nenhuma regra define uma propriedade herdável, o elemento usa o valor do pai; se nenhum ancestral define, vale o padrão do navegador. Já para propriedades não herdáveis sem regra, vale direto o valor inicial da propriedade. Essa diferença explica por que mudar a cor do body recolore a página toda, mas mudar o padding do body não afasta cada parágrafo das bordas.",
"Você pode forçar comportamentos com palavras-chave: inherit manda herdar do pai mesmo em propriedade que normalmente não herda; initial volta ao valor inicial da especificação; unset age como inherit se a propriedade herda naturalmente, ou como initial caso contrário. Um uso clássico é fazer links e botões herdarem a fonte do contexto com font: inherit, já que navegadores dão a eles fontes próprias.",
],
"code": """/* HTML mínimo:
<body>
  <article>
    <h2>Título do artigo</h2>
    <p>Texto com <strong>destaque</strong> dentro.</p>
  </article>
</body>
*/
body {
  font-family: Georgia, serif;
  color: #263238;
  line-height: 1.65;
}
article {
  border: 1px solid #cfd8dc;
  padding: 20px;
}""",
"code_explanation": [
"`body { font-family: Georgia, serif; }` — a fonte é herdada por título, parágrafo e strong.",
"`color: #263238;` — a cor do texto também desce para todos os descendentes.",
"`line-height: 1.65;` — o respiro de linha acompanha a herança tipográfica.",
"`article { border: ...; padding: 20px; }` — borda e preenchimento valem só para o artigo, não para os filhos.",
],
"example2_title": "Botão que herda a fonte da página",
"example2_context": "Num formulário de cadastro, o botão de envio aparece com uma fonte pequena e diferente do restante, porque o navegador aplica estilos próprios a botões. Forçar a herança resolve e deixa o formulário visualmente coeso.",
"code2": """/* HTML mínimo:
<form class=\"cadastro\">
  <label>Nome <input type=\"text\"></label>
  <button type=\"submit\">Cadastrar</button>
</form>
*/
.cadastro {
  font-family: Arial, sans-serif;
  font-size: 17px;
}
.cadastro button,
.cadastro input {
  font: inherit;
}""",
"example2_explanation": "Sem a segunda regra, botão e campo usariam a fonte padrão do navegador para controles, destoando do formulário. Com font: inherit, eles adotam família, tamanho e peso do contexto. É um dos usos mais práticos da palavra-chave inherit e aparece em praticamente toda base de CSS profissional.",
"hands_on": [
"Crie uma página com article contendo h2, parágrafo e strong, aplicando as regras do primeiro exemplo.",
"Observe que fonte, cor e respiro valem para todos, mas a borda aparece só ao redor do artigo.",
"Mude a cor do body e veja a página inteira acompanhar; depois defina uma cor só no h2 e note que ele se desliga da herança.",
"Adicione padding ao body e confirme que os parágrafos internos não ganham preenchimento próprio.",
"Monte o formulário do segundo exemplo sem a regra font: inherit e compare a fonte do botão com a do restante.",
"Adicione a regra de herança e recarregue para ver botão e campo alinhados à tipografia do formulário.",
],
"exercise": "Defina no body font-family Verdana, color #20242a e line-height 1.6. Depois crie uma seção .rodape com color #ffffff e fundo #20242a, sem repetir fonte nem respiro. Explique por que o texto do rodapé já nasce com a fonte certa.",
"solution_code": """body {
  font-family: Verdana, sans-serif;
  color: #20242a;
  line-height: 1.6;
}
.rodape {
  background-color: #20242a;
  color: #ffffff;
}
/* A fonte e o line-height do rodapé vêm por
   herança do body; só a cor foi sobrescrita
   para contrastar com o fundo escuro. */""",
"solution_explanation": "O rodapé herda família da fonte e altura de linha do body, pois são propriedades herdáveis, e sobrescreve apenas a cor. O fundo, que não é herdado, foi declarado diretamente na classe. O acerto se vê no rodapé escuro com texto branco na mesma fonte do restante da página, sem repetição de código.",
"challenge": "Teste as três palavras-chave num mesmo componente: um link dentro de um parágrafo colorido usando color: inherit, outro com color: initial e um terceiro com color: unset. Anote o resultado de cada um e relacione com o fato de color ser herdável.",
"common_error": "Esperar que fundo e espaçamentos sejam herdados gera confusão: definir background no body pinta a página porque o fundo do body cobre a tela, não porque cada elemento herdou a cor. Outro erro é repetir fonte e cor em cada regra por desconhecer a herança, inchando a folha. Antes de declarar, pergunte: isso já não vem do ancestral?",
"quiz": [
{"question": "Quais propriedades são tipicamente herdadas?", "answer": "As ligadas a texto, como color, font-family, font-size e line-height.", "explanation": "Propriedades de caixa, como margin, padding e border, não são herdadas."},
{"question": "Para que serve font: inherit em botões e campos?", "answer": "Fazer esses controles adotarem a fonte do contexto, em vez da padrão do navegador.", "explanation": "Botões e inputs têm estilos próprios que destoam do restante sem essa correção."},
{"question": "O que faz a palavra-chave initial?", "answer": "Volta a propriedade ao seu valor inicial da especificação.", "explanation": "Ela ignora tanto a herança quanto regras anteriores de menor força."},
],
"summary": "A herança distribui propriedades de texto dos ancestrais para os descendentes, permitindo bases tipográficas enxutas. Propriedades de caixa não herdam e precisam ser declaradas em cada elemento. As palavras-chave inherit, initial e unset dão controle fino quando o comportamento padrão não basta.",
"next_bridge": "Com seletores, cascata, especificidade e herança dominados, chegou a hora da cor: a próxima aula apresenta nomes, hex, rgb e hsl.",
},
{
"number": 13,
"title": "Cores: nomes, hex, rgb e hsl",
"objective": "Ao final desta aula, você saberá declarar cores por nome, hexadecimal, rgb e hsl, controlar transparência e escolher o formato mais prático para cada situação de design.",
"explanation": [
"O CSS aceita cores de várias formas que descrevem a mesma coisa: quanto de vermelho, verde e azul compõem o tom. Nomes como tomato, steelblue e rebeccapurple são legíveis para testes rápidos, mas o vocabulário é limitado e nem sempre corresponde à cor exata da marca. Para trabalho real, os formatos numéricos dão precisão total.",
"O hexadecimal, como #0b5cad, traz três pares de dígitos para vermelho, verde e azul, de 00 a ff. É o formato mais comum em guias de marca e ferramentas de design, fácil de copiar e colar. Quando os pares têm dígitos repetidos, pode encurtar: #ffffff vira #fff e #336699 vira #369. Um quarto par opcional define a transparência, como #0b5cad80.",
"As funções rgb e rgba escrevem os canais em decimal, de 0 a 255: rgb(11, 92, 173). A versão moderna aceita transparência com barra: rgb(11 92 173 / 0.5). Já o hsl descreve a cor por matiz, saturação e luminosidade: hsl(210, 88%, 36%). O hsl é o favorito para criar variações, pois clarear ou escurecer é só mexer na luminosidade, e girar o matiz gera cores harmoniosas.",
"Transparência merece atenção: cor com alfa deixa ver o que está atrás, o que é ótimo para sobreposições, mas pode derrubar o contraste do texto. Ao escolher cores, pense sempre no par fundo e texto: letras claras pedem fundo escuro e vice-versa, com contraste suficiente para leitura confortável, tema que aprofundaremos na aula de acessibilidade visual.",
],
"code": """/* HTML mínimo:
<h1 class=\"marca\">Estúdio Prisma</h1>
<p class=\"chamada\">Identidades visuais que ficam na memória.</p>
<span class=\"selo\">Novo</span>
*/
.marca {
  color: #0b5cad;
}
.chamada {
  color: hsl(210, 30%, 30%);
}
.selo {
  background-color: rgb(230 126 34 / 0.9);
  color: #ffffff;
  padding: 4px 10px;
  border-radius: 999px;
}""",
"code_explanation": [
"`color: #0b5cad;` — hexadecimal preciso, típico de cor de marca vinda de um guia visual.",
"`color: hsl(210, 30%, 30%);` — mesmo matiz azul, com saturação e luminosidade controladas para o texto.",
"`rgb(230 126 34 / 0.9)` — laranja com 90% de opacidade, na sintaxe moderna com barra.",
"`color: #ffffff;` — branco puro sobre o selo, garantindo leitura do texto pequeno.",
],
"example2_title": "Variações de uma cor com hsl",
"example2_context": "Um aplicativo de finanças usa um verde principal e precisa de tons para fundo suave, botão e texto de destaque. Com hsl, a equipe mantém o mesmo matiz e varia só luminosidade e saturação, gerando uma família coerente de cores.",
"code2": """:root {
  --verde: hsl(152, 60%, 32%);
}
.painel {
  background-color: hsl(152, 60%, 94%);
}
.botao {
  background-color: hsl(152, 60%, 32%);
  color: #ffffff;
}
.botao:hover {
  background-color: hsl(152, 60%, 26%);
}
.valor-positivo {
  color: hsl(152, 70%, 28%);
}""",
"example2_explanation": "Todos os tons compartilham o matiz 152, o que mantém a identidade verde em qualquer intensidade: fundo quase branco para o painel, tom médio para o botão, mais escuro ao passar o mouse e saturado para valores. Fazer isso em hexadecimal exigiria uma calculadora de cores; em hsl, é ajustar um número.",
"hands_on": [
"Crie uma página com título, parágrafo e um selo, aplicando as regras do primeiro exemplo.",
"Troque a cor do título por um nome, como steelblue, e compare a precisão com o hexadecimal anterior.",
"Use a ferramenta de cores do navegador nas ferramentas de desenvolvedor para converter a cor entre formatos.",
"Recrie a família de verdes do segundo exemplo num painel com botão e valor, variando só a luminosidade.",
"Aplique transparência a um fundo sobre uma imagem ou cor forte e observe o efeito do alfa.",
"Teste pares de fundo e texto com contraste baixo e alto, percebendo qual continua legível de longe.",
],
"exercise": "Monte uma paleta para uma cafeteria usando hsl com um único matiz marrom (por exemplo, 24): fundo de página bem claro, título escuro, botão médio com texto branco e preço saturado. Anote os valores usados e o papel de cada um.",
"solution_code": """body {
  background-color: hsl(24, 45%, 96%);
}
h1 {
  color: hsl(24, 55%, 22%);
}
.botao {
  background-color: hsl(24, 60%, 38%);
  color: #ffffff;
}
.preco {
  color: hsl(24, 75%, 32%);
  font-weight: bold;
}""",
"solution_explanation": "A paleta mantém o matiz 24 em todos os papéis e varia saturação e luminosidade conforme a função: fundo quase branco, título bem escuro, botão intermediário e preço intenso. O acerto é a coerência visual: tudo parece da mesma família. Se algo destoar, provavelmente o matiz mudou sem querer entre as regras.",
"challenge": "Pegue a cor principal de um site que você admira, descubra seu hexadecimal inspecionando um elemento e converta para hsl. Depois crie três variações dela só mexendo na luminosidade e aplique a um cartão de exemplo.",
"common_error": "Esquecer a cerquilha no hexadecimal, escrevendo color: 0b5cad, invalida a declaração e a cor some sem aviso. Outro erro é usar vírgulas e barra misturadas na sintaxe moderna do rgb, ou esquecer o símbolo de porcentagem na saturação e luminosidade do hsl. Quando uma cor não aparece, confira o formato caractere por caractere antes de suspeitar do seletor.",
"quiz": [
{"question": "O que os três pares do hexadecimal representam?", "answer": "As intensidades de vermelho, verde e azul, de 00 a ff.", "explanation": "É a mesma mistura de canais do rgb, escrita em base hexadecimal."},
{"question": "Por que o hsl facilita criar variações de uma cor?", "answer": "Porque clarear e escurecer é só ajustar a luminosidade, mantendo o matiz.", "explanation": "A família de tons fica coerente sem cálculos externos."},
{"question": "Como declarar uma cor com transparência na sintaxe moderna?", "answer": "Com barra e alfa, como rgb(11 92 173 / 0.5).", "explanation": "O valor após a barra vai de 0, transparente, a 1, opaco."},
],
"summary": "Cores podem ser declaradas por nome, hexadecimal, rgb ou hsl, todas descrevendo misturas de canais ou coordenadas de matiz. O hex é o padrão dos guias de marca, e o hsl brilha ao gerar variações coerentes. Transparência e contraste pedem cuidado para não prejudicar a leitura.",
"next_bridge": "Sabendo declarar cores, a próxima aula as aplica aos fundos, combinando cor, imagem, repetição e posição.",
},
{
"number": 14,
"title": "Fundos: cor, imagem e posição",
"objective": "Ao final desta aula, você saberá montar fundos com cor e imagem, controlar repetição, tamanho e posição, e combinar camadas para criar cabeçalhos e seções com presença visual.",
"explanation": [
"O fundo de um elemento é pintado atrás do conteúdo, ocupando a área do conteúdo, do preenchimento e, por padrão, também sob a borda. A propriedade background-color define uma cor sólida, e background-image coloca uma imagem ou gradiente. As duas podem coexistir: a cor aparece enquanto a imagem carrega e onde ela for transparente, funcionando como rede de segurança.",
"Imagens de fundo, por padrão, repetem-se nos dois eixos até preencher a área, comportamento herdado da era dos padrões decorativos. Com background-repeat você controla isso: no-repeat mostra uma vez só, repeat-x repete na horizontal e repeat-y, na vertical. Para fotos de cabeçalho, o par mais usado é no-repeat com background-size: cover, que amplia a imagem até cobrir tudo, cortando o excesso.",
"O background-size também aceita contain, que mostra a imagem inteira sem cortar, podendo sobrar espaço, e valores exatos como 200px ou 50%. Já o background-position decide o ponto de ancoragem: center centraliza, top mostra o topo da foto, e valores como right bottom encostam no canto. Em fotos de pessoas, position é o que evita cortar rostos em telas estreitas.",
"É possível empilhar várias camadas separando por vírgula, da mais alta para a mais baixa: um gradiente escuro sobre uma foto, por exemplo, melhora a leitura do título por cima. A propriedade resumida background junta tudo numa linha, mas, enquanto aprende, prefira as propriedades separadas: fica mais fácil depurar qual parte está causando um resultado estranho.",
],
"code": """/* HTML mínimo:
<header class=\"capa\">
  <h1>Trilhas da Serra</h1>
  <p>Guias locais e roteiros sob medida.</p>
</header>
*/
.capa {
  background-color: #1d3557;
  background-image: url(\"serra.jpg\");
  background-repeat: no-repeat;
  background-size: cover;
  background-position: center;
  color: #ffffff;
  padding: 80px 24px;
}""",
"code_explanation": [
"`background-color: #1d3557;` — cor de reserva enquanto a foto carrega ou se ela falhar.",
"`background-image: url(\"serra.jpg\");` — a imagem de fundo, com caminho relativo ao arquivo CSS.",
"`background-repeat: no-repeat;` — impede a foto de se repetir como mosaico.",
"`background-size: cover;` — amplia a foto até cobrir todo o cabeçalho, cortando o excesso.",
"`background-position: center;` — ancora o corte no centro da imagem.",
],
"example2_title": "Padrão decorativo numa seção de depoimentos",
"example2_context": "Uma seção de depoimentos quer textura sutil sem pesar no carregamento. Um pequeno padrão repetido, sobre uma cor clara, cria interesse visual com um arquivo minúsculo, enquanto o texto continua legível por cima.",
"code2": """.depoimentos {
  background-color: #faf6ef;
  background-image: url(\"padrao-pontos.png\");
  background-repeat: repeat;
  background-size: 24px 24px;
  padding: 40px 24px;
}
.depoimentos blockquote {
  background-color: #ffffff;
  padding: 20px;
  border-radius: 12px;
}""",
"example2_explanation": "Aqui a repetição é desejada: um pontinho de 24px se multiplica e vira textura. O cartão branco do depoimento por cima garante contraste para o texto, mostrando a divisão de papéis entre fundo decorativo e superfície de leitura. Se o padrão ficasse forte demais, bastaria clarear a imagem ou reduzir seu tamanho.",
"hands_on": [
"Crie um cabeçalho com título e parágrafo e aplique as regras da capa, usando uma imagem qualquer da sua pasta.",
"Remova o no-repeat e observe a foto se repetir; depois restaure e compare.",
"Alterne background-size entre cover, contain e 300px, anotando o que acontece com cortes e sobras.",
"Mude o background-position para top e depois para bottom, percebendo qual parte da foto aparece.",
"Apague temporariamente o arquivo da imagem ou erre o caminho e veja a cor de reserva segurar o visual.",
"Adicione uma segunda camada com gradiente escuro sobre a foto e confira a leitura do título.",
],
"exercise": "Crie uma seção de boas-vindas de um hotel com imagem de fundo em cover, posição center, cor de reserva #102a43, texto branco e padding de 64px. Garanta que, sem a imagem, o texto continue legível sobre a cor.",
"solution_code": """.boas-vindas {
  background-color: #102a43;
  background-image: url(\"hotel.jpg\");
  background-repeat: no-repeat;
  background-size: cover;
  background-position: center;
  color: #ffffff;
  padding: 64px 24px;
}""",
"solution_explanation": "A solução combina cor de reserva escura, foto cobrindo a área e texto branco com respiro generoso. O teste de qualidade é renomear a imagem: a seção deve continuar bonita e legível só com a cor. Se a foto repetir ou deixar faixas vazias, revise repeat e size, os dois suspeitos habituais.",
"challenge": "Monte um fundo em duas camadas: um gradiente linear semitransparente sobre a foto da capa, escurecendo a parte inferior onde fica o título. Ajuste a opacidade até o texto ficar confortável sem esconder a paisagem.",
"common_error": "O caminho da imagem é relativo ao arquivo CSS, não ao HTML, e isso confunde muita gente quando o CSS mora numa subpasta: url(\"serra.jpg\") procura a foto ao lado do CSS. Outro erro é esperar que background-size: cover mostre a foto inteira; ele corta para cobrir, e quem mostra tudo é o contain. Fundo que não aparece quase sempre é caminho errado: confira na aba Rede das ferramentas.",
"quiz": [
{"question": "Qual a diferença entre cover e contain?", "answer": "Cover cobre toda a área cortando o excesso; contain mostra a imagem inteira, podendo sobrar espaço.", "explanation": "A escolha depende de priorizar preenchimento ou integridade da imagem."},
{"question": "Para que serve declarar background-color junto da imagem?", "answer": "Como reserva enquanto a imagem carrega ou se ela falhar.", "explanation": "Também aparece nas áreas transparentes da imagem."},
{"question": "O caminho em url() é relativo a quê?", "answer": "Ao arquivo CSS onde a regra está escrita.", "explanation": "Se o CSS está numa subpasta, o caminho precisa considerar isso."},
],
"summary": "Fundos combinam cor de reserva, imagem, repetição, tamanho e posição, podendo empilhar camadas. Cover com no-repeat e posição central é o trio dos cabeçalhos fotográficos, enquanto padrões repetidos criam textura leve. Caminhos relativos ao CSS são o detalhe que mais causa fundos invisíveis.",
"next_bridge": "Além de fotos, o fundo pode ser um gradiente gerado pelo próprio CSS. A próxima aula explora gradientes lineares e radiais.",
},
{
"number": 15,
"title": "Gradientes lineares e radiais",
"objective": "Ao final desta aula, você saberá criar gradientes lineares e radiais com paradas de cor, controlar direção e forma, e usá-los como fundos e sobreposições elegantes sem arquivos de imagem.",
"explanation": [
"Um gradiente é uma imagem gerada pelo navegador que transita suavemente entre cores. Como é calculado na hora, não pesa no carregamento, nunca fica borrado e se adapta a qualquer tamanho de tela. Ele é declarado como valor de background-image, pois, para o CSS, gradiente é um tipo de imagem — e pode ser combinado com fotos em camadas.",
"O gradiente linear segue uma direção: linear-gradient(to right, #0b5cad, #1e7a34) vai da esquerda para a direita; to bottom, o padrão, desce; e ângulos como 45deg permitem diagonais precisas. Você pode listar várias cores, e cada uma pode ter uma parada com posição, como #0b5cad 0%, #ffffff 50%, controlando onde cada cor domina e onde acontece a transição.",
"O gradiente radial nasce de um centro e se espalha em círculo ou elipse: radial-gradient(circle at top, #ffe9a8, #f2a541) simula um brilho vindo do topo. Ele é ótimo para destacar um ponto, criar sensação de luz e dar profundidade a botões e cartões. A posição do centro e o tamanho final também são configuráveis.",
"Gradientes com transparência são parceiros ideais de fotos: um linear-gradient de preto semitransparente para transparente sobre a imagem escurece só a região do texto. O cuidado é não exagerar nas cores nem criar transições sujas entre tons opostos; gradientes bonitos costumam usar cores vizinhas no círculo cromático ou variações de luminosidade da mesma cor, como você praticou com hsl.",
],
"code": """/* HTML mínimo:
<section class=\"hero\">
  <h1>Aprenda a programar</h1>
  <p>Do primeiro HTML ao projeto completo.</p>
</section>
*/
.hero {
  background-image: linear-gradient(135deg, #0b5cad, #6a1b9a);
  color: #ffffff;
  padding: 72px 24px;
  text-align: center;
}""",
"code_explanation": [
"`linear-gradient(135deg, ...)` — direção diagonal de 135 graus, do canto superior esquerdo ao inferior direito.",
"`#0b5cad, #6a1b9a` — cores inicial e final; o navegador calcula todas as intermediárias.",
"`background-image` — gradiente é tratado como imagem, por isso entra nesta propriedade.",
"`color: #ffffff;` — texto branco sobre o fundo colorido, com contraste nos dois extremos.",
],
"example2_title": "Sobreposição para ler texto sobre foto",
"example2_context": "Um cartão de destino de viagem mostra foto com o nome da cidade na parte inferior. Um gradiente escuro transparente sobre a base da foto garante a leitura sem esconder a paisagem, técnica clássica de interfaces de viagem.",
"code2": """/* HTML mínimo:
<div class=\"destino\">
  <h3>Lençóis Maranhenses</h3>
</div>
*/
.destino {
  background-image:
    linear-gradient(to top, rgb(0 0 0 / 0.65), transparent 55%),
    url(\"lencois.jpg\");
  background-size: cover;
  background-position: center;
  color: #ffffff;
  padding: 120px 20px 20px;
  border-radius: 16px;
}""",
"example2_explanation": "A primeira camada é o gradiente, listado antes da foto porque camadas anteriores ficam por cima. Ele começa escuro embaixo, onde está o título, e some aos 55% da altura, revelando a paisagem. A parada em porcentagem controla exatamente onde a transição termina, evitando escurecer a foto inteira.",
"hands_on": [
"Crie uma seção hero com título e parágrafo e aplique o gradiente diagonal do primeiro exemplo.",
"Mude o ângulo para 90deg, 0deg e 180deg, observando a direção da transição em cada caso.",
"Adicione uma terceira cor no meio do gradiente e veja como as transições se repartem.",
"Defina paradas explícitas, como azul 0%, branco 50%, verde 100%, e compare com a distribuição automática.",
"Crie um botão com radial-gradient circular claro no topo e perceba o efeito de brilho e volume.",
"Monte o cartão de destino do segundo exemplo e ajuste a opacidade e a parada até o título ficar bem legível.",
],
"exercise": "Crie o fundo de uma seção de chamada com linear-gradient de 90deg entre hsl(152, 60%, 32%) e hsl(190, 70%, 38%), texto branco centralizado e padding de 56px. Depois adicione uma parada intermediária clara a 50% e descreva o efeito.",
"solution_code": """.chamada {
  background-image: linear-gradient(
    90deg,
    hsl(152, 60%, 32%),
    hsl(170, 65%, 45%) 50%,
    hsl(190, 70%, 38%)
  );
  color: #ffffff;
  text-align: center;
  padding: 56px 24px;
}""",
"solution_explanation": "O gradiente vai da esquerda para a direita, do verde ao azul-petróleo, com um tom intermediário mais claro exatamente no meio, criando um brilho central suave. O acerto está na transição limpa entre cores vizinhas. Se aparecer uma faixa suja, os matizes estão distantes demais; aproxime-os ou use variações da mesma cor.",
"challenge": "Crie um fundo com gradiente radial que simule um holofote atrás de um produto: centro claro deslocado para o topo e bordas escuras. Combine com uma segunda camada linear sutil e ajuste até parecer iluminação de estúdio.",
"common_error": "Declarar o gradiente em background-color não funciona, porque gradiente é imagem: use background-image ou a forma resumida background. Outro erro é esquecer a vírgula entre direção e cores, o que invalida a função inteira e o fundo some. Se o gradiente não aparecer, confira a propriedade, as vírgulas e os parênteses, nessa ordem.",
"quiz": [
{"question": "Em qual propriedade um gradiente é declarado?", "answer": "Em background-image, pois gradiente é um tipo de imagem para o CSS.", "explanation": "Também funciona na forma resumida background, mas nunca em background-color."},
{"question": "O que é uma parada de cor?", "answer": "Uma cor acompanhada da posição onde ela deve dominar, como #ffffff 50%.", "explanation": "Paradas controlam onde cada cor aparece e onde ocorre a transição."},
{"question": "Como escurecer só a base de uma foto para ler um título?", "answer": "Empilhando um gradiente de preto semitransparente para transparente sobre a foto.", "explanation": "A camada do gradiente vem antes da foto na lista de fundos."},
],
"summary": "Gradientes são imagens calculadas pelo navegador: leves, nítidas e adaptáveis. Lineares seguem direção e ângulo; radiais nascem de um centro. Paradas de cor controlam as transições, e versões com transparência são perfeitas para sobrepor fotos e garantir leitura.",
"next_bridge": "Do fundo para as letras: a próxima aula trata de tipografia, começando pelas famílias de fontes e como escolhê-las.",
},
{
"number": 16,
"title": "Tipografia: famílias de fontes",
"objective": "Ao final desta aula, você saberá declarar famílias de fontes com alternativas seguras, diferenciar serifadas, sem serifa e monoespaçadas, e carregar fontes da web com responsabilidade.",
"explanation": [
"A propriedade font-family recebe uma lista de fontes em ordem de preferência: o navegador usa a primeira disponível no aparelho do visitante e, se não houver nenhuma, cai para a família genérica indicada no fim. Por isso toda lista deve terminar com serif, sans-serif ou monospace, garantindo um desfecho previsível em qualquer sistema.",
"As grandes famílias têm personalidades distintas. Serifadas, como Georgia e Times New Roman, têm pequenos traços nas extremidades e transmitem tradição e leitura longa. Sem serifa, como Arial, Helvetica e Verdana, são limpas e diretas, dominantes em interfaces. Monoespaçadas, como Consolas e Courier New, dão a mesma largura a cada caractere e são o padrão para código.",
"Nem toda fonte existe em todo aparelho: fontes de sistema variam entre Windows, macOS, Android e Linux. As chamadas pilhas seguras combinam fontes equivalentes de cada sistema, por exemplo \"Segoe UI\", Roboto, Helvetica, Arial, sans-serif. Nomes com espaço precisam de aspas. Essa pilha faz a página parecer nativa em cada plataforma, sem baixar nada.",
"Fontes da web, como as do Google Fonts, são baixadas junto da página e garantem a mesma cara em todo lugar, ao custo de peso e de um possível piscar enquanto carregam. Use poucas famílias e pesos, prefira formatos modernos e sempre mantenha uma pilha de reserva. Uma boa dupla clássica é uma serifada de personalidade para títulos e uma sem serifa neutra para o texto.",
],
"code": """/* HTML mínimo:
<h1>Revista Horizonte</h1>
<p>Reportagens sobre cidades e pessoas.</p>
<code>font-family: Georgia, serif;</code>
*/
body {
  font-family: \"Segoe UI\", Roboto, Helvetica, Arial, sans-serif;
}
h1 {
  font-family: Georgia, \"Times New Roman\", serif;
}
code {
  font-family: Consolas, \"Courier New\", monospace;
}""",
"code_explanation": [
"`font-family: \"Segoe UI\", Roboto, ...` — pilha de fontes de sistema, da preferida à genérica sans-serif.",
"`h1` com Georgia — título serifado cria contraste editorial com o corpo sem serifa.",
"`code` com Consolas — fonte monoespaçada alinha os caracteres como num editor de código.",
"Nomes com espaço, como \"Segoe UI\", vão entre aspas; os demais, sem.",
],
"example2_title": "Carregando uma fonte da web para uma confeitaria",
"example2_context": "Uma confeitaria quer títulos com letra elegante e reconhecível em qualquer aparelho. Ela carrega uma fonte decorativa do Google Fonts só para os títulos e mantém o texto na pilha de sistema, equilibrando identidade e desempenho.",
"code2": """<!-- no head do HTML:
<link href=\"https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&display=swap\" rel=\"stylesheet\">
-->
h1, h2 {
  font-family: \"Playfair Display\", Georgia, serif;
}
body {
  font-family: Arial, Helvetica, sans-serif;
}""",
"example2_explanation": "O link no head baixa a Playfair Display apenas no peso 700, o suficiente para títulos, e o display=swap mostra a fonte reserva enquanto ela carrega, evitando texto invisível. Se a rede falhar, Georgia assume com dignidade. Carregar só o necessário é o que separa identidade visual de lentidão.",
"hands_on": [
"Crie uma página com título, parágrafo e um trecho de código, aplicando as três pilhas do primeiro exemplo.",
"Inspecione o texto nas ferramentas do navegador e descubra qual fonte da pilha foi realmente usada no seu aparelho.",
"Troque a ordem da pilha do body colocando Georgia primeiro e observe a mudança de personalidade da página.",
"Remova a família genérica do fim de uma lista e reflita sobre o risco em aparelhos sem as fontes citadas.",
"Carregue uma fonte do Google Fonts para os títulos, como no segundo exemplo, e compare antes e depois.",
"Desative a rede nas ferramentas do navegador, recarregue e veja a fonte reserva assumir sem quebrar o layout.",
],
"exercise": "Defina a tipografia de um escritório de arquitetura: títulos com pilha serifada (Georgia, \"Times New Roman\", serif), corpo com pilha sem serifa (\"Segoe UI\", Roboto, Arial, sans-serif) e números de projeto em monoespaçada (Consolas, monospace). Aplique a uma página de exemplo.",
"solution_code": """body {
  font-family: \"Segoe UI\", Roboto, Arial, sans-serif;
}
h1, h2 {
  font-family: Georgia, \"Times New Roman\", serif;
}
.numero-projeto {
  font-family: Consolas, \"Courier New\", monospace;
}""",
"solution_explanation": "Cada pilha termina numa família genérica e combina fontes equivalentes dos principais sistemas, então o visual se mantém coerente em qualquer aparelho. O contraste entre título serifado e corpo sem serifa cria hierarquia sem precisar de cores. Se tudo aparecer na mesma fonte, confira se as regras foram aplicadas aos elementos certos e se os nomes com espaço estão entre aspas.",
"challenge": "Escolha uma dupla de fontes da web para um blog de viagens, carregando apenas os pesos necessários. Documente num comentário por que a dupla combina e qual é a reserva de cada uma caso o carregamento falhe.",
"common_error": "Esquecer as aspas em nomes com espaço, como Segoe UI sem aspas, pode fazer o navegador interpretar errado e ignorar a fonte. Outro erro é carregar muitos pesos e famílias da web, deixando a página lenta e com piscadas. E há o clássico: declarar a fonte da web no CSS, mas esquecer o link que a baixa no HTML — a página cai na reserva e ninguém entende o porquê.",
"quiz": [
{"question": "Por que toda lista de font-family deve terminar com uma família genérica?", "answer": "Para garantir um desfecho previsível se nenhuma fonte citada existir no aparelho.", "explanation": "serif, sans-serif e monospace sempre têm um representante no sistema."},
{"question": "Qual família é indicada para exibir código?", "answer": "A monoespaçada, como Consolas ou Courier New.", "explanation": "Caracteres de mesma largura alinham o código como num editor."},
{"question": "Qual o custo de fontes da web?", "answer": "Peso de download e possível troca visual enquanto carregam.", "explanation": "Por isso carregue poucas famílias e pesos, sempre com reserva declarada."},
],
"summary": "font-family recebe uma pilha de preferências terminada numa família genérica, cobrindo as diferenças entre sistemas. Serifadas, sem serifa e monoespaçadas têm papéis e personalidades próprios. Fontes da web garantem identidade, desde que carregadas com parcimônia e reserva.",
"next_bridge": "Escolhida a família, a próxima aula ajusta tamanho, peso e altura de linha para criar hierarquia e conforto de leitura.",
},
{
"number": 17,
"title": "Tamanho, peso e altura de linha",
"objective": "Ao final desta aula, você saberá dimensionar textos com font-size, controlar a espessura com font-weight e ajustar o respiro entre linhas com line-height, compondo uma escala tipográfica coerente.",
"explanation": [
"O tamanho da fonte, font-size, é a principal ferramenta de hierarquia: títulos grandes chamam o olho, textos menores sustentam a leitura. Em vez de escolher tamanhos ao acaso, designers usam uma escala com razões constantes, como multiplicar por 1,25 a cada nível: 16, 20, 25, 31. Isso cria relações harmoniosas entre título, subtítulo e corpo, e facilita decisões futuras.",
"O peso, font-weight, controla a espessura dos traços: valores vão de 100 a 900, com 400 sendo o normal e 700, o negrito. As palavras normal e bold equivalem a 400 e 700. Nem toda fonte tem todos os pesos; pedir 600 numa fonte que só tem 400 e 700 faz o navegador escolher o mais próximo ou sintetizar um negrito falso, que borra os traços.",
"A altura de linha, line-height, define o espaço vertical de cada linha de texto. Valores sem unidade, como 1.6, multiplicam o tamanho da fonte e são os recomendados, pois acompanham mudanças de tamanho automaticamente. Texto corrido pede algo entre 1,5 e 1,7; títulos grandes pedem menos, como 1,1 a 1,25, porque linhas curtas e grandes já têm respiro natural.",
"Essas três propriedades trabalham juntas: um título grande com peso forte e line-height apertado forma um bloco sólido; um parágrafo com tamanho confortável, peso normal e respiro generoso convida à leitura longa. Ajustar uma sem olhar as outras é receita para texto sufocado ou disperso. A propriedade resumida font junta tudo, mas exige ordem e tamanho e família obrigatórios, então prefira as separadas enquanto aprende.",
],
"code": """/* HTML mínimo:
<h1>Guia de jardinagem</h1>
<h2>Começando pelo solo</h2>
<p>Um solo bem preparado vale mais que qualquer adubo caro.</p>
*/
body {
  font-size: 16px;
  line-height: 1.65;
}
h1 {
  font-size: 40px;
  font-weight: 800;
  line-height: 1.12;
}
h2 {
  font-size: 28px;
  font-weight: 700;
  line-height: 1.25;
}""",
"code_explanation": [
"`body { font-size: 16px; line-height: 1.65; }` — base confortável de leitura, herdada pelos textos.",
"`h1` com 40px e peso 800 — título dominante, com line-height apertado para virar um bloco coeso.",
"`h2` com 28px e peso 700 — degrau intermediário da escala, claramente abaixo do h1.",
"Os line-height sem unidade multiplicam o tamanho de cada fonte automaticamente.",
],
"example2_title": "Preço e condições num cartão de curso",
"example2_context": "Um cartão de curso precisa que o preço salte aos olhos, o nome do curso seja claro e as condições fiquem discretas, sem competir. Tamanho e peso resolvem essa hierarquia sem nenhuma cor chamativa.",
"code2": """/* HTML mínimo:
<div class=\"curso\">
  <h3>CSS do zero ao profissional</h3>
  <p class=\"preco\">R$ 197</p>
  <p class=\"condicoes\">Em até 3 vezes no cartão.</p>
</div>
*/
.curso h3 {
  font-size: 20px;
  font-weight: 700;
  line-height: 1.3;
}
.preco {
  font-size: 34px;
  font-weight: 800;
  line-height: 1.1;
}
.condicoes {
  font-size: 14px;
  font-weight: 400;
  color: #555555;
}""",
"example2_explanation": "O preço, maior e mais pesado, é o primeiro elemento lido; o título vem em seguida; as condições, menores e cinzentas, fecham a hierarquia. Repare que nenhum elemento precisou de caixa ou borda: só tipografia organizou a importância. Essa é a essência do design de interfaces bem feito.",
"hands_on": [
"Crie uma página com h1, h2 e dois parágrafos longos, aplicando a escala do primeiro exemplo.",
"Altere o line-height do body para 1.2 e depois para 2, lendo um parágrafo em cada caso e comparando o conforto.",
"Mude o peso do h1 de 800 para 400 e perceba como ele perde presença mesmo mantendo o tamanho.",
"Monte o cartão de curso do segundo exemplo e confira a ordem em que seu olho visita os elementos.",
"Inverta os tamanhos de preço e condições e observe a hierarquia desmoronar; depois restaure.",
"Defina uma escala própria multiplicando por 1,25 a partir de 16px e aplique a h1, h2, h3 e p.",
],
"exercise": "Crie a escala tipográfica de um blog: corpo 17px com line-height 1.7, h1 42px peso 800 line-height 1.15, h2 30px peso 700, h3 22px peso 700 e legenda .legenda com 13px e cor #666666. Aplique a uma página de artigo.",
"solution_code": """body {
  font-size: 17px;
  line-height: 1.7;
}
h1 {
  font-size: 42px;
  font-weight: 800;
  line-height: 1.15;
}
h2 {
  font-size: 30px;
  font-weight: 700;
  line-height: 1.25;
}
h3 {
  font-size: 22px;
  font-weight: 700;
}
.legenda {
  font-size: 13px;
  color: #666666;
}""",
"solution_explanation": "A escala desce em degraus claros de tamanho e peso, com respiro generoso no corpo e apertado nos títulos, como manda a prática editorial. A legenda pequena e cinzenta fica em segundo plano sem sumir. Se algum nível parecer igual ao vizinho, aumente o contraste entre degraus em vez de adicionar cores ou bordas.",
"challenge": "Reescreva a escala usando apenas pesos 400 e 700, compensando a hierarquia com tamanho e espaçamento. Compare a elegância do resultado com a versão de muitos pesos e anote quando cada abordagem funciona melhor.",
"common_error": "Declarar line-height com unidade fixa, como 24px, num texto que depois muda de tamanho, pode espremer linhas de títulos grandes e sobrepor letras. Prefira o valor sem unidade, que escala junto. Outro erro é pedir pesos que a fonte não tem, gerando negrito sintetizado e borrado; confira os pesos realmente carregados antes de usá-los.",
"quiz": [
{"question": "Por que line-height sem unidade é recomendado?", "answer": "Porque multiplica o tamanho da fonte e acompanha mudanças automaticamente.", "explanation": "Um valor como 1.6 funciona para corpo e títulos sem recalcular pixels."},
{"question": "Quais valores de font-weight correspondem a normal e bold?", "answer": "400 para normal e 700 para bold.", "explanation": "A escala vai de 100 a 900, conforme os pesos que a fonte oferece."},
{"question": "Que line-height combina com texto corrido longo?", "answer": "Algo entre 1,5 e 1,7.", "explanation": "Respiro generoso guia o olho de uma linha para a seguinte sem se perder."},
],
"summary": "Tamanho, peso e altura de linha formam o trio da hierarquia tipográfica. Escalas com razão constante harmonizam os níveis, pesos devem existir na fonte e line-height sem unidade escala com o texto. Juntas, essas propriedades organizam a importância sem precisar de enfeites.",
"next_bridge": "A próxima aula cuida do alinhamento e da decoração do texto: centralizar, justificar, sublinhar e espaçar letras.",
},
{
"number": 18,
"title": "Alinhamento e decoração de texto",
"objective": "Ao final desta aula, você saberá alinhar textos com text-align, controlar sublinhados e riscados com text-decoration, transformar caixas com text-transform e ajustar espaçamentos de letras e palavras.",
"explanation": [
"A propriedade text-align alinha o conteúdo de texto dentro do seu bloco: left, right, center e justify são os valores clássicos. Texto corrido em português se lê melhor alinhado à esquerda, com a margem direita irregular servindo de referência para o olho. Centralizar funciona para títulos curtos, chamadas e botões; justificar, que estica os espaços entre palavras, pode criar rios brancos feios em colunas estreitas.",
"A decoração, text-decoration, controla sublinhado, linha acima e riscado: underline, overline e line-through, podendo combinar espessura, estilo e cor, como underline dotted #b00020. Links já nascem sublinhados, e remover o sublinhado só é aceitável se outra pista visual indicar que são clicáveis, como cor distinta e mudança ao passar o mouse. Riscado comunica preço antigo ou tarefa concluída.",
"A transformação de caixa, text-transform, exibe o texto em maiúsculas, minúsculas ou com iniciais maiúsculas sem alterar o conteúdo original: uppercase, lowercase e capitalize. É ideal para rótulos, botões e títulos de seção, pois o HTML mantém a escrita natural, importante para leitores de tela e busca, enquanto o visual ganha o efeito desejado.",
"Dois espaçamentos finos completam o conjunto: letter-spacing ajusta o espaço entre letras, útil em rótulos em maiúsculas, que pedem um respiro extra; word-spacing ajusta o espaço entre palavras, raramente necessário. Valores pequenos, como 0.05em, já fazem diferença; exageros destroem a forma das palavras e prejudicam a leitura, então use com parcimônia e sempre confira em tamanho real.",
],
"code": """/* HTML mínimo:
<h1 class=\"titulo\">Feira de artesanato</h1>
<p class=\"chamada\">Peças feitas à mão por artesãos da região.</p>
<p>De <span class=\"preco-antigo\">R$ 120</span> por R$ 89.</p>
*/
.titulo {
  text-align: center;
  text-transform: uppercase;
  letter-spacing: 2px;
}
.chamada {
  text-align: center;
  font-size: 19px;
}
.preco-antigo {
  text-decoration: line-through;
  color: #777777;
}""",
"code_explanation": [
"`text-align: center;` — título e chamada centralizados, adequados a textos curtos de destaque.",
"`text-transform: uppercase;` — o título aparece em maiúsculas sem mudar o texto do HTML.",
"`letter-spacing: 2px;` — respiro entre letras que combina com o caixa-alta do título.",
"`text-decoration: line-through;` — preço antigo riscado, comunicando desconto de imediato.",
],
"example2_title": "Menu de restaurante com preços alinhados",
"example2_context": "Num cardápio digital, os nomes dos pratos ficam à esquerda e os preços, alinhados à direita, facilitando comparar valores. Rótulos de categoria em maiúsculas espaçadas organizam as seções sem precisar de caixas.",
"code2": """/* HTML mínimo:
<h2 class=\"categoria\">Pratos principais</h2>
<p class=\"item\">Moqueca de peixe <span class=\"valor\">R$ 68</span></p>
<p class=\"item\">Risoto de cogumelos <span class=\"valor\">R$ 54</span></p>
*/
.categoria {
  text-transform: uppercase;
  letter-spacing: 1.5px;
  font-size: 15px;
  color: #8a4b12;
}
.item {
  text-align: left;
}
.valor {
  float: right;
  font-weight: bold;
}""",
"example2_explanation": "A categoria em maiúsculas espaçadas funciona como divisor visual discreto, enquanto os preços flutuando à direita formam uma coluna fácil de escanear. O float aqui é um recurso simples para esse alinhamento; mais adiante, o Flexbox fará esse trabalho com ainda mais controle. O essencial é a leitura: nome de um lado, valor do outro, sempre no mesmo lugar.",
"hands_on": [
"Crie uma página com título, chamada e parágrafo de preço, aplicando as regras do primeiro exemplo.",
"Troque o alinhamento da chamada para left e right, percebendo como a composição muda.",
"Escreva um parágrafo longo e alterne entre left e justify numa largura estreita, procurando os rios de espaço.",
"Remova o sublinhado de um link no meio de um texto e avalie se ele continua reconhecível como link.",
"Monte o cardápio do segundo exemplo com duas categorias e quatro itens com preços.",
"Exagere no letter-spacing de um título, como 8px, e depois reduza até o ponto elegante.",
],
"exercise": "Estilize um anúncio de aula: título centralizado em maiúsculas com letter-spacing de 1px, descrição alinhada à esquerda, preço antigo riscado e um link de inscrição sublinhado com cor #0b5cad. Mantenha o texto do HTML em caixa natural.",
"solution_code": """/* HTML mínimo:
<h2 class=\"anuncio-titulo\">Aula de violão</h2>
<p>Turmas para iniciantes, com instrumento incluso.</p>
<p>De <span class=\"de\">R$ 240</span> por R$ 180.</p>
<a class=\"inscrever\" href=\"#\">Inscreva-se</a>
*/
.anuncio-titulo {
  text-align: center;
  text-transform: uppercase;
  letter-spacing: 1px;
}
.de {
  text-decoration: line-through;
  color: #777777;
}
.inscrever {
  color: #0b5cad;
  text-decoration: underline;
}""",
"solution_explanation": "O título ganha presença com centralização, caixa-alta visual e respiro entre letras, sem alterar o texto original. O preço antigo riscado e o link sublinhado comunicam desconto e ação de forma imediata. Se o título parecer espaçado demais, reduza o letter-spacing; o ponto certo é sutil.",
"challenge": "Crie um rótulo de seção com text-transform, letter-spacing e uma linha decorativa usando border-bottom, combinando com text-decoration num link vizinho. Compare os dois tipos de linha e anote quando cada um é mais adequado.",
"common_error": "Centralizar parágrafos longos é o erro mais comum: cada linha começa num ponto diferente e o olho perde a referência, cansando a leitura. Outro deslize é remover o sublinhado dos links sem oferecer outra pista, deixando o visitante sem saber o que é clicável. Alinhamento e decoração são comunicação, não só enfeite: cada escolha deve facilitar, e não dificultar, a leitura.",
"quiz": [
{"question": "Qual alinhamento é recomendado para texto corrido longo?", "answer": "À esquerda, com a margem direita irregular.", "explanation": "A margem esquerda fixa serve de referência para o olho a cada nova linha."},
{"question": "O que text-transform: uppercase faz com o HTML?", "answer": "Nada; ele só muda a exibição, mantendo o texto original.", "explanation": "Isso preserva a escrita natural para leitores de tela e busca."},
{"question": "Quando remover o sublinhado de um link é aceitável?", "answer": "Quando outra pista visual clara indica que ele é clicável.", "explanation": "Cor distinta e mudança ao passar o mouse são pistas comuns."},
],
"summary": "Alinhamento, decoração, transformação de caixa e espaçamentos finos moldam como o texto se apresenta e se lê. Centralize o curto, alinhe o longo à esquerda, use maiúsculas visuais com respiro e preserve pistas de link. Pequenos ajustes tipográficos têm impacto desproporcional na clareza.",
"next_bridge": "Tamanhos até aqui foram dados em pixels. A próxima aula apresenta unidades relativas, como rem e em, que tornam o layout flexível e acessível.",
},
{
"number": 19,
"title": "Unidades absolutas e relativas: px, rem e em",
"objective": "Ao final desta aula, você saberá diferenciar px, rem e em, converter valores entre eles e usar unidades relativas para respeitar as preferências de tamanho de fonte do visitante.",
"explanation": [
"O pixel, px, é a unidade absoluta mais conhecida: 16px são sempre 16 pixels de CSS, independentemente do contexto. Ele é previsível e ótimo para detalhes como bordas de 1px. O problema é que tamanhos fixos ignoram quem configurou a fonte maior no navegador por necessidade visual: a página continua pequena para essa pessoa, prejudicando a acessibilidade.",
"O rem é relativo ao tamanho da fonte do elemento raiz, o html, que por padrão vale 16px na maioria dos navegadores. Assim, 1rem equivale a 16px, 1.5rem a 24px e 0.875rem a 14px. Se o visitante aumentar a fonte padrão para 20px, tudo que está em rem cresce proporcionalmente, e o layout acompanha com elegância. É a unidade preferida para fontes e espaçamentos.",
"O em é relativo à fonte do próprio elemento, ou do pai, quando usado no font-size. Isso o torna útil para componentes que devem escalar com o texto, como o preenchimento de um botão: padding: 0.5em 1em cresce junto se a fonte do botão aumentar. O risco é o efeito cascata: em aninhado dentro de em multiplica os tamanhos e pode gerar textos gigantes sem querer.",
"Uma prática comum é pensar em pixels e escrever em rem, dividindo por 16: 24px viram 1.5rem, 12px viram 0.75rem. Bordas finas e sombras podem continuar em px sem culpa. O essencial é que texto e respiros acompanhem a preferência do visitante, enquanto detalhes decorativos permanecem estáveis.",
],
"code": """/* HTML mínimo:
<h1>Clínica de fisioterapia</h1>
<p>Reabilitação com acompanhamento individual.</p>
<a class=\"botao\" href=\"#\">Agendar avaliação</a>
*/
body {
  font-size: 1rem;
  line-height: 1.65;
}
h1 {
  font-size: 2.25rem;
}
.botao {
  font-size: 1rem;
  padding: 0.625em 1.25em;
  border: 1px solid #0e4d64;
  border-radius: 0.5rem;
}""",
"code_explanation": [
"`font-size: 1rem;` — corpo no tamanho padrão do visitante, seja ele qual for.",
"`h1` com 2.25rem — equivale a 36px no padrão, mas cresce se a fonte raiz for maior.",
"`padding: 0.625em 1.25em;` — preenchimento do botão proporcional à fonte dele mesmo.",
"`border: 1px solid` — detalhe fino continua em px, estável em qualquer contexto.",
],
"example2_title": "Componente que escala com o contexto",
"example2_context": "Um selo de status aparece pequeno nas listas e grande no topo da página do pedido. Definindo seus espaçamentos em em, o mesmo componente se adapta só mudando o font-size do contexto, sem regras duplicadas.",
"code2": """/* HTML mínimo:
<span class=\"selo\">Pago</span>
<div class=\"resumo-pedido\">
  <span class=\"selo\">Pago</span>
</div>
*/
.selo {
  font-size: 0.8125rem;
  padding: 0.35em 0.8em;
  border-radius: 999px;
  background-color: #e3f2e7;
  color: #14532d;
}
.resumo-pedido .selo {
  font-size: 1.125rem;
}""",
"example2_explanation": "O selo usa rem para o tamanho base da fonte e em para o preenchimento, que acompanha a fonte local. No resumo do pedido, basta aumentar o font-size e todo o selo cresce proporcionalmente, cantos e respiros inclusos. É o em fazendo exatamente o trabalho para o qual ele é bom: escalar componentes com o texto.",
"hands_on": [
"Crie uma página com título, parágrafo e botão, aplicando as regras do primeiro exemplo.",
"Nas configurações do navegador, aumente o tamanho da fonte padrão e recarregue: observe o que cresce e o que fica fixo.",
"Converta mentalmente 14px, 20px e 32px para rem dividindo por 16 e confira aplicando a elementos de teste.",
"Monte os dois selos do segundo exemplo e compare os tamanhos lado a lado.",
"Crie um em aninhado: div com font-size 1.5em contendo outra igual, e veja o texto interno explodir de tamanho.",
"Reescreva esse teste usando rem e confirme que o tamanho fica previsível em qualquer profundidade.",
],
"exercise": "Converta esta escala de pixels para rem e aplique a uma página: corpo 16px, h1 40px, h2 28px, legenda 13px e espaçamento inferior dos parágrafos 18px. Mantenha bordas em px se houver.",
"solution_code": """body {
  font-size: 1rem;
}
h1 {
  font-size: 2.5rem;
}
h2 {
  font-size: 1.75rem;
}
.legenda {
  font-size: 0.8125rem;
}
p {
  margin-bottom: 1.125rem;
}""",
"solution_explanation": "Cada valor é o pixel dividido por 16: 40 vira 2.5, 28 vira 1.75, 13 vira 0.8125 e 18 vira 1.125. Visualmente nada muda no padrão, mas a página passa a respeitar quem usa fonte maior. Se algum tamanho parecer errado, refaça a divisão; o erro costuma ser aritmético, não de conceito.",
"challenge": "Defina uma escala completa em rem para um blog, incluindo espaçamentos de seção, e teste com a fonte do navegador em 20px e em 12px. Ajuste o que quebrar e anote quais propriedades se comportaram melhor em rem, em ou px.",
"common_error": "O erro clássico é aninhar em em font-size sem perceber a multiplicação: três níveis de 1.2em viram quase 1.73 vez o tamanho original. Para fontes, prefira rem, que sempre olha para a raiz. Outro deslize é zerar o font-size do html para facilitar contas, como 62,5%, sem considerar que isso pode interferir nas preferências do visitante; a divisão por 16 é simples o bastante.",
"quiz": [
{"question": "Quanto vale 1.5rem no padrão dos navegadores?", "answer": "24px, pois a raiz vale 16px por padrão.", "explanation": "Se o visitante mudar a fonte padrão, o valor em pixels acompanha."},
{"question": "Qual a diferença entre em e rem?", "answer": "em é relativo à fonte do elemento ou do pai; rem, à fonte da raiz.", "explanation": "Por isso rem é previsível e em é bom para escalar componentes."},
{"question": "Por que usar rem para fontes ajuda a acessibilidade?", "answer": "Porque respeita o tamanho de fonte configurado pelo visitante.", "explanation": "Quem precisa de texto maior recebe a página proporcionalmente maior."},
],
"summary": "Pixels são fixos e bons para detalhes; rem escala com a fonte raiz e respeita o visitante; em escala com o contexto e serve a componentes. Converter é dividir por 16. Usar cada unidade no seu papel torna o layout flexível sem perder previsibilidade.",
"next_bridge": "A próxima aula apresenta unidades de viewport e porcentagem, que dimensionam elementos em relação à tela e ao contêiner.",
},
{
"number": 20,
"title": "Unidades de viewport e porcentagem",
"objective": "Ao final desta aula, você saberá dimensionar elementos com vw, vh e suas variantes modernas, usar porcentagens em relação ao contêiner e evitar as armadilhas de rolagem e altura em celulares.",
"explanation": [
"A viewport é a área visível da página na janela do navegador. As unidades vw e vh valem 1% da largura e da altura dessa área: 100vw é a largura total visível e 100vh, a altura total. Elas são perfeitas para seções que devem ocupar a tela inteira, como uma capa de apresentação com min-height: 100vh e conteúdo centralizado.",
"Nos celulares, a barra de endereços aparece e some conforme a rolagem, mudando a altura visível e fazendo elementos em vh pularem. Para resolver, surgiram as variantes svh, lvh e dvh: a dvh acompanha a altura dinâmica atual e é a recomendada para capas em telas móveis. Declarar height: 100vh e depois height: 100dvh dá o melhor dos dois mundos, pois navegadores antigos ignoram a segunda linha.",
"A porcentagem, %, é relativa ao contêiner pai, mas com um detalhe traiçoeiro: largura em % olha para a largura do pai, enquanto altura em % só funciona se o pai tiver altura definida. Outro detalhe famoso: margin e padding em % também são calculados sobre a largura do pai, mesmo os verticais, o que já foi truque para manter proporções antes do aspect-ratio existir.",
"Combinar unidades é onde mora a força: uma imagem com width: 100% e max-width: 720px ocupa o espaço disponível sem passar do limite; um título com font-size em vw cresce com a tela, mas precisa de limites para não ficar minúsculo no celular nem gigante no monitor, papel do clamp, que veremos mais adiante. Unidade certa é a que expressa a intenção: tela, contêiner ou texto.",
],
"code": """/* HTML mínimo:
<section class=\"capa\">
  <h1>Estúdio de fotografia</h1>
  <p>Ensaios e eventos com olhar autoral.</p>
</section>
*/
.capa {
  min-height: 100vh;
  min-height: 100dvh;
  display: grid;
  place-items: center;
  text-align: center;
  background-color: #14181d;
  color: #ffffff;
  padding: 2rem 1.5rem;
}""",
"code_explanation": [
"`min-height: 100vh;` — a capa ocupa pelo menos a altura inteira da tela visível.",
"`min-height: 100dvh;` — versão dinâmica, que evita pulos com a barra do celular; vem depois e vence onde é suportada.",
"`display: grid; place-items: center;` — centraliza o conteúdo na vertical e na horizontal.",
"`padding: 2rem 1.5rem;` — respiro interno para o texto nunca colar nas bordas em telas pequenas.",
],
"example2_title": "Imagem fluida dentro de um artigo",
"example2_context": "Num artigo de blog, a foto principal deve ocupar toda a largura da coluna no celular, mas não passar de um tamanho confortável no computador. Porcentagem com limite máximo resolve sem nenhuma consulta de mídia.",
"code2": """.artigo {
  max-width: 720px;
  margin: 0 auto;
  padding: 0 1rem;
}
.artigo img {
  width: 100%;
  height: auto;
  display: block;
  border-radius: 12px;
}""",
"example2_explanation": "A coluna do artigo tem no máximo 720px e se centraliza com margens automáticas. A imagem, com width de 100%, acompanha a largura da coluna em qualquer tela, e height auto preserva a proporção original. É a base de toda imagem responsiva, que aprofundaremos numa aula própria.",
"hands_on": [
"Crie uma capa com título e parágrafo usando o primeiro exemplo e role a página para ver a seção ocupar a tela.",
"Redimensione a janela do navegador e observe a capa acompanhar a altura em tempo real.",
"Troque min-height por height fixo em vh, coloque texto longo dentro e perceba o risco de corte em telas baixas.",
"Monte o artigo do segundo exemplo com uma imagem e estreite a janela até largura de celular, conferindo a fluidez.",
"Defina um filho com height: 50% dentro de um pai sem altura e veja nada acontecer; depois dê altura ao pai e compare.",
"Teste um título com font-size: 8vw e redimensione a janela, notando onde ele fica pequeno ou grande demais.",
],
"exercise": "Crie uma seção de abertura para um restaurante com min-height de 100dvh (com reserva em vh), conteúdo centralizado, fundo escuro e texto claro. Abaixo dela, um parágrafo comum deve aparecer ao rolar, provando que a capa tem exatamente a altura da tela.",
"solution_code": """.abertura {
  min-height: 100vh;
  min-height: 100dvh;
  display: grid;
  place-items: center;
  background-color: #1c1210;
  color: #f7ead9;
  text-align: center;
  padding: 2rem 1.5rem;
}""",
"solution_explanation": "A reserva em vh atende navegadores antigos e a linha em dvh refina o comportamento no celular, sem pulos da barra de endereços. O min-height, em vez de height, permite que a seção cresça se o conteúdo for maior que a tela. Confira rolando: o parágrafo seguinte só aparece depois da capa inteira.",
"challenge": "Crie um título fluido com font-size usando vw limitado por min e max através de clamp, como clamp(2rem, 6vw, 4rem). Redimensione a janela e anote em quais larguras cada valor assume o comando.",
"common_error": "Usar width: 100vw num elemento dentro de uma página com barra de rolagem vertical gera rolagem horizontal indesejada, porque 100vw inclui a largura da barra. Prefira width: 100% para ocupar o contêiner. Outro erro é altura em porcentagem sem pai com altura definida, que resulta em altura automática e muita confusão; defina a altura do pai ou use unidades de viewport.",
"quiz": [
{"question": "O que significa 100dvh e por que ele existe?", "answer": "É a altura dinâmica da viewport, que acompanha a barra de endereços do celular.", "explanation": "Evita os pulos de layout que o vh clássico causa ao rolar em telas móveis."},
{"question": "Porcentagem de largura é relativa a quê?", "answer": "À largura do contêiner pai.", "explanation": "Inclusive margin e padding verticais em % usam a largura do pai como base."},
{"question": "Por que width: 100vw pode gerar rolagem horizontal?", "answer": "Porque 100vw inclui a largura da barra de rolagem vertical.", "explanation": "Para ocupar o espaço disponível, width: 100% é a escolha segura."},
],
"summary": "Unidades de viewport dimensionam em relação à tela visível, com dvh resolvendo os pulos do celular. Porcentagens olham para o contêiner, com particularidades em altura e espaçamentos. Combinar fluido com limites é a receita de layouts que se adaptam sem quebrar.",
"next_bridge": "A próxima aula organiza largura, altura e seus limites mínimos e máximos, para elementos flexíveis sem perder o controle.",
},
{
"number": 21,
"title": "Largura, altura e limites: min e max",
"objective": "Ao final desta aula, você saberá definir width e height, aplicar min-width, max-width, min-height e max-height, e construir contêineres fluidos que respeitam limites de leitura e de layout.",
"explanation": [
"As propriedades width e height definem a largura e a altura da caixa do elemento. Valores fixos, como width: 600px, são simples, mas quebram em telas menores que isso, gerando rolagem horizontal. Por isso, no design responsivo, larguras costumam ser fluidas, em porcentagem ou automáticas, e os limites mínimo e máximo fazem o papel de guardas de trânsito.",
"O max-width é o limite mais usado: um contêiner com width: 100% e max-width: 720px cresce com a tela até 720px e para, mantendo linhas de texto em comprimento confortável. Combinado com margin: 0 auto, ele centraliza a coluna. Já o min-width impede que algo fique estreito demais, como um botão que precisa caber o rótulo, mas cuidado: mínimo grande demais também causa rolagem em telas pequenas.",
"Na vertical, min-height garante presença mínima, como a capa de tela cheia da aula anterior, permitindo crescer se o conteúdo pedir. O max-height limita alturas, útil em áreas com rolagem própria ou imagens que não devem dominar a tela, geralmente acompanhado de overflow para lidar com o excedente. Altura fixa, height, é a mais perigosa: conteúdo maior que a caixa vaza ou é cortado.",
"Existem ainda valores por conteúdo: max-content dimensiona pela maior largura natural, min-content pela menor possível sem quebrar palavras, e fit-content fica entre o disponível e o natural. Eles resolvem casos como um botão que abraça o texto ou um título com fundo que termina junto da última letra. Conhecer essas opções evita muitos números mágicos no código.",
],
"code": """/* HTML mínimo:
<main class=\"conteudo\">
  <h1>Crônicas da cidade</h1>
  <p>Textos semanais sobre o cotidiano urbano.</p>
</main>
*/
.conteudo {
  width: 100%;
  max-width: 720px;
  margin: 0 auto;
  padding: 0 1.25rem;
}
.cartao {
  min-height: 180px;
}
.botao {
  min-width: 160px;
}""",
"code_explanation": [
"`width: 100%; max-width: 720px;` — coluna fluida com teto de leitura confortável.",
"`margin: 0 auto;` — margens laterais automáticas centralizam o contêiner quando sobra espaço.",
"`padding: 0 1.25rem;` — respiro lateral para o texto não colar nas bordas do celular.",
"`min-height: 180px;` — cartões com altura mínima uniforme, livres para crescer com o conteúdo.",
"`min-width: 160px;` — botão com largura mínima digna, mesmo com rótulo curto.",
],
"example2_title": "Imagem de produto sem dominar a tela",
"example2_context": "Numa página de produto, a foto principal deve ser grande no computador, mas não empurrar o preço para fora da tela no celular. Limites de largura e altura, mantendo a proporção, equilibram presença e informação.",
"code2": """.foto-produto {
  width: 100%;
  max-width: 560px;
  max-height: 70vh;
  object-fit: cover;
  border-radius: 16px;
  display: block;
}""",
"example2_explanation": "A foto ocupa a largura disponível até 560px e nunca passa de 70% da altura da tela, garantindo que nome e preço apareçam sem rolar muito. O object-fit: cover preenche a caixa cortando o excesso sem distorcer, assunto de uma aula futura. Limites bem escolhidos são decisões de produto, não só de código.",
"hands_on": [
"Crie um contêiner de artigo com o primeiro exemplo e redimensione a janela, observando o teto de 720px.",
"Remova o max-width e veja as linhas ficarem longas demais em tela cheia, prejudicando a leitura.",
"Adicione cartões com min-height e conteúdos de tamanhos diferentes, conferindo a uniformidade mínima.",
"Teste um botão com min-width e rótulos curto e longo, percebendo quando ele cresce além do mínimo.",
"Defina height fixo pequeno num bloco com texto longo e observe o vazamento; troque por min-height e compare.",
"Experimente width: fit-content num título com fundo colorido e veja a caixa abraçar o texto.",
],
"exercise": "Monte a coluna de uma página de curso com width 100%, max-width 800px, centralizada e com padding lateral de 1.5rem. Dentro, um vídeo ou imagem com max-height de 60vh e width de 100%. Teste em janela larga e estreita.",
"solution_code": """.pagina-curso {
  width: 100%;
  max-width: 800px;
  margin: 0 auto;
  padding: 0 1.5rem;
}
.pagina-curso img,
.pagina-curso video {
  width: 100%;
  max-height: 60vh;
  object-fit: cover;
  display: block;
}""",
"solution_explanation": "A coluna fluida com teto de 800px mantém a leitura confortável e centralizada, enquanto a mídia respeita largura e altura máximas sem distorcer. O teste em duas larguras confirma a adaptação. Se surgir rolagem horizontal, procure algum elemento com largura fixa maior que a tela, o suspeito de sempre.",
"challenge": "Crie um sistema de contêineres com três larguras máximas nomeadas por classes, como .container-estreito, .container e .container-largo, e aplique a seções diferentes de uma mesma página, justificando cada escolha pelo tipo de conteúdo.",
"common_error": "Fixar width em pixels num contêiner principal é o erro que mais gera rolagem horizontal no celular. A correção é trocar por width fluida com max-width. Outro deslize é usar height fixo em blocos de texto: quando o conteúdo cresce ou a fonte aumenta, o texto vaza da caixa. Prefira min-height e deixe a altura nascer do conteúdo.",
"quiz": [
{"question": "Qual a combinação clássica de coluna de leitura centralizada?", "answer": "width: 100%, max-width definido e margin: 0 auto.", "explanation": "Fluidez com teto e margens automáticas centralizam sem quebrar no celular."},
{"question": "Por que height fixo é perigoso em blocos de texto?", "answer": "Porque conteúdo maior que a caixa vaza ou é cortado.", "explanation": "min-height garante presença sem impedir o crescimento."},
{"question": "O que width: fit-content faz?", "answer": "Dimensiona a caixa pelo conteúdo, até o espaço disponível.", "explanation": "Ideal para botões e títulos que devem abraçar o texto."},
],
"summary": "Largura e altura definem a caixa, mas são os limites que tornam o layout responsivo: max-width protege a leitura, min-height garante presença e mínimos evitam esmagamentos. Valores por conteúdo, como fit-content, resolvem casos finos. Fluido com guardas é o padrão do CSS moderno.",
"next_bridge": "Para entender o que width realmente mede, a próxima aula destrincha o box model: conteúdo, padding, borda e margem.",
},
{
"number": 22,
"title": "Box model: conteúdo, padding, borda e margem",
"objective": "Ao final desta aula, você saberá descrever as quatro camadas da caixa de um elemento, calcular seu tamanho total e prever como padding, borda e margem afetam o layout.",
"explanation": [
"Todo elemento do HTML é uma caixa retangular composta de quatro camadas, de dentro para fora: o conteúdo, onde vive o texto ou a imagem; o padding, respiro interno entre o conteúdo e a borda; a borda, a linha que contorna a caixa; e a margem, espaço externo que separa a caixa das vizinhas. Esse é o box model, o modelo mental mais importante do CSS.",
"Por padrão, width e height medem apenas o conteúdo. Um bloco com width de 300px, padding de 20px de cada lado e borda de 5px ocupa, na tela, 350px de largura total, mais as margens. Essa conta surpreende iniciantes que veem elementos estourando o espaço planejado. Na próxima aula, o box-sizing muda essa regra e torna a conta intuitiva.",
"Cada camada tem sua função de design: padding cria respiro e área de clique confortável em botões; borda delimita e organiza, como nos cartões; margem cria ritmo entre blocos, separando seções e parágrafos. Fundo e cor de fundo cobrem conteúdo e padding, e vão até a borda; a margem é sempre transparente, mostrando o fundo do pai.",
"As propriedades resumidas aceitam de um a quatro valores: margin: 16px aplica a todos os lados; margin: 16px 24px aplica vertical e horizontal; margin: 8px 16px 24px 32px segue a ordem topo, direita, baixo, esquerda, no sentido horário. Também existem as individuais, como margin-top e padding-left, úteis para ajustar um lado sem redefinir os demais.",
],
"code": """/* HTML mínimo:
<div class=\"cartao\">
  <h3>Plano essencial</h3>
  <p>Para quem está começando.</p>
</div>
*/
.cartao {
  width: 300px;
  padding: 20px;
  border: 2px solid #d8e2d0;
  margin: 24px;
  background-color: #ffffff;
}
/* Largura total na tela:
   300 + 20 + 20 + 2 + 2 = 344px,
   mais 24px de margem de cada lado. */""",
"code_explanation": [
"`width: 300px;` — mede só o conteúdo, no modelo padrão do navegador.",
"`padding: 20px;` — respiro interno em todos os lados, somando 40px à largura total.",
"`border: 2px solid #d8e2d0;` — contorno de 2px que também entra na conta final.",
"`margin: 24px;` — espaço externo transparente ao redor do cartão, separando-o dos vizinhos.",
],
"example2_title": "Botão confortável para o dedo",
"example2_context": "Num aplicativo de entregas, o botão de confirmar precisa ser fácil de tocar no celular. O padding generoso aumenta a área clicável sem aumentar a fonte, mostrando que respiro interno também é usabilidade.",
"code2": """.botao-confirmar {
  background-color: #1e7a34;
  color: #ffffff;
  font-size: 1rem;
  padding: 14px 28px;
  border: none;
  border-radius: 999px;
  margin-top: 16px;
}""",
"example2_explanation": "O padding vertical de 14px e horizontal de 28px cria um alvo de toque amplo ao redor do texto, e o fundo verde cobre toda essa área, pois fundo inclui o padding. A margem superior separa o botão do conteúdo acima sem fazer parte da área clicável. Distinguir o que é dentro e fora da caixa é essencial para interfaces precisas.",
"hands_on": [
"Crie o cartão do primeiro exemplo e meça sua largura total nas ferramentas do navegador, conferindo a conta dos 344px.",
"Ative a visualização do box model na aba Elementos e passe o mouse sobre o cartão para ver cada camada colorida.",
"Aumente o padding para 40px e observe o cartão crescer, mesmo com o width intacto.",
"Troque a margem para valores diferentes por lado usando a forma resumida de quatro valores.",
"Crie o botão do segundo exemplo e teste o clique nas bordas do padding, confirmando que a área toda responde.",
"Coloque dois cartões lado a lado com margens e perceba como o espaço entre eles se forma.",
],
"exercise": "Desenhe um aviso com width de 280px, padding de 16px 20px, borda de 1px sólida #e0c36a, fundo #fff8e1 e margem de 20px automática nas laterais. Calcule a largura total e confira no navegador.",
"solution_code": """.aviso {
  width: 280px;
  padding: 16px 20px;
  border: 1px solid #e0c36a;
  background-color: #fff8e1;
  margin: 20px auto;
}
/* Largura total: 280 + 20 + 20 + 1 + 1 = 322px.
   As margens automáticas centralizam o aviso. */""",
"solution_explanation": "A conta soma conteúdo, paddings laterais e bordas, chegando a 322px, e as margens automáticas repartem o espaço restante dos dois lados, centralizando a caixa. Se sua medição diferir, confira se algum padding foi aplicado duas vezes ou se o navegador está com zoom diferente de 100%.",
"challenge": "Monte três cartões com o mesmo width, mas paddings e bordas diferentes, e alinhe-os numa fileira. Observe o desalinhamento causado pelo modelo padrão e guarde a frustração: a próxima aula traz a solução definitiva.",
"common_error": "Confundir padding com margem é o erro fundador: padding é dentro da caixa, recebe fundo e aumenta a área clicável; margem é fora, transparente e só afasta vizinhos. Outro deslize é esquecer que, no modelo padrão, padding e borda somam ao width, estourando contêineres calculados no limite. Quando algo não cabe, some todas as camadas antes de culpar o layout.",
"quiz": [
{"question": "Quais são as quatro camadas do box model, de dentro para fora?", "answer": "Conteúdo, padding, borda e margem.", "explanation": "O fundo cobre conteúdo e padding; a margem é transparente."},
{"question": "Um bloco com width 200px, padding 10px e borda 1px ocupa quanto de largura?", "answer": "222px: 200 + 10 + 10 + 1 + 1.", "explanation": "No modelo padrão, width mede só o conteúdo."},
{"question": "Na forma margin: 8px 16px 24px 32px, qual valor é o da esquerda?", "answer": "32px, seguindo topo, direita, baixo e esquerda.", "explanation": "A ordem dos quatro valores gira no sentido horário a partir do topo."},
],
"summary": "Todo elemento é uma caixa de conteúdo, padding, borda e margem, e no modelo padrão o width mede só o conteúdo, exigindo somar as camadas. Padding dá respiro e área de clique; margem separa vizinhos. Dominar esse modelo é pré-requisito para qualquer layout.",
"next_bridge": "A próxima aula apresenta o box-sizing: border-box, que faz width medir a caixa inteira e simplifica todas as contas.",
},
{
"number": 23,
"title": "box-sizing: border-box",
"objective": "Ao final desta aula, você saberá usar box-sizing: border-box para que width e height incluam padding e borda, aplicar o ajuste globalmente e dimensionar componentes sem surpresas.",
"explanation": [
"A propriedade box-sizing decide o que width e height medem. No valor padrão, content-box, medem só o conteúdo, e padding e borda somam por fora. No valor border-box, medem a caixa até a borda: um elemento com width de 300px, padding de 20px e borda de 2px continua ocupando 300px no total, e o conteúdo encolhe para caber. É a conta que nossa intuição espera.",
"Essa previsibilidade é tão valiosa que praticamente todo projeto moderno começa com a regra universal: *, *::before, *::after { box-sizing: border-box; }. Ela se aplica a todos os elementos e pseudo-elementos, eliminando uma classe inteira de estouros de layout. Se você abrir o CSS de qualquer site profissional, encontrará essa linha nas primeiras posições.",
"Com border-box, dimensionar colunas vira aritmética simples: duas colunas de 50% com padding cabem lado a lado, porque o padding está dentro dos 50%. Sem ele, as mesmas colunas somariam mais de 100% e a segunda cairia para a linha de baixo, um clássico bug de iniciante. O mesmo vale para campos de formulário com width de 100% e padding interno.",
"Vale conhecer o limite: se padding e borda somarem mais que o width declarado, o conteúdo é espremido até zero e a caixa pode passar do tamanho pedido. Também é bom saber que alguns componentes antigos ou de terceiros podem esperar content-box; nesses casos, aplique border-box de forma seletiva. No seu código, porém, o padrão global é a escolha certa.",
],
"code": """/* Base de praticamente todo projeto moderno */
*,
*::before,
*::after {
  box-sizing: border-box;
}

.cartao {
  width: 300px;
  padding: 20px;
  border: 2px solid #d8e2d0;
}
/* Agora a largura total é 300px:
   o conteúdo fica com 256px. */""",
"code_explanation": [
"`*, *::before, *::after` — o seletor universal com pseudo-elementos aplica a regra a tudo.",
"`box-sizing: border-box;` — width passa a medir conteúdo, padding e borda juntos.",
"`.cartao` com width de 300px — ocupa exatamente 300px, sem somar camadas por fora.",
"O conteúdo interno encolhe para 256px, acomodando padding e borda dentro do total.",
],
"example2_title": "Campo de formulário que cabe na coluna",
"example2_context": "Num formulário de cadastro, os campos devem ocupar toda a largura da coluna com padding confortável. Sem border-box, o campo estoura a coluna e gera rolagem; com ele, o encaixe é perfeito.",
"code2": """/* HTML mínimo:
<form class=\"cadastro\">
  <label>E-mail
    <input type=\"email\" placeholder=\"voce@exemplo.com\">
  </label>
</form>
*/
.cadastro {
  max-width: 420px;
}
.cadastro input {
  width: 100%;
  padding: 12px 14px;
  border: 1px solid #b0bec5;
  border-radius: 8px;
  font: inherit;
}""",
"example2_explanation": "Com o border-box global ativo, o input de 100% inclui padding e borda, alinhando-se exatamente com a coluna do formulário. Sem a regra global, ele passaria 30px do limite, desalinhando tudo. É um daqueles ajustes invisíveis que separam um formulário amador de um profissional.",
"hands_on": [
"Crie dois cartões iguais com width, padding e borda, um sem e outro com box-sizing: border-box, e compare as larguras medidas.",
"Adicione a regra universal no topo da sua folha e veja todos os elementos adotarem o novo modelo.",
"Monte duas colunas de 50% com padding generoso lado a lado e confirme que cabem sem cair de linha.",
"Remova temporariamente a regra global e observe a segunda coluna despencar; depois restaure.",
"Crie o formulário do segundo exemplo e confira o alinhamento do campo com a coluna.",
"Teste um elemento com width pequeno e padding enorme para ver o conteúdo ser espremido até o limite.",
],
"exercise": "Numa página com três caixas de width 33.33% e padding de 16px, faça com que caibam numa fileira sem estourar, usando a regra global de border-box. Explique em comentário por que funciona.",
"solution_code": """*,
*::before,
*::after {
  box-sizing: border-box;
}
.caixa {
  width: 33.33%;
  padding: 16px;
  border: 1px solid #cfd8dc;
  float: left;
}
/* Com border-box, o padding e a borda estão
   dentro dos 33.33%, então as três caixas
   somam 100% e cabem na fileira. */""",
"solution_explanation": "A regra global faz cada caixa medir exatamente um terço da largura, já incluindo respiro e borda, e as três se alinham sem sobra. Sem ela, cada caixa passaria do terço e a última cairia. O float aqui é apenas para enfileirar; o Flexbox, em aulas futuras, fará isso com mais elegância.",
"challenge": "Pegue um layout antigo seu, feito sem border-box, e adicione a regra global. Liste o que mudou de tamanho e ajuste os widths que dependiam da conta antiga, percebendo como o novo modelo simplifica as decisões.",
"common_error": "Aplicar border-box só em alguns elementos, esquecendo outros, cria um layout em que cada caixa segue uma conta diferente e nada fecha. A regra universal no topo resolve de uma vez. Outro erro é esperar que border-box inclua a margem: ela continua fora da caixa, sempre, pois margem é espaço entre elementos, não parte deles.",
"quiz": [
{"question": "O que muda com box-sizing: border-box?", "answer": "width e height passam a incluir padding e borda.", "explanation": "A caixa ocupa exatamente o tamanho declarado, e o conteúdo se ajusta por dentro."},
{"question": "Por que a regra universal é tão comum?", "answer": "Porque torna todos os dimensionamentos previsíveis de uma vez.", "explanation": "Elimina estouros de colunas e campos que somavam padding por fora."},
{"question": "A margem entra na conta do border-box?", "answer": "Não; margem é sempre externa à caixa.", "explanation": "border-box inclui até a borda, como o nome indica."},
],
"summary": "box-sizing: border-box faz width e height medirem a caixa até a borda, tornando o dimensionamento intuitivo. A regra universal no início da folha é padrão da indústria. Colunas percentuais e campos de formulário passam a caber exatamente onde deveriam.",
"next_bridge": "Com a caixa sob controle, a próxima aula detalha as margens e o fenômeno curioso do colapso de margens verticais.",
},
{
"number": 24,
"title": "Margens e colapso de margens",
"objective": "Ao final desta aula, você saberá usar margens para criar ritmo vertical, entender quando margens verticais colapsam e aplicar estratégias para espaçamentos previsíveis entre blocos.",
"explanation": [
"A margem é o espaço transparente ao redor da caixa, responsável por separar elementos e criar ritmo na página. Margens horizontais se somam normalmente: dois blocos lado a lado com 20px de margem cada ficam a 40px um do outro. Já margens verticais entre blocos empilhados têm um comportamento especial chamado colapso: em vez de somar, vale apenas a maior das duas.",
"O colapso acontece entre margens verticais adjacentes de blocos no fluxo normal: o margin-bottom de um parágrafo e o margin-top do seguinte se fundem no maior valor. Também pode acontecer entre pai e filho, quando a margem do primeiro filho escapa para fora do pai se não houver borda, padding ou outro conteúdo separando. É a causa clássica do espaço misterioso no topo de uma seção.",
"Longe de ser um defeito, o colapso foi pensado para tipografia: parágrafos com margem de 16px ficam separados por 16px, não 32px, mantendo o ritmo do texto. O problema é quando ele surpreende em layouts de componentes. Conhecer as condições que o impedem dá controle: padding ou borda no pai, ou criar um novo contexto de formatação com display: flow-root, por exemplo.",
"Uma estratégia moderna para ritmo previsível é usar margem apenas num sentido, como margin-bottom em todos os blocos de texto, ou espaçar pelo contêiner com gap em Flexbox e Grid, que veremos adiante. E lembre: margens automáticas nas laterais centralizam blocos com largura definida, truque que já usamos nas colunas de leitura.",
],
"code": """/* HTML mínimo:
<article>
  <h2>Título da seção</h2>
  <p>Primeiro parágrafo do texto.</p>
  <p>Segundo parágrafo do texto.</p>
</article>
*/
h2 {
  margin-bottom: 12px;
}
p {
  margin-top: 20px;
  margin-bottom: 20px;
}
/* Entre o h2 e o primeiro p: vale 20px,
   a maior margem, e não 12 + 20 = 32px.
   Entre os parágrafos: 20px, não 40px. */""",
"code_explanation": [
"`h2 { margin-bottom: 12px; }` — espaço desejado abaixo do título.",
"`p { margin-top: 20px; margin-bottom: 20px; }` — respiro dos parágrafos nos dois sentidos.",
"Entre título e parágrafo, as margens colapsam e vale a maior: 20px.",
"Entre os dois parágrafos, 20px e 20px colapsam em 20px, mantendo o ritmo do texto.",
],
"example2_title": "O espaço misterioso no topo da seção",
"example2_context": "Uma seção com fundo colorido mostra uma faixa branca inesperada acima dela, embora nenhuma margem tenha sido declarada na seção. O culpado é a margem superior do título filho, que colapsou e escapou para fora do pai.",
"code2": """/* HTML mínimo:
<section class=\"destaque\">
  <h2>Novidades</h2>
  <p>Confira os lançamentos do mês.</p>
</section>
*/
.destaque {
  background-color: #eef4ff;
  /* padding-top impede o colapso com o filho */
  padding-top: 1px;
}
.destaque h2 {
  margin-top: 32px;
}""",
"example2_explanation": "Sem separação entre pai e filho, a margem de 32px do h2 atravessa o topo da seção e empurra a seção inteira para baixo, criando a faixa branca. Um padding-top de apenas 1px já quebra o colapso e mantém a margem dentro da área colorida. Alternativas limpas são zerar a margem do título e usar padding na seção, ou aplicar display: flow-root no pai.",
"hands_on": [
"Crie o artigo do primeiro exemplo e meça os espaços entre título e parágrafos nas ferramentas do navegador.",
"Mude o margin-bottom do h2 para 40px e veja o espaço virar 40px, a nova maior margem.",
"Monte a seção do segundo exemplo sem o padding-top e observe a faixa branca acima do fundo colorido.",
"Adicione o padding-top de 1px e confirme que a margem passa a viver dentro da seção.",
"Teste display: flow-root na seção, no lugar do padding, e compare o resultado.",
"Reescreva o ritmo usando só margin-bottom nos blocos e confira a previsibilidade dos espaços.",
],
"exercise": "Numa página com três seções empilhadas, cada uma com h2 e parágrafo, garanta espaçamento consistente de 48px entre seções e 16px entre título e texto, sem espaços misteriosos. Documente sua estratégia em comentário.",
"solution_code": """section {
  margin-bottom: 48px;
}
section h2 {
  margin-top: 0;
  margin-bottom: 16px;
}
section p {
  margin-top: 0;
  margin-bottom: 0;
}
/* Estratégia: margem só para baixo.
   Cada seção empurra a seguinte com 48px,
   e o título separa o texto com 16px,
   sem disputas de colapso. */""",
"solution_explanation": "Ao concentrar as margens num único sentido e zerar as demais, o colapso deixa de ter com o que disputar e os espaços ficam exatamente como planejado. O critério de acerto é medir 48px entre seções e 16px entre título e parágrafo em qualquer ordem de conteúdo. Se algo variar, procure uma margem esquecida vinda do padrão do navegador.",
"challenge": "Recrie o mesmo ritmo usando display: flow-root nas seções e margens nos dois sentidos, comparando a clareza das duas abordagens. Anote em quais situações cada uma parece mais segura para um projeto em equipe.",
"common_error": "Somar margens verticais esperando o total é o erro de previsão mais comum: 30px embaixo de um bloco e 20px em cima do seguinte resultam em 30px, não 50px. Outro deslize é caçar a origem de um espaço no topo inspecionando só o pai, quando a margem nasceu num filho e colapsou para fora. Ao depurar espaços, inspecione também os filhos das bordas.",
"quiz": [
{"question": "O que é o colapso de margens?", "answer": "A fusão de margens verticais adjacentes, valendo apenas a maior.", "explanation": "Acontece entre blocos empilhados e entre pai e filho sem separação."},
{"question": "Margens horizontais também colapsam?", "answer": "Não; elas se somam normalmente.", "explanation": "O colapso é um fenômeno apenas vertical, pensado para ritmo tipográfico."},
{"question": "Como impedir a margem do filho de escapar do pai?", "answer": "Com padding ou borda no pai, ou display: flow-root.", "explanation": "Qualquer separação entre pai e filho quebra o colapso."},
],
"summary": "Margens criam ritmo e separação, mas as verticais adjacentes colapsam valendo a maior, inclusive escapando de pai para filho. Estratégias como margem num só sentido e flow-root tornam os espaços previsíveis. Entender o colapso elimina os espaços misteriosos do layout.",
"next_bridge": "Se a margem é o espaço de fora, a próxima aula aprofunda o espaço de dentro: o padding e seus usos em botões, cartões e seções.",
},
{
"number": 25,
"title": "Preenchimento interno: padding",
"objective": "Ao final desta aula, você saberá usar padding para criar respiro interno e áreas de clique, escolher valores proporcionais ao componente e combiná-lo com margens sem confusão.",
"explanation": [
"O padding é o respiro entre o conteúdo e a borda da caixa. Ele faz parte do elemento: recebe o fundo, aumenta a área clicável e, com border-box, está dentro do tamanho declarado. Botões, cartões, campos e seções dependem dele para não parecerem sufocados. Texto colado na borda é um dos sinais mais claros de layout amador.",
"Como as margens, o padding aceita a forma resumida de um a quatro valores e as propriedades individuais por lado, como padding-top e padding-inline. As versões lógicas, padding-inline e padding-block, acompanham a direção da escrita e são cada vez mais recomendadas: inline é o eixo do texto, block é o eixo de empilhamento. Para português, inline equivale a esquerda e direita.",
"Bons valores de padding guardam proporção com o componente: botões costumam ter o dobro de respiro horizontal em relação ao vertical, como 12px por 24px, acompanhando o formato alongado do texto. Cartões pedem respiro uniforme generoso, de 20px a 32px. Seções de página usam padding vertical amplo, de 64px a 96px, para separar capítulos visuais sem precisar de linhas.",
"Padding e margem trabalham em dupla: o padding organiza o dentro, a margem organiza o fora. Um erro comum é usar margem para afastar o texto da borda do próprio cartão, o que não funciona porque a margem é externa; o correto é padding no cartão. Da mesma forma, afastar dois cartões é trabalho da margem ou do gap do contêiner, não do padding deles.",
],
"code": """/* HTML mínimo:
<section class=\"planos\">
  <div class=\"plano\">
    <h3>Plano profissional</h3>
    <p>Recursos completos para equipes.</p>
    <a class=\"botao\" href=\"#\">Assinar</a>
  </div>
</section>
*/
.planos {
  padding: 72px 24px;
}
.plano {
  padding: 32px;
  border: 1px solid #d8e2d0;
  border-radius: 16px;
  max-width: 380px;
}
.botao {
  display: inline-block;
  padding: 12px 28px;
  background-color: #14532d;
  color: #ffffff;
  border-radius: 999px;
  text-decoration: none;
}""",
"code_explanation": [
"`.planos { padding: 72px 24px; }` — respiro vertical amplo de seção, com margem lateral segura no celular.",
"`.plano { padding: 32px; }` — cartão arejado, com o texto afastado da borda em todos os lados.",
"`.botao` com padding de 12px por 28px — proporção clássica de botão, com área de clique confortável.",
"`display: inline-block;` — permite ao link aceitar padding vertical completo como uma caixa.",
],
"example2_title": "Campo de busca acolhedor",
"example2_context": "Um campo de busca de uma livraria precisa convidar ao toque e dar espaço para o texto digitado respirar, sem encostar nas bordas arredondadas. O padding interno, maior à esquerda, resolve conforto e estética ao mesmo tempo.",
"code2": """/* HTML mínimo:
<form class=\"busca\">
  <input type=\"search\" placeholder=\"Busque por título ou autor\">
</form>
*/
.busca input {
  width: 100%;
  padding: 14px 18px 14px 44px;
  border: 1px solid #cfd8dc;
  border-radius: 999px;
  font: inherit;
  background-image: url(\"lupa.svg\");
  background-repeat: no-repeat;
  background-position: 16px center;
  background-size: 18px;
}""",
"example2_explanation": "O padding esquerdo de 44px abre espaço para o ícone da lupa posicionado no fundo, sem que o texto digitado passe por cima dele. É um uso refinado do preenchimento: não só respiro, mas reserva de espaço para elementos decorativos. Com border-box, o campo continua ocupando exatamente a largura da coluna.",
"hands_on": [
"Crie a seção de planos do primeiro exemplo e observe os três níveis de padding: seção, cartão e botão.",
"Reduza o padding do cartão para 8px e perceba o sufoco visual; depois aumente para 48px e compare.",
"Altere a proporção do botão para padding igual nos dois eixos e note como ele perde a elegância alongada.",
"Monte o campo de busca do segundo exemplo, mesmo sem o ícone, e digite para ver o espaço reservado à esquerda.",
"Troque padding-left e padding-right por padding-inline num componente e confirme o mesmo resultado.",
"Experimente afastar o texto da borda do cartão usando margem no parágrafo e compare com a solução via padding.",
],
"exercise": "Estilize um cartão de depoimento com padding de 28px, um botão interno com padding de 10px 24px e a seção que o contém com padding de 64px 20px. Garanta fundo e borda no cartão e área de clique confortável no botão.",
"solution_code": """.depoimentos {
  padding: 64px 20px;
}
.depoimento {
  padding: 28px;
  background-color: #ffffff;
  border: 1px solid #e3e0d8;
  border-radius: 16px;
  max-width: 560px;
}
.depoimento .botao {
  display: inline-block;
  padding: 10px 24px;
  background-color: #8a4b12;
  color: #ffffff;
  border-radius: 999px;
  text-decoration: none;
}""",
"solution_explanation": "Cada nível tem seu respiro proporcional: seção ampla, cartão generoso e botão alongado com alvo de toque confortável. O acerto se percebe no ar entre texto e bordas em todos os níveis. Se algo parecer colado, o padding daquele nível está pequeno; se parecer vazio, está grande demais para o conteúdo.",
"challenge": "Crie uma escala de espaçamentos reutilizável em comentários ou variáveis, com degraus como 4, 8, 16, 24, 32, 48 e 72px, e refaça os paddings desta aula usando só esses valores. Anote como a restrição melhora a consistência do conjunto.",
"common_error": "Usar margem para afastar conteúdo da borda interna é o erro clássico desta aula: a margem empurra a caixa inteira, não o texto dentro dela. Para respiro interno, é padding. Outro deslize é esquecer que links e spans, por serem inline, ignoram parte do padding vertical no fluxo; display: inline-block resolve e ainda mantém o elemento na linha do texto.",
"quiz": [
{"question": "Qual a diferença prática entre padding e margem?", "answer": "Padding é respiro interno, com fundo e clique; margem é espaço externo transparente.", "explanation": "Um organiza o dentro da caixa, o outro separa caixas vizinhas."},
{"question": "Por que botões têm mais padding horizontal que vertical?", "answer": "Para acompanhar o formato alongado do texto e manter proporção elegante.", "explanation": "A razão de dois para um é um ponto de partida clássico."},
{"question": "Para que serve padding-inline?", "answer": "Define o respiro no eixo do texto, acompanhando a direção da escrita.", "explanation": "Em português, equivale a esquerda e direita, mas se adapta a outros idiomas."},
],
"summary": "O padding é o respiro interno que dá conforto, área de clique e elegância a botões, cartões e seções. Valores proporcionais ao componente e uma escala de espaçamentos consistente elevam qualquer layout. Junto da margem, ele completa o domínio do box model.",
"next_bridge": "Na próxima aula, bordas e cantos arredondados ganham o palco, completando o acabamento das caixas que você já sabe dimensionar e espaçar.",
},
]
