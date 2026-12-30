"""Layer O Farol para Reels no estilo do Workshop: vídeo em tela cheia, degradê em cima e embaixo, título grande e card com a logo do cliente.
Uso: python3 layer.py "TAG" "Título<br><b>dourado</b>" "pílula topo" "linha 1" "linha 2" saida.png [logo]"""
import asyncio,sys,numpy as np
from PIL import Image
from playwright.async_api import async_playwright
_g={'__file__':__file__}; exec(open(__file__.replace('layer.py','gerar.py')).read().split('async def main')[0],_g); CSS,F=_g['CSS'],_g['F']
tag,tit,pill,l1,l2,out=sys.argv[1:7]; logo=sys.argv[7] if len(sys.argv)>7 else F+'iberostar.png'
tit=tit.replace('<b>','<span style="color:#C9A646">').replace('</b>','</span>')
G='background:rgba(20,20,20,.42);border:1.5px solid rgba(255,244,228,.2);box-shadow:inset 0 1.5px 0 rgba(255,244,228,.14)'
html=f'''<html><head><meta charset=utf-8><style>{CSS}</style></head><body><div style="width:1080px;height:1920px;position:relative;color:#FFF4E4;font-family:Inter">
<div style="position:absolute;top:270px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center">
<img src="{F}farol.png" style="height:48px"><span class="mono" style="{G};padding:14px 20px;border-radius:999px;color:#FFF4E4">{pill}</span></div>
<div style="position:absolute;left:64px;right:64px;bottom:390px;display:flex;flex-direction:column;gap:28px">
<span class="mono" style="align-self:flex-start;background:#C9A646;color:#1A1A1A;padding:18px 24px;border-radius:999px">{tag}</span>
<div style="font:800 92px/.95 Unbounded;letter-spacing:-.03em;text-transform:uppercase">{tit}</div>
<div style="{G};border-radius:36px;padding:26px 30px;display:flex;justify-content:space-between;align-items:center;gap:24px">
<img src="{logo}" style="max-height:84px;max-width:340px">
<div style="display:flex;flex-direction:column;align-items:flex-end;gap:12px;text-align:right">
<span class="mono" style="font-size:18px;color:#C9A646">{l1}</span><span class="mono" style="font-size:18px;color:rgba(255,244,228,.75)">{l2}</span></div></div></div></div></body></html>'''
open('/tmp/layer.html','w').write(html)
async def r():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=2)
        await pg.goto('file:///tmp/layer.html');await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(300)
        await pg.screenshot(path='/tmp/layer_2x.png',omit_background=True);await b.close()
asyncio.run(r())
fg=Image.open('/tmp/layer_2x.png').convert('RGBA');W,Hh=fg.size;k=W/1080
yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32)/k
# degradê escuro: topo (.8→0 até 22%) e base (0 em 48% → .92 em 76% → 1)
t=yy/1920
a=.8*np.clip(1-t/.22,0,1)**1.3
a=np.maximum(a,np.clip((t-.48)/.28,0,1)**1.4*.92)
a=np.where(t>.76,.92+.08*np.clip((t-.76)/.24,0,1),a)
rgb=np.zeros((Hh,W,3),np.float32)+26
# feixe de luz saindo da logo
u=(xx-82)/1000; v=(yy-270)/560
inb=(u>=0)&(u<=1)&(v>=0.086*(1-u)+0.02*u-0.086*0+ (0*u))&(v<=1)
top=0.086-0.066*u; inb=(u>=0)&(u<=1)&(v>=top*0+ (0.0*(1-u)+0.02*u))&(v<=1)&(v<= 1)
lo=0.086*(1-u)+1.0*u; hi=0.0*(1-u)+0.02*u
inb=(u>=0)&(u<=1)&(v>=hi)&(v<=lo)
ba=np.where(inb,.3*(.48*(1-np.clip(u/.6,0,1))+.22*np.clip(u/.6,0,1)-np.where(u>.6,(u-.6)/.4*.14,0)),0)
beam=np.array([255,236,190],np.float32)
A=a+ba*(1-a); rgb=(rgb*a[...,None]*(1-ba[...,None])+beam*ba[...,None])/np.maximum(A,1e-4)[...,None]
rng=np.random.default_rng(3); A=A+rng.triangular(-1,0,1,A.shape)/255*1.5
bg=np.dstack([np.clip(rgb,0,255),np.clip(A*255,0,255)]).round().astype(np.uint8)
o=Image.alpha_composite(Image.fromarray(bg,'RGBA'),fg); o.save(out)
