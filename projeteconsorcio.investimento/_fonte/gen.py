import json, os, datetime
ROOT = "/home/claude/projete/out"
P = os.path.join(ROOT, "project")
os.makedirs(P, exist_ok=True)
LOGO = "/_blob/3507ae23e68672f65e068a6eef55d507"
BLK, GOLD, GOLD2, IVORY, TXT, MUTED, DGOLD = "#0E0D0B", "#D4AF5A", "#E8CF8E", "#F4EFE6", "#EFE9DC", "#BDB5A4", "#6B4F12"
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&amp;family=Playfair+Display:wght@600;700&amp;display=swap" rel="stylesheet">'
WA = '<svg aria-hidden="true" width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.6 7.3L3 20l1.3-5.1A8.4 8.4 0 1 1 21 11.5z"></path><path d="M9 9.5c.3 1.8 1.7 3.6 3.6 4.4"></path></svg>'
HF = "font-family: 'Playfair Display', Georgia, serif"


def header(dark=True):
    if dark:
        logo = f'<img src="{LOGO}" alt="Projete Consórcios e Investimentos" style="height: 100px; width: auto; display: block">'
    else:
        logo = f'<div style="background: {BLK}; border-radius: 18px; padding: 14px 22px; display: flex"><img src="{LOGO}" alt="Projete Consórcios e Investimentos" style="height: 78px; width: auto; display: block"></div>'
    c = MUTED if dark else "#5E574B"
    return f'<div style="display: flex; justify-content: space-between; align-items: center">{logo}<span style="font-size: 24px; color: {c}; letter-spacing: 0.5px">@projeteconsorcio.investimento</span></div>'


def footer(dark=True):
    c = TXT if dark else BLK
    m = MUTED if dark else "#5E574B"
    ic = GOLD if dark else DGOLD
    line = "rgba(212,175,90,0.45)" if dark else "rgba(107,79,18,0.35)"
    return (f'<div style="border-top: 1px solid {line}; padding-top: 26px; display: flex; justify-content: space-between; align-items: center">'
            f'<div style="display: flex; align-items: center; gap: 14px">{WA.format(c=ic)}<span style="font-size: 30px; font-weight: 600; color: {c}">(48) 99951-7981</span></div>'
            f'<span style="font-size: 24px; color: {m}">Criciúma/SC</span></div>')


def art(name, title, main, dark=True, justify="center"):
    bg = BLK if dark else IVORY
    fg = TXT if dark else BLK
    frame = "rgba(212,175,90,0.35)" if dark else "rgba(107,79,18,0.3)"
    html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0}}
