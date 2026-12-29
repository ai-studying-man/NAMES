from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(headless=True)
 for width in [320,360,390,430]:
  t=b.new_page(viewport={'width':width,'height':780},is_mobile=True,has_touch=True)
  t.set_default_timeout(3500)
  t.on('pageerror',lambda e:print(e))
  t.goto('http://127.0.0.1:8999/')
  t.wait_for_selector('nav button')
  assert t.evaluate('document.body.scrollWidth')==width
  t.tap('.primary');t.get_by_text('1장 추가',exact=True).tap();t.fill('#f0','홍길동');t.fill('#f4','010-0000-0000');t.tap('form button')
  t.wait_for_selector('.open');t.wait_for_timeout(200)
  assert t.locator('.call').get_attribute('href')=='tel:01000000000'
  t.reload();t.wait_for_selector('.open')
  t.evaluate("S.cards=Array.from({length:35},(_,i)=>({...S.cards[0],id:i+1}));render()")
  t.evaluate("scrollTo(0,950)");t.wait_for_timeout(350)
  y=t.evaluate('scrollY')
  t.locator('.open').nth(10).tap()
  t.wait_for_selector('dialog[open]')
  t.go_back();t.wait_for_selector('dialog',state='hidden')
  assert t.evaluate('scrollY') == y
  print(width,y,t.evaluate('scrollY'),flush=True)
  t.close()
