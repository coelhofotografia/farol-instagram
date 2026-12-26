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
    return f'''<div style="width:1080px;height:1920px;position:relative;overflow:hidden;background:#1A1A1A;color:#FFF4E4">
<span class="glow" style="width:1100px;height:1100px;left:-10px;top:420px;background:rgba(201,166,70,.16)"></span>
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
def moldura(t,d,l,logo):
    return f'''<div style="width:1080px;height:1920px;position:relative;overflow:hidden;color:#FFF4E4">
<div style="position:absolute;left:32px;top:674px;width:1016px;height:572px;border-radius:32px;box-shadow:0 0 0 2400px #1A1A1A"></div>
<span class="glow" style="width:900px;height:500px;left:90px;top:160px;background:rgba(201,166,70,.14)"></span>
<span class="glow" style="width:900px;height:420px;left:90px;top:1300px;background:rgba(201,166,70,.10)"></span>
<span class="beam"></span><img src="{F}farol.png" style="position:absolute;top:170px;left:64px;height:48px">
<div style="position:absolute;left:0;right:0;top:290px;display:flex;flex-direction:column;align-items:center;text-align:center">
<span class="u" style="font-size:38px;color:#FFF4E4">{TOPO}</span><img src="{logo}" style="height:150px;margin:34px 0">
<span class="u" style="font-size:38px;color:#C9A646">{t}</span></div>
<div style="position:absolute;left:32px;top:674px;width:1016px;height:572px;border-radius:32px;border:1.5px solid rgba(201,166,70,.55);box-sizing:border-box"></div>
<div style="position:absolute;left:0;right:0;top:1306px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:28px">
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
    im=np.asarray(Image.open('/tmp/padrao_2x.png').convert('RGBA')).astype(np.float32)
    # dither: grão leve para não aparecer faixa no degradê
    n=np.random.default_rng(7).normal(0,1.6,im.shape[:2])[...,None]
    im[...,:3]=np.where(im[...,3:4]>0, im[...,:3]+n, im[...,:3])
    Image.fromarray(np.clip(im,0,255).round().astype(np.uint8),'RGBA').save(out)
a=sys.argv[1:]; logo='file://'+os.path.abspath(a[5]) if len(a)>5 else F+'iberostar.png'
asyncio.run(main(a[0],a[1],a[2],a[3],a[4],logo))
