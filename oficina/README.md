# A Oficina

Escolhe-se um jogo e **uma coisa** dele (um inimigo, uma torre, o mapa).
De um lado fica só o código dessa coisa; do outro, o jogo a correr, a
mudar enquanto se escreve.

Abre quatro jogos: **FADO//NEON** (s10), **Bicharada à Solta** (s15,
batalhas por turnos com um mundo por onde se anda), **O Cerco** (s13) e
**Mãos ao Ar!** (s14, aqui jogado só com o teclado, sem câmara).

## Correr

Com o ambiente virtual activado (ver `COMO-CORRER.md`, secção 1):

```bash
python3 oficina/oficina.py
```

Abre uma página no browser com um cartão por jogo. Dentro de cada jogo
escolhe-se a coisa a mudar, e fica o jogo à esquerda e o código à direita.
O jogo é o verdadeiro, a correr no computador: a página mostra a imagem
dele e passa-lhe o rato e o teclado (clica-se no jogo para jogar, no
código para escrever). Para fechar: `Ctrl+C` no terminal.

Não precisa de internet nem de instalar mais nada.

## Antes de uma sessão

```bash
python3 oficina/oficina.py --verificar
```

Vê, sem abrir a página e sem mexer em jogo nenhum, se o computador está
pronto: o Python e o pygame, se dá para escrever nas pastas dos jogos, das
imagens e dos sons, se cada um dos quatro jogos abre (e em quantos segundos),
se o jogo já foi mudado nesse computador, e quantos computadores ajudantes
estão a atender. As linhas que dizem `FALHA` são para resolver antes de as
crianças se sentarem.

## Com a sala cheia

- **Uma Oficina por computador.** Quem a correr outra vez com uma já aberta
  (noutra janela do terminal) fica com a que já estava: abre-se a página
  dela, e não uma segunda Oficina a mexer nos mesmos ficheiros.
- **Um separador de cada vez.** Se a Oficina for aberta noutro separador (ou
  voltar a arrancar), a página antiga mostra uma faixa vermelha com
  **Continuar aqui**, em vez de pôr o que lá se escreve no bocado errado. O
  que estava escrito e por guardar volta para o editor.
- **A Oficina fechou-se** (alguém fechou a janela do terminal): a página
  di-lo numa faixa vermelha, e volta ao normal quando a Oficina voltar.
- **Um jogo preso** (um ciclo sem fim, um número gigante) é fechado e aberto
  outra vez ao fim de 6 segundos sem mostrar imagem, com o aviso ao lado do
  código. Vale também para o que só prende mais tarde, numa função que corre
  quando se carrega numa tecla.
- **Apagar o código todo** de uma coisa não a tira do jogo: a Oficina pede
  para o escrever outra vez, ou para usar o botão vermelho de apagar (que a
  tira também dos sítios onde é usada). Uma linha `NOME = ...` ou uma função
  escrita duas vezes também não entra.
- Um `print` numa função que corre a cada frame não afoga a Oficina: de cada
  segundo só se mostram as primeiras linhas.

## As instruções de cada jogo

A página de cada jogo abre com as instruções dele: como se joga, por onde
começar (passo a passo, com um botão que abre a coisa de cada passo), o que se
pode fazer e o que não dá. Ficam abertas até a criança as fechar. Estão no
ficheiro do jogo em `oficina/jogos/`, em `INSTRUCOES`; o que vale para todos
os jogos (não apagar tudo, guardar, descarregar o zip) está no `editor.html`,
em `NAO_DA_EM_NENHUM` e `PARA_NAO_PERDER`.

## Jogar o jogo inteiro

O botão verde **Jogar o jogo inteiro** (na página de cada jogo e ao lado do
código) abre o jogo como ele é, do menu ao fim, com tudo o que já foi
mudado e sem código ao lado. **Voltar** regressa ao bocado que estava
aberto.

A página de cada jogo diz logo à entrada o que lá se pode fazer, e cada
grupo de coisas tem uma frase a explicá-lo (`SOBRE_OS_GRUPOS`, no ficheiro
do jogo em `oficina/jogos/`). O ajudante mostra pedidos já escritos para se
perceber o que se lhe pode pedir (`SUGESTOES`, no `jogos/o_cerco.py`).

## Regras do jogo

