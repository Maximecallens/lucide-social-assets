import sys
sys.path.insert(0, '/home/claude/lucide-social-assets/tools')
from render import C, CSS, logo, DECO
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path('/home/claude/lucide-social-assets')
OUT = ROOT / 'posts/2026-12-12_car_02'
IMG = ROOT / 'gpt-image/2026-12-12_car_02'
N = 9


def img(n):
    p = IMG / f'p{n}.jpg'
    return p.as_uri() if p.exists() else None


X = f"""
.top{{display:flex;align-items:center;justify-content:space-between}}
.top .l{{display:flex;align-items:center;gap:20px;color:{C['green_light']};font-size:24px;font-weight:600;letter-spacing:2px}}
.top .p{{color:{C['muted']};font-size:24px;font-weight:600;letter-spacing:1px}}
.swipe{{margin-top:36px;font-size:30px;font-weight:600;color:{C['green_light']}}}
.foot2{{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end}}
.foot2 .h{{color:{C['muted']};font-size:22px;font-weight:600}}
.foot2 .d{{color:{C['dim']};font-size:18px;margin-top:6px}}
.hero{{width:100%;height:560px;border-radius:28px;overflow:hidden;margin-top:40px;border:2px solid {C['line']}}}
.hero img{{width:100%;height:100%;object-fit:cover}}
.head{{display:flex;gap:36px;align-items:center;margin-top:36px}}
.head .tx{{flex:1}}
.thumb{{width:300px;height:300px;border-radius:26px;overflow:hidden;flex:none;border:2px solid {C['line']}}}
.thumb img{{width:100%;height:100%;object-fit:cover}}
.band{{width:100%;border-radius:24px;overflow:hidden;margin-top:30px;border:2px solid {C['line']}}}
.band img{{width:100%;height:100%;object-fit:cover}}
.sig{{color:{C['green_light']};font-size:25px;font-weight:600;letter-spacing:2px}}
.h2{{font-family:'Inter Display',Inter;font-weight:800;font-size:66px;line-height:1.05;letter-spacing:-1.5px;margin-top:18px}}
.h2 em{{font-style:normal;color:{C['green']}}}
.sub{{font-size:28px;color:{C['muted']};margin-top:16px;line-height:1.3}}
.duo{{display:flex;gap:24px;margin-top:30px}}
.duo>div{{flex:1;background:{C['panel']};border:2px solid {C['line']};border-radius:24px;padding:30px 32px}}
.duo .a{{border-color:{C['green']}}}
.duo .n{{font-family:'Inter Display',Inter;font-size:74px;font-weight:800;line-height:1;letter-spacing:-1px}}
.duo .a .n{{color:{C['green']}}}
.duo .l{{font-size:26px;color:#E6ECF4;margin-top:12px;line-height:1.3}}
.note{{font-size:29px;color:#E6ECF4;margin-top:26px;line-height:1.35}}
.note b{{color:{C['green_light']};font-weight:600}}
.verdict{{margin-top:26px;align-self:flex-start;border:2px solid #C8553D;background:rgba(200,85,61,.12);color:#F0A08C;border-radius:14px;padding:14px 26px;font-size:28px;font-weight:700;letter-spacing:1px}}
.chips{{display:flex;flex-direction:column;gap:20px;margin-top:46px}}
.chip2{{background:{C['panel']};border:2px solid {C['line']};border-radius:20px;padding:24px 30px;font-size:32px;color:#E6ECF4}}
.chip2 b{{color:{C['green_light']}}}
.why{{display:flex;flex-direction:column;gap:22px;margin-top:46px}}
.why div{{background:{C['panel']};border:2px solid {C['line']};border-radius:20px;padding:26px 30px;font-size:33px;line-height:1.3;color:#E6ECF4}}
.why b{{color:{C['green_light']}}}
.src{{font-size:20px;color:{C['muted']};margin-top:18px}}
"""


def page(i, body, deco=False):
    top = (f'<div class="top"><div class="l">{logo(56)}<span>J\'AI TESTÉ · 5 SIGNAUX DE BOURSE</span></div>'
           f'<div class="p">{i}/{N}</div></div>')
    foot = ('<div class="foot2"><div><div class="h">@lucide.finance · lucide.finance</div>'
            '<div class="d">Contenu informatif, ne constitue pas un conseil en investissement. Résultats passés.</div></div></div>')
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{X}</style></head>'
            f'<body>{DECO if deco else ""}<div class="wrap">{top}{body}{foot}</div></body></html>')


def head(n_img, sig, title, sub, h=330, pos='50% 50%'):
    u = img(n_img)
    band = (f'<div class="band" style="height:{h}px"><img src="{u}" style="object-position:{pos}"></div>' if u
            else '<div style="height:20px"></div>')
    return (f'<div class="head"><div class="tx"><div class="sig">{sig}</div>'
            f'<div class="h2">{title}</div><div class="sub">{sub}</div></div></div>{band}')


def duo(n1, l1, n2, l2):
    return (f'<div class="duo"><div class="a"><div class="n">{n1}</div><div class="l">{l1}</div></div>'
            f'<div><div class="n">{n2}</div><div class="l">{l2}</div></div></div>')


V = '<div class="verdict">VERDICT : NON UTILISABLE</div>'
S = []

