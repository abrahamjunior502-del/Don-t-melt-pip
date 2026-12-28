from playwright.sync_api import sync_playwright
import pathlib
url=(pathlib.Path(__file__).parent.parent/'index.html').resolve().as_uri()
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in [(320,568),(390,760),(907,510)]:
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True); pg=c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(url); tap=lambda a:pg.locator(f'[data-a={a}]:visible').first.tap()
        tap('editor'); n=pg.evaluate('def.o.length'); box=pg.locator('#c').bounding_box()
        pg.touchscreen.tap(box['x']+box['width']*.5,box['y']+box['height']*.3); assert pg.evaluate('def.o.length')==n+1,'place'
        for _ in range(8): tap('tool')
        pg.touchscreen.tap(box['x']+box['width']*.5,box['y']+box['height']*.3); assert pg.evaluate('def.o.length')==n,'erase'
        tap('world'); tap('storm'); assert pg.evaluate('def.w==1&&def.s==1')
        assert pg.evaluate('$("bar").scrollWidth<=$("bar").clientWidth'),'bar fits'; pg.screenshot(path=f'/tmp/edit{w}.png')
        tap('test'); pg.evaluate('L.go=true;L.x=91.95'); pg.wait_for_timeout(400); code=pg.locator('textarea').input_value(); assert code.startswith('PIP1.')
        tap('keep'); pg.reload(); tap('editor'); tap('mine'); tap('m0'); assert pg.evaluate('run.type=="custom"&&def.w==1')
        pg.keyboard.press('Escape'); tap('home'); tap('editor'); tap('mine'); pg.locator('textarea').fill('nonsense'); tap('import'); assert 'not a valid' in pg.locator('#menu').inner_text()
        pg.locator('textarea').fill(code); tap('import'); assert pg.evaluate('mode=="play"')
        pg.evaluate('L.go=true;L.x=91.95'); pg.wait_for_timeout(400); assert pg.evaluate('total()==0&&S.xp==0'),'custom gives no rewards'
        pg.evaluate('start("camp",6)'); pg.wait_for_timeout(200); pg.screenshot(path='/tmp/boss.png')
        pg.evaluate('L.go=true;L.x=92;L.hp=9'); pg.wait_for_timeout(300); assert pg.evaluate('mode=="play"&&L.x==92'),'door locked'
        pg.evaluate('L.flowers.forEach(f=>f.g=1)'); pg.wait_for_timeout(1600); assert pg.evaluate('S.stars[6]>0'),'door opens'
        pg.evaluate('S.flakes={1:1,2:1,3:1,4:1,5:1,6:1};days(0)'); tap('x0'); assert pg.evaluate('L.storm&&L.lock')
        pg.evaluate('L.go=true;L.hp=.0001;L.obs=[];L.t=1'); pg.wait_for_timeout(1600); assert 'melted' in pg.locator('#menu').inner_text()
        print(w,h,'editor, boss, secret passed',errs); c.close()
    b.close()
