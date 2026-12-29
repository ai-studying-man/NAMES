"""Run against a local server at port 8999 with Playwright, Pillow and Noto Sans CJK."""
from io import BytesIO
import os
from PIL import Image, ImageFont, ImageDraw
from playwright.sync_api import sync_playwright


def card(i, org, name):
    image = Image.new('RGB', (900, 500), 'white')
    draw = ImageDraw.Draw(image)
    for j, line in enumerate([org, name + ' 과장', '개발팀', 'Tel 02-0000-1234']):
        font = ImageFont.truetype(os.getenv('CARD_FONT','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'), 54, index=1)
        draw.text((65, 28 + j*110), line, font=font, fill='#123456')
    bg = Image.new('RGB', (1200, 800), '#374154')
    bg.paste(image, (150,150))
    out = BytesIO()
    bg.rotate(i*5, fillcolor='#374154').save(out, 'JPEG', quality=96)
    return {'name':f'{i}.jpg','mimeType':'image/jpeg','buffer':out.getvalue()}


with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROME_BIN'),headless=True)
    t=b.new_page(viewport={'width':360,'height':780},is_mobile=True,has_touch=True)
    t.on('pageerror',lambda e:print(e,flush=True))
    t.set_default_timeout(6000)
    t.goto('http://127.0.0.1:8999/')
    t.tap('.primary')
    t.set_input_files('#many',[card(i,*pair) for i,pair in enumerate([('서울특별시청','김민수'),('한화시스템','박지훈'),('국방기술품질원','윤서현')])])
    t.wait_for_function('batch.items.every(x=>x.done)',timeout=100000)
    result=t.evaluate('batch.items.map(x=>[x.v[0],x.v[2],x.useCrop,x.stage])')
    print(result,flush=True)
    assert [row[0] for row in result] == ["김민수", "박지훈", "윤서현"]
    assert all(row[2] for row in result)
    assert t.inner_text('#count')=='0장'
    rows=t.locator('.draft')
    rows.nth(1).locator('.review').tap()
    assert t.evaluate('D.scrollWidth<=D.clientWidth')
    rows.nth(1).locator('input').first.fill('테스트 수정')
    rows.nth(0).locator('.review').tap()
    rows.nth(1).locator('.review').tap()
    assert rows.nth(1).locator('input').first.input_value()=='테스트 수정'
    save=rows.nth(1).locator('button[type=submit]')
    t.once('dialog',lambda d:d.dismiss())
    save.tap()
    assert t.inner_text('#count')=='0장'
    t.once('dialog',lambda d:d.accept())
    save.tap()
    t.wait_for_function("S.cards.length===1")
    assert t.evaluate('S.cards[0].img===batch.items[1].crop')
    t.once('dialog',lambda d:d.accept())
    t.tap('#finish')
    t.wait_for_selector('dialog',state='hidden')
    t.reload()
    t.wait_for_selector('.open')
    assert t.inner_text('#count')=='1장' and '테스트 수정' in t.inner_text('.open')
    print('approval, persistence and discard OK')
