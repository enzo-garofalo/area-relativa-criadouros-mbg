# Roteiro do vídeo: "As garrafas são de fato menores?"

MCEQ 12576, PUC-Campinas, 2026. Gabriel Medeia de Campos e Enzo Pampana Garofalo.

**Divisão da fala: Enzo ~60% (cerca de 5:30 a 5:45) e Gabriel ~40% (cerca de 3:45 a 3:50).** São ~1.300 palavras faladas a ~140 palavras/min, o que dá cerca de 9:30 no total. Os 30 s restantes até 10:00 ficam de folga para transições. Tudo o que passar de 10:00 não é avaliado (R11).

Os blocos seguem o roteiro sugerido pelo professor (Seção 7 das orientações). O Bloco 3 está dividido em duas partes: o Gabriel apresenta o resultado confirmatório e o Enzo, as análises exploratórias. Cada membro diz o próprio nome na primeira vez que fala, para que a parte de cada um fique identificada.

| # | Bloco | Quem | Início | Duração |
|---|---|---|---|---|
| 1 | Problema e pergunta | Gabriel | 0:00 | ~1:10 |
| 2 | Base e método | Enzo | 1:10 | ~2:35 |
| 3a | Resultado confirmatório | Gabriel | 3:45 | ~2:00 |
| 3b | Análises exploratórias | Enzo | 5:45 | ~1:05 |
| 4 | Ameaças à validade | Enzo | 6:50 | ~1:35 |
| 5a | Conclusão (resposta à pergunta) | Gabriel | 8:25 | ~0:25 |
| 5b | Próximos passos e encerramento | Enzo | 8:50 | ~0:30 |
| | Folga | | 9:20 | ~0:40 |
| | **Total Enzo** | | | **~5:30 a 5:45** |
| | **Total Gabriel** | | | **~3:45 a 3:50** |

---

## Bloco 1: Problema e pergunta (Gabriel, ~1:10)

**Na tela:** slide de título (título, nomes, disciplina) → slide "mAP geral 0,884 × garrafa 0,58" → slide com H0 e H1.

> Olá! Eu sou o Gabriel Medeia de Campos e, junto com o Enzo Pampana Garofalo, vou apresentar nosso projeto final de Métodos de Computação Experimental e Quantitativa: "As garrafas são de fato menores?".
>
> O contexto é a dengue. Já existem sistemas que usam drones com visão computacional para achar criadouros do *Aedes aegypti*, como pneus, caixas d'água, baldes e garrafas, em vídeos aéreos. Um trabalho recente, de Silva Zendron e colegas, usou um YOLOv7 com Transformer e chegou a um mAP de 0,88 no geral. Na classe garrafa, porém, o desempenho caiu para 0,58. Os autores explicaram que as garrafas são pequenas demais na imagem, mas não mediram esse tamanho.
>
> A nossa pergunta, então, é: nos vídeos que eles usaram, as garrafas ocupam mesmo uma área menor da imagem do que os outros objetos?
> A hipótese nula diz que a mediana da área relativa das garrafas é igual à dos demais objetos. A alternativa, unilateral, diz que ela é menor.

---

## Bloco 2: Base e método (Enzo, ~2:35)

**Na tela:** slide da base (tabela dos vídeos 02, 06, 09 e 12 com altitude e resolução) → desenho da medida (caixa dentro do quadro, fórmula) → slide da regra do protocolo → print rápido do repositório.

