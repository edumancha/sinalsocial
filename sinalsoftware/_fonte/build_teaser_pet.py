"""Story teaser (mistério) do novo sistema para pet shops, 1080x1920, ~13 s.
Não cita o nome do projeto. Uso: python3 build_teaser_pet.py [--preview]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_reel as R

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(D, "..", "2026-12-teaser-pet"))
G1, G2, G3 = "#8a5420", "#f6be3c", "#fce3a8"

DEFS = f"""<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{G1}"/><stop offset=".5" stop-color="{G3}"/><stop offset="1" stop-color="{G2}"/></linearGradient>
<symbol id="paw" viewBox="0 0 100 100"><ellipse cx="50" cy="66" rx="22" ry="19" fill="url(#gold)"/>
<ellipse cx="24" cy="40" rx="9" ry="12" fill="url(#gold)"/><ellipse cx="41" cy="26" rx="9" ry="12" fill="url(#gold)"/>
<ellipse cx="59" cy="26" rx="9" ry="12" fill="url(#gold)"/><ellipse cx="76" cy="40" rx="9" ry="12" fill="url(#gold)"/></symbol>
</defs></svg>"""

EXTRA = """<style>
@keyframes pop{0%{opacity:0;transform:scale(.3)}60%{opacity:1;transform:scale(1.12)}100%{opacity:1;transform:scale(1)}}
@keyframes rise{0%{opacity:0;transform:translateY(0) scale(.6)}15%{opacity:.9}100%{opacity:0;transform:translateY(-520px) scale(1.1)}}
@keyframes snip{0%,100%{transform:rotate(0)}50%{transform:rotate(-22deg)}}
@keyframes snip2{0%,100%{transform:rotate(0)}50%{transform:rotate(22deg)}}
@keyframes wag{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}
@keyframes blink{0%,90%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
@keyframes glow{0%,100%{filter:drop-shadow(0 0 0 rgba(246,190,60,0))}50%{filter:drop-shadow(0 0 40px rgba(246,190,60,.55))}}
.paw{position:absolute;width:110px;height:110px;opacity:0;animation:pop .35s ease-out both}
.bub{position:absolute;border-radius:50%;border:4px solid rgba(252,227,168,.8);background:radial-gradient(circle at 30% 30%,rgba(255,255,255,.35),rgba(246,190,60,.06));opacity:0;animation:rise 2.6s ease-out both}
</style>"""

# Cena 1: patinhas atravessando a tela; a frase aparece já no primeiro quadro
paws = "".join(
    f'<svg class="paw" style="left:{60+i*150}px;top:{1160-i*95 + (40 if i%2 else -40)}px;'
    f'transform:rotate({-35+i*4}deg);animation-delay:{0.15+i*0.28:.2f}s"><use href="#paw"/></svg>'
    for i in range(7))
S1 = f"""{EXTRA}{DEFS}
<div style="position:absolute;inset:0">{paws}</div>
<div class="kicker">Vem novidade por aí</div>
<h1 style="margin-top:36px;font-size:118px">Alguém aqui tem <span class="g">4 patas?</span></h1>"""

# Cena 2: carinha de cachorro (desenho original) com bolhas de banho e tesoura de tosa
DOG = f"""<svg viewBox="0 0 400 400" style="width:600px;height:600px;animation:glow 2.4s ease-in-out infinite">
<g style="transform-origin:200px 330px;animation:wag 1.4s ease-in-out infinite">
<path d="M95 120 C40 120 30 230 70 270 C95 240 105 190 120 150 Z" fill="url(#gold)" opacity=".85"/>
<path d="M305 120 C360 120 370 230 330 270 C305 240 295 190 280 150 Z" fill="url(#gold)" opacity=".85"/>
<ellipse cx="200" cy="200" rx="115" ry="120" fill="#151210" stroke="url(#gold)" stroke-width="10"/>
<g style="transform-origin:160px 185px;animation:blink 3s infinite"><ellipse cx="160" cy="185" rx="14" ry="17" fill="{G3}"/></g>
<g style="transform-origin:240px 185px;animation:blink 3s infinite"><ellipse cx="240" cy="185" rx="14" ry="17" fill="{G3}"/></g>
<ellipse cx="200" cy="240" rx="26" ry="19" fill="url(#gold)"/>
<path d="M200 259 L200 278 M200 278 C188 292 168 290 160 278 M200 278 C212 292 232 290 240 278" stroke="url(#gold)" stroke-width="7" fill="none" stroke-linecap="round"/>
<path d="M188 290 C188 318 212 318 212 290" fill="#e98a7a" stroke="{G2}" stroke-width="4"/>
</g></svg>"""
SCISSORS = f"""<svg viewBox="0 0 200 200" style="position:absolute;right:60px;top:180px;width:200px;height:200px;transform:rotate(-20deg)">
<g style="transform-origin:100px 100px;animation:snip .5s ease-in-out infinite"><path d="M100 100 L185 40" stroke="url(#gold)" stroke-width="12" stroke-linecap="round"/><circle cx="55" cy="140" r="26" fill="none" stroke="url(#gold)" stroke-width="10"/><path d="M100 100 L72 124" stroke="url(#gold)" stroke-width="10"/></g>
<g style="transform-origin:100px 100px;animation:snip2 .5s ease-in-out infinite"><path d="M100 100 L185 160" stroke="url(#gold)" stroke-width="12" stroke-linecap="round"/><circle cx="55" cy="60" r="26" fill="none" stroke="url(#gold)" stroke-width="10"/><path d="M100 100 L72 76" stroke="url(#gold)" stroke-width="10"/></g></svg>"""
bubbles = "".join(
    f'<div class="bub" style="left:{80+(i*173)%880}px;top:{1250+(i*61)%250}px;width:{40+(i*29)%70}px;height:{40+(i*29)%70}px;animation-delay:{(i*0.23)%1.6:.2f}s"></div>'
    for i in range(14))
S2 = f"""{EXTRA}{DEFS}
<div style="position:absolute;inset:0">{bubbles}</div>{SCISSORS}
<div class="up" style="display:flex;justify-content:center;animation-delay:0s">{DOG}</div>
<h2 class="up" style="margin-top:30px;text-align:center;font-size:84px;animation-delay:.3s">Banho, tosa e <span class="g">agenda cheia?</span></h2>"""

# Cena 3: celular com agenda e confirmação
cells = "".join(
    f'<div style="height:96px;border-radius:16px;background:{"rgba(246,190,60,.9)" if i in (4,9) else "rgba(255,255,255,.06)"};'
    f'border:2px solid rgba(246,190,60,.35);opacity:0;animation:pop .3s ease-out both;animation-delay:{0.2+i*0.06:.2f}s"></div>'
    for i in range(15))
PHONE = f"""<div style="width:470px;height:840px;margin:0 auto;border-radius:64px;border:8px solid #f6be3c;background:#111;padding:70px 34px;position:relative;box-shadow:0 30px 80px rgba(0,0,0,.6)">
<div style="width:140px;height:14px;border-radius:7px;background:#2a2a2a;margin:-40px auto 40px"></div>
<div style="font-family:Montserrat;font-weight:800;font-size:34px;color:#fce3a8;margin-bottom:26px">Agenda</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px">{cells}</div>
<div style="position:absolute;left:50%;bottom:90px;transform:translateX(-50%);width:150px;height:150px;opacity:0;animation:pop .45s ease-out both;animation-delay:1.4s">
<svg viewBox="0 0 100 100" style="width:150px;height:150px"><circle cx="50" cy="50" r="46" fill="#0a0a0a" stroke="url(#gold)" stroke-width="6"/><use href="#paw" x="22" y="20" width="56" height="56"/></svg></div></div>"""
S3 = f"""{EXTRA}{DEFS}
<div class="up" style="animation-delay:0s">{PHONE}</div>
<h2 class="up" style="margin-top:50px;text-align:center;font-size:76px;animation-delay:.4s">Tudo isso na<br><span class="g">palma da mão.</span></h2>"""

S4_HTML = f"""<html><head><meta charset="utf-8"><style>{R.css(3.6)}</style>{EXTRA}</head><body>{DEFS}<div class="bg"></div>
<div class="scene" style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:160px">
<svg class="up" style="width:170px;height:170px;animation-delay:.05s"><use href="#paw"/></svg>
<div class="kicker up" style="margin-top:40px;animation-delay:.25s">Um novo sistema da</div>
<img class="up" src="{R.FULL}" style="width:520px;margin-top:40px;animation-delay:.45s">
<h1 class="up" style="margin-top:60px;font-size:130px;animation-delay:.8s"><span class="g">Em breve</span></h1>
<p class="up" style="margin-top:30px;font-size:44px;animation-delay:1.1s">Fique de olho por aqui. 👀</p>
</div></body></html>"""

SCENES = [(3.0, S1, None), (3.6, S2, None), (3.4, S3, None), (3.6, None, None)]

if __name__ == "__main__":
    prev = "--preview" in sys.argv
    os.makedirs(OUT, exist_ok=True)
    R.render_reel(SCENES, S4_HTML, "/tmp/teaserpet", os.path.join(OUT, "story_teaser_pet.mp4"),
                  preview=prev, fade_in_first=False)
    print("ok")
