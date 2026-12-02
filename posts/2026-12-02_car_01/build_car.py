import sys, json
sys.path.insert(0, '/home/claude/lucide-social-assets/tools')
from render import C, CSS, logo, CHECK, DECO
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT = Path('/home/claude/lucide-social-assets/posts/2026-12-02_car_01')
N = 9
X = f"""
.top{{display:flex;align-items:center;justify-content:space-between}}
.top .l{{display:flex;align-items:center;gap:20px;color:{C['green_light']};font-size:24px;font-weight:600;letter-spacing:2px}}
.top .p{{color:{C['muted']};font-size:24px;font-weight:600;letter-spacing:1px}}
.rule2{{background:{C['panel']};border:2px solid {C['line']};border-radius:28px;padding:46px 46px;display:flex;gap:34px}}
.rule2 + .rule2{{margin-top:40px}}
.num{{font-family:'Inter Display',Inter;font-weight:800;font-size:100px;line-height:1;color:{C['green']};width:150px;flex:none;letter-spacing:-2px}}
.rt{{font-size:52px;font-weight:700;line-height:1.15;letter-spacing:-.5px}}
.rq{{font-size:30px;color:{C['muted']};margin-top:14px;line-height:1.35;font-style:italic}}
.rv{{margin-top:22px;font-size:35px;line-height:1.35;color:#E6ECF4}}
.rv b{{color:{C['green_light']};font-weight:600}}
.swipe{{margin-top:40px;font-size:30px;font-weight:600;color:{C['green_light']}}}
.foot2{{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end}}
.foot2 .h{{color:{C['muted']};font-size:22px;font-weight:600}}
.foot2 .d{{color:{C['dim']};font-size:18px;margin-top:6px}}
table.m{{width:100%;border-collapse:separate;border-spacing:0 14px;font-size:27px}}
table.m td{{background:{C['panel']};padding:20px 24px;border-top:2px solid {C['line']};border-bottom:2px solid {C['line']};color:#E6ECF4}}
table.m td:first-child{{border-left:2px solid {C['line']};border-radius:18px 0 0 18px}}
table.m td:last-child{{border-right:2px solid {C['line']};border-radius:0 18px 18px 0;color:{C['green_light']};font-weight:700;text-align:right;white-space:nowrap}}
"""
def page(i, body, deco=False):
    top = f'<div class="top"><div class="l">{logo(56)}<span>WARREN BUFFETT · SES 10 RÈGLES</span></div><div class="p">{i}/{N}</div></div>'
    foot = ('<div class="foot2"><div><div class="h">@lucide.finance · lucide.finance</div>'
            '<div class="d">Contenu informatif · ne constitue pas un conseil en investissement.</div></div></div>')
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{X}</style></head><body>{DECO if deco else ""}<div class="wrap">{top}{body}{foot}</div></body></html>'

def rule(n, t, q, v):
    q = f'<div class="rq">{q}</div>' if q else ''
    return f'<div class="rule2"><div class="num">{n:02d}</div><div><div class="rt">{t}</div>{q}<div class="rv">{v}</div></div></div>'

S = []
# 1 cover
S.append(page(1, """
<div class="eyebrow" style="margin-top:70px"><span class="pill">1930 – 2026</span><span>L'INVESTISSEUR DU SIÈCLE</span></div>
<h1 style="font-size:86px;margin-top:44px">Warren Buffett est mort.<br>Ses <em>10 règles</em> pour choisir une action, elles, restent.</h1>
<div class="rule"></div>
<div style="margin-top:44px;font-size:34px;line-height:1.4;color:#E6ECF4">Presque toutes se vérifient en chiffres,<br>sur n'importe quelle action de votre PEA.</div>
<div class="swipe">Faites glisser &rarr;</div>
""", deco=True))
# 2 stat
S.append(page(2, """
<h1 style="font-size:64px;margin-top:60px">Pourquoi l'écouter&nbsp;? <em>Deux chiffres.</em></h1>
<div class="rule"></div>
<div class="vs" style="margin-top:50px">
 <div class="b"><div class="k">BERKSHIRE HATHAWAY</div><div style="font-size:84px;font-weight:800;color:#1D9E75;line-height:1">19,9&nbsp;%</div><div style="margin-top:8px">par an, 1965 → 2024</div></div>
 <div><div class="k">S&amp;P 500 (DIVIDENDES INCLUS)</div><div style="font-size:84px;font-weight:800;line-height:1">10,4&nbsp;%</div><div style="margin-top:8px">par an, même période</div></div>
</div>
<div class="card col" style="margin-top:34px;gap:10px">
 <div style="font-size:31px;line-height:1.35;color:#E6ECF4">À peine deux fois plus vite… mais sur 60 ans&nbsp;:</div>
 <div style="font-size:48px;font-weight:800;line-height:1.2"><span class="green">+5&nbsp;502&nbsp;284&nbsp;%</span> contre +39&nbsp;054&nbsp;%</div>
 <div style="font-size:31px;color:#E6ECF4">Soit <b>140 fois</b> plus de capital à l'arrivée.</div>
</div>
<div class="muted" style="font-size:21px;margin-top:22px">Source : lettre aux actionnaires de Berkshire Hathaway 2024. Performances passées, non garanties.</div>
"""))
R = [
 (1,"Ne jamais perdre d'argent","« Règle n°2 : ne jamais oublier la règle n°1. »","Une perte de 50 % exige <b>+100 %</b> pour revenir. Cherchez d'abord ce qui pourrait tuer l'entreprise."),
 (2,"Rester dans son cercle de compétence","","Pouvez-vous expliquer <b>en deux phrases</b> comment elle gagne de l'argent&nbsp;? Sinon, passez votre tour."),
 (3,"Chercher un fossé économique","Une marque, un coût, un réseau que la concurrence ne franchit pas.","Il laisse des traces&nbsp;: <b>marges stables</b> sur 5 ans, <b>ROIC au-dessus de 15&nbsp;%</b>."),
 (4,"Une entreprise formidable à un prix correct","« …plutôt qu'une entreprise correcte à un prix formidable » (1989)","<b>La qualité d'abord</b>, le prix ensuite. Jamais l'inverse."),
 (5,"Le prix n'est pas la valeur","« Le prix, c'est ce que vous payez. La valeur, ce que vous obtenez. » (2008)","Comparez les multiples <b>à leur propre médiane historique</b>, pas au cours d'il y a 6 mois."),
 (6,"Garder une marge de sécurité","Héritée de Benjamin Graham, son maître.","Acheter <b>nettement sous la valeur</b>, parce qu'on peut se tromper. La marge absorbe l'erreur."),
 (7,"Un bilan qui tient quand la mer se retire","« …on voit qui se baignait sans maillot. » (2001)","<b>Dette nette / EBITDA sous 3&nbsp;fois</b>, intérêts largement couverts."),
 (8,"Des dirigeants qui respectent votre argent","Racheter ses actions seulement quand elles sont bon marché.","Suivez le <b>nombre d'actions sur 5 ans</b>&nbsp;: s'il grimpe, votre part se dilue."),
 (9,"Penser en décennies","« Notre durée de détention préférée&nbsp;: pour toujours. » (1988)","Regardez les <b>bénéfices et la trésorerie par action sur 5 ans</b>, pas le dernier trimestre."),
 (10,"Craintif quand les autres sont avides","« …et avide quand les autres sont craintifs. » (1986)","Le rempart&nbsp;: <b>une grille fixe</b>, la même pour toutes les actions, euphorie ou panique."),
]
for k in range(5):
    a, b = R[2*k], R[2*k+1]
    S.append(page(3+k, f'<div style="margin-top:60px">{rule(*a)}{rule(*b)}</div>'))