> Eu sou o Enzo e vou explicar de onde vêm os dados e como fizemos a medição.
>
> Usamos a Mosquito Breeding Grounds, ou MBG, versão 1, uma base pública do SMT/COPPE da UFRJ. São 13 vídeos gravados por drone em trajetória pré-programada, e cada objeto foi anotado à mão, quadro a quadro, na ferramenta CVAT. Não processamos as imagens. Usamos só os arquivos XML de anotação, que trazem a caixa delimitadora de cada objeto em cada quadro.
>
> Na análise confirmatória, usamos os mesmos quatro vídeos do artigo original: o 02 e o 06, gravados a 15 e 16 metros, e o 09 e o 12, a 40 metros. Aqui assumimos uma premissa: a de que a numeração dos vídeos no artigo coincide com a da base.
>
> A medida é a área relativa, ou seja, largura vezes altura da caixa, dividida pela área do quadro, em porcentagem. Dividir pelo quadro compensa a diferença de resolução entre os vídeos. Como o mesmo objeto aparece em dezenas de quadros seguidos, a unidade de análise é o objeto, e não o quadro. Para cada objeto, pegamos a mediana da área ao longo dos quadros. Se contássemos cada quadro, o n ficaria inflado artificialmente. No total são 96 objetos, e nenhum foi excluído.
>
> É um estudo observacional. Ninguém sorteou qual objeto seria garrafa, e por isso não fazemos afirmações causais. O desenho tem dois grupos independentes, garrafa e demais objetos. A altitude entra como variável de controle, porque um mesmo objeto filmado a 40 metros parece menor do que a 15.
>
> Antes de olhar os dados, registramos um protocolo com uma regra. Se houvesse pelo menos 10 garrafas a 40 metros, analisaríamos só essa altitude. Se não houvesse, faríamos um teste por faixa de altitude, com alfa de 0,025, aplicando a correção de Bonferroni. Como áreas costumam ter distribuição assimétrica, escolhemos testes não paramétricos. O principal é o Mann-Whitney unilateral. Se algum grupo tivesse menos de 10 objetos, usaríamos o teste de permutação da diferença de medianas. O tamanho de efeito é o A de Vargha-Delaney. Tudo foi feito em Python, com semente fixa, e o repositório reproduz cada número do artigo.

---

## Bloco 3a: Resultado confirmatório (Gabriel, ~2:00)

**Na tela:** slide "regra aplicada" (0 garrafas a 40 m; 8 × 27 a 15–16 m), com o selo **CONFIRMATÓRIA** → slide com os números (medianas, IC, p, A) → `resultados/figura1.png` (4 vídeos) → slide dos pixels (32×46 → 13×18 → 5×14).

> Voltando com o Gabriel, agora para os resultados.
>
> Primeiro, a aplicação da regra. Os vídeos de 40 metros não têm nenhuma garrafa. Por isso a análise foi estratificada: a 40 metros não dá para fazer o teste, e a 15 e 16 metros temos 8 garrafas contra 27 outros objetos. Como 8 é menos que 10, o protocolo manda usar o teste de permutação. Fizemos um único teste confirmatório.
>
> Nesse estrato, a garrafa típica ocupa 0,017% do quadro, e os demais objetos, 0,127%. Ou seja, a garrafa tem cerca de um sétimo da área dos outros objetos. A diferença de medianas é de menos 0,11 ponto percentual, com intervalo de confiança de 95% entre menos 0,14 e menos 0,08, todo ele abaixo de zero. O teste de permutação deu p menor que 0,001, abaixo do alfa de 0,025, e por isso rejeitamos H0. O Mann-Whitney concorda, com U igual a 6.
>
> Mais do que o p-valor, o que importa é o tamanho do efeito. O A de Vargha-Delaney foi de 0,03. Isso quer dizer que, se sortearmos uma garrafa e um outro objeto, a garrafa será maior em só 3% das vezes. Sem diferença nenhuma, seriam 50%.
>
> *(Figura 1, 4 vídeos.)* Na figura, cada ponto é um objeto, e o eixo da área relativa está em escala logarítmica. As garrafas ficam concentradas à esquerda.
>
> E o que isso significa para quem projeta o sistema? No quadro original, a garrafa típica tem uns 32 por 46 pixels. Mas a rede não vê o quadro original, porque os autores redimensionaram as imagens. Em 1536 por 864, a garrafa fica com uns 13 por 18 pixels. Em 640 por 640, supondo que a imagem foi esticada, fica com uns 5 por 14. Nos dois casos, são menos de 20 pixels de lado. Ou seja, a resolução de entrada e a altitude de voo são parâmetros de projeto, tanto quanto a arquitetura da rede.

