# Garrafas são de fato menores? Tamanho aparente de criadouros de *Aedes aegypti* em vídeos aéreos da base MBG

Repositório de reprodutibilidade do projeto final de **Métodos de Computação Experimental e Quantitativa (MCEQ 12576)**, PUC-Campinas, 2º semestre de 2026.

**Autores:** Gabriel Medeia de Campos e Enzo Pampana Garofalo, Engenharia de Software, PUC-Campinas.

- Artigo (versão final, v4): [`artigo_PT_v4.docx`](artigo_PT_v4.docx) (português) e [`artigo_EN_v4.docx`](artigo_EN_v4.docx) (inglês)
- Vídeo da equipe (YouTube, não listado): https://youtu.be/gsL7erAfPZ0

---

## 1. Pergunta e hipóteses

Silva Zendron et al. (CISTI 2024) obtiveram mAP@.5 de apenas 0,58 na classe *garrafa* com um YOLOv7 e atribuíram o resultado ao tamanho reduzido das garrafas nas imagens de drone, mas não mediram esse tamanho. Este estudo avalia essa explicação usando somente as anotações públicas da base MBG.

**Pergunta:** nos vídeos da base MBG usados pelos autores (02, 06, 09 e 12), as garrafas ocupam área relativa menor na imagem do que os demais objetos anotados?

Sendo η a mediana da área relativa por objeto:

- **H0:** η_garrafa = η_demais
- **H1 (unilateral):** η_garrafa < η_demais

**Tipo de estudo:** observacional. A classe do objeto não foi atribuída por sorteio, por isso não fazemos afirmações causais.

## 2. Base de dados

| Campo | Valor |
|---|---|
| Nome | Mosquito Breeding Grounds (MBG) Database, versão 1 |
| Autoria | SMT/COPPE/UFRJ (Passos et al., 2022) |
| Fonte | https://www02.smt.ufrj.br/~tvdigital/database/mosquito/ |
| Data de acesso | 18/11/2026 |
| Licença | não declarada na página da base |
| Arquivos usados | XMLs de anotação (formato CVAT) dos 13 vídeos |
| Medição original | Vídeos gravados por drone em trajetória pré-programada; anotação manual quadro a quadro no CVAT; cada objeto é uma trilha (*track*) com identificador próprio |

**Redistribuição.** Como a licença não está declarada, os XMLs **não** são versionados (`dados/` está no `.gitignore`). O script `baixar_xmls.sh` baixa da página original somente os XMLs de anotação, sem os vídeos, para `dados/brutos/`.

**Vídeos e altitudes** (altitudes de Passos et al., 2022; arquivo `altitudes.csv`):

| Vídeos | Altitude | Estrato | Resolução | Uso |
|---|---|---|---|---|
| 02, 06 | 15 e 16 m | 15–16 m | 3840 × 2160 px | **confirmatório** |
| 09 | 40 m | 40 m | 3840 × 2160 px | **confirmatório** |
| 12 | 40 m | 40 m | 4096 × 2160 px | **confirmatório** |
| 01, 05, 08 | 10 m | 10 m | 3840 × 2160 px | exploratório |
| 04 | 15 m | 15–16 m | 3840 × 2160 px | exploratório |
| 07 | 20 m | 20 m | 3840 × 2160 px | exploratório |
| 03 | 40 m | 40 m | 3840 × 2160 px | exploratório |
| 10, 11, 13 | 40 m | 40 m | 4096 × 2160 px | exploratório |

**Premissa:** a numeração dos vídeos em Silva Zendron et al. coincide com a da base.

## 3. Estrutura do repositório

```
.
├── README.md
├── requirements.txt       # versões das bibliotecas (as relatadas no artigo)
├── analise.ipynb          # notebook principal: extração, testes, post hoc, Figura 2 e tabelas
├── figura.py              # gera a Figura 1 a partir de resultados/objetos.csv
├── baixar_xmls.sh         # baixa os XMLs de anotação da MBG para dados/brutos/
├── altitudes.csv          # altitude e estrato de cada vídeo
├── analise.py             # versão anterior da análise em script (substituída pelo notebook; ver Seção 5)
├── dados/brutos/          # XMLs baixados (não versionados)
├── resultados/            # saídas usadas no artigo (ver Seção 7)
├── artigo_PT_v4.docx      # artigo final (português)
├── artigo_EN_v4.docx      # artigo final (inglês)
└── aulas/                 # material da disciplina (roteiro do trabalho e aulas)
```

## 4. Como reexecutar

Requisitos: Python 3.13 (as versões fixadas do NumPy exigem Python ≥ 3.12), e `bash` com `curl` e `tar` para baixar os dados (Linux, macOS ou, no Windows, Git Bash).

