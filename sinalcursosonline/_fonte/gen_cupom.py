import pathlib
src = open('/home/claude/gen.py').read().split("S = {}")[0]
exec(src)
from playwright.sync_api import sync_playwright

CSS2 = CSS + """
.coupon{position:relative;display:inline-block;border:4px dashed #e9bd5c;border-radius:30px;padding:34px 60px 30px;background:rgba(233,189,92,.08)}
.coupon .lbl{font-size:26px;letter-spacing:6px;color:#c9a865;font-weight:700}
.coupon .code{font-family:'Montserrat';font-weight:900;font-size:92px;letter-spacing:4px;color:#fff;margin-top:8px}
.off{font-family:'Montserrat';font-weight:900;line-height:.9;letter-spacing:-8px}
"""

post = page('''<div style="text-align:center">
<span class="kick">OFERTA DE LANÇAMENTO</span>
<div class="off gold" style="font-size:300px;margin-top:40px">10%</div>
<div class="mont" style="font-weight:900;font-size:92px;color:#fff;margin-top:6px;letter-spacing:-1px">OFF em todo o site</div>
<div style="margin-top:56px"><div class="coupon"><div class="lbl">USE O CUPOM</div><div class="code">LANCASINAL10</div></div></div>
<p class="lead" style="margin-top:40px">Cursos a partir de <b>R$ 44,91</b> com o cupom</p>
<p class="mont gold" style="margin-top:26px;font-weight:800;font-size:44px">Válido por tempo limitado!</p>
</div>''')

story = f'''<div class="s" style="width:1080px;height:1920px;padding:130px 90px 0;align-items:center;text-align:center">
<div class="top" style="justify-content:center">{top()[len('<div class="top">'):-6]}</div>
<div style="position:relative;z-index:2;margin-top:110px">
<span class="kick" style="font-size:30px">OFERTA DE LANÇAMENTO</span>
<div class="off gold" style="font-size:380px;margin-top:50px">10%</div>
<div class="mont" style="font-weight:900;font-size:104px;color:#fff;margin-top:10px;letter-spacing:-1px;line-height:1.05">OFF em<br>todo o site</div>
<div style="margin-top:80px"><div class="coupon"><div class="lbl">USE O CUPOM</div><div class="code" style="font-size:100px">LANCASINAL10</div></div></div>
<p class="lead" style="margin-top:56px;font-size:44px">Cursos a partir de <b>R$ 44,91</b></p>
<p class="mont gold" style="margin-top:34px;font-weight:800;font-size:52px">Válido por tempo limitado!</p>
<div style="margin-top:70px"><span class="btn" style="font-size:46px;padding:30px 64px">Link na BIO 👆</span></div>
<p style="margin-top:40px;font-size:32px;letter-spacing:5px;color:#a8986f;font-weight:600">SINALCURSOSONLINE.COM.BR</p>
</div></div>'''

with sync_playwright() as p:
    b = p.chromium.launch()
    for name, html, h in [('Post Cupom LANCASINAL10', post, 1350), ('Story Cupom LANCASINAL10', story, 1920)]:
        pg = b.new_page(viewport={'width': 1080, 'height': h})
        pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS2}body{{height:{h}px}}</style></head><body>{html}</body></html>')
        pg.wait_for_timeout(200)
        pg.screenshot(path=f'/home/claude/cupom/{name}.jpg', type='jpeg', quality=92)
    b.close()
print('ok')
