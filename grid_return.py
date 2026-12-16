"""Synthetic editor test, generated with OpenAI Codex. Requires Playwright and both engines."""
from pathlib import Path
import os,sys
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parent
url='https://estona815.github.io/inkbridge/index.html' if '--live' in sys.argv else (root/'index.html').as_uri()
with sync_playwright() as pw:
 for e,w in [(pw.chromium,320),(pw.webkit,1100)]:
    b=e.launch(executable_path=os.getenv('PLAYWRIGHT_WEBKIT_PATH') if e==pw.webkit else None)
    p=b.new_page(viewport=dict(width=w,height=830))
    p.set_default_timeout(6500)
    errors=[]
    p.on('pageerror',lambda err:errors.append(str(err)))
    assert p.goto(url).body()==(root/'index.html').read_bytes()
    p.wait_for_timeout(100)
    def snap():
        return p.evaluate("""()=>[sample.selectedIndex,rows.slice(),plan,document.querySelector('#grid').innerHTML,
          ...['heading','baseline','weak','cost','tested','proof'].map(id=>document.getElementById(id).textContent),
          ...(plan?[extra.value,impact.textContent,pairCount.textContent]:[])]""")
    for i in (1,2,3,0):
        p.select_option('#sample',index=i)
        original=snap()
        p.locator('#grid button').nth(4).click()
        if i!=2 and p.is_enabled('#after'):
            p.click('#after')
            if p.is_visible('#extra'):p.select_option('#extra',index=1)
        edited=snap()
        assert edited[1]!=original[1] and edited[0]==i
        if i==1:
            assert edited[10]=='18' and '37 printed' in edited[9]
        p.click('#labs a[href="compare.html"]')
        p.wait_for_url('**/compare.html')
        p.go_back()
        p.wait_for_timeout(180)
        assert snap()==edited,('back',i)
        p.reload()
        p.wait_for_timeout(180)
        assert snap()==edited,('reload',i)
        p.click('#reset')
        assert snap()==original,('reset',i)
        p.reload()
        p.wait_for_timeout(180)
        assert snap()==original,('reset reload',i)
    assert not errors,errors
    print(e.name,'4 films: edited grid, Back, reload, reset and reload passed')
    b.close()