```bash
# 1. Clonar o repositório
git clone https://github.com/enzo-garofalo/area-relativa-criadouros-mbg.git
cd area-relativa-criadouros-mbg

# 2. Criar o ambiente e instalar as dependências
python3.13 -m venv .venv          # Windows: py -3.13 -m venv .venv
source .venv/bin/activate          # Windows (Git Bash): source .venv/Scripts/activate
pip install -r requirements.txt

# 3. Baixar os XMLs dos 13 vídeos para dados/brutos/ (só as anotações, não os vídeos)
bash baixar_xmls.sh

# 4. Executar o notebook do início ao fim (a partir da raiz do repositório)
jupyter nbconvert --to notebook --execute --inplace analise.ipynb

# 5. Gerar a Figura 1 (todos os 13 vídeos), em português e em inglês
python figura.py resultados/objetos.csv resultados/figura1_ampliada.png --ampliada
python figura.py resultados/objetos.csv resultados/figura1_ampliada_en.png --ampliada --en
```

O notebook também pode ser aberto no Jupyter e executado com *Run All*. Ele lê `dados/brutos/` e `altitudes.csv` e grava tudo em `resultados/`.

Versões usadas na análise do artigo (fixadas em `requirements.txt`): Python 3.13, NumPy 2.5, pandas 3.1, SciPy 1.18 e Matplotlib 3.11.

Todo sorteio (teste de permutação e bootstrap) usa a semente fixa `numpy.random.default_rng(2026)`, então os resultados são idênticos a cada execução.

## 5. O que cada arquivo de código faz

**`analise.ipynb`** (notebook principal):

1. **Extração:** lê os XMLs CVAT e gera uma linha por objeto (*track*). A área relativa de cada objeto é a **mediana**, sobre os quadros em que ele está visível, de (largura × altura da *bounding box*) / (largura × altura do quadro), em % do quadro. A normalização pela área do quadro compensa a diferença de resolução entre os vídeos. O objeto, e não o quadro, é a unidade de análise, porque o mesmo objeto aparece em dezenas de quadros seguidos. Nenhum objeto é excluído. Saída: `resultados/objetos.csv` (1.023 objetos nos 13 vídeos; 96 nos vídeos confirmatórios).
2. **Regra do protocolo** e **teste confirmatório** (Seção 6).
3. **Distribuição dos dados:** histograma, boxplot e Shapiro-Wilk no estrato testado (Figura 2).
4. **Post hoc**, executado somente se H0 for rejeitada.
5. **Análises exploratórias**, incluindo a base completa.
6. Grava o log de todos os testes em `resultados/testes.txt`.

Colunas de `objetos.csv`: `video`, `altitude_m`, `track`, `classe`, `n_frames`, `larg_px`, `alt_px`, `W`, `H`, `area_rel_pct`, `grupo` (garrafa/demais), `confirmatorio`, `estrato` (regra do protocolo, só vídeos confirmatórios) e `estrato_ampliada` (de `altitudes.csv`).

**`figura.py`**: Figura 1 do artigo. Área relativa de cada objeto por classe, em escala log, com círculos para 10–20 m, triângulos para 40 m e um traço na mediana de cada classe. Sem `--ampliada`, usa só os vídeos confirmatórios (`resultados/figura1.png`, que não entra no artigo v4); com `--en`, gera os rótulos em inglês.

**`analise.py`**: versão anterior da análise, em script (`python analise.py dados/brutos resultados`). Reproduz o teste confirmatório e a exploratória da base completa, mas não tem o histograma, o boxplot, o Shapiro-Wilk nem o post hoc. **Os números do artigo v4 vêm do notebook.**

## 6. Análise: confirmatória × exploratória

### Regra fixada no protocolo (18/11/2026, antes da análise)

- Se os vídeos a 40 m tivessem **≥ 10 garrafas**, a análise usaria só esses vídeos.
- Caso contrário, o teste seria aplicado em cada estrato de altitude, com **α = 0,025** por estrato (correção de Bonferroni).
- Teste principal: Mann-Whitney unilateral. Teste alternativo, previsto para n < 10 em algum grupo: permutação da diferença de medianas (10.000 permutações).

### Aplicação da regra

Os vídeos 09 e 12 (40 m) não contêm garrafas, então a análise foi estratificada. O estrato de 40 m não admite o teste, e o de 15–16 m tem 8 garrafas (< 10), o que aciona o teste de permutação. Foi feito **um único teste confirmatório**. O Mann-Whitney unilateral também é relatado e é concordante.

**Tamanho de efeito relatado no artigo:** A de Vargha-Delaney, A = U / (n1 · n2). O `testes.txt` também imprime o delta de Cliff e os ICs de 95% por bootstrap (10.000 reamostragens).

### Complementos ao teste (fora do protocolo)

- Histograma, boxplot e teste de Shapiro-Wilk no estrato de 15–16 m (Figura 2).
- **Post hoc**, executado só se H0 for rejeitada: garrafa contra cada classe do grupo *demais* com ao menos 3 objetos, Mann-Whitney unilateral por par, p-valores ajustados por Holm, α = 0,025.

### Análises exploratórias (fora do protocolo, sem decisão sobre H0)

Aparecem em `resultados/testes.txt` sob o rótulo `EXPLORATORIA`:

- tamanho aproximado da garrafa em pixels nas resoluções usadas por Silva Zendron et al.;
- **base completa (13 vídeos):** comparação garrafa × demais em cada estrato de `altitudes.csv` (10, 15–16, 20 e 40 m), com post hoc e boxplot por estrato (`resultados/boxplot_ampliada.png`);
- Kruskal-Wallis entre as classes com ao menos 3 objetos, nos vídeos confirmatórios e na base completa (não relatado no artigo).

## 7. Correspondência com o artigo e resultados esperados

| Saída | No artigo |
|---|---|
| `resultados/tabela1.csv` | Tabela 1 |
| `resultados/figura1_ampliada.png` (`_en` no artigo em inglês) | Figura 1 |
| `resultados/figura2.png` (`_en` no artigo em inglês) | Figura 2 (histograma e boxplot) |
| `resultados/testes.txt` | Seção 4 (distribuição, teste confirmatório, post hoc e exploratória) |
| `resultados/posthoc.csv` | Seção 4, parágrafo "Post hoc" |
| `resultados/posthoc_ampliada.csv`, `resultados/tabela1_ampliada.csv` | Seção 4, parágrafo "Análise exploratória" |
| `resultados/objetos.csv` | dados limpos (um objeto por linha) |
| `resultados/boxplot_ampliada.png` | apenas no notebook (não entra no artigo) |

Depois de executar o notebook, você deve obter estes valores:

**Confirmatório (vídeos 02, 06, 09 e 12; estrato de 15–16 m)**

| Resultado | Valor |
|---|---|
| Objetos analisados (4 vídeos) | 96 |
| Garrafas: n, mediana (IIQ) | 8; 0,017% (0,013–0,030) |
| Demais: n, mediana (IIQ) | 27; 0,127% (0,094–0,180) |
| Diferença de medianas (IC 95% bootstrap) | −0,110 p.p. [−0,140; −0,080] |
| Permutação unilateral | p < 0,001 |
| Mann-Whitney unilateral | U = 6; p < 0,001 |
| A de Vargha-Delaney | 0,03 |
| Shapiro-Wilk, garrafas | W = 0,83; p = 0,059 |
| Shapiro-Wilk, demais | W = 0,29; p < 0,001 |

**Post hoc (estrato de 15–16 m; caixa d'água, com n = 1, fica de fora)**

| Garrafa × | n da classe | U | p ajustado (Holm) |
|---|---|---|---|
| pneu | 12 | 0 | < 0,001 |
| piscina | 6 | 0 | < 0,001 |
| balde | 8 | 6 | 0,002 |

**Exploratório (base completa, 13 vídeos, 1.023 objetos):** a mediana das garrafas fica abaixo da dos demais em todos os estratos (10, 15–16, 20 e 40 m; A entre 0,005 e 0,046). A 40 m, o post hoc indica garrafa menor que caixa d'água, piscina e pneu, mas não que balde (p ajustado = 0,044).

## 8. Limitações principais

- Há apenas 8 garrafas no teste confirmatório, e 7 delas vêm do vídeo 02, então o grupo garrafa se confunde com a cena desse vídeo.
- A *bounding box* mede o retângulo anotado, não o objeto em si, e a área relativa não equivale à área vista pela rede após o redimensionamento.
- Os resultados confirmatórios valem apenas para os quatro vídeos analisados; a base completa foi examinada só de forma exploratória, e a MBG-V2 não foi analisada.

A discussão completa está na Seção 5 do artigo.

## 9. Uso de Inteligência Artificial

O Claude (Anthropic) foi utilizado para discutir o protocolo, gerar os scripts e o notebook de extração, análise e figuras, e redigir uma versão preliminar do texto. Todos os números foram produzidos pela execução deste código e conferidos pela equipe.

## 10. Referências

- Holm, S. 1979. A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics* 6(2), 65–70.
- Passos, W. L. et al. 2022. Automatic detection of *Aedes aegypti* breeding grounds based on deep networks with spatio-temporal consistency. *Computers, Environment and Urban Systems* 93, 101754.
- Shapiro, S. S.; Wilk, M. B. 1965. An analysis of variance test for normality (complete samples). *Biometrika* 52(3–4), 591–611. https://doi.org/10.1093/biomet/52.3-4.591
- Silva Zendron, L. A. et al. 2026. Innovative mosquito breeding site detection: leveraging YOLOv7 with transformer technology. In *CISTI 2024*, LNNS, Springer, 123–133. https://doi.org/10.1007/978-3-032-12888-1_12
- Vargha, A.; Delaney, H. D. 2000. A critique and improvement of the CL common language effect size statistics of McGraw and Wong. *Journal of Educational and Behavioral Statistics* 25(2), 101–132. https://doi.org/10.3102/10769986025002101
- SMT/COPPE/UFRJ. Mosquito Breeding Grounds (MBG) Database. https://www02.smt.ufrj.br/~tvdigital/database/mosquito/. Acesso em: 18 nov. 2026.
