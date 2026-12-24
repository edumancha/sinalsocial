"""Semana 3 (28 a 31/12/2026) do @sinalsoftware.
Uso: python3 build_semana3.py [--preview]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_carousels import render_to, MARK
import build_reel as R

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(D, "..", "2026-12-semana3"))

def check(i, title, text):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Item {i} de 5</div>
<div style="display:flex;align-items:center;gap:36px;margin-top:30px">
<div style="width:120px;height:120px;border-radius:26px;border:4px solid #f6be3c;display:flex;align-items:center;justify-content:center;font-family:Montserrat;font-weight:900;font-size:80px;color:#f6be3c">✓</div>
<div class="num g" style="font-size:160px">0{i}</div></div>
<div class="bar" style="margin:46px 0 44px"></div>
<h2>{title}</h2><p style="margin-top:34px">{text}</p></div>"""

CHECKLIST = [
 """<div class="kicker">Planejamento 2027</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<h1>Checklist digital para <span class="g">começar 2027</span> no lucro</h1>
<div class="bar" style="margin:56px 0 44px"></div>
<p style="font-size:44px">5 itens para revisar na sua empresa antes de janeiro.</p></div>""",
 check(1, "Site atualizado", "Preços, serviços, fotos e contatos de 2026? <b>Revise tudo e deixe o botão de WhatsApp à vista.</b>"),
 check(2, "Perfil no Google em dia", "Horário de fim de ano, endereço e fotos novas. <b>É ali que o cliente da sua cidade te encontra primeiro.</b>"),
 check(3, "Atendimento sem gargalo", "Respostas prontas para as perguntas de sempre. <b>Ninguém espera horas por um orçamento em 2027.</b>"),
 check(4, "Dados num lugar só", "Clientes, vendas e pedidos fora das planilhas soltas. <b>Decidir fica mais fácil quando os números estão juntos.</b>"),
 check(5, "Uma meta digital clara", "Mais pedidos online, mais orçamentos pelo site, mais seguidores? <b>Escolha uma e acompanhe todo mês.</b>"),
 """<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Ficou algum item em aberto?</div>
<h1 style="margin-top:30px">A gente ajuda a <span class="g">riscar da lista.</span></h1>
<p style="margin-top:44px">Sites, sistemas, automações e marketing digital, <b>com planejamento e entrega por etapas.</b></p>
<div style="margin-top:60px"><span class="btn">Fale com a gente · link na bio</span></div>
<p style="margin-top:40px;font-size:30px;color:#9d927f">Salve e revise com a sua equipe em janeiro.</p></div>""",
]

ANONOVO = [f"""<img src="{MARK}" style="position:absolute;left:50%;top:10px;transform:translateX(-50%);width:260px;opacity:.95">
<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;padding-bottom:40px">
<div class="num g" style="font-size:250px">2027</div>
<h1 style="margin-top:20px;font-size:84px">Que venha um ano de <span class="g">ideias no ar.</span></h1>
<div class="bar" style="margin:50px auto 44px"></div>
<p style="font-size:40px">Obrigado por confiar seus projetos à Sinal Software. <b>Seguimos juntos no próximo capítulo.</b></p>
<p style="margin-top:40px;font-size:34px;color:#e2b155;font-family:Montserrat;font-weight:700;letter-spacing:2px">Feliz Ano Novo!</p></div>"""]

def rstep(n, title, text):
    return f"""<div class="kicker up" style="animation-delay:0s">Decisão {n} de 3</div>
<h2 class="up" style="margin-top:36px;animation-delay:.1s;font-size:88px">{title}</h2>
<div class="bar grow" style="margin:50px 0;animation-delay:.3s"></div>
<p class="up" style="animation-delay:.5s;font-size:50px">{text}</p>"""

HOOK = """<h1 style="font-size:120px">2027 começa <span class="g">em dias.</span></h1>
<p class="up" style="margin-top:60px;animation-delay:.5s;font-size:54px">3 decisões que separam quem cresce de quem fica parado.</p>"""

SCENES = [
 (2.8, HOOK, None),
 (3.4, rstep(1, "Ser encontrado", "Site rápido e perfil no Google atualizado. <b>Quem não aparece, não vende.</b>"), 1),
 (3.4, rstep(2, "Responder rápido", "Automatize o atendimento. <b>O primeiro a responder costuma levar o cliente.</b>"), 2),
 (3.4, rstep(3, "Medir resultados", "Vendas e clientes num sistema só. <b>O que não é medido não melhora.</b>"), 3),
 (3.6, None, None),
]
OUTRO = f"""<html><head><meta charset="utf-8"><style>{R.css(3.6)}</style></head><body><div class="bg"></div>
<div class="scene" style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:200px">
<img class="up" src="{R.FULL}" style="width:560px;animation-delay:.1s">
<p class="up" style="margin-top:70px;text-align:center;font-size:50px;padding:0 90px;animation-delay:.5s">Vamos planejar o <b>seu 2027 digital?</b></p>
<div class="up" style="margin-top:50px;animation-delay:.8s"><span class="btn">Fale com a gente · link na bio</span></div>
</div></body></html>"""

R_doc = R.doc
def doc3(body, dur, step=None):
    h = R_doc(body, dur, None)
    if step:
        dots = '<div class="steps">' + "".join(f'<div class="dot {"on" if i<=step else ""}"></div>' for i in range(1,4)) + '</div>'
        h = h.replace('<div class="scene">', '<div class="scene">' + dots, 1)
    return h
R.doc = doc3

if __name__ == "__main__":
    prev = "--preview" in sys.argv
    if not prev:
        render_to(CHECKLIST, OUT, "c5_checklist2027")
        render_to(ANONOVO, OUT, "p6_anonovo")
    R.render_reel(SCENES, OUTRO, "/tmp/reel3", os.path.join(OUT, "reel_2027.mp4"), preview=prev, fade_in_first=False)
    print("ok")
