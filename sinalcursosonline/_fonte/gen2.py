import sys, pathlib
src = open('/home/claude/gen.py').read().split("S = {}")[0]
exec(src)
from playwright.sync_api import sync_playwright

CSS += """
.badge{display:inline-block;font-family:'Montserrat';font-weight:900;font-size:64px;letter-spacing:6px;padding:16px 46px;border-radius:20px}
.mito{background:#2a1212;color:#ff8a80;border:3px solid #ff8a80}
.verdade{background:#122a17;color:#8be39b;border:3px solid #8be39b}
.opt{display:flex;align-items:center;gap:30px;margin:0 0 30px;font-size:44px;color:#f1ead9;font-weight:600}
.opt b{flex:none;width:86px;height:86px;border-radius:50%;background:linear-gradient(180deg,#f8dc8d,#c58f2a);color:#111;font-family:Montserrat;font-weight:900;font-size:46px;display:flex;align-items:center;justify-content:center}
"""

def mv(claim, verdict, text, i, n, last=False, extra=''):
    cls = 'mito' if verdict == 'MITO' else 'verdade'
    return page(f'<div><h2 style="font-size:66px">“{claim}”</h2>'
                f'<div style="margin-top:56px"><span class="badge {cls}">{verdict}</span></div>'
                f'<p class="lead" style="margin-top:44px;max-width:880px">{text}</p>{extra}</div>', i, n, last)

S = {}
# 22/12 — 5 dicas
n = 6
S['01_dicas_1'] = cover('DICAS DE ESTUDO', '5 dicas para <span class="gold">concluir</span> seu curso online', 'Começar é fácil. Terminar é o que traz o certificado.', 1, n)
S['01_dicas_2'] = step('01', 'Defina um horário fixo', '20 a 30 minutos por dia já fazem diferença. Coloque um <b>alarme no celular</b>.', 2, n)
S['01_dicas_3'] = step('02', 'Estude em blocos curtos', 'Uma aula por vez, com pausa entre elas. Assim o conteúdo <b>fixa melhor</b>.', 3, n)
S['01_dicas_4'] = step('03', 'Use a apostila em PDF', 'Revise antes da avaliação e <b>grife o que for mais importante</b>.', 4, n)
S['01_dicas_5'] = step('04', 'Acompanhe seu progresso', 'Ver a barra avançar no <b>painel do aluno</b> é motivação extra para continuar.', 5, n)
S['01_dicas_6'] = step('05', 'Não tema a avaliação', 'As <b>tentativas são ilimitadas</b> e a correção é comentada: errar também ensina.', 6, n, True, CTA)
# 24/12 — Natal
S['02_natal'] = page(f'''<div style="text-align:center"><img class="biglogo" src="{LOGO}" style="width:380px;height:370px">
<h1 style="margin-top:10px;font-size:120px">Feliz <span class="gold">Natal!</span></h1>
<p class="lead" style="margin-top:40px">Que o novo ano traga conquistas,<br>aprendizados e novos começos.</p>
<p class="lead" style="margin-top:30px;font-size:34px">Obrigado por fazer parte do primeiro<br>capítulo da <b>Sinal Cursos Online</b>. 🎄</p></div>''')
# 28/12 — Professor ACT
n = 5
S['03_professor_1'] = cover('EDUCAÇÃO', 'Professor, <span class="gold">prepare-se</span> para as seleções de 2027', '4 passos para chegar com seus títulos em dia.', 1, n)
S['03_professor_2'] = step('01', 'Leia o edital com atenção', 'Cada edital define <b>quais cursos contam</b>, a carga horária mínima e o limite de pontos.', 2, n)
S['03_professor_3'] = step('02', 'Escolha cursos da sua área', 'Cursos ligados à <b>educação</b> ou à sua disciplina costumam ser os mais aceitos.', 3, n)
S['03_professor_4'] = step('03', 'Guarde certificados verificáveis', 'Prefira certificados com <b>carga horária, código e validação online</b>, como os nossos com QR Code.', 4, n)
S['03_professor_5'] = step('04', 'Não deixe para a última hora', 'Faça os cursos com antecedência e organize tudo numa <b>pasta física e digital</b>.', 5, n, True, CTA)
# 30/12 — Mito ou verdade
n = 5
S['04_mitos_1'] = cover('CURSOS LIVRES', '<span class="gold">Mito</span> ou <span class="gold">verdade</span>?', 'Arraste e descubra o que é real sobre os cursos livres.', 1, n)
S['04_mitos_2'] = mv('Curso livre precisa de autorização do MEC.', 'MITO', 'Cursos livres são <b>educação não formal</b> e não dependem de autorização do MEC.', 2, n)
S['04_mitos_3'] = mv('Curso livre dá certificado.', 'VERDADE', 'Concluiu e foi aprovado? Você recebe certificado com <b>carga horária e validação online</b>.', 3, n)
S['04_mitos_4'] = mv('Só serve para quem já trabalha na área.', 'MITO', 'É ótimo também para quem quer <b>mudar de área</b> ou aprender uma nova profissão.', 4, n)
S['04_mitos_5'] = mv('Dá para fazer tudo pelo celular.', 'VERDADE', 'Aulas, apostila e avaliação funcionam no <b>celular</b>, no seu ritmo.', 5, n, True, CTA)
# 01/01 — Ano Novo
S['05_ano-novo'] = page(f'''<div style="text-align:center"><span class="kick">BEM-VINDO, 2027</span>
<div class="gold mont" style="font-weight:900;font-size:300px;line-height:1;letter-spacing:-10px;margin-top:40px">2027</div>
<h2 style="margin-top:20px">Ano novo, <span class="gold">conhecimento novo</span></h2>
<p class="lead" style="margin-top:36px">Que este seja o ano de tirar<br>seus planos do papel. ✨</p></div>''')
# 05/01 — Enquete
S['06_enquete'] = page('''<div><span class="kick">COMENTE AQUI 👇</span>
<h2 style="margin-top:40px">Qual será o seu <span class="gold">primeiro curso</span> de 2027?</h2>
<div style="margin-top:60px">
<div class="opt"><b>A</b>Educação</div><div class="opt"><b>B</b>Saúde</div>
<div class="opt"><b>C</b>Gestão</div><div class="opt"><b>D</b>Serviços (Personal Organizer e mais)</div></div>
<p class="lead" style="margin-top:20px;font-size:34px">Responda com a letra nos comentários!</p></div>''')

out = pathlib.Path('/home/claude/out2'); out.mkdir(exist_ok=True)
only = sys.argv[1:]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for k, html in S.items():
        if only and not any(k.startswith(o) for o in only): continue
        pg.set_content(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>')
        pg.wait_for_timeout(150); pg.screenshot(path=str(out / f'{k}.jpg'), type='jpeg', quality=90)
    b.close()
print(len(S))
