from playwright.sync_api import sync_playwright
import pathlib
d=pathlib.Path(__file__).parent; icon=(d/'icon.svg').read_text()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':512,'height':512})
    pg.set_content('<body style=margin:0>'+icon); pg.screenshot(path=d/'icon-512.png')
    pg.set_viewport_size({'width':1280,'height':720}); small=icon.replace('width="512" height="512"','width="620" height="620"')
    pg.set_content(f'<body style="margin:0;background:#22a7e0;display:flex;align-items:center;font:900 112px/1 sans-serif;color:#fff">{small}<div style="text-shadow:0 6px #12365f">DON’T<br>MELT,<br>PIP</div>'); pg.screenshot(path=d/'thumbnail-1280x720.png')
    pg.goto((d.parent/'index.html').resolve().as_uri())
    for i,n in enumerate((2,25,43)):
        pg.set_viewport_size({'width':907,'height':510}); pg.evaluate(f'S.stars={{1:3}};start("camp",{n});L.go=true'); pg.wait_for_timeout(1200); pg.screenshot(path=d/f'screenshot-{i+1}.png')
    print('16:9 overflow',pg.evaluate('document.body.scrollWidth>907||document.body.scrollHeight>510')); b.close()
