"""Semana 2 (18 a 24/12/2026) do @sinalsoftware.
Uso: python3 build_semana2.py [--preview]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_carousels import render_to, MARK
import build_reel as R

D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(D, "..", "2026-12-semana2"))

def item(i, title, text):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Fator {i} de 5</div>
<div class="num g" style="margin-top:20px">0{i}</div><div class="bar" style="margin:40px 0 44px"></div>
<h2>{title}</h2><p style="margin-top:34px">{text}</p></div>"""

PRECO = [
 """<div class="kicker">Antes de pedir orçamento</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<h1>Por que um site custa <span class="g">10 vezes mais</span> que outro?</h1>
<div class="bar" style="margin:56px 0 44px"></div>
<p style="font-size:44px">Os 5 fatores que definem o preço — e como comparar propostas sem cair no barato que sai caro.</p></div>""",
 item(1, "O tipo de projeto", "Uma página de vendas, um site institucional, uma loja virtual e um sistema sob medida <b>têm níveis de trabalho bem diferentes.</b>"),
 item(2, "Páginas e conteúdo", "Quantas páginas, quem escreve os textos, quem produz as fotos. <b>Conteúdo pronto deixa o projeto mais rápido e mais barato.</b>"),
 item(3, "Funcionalidades", "Formulário, agendamento, área do cliente, pagamento online, integração com WhatsApp. <b>Cada recurso é trabalho a mais.</b>"),
 item(4, "Design", "Um modelo pronto adaptado custa menos. <b>Um layout exclusivo, com a cara da sua marca, exige mais horas de criação.</b>"),
 item(5, "O que vem junto", "Hospedagem, domínio, certificado de segurança, Google, suporte. <b>Se a proposta não fala disso, pergunte antes de fechar.</b>"),
 """<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Na Sinal Software</div>
<h1 style="margin-top:30px">Orçamento <span class="g">claro, item por item.</span></h1>
<p style="margin-top:44px">Você sabe exatamente o que está pagando, <b>o prazo de cada etapa e o que fica com você no final.</b></p>
<div style="margin-top:60px"><span class="btn">Peça o seu · link na bio</span></div>
<p style="margin-top:40px;font-size:30px;color:#9d927f">Salve este post para usar quando for pedir orçamento.</p></div>""",
]

NATAL = [f"""<img src="{MARK}" style="position:absolute;left:50%;top:40px;transform:translateX(-50%);width:420px;opacity:.95">
<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;text-align:center;padding-bottom:40px">
<div class="kicker">Boas festas</div>
<h1 style="margin-top:30px;font-size:88px">Obrigado por <span class="g">cada projeto</span> em 2026.</h1>
<div class="bar" style="margin:50px auto 44px"></div>
<p style="font-size:42px">Que 2027 venha com novas ideias saindo do papel. <b>Conte com a gente para a sua.</b></p>
<p style="margin-top:40px;font-size:34px;color:#e2b155;font-family:Montserrat;font-weight:700;letter-spacing:2px">Feliz Natal e um próspero Ano Novo!</p></div>"""]

# Reel: o texto do gancho aparece já no primeiro quadro (sem fade e sem atraso)
def rstep(n, title, text):
    return f"""<div class="kicker up" style="animation-delay:0s">Tarefa {n} de 3</div>
<h2 class="up" style="margin-top:36px;animation-delay:.1s;font-size:84px">{title}</h2>
<div class="bar grow" style="margin:50px 0;animation-delay:.3s"></div>
<p class="up" style="animation-delay:.5s;font-size:50px"><span class="g" style="font-family:Montserrat;font-weight:800">Automatize:</span> {text}</p>"""

HOOK = """<h1 style="font-size:124px">Você ainda faz <span class="g">isso na mão?</span></h1>
<p class="up" style="margin-top:60px;animation-delay:.6s;font-size:52px">3 tarefas que um sistema faz por você.</p>"""

SCENES = [
 (2.6, HOOK, None),
 (3.4, rstep(1, "Responder as mesmas perguntas no WhatsApp", "respostas prontas e encaminhamento <b>para a pessoa certa.</b>"), 1),
 (3.4, rstep(2, "Copiar contatos para a planilha", "o lead do site e do Instagram <b>cai direto no seu CRM.</b>"), 2),
 (3.4, rstep(3, "Lembrar cliente de pagamento e horário", "lembretes automáticos <b>por WhatsApp ou e-mail.</b>"), 3),
 (3.6, None, None),
]
OUTRO = f"""<html><head><meta charset="utf-8"><style>{R.css(3.6)}</style></head><body><div class="bg"></div>
<div class="scene" style="display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:200px">
<img class="up" src="{R.FULL}" style="width:560px;animation-delay:.1s">
<p class="up" style="margin-top:70px;text-align:center;font-size:50px;padding:0 90px;animation-delay:.5s">A Sinal Software monta <b>automações para a sua rotina.</b></p>
<div class="up" style="margin-top:50px;animation-delay:.8s"><span class="btn">Fale com a gente · link na bio</span></div>
</div></body></html>"""
# o reel tem 3 tarefas: ajustar os pontos de progresso para 3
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
        render_to(PRECO, OUT, "c3_preco")
        render_to(NATAL, OUT, "p4_natal")
    R.render_reel(SCENES, OUTRO, "/tmp/reel2",
                  os.path.join(OUT, "reel_automacoes.mp4"), preview=prev, fade_in_first=False)
    print("ok")
