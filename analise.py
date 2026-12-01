"""Analise confirmatoria conforme protocolo (18/11/2026) + exploratoria da base ampliada.

Uso: python analise.py <pasta_xml> <pasta_saida> [altitudes.csv]

- CONFIRMATORIA: somente os videos de VIDEOS_CONFIRMATORIOS (fixados no protocolo).
  Os outros XMLs da pasta nao alteram nenhum numero desta parte.
- EXPLORATORIA (base ampliada): todos os XMLs da pasta. So roda se houver videos
  alem dos confirmatorios. Fora do protocolo: nao ha decisao sobre H0.

altitudes.csv (padrao: ao lado deste script) tem uma linha por video, com as colunas
video, altitude_m e estrato. O estrato e usado so na analise ampliada.
"""
import sys, os, xml.etree.ElementTree as ET
import numpy as np, pandas as pd
from scipy import stats

VIDEOS_CONFIRMATORIOS = ['video02', 'video06', 'video09', 'video12']  # protocolo 18/11/2026
SEED, NBOOT, NPERM, N_MIN = 2026, 10_000, 10_000, 10
src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
alt_csv = sys.argv[3] if len(sys.argv) > 3 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'altitudes.csv')

alt = pd.read_csv(alt_csv, dtype={'video': str})
if alt.video.duplicated().any():
    sys.exit(f'ERRO: video repetido em {alt_csv}: {sorted(alt.video[alt.video.duplicated()])}')
alt = alt.set_index('video')

xmls = sorted(f for f in os.listdir(src) if f.endswith('.xml'))
vids = [f[:-4] for f in xmls]
sem_alt = [v for v in vids if v not in alt.index]
if sem_alt:
    sys.exit(f'ERRO: sem altitude em {alt_csv} para: {sem_alt}. Acrescente (Passos et al., Tabela I).')
faltando = [v for v in VIDEOS_CONFIRMATORIOS if v not in vids]
if faltando:
    sys.exit(f'ERRO: faltam os XMLs confirmatorios {faltando} em {src}.')

rows = []
for f, vid in zip(xmls, vids):
    r = ET.parse(os.path.join(src, f)).getroot()
    W = int(r.find('.//original_size/width').text); H = int(r.find('.//original_size/height').text)
    for t in r.findall('track'):
        b = [x for x in t.findall('box') if x.get('outside') == '0']
        if not b: continue
        w = np.array([float(x.get('xbr')) - float(x.get('xtl')) for x in b])
        h = np.array([float(x.get('ybr')) - float(x.get('ytl')) for x in b])
        rows.append(dict(video=vid, altitude_m=int(alt.at[vid, 'altitude_m']), track=int(t.get('id')), classe=t.get('label'),
                         n_frames=len(b), larg_px=np.median(w), alt_px=np.median(h), W=W, H=H,
                         area_rel_pct=100 * np.median(w * h) / (W * H)))
df = pd.DataFrame(rows); df['grupo'] = np.where(df.classe == 'bottle', 'garrafa', 'demais')
df['confirmatorio'] = df.video.isin(VIDEOS_CONFIRMATORIOS)
# estrato = regra do protocolo (so para os videos confirmatorios); estrato_ampliada = altitudes.csv
df['estrato'] = np.where(df.confirmatorio, np.where(df.altitude_m >= 40, '40 m', '15-16 m'), '')
df['estrato_ampliada'] = df.video.map(alt.estrato)
df.to_csv(os.path.join(out, 'objetos.csv'), index=False)


def cliff(a, b):
    d = np.sign(a[:, None] - b[None, :]); return d.mean()


