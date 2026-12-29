"""Carrossel em parceria (Collab) Sinal Software x Projete, 30/12/2026."""
import os, sys, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_carousels import render_to, LOGOH

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.abspath(os.path.join(D, "..", "..", "projeteconsorcio.investimento"))
OUT = os.path.abspath(os.path.join(D, "..", "2026-12-collab-projete"))

def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, "rb").read()).decode()

FOTO = b64(os.path.join(D, "projete-dupla-escritorio.jpg"), "image/jpeg")
PLOGO = b64(f"{P}/_fonte/projete-logo-oficial.png", "image/png")
POSTS = [b64(f"{P}/{f}", "image/jpeg") for f in (
    "2026-12-lancamento/post01-quem-somos.jpg",
    "2026-12-lancamento/post03-consorcio-x-financiamento.jpg",
    "2026-12-ano-novo/post05-formas-de-contemplacao.jpg")]

LOGOS = f"""<div style="display:flex;align-items:center;gap:34px">
<img src="{LOGOH}" style="height:70px"><span class="g" style="font-family:Montserrat;font-weight:800;font-size:44px">×</span>
<img src="{PLOGO}" style="height:96px"></div>"""

SLIDES = [
 f"""<style>img[style*="opacity:.10"]{{display:none}}</style><div style="position:absolute;left:-90px;right:-90px;top:-90px;bottom:-110px;overflow:hidden">
<img src="{FOTO}" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,10,0) 0%,rgba(10,10,10,0) 52%,rgba(10,10,10,.85) 72%,#0a0a0a 88%)"></div></div>
<div style="flex:1"></div>
<div style="position:relative;z-index:1">
<div class="kicker">Novo parceiro</div>
<h1 style="margin-top:18px;font-size:76px">Bem-vinda, <span class="g">Projete!</span></h1>
<p style="margin-top:22px;font-size:36px;margin-bottom:40px">Consórcios e Investimentos agora com a gestão do Instagram pela Sinal Software.</p></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Quem é a Projete</div>
<img src="{PLOGO}" style="width:560px;margin:46px 0 30px">
<h2>Consórcio com <span class="g">estratégia</span>,<br>de Criciúma/SC<br>para todo o Brasil.</h2>
<p style="margin-top:34px">A Projete monta o plano de consórcio certo para cada objetivo, seja carro, imóvel ou patrimônio, <b>e acompanha o cliente até a contemplação.</b></p></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">O desafio</div>
<h2 style="margin:28px 0 50px">Fazer o Instagram virar <span class="g">canal de negócios.</span></h2>
<ul><li>Mais gente da região conhecendo a Projete</li><li>Conteúdo que explica consórcio de um jeito simples</li><li>Mais conversas começando no WhatsApp</li></ul></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">O que estamos fazendo</div>
<h2 style="margin:28px 0 46px">Gestão completa, <span class="g">do plano ao relatório.</span></h2>
<ul><li>Estratégia e calendário de posts</li><li>Artes e carrosséis no padrão da marca</li><li>Reels com a equipe da Projete</li><li>Publicação nos melhores horários</li><li>Relatório semanal de resultados</li></ul></div>""",
 f"""<div class="kicker">Bastidores</div>
<h2 style="margin-top:24px">Alguns posts que <span class="g">já estão no ar</span></h2>
<div style="flex:1;position:relative;margin-top:20px">
<img src="{POSTS[1]}" style="position:absolute;width:420px;left:-10px;top:120px;transform:rotate(-7deg);border-radius:18px;box-shadow:0 20px 50px rgba(0,0,0,.6);border:2px solid rgba(246,190,60,.4)">
<img src="{POSTS[2]}" style="position:absolute;width:420px;right:-10px;top:120px;transform:rotate(7deg);border-radius:18px;box-shadow:0 20px 50px rgba(0,0,0,.6);border:2px solid rgba(246,190,60,.4)">
<img src="{POSTS[0]}" style="position:absolute;width:470px;left:50%;top:60px;transform:translateX(-50%);border-radius:18px;box-shadow:0 24px 60px rgba(0,0,0,.7);border:2px solid rgba(246,190,60,.6)">
</div>
<p style="font-size:30px;text-align:center">Veja todos em <b>@projeteconsorcio.investimento</b></p>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Para a sua empresa</div>
<h2 style="margin:28px 0 46px">Gestão de redes sociais <span class="g">da Sinal Software</span></h2>
<ul><li>Conteúdo planejado para o seu público</li><li>Artes, carrosséis e Reels com a sua identidade</li><li>Publicação e acompanhamento dos números</li><li>Tráfego pago, quando fizer sentido</li></ul>
<div class="card" style="margin-top:20px"><p style="font-size:34px">Você aprova <b>cada post antes de ir ao ar.</b></p></div></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Vamos juntos em 2027</div>
<h1 style="margin-top:30px">Quer o mesmo para a <span class="g">sua empresa?</span></h1>
<div style="margin-top:56px"><span class="btn">Fale com a gente · link na bio</span></div>
<div style="margin-top:80px">{LOGOS}</div>
<p style="margin-top:30px;font-size:30px;color:#9d927f">Conheça a Projete: @projeteconsorcio.investimento</p></div>""",
]

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else OUT
    render_to(SLIDES, out, "c8_collab_projete")
    print("ok")
