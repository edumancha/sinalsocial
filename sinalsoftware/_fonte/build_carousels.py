import sys, os, base64
from playwright.sync_api import sync_playwright

D = os.path.dirname(os.path.abspath(__file__))
def b64(p): return "data:image/png;base64," + base64.b64encode(open(os.path.join(D, p), "rb").read()).decode()
MARK, LOGOH = b64("mark.png"), b64("logo_h_c.png")

GOLD = "linear-gradient(90deg,#8a5420 0%,#e2a93a 25%,#fce3a8 50%,#f6be3c 72%,#9a6226 100%)"

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#0a0a0a;font-family:'Poppins',sans-serif;color:#f3eee4;overflow:hidden;position:relative}}
.bg{{position:absolute;inset:0;background:
 radial-gradient(900px 700px at 100% 0%,rgba(246,190,60,.16),transparent 60%),
 radial-gradient(700px 600px at 0% 100%,rgba(138,84,32,.22),transparent 60%),#0a0a0a}}
.tri{{position:absolute;width:0;height:0;border-left:var(--s) solid transparent;border-right:var(--s) solid transparent;border-bottom:calc(var(--s)*1.7) solid rgba(246,190,60,.10)}}
.wrap{{position:absolute;inset:90px 90px 110px 90px;display:flex;flex-direction:column}}
.g{{background:{GOLD};-webkit-background-clip:text;background-clip:text;color:transparent}}
.bar{{height:6px;width:120px;background:{GOLD};border-radius:3px}}
.kicker{{font-family:'Montserrat';font-weight:700;letter-spacing:6px;font-size:26px;text-transform:uppercase;color:#e2b155}}
h1{{font-family:'Montserrat';font-weight:800;font-size:92px;line-height:1.04;letter-spacing:-1.5px}}
h2{{font-family:'Montserrat';font-weight:800;font-size:68px;line-height:1.08;letter-spacing:-1px}}
p{{font-size:38px;line-height:1.45;color:#d9d2c4;font-weight:400}}
p b{{color:#fce3a8;font-weight:600}}
.num{{font-family:'Montserrat';font-weight:900;font-size:230px;line-height:.85}}
.foot{{position:absolute;left:90px;right:90px;bottom:60px;display:flex;justify-content:space-between;align-items:center}}
.foot img{{height:58px}}
.foot .pg{{font-family:'Montserrat';font-weight:700;font-size:24px;color:#8f8573;letter-spacing:3px}}
.swipe{{font-family:'Montserrat';font-weight:700;font-size:28px;color:#f6be3c;letter-spacing:2px}}
.card{{border:1.5px solid rgba(246,190,60,.35);border-radius:28px;padding:34px 40px;background:rgba(255,255,255,.03)}}
.chips{{display:flex;flex-wrap:wrap;gap:18px}}
.chip{{border:1.5px solid rgba(246,190,60,.5);border-radius:60px;padding:16px 30px;font-size:32px;font-weight:500;color:#fce3a8}}
.btn{{display:inline-block;background:{GOLD};color:#1a1006;font-family:'Montserrat';font-weight:800;font-size:38px;padding:30px 50px;border-radius:70px}}
ul{{list-style:none}} li{{font-size:36px;line-height:1.35;margin:0 0 26px 0;padding-left:58px;position:relative;color:#e6dfd2}}
li:before{{content:'';position:absolute;left:0;top:10px;width:30px;height:30px;border-radius:50%;background:{GOLD}}}
"""

def page(body, n, total, swipe=True):
    foot_r = '<span class="swipe">ARRASTE →</span>' if swipe else ('' if total == 1 else f'<span class="pg">{n}/{total}</span>')
    return f"""<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="bg"></div>
<div class="tri" style="--s:60px;right:120px;top:70px"></div><div class="tri" style="--s:30px;right:60px;top:180px"></div>
{'<img src="'+MARK+'" style="position:absolute;right:-120px;bottom:120px;width:640px;opacity:.10">' if swipe else ''}<div class="wrap">{body}</div>
<div class="foot"><img src="{LOGOH}">{foot_r}</div></body></html>"""

def sinal_slide(i, title, text):
    return f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="num g">0{i}</div><div class="bar" style="margin:40px 0 44px"></div>
<h2>{title}</h2><p style="margin-top:34px">{text}</p></div>"""

C1 = [
 f"""<div class="kicker">Checklist rápido</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<h1>Seu site pode estar <span class="g">espantando clientes.</span></h1>
<div class="bar" style="margin:56px 0 44px"></div>
<p style="font-size:44px">5 sinais para conferir agora — e o que fazer com cada um.</p></div>""",
 sinal_slide(1, "Demora para abrir", "No celular, cada segundo de espera faz gente desistir antes de ver o que você vende. <b>Site lento é cliente indo para o concorrente.</b>"),
 sinal_slide(2, "Fica torto no celular", "A maior parte das visitas vem do celular. Texto miúdo, botão que não clica, imagem cortada: <b>a pessoa fecha e não volta.</b>"),
 sinal_slide(3, "Não tem como chamar você", "Sem botão de WhatsApp visível, telefone ou formulário simples, o interesse esfria. <b>Contato tem que estar a um toque.</b>"),
 sinal_slide(4, "Informação desatualizada", "Preço antigo, endereço errado, fotos de anos atrás, “© 2019” no rodapé. <b>Passa a impressão de empresa parada.</b>"),
 sinal_slide(5, "Não aparece no Google", "Se quem procura o seu serviço na sua cidade não te encontra, <b>seu site existe, mas ninguém chega até ele.</b>"),
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">E aí, quantos você marcou?</div>
<h1 style="margin-top:30px">Marcou 2 ou mais? <span class="g">Dá para resolver.</span></h1>
<p style="margin-top:44px">A Sinal Software cria e moderniza sites <b>rápidos, bonitos no celular e feitos para gerar contato.</b></p>
<div style="margin-top:60px"><span class="btn">Chame no WhatsApp · link na bio</span></div>
<p style="margin-top:40px;font-size:30px;color:#9d927f">Salve este post para revisar seu site depois.</p></div>""",
]

C2 = [
 f"""<div class="kicker">Para quem vive de delivery</div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<h1>Seu delivery ainda <span class="g">divide o lucro</span> com o app?</h1>
<div class="bar" style="margin:56px 0 44px"></div>
<p style="font-size:44px">Tenha o seu próprio sistema de pedidos, com a sua marca.</p></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">O problema</div><h2 style="margin:28px 0 50px">Nos aplicativos, quem manda <span class="g">não é você.</span></h2>
<ul><li>Uma parte de cada pedido fica com a plataforma</li><li>O cliente é do app — e o app mostra o concorrente ao lado</li><li>Você não controla regras, taxas nem a vitrine</li></ul></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">A solução</div><h2 style="margin:28px 0 40px">Seu <span class="g">site de pedidos</span>, no seu endereço.</h2>
<p>Cardápio online com a sua identidade e o seu domínio. O cliente pede direto com você e <b>o relacionamento fica com a sua empresa.</b></p>
<div class="card" style="margin-top:50px"><p style="font-size:34px">Mensalidade fixa. <b>Sem comissão por pedido.</b></p></div></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">O que vem no sistema</div><h2 style="margin:28px 0 46px">Feito para a <span class="g">rotina da cozinha.</span></h2>
<ul><li>Cardápio digital fácil de atualizar</li><li>Pedidos direto no painel, com impressão na cozinha</li><li>Controle de estoque opcional</li><li>Módulo garçom pelo celular, sem comanda de papel*</li><li>Financeiro para acompanhar o caixa*</li></ul>
<p style="font-size:26px;color:#8f8573;margin-top:10px">*Recursos do plano Premium</p></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Para quem é</div><h2 style="margin:28px 0 50px">Se você vende comida, <span class="g">serve para você.</span></h2>
<div class="chips"><span class="chip">Hamburguerias</span><span class="chip">Pizzarias</span><span class="chip">Lanchonetes</span><span class="chip">Marmitarias</span><span class="chip">Açaiterias</span><span class="chip">Restaurantes</span><span class="chip">Conveniências</span></div></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Já está rodando</div><h2 style="margin:28px 0 50px">Negócios reais <span class="g">já usam.</span></h2>
<div class="card"><p style="font-size:44px;font-family:Montserrat;font-weight:800;color:#fce3a8">Em Casa Lanches</p><p style="font-size:32px">Palhoça/SC · pedidos pelo próprio site</p></div>
<div class="card" style="margin-top:28px"><p style="font-size:44px;font-family:Montserrat;font-weight:800;color:#fce3a8">Select Lounge</p><p style="font-size:32px">Morro da Fumaça/SC · conveniência com delivery</p></div></div>""",
 f"""<div style="flex:1;display:flex;flex-direction:column;justify-content:center">
<div class="kicker">Planos</div>
<h1 style="margin-top:24px">A partir de <span class="g" style="white-space:nowrap">R$ 97/mês.</span></h1>
<p style="margin-top:40px">Três planos para o tamanho do seu negócio. <b>Implantação feita pela nossa equipe</b>, com o seu domínio.</p>
<div style="margin-top:60px"><span class="btn">Peça uma demonstração · link na bio</span></div></div>""",
]

def render(slides, prefix):
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
        n = len(slides)
        for i, s in enumerate(slides, 1):
            pg.set_content(page(s, i, n, swipe=(i == 1)), wait_until="load")
            pg.wait_for_timeout(150)
            pg.screenshot(path=f"{D}/out/{prefix}_{i:02d}.jpg", type="jpeg", quality=92)
        b.close()

def render_to(slides, outdir, prefix):
    os.makedirs(outdir, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
        n = len(slides)
        for i, s in enumerate(slides, 1):
            pg.set_content(page(s, i, n, swipe=(i == 1 and n > 1)), wait_until="load")
            pg.wait_for_timeout(150)
            pg.screenshot(path=f"{outdir}/{prefix}_{i:02d}.jpg" if n > 1 else f"{outdir}/{prefix}.jpg", type="jpeg", quality=92)
        b.close()

if __name__ == "__main__":
    os.makedirs(f"{D}/out", exist_ok=True)
    render(C1, "c1_sinais"); render(C2, "c2_delivery")
    print("ok")
