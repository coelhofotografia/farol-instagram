"""Padrão O Farol para Reels: capa (9:16) e moldura de vídeo horizontal.
Uso: python3 gerar.py capa|moldura "TÍTULO DOURADO" "DIA 02" "Linha · de · baixo" saida.png [logo_cliente.png]"""
import asyncio, sys, os, numpy as np
from PIL import Image
from playwright.async_api import async_playwright
TOPO=os.environ.get('TOPO','Brasil &amp; Latam')
H=os.path.dirname(os.path.abspath(__file__)); F='file://'+H+'/'
CSS=f"""@font-face{{font-family:Unbounded;src:url({F}unbounded-latin-800-normal.woff2);font-weight:800}}
@font-face{{font-family:'Space Mono';src:url({F}space-mono-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Inter;src:url({F}inter-latin-500-normal.woff2)}}
body{{margin:0;background:transparent}}
.mono{{font:700 20px/1 'Space Mono',monospace;letter-spacing:.16em;text-transform:uppercase}}
.u{{font:800 44px/1.08 Unbounded,sans-serif;letter-spacing:-.01em;text-transform:uppercase}}
.glow{{position:absolute;border-radius:50%;filter:blur(120px)}}
.cap{{position:absolute;border:2px solid rgba(255,244,228,.06);border-radius:999px}}
.beam{{position:absolute;left:81px;top:170px;width:1000px;height:436px;background:linear-gradient(90deg,rgba(255,236,190,.48),rgba(255,236,190,.22) 60%,rgba(255,236,190,.08));clip-path:polygon(0 0,100% 2%,100% 100%,0 11%);opacity:.29}}"""
def capa(t,d,l,logo):
    return f'''<div style="width:1080px;height:1920px;position:relative;overflow:hidden;color:#FFF4E4">
<span class="cap" style="left:-150px;top:420px;width:300px;height:1100px"></span><span class="cap" style="right:-150px;top:420px;width:300px;height:1100px"></span>
<span class="beam"></span><img src="{F}farol.png" style="position:absolute;top:170px;left:64px;height:48px">
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
<span class="u" style="color:#FFF4E4">{TOPO}</span>
<img src="{logo}" style="height:250px;margin:72px 0">
<span class="u" style="color:#C9A646">{t}</span>
<div style="width:120px;height:2px;background:#C9A646;margin:44px 0 40px;opacity:.6"></div>
<span class="mono" style="font-size:26px;letter-spacing:.3em;color:rgba(255,244,228,.8)">{d}</span>
<span class="mono" style="font-size:20px;letter-spacing:.22em;color:rgba(255,244,228,.75);margin-top:18px">{l}</span></div>
<div style="position:absolute;left:0;right:0;top:1730px;text-align:center"><span class="mono" style="color:rgba(255,244,228,.55);font-size:17px">Cobertura audiovisual · O Farol</span></div></div>'''
import os
V=os.environ.get("FORMATO")=="vertical"
WIN=(141,330,939,1749) if V else (32,674,1048,1246)
HT,HF,LH,LM,FT=(225,32,96,18,1505) if V else (290,38,150,34,1306)
def moldura(t,d,l,logo):
    X0,Y0,X1,Y1=WIN
    if V: return f'''<div style="width:1080px;height:1920px;position:relative;overflow:hidden;color:#FFF4E4">
<span class="beam" style="top:150px;left:81px"></span><img src="{F}farol.png" style="position:absolute;top:150px;left:64px;height:44px">
<div style="position:absolute;left:0;right:0;top:150px;display:flex;flex-direction:column;align-items:center">
<img src="{logo}" style="height:92px"><span class="u" style="font-size:34px;color:#C9A646;margin-top:22px">{t}</span></div>
<div style="position:absolute;left:{X0}px;top:{Y0}px;width:{X1-X0}px;height:{Y1-Y0}px;border-radius:32px;border:1.5px solid rgba(201,166,70,.55);box-sizing:border-box"></div>
<div style="position:absolute;left:0;right:0;top:1782px;text-align:center"><span class="u" style="font-size:30px;color:#FFF4E4">Imagens que <span style="color:#C9A646">têm cheiro</span></span></div></div>'''
    return f'''<div style="width:1080px;height:1920px;position:relative;overflow:hidden;color:#FFF4E4">
<span class="beam"></span><img src="{F}farol.png" style="position:absolute;top:170px;left:64px;height:48px">
<div style="position:absolute;left:0;right:0;top:{HT}px;display:flex;flex-direction:column;align-items:center;text-align:center">
<span class="u" style="font-size:{HF}px;color:#FFF4E4">{TOPO}</span><img src="{logo}" style="height:{LH}px;margin:{LM}px 0">
<span class="u" style="font-size:{HF}px;color:#C9A646">{t}</span></div>
<div style="position:absolute;left:{X0}px;top:{Y0}px;width:{X1-X0}px;height:{Y1-Y0}px;border-radius:32px;border:1.5px solid rgba(201,166,70,.55);box-sizing:border-box"></div>
<div style="position:absolute;left:0;right:0;top:{FT}px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:28px">
<span class="mono" style="font-size:24px;letter-spacing:.3em;color:rgba(255,244,228,.85)">{d}</span>
<span class="mono" style="font-size:18px;letter-spacing:.22em;color:rgba(255,244,228,.75)">{l}</span>
<div style="width:120px;height:2px;background:#C9A646;opacity:.6"></div>
<span class="u" style="font-size:34px;color:#FFF4E4">Imagens que <span style="color:#C9A646">têm cheiro</span></span></div>
<div style="position:absolute;left:0;right:0;top:1730px;text-align:center"><span class="mono" style="color:rgba(255,244,228,.55);font-size:17px">Cobertura audiovisual · O Farol</span></div></div>'''
async def main(kind,t,d,l,out,logo):
    html=f'<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{(capa if kind=="capa" else moldura)(t,d,l,logo)}</body></html>'
    open('/tmp/padrao.html','w').write(html)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=2)
        await pg.goto('file:///tmp/padrao.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/padrao_2x.png',omit_background=True); await b.close()
    fg=Image.open('/tmp/padrao_2x.png').convert('RGBA')
    W,Hh=fg.size; k=W/1080
    yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32)/k
    # fundo e brilhos calculados em ponto flutuante (sem faixas), depois grão fino antes de virar 8 bits
    base=np.zeros((Hh,W,3),np.float32)+np.array([26,26,26],np.float32)
    gold=np.array([201,166,70],np.float32)
    glows=[(540,970,560,560,.16)] if kind=="capa" else ([(540,330,420,200,.14),(540,1640,420,170,.10)] if V else [(540,410,450,250,.14),(540,1510,450,210,.10)])
    for cx,cy,rx,ry,al in glows:
        d2=((xx-cx)/rx)**2+((yy-cy)/ry)**2
        a=(al*np.exp(-d2*1.15))[...,None]
        base=base*(1-a)+gold*a
    if kind!="capa":
        # janela arredondada (raio 32) onde entra o vídeo
        X0,Y0,X1,Y1=WIN
        qx=np.clip(np.maximum(X0+32-xx, xx-(X1-32)),0,None); qy=np.clip(np.maximum(Y0+32-yy, yy-(Y1-32)),0,None)
        hole=(xx>=X0)&(xx<X1)&(yy>=Y0)&(yy<Y1)&((qx**2+qy**2)<=32**2)
    rng=np.random.default_rng(7)
    base+=rng.triangular(-1.5,0,1.5,base.shape[:2])[...,None]
    bg=Image.fromarray(np.clip(base,0,255).round().astype(np.uint8),'RGB').convert('RGBA')
    if kind!="capa":
        # moldura: a janela do vídeo continua transparente
        inside=hole
        bga=np.asarray(bg).copy(); bga[inside,3]=0; bg=Image.fromarray(bga,'RGBA')
        # a moldura já pinta o escuro fora da janela; usa o brilho só onde o fg é o fundo liso
    out_img=Image.alpha_composite(bg,fg) if kind=="capa" else Image.alpha_composite(bg,fg)
    out_img.save(out)
a=sys.argv[1:]; logo='file://'+os.path.abspath(a[5]) if len(a)>5 else F+'iberostar.png'
asyncio.run(main(a[0],a[1],a[2],a[3],a[4],logo))
