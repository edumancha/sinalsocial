"""Story de Natal (24/12/2026) do @sinalsoftware, 1080x1920."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.sync_api import sync_playwright
from build_carousels import CSS, MARK, LOGOH

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(D, "..", "2026-12-semana2"))

html = f"""<html><head><meta charset="utf-8"><style>{CSS}
body{{height:1920px}}
.snow{{position:absolute;border-radius:50%;background:rgba(252,227,168,.55)}}
</style></head><body><div class="bg"></div>
{''.join(f'<div class="snow" style="left:{(i*137)%1040+20}px;top:{(i*211)%1500+120}px;width:{6+(i*7)%10}px;height:{6+(i*7)%10}px;opacity:{0.25+((i*13)%50)/100}"></div>' for i in range(38))}
<div style="position:absolute;left:90px;right:90px;top:300px;bottom:420px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<img src="{MARK}" style="width:340px">
<div class="kicker" style="margin-top:70px;font-size:32px">Boas festas</div>
<h1 style="margin-top:30px;font-size:104px">Feliz <span class="g">Natal!</span></h1>
<div class="bar" style="margin:56px auto 50px;width:160px"></div>
<p style="font-size:46px">Obrigado por <b>cada projeto em 2026.</b><br>Que 2027 venha com<br>novas ideias no ar.</p>
</div>
<img src="{LOGOH}" style="position:absolute;left:50%;transform:translateX(-50%);bottom:300px;height:74px">
</body></html>"""

os.makedirs(OUT, exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
    pg.set_content(html, wait_until="load"); pg.wait_for_timeout(200)
    pg.screenshot(path=f"{OUT}/s7_story_natal.jpg", type="jpeg", quality=92)
    b.close()
print("ok")