---

## Bloco 3b: Análises exploratórias (Enzo, ~1:05)

**Na tela:** slide com o selo **EXPLORATÓRIA** (pneus e baldes a 40 m × garrafas a 15 m; mAP ≥ 0,91) → `resultados/figura1_ampliada.png` (13 vídeos).

> Aqui é o Enzo de novo. Além do teste confirmatório, fizemos duas análises exploratórias. Elas ficaram fora do protocolo e, por isso, não servem para decidir sobre H0.
>
> A primeira: a 40 metros, pneus e baldes têm área parecida com a das garrafas a 15 metros, perto de 0,02%, e mesmo assim o detector teve mAP de pelo menos 0,91 neles. Então o tamanho, sozinho, talvez não explique tudo.
>
> A segunda: *(figura ampliada)* olhamos os 13 vídeos da base, com 1.023 objetos e 62 garrafas espalhadas em 10 vídeos. Em todas as faixas de altitude, a garrafa foi menor. Só que, a 40 metros, essa diferença vem principalmente das caixas d'água, que são 714 dos 871 objetos. Pneus e baldes ficam em 0,022%, quase igual às garrafas, com 0,018%.

---

## Bloco 4: Ameaças à validade (Enzo, ~1:35)

**Na tela:** um slide com os quatro tipos de ameaça, cada um numa linha curta. Destaque para "7 de 8 garrafas no vídeo 02".

> Isso nos leva ao que este estudo **não** permite concluir.
>
> **Validade de conclusão:** temos só 8 garrafas, o que dá pouco poder estatístico. Por isso usamos o teste de permutação e apresentamos tamanho de efeito e intervalo de confiança, e não só o p-valor.
>
> **Validade interna**, que é a ameaça mais séria: 7 das 8 garrafas vêm do vídeo 02. Assim, o grupo garrafa se confunde com a cena desse vídeo, com o terreno e as condições de captura. Não dá para separar "ser garrafa" de "estar no vídeo 02". Na base completa, as garrafas se espalham por 10 vídeos e o padrão se manteve, o que ajuda, mas essa análise é exploratória.
>
> **Validade de construção:** a caixa mede o retângulo anotado, não a garrafa em si. Uma garrafa na diagonal gera uma caixa maior. Além disso, área relativa não é o que a rede vê depois do redimensionamento, e o artigo original não diz qual resolução gerou o 0,58.
>
> **Validade externa:** são quatro vídeos, todos do Rio de Janeiro, alguns com objetos posicionados à mão. O resultado confirmatório vale para esses vídeos, e não para a base inteira nem para a MBG-V2.
>
> E o limite principal: mostramos que as garrafas são menores, mas não mostramos que o tamanho é o que faz o detector errar.

---

## Bloco 5: Conclusão e próximos passos (Gabriel → Enzo, ~0:55)

**Na tela:** slide "Resposta" (1/7 da área; menor em 97% dos pares) → slide "Próximos passos" → slide final com o link do repositório.

### 5a (Gabriel, ~0:25)
> Respondendo à pergunta: sim. Nos vídeos usados por Silva Zendron, a 15 e 16 metros, a garrafa ocupa cerca de um sétimo da área dos outros objetos e é menor em 97% das comparações. A explicação dos autores é compatível com os dados. Mas ser compatível não significa estar comprovada, porque não medimos o detector.