# 8 mapping
S.append(page(8, """
<h1 style="font-size:60px;margin-top:56px">Sa méthode tient dans <em>5 dimensions</em> mesurables.</h1>
<div class="rule"></div>
<table class="m" style="margin-top:34px">
<tr><td>Fossé économique</td><td>Qualité · 30 pts</td></tr>
<tr><td>Penser en décennies</td><td>Croissance · 20 pts</td></tr>
<tr><td>Bilan qui tient</td><td>Solidité · 15 pts</td></tr>
<tr><td>Prix ≠ valeur, marge de sécurité</td><td>Valorisation · 25 pts</td></tr>
<tr><td>Dirigeants qui respectent votre argent</td><td>Allocation · 10 pts</td></tr>
</table>
<div style="font-size:29px;line-height:1.4;color:#E6ECF4;margin-top:24px">C'est la grille du score <b class="green">Core Quality</b> de Lucide&nbsp;: 13 critères, les mêmes pour chaque action, recalculés chaque semaine.</div>
<div class="muted" style="font-size:23px;margin-top:16px">Le cercle de compétence, lui, reste votre travail.</div>
"""))
# 9 CTA
S.append(page(9, """
<h1 style="font-size:70px;margin-top:70px">Les 10 règles en détail, et <em>comment les vérifier</em> sur vos actions.</h1>
<div class="rule"></div>
<div class="rows" style="margin-top:44px">
<div class="row">{CHECK}<span>Les citations et leur source</span></div>
<div class="row">{CHECK}<span>Le chiffre à regarder pour chaque règle</span></div>
<div class="row">{CHECK}<span>Ses positions emblématiques au crible</span></div>
<div class="row">{CHECK}<span>Le conseil qu'il donnait à presque tout le monde</span></div>
</div>
<div class="cta" style="margin-top:50px">Article complet &rarr; lucide.finance/blog</div>
<div style="margin-top:34px;font-size:28px;color:#E6ECF4">Envoyez-le à l'ami qui achète sur un tuyau.</div>
""".replace("{CHECK}", CHECK), deco=True))

OG = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body{{width:1200px;height:630px}}
.wrap{{inset:60px 70px}}
</style></head><body>{DECO.replace('top:880px','top:200px')}<div class="wrap">
<div class="eyebrow">{logo(64)}<span class="pill">1930 – 2026</span><span>LUCIDE · STRATÉGIE</span></div>
<h1 style="font-size:66px;margin-top:40px">Les 10 principes de <em>Warren Buffett</em><br>pour choisir une action</h1>
<div class="rule"></div>
<div style="margin-top:30px;font-size:28px;color:#A9B6C8">Et comment les vérifier sur vos actions · lucide.finance</div>
</div></body></html>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width":1080,"height":1350})
    for i, h in enumerate(S, 1):
        (OUT/f'slide_{i:02d}.html').write_text(h)
        pg.set_content(h); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/f'ig_{i:02d}.jpg'), type='jpeg', quality=90)
        pg.screenshot(path=str(OUT/f'li_{i:02d}.png'))
    pg2 = b.new_page(viewport={"width":1200,"height":630})
    pg2.set_content(OG); pg2.wait_for_timeout(300)
    pg2.screenshot(path=str(OUT/'og.jpg'), type='jpeg', quality=90)
    b.close()
print('ok')
