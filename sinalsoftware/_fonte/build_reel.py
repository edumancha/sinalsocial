import os, subprocess, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
D = os.path.dirname(os.path.abspath(__file__))
import base64
def b64(p): return "data:image/png;base64," + base64.b64encode(open(os.path.join(D, p), "rb").read()).decode()
MARK, FULL, LOGOH = b64("mark.png"), b64("logo_full_c.png"), b64("logo_h_c.png")
GOLD = "linear-gradient(90deg,#8a5420 0%,#e2a93a 25%,#fce3a8 50%,#f6be3c 72%,#9a6226 100%)"
FPS = 30

def css(dur):
    return f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#0a0a0a;font-family:'Poppins';color:#f3eee4;overflow:hidden;position:relative}}
.bg{{position:absolute;inset:0;background:radial-gradient(1000px 900px at 100% 0%,rgba(246,190,60,.18),transparent 60%),radial-gradient(900px 800px at 0% 100%,rgba(138,84,32,.25),transparent 60%),#0a0a0a;animation:drift {dur}s linear both}}
@keyframes drift{{from{{transform:scale(1.0)}}to{{transform:scale(1.08)}}}}
.scene{{position:absolute;inset:0;animation:fade {dur}s linear both}}
@keyframes fade{{0%{{opacity:0}}{30/dur:.2f}%{{opacity:1}}{100-30/dur:.2f}%{{opacity:1}}100%{{opacity:0}}}}
.up{{opacity:0;animation:up .7s cubic-bezier(.2,.8,.2,1) both}}
@keyframes up{{from{{opacity:0;transform:translateY(60px)}}to{{opacity:1;transform:none}}}}
.grow{{animation:grow .8s cubic-bezier(.2,.8,.2,1) both;transform-origin:left}}
@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.g{{background:{GOLD};-webkit-background-clip:text;background-clip:text;color:transparent}}
.wrap{{position:absolute;left:100px;right:100px;top:330px;bottom:460px;display:flex;flex-direction:column;justify-content:center}}
.kicker{{font-family:Montserrat;font-weight:700;letter-spacing:7px;font-size:32px;text-transform:uppercase;color:#e2b155}}
h1{{font-family:Montserrat;font-weight:800;font-size:112px;line-height:1.03;letter-spacing:-2px}}
h2{{font-family:Montserrat;font-weight:800;font-size:96px;line-height:1.05;letter-spacing:-1.5px}}
p{{font-size:46px;line-height:1.45;color:#d9d2c4}} p b{{color:#fce3a8;font-weight:600}}
.num{{font-family:Montserrat;font-weight:900;font-size:300px;line-height:.85}}
.bar{{height:8px;width:160px;background:{GOLD};border-radius:4px}}
.steps{{position:absolute;left:100px;top:230px;display:flex;gap:16px}}
.dot{{width:70px;height:8px;border-radius:4px;background:rgba(255,255,255,.15)}} .dot.on{{background:{GOLD}}}
.btn{{display:inline-block;background:{GOLD};color:#1a1006;font-family:Montserrat;font-weight:800;font-size:46px;padding:36px 60px;border-radius:80px}}
"""

def doc(body, dur, step=None):
    dots = ""
    if step:
        dots = '<div class="steps">' + "".join(f'<div class="dot {"on" if i<=step else ""}"></div>' for i in range(1,5)) + '</div>'
    return f"""<html><head><meta charset="utf-8"><style>{css(dur)}</style></head><body><div class="bg"></div>
<div class="scene">{dots}
<img src="{MARK}" style="position:absolute;right:-200px;bottom:380px;width:820px;opacity:.07">
<div class="wrap">{body}</div>
<img src="{LOGOH}" style="position:absolute;left:100px;bottom:300px;height:70px;opacity:.9">
</div></body></html>"""

def step(n, title, text):
    return f"""<div class="num g up" style="animation-delay:.15s">0{n}</div>
<div class="bar grow" style="margin:50px 0 54px;animation-delay:.45s"></div>
<h2 class="up" style="animation-delay:.6s">{title}</h2>
<p class="up" style="margin-top:44px;animation-delay:.95s">{text}</p>"""

SCENES = [
 (3.2, f"""<div class="kicker up" style="animation-delay:.1s">Como trabalhamos</div>
<h1 class="up" style="margin-top:40px;animation-delay:.3s">Do briefing ao <span class="g">sistema no ar</span></h1>
<p class="up" style="margin-top:56px;animation-delay:.7s">Em 4 passos, sem enrolação.</p>""", None),
 (3.6, step(1, "A conversa", "Entendemos seu negócio, seu cliente e <b>o problema que precisa ser resolvido.</b>"), 1),
 (3.6, step(2, "A proposta", "Escopo, prazo e investimento <b>claros, por escrito</b>, antes de começar."), 2),
 (3.6, step(3, "Desenvolvimento", "Entregas por etapas: <b>você acompanha e testa</b> cada parte antes da próxima."), 3),
 (3.6, step(4, "No ar", "Publicação, hospedagem e suporte. <b>Seu site ou sistema funcionando de verdade.</b>"), 4),
 (4.0, None, None),
]

OUTRO = f"""<html><head><meta charset="utf-8"><style>{css(4.0)}</style></head><body><div class="bg"></div>
<div class="scene" style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:200px">
<img class="up" src="{FULL}" style="width:620px;animation-delay:.1s">
<p class="up" style="margin-top:80px;text-align:center;font-size:50px;animation-delay:.6s">Tem um projeto em mente?</p>
<div class="up" style="margin-top:50px;animation-delay:.9s"><span class="btn">Chame no WhatsApp · link na bio</span></div>
</div></body></html>"""

def render_reel(scenes, outro_html, workdir, out_mp4, only=(), preview=False, fade_in_first=True):
    os.makedirs(workdir, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1920})
        for i, (dur, body, st) in enumerate(scenes):
            if only and i not in only: continue
            html = outro_html if body is None else doc(body, dur, st)
            if i == 0 and not fade_in_first:
                html = html.replace('<div class="scene">', '<div class="scene" style="animation:none;opacity:1">', 1)
            pg.set_content(html, wait_until="load"); pg.wait_for_timeout(200)
            n = round(dur * FPS)
            def at(t):
                pg.evaluate(f"document.getAnimations().forEach(a=>{{a.pause();a.currentTime={t*1000}}})")
                return pg.screenshot(type="jpeg", quality=92)
            if preview:
                open(f"{workdir}/prev_{i}.jpg","wb").write(at(dur*0.6))
                if i == 0: open(f"{workdir}/prev_0_first.jpg","wb").write(at(0))
                continue
            tmp = f"{workdir}/s{i}.tmp.mp4"
            ff = subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-",
                "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-r",str(FPS),tmp], stdin=subprocess.PIPE)
            for f in range(n): ff.stdin.write(at(f / FPS))
            ff.stdin.close()
            if ff.wait() == 0: os.replace(tmp, f"{workdir}/s{i}.mp4")
        b.close()
    if preview: return
    with open(f"{workdir}/list.txt","w") as fl:
        for i in range(len(scenes)): fl.write(f"file 's{i}.mp4'\n")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-i",f"{workdir}/list.txt","-f","lavfi","-i","anullsrc=r=44100:cl=stereo",
        "-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-shortest",out_mp4+".tmp.mp4"], check=True)
    os.replace(out_mp4+".tmp.mp4", out_mp4)

if __name__ == "__main__":
    only = [int(a) for a in sys.argv[1:] if a.isdigit()]
    render_reel(SCENES, OUTRO, f"{D}/reel", f"{D}/out/reel_processo.mp4", only, "--preview" in sys.argv)
