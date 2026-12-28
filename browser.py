from playwright.sync_api import sync_playwright
import pathlib
url=(pathlib.Path(__file__).parent.parent/'index.html').resolve().as_uri()
with sync_playwright() as p:
    b=p.chromium.launch(); errs=[]
    for w,h in [(320,568),(390,760),(1280,720)]:
        c=b.new_context(viewport={'width':w,'height':h},has_touch=True); pg=c.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(url); tap=lambda a:pg.locator(f'[data-a={a}]').first.tap()
        for s in ['worlds','modes','ward','awards','set']:
            tap(s); assert pg.evaluate('menu.scrollWidth<=menu.clientWidth'),s; tap('home')
        for m in ['daily','weekly','endless','swing']:
            tap('modes'); tap(m); pg.touchscreen.tap(w/2,h*.4); pg.wait_for_timeout(300)
            assert pg.evaluate('L.go'),m; pg.keyboard.press('Escape'); tap('restart'); pg.keyboard.press('Escape'); tap('home')
        tap('worlds'); tap('z0'); tap('l1'); pg.wait_for_timeout(200); pg.keyboard.press('Space'); assert pg.evaluate('L.chill')==2; pg.evaluate('L.go=true'); pg.keyboard.press('Space'); assert pg.evaluate('L.chill')==1
        pg.screenshot(path='/tmp/play.png'); pg.evaluate('L.go=true;L.x=91.95;L.wait=0'); pg.wait_for_timeout(1600)
        assert pg.locator('h1').inner_text()=='Pip is home'; pg.reload(); assert pg.evaluate('S.stars[1]>0 && S.ach[0]===1')
        tap('set'); pg.locator('[data-v=music]').fill('0'); pg.reload(); assert pg.evaluate('S.music')==0
        pg.locator('[data-a=l2]').tap(); pg.evaluate('L.go=true;L.hp=.0001;L.obs=[]'); pg.wait_for_timeout(1600); assert 'melted' in pg.locator('h1').inner_text()
        tap('home'); tap('set'); tap('creator'); tap('home'); tap('modes'); tap('d1'); assert pg.evaluate('L.hp')==.5; pg.evaluate('L.go=true;L.x=91.95'); pg.wait_for_timeout(1600); tap('copy'); tap('home'); tap('set'); tap('wipe'); tap('yes'); assert pg.evaluate('total()')==0
        print(w,h,'passed'); c.close()
    pg=b.new_page(); pg.goto(url); pg.evaluate('localStorage.clear();localStorage.setItem("pip1",JSON.stringify({stars:{1:3},hat:1,sound:false}))'); pg.reload()
    print(pg.evaluate('JSON.stringify([S.stars,S.hat,S.music])')); assert pg.evaluate('S.stars[1]==3&&S.hat==1&&S.music==0'); print('old save migrates; errors:',errs)
    pg.set_viewport_size({'width':390,'height':760}); pg.evaluate('S.creator=false;S.stars={1:3}'); [ (pg.evaluate(f'start("camp",{n});L.go=true;L.hp=9'), pg.wait_for_timeout(3500), pg.screenshot(path=f'/tmp/w{n}.png')) for n in (25,31,37,43)]; print('fps',pg.evaluate('new Promise(r=>{let n=0,t=performance.now();(function f(){if(++n<90)requestAnimationFrame(f);else r(Math.round(90000/(performance.now()-t)))})()})'),'errors',errs); b.close()