a{{color:{GOLD}}}a:hover{{color:{GOLD2}}}
</style>
</helmet>
<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 72px; position: relative; background: {bg}; color: {fg}; font-family: Montserrat, Arial, sans-serif; display: flex; flex-direction: column; gap: 36px">
<div aria-hidden="true" style="position: absolute; top: 28px; left: 28px; right: 28px; bottom: 28px; border: 1px solid {frame}; border-radius: 6px; pointer-events: none"></div>
{header(dark)}
<div style="flex-grow: 1; display: flex; flex-direction: column; justify-content: {justify}; gap: 32px">
{main}
</div>
{footer(dark)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
    open(os.path.join(P, name), "w").write(html)


def eyebrow(t, dark=True):
    return f'<div style="font-size: 26px; font-weight: 600; letter-spacing: 6px; color: {GOLD if dark else DGOLD}">{t}</div>'


# 01 Quem somos
art("Main.dc.html", "01 Quem somos", f'''
<img src="/_blob/a020b828ce0d60c5889e6ee26e7cff2b" alt="A dupla de consultores da Projete" style="width: 100%; height: 430px; border-radius: 22px; object-fit: cover; object-position: 50% 0%; display: block">
{eyebrow("PLANEJAMENTO INTELIGENTE")}
<h1 style="margin: 0; {HF}; font-size: 74px; line-height: 1.08; font-weight: 700; color: {TXT}">Seu carro, sua casa e seu patrimônio. <span style="color: {GOLD}">Com estratégia.</span></h1>
<p style="margin: 0; font-size: 31px; line-height: 1.45; color: {MUTED}">Somos a Projete, de Criciúma/SC. Montamos o plano de consórcio certo para o seu objetivo e acompanhamos você até a contemplação.</p>
''')

# 02a capa (ivory)
art("P02a-capa.dc.html", "02a Carrossel capa", f'''
{eyebrow("CONSÓRCIO DESCOMPLICADO", False)}
<h1 style="margin: 0; {HF}; font-size: 132px; line-height: 1.0; font-weight: 700; color: {BLK}">Consórcio em <span style="color: {DGOLD}">4 passos</span></h1>
<p style="margin: 0; font-size: 38px; line-height: 1.4; color: #3D382F">Entenda de vez como funciona e por que ele pode sair muito mais barato que um financiamento.</p>
<div style="align-self: flex-start; background: {BLK}; color: {GOLD2}; font-size: 28px; font-weight: 600; padding: 20px 34px; border-radius: 999px; display: flex; align-items: center; gap: 14px">Arraste para o lado<svg aria-hidden="true" width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{GOLD2}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"></path><path d="M13 6l6 6-6 6"></path></svg></div>
''', dark=False)


def step(n, t, d, dark=True):
    c = GOLD if dark else DGOLD
    tc = TXT if dark else BLK
    dc = MUTED if dark else "#4A443A"
    return (f'<div style="display: flex; gap: 30px; align-items: flex-start">'
            f'<div style="flex-shrink: 0; width: 76px; height: 76px; border-radius: 50%; border: 2px solid {c}; color: {c}; display: flex; align-items: center; justify-content: center; {HF}; font-size: 38px; font-weight: 700">{n}</div>'
            f'<div style="display: flex; flex-direction: column; gap: 8px"><div style="font-size: 36px; font-weight: 700; color: {tc}">{t}</div><div style="font-size: 28px; line-height: 1.4; color: {dc}">{d}</div></div></div>')


# 02b passos
art("P02b-passos.dc.html", "02b Carrossel passos", f'''
<h2 style="margin: 0; {HF}; font-size: 64px; line-height: 1.1; font-weight: 700; color: {TXT}">Como funciona, <span style="color: {GOLD}">passo a passo</span></h2>
<div style="display: flex; flex-direction: column; gap: 38px">
{step(1, "Escolha o crédito", "Carro, imóvel ou investimento: você define o valor da carta e o prazo que cabe no bolso.")}
{step(2, "Pague as parcelas mensais", "Sem juros. Você paga a taxa de administração, diluída ao longo do plano.")}
{step(3, "Seja contemplado", "Por sorteio, todo mês, ou por lance, para antecipar a conquista.")}
{step(4, "Use a carta de crédito", "Compre à vista o bem que escolheu, com poder de negociação.")}
</div>
''')


def cmpcard(title, rows, hi):
    border = f"2px solid {GOLD}" if hi else "1px solid #3A352C"
    bg = "#17150F" if hi else "transparent"
    tc = GOLD if hi else MUTED
    vc = TXT if hi else MUTED
    items = "".join(f'<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 24px; font-weight: 600; letter-spacing: 3px; color: {tc}">{l}</div><div style="font-size: 29px; line-height: 1.35; color: {vc}">{v}</div></div>' for l, v in rows)
    return f'<div style="flex: 1 1 0; min-width: 0; box-sizing: border-box; border: {border}; background: {bg}; border-radius: 22px; padding: 34px; display: flex; flex-direction: column; gap: 24px"><div style="{HF}; font-size: 42px; font-weight: 700; color: {TXT if hi else MUTED}">{title}</div>{items}</div>'


art("P03-comparativo.dc.html", "03 Consórcio x Financiamento", f'''
<h1 style="margin: 0; {HF}; font-size: 72px; line-height: 1.08; font-weight: 700; color: {TXT}">Consórcio <span style="color: {GOLD}">x</span> Financiamento</h1>
<div style="display: flex; gap: 28px">
{cmpcard("Consórcio", [("JUROS", "Não tem"), ("ENTRADA", "Não exige"), ("QUANDO RECEBE", "Na contemplação, por sorteio ou lance"), ("IDEAL PARA", "Quem planeja e quer pagar menos")], True)}
{cmpcard("Financiamento", [("JUROS", "Tem, e pesam no valor final"), ("ENTRADA", "Normalmente exige"), ("QUANDO RECEBE", "Logo após a aprovação"), ("IDEAL PARA", "Quem precisa do bem imediatamente")], False)}
</div>
''')


def flowcard(n, t, d):
    return (f'<div style="background: #FFFFFF; border: 1px solid rgba(107,79,18,0.25); border-radius: 22px; padding: 30px 34px; display: flex; gap: 28px; align-items: center">'
            f'<div style="flex-shrink: 0; {HF}; font-size: 64px; font-weight: 700; color: {DGOLD}; width: 56px">{n}</div>'
            f'<div style="display: flex; flex-direction: column; gap: 6px"><div style="font-size: 34px; font-weight: 700; color: {BLK}">{t}</div><div style="font-size: 28px; line-height: 1.4; color: #4A443A">{d}</div></div></div>')


art("P04-alavancagem.dc.html", "04 Alavancagem patrimonial", f'''
{eyebrow("ALAVANCAGEM PATRIMONIAL", False)}
<h1 style="margin: 0; {HF}; font-size: 76px; line-height: 1.06; font-weight: 700; color: {BLK}">Seu patrimônio <span style="color: {DGOLD}">trabalhando por você</span></h1>
<div style="display: flex; flex-direction: column; gap: 20px">
{flowcard(1, "Contemplação", "Você usa a carta de crédito para comprar um imóvel à vista.")}
{flowcard(2, "Renda", "O imóvel alugado passa a gerar uma renda todo mês.")}
{flowcard(3, "Efeito bola de neve", "Essa renda ajuda a pagar as parcelas e a planejar a próxima carta.")}
</div>
<p style="margin: 0; font-size: 24px; line-height: 1.4; color: #5E574B">Estratégia de planejamento. O resultado depende do imóvel, do aluguel e do plano escolhido.</p>
''', dark=False)


def formcard(t, d):
    return (f'<div style="border: 1px solid #3A352C; border-left: none; background: #17150F; border-radius: 22px; padding: 32px 36px; display: flex; flex-direction: column; gap: 10px">'
            f'<div style="{HF}; font-size: 44px; font-weight: 700; color: {GOLD}">{t}</div><div style="font-size: 29px; line-height: 1.4; color: {TXT}">{d}</div></div>')


art("P05-contemplacao.dc.html", "05 Formas de contemplação", f'''
<h1 style="margin: 0; {HF}; font-size: 72px; line-height: 1.08; font-weight: 700; color: {TXT}">3 formas de ser <span style="color: {GOLD}">contemplado</span></h1>
<div style="display: flex; flex-direction: column; gap: 22px">
{formcard("Sorteio", "Todo mês, nas assembleias. Todos os participantes em dia concorrem.")}
{formcard("Lance livre", "Você oferece um valor para antecipar a contemplação. O maior lance vence.")}
{formcard("Lance embutido", "Parte do lance sai da própria carta de crédito, sem tirar tudo do bolso.")}
</div>
<p style="margin: 0; font-size: 29px; line-height: 1.4; color: {MUTED}">Qual lance faz sentido para você? <span style="color: {GOLD2}; font-weight: 600">Chama no WhatsApp.</span></p>
''')

art("P06-mito.dc.html", "06 Mito ou verdade", f'''
<div style="align-self: flex-start; border: 4px solid {DGOLD}; color: {DGOLD}; font-size: 64px; font-weight: 700; letter-spacing: 10px; padding: 10px 34px; border-radius: 14px; transform: rotate(-4deg)">MITO</div>
<h1 style="margin: 0; {HF}; font-size: 82px; line-height: 1.1; font-weight: 700; color: {BLK}">“Consórcio é só para quem não tem pressa.”</h1>
<p style="margin: 0; font-size: 34px; line-height: 1.45; color: #3D382F">Com uma estratégia de lance bem planejada, dá para antecipar a contemplação. O segredo é escolher o grupo e o plano certos, e é isso que a gente monta com você.</p>
<div style="align-self: flex-start; background: {BLK}; color: {GOLD2}; font-size: 28px; font-weight: 600; padding: 20px 34px; border-radius: 999px">Fale com a Projete</div>
''', dark=False)


def simcard(cred, parc):
    return (f'<div style="border: 1px solid #3A352C; background: #17150F; border-radius: 22px; padding: 28px 36px; display: flex; justify-content: space-between; align-items: center; gap: 24px">'
            f'<div style="display: flex; flex-direction: column; gap: 4px"><div style="font-size: 24px; font-weight: 600; letter-spacing: 3px; color: {MUTED}">CRÉDITO</div><div style="{HF}; font-size: 54px; font-weight: 700; color: {TXT}">R$ {cred}</div></div>'
            f'<div style="display: flex; flex-direction: column; gap: 4px; align-items: flex-end"><div style="font-size: 24px; font-weight: 600; letter-spacing: 3px; color: {GOLD}">MEIA PARCELA</div><div style="font-size: 46px; font-weight: 700; color: {GOLD2}">R$ {parc}</div></div></div>')


art("P07-simulacao.dc.html", "07 Simulação 2027", f'''
<h1 style="margin: 0; {HF}; font-size: 72px; line-height: 1.08; font-weight: 700; color: {TXT}">Quanto você quer conquistar em <span style="color: {GOLD}">2027?</span></h1>
<div style="display: flex; flex-direction: column; gap: 18px">
{simcard("100.000", "253,70")}
{simcard("200.000", "507,00")}
{simcard("500.000", "1.268,00")}
</div>
<p style="margin: 0; font-size: 24px; line-height: 1.4; color: {MUTED}">Simulação ilustrativa [CONFIRMAR GRUPO E VALORES ATUAIS]. Valores sujeitos a alteração e às regras do grupo.</p>
<div style="align-self: flex-start; background: {GOLD}; color: {BLK}; font-size: 30px; font-weight: 700; padding: 22px 38px; border-radius: 999px">Simule o seu no WhatsApp</div>
''')

art("P08-contemplado.dc.html", "08 Contemplado do mês", f'''
{eyebrow("CONTEMPLAÇÃO DO MÊS")}
<div data-picture-slot style="width: 100%; height: 560px; border-radius: 22px; background: #1E1B16; color: {MUTED}; display: flex; align-items: center; justify-content: center; font-size: 26px">Foto do cliente com a chave</div>
<h1 style="margin: 0; {HF}; font-size: 72px; line-height: 1.08; font-weight: 700; color: {TXT}">Parabéns, <span style="color: {GOLD}">[NOME DO CLIENTE]!</span></h1>
<p style="margin: 0; font-size: 31px; line-height: 1.45; color: {MUTED}">Contemplado com a carta de [VALOR DO CRÉDITO] para conquistar [O BEM]. Planejamento que vira realidade.</p>
''')


STAR = f'<svg aria-hidden="true" width="120" height="120" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="0.8" stroke-linejoin="round"><path d="M12 2.5l2.6 6.1 6.6.6-5 4.4 1.5 6.5L12 16.7l-5.7 3.4 1.5-6.5-5-4.4 6.6-.6z"></path></svg>'
art("P09-natal.dc.html", "09 Feliz Natal", f'''
<div style="display: flex; flex-direction: column; align-items: center; text-align: center; gap: 34px">
{STAR}
{eyebrow("BOAS FESTAS")}
<h1 style="margin: 0; {HF}; font-size: 150px; line-height: 1.0; font-weight: 700; color: {TXT}">Feliz <span style="color: {GOLD}">Natal</span></h1>
<div aria-hidden="true" style="width: 160px; height: 2px; background: {GOLD}"></div>
<p style="margin: 0; font-size: 34px; line-height: 1.5; color: {TXT}; max-width: 820px">Que este Natal traga paz, saúde e a realização de muitos sonhos para você e sua família.</p>
<p style="margin: 0; font-size: 30px; line-height: 1.5; color: {MUTED}; max-width: 820px">Obrigado pela confiança em 2026. Em 2027, seguimos juntos projetando o seu futuro.</p>
<div style="{HF}; font-size: 40px; font-weight: 600; color: {GOLD2}">Equipe Projete</div>
</div>
''')


# 10 Ano Novo (foto full-bleed, sem cabeçalho: a logo já está na foto)
_an = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>10 Feliz 2027</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0}}
a{{color:{GOLD}}}a:hover{{color:{GOLD2}}}
</style>
</helmet>
<div style="width: 1080px; height: 1350px; position: relative; overflow: hidden; background: {BLK}; color: {TXT}; font-family: Montserrat, Arial, sans-serif">
<img src="/_blob/e8e2e2717e490a502a6ca5d5b144c14f" alt="A dupla de consultores da Projete em frente à logo dourada" style="position: absolute; top: 0; left: 0; width: 1080px; height: 1440px; object-fit: cover; display: block">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: 0; height: 620px; background: linear-gradient(to bottom, rgba(14,13,11,0) 0%, rgba(14,13,11,0.88) 38%, rgba(14,13,11,0.97) 100%)"></div>
<div aria-hidden="true" style="position: absolute; top: 28px; left: 28px; right: 28px; bottom: 28px; border: 1px solid rgba(212,175,90,0.45); border-radius: 6px; pointer-events: none"></div>
<div style="position: absolute; left: 72px; right: 72px; bottom: 72px; display: flex; flex-direction: column; gap: 26px">
<div style="font-size: 26px; font-weight: 600; letter-spacing: 6px; color: {GOLD}">FELIZ ANO NOVO</div>
<h1 style="margin: 0; {HF}; font-size: 128px; line-height: 1.0; font-weight: 700; color: {TXT}">Feliz <span style="color: {GOLD}">2027!</span></h1>
<p style="margin: 0; font-size: 32px; line-height: 1.45; color: {TXT}">Que o novo ano traga planos realizados e muitas conquistas. Seguimos juntos projetando o seu futuro.</p>
{footer(True)}
</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1350}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""
open(os.path.join(P, "P10-anonovo.dc.html"), "w").write(_an)

