import base64, sys, pathlib
from playwright.sync_api import sync_playwright

A = pathlib.Path('/home/claude/assets')
def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode((A / p).read_bytes()).decode()
LOGO = b64('logo.png', 'image/png')
CERT = b64('cert.jpg', 'image/jpeg')

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;overflow:hidden;background:#070707;font-family:'Inter',sans-serif;color:#eee}
.s{position:relative;width:1080px;height:1350px;padding:90px 90px 150px;display:flex;flex-direction:column;
 background:radial-gradient(ellipse 900px 700px at 85% 0%,rgba(212,165,60,.22),transparent 70%),
 radial-gradient(ellipse 800px 600px at 0% 100%,rgba(212,165,60,.14),transparent 70%),#080808;overflow:hidden}
.s:before{content:'';position:absolute;left:-200px;right:-200px;top:86%;height:3px;transform:rotate(-12deg);
 background:linear-gradient(90deg,transparent,rgba(240,200,110,.0) 20%,rgba(240,200,110,.55) 60%,transparent);filter:blur(1px)}
.s:after{content:'';position:absolute;left:-200px;right:-200px;top:90%;height:1px;transform:rotate(-12deg);
 background:linear-gradient(90deg,transparent,rgba(240,200,110,.35) 50%,transparent)}
.top{position:relative;z-index:2;display:flex;align-items:center;gap:18px}
.top img{width:74px;height:72px;mix-blend-mode:lighten;-webkit-mask:radial-gradient(circle,#000 55%,transparent 72%)}
.brand{font-family:'Montserrat';font-weight:700;font-size:28px;letter-spacing:.5px;
 background:linear-gradient(180deg,#f6dc94,#c99a3a);-webkit-background-clip:text;color:transparent}
.brand small{display:block;font-family:'Inter';font-weight:600;font-size:13px;letter-spacing:3px;color:#a88a4c;-webkit-text-fill-color:#a88a4c}
.gold{background:linear-gradient(180deg,#fbe7a8 0%,#e0b456 45%,#a7781f 100%);-webkit-background-clip:text;color:transparent}
.kick{display:inline-block;font-weight:700;font-size:24px;letter-spacing:6px;color:#e2b85a;border:2px solid rgba(226,184,90,.6);
 padding:12px 24px;border-radius:40px}
h1{font-family:'Montserrat';font-weight:800;font-size:96px;line-height:1.02;letter-spacing:-1.5px}
h2{font-family:'Montserrat';font-weight:800;font-size:74px;line-height:1.06;letter-spacing:-1px}
p.lead{font-size:38px;line-height:1.4;color:#d9d2c3;font-weight:400}
p.lead b{color:#f3d58a;font-weight:600}
.main{position:relative;z-index:2;flex:1;display:flex;flex-direction:column;justify-content:center}
.main>div{margin-top:0!important}
.foot{position:absolute;z-index:3;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center;
 font-size:24px;color:#a8986f;font-weight:500;letter-spacing:1px}
.swipe{color:#e2b85a;font-weight:700;letter-spacing:2px}
.num{font-family:'Montserrat';font-weight:900;font-size:260px;line-height:.85;opacity:.95}
.card{background:linear-gradient(160deg,rgba(255,255,255,.06),rgba(255,255,255,.015));border:1.5px solid rgba(226,184,90,.35);border-radius:28px;padding:44px 48px}
.btn{display:inline-block;background:linear-gradient(180deg,#f6d98a,#c8952f);color:#111;font-family:'Montserrat';font-weight:800;font-size:36px;padding:28px 52px;border-radius:60px;box-shadow:0 12px 50px rgba(226,170,60,.35)}
ul.chk{list-style:none}
ul.chk li{font-size:36px;line-height:1.35;color:#e6dfcf;margin:0 0 26px 0;padding-left:62px;position:relative}
ul.chk li:before{content:'✓';position:absolute;left:0;top:-2px;width:44px;height:44px;border-radius:50%;background:linear-gradient(180deg,#f6d98a,#c8952f);color:#111;font-weight:900;font-size:28px;display:flex;align-items:center;justify-content:center}
.biglogo{width:420px;height:410px;mix-blend-mode:lighten;-webkit-mask:radial-gradient(circle,#000 52%,transparent 70%)}
.note{font-size:24px;color:#8f8467;line-height:1.4}
"""

def top():
    return f'<div class="top"><img src="{LOGO}"><div class="brand">Sinal Cursos Online<small>CONHECIMENTO PRÁTICO AO SEU ALCANCE</small></div></div>'

def foot(i=None, n=None, last=False):
    right = '' if i is None else (f'<span>{i}/{n}</span>' if last else f'<span class="swipe">ARRASTE →</span>')
    left = 'sinalcursosonline.com.br'
    mid = '' if i is None or last else f'<span>{i}/{n}</span>'
    return f'<div class="foot"><span>{left}</span>{mid}{right}</div>'

def page(inner, i=None, n=None, last=False):
    return f'<div class="s">{top()}<div class="main">{inner}</div>{foot(i,n,last)}</div>'

def cover(kick, title, lead, i, n):
    return page(f'<div style="margin-top:190px"><span class="kick">{kick}</span>'
                f'<h1 style="margin-top:44px">{title}</h1>'
                f'<p class="lead" style="margin-top:40px;max-width:820px">{lead}</p></div>', i, n)

def step(numtxt, title, text, i, n, last=False, extra=''):
    return page(f'<div style="margin-top:120px"><div class="num gold">{numtxt}</div>'
                f'<h2 style="margin-top:40px">{title}</h2>'
                f'<p class="lead" style="margin-top:34px;max-width:860px">{text}</p>{extra}</div>', i, n, last)

def area(icon, title, text, i, n, last=False, extra=''):
    return page(f'<div style="margin-top:150px"><div style="font-size:130px">{icon}</div>'
                f'<h2 class="gold" style="margin-top:30px">{title}</h2>'
                f'<p class="lead" style="margin-top:34px;max-width:860px">{text}</p>{extra}</div>', i, n, last)

def faq(q, a, i, n, last=False, extra=''):
    return page(f'<div style="margin-top:150px"><div class="kick">PERGUNTA</div>'
                f'<h2 style="margin-top:36px">{q}</h2>'
                f'<div class="card" style="margin-top:50px"><p class="lead">{a}</p></div>{extra}</div>', i, n, last)

CTA = '<div style="margin-top:60px"><span class="btn">Link na bio →</span></div>'

S = {}
# 01 — Reel (vídeo existente): sem arte
# 02 — Carrossel Como funciona
n = 5
S['02_como-funciona_1'] = cover('COMO FUNCIONA', 'Do cadastro ao <span class="gold">certificado</span> em 4 passos', 'Simples, online e no seu ritmo. Arraste para ver.', 1, n)
S['02_como-funciona_2'] = step('01', 'Escolha seu curso', 'Cursos livres de <b>60h a 200h</b> em Educação, Saúde, Gestão, Tecnologia e outras áreas.', 2, n)
S['02_como-funciona_3'] = step('02', 'Estude no seu ritmo', 'Aulas online <b>24 horas por dia</b>, apostila em PDF e seu progresso salvo no painel do aluno.', 3, n)
S['02_como-funciona_4'] = step('03', 'Faça a avaliação', 'Nota mínima de <b>70%</b>, com <b>tentativas ilimitadas</b> e correção comentada para você aprender com cada questão.', 4, n)
S['02_como-funciona_5'] = step('04', 'Receba seu certificado', 'Concluiu 100% das aulas e foi aprovado? O certificado digital sai <b>na hora</b>, com QR Code de validação.', 5, n, True, CTA)
# 03 — Certificado (post único)
S['03_certificado'] = page(f'''<div style="display:flex;gap:40px;margin-top:70px;align-items:flex-start">
<div style="flex:1.05"><span class="kick">CERTIFICADO</span><h2 style="margin-top:36px;font-size:68px">Válido, digital e <span class="gold">verificável</span></h2>
<ul class="chk" style="margin-top:46px"><li>Carga horária no certificado</li><li>Código único de autenticidade</li><li>Validação por QR Code</li><li>Emitido assim que você é aprovado</li></ul></div>
<div style="flex:.95;margin-top:10px"><img src="{CERT}" style="width:100%;border-radius:26px;box-shadow:0 30px 80px rgba(0,0,0,.7),0 0 0 2px rgba(226,184,90,.35);
-webkit-mask:linear-gradient(180deg,#000 85%,transparent)"></div></div>''')
# 04 — Carrossel Áreas
n = 7
S['04_areas_1'] = cover('ÁREAS', 'Qual é a <span class="gold">sua</span> área?', 'Cursos livres para crescer na carreira, se preparar para seleções ou aprender algo novo.', 1, n)
S['04_areas_2'] = area('📚', 'Educação', 'Formação continuada para professores e profissionais da educação: soma no currículo e em processos seletivos.', 2, n)
S['04_areas_3'] = area('🩺', 'Saúde', 'Atualização para quem já atua ou quer começar na área da saúde.', 3, n)
S['04_areas_4'] = area('📊', 'Gestão', 'Administração, liderança e rotinas de escritório para quem quer crescer na carreira.', 4, n)
S['04_areas_5'] = area('💻', 'Tecnologia', 'Habilidades digitais para o dia a dia e para o mercado de trabalho.', 5, n)
S['04_areas_6'] = area('🧺', 'Serviços especializados', 'Personal Organizer, Personal Cleaner e outras profissões para quem quer empreender.', 6, n)
S['04_areas_7'] = page(f'''<div style="margin-top:110px;text-align:center"><img class="biglogo" src="{LOGO}">
<h2 style="margin-top:20px">Encontrou a sua?</h2><p class="lead" style="margin-top:26px">Veja todos os cursos no site.</p>{CTA}</div>''', 7, n, True)
# 05 — Preço (post único)
S['05_preco'] = page('''<div style="margin-top:150px"><span class="kick">PREÇO POPULAR</span>
<p class="lead" style="margin-top:60px;font-size:46px">Cursos a partir de</p>
<div class="gold" style="font-family:Montserrat;font-weight:900;font-size:200px;line-height:1;letter-spacing:-6px;white-space:nowrap;margin-top:6px">R$ 49,90</div>
<ul class="chk" style="margin-top:60px"><li>Curso de 60h com certificado</li><li>Estude pelo celular ou computador</li><li>Apostila em PDF inclusa</li></ul></div>''')
# 06 — Carrossel Para que serve um curso livre
n = 6
S['06_curso-livre_1'] = cover('VOCÊ SABIA?', 'Para que serve um <span class="gold">curso livre</span>?', '4 motivos para fazer o seu, e a resposta para a dúvida mais comum.', 1, n)
S['06_curso-livre_2'] = step('01', 'Currículo mais forte', 'Cursos com carga horária mostram que você se atualiza, e isso faz diferença numa seleção.', 2, n)
S['06_curso-livre_3'] = step('02', 'Processos seletivos', 'Muitos editais (ACT, concursos, contratações) aceitam cursos de aperfeiçoamento como título. <b>Confira sempre o seu edital.</b>', 3, n)
S['06_curso-livre_4'] = step('03', 'Atualização profissional', 'Aprenda o que o mercado pede hoje, sem precisar de anos de faculdade.', 4, n)
S['06_curso-livre_5'] = step('04', 'Nova fonte de renda', 'Aprenda uma profissão como Personal Organizer e comece a oferecer o serviço.', 5, n)
S['06_curso-livre_6'] = faq('“Curso livre é reconhecido?”', 'Sim. É uma modalidade de <b>educação não formal</b>, prevista na legislação, que <b>não precisa de autorização do MEC</b> (Lei 9.394/96 e Decreto 5.154/04).', 6, n, True, CTA)
# 07 — Curso em destaque
S['07_destaque'] = page('''<div style="margin-top:150px"><span class="kick">CURSO EM DESTAQUE</span>
<h1 style="margin-top:46px">Personal <span class="gold">Organizer</span></h1>
<p class="lead" style="margin-top:36px;max-width:860px">Aprenda a organizar casas, escritórios e rotinas e transforme isso em <b>uma profissão</b>.</p>
<ul class="chk" style="margin-top:54px"><li>Do básico à prática com clientes</li><li>Certificado com QR Code</li><li>100% online, no seu ritmo</li></ul></div>''')
# 08 — Carrossel FAQ
n = 5
S['08_faq_1'] = cover('DÚVIDAS', 'Perguntas <span class="gold">frequentes</span>', 'As respostas que todo mundo pergunta antes de começar.', 1, n)
S['08_faq_2'] = faq('Posso estudar pelo celular?', 'Pode. A plataforma funciona no <b>celular, tablet ou computador</b>, e seu progresso fica salvo.', 2, n)
S['08_faq_3'] = faq('E se eu não passar na avaliação?', 'Sem problema: as <b>tentativas são ilimitadas</b> e a correção é comentada, para você entender cada resposta.', 3, n)
S['08_faq_4'] = faq('Quando recebo o certificado?', 'Assim que concluir <b>100% das aulas</b> e for aprovado com <b>70% ou mais</b> na avaliação final.', 4, n)
S['08_faq_5'] = faq('Como validar o certificado?', 'Basta ler o <b>QR Code</b> impresso nele ou digitar o código em <b>sinalcursosonline.com.br/validar</b>.', 5, n, True, CTA)
# 09 — CTA final
S['09_comece-hoje'] = page(f'''<div style="margin-top:80px;text-align:center"><img class="biglogo" src="{LOGO}" style="width:500px;height:488px">
<h1 style="margin-top:10px;font-size:88px">Comece <span class="gold">hoje</span></h1>
<p class="lead" style="margin-top:30px">Conhecimento prático ao seu alcance.<br>Cursos livres online com certificado.</p>{CTA}</div>''')

out = pathlib.Path('/home/claude/out'); out.mkdir(exist_ok=True)
only = sys.argv[1:]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for k, html in S.items():
        if only and not any(k.startswith(o) for o in only):
            continue
        pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>')
        pg.wait_for_timeout(150)
        pg.screenshot(path=str(out / f'{k}.jpg'), type='jpeg', quality=90)
    b.close()
print(len(S), 'slides')