Além dos dados, os quatro jogos abrem **regras**. N'O Cerco são quatro: quem
a torre ataca, o que a torre faz ao disparar, o que acontece a um inimigo
atingido e como anda um inimigo. Nos outros: como saem os tiros e o que faz
cada carta (FADO//NEON), quanto magoa um ataque e quem ataca primeiro
e onde se pode andar e que bicho salta da erva (Bicharada à Solta), como salta o Faísca e como se mexe um inimigo (Mãos ao Ar!).
Cada uma é uma função pequena do jogo; mudá-la muda a maneira como o jogo se
comporta. É aqui que se escreve um `if` a sério.

- O palco de uma regra põe o jogo a fazer aquilo que a regra decide (n'O
  Cerco: uma torre de cada, inimigos já a meio do caminho, e um círculo
  amarelo em quem cada torre escolheu).
- Uma regra nova é experimentada mais tempo antes de ser guardada. Se
  rebentar, o jogo volta à anterior e o erro aparece com a linha.
- O código escrito na Oficina não pode usar `import`, `open` nem outras
  coisas que mexem no computador em vez de no jogo (lista em `blocos.py`).
  É uma vedação contra o óbvio, não uma muralha.

Para abrir regras noutro jogo: as funções têm de estar encostadas à margem
no ficheiro do jogo, e a `regiao` devolve as linhas da função (ver `REGRAS`
no `jogos/o_cerco.py`).

## Acontecimentos, desenhos e coisas novas

Nos quatro jogos:

- **Acontecimentos**: funções que vêm vazias e que o jogo chama em certos
  momentos (n'O Cerco: quando começa uma onda, cai um inimigo, um inimigo
  chega ao castelo, se constrói uma torre, se carrega numa tecla, e a cada
  frame). O que lá se escrever passa a acontecer nesse momento; há um
  dicionário `memoria` para guardar coisas de um frame para o outro. É aqui
  que se acrescenta ao jogo algo que ele não tinha. No palco o jogo joga-se
  sozinho, para os acontecimentos acontecerem.
- **Desenhos**: as funções que desenham uma torre, um inimigo, um bicho, o
  herói.
- **Os botões com +**: criam uma cópia do primeiro, com outro nome, no fim
  da lista: um inimigo, uma torre, uma carta, um bicho, um ataque, um
  treinador, um nível. Na Bicharada à Solta há também **+ Nova zona** e
  **+ Novo edifício**. A cópia é posta onde apareça no jogo (o inimigo novo
  d'O Cerco entra na primeira onda), e o aviso diz onde. (No ficheiro do
  jogo em `oficina/jogos/`: `CRIAVEIS` e `novo()`.)

Apagar, escolher de uma lista, marcar caixas e mudar nomes existem nos quatro
jogos, cada um à sua medida. O que cada jogo oferece está no ficheiro dele em
`oficina/jogos/` (`CRIAVEIS`, `apagar()`, `lista()`, `caixas()`,
`renomear()`):

| Jogo | Cria-se e apaga-se | Listas e caixas |
|---|---|---|
| FADO//NEON | inimigos, cartas, ondas especiais, frases | os ataques e os invocados do chefe, os inimigos de uma onda; caixas no arranque do jogo, nos inimigos e nas cartas |
| Bicharada à Solta | bichos, ataques, treinadores, tipos, zonas, edifícios, blocos | os bichos de um treinador, os ataques de um bicho; a caixa «dá a rede no início» |
| O Cerco | inimigos, torres, ondas | os inimigos de uma onda |
| Mãos ao Ar! | inimigos, mundos, níveis | o jeito de um inimigo, o mundo de um nível e a ordem dos níveis; caixas nos inimigos, nos mundos e nos níveis |

- **Mudar o nome** (com a coisa aberta) troca o nome em todos os sítios onde
  ela é usada: um ataque nas fichas dos bichos, um bicho nas equipas dos
  treinadores, um tipo nos bichos, nos ataques e na tabela de quem é forte
  contra quem, uma zona no `MUNDO` e nas `PORTAS`. Também se pode mudar o
  nome no próprio código: quando a criança pára de escrever, a Oficina dá
  pela mudança e faz o mesmo que o botão.

No Mãos ao Ar!, com um nível aberto:

- **Escolher o mundo** diz em que mundo se passa esse nível (fica
  `"mundo": "O Vulcão"` na ficha dele). Um nível com mundo escolhido fica
  nesse, diga a regra «Em que mundo se passa cada nível» o que disser; o
  último botão da lista, **Deixar a regra decidir**, tira-lhe o mundo. É assim
  que um **+ Novo mundo** passa a aparecer no jogo. Um nível novo abre logo
  esta lista.
- **Mudar a ordem dos níveis** mostra os níveis todos: carrega-se neles pela
  ordem em que se querem jogar, e os que não se escolhem ficam a seguir, pela
  ordem que já tinham. O recreio (nível 0) fica sempre em primeiro. Muda a
  lista `NIVEIS` no ficheiro (o de antes fica em `.anterior`). Uma lista assim,
  que muda o ficheiro inteiro, devolve `{"fonte", "escolha", "aviso"}` em vez
  do código do editor; uma coisa com várias listas tem `"lista"` como uma
  lista de nomes, e a função `lista()` do jogo recebe `qual`.

Na Bicharada à Solta:

- **Apagar** (o botão vermelho, com a coisa aberta) tira do jogo um bicho,
  um ataque ou um treinador, e também dos sítios onde era usado: o bicho sai
  das equipas dos treinadores, o ataque sai dos ataques dos bichos. Quem
  ficaria sem nada fica com outro, e tem de sobrar sempre o bastante para o
  jogo se jogar. Na Bicharada à Solta apagam-se também zonas e edifícios, e
  o número de um treinador apagado sai do mapa (os seguintes descem um).
  O ficheiro de antes fica ao lado, em `.anterior`.
- **Escolher os bichos** (com um treinador aberto) mostra os bichos que
  existem, para se carregar nos que ele leva, pela ordem em que entram. Abre
  sozinho quando se cria um treinador novo, e pode-se voltar lá depois.
- **Escolher os ataques** (com um bicho aberto) faz o mesmo com os ataques
  dele, até quatro. Só aparecem os do tipo do bicho e os normais: um bicho
  de fogo não sabe ataques de água, e a Oficina recusa uma ficha que o diga.
  Um **ataque novo** nasce sem dono: é por aqui que se dá a um bicho.
- Cada **tipo** abre sozinho (a cor dele), com **+ Novo tipo** e **Apagar
  este tipo**: os bichos e os ataques de um tipo apagado passam para o tipo
  que todos podem aprender, que se escolhe em `TIPO_NORMAL`.
  (No ficheiro do jogo em `oficina/jogos/`: `apagar()` e `lista()`, e as
  chaves `"apagar"` e `"lista"` que a `regiao` devolve.)

- Com um treinador aberto há a caixa **Dá a rede no início**: é ela que diz
  quem dá a primeira rede a quem começa sem bichos. (`caixas()` e a chave
  `"caixas"`.)
- Um bicho tem duas imagens, **De frente** e **De costas**, e o boneco do
  jogador tem três. Os botões por cima do código escolhem em qual delas
  mexem o **Desenhar** e o **Escolher uma imagem**. (A chave `"imagens"`.)
- Um treinador aberto mostra-se em cenas: a dar a rede (se for ele), as
  falas e a luta, e as falas de depois.

Uma função que só corre mais tarde (a de uma tecla, por exemplo) pode
rebentar já depois de guardada: o jogo pára com o erro à vista, e corrige-se
ou carrega-se em **Repor o original**.

## Imagens e sons

Há coisas que no código dizem `"imagem": "soldado.png"`. Quando se abre uma
dessas, aparecem por cima do código os botões **Desenhar** (uma grelha de
16×16 quadradinhos para pintar ali mesmo) e **Escolher uma imagem** (um
ficheiro do computador: PNG, JPG, uma fotografia). O jogo passa a mostrar a
imagem em vez da forma. **Tirar a imagem** volta à forma.

Com `"som": "soldado.wav"` é igual: **Escolher um som** ou **Gravar** (com o
microfone, até 3 segundos; o browser pede autorização da primeira vez). Os
sons ficam em `comum/assets/sons/`, e o jogo guarda os que já leu em
`sons_carregados`, como faz com as imagens.

- A Oficina traz **modelos** de pixel art para todas as imagens dos jogos
  (`oficina/modelos/`, um PNG com o nome de cada imagem). **Usar o modelo**
  põe-no no jogo tal como está; no **Desenhar**, a fila **Começar por um
  modelo** põe qualquer um deles na grelha, para se mudar. Quem os desenha é
  o `oficina/modelos/fazer_modelos.py`: muda-se lá um desenho e corre-se
  outra vez.
- No **Desenhar** há ainda: a grelha de **16×16**, de **32×32** ou de
  **64×64** (passa-se de uma para a outra sem perder o desenho); **Espelhar**, que o
  vira da esquerda para a direita; **Trocar cor**, que muda de uma vez todos
  os quadradinhos de uma cor; e, nas coisas com várias imagens, **Copiar o
  desenho** de outra (a de costas a começar pela de frente).
- Com o ajudante ligado, o **Desenhar** tem uma caixa para descrever o boneco
  («um galo vermelho») e o botão **Pedir ao ajudante**: o que ele desenhar
  fica na grelha, para retocar. Um modelo de texto desenha mal: sai um
  rascunho, uns melhores do que outros. (`INSTRUCOES_DO_DESENHO` e
  `desenho()`, no `ajudante.py`.)
- **Nenhum desenho se perde.** Cada imagem que entra num jogo (desenhada,
  escolhida do computador, vinda num jogo guardado) fica também copiada em
  `oficina/.desenhos/`, e continua lá depois de ser trocada ou de se carregar
  em **Tirar a imagem**. No **Desenhar**, a fila **Os teus desenhos** mostra
  os mais recentes: um clique põe o desenho na grelha outra vez (uma
  fotografia vai direta para o jogo, tal como estava). A pasta é de cada
  computador e não vai para o git.
- A imagem é encolhida para um quadrado pequeno e guardada em
  `comum/assets/imagens/`, com o nome que está no código. Mudar o nome no
  código é escolher outro ficheiro.
- No Mãos ao Ar!, o grupo **Obstáculos** (espinhos, lava, caixote, mola,
  plataforma, ponte podre, chão) só tem isto: a imagem. Fica em todos os
  quadrados com essa letra, em todos os níveis, no lugar do desenho de
  `desenhar_quadrado`; a letra e o que ela faz no jogo não mudam
  (`OBSTACULOS`, no jogo).
- Um **fundo** (o de cada mundo do Mãos ao Ar!) é ao contrário: guarda-se do
  tamanho do ecrã do jogo, a enchê-lo todo, em vez de pequeno e quadrado.
  (No ficheiro do jogo em `oficina/jogos/`: a chave `"fundo"` que a `regiao`
  devolve, com a largura e a altura.)
- Uma função de desenho que tenha escrito o nome de um PNG (o
  `"castelo.png"` do `desenhar_castelo` d'O Cerco) ganha os mesmos botões:
  é assim que o castelo passa a ser outra coisa.
- As imagens não vão para o git. Vão dentro do zip que o **Descarregar o
  meu jogo** descarrega, e é assim que passam para outro computador. Sem a
  imagem, o jogo corre na mesma, com a forma.

## O ajudante ("Pedir ajuda")

Se na sala houver um computador com placa gráfica a servir um modelo de
linguagem, a Oficina ganha o botão **Pedir ajuda**: a criança escreve uma
pergunta (ou carrega em "Corrige-me este erro") e a resposta aparece ali
mesmo. Com a pergunta seguem o bocado de código que está aberto e o erro que
estiver à vista; nada sai da rede da sala.

1. Em cada computador com placa gráfica (Windows): `instalar-servidor-windows.bat`.
   No fim mostra o endereço dele.
2. Escrevem-se esses endereços em `oficina/servidores.txt`, um por linha.

Com vários endereços, as perguntas espalham-se por todos, e um computador
desligado é saltado. Cada computador responde a uma pergunta de cada vez:
se o da vez não começar a escrever em 4 segundos é porque está ocupado, e a
mesma pergunta vai também para o seguinte; fica-se com o primeiro que
começar. Sem endereços, o botão não aparece e o resto funciona
como sempre. Para experimentar sem mexer no ficheiro:

```bash
python3 oficina/oficina.py --servidor http://192.168.1.50:11434
```

Os computadores ajudantes só põem o modelo na memória quando chega a
primeira pergunta, que por isso demora mais. Do portátil do professor
trata-se de todos de uma vez:

```bash
python3 oficina/ajudante.py acordar     # antes da sessão: ficam prontos
python3 oficina/ajudante.py adormecer   # no fim: a placa gráfica fica livre
python3 oficina/ajudante.py ver         # só mostra como estão
```

Quando a criança pede uma mudança ("põe-no mais rápido", "corrige-me este
erro"), o ajudante explica o que vai mudar e mostra o bocado já mudado, com
as linhas diferentes a amarelo. O botão **Aplicar no meu código** põe-no no
editor, e daí segue o caminho de sempre: só fica guardado se o jogo o
aceitar, e há um **Desfazer**. Nada muda sem a criança carregar no botão.

Num **mapa** (as zonas da Bicharada à Solta, o mapa d'O Cerco) o ajudante
não escreve o mapa outra vez: um modelo pequeno engana-se a contar as letras
de cada linha, ou devolve o mapa igual. Vê o mapa com as linhas e as colunas
numeradas e responde com ordens pequenas («linhas 6 a 8, colunas 9 a 13: ~»),
que a Oficina aplica. As linhas ficam sempre com o tamanho certo, e se as
ordens não mudarem nada a Oficina di-lo. O aluno vê o mapa já mudado, com o
botão **Aplicar**, como nas outras coisas. (`INSTRUCOES_DO_MAPA`, `grelha()`
e `responder()`, no `ajudante.py`.)

O ajudante engana-se de vez em quando. As instruções que ele recebe estão no
início de `oficina/ajudante.py`.

## O que acontece ao código

- A Oficina mexe no **ficheiro verdadeiro** do jogo. O que a criança muda
  fica no `o-cerco.py` dela, e o jogo corre-se depois como sempre.
- O que se escreve vai logo para o jogo que está a correr, mas só fica no
  ficheiro quando se carrega em **Guardar alterações**. O botão aparece logo
  que há alterações, e só se pode carregar nele depois de o jogo ter corrido
  uns instantes com esse código sem rebentar: código com erros não se
  guarda. Quem sai de um bocado com alterações por guardar é avisado.
- Se o jogo parar por causa de um erro que está noutra coisa (e não no
  bocado aberto), o aviso diz em qual, com um botão para ir lá.
- **Descarregar o meu jogo** descarrega um zip (`o-cerco.zip`) com o ficheiro do
  jogo e as imagens e os sons que ele usa. **Abrir um jogo guardado** recebe
  esse zip tal como está: troca o jogo da Oficina pelo que lá vem (o que lá
  estava fica ao lado, em `o-cerco.py.anterior`) e põe as imagens e os sons
  nas pastas deles. Também abre um `.py` sozinho, como os que a Oficina
  guardava antes.
- **Um jogo guardado numa versão mais antiga** d'O Cerco ou do Mãos ao Ar! é
  trazido para a versão de agora quando se abre: fica com as novidades do
  jogo e com tudo o que a criança fez (a página diz o que era dela). Ver
  «Quando um jogo muda», mais abaixo.
- **Juntar jogos** põe no jogo o que os colegas fizeram nos deles (ver mais
  abaixo).
- **Repor o original** devolve o bocado aberto ao que era da primeira vez
  que a Oficina abriu o jogo nesse computador (cópia em `oficina/.originais/`).

## Vários a mexer no mesmo jogo («Juntar jogos»)

Cada criança mexe no jogo no seu computador. No fim, carrega em **Descarregar
o meu jogo**. Quem quer ficar com o trabalho dos outros carrega em **Juntar
jogos** e escolhe os zips deles (vários de uma vez): a Oficina põe no jogo
desse computador o que cada um fez.

O zip leva, além do jogo, o jogo de onde essa criança partiu (a pasta
`base`). É a comparar os dois que a Oficina sabe o que ela fez, coisa a
coisa: cada bicho, cada zona, cada bloco, cada função.

| O que encontra | O que faz |
|---|---|
| Uma coisa em que ninguém mexeu | Fica como estava |
| Uma coisa em que só um mexeu | Fica a dele |
| Uma coisa nova | Entra, com as imagens e os sons |
| Duas coisas novas com o mesmo nome | Uma muda de nome («Bicho novo 2») |
| Dois blocos ou duas portas novas com a mesma letra | Um muda de letra, também nas zonas dessa criança |
| Dois treinadores novos | Ficam os dois, cada um com o seu número |
| Duas zonas novas | Cabem as duas no `MUNDO` |
| A mesma zona mudada por dois, em sítios diferentes | Junta-se quadrado a quadrado |
| Dois desenhos novos com o mesmo nome de ficheiro | Um muda de nome |
| A mesma coisa mudada por dois, de maneiras diferentes | **Pergunta** qual fica, mostrando as duas |
| Uma coisa que alguém apagou | **Pergunta** antes de a apagar para todos |
| Um ataque (ou um bicho, ou um inimigo d'O Cerco) apagado num jogo e ainda usado noutro | Sai também de onde era usado, como faz o botão de apagar |

Enquanto houver perguntas por responder não muda nada. No fim diz o que
entrou e o que acertou sozinha, e o jogo como estava fica ao lado, com
`.anterior` no nome.

Usos:

- **O jogo da turma.** No computador onde ele está, juntam-se os zips de
  todos. Depois descarrega-se, e é esse zip que cada um abre (**Abrir um
  jogo guardado**) para começar a sessão seguinte.
- **Entre dois colegas.** Um junta ao seu o zip do outro.
- **Ir buscar o que há de novo.** Quem junta ao seu o zip do jogo da turma
  fica com o que os outros fizeram, sem perder o que fez.

Limites: quando dois mexeram na mesma coisa, fica uma versão inteira (não se
misturam duas versões de uma função ou de um bicho; as zonas, sim). O que
se junta sozinho (letras, nomes, números) está afinado para a Bicharada à
Solta; nos outros jogos, duas coisas novas com o mesmo nome dão uma pergunta.
O jogo de onde cada computador partiu fica em `oficina/.bases/`.

## Quando um jogo muda

Um jogo guardado leva o ficheiro inteiro do jogo, como ele era nesse dia. Se
entretanto o jogo ganhou coisas (uma torre, uma função), abrir esse zip tal e
qual deixava a criança sem elas. Por isso, ao abrir um jogo guardado, a
Oficina parte do jogo de agora e põe-lhe em cima só o que é da criança:

- uma coisa (uma ficha, uma função, uma constante) que esteja no zip tal como
  já foi no repositório, em qualquer versão, não é dela: fica a de agora;
- uma coisa que nunca foi assim no repositório é dela: fica a dela, mesmo
  que a de agora tenha novidades (o **Repor o original** mostra a nova);
- as fichas novas do jogo entram; as que ela apagou continuam apagadas.

Para saber como o jogo já foi, a Oficina traz as impressões digitais de todas
as versões, em `oficina/fabrica/*.json`. **Sempre que se muda um jogo**, com
o commit já feito:

```bash
python3 oficina/fabrica/fazer.py
```

e faz-se commit do que mudar nessa pasta (os `.json` e, nos dois jogos em
que isto está ligado, uma cópia do jogo, `.fabrica`: é por cima dela que se
põe o que a criança fez, esteja como estiver o jogo no computador dela). Se
ficar esquecido não se estraga nada: os jogos
guardados abrem-se como vieram, como antes, e o `--verificar` avisa.

Só está ligado nos jogos em que se confirmou que o código antigo das crianças
continua a funcionar no jogo novo (`ATUALIZA_JOGOS_GUARDADOS`, no ficheiro do
jogo em `oficina/jogos/`): O Cerco e o Mãos ao Ar!. Quem muda um desses jogos
tem de manter isso verdade: as regras, os acontecimentos e os desenhos
recebem sempre as mesmas coisas, e o que é novo numa ficha é opcional
(`if "chamas" in modelo`).

O mesmo ficheiro serve para o **Repor o original**: se a pasta do jogo for
trocada por uma versão mais nova e ainda ninguém lhe tiver mexido, a cópia em
`oficina/.originais/` passa a ser a nova.

## Juntar outro jogo

Cada jogo tem um ficheiro em `oficina/jogos/` (ver `o_cerco.py`) que diz:

1. `escolhas(fonte)`: as coisas que se podem escolher;
2. `regiao(fonte, escolha)`: em que linhas está o código de cada uma;
3. `criar_palco(escolha)`: o palco, que põe o jogo a mostrar só essa coisa
   e verifica se o que foi escrito faz sentido.

Se a coisa puder ter imagem, a `regiao` devolve também `"imagem"` (o nome do
PNG escrito no código), e o jogo guarda as imagens que já leu num dicionário
chamado `imagens_carregadas`, que a Oficina esvazia quando a imagem muda.

Depois junta-se o nome à lista em `oficina/jogos/__init__.py`, e uma
fotografia do jogo (480×300, PNG) em `oficina/capas/` com o mesmo nome, para
o cartão dele; sem fotografia o cartão mostra a primeira letra. O editor, o
servidor e a troca de código ao vivo (`oficina.py`, `palco.py`,
`editor.html`) são iguais para todos os jogos, e o ajudante (`ajudante.py`)
também.