### 5b (Enzo, ~0:30)
> Por isso, os próximos passos são três. Primeiro, testar de forma confirmatória, na MBG-V2, o padrão que vimos nos 13 vídeos. Segundo, relacionar o tamanho de cada objeto ao acerto do detector, usando predições públicas. Terceiro, controlar o número de exemplos de treinamento por classe, já que ter poucas garrafas também pode explicar o 0,58.
> O artigo, o código e as instruções para reproduzir tudo estão no repositório, com o link na descrição. Obrigado!

---

## Números de bolso (para não errar na fala nem na arguição)

| O quê | Valor | Fonte |
|---|---|---|
| Objetos (confirmatória) | 96 (4 vídeos) | `testes.txt` |
| Garrafas × demais, 15–16 m | 8 × 27 | `testes.txt` |
| Mediana garrafa / demais | 0,017% / 0,127% | `tabela1.csv` |
| IIQ garrafa / demais | 0,013–0,030 / 0,094–0,180 | artigo v3 (o README diz 0,014, mas está errado) |
| Diferença de medianas | −0,110 p.p.; IC 95% [−0,140; −0,080] | `testes.txt` |
| Permutação unilateral | p = 0,0001 (< 0,001) | `testes.txt` |
| Mann-Whitney | U = 6; p < 0,001 | `testes.txt` |
| A de Vargha-Delaney | 0,03 (= 6 / 216 pares) | `testes.txt` |
| Assimetria g1 | 0,87 garrafa; 4,78 demais | `testes.txt` |
| Garrafa em pixels | 32×46 → 13×18 (1536×864) → 5×14 (640×640, esticada) | `testes.txt` |
| Base completa (exploratória) | 13 vídeos, 1.023 objetos, 62 garrafas em 10 vídeos | `testes.txt` |
| A por estrato (exploratória) | 10 m: 0,005; 15–16 m: 0,021; 20 m: 0,029; 40 m: 0,046 | `testes.txt` |
| 40 m, base completa | garrafa 0,018%; pneu e balde 0,022%; 714 de 871 "demais" são caixas d'água | `tabela1_ampliada.csv` |

**Perguntas prováveis na arguição** (os dois precisam saber responder todas, não só as do próprio bloco):
- *Por que o objeto, e não o quadro, como unidade?* Porque o mesmo objeto aparece em dezenas de quadros, que não são observações independentes (pseudorreplicação).
- *Por que permutação, e não Mann-Whitney?* Porque o protocolo previa permutação se algum grupo tivesse n < 10, e as garrafas eram 8. O Mann-Whitney aparece como resultado concordante.
- *Por que α = 0,025?* Porque eram dois estratos de altitude, com correção de Bonferroni (0,05 / 2).
- *Por que a base completa não virou confirmatória?* Porque, nela, a regra levaria a outra amostra (há 10 garrafas a 40 m). Trocar a amostra depois de ver os dados violaria o pré-registro.
- *Isso prova que o tamanho causa o erro do detector?* Não. O estudo é observacional e não mede o acerto do detector.

---

## Checklist de gravação e entrega

- [ ] Cronometrar um ensaio completo, medindo o tempo de cada um. Se o total passar de 9:40, cortar primeiro a primeira análise exploratória do Bloco 3b (pneus e baldes a 40 m). Isso tira ~20 s do Enzo.
- [ ] Cada membro diz o próprio nome na primeira vez que fala.
- [ ] Na figura, apontar com o cursor onde estão as garrafas e mostrar que o eixo está em escala log.
- [ ] Marcar visualmente (selo ou título do slide) o que é **CONFIRMATÓRIO** e o que é **EXPLORATÓRIO**.
- [ ] Publicar no YouTube como **não listado** (não "privado").
- [ ] Conferir a duração na página do YouTube (≤ 10:00).
- [ ] Colocar o link no artigo, no lugar de "[link do vídeo]" (Resumo) e "[link do YouTube]" (Disponibilidade), e também no README.
- [ ] Abrir o link do artigo numa janela anônima e confirmar que o vídeo toca.
- [ ] Não apagar nem alterar o vídeo até a publicação das notas.