# 1 couverture
u1 = img(1)
hero = f'<div class="hero"><img src="{u1}"></div>' if u1 else '<div style="height:120px"></div>'
S.append(page(1, f"""
{hero}
<h1 style="font-size:76px;margin-top:44px">J'ai testé 5 « signaux » de bourse sur <em>40 ans</em>. Lequel tient encore&nbsp;?</h1>
<div class="swipe">Faites glisser &rarr;</div>
""", deco=not u1))

# 2 méthode
S.append(page(2, """
<h1 style="font-size:70px;margin-top:70px">Des règles écrites <em>avant</em> de voir les résultats.</h1>
<div class="rule"></div>
<div class="chips">
<div class="chip2"><b>≈ 10 000 séances</b> par indice</div>
<div class="chip2">S&amp;P 500 · CAC 40 · Euro Stoxx 50</div>
<div class="chip2"><b>Dividendes réinvestis</b></div>
<div class="chip2">Et la période récente : <b>depuis 2003</b></div>
</div>
"""))

# 3 radar de news
S.append(page(3, head(2, 'SIGNAL 1/5', 'Le radar de <em>news</em>', 'Alerte quand les articles s\'emballent.') +
    duo('20&nbsp;%', 'de baisses &gt;&nbsp;5&nbsp;% dans la semaine après une alerte', '13&nbsp;%', 'un jour pris au hasard') +
    '<div class="note">50 alertes. Nvidia&nbsp;: <b>rien avant −30&nbsp;%</b>.</div>' + V))

# 4 achats de dirigeants
S.append(page(4, head(3, 'SIGNAL 2/5', 'Suivre les achats des <em>dirigeants</em>', '468 cas, suivis 3 mois.', pos='50% 66%') +
    duo('−3,3&nbsp;pts', 'face à l\'indice, en médiane', '43&nbsp;%', 'des cas battent l\'indice') +
    V))

# 5 rallye du Père Noël
S.append(page(5, head(4, 'SIGNAL 3/5', 'Le rallye du <em>Père Noël</em>', 'CAC 40, 39 années.', h=290) +
    duo('72&nbsp;%', 'des années en hausse', '56&nbsp;%', 'pour 7 séances quelconques') +
    '<div class="note">Depuis 2003&nbsp;: <b>plus démontré</b>. S&amp;P 500&nbsp;: en baisse 3 des 5 derniers Noëls.</div>' + V))

# 6 croisement doré
S.append(page(6, head(5, 'SIGNAL 4/5', 'Le croisement <em>doré</em>', 'CAC 40, dividendes réinvestis, 2003-2026.', h=250) +
    '<div class="note">10&nbsp;000&nbsp;€ deviennent environ&nbsp;:</div>' +
    duo('53&nbsp;000&nbsp;€', 'en restant investi', '26&nbsp;200&nbsp;€', 'avec la règle') +
    '<div class="note">Perte maximale&nbsp;: −41&nbsp;% au lieu de −57&nbsp;%.</div>' + V))

# 7 Sell in May
S.append(page(7, head(6, 'SIGNAL 5/5', '« Sell in <em>May</em> »', 'CAC 40 affiché partout, 1987-2026 : imparable&nbsp;?', h=250) +
    duo('+8,05&nbsp;%', 'novembre-avril, en moyenne', '−1,10&nbsp;%', 'mai-octobre, en moyenne') +
    '<div class="note">Le piège&nbsp;: les dividendes. Réinvestis, depuis 2003&nbsp;: <b>+5,47&nbsp;%/an</b> avec la stratégie, contre <b>+7,60&nbsp;%</b> en restant investi.</div>' + V))

# 8 verdict
S.append(page(8, """
<h1 style="font-size:80px;margin-top:70px">Verdict&nbsp;: <em>0 sur 5.</em></h1>
<div class="rule"></div>
<div class="why">
<div><b>Trop connus</b> : un avantage publié finit par disparaître.</div>
<div>Les graphiques <b>oublient les dividendes et les frais</b>.</div>
<div>Le hasard <b>fabrique des motifs</b>.</div>
</div>
<div class="src">Résultats passés, qui ne préjugent pas de l'avenir.</div>
"""))

# 9 CTA
S.append(page(9, """
<h1 style="font-size:72px;margin-top:70px">Ce qui reste&nbsp;: la <em>qualité</em> de l'entreprise.</h1>
<div class="rule"></div>
<div style="margin-top:44px;font-size:36px;line-height:1.4;color:#E6ECF4">Lucide note chaque action sur 100, à partir de ses comptes publiés.</div>
<div class="cta" style="margin-top:56px">Le test complet &rarr; lucide.finance/blog</div>
"""))

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    for i, h in enumerate(S, 1):
        f = OUT / f'slide_{i:02d}.html'
        f.write_text(h)
        pg.goto(f.as_uri()); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / f'ig_{i:02d}.jpg'), type='jpeg', quality=90)
        pg.screenshot(path=str(OUT / f'li_{i:02d}.png'))
    b.close()

from PIL import Image
ims = [Image.open(OUT / f'li_{i:02d}.png').convert('RGB') for i in range(1, N + 1)]
ims[0].save(OUT / 'carrousel.pdf', save_all=True, append_images=ims[1:], resolution=100)
print('ok')
