# Relatório: atualização dos artigos (v2)

**Entregáveis:** `artigo_PT_v2.docx` e `artigo_EN_v2.docx`. Os originais não foram alterados.

**Decisão aplicada:** a análise confirmatória continua restrita aos 4 vídeos do protocolo (02, 06, 09, 12). Os 13 vídeos da MBG v1 entram como análise **exploratória**.

## 1. Regra do protocolo (passo 4)

Nos 4 vídeos do protocolo não há nenhuma garrafa a 40 m. A regra leva, portanto, ao mesmo caminho do texto atual: análise estratificada com α = 0,025 e, no estrato de 15–16 m, permutação (n = 8 < 10). A aplicação da regra, o teste confirmatório e a conclusão sobre H0 **não mudam**.

**Por que a regra não foi reaplicada à base completa:** na base completa, o estrato de 40 m tem exatamente 10 garrafas (vídeos 10, 11 e 13). Aplicada a ela, a regra levaria a "só 40 m, Mann-Whitney". Isso exigiria trocar, depois de ver os dados, a amostra fixada no pré-registro. Por decisão dos autores, a base completa fica como análise exploratória.

## 2. Valores confirmatórios: todos reproduzidos, nenhum mudou

| Valor no artigo | Saída do script | Fonte |
|---|---|---|
| n = 96; 8 × 27 garrafas/demais | 96; 8 × 27 | `testes.txt`, CONFIRMATÓRIA |
| Medianas 0,017% / 0,127% | 0,0168 / 0,1267 | `tabela1.csv` |
| IIQ 0,013–0,030 / 0,094–0,180 | 0,01350–0,02966 / 0,0938–0,1798 | quantis de `objetos.csv` |
| Dif. −0,110 p.p. | −0,1098 [−0,1399; −0,0797] | `testes.txt` |
| Permutação p < 0,001 | 0,00010 | `testes.txt` |
| U = 6; p < 0,001 | U = 6; p = 0,000001 | `testes.txt` |
| A = 0,03 | 0,028 | `testes.txt` (linha nova) |
| g1 = 0,87 / 4,78 | 0,87 / 4,78 | `testes.txt` (linha nova) |
| Tabela 1 (todas as células) | idêntica | `tabela1.csv` (arquivo novo) |
| Garrafa: 32 × 46 px; 13 × 18; 5 × 14 | 31,5 × 46,0; 12,6 × 18,4; 5,2 × 13,6 | `testes.txt` |
| Kruskal-Wallis | não aparece no artigo | — |

Observação: o README diz "0,014" para o limite inferior do IIQ das garrafas. O valor real é 0,01350, que arredonda para **0,013**. O artigo está certo e o README está errado.

## 3. Valores novos (exploratória, 13 vídeos)

Fontes: `resultados/testes.txt`, seção BASE AMPLIADA, e `resultados/tabela1_ampliada.csv`.

| Valor | Origem |
|---|---|
| 13 vídeos; 1.023 objetos | crosstab "All" |
| 62 garrafas em 10 vídeos | "Garrafas por vídeo" |
| Estratos 10, 15–16, 20 e 40 m | `altitudes.csv` (Tabela I de Passos et al., conferida no PDF do arXiv v4) |
| A entre 0,005 e 0,046 | A por estrato: 0,005 / 0,021 / 0,029 / 0,046 |
| A 40 m: 714 caixas d'água em 871 demais | `tabela1_ampliada.csv` |
| A 40 m: pneu 0,022%, balde 0,022%, garrafa 0,018% | `tabela1_ampliada.csv` (0,0223 / 0,0222 / 0,0176) |

## 4. Frases alteradas, antes e depois (PT; o EN recebeu as mesmas mudanças)