def comparar(a, b, rng):
    """Permutacao da dif. de medianas, Mann-Whitney unilateral e delta de Cliff com IC bootstrap."""
    obs = np.median(a) - np.median(b)
    alln = np.concatenate([a, b]); cnt = 0
    for _ in range(NPERM):
        p = rng.permutation(alln); cnt += (np.median(p[:len(a)]) - np.median(p[len(a):])) <= obs
    u = stats.mannwhitneyu(a, b, alternative='less')
    bd, bm = [], []
    for _ in range(NBOOT):
        ra, rb = rng.choice(a, len(a)), rng.choice(b, len(b)); bd.append(cliff(ra, rb)); bm.append(np.median(ra) - np.median(rb))
    return {'obs': obs, 'p_perm': (cnt + 1) / (NPERM + 1), 'u': u, 'd': cliff(a, b), 'bd': bd, 'bm': bm}


def imprimir(r):
    print(f'   Dif. medianas (garrafa - demais) = {r["obs"]:.4f} p.p.; IC95% bootstrap [{np.percentile(r["bm"],2.5):.4f}; {np.percentile(r["bm"],97.5):.4f}]')
    print(f'   Permutacao unilateral: p = {r["p_perm"]:.5f}')
    print(f'   Mann-Whitney unilateral: U = {r["u"].statistic:.0f}, p = {r["u"].pvalue:.6f}')
    print(f'   Delta de Cliff = {r["d"]:.3f}; IC95% bootstrap [{np.percentile(r["bd"],2.5):.4f}; {np.percentile(r["bd"],97.5):.4f}]')


def vargha_g1(a, b, u):
    print(f'   A de Vargha-Delaney = U/(n1*n2) = {u.statistic / (len(a) * len(b)):.3f}')
    print(f'   Assimetria g1: garrafa = {stats.skew(a):.2f}; demais = {stats.skew(b):.2f}')


nomes_pt = {'bottle': 'garrafa', 'bucket': 'balde', 'pool': 'piscina', 'tire': 'pneu',
            'watertank': "caixa d'agua", 'puddle': 'poca'}


def tabela(d, col, nome):
    """n e mediana da area relativa por classe x estrato, mais a linha 'demais (total)'."""
    t = d.groupby(['classe', col]).area_rel_pct.agg(n='size', mediana='median').unstack(col)
    tot = d[d.grupo == 'demais'].groupby(col).area_rel_pct.agg(n='size', mediana='median')
    t.loc['demais (total)'] = tot.unstack()
    ordem = d.groupby(col).altitude_m.min().sort_values().index
    t = t[[(m, e) for e in ordem for m in ('n', 'mediana')]]
    t.columns = [f'{m} {e}' for m, e in t.columns]
    t.index = [nomes_pt.get(c, c) for c in t.index]
    t[[c for c in t.columns if c.startswith('n ')]] = t[[c for c in t.columns if c.startswith('n ')]].astype('Int64')
    t.to_csv(os.path.join(out, nome), float_format='%.4f')
    print(f'\n== {nome} (n e mediana da area relativa, % do quadro):'); print(t.round(3).to_string())


def kruskal(d):
    ok = d.classe.value_counts(); ok = ok[ok >= 3].index
    kw = stats.kruskal(*[d[d.classe == c].area_rel_pct for c in ok]); print(f'   classes={list(ok)}, H = {kw.statistic:.2f}, p = {kw.pvalue:.2e}')
    print(d.groupby('classe').area_rel_pct.median().sort_values().round(4))


# ======================= CONFIRMATORIA (somente videos do protocolo) =======================
dc = df[df.confirmatorio]
print('##### CONFIRMATORIA - videos:', ', '.join(VIDEOS_CONFIRMATORIOS))
print('== Objetos por video e classe'); print(pd.crosstab(dc.video, dc.classe, margins=True))
print('\n== Tracks curtos (< 10 frames):', (dc.n_frames < 10).sum())

g40 = ((dc.estrato == '40 m') & (dc.grupo == 'garrafa')).sum()
print(f'\n== Regra da altitude: garrafas a 40 m = {g40} (N minimo = {N_MIN})')
estratos = ['40 m'] if g40 >= N_MIN else ['15-16 m', '40 m']
alpha = 0.05 if g40 >= N_MIN else 0.025
print('   -> analise:', 'so 40 m' if g40 >= N_MIN else 'estratificada, alfa = 0,025 por estrato')