# ---------- canvas.json ----------
boards_list = [
    ("Main.dc.html", "01 · Quem somos"),
    ("P02a-capa.dc.html", "02a · Carrossel: capa"),
    ("P02b-passos.dc.html", "02b · Carrossel: passos"),
    ("P03-comparativo.dc.html", "03 · Consórcio x Financiamento"),
    ("P04-alavancagem.dc.html", "04 · Alavancagem patrimonial"),
    ("P05-contemplacao.dc.html", "05 · Formas de contemplação"),
    ("P06-mito.dc.html", "06 · Mito ou verdade"),
    ("P07-simulacao.dc.html", "07 · Simulação 2027"),
    ("P08-contemplado.dc.html", "08 · Contemplado do mês (modelo)"),
    ("P09-natal.dc.html", "09 · Feliz Natal (24/12)"),
    ("P10-anonovo.dc.html", "10 · Feliz 2027 (31/12)"),
]
TAGS = "#consorcio #consorcioimobiliario #consorciodeautomovel #criciuma #criciumasc #sulcatarinense #planejamentofinanceiro #projeteconsorcio"
captions = {
    "Main.dc.html": "LEGENDA 01\nPrazer, somos a Projete! 👋\nAqui em Criciúma, ajudamos você a conquistar carro, casa e patrimônio com planejamento, sem os juros do financiamento.\nA gente estuda o seu objetivo, monta o plano de consórcio ideal e acompanha cada etapa até a contemplação.\n📲 Chama no WhatsApp: link na bio.\n" + TAGS,
    "P02a-capa.dc.html": "LEGENDA 02 (carrossel)\nAinda tem dúvida de como o consórcio funciona? Em 4 passos você entende tudo 👉\nSalve este post para consultar depois e mande para quem está pensando em financiar.\nFicou alguma dúvida? Comenta aqui que a gente responde!\n" + TAGS,
    "P03-comparativo.dc.html": "LEGENDA 03\nConsórcio ou financiamento: qual escolher?\nSe você precisa do bem hoje, o financiamento resolve, mas cobra caro por isso. Se você pode se planejar, o consórcio costuma sair bem mais em conta.\nQuer ver a diferença com os seus números? Pede uma simulação no WhatsApp.\n" + TAGS,
    "P04-alavancagem.dc.html": "LEGENDA 04\nVocê já ouviu falar em alavancagem patrimonial? 🏢\nÉ usar o consórcio de forma estratégica: a carta compra um imóvel, o aluguel ajuda a pagar as parcelas e o patrimônio vai crescendo.\nCada caso precisa de um plano. Vamos montar o seu?\n" + TAGS,
    "P05-contemplacao.dc.html": "LEGENDA 05\nSorteio, lance livre ou lance embutido: você sabia que existem 3 jeitos de ser contemplado? 🎯\nCom a estratégia certa, dá para antecipar a conquista. Fale com a gente e descubra o melhor caminho para você.\n" + TAGS,
    "P06-mito.dc.html": "LEGENDA 06\nMITO! ❌ Consórcio não é só para quem pode esperar.\nCom planejamento de lance, muita gente é contemplada bem antes do fim do plano.\nQual outro mito você já ouviu sobre consórcio? Conta nos comentários 👇\n" + TAGS,
    "P07-simulacao.dc.html": "LEGENDA 07\n2027 está chegando. Qual é a sua meta? 🚗🏡\nCréditos a partir de R$ 100 mil com meia parcela até a contemplação [CONFIRMAR CONDIÇÕES].\nManda “QUERO SIMULAR” no WhatsApp e receba uma proposta personalizada.\n" + TAGS,
    "P09-natal.dc.html": "LEGENDA 09 (Natal, 24/12 às 12h)\nFeliz Natal! 🎄✨\nQue a sua casa se encha de paz, saúde e alegria nesta data tão especial.\nObrigado a cada cliente e parceiro que confiou na Projete em 2026. Em 2027, seguimos juntos projetando o seu futuro com sabedoria.\nBoas festas!\nEquipe Projete\n#feliznatal #natal2026 #boasfestas #criciuma #criciumasc #projeteconsorcio",
    "P10-anonovo.dc.html": "LEGENDA 10 (Ano Novo, 31/12 às 15h)\nFeliz 2027! 🥂✨\nQue o novo ano venha cheio de saúde, paz e planos realizados.\nObrigado por confiar na Projete. Em 2027, seguimos juntos para transformar cada objetivo em conquista: o carro novo, a casa própria, o patrimônio que você sonha.\nConte com a gente!\n#feliz2027 #anonovo #metas2027 #criciuma #criciumasc #projeteconsorcio",
    "P08-contemplado.dc.html": "LEGENDA 08 (modelo para cada contemplação)\nMais um sonho realizado! 🎉 Parabéns, [NOME]! Contemplado(a) com a carta de [VALOR] para conquistar [O BEM].\nObrigado pela confiança na Projete. O próximo pode ser você!\n(Pedir autorização do cliente antes de postar foto e nome.)\n" + TAGS,
}
def _fmt(c):
    ls = c.split("\n")
    return ls[0] + "\n\n" + "\n\n".join(ls[1:]).replace("Boas festas!\n\nEquipe Projete", "Boas festas!\nEquipe Projete")
captions = {k: _fmt(v) for k, v in captions.items()}
W, H, GX = 1080, 1350, 80
boards, notes, order = {}, {}, []
for i, (f, t) in enumerate(boards_list):
    row, col = divmod(i, 5)
    x = col * (W + GX)
    y = row * (H + 1150)
    boards[f] = {"x": x, "y": y, "w": W, "h": H, "title": t}
    order.append(f)
    if f in captions:
        notes[f"cap{i}"] = {"x": x, "y": y + H + 70, "w": W if f != "P02a-capa.dc.html" else 2 * W + GX, "text": captions[f], "size": "l", "fill": "gray" if f != "P02a-capa.dc.html" else "gray"}
notes["title"] = {"x": 0, "y": -320, "text": "Projete Consórcio — posts para aprovação", "kind": "title1", "maxW": 5 * W + 4 * GX}
canvas = {"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-19T15:52:09Z"},
          "title": "Projete Consórcio — posts para aprovação", "launch": {"view": "canvas"}, "pages": [],
          "boards": boards, "order": order, "notes": notes, "designSystems": []}
json.dump(canvas, open(os.path.join(P, "canvas.json"), "w"), ensure_ascii=False, indent=1)
print(sorted(os.listdir(P)))