| Seção | Antes | Depois |
|---|---|---|
| Resumo | "…autores; entretanto, 7 das 8 garrafas provêm de um único vídeo, o que limita a generalização." | "…autores. Em análise exploratória dos 13 vídeos da base (62 garrafas em 10 vídeos), as garrafas foram menores que os demais objetos em todas as faixas de altitude." |
| 3, Base de dados | "…4096 × 2160 px no vídeo 12." | + "Na análise exploratória, empregaram-se também os outros nove vídeos da base (10 a 40 m [4])." |
| 4, Aplicação da regra | "A Tabela 1 e a Figura 1 sintetizam os 96 objetos analisados." | "A Tabela 1 sintetiza os 96 objetos analisados; a Figura 1, os 1.023 objetos dos 13 vídeos da base." |
| Legenda da Fig. 1 | "…por classe, em escala logarítmica. Círculos: 15–16 m;…" | "…por classe, nos 13 vídeos da base, em escala logarítmica. Círculos: 10–20 m;…" |
| 4, Teste confirmatório | "A dispersão dos dados de cada classe é apresentada na Figura 1." | *(removida: a figura agora mostra a base completa)* |
| 4, Análise exploratória | *(fim do parágrafo)* | + "Na base completa (13 vídeos; 1.023 objetos), a mediana das garrafas foi inferior à dos demais objetos em todos os estratos (10, 15–16, 20 e 40 m; A entre 0,005 e 0,046). A 40 m, porém, a diferença decorre sobretudo das caixas d’água (714 dos 871 demais objetos): pneus e baldes (ambos 0,022%) têm área próxima à das garrafas (0,018%)." |
| 5, Validade interna | "…atuam como variável de confusão;" | "…atuam como variável de confusão (na base completa, as 62 garrafas distribuem-se por 10 vídeos);" |
| 5, Validade externa | "os resultados não se estendem à base completa nem à MBG-V2." | "os resultados confirmatórios não se estendem à base completa, examinada apenas de forma exploratória, nem à MBG-V2." |
| 6, Conclusão | "…(A = 0,03)." | + "Na base completa, examinada de forma exploratória, o padrão repetiu-se em todas as faixas de altitude." |
| 6, Trabalhos futuros | "(i) replicar a análise nos 13 vídeos da MBG e na MBG-V2;" | "(i) testar de forma confirmatória, na MBG-V2, o padrão observado nos 13 vídeos da MBG;" |

A frase "7 das 8 garrafas" foi mantida em 4 (Análise exploratória) e em 5 (Validade interna), porque continua verdadeira para a amostra confirmatória e para os vídeos de [7].

**Tabela 1:** não mudou. Ela continua descrevendo a amostra confirmatória, e todas as células foram conferidas contra `tabela1.csv`.

**Figura 1:** `word/media/image1.png` foi substituída mantendo o mesmo nome, o mesmo rId13 e o mesmo cx/cy. A nova imagem tem 1020 × 750 px, igual à antiga, então a proporção não mudou. O PT usa `figura1_ampliada.png` e o EN usa `figura1_ampliada_en.png`, com rótulos em inglês (opção `--en` nova no `figura.py`).

## 5. Validações

| Verificação | Resultado |
|---|---|
| Partes do .docx alteradas | só `word/document.xml` e `word/media/image1.png` (sha256, PT e EN) |
| styles, settings, numbering, theme, header, footer | byte a byte idênticos |
| `document.xml` fora do texto de `<w:t>` | idêntico ao original: nenhum rPr, pPr, sectPr ou tblPr mudou |
| XML bem formado / integridade do zip | ok / ok |
| Sobra de trechos antigos (grep) | nenhuma |
| Números PT × EN | mesmo conjunto (vírgula no PT, ponto no EN) |
| Tamanho do texto | PT +746 caracteres (14.165 → 14.911, +5%); EN +766 |
| **Nº de páginas / PDF / render visual** | **não feito**: o LibreOffice não está instalado (opção escolhida) |

## 6. Pontos que dependem de vocês

1. **Páginas.** Pelo `docProps/app.xml`, o original tem 3 páginas, e o limite é 4. Com +5% de texto, a tendência é continuar dentro do limite, mas abram o `artigo_PT_v2.docx` no Word e confirmem, junto com a página da figura e da tabela. Se passar, há dois cortes possíveis: a segunda frase nova do Resumo e a frase nova da Conclusão. As duas repetem o que já está na Seção 4.
2. **Ponto a 40 m.** Contra pneus e baldes, as garrafas a 40 m não são claramente menores. A frase nova da exploratória diz isso. Vale considerar se a Discussão deve explorar esse resultado.
3. **Licença.** O campo "[preencher conforme a página da base]" continua igual. A página da MBG não informa licença; sugiro escrever "não informada na página da base, acesso em 18/11/2026".
4. **README** está desatualizado: estrutura de scripts, IIQ 0,014 e ausência da análise ampliada.
