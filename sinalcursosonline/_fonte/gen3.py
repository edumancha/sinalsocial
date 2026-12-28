import pathlib
src = open("/home/claude/gen2.py").read().split("S = {}\n# 22/12")[0]
exec(src)
from playwright.sync_api import sync_playwright
CSS2 = CSS + """
.chips{display:flex;gap:16px;flex-wrap:wrap;margin-top:34px}
.chip{border:2px solid rgba(226,184,90,.6);border-radius:40px;padding:12px 26px;font-size:28px;font-weight:600;color:#f1e2b8;background:rgba(226,184,90,.07)}
ul.chk li{font-size:33px;margin-bottom:18px}
"""
html = page('''<div><span class="kick">CURSO EM DESTAQUE · EDUCAÇÃO</span>
<h1 style="margin-top:36px;font-size:78px;line-height:1.05">Educação Especial<br>e <span class="gold">Inclusiva</span></h1>
<p class="lead" style="margin-top:14px;font-size:40px;font-style:italic">práticas que transformam</p>
<div class="chips"><span class="chip">⏱ 200 horas</span><span class="chip">📜 Certificado com QR Code</span><span class="chip">📱 100% online</span></div>
<p class="lead" style="margin-top:40px;font-size:30px;letter-spacing:3px;color:#c9a865;font-weight:700">O QUE VOCÊ VAI ESTUDAR</p>
<ul class="chk" style="margin-top:22px"><li>Legislação: LBI e PNE</li><li>PEI: Plano Educacional Individualizado</li><li>Adaptações curriculares</li><li>Tecnologias assistivas</li></ul>
<div style="display:flex;align-items:flex-end;gap:22px;margin-top:20px"><span class="mont gold" style="font-weight:900;font-size:92px;line-height:1">R$ 119,90</span><span style="font-size:28px;color:#a8986f;padding-bottom:12px">curso livre online</span></div>
</div>''')
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1350})
    pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS2}</style></head><body>{html}</body></html>')
    pg.wait_for_timeout(200); pg.screenshot(path='/home/claude/out2/07_educacao-especial.jpg', type='jpeg', quality=92)
    b.close()
print('ok')