rng = np.random.default_rng(SEED)
for e in estratos:
    s = dc[dc.estrato == e]; a = s[s.grupo == 'garrafa'].area_rel_pct.values; b = s[s.grupo == 'demais'].area_rel_pct.values
    print(f'\n===== Estrato {e}: garrafa n={len(a)}, demais n={len(b)}')
    if len(a) == 0: print('   Sem garrafas: teste nao aplicavel.'); continue
    print(s.groupby('grupo').area_rel_pct.describe(percentiles=[.25, .5, .75]).round(4))
    r = comparar(a, b, rng)
    usa_alt = min(len(a), len(b)) < 10
    print(f'   Teste {"ALTERNATIVO (permutacao, n<10)" if usa_alt else "principal (Mann-Whitney)"} e o confirmatorio')
    imprimir(r)
    vargha_g1(a, b, r['u'])
    pc = r['p_perm'] if usa_alt else r['u'].pvalue
    print(f'   Decisao (alfa = {alpha}): {"rejeita H0" if pc < alpha else "nao rejeita H0"}')

tabela(dc, 'estrato', 'tabela1.csv')

print('\n===== EXPLORATORIO')
print('Kruskal-Wallis entre classes (todos os videos, excluindo classes com < 3 objetos):')
kruskal(dc)
bt = dc[dc.grupo == 'garrafa']
print(f'   Garrafa no quadro original: ~{np.median(bt.larg_px):.1f} x {np.median(bt.alt_px):.1f} px (mediana)')
for wf, hf, nome in [(1536, 864, '1536x864'), (640, 640, '640x640 (premissa: esticado)')]:
    print(f'   Garrafa em {nome}: ~{np.median(bt.larg_px * wf / bt.W):.1f} x {np.median(bt.alt_px * hf / bt.H):.1f} px (mediana)')

# ================= EXPLORATORIA - BASE AMPLIADA (fora do protocolo) =================
extras = sorted(set(df.video) - set(VIDEOS_CONFIRMATORIOS))
print('\n\n##### EXPLORATORIA - BASE AMPLIADA (fora do protocolo; sem decisao sobre H0)')
if not extras:
    print('   Nenhum video alem dos confirmatorios: nada a fazer.')
else:
    print('   Videos acrescentados:', ', '.join(extras))
    print('== Objetos por video e classe'); print(pd.crosstab(df.video, df.classe, margins=True))
    print('\n== Garrafas por video (concentracao em poucos videos = confusao com a cena):')
    print(df[df.grupo == 'garrafa'].video.value_counts().to_string())
    rng_amp = np.random.default_rng(SEED)  # fluxo proprio: nao depende da parte confirmatoria
    ordem = df.groupby('estrato_ampliada').altitude_m.min().sort_values().index
    for e in ordem:
        s = df[df.estrato_ampliada == e]; a = s[s.grupo == 'garrafa'].area_rel_pct.values; b = s[s.grupo == 'demais'].area_rel_pct.values
        print(f'\n===== Estrato {e} (videos: {", ".join(sorted(s.video.unique()))}): garrafa n={len(a)}, demais n={len(b)}')
        if len(a) == 0 or len(b) == 0: print('   Um dos grupos esta vazio: comparacao nao aplicavel.'); continue
        print(s.groupby('grupo').area_rel_pct.describe(percentiles=[.25, .5, .75]).round(4))
        r = comparar(a, b, rng_amp); imprimir(r); vargha_g1(a, b, r['u'])
    tabela(df, 'estrato_ampliada', 'tabela1_ampliada.csv')
    print('\nKruskal-Wallis entre classes (base ampliada, excluindo classes com < 3 objetos):')
    kruskal(df)
