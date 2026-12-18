import re,itertools
L='../../logo/'; rd=lambda n:open(L+n,encoding='utf8').read()
POS=rd('dynamis-logo-positivo.svg'); SYM=rd('dynamis-simbolo-negativo.svg'); SYMP=rd('dynamis-simbolo-positivo.svg')
c=itertools.count()
def U(s):
    n=next(c); return s.replace('id="g"',f'id="g{n}"').replace('url(#g)',f'url(#g{n})')
def art(h1, sub, size=88, light=False):
    return f'''<div class="art{" l" if light else ""}"><div class="glow"></div>
<div class="dc">{U(SYM)}</div>
<div style="position:absolute;left:135px;right:110px;top:300px"><h1 style="font-size:{size}px">{h1}</h1><div class="sub" style="margin-top:44px">{sub}</div></div>
</div>'''
CSS='''<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;800&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box;margin:0;padding:0}
.art{width:1080px;height:1350px;position:relative;overflow:hidden;background:#1E2A4A;color:#fff;font-family:Montserrat,sans-serif}
.glow{position:absolute;inset:0;background:radial-gradient(ellipse 700px 600px at 100% 20%,rgba(30,64,120,.55),transparent 70%)}
.art h1{font-family:Montserrat;font-weight:300;letter-spacing:-.01em;line-height:1.12}
.art h1 em{font-style:normal;font-weight:800;color:#007AFF}
.sub{font:400 30px/1.45 Montserrat;color:#A9B3C9}
.dc{position:absolute;right:110px;top:110px;width:60px;height:60px;border-radius:50%;background:#0F1B68;display:flex;align-items:center;justify-content:center}
.dc svg{width:30px;height:auto}
.art.l{background:#FFFFFF;color:#123A74}.art.l .glow{background:radial-gradient(ellipse 700px 600px at 100% 20%,rgba(0,122,255,.07),transparent 70%)}.art.l .sub{color:#123A74;font-weight:500}
.lg svg{display:block;width:100%;height:auto}
body{font-family:"IBM Plex Sans",sans-serif}</style>'''
H1='Tecnologia e<br>marketing,<br>numa só <em>estratégia.</em>'
SUB='Para crescer com método, não com post solto.'
# 1 arte limpa
open('art.html','w',encoding='utf8').write(f'<!doctype html><meta charset=utf-8>{CSS}<body style="width:1080px;height:1350px">{art(H1,SUB)}</body>')
# 2 mock do post no Instagram
avatar=f'<div style="width:84px;height:84px;border-radius:50%;background:#0F1526;display:flex;align-items:center;justify-content:center;padding:0"><div style="width:44px">{U(SYM)}</div></div>'
ic=lambda p:f'<svg width="62" height="62" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round">{p}</svg>'
heart=ic('<path d="M12 20.5s-8-4.9-8-11A4.5 4.5 0 0 1 12 7a4.5 4.5 0 0 1 8 2.5c0 6.1-8 11-8 11z"/>')
cmt=ic('<path d="M21 11.5a8.5 8.5 0 0 1-12.4 7.5L3 20.5l1.6-5A8.5 8.5 0 1 1 21 11.5z"/>')
snd=ic('<path d="M22 3L9.5 10.5M22 3l-7 18-5.5-10.5L22 3zM9.5 10.5L2 8l20-5"/>')
sav=ic('<path d="M6 3h12v18l-6-4.5L6 21z"/>')
def post(light):
    return f'''<div style="width:1080px;background:#fff;color:#111"><div style="display:flex;align-items:center;padding:26px 30px;height:136px"><div style="padding:4px;border-radius:50%;background:linear-gradient(45deg,#4DA3FF,#007AFF)"><div style="padding:3px;background:#fff;border-radius:50%">{avatar}</div></div>
<div style="margin-left:24px;flex:1"><div style="font:600 34px 'IBM Plex Sans'">dynamis.growth</div></div>
<svg width="52" height="52" viewBox="0 0 24 24" fill="#111"><circle cx="5" cy="12" r="1.7"/><circle cx="12" cy="12" r="1.7"/><circle cx="19" cy="12" r="1.7"/></svg></div>
{art(H1,SUB,88,light)}
<div style="display:flex;align-items:center;padding:26px 30px 6px;gap:34px">{heart}{cmt}{snd}<div style="flex:1"></div>{sav}</div>
<div style="padding:10px 30px 40px;font:400 32px/1.45 'IBM Plex Sans'"><b style="font-weight:600">dynamis.growth</b> Tecnologia e marketing sob a mesma estratégia, para o seu negócio crescer com método. <span style="color:#777">mais</span><div style="color:#777;font-size:26px;margin-top:14px">Há 2 horas</div></div></div>'''
mock=f'<!doctype html><meta charset=utf-8>{CSS}<body style="width:2190px;background:#333"><div style="display:flex;gap:30px">{post(False)}{post(True)}</div></body>'
open('mock.html','w',encoding='utf8').write(mock)
# 3 perfil/grade
tiles=[('Tecnologia e<br>marketing,<br>numa só <em>estratégia.</em>',SUB),('Estratégia<br>antes do <em>post.</em>','Primeiro o plano, depois a publicação.'),('Sites que<br>explicam o<br><em>negócio.</em>','Clareza para quem decide comprar.'),
('Presença<br>digital com<br><em>critério.</em>','Cada peça tem um motivo.'),('Marca forte<br>começa pela<br><em>identidade.</em>','Posicionamento antes de estética.'),('Resultado<br>que se <em>mede.</em>','Acompanhamento mensal, sem achismo.')]
g=''.join(f'<div style="width:358px;height:448px;overflow:hidden;position:relative"><div style="transform:scale(.3315);transform-origin:0 0">{art(a,b,88,light=((i%3)+(i//3))%2==1)}</div></div>' for i,(a,b) in enumerate(tiles))
prof=f'''<!doctype html><meta charset=utf-8>{CSS}<body style="width:1080px;background:#fff;color:#111">
<div style="padding:40px 40px 20px;display:flex;align-items:center;gap:44px"><div style="padding:6px;border-radius:50%;background:linear-gradient(45deg,#4DA3FF,#007AFF)"><div style="padding:5px;background:#fff;border-radius:50%"><div style="width:190px;height:190px;border-radius:50%;background:#0F1526;display:flex;align-items:center;justify-content:center"><div style="width:100px">{U(SYM)}</div></div></div></div>
<div><div style="font:600 44px 'IBM Plex Sans'">dynamis.growth</div><div style="font:400 30px/1.4 'IBM Plex Sans';margin-top:10px"><b style="font-weight:600">Dynamis Growth</b><br>Tecnologia e marketing para o seu negócio crescer com método.</div></div></div>
<div style="display:flex;gap:16px;padding:10px 40px 30px"><div style="flex:1;background:#007AFF;color:#fff;text-align:center;padding:20px;border-radius:12px;font:600 30px 'IBM Plex Sans'">Seguir</div><div style="flex:1;background:#efefef;text-align:center;padding:20px;border-radius:12px;font:600 30px 'IBM Plex Sans'">Mensagem</div></div>
<div style="border-top:1px solid #ddd;display:flex;flex-wrap:wrap;gap:3px">{g}</div></body>'''
open('profile.html','w',encoding='utf8').write(prof)
