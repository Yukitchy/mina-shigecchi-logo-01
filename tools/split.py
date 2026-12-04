# gen/N.png（ChatGPT生成）を形を変えずに切り分けるだけ: 上=ロックアップ、下=単体マーク
import sys, os
from PIL import Image
def white(p):
    im = Image.open(p).convert('RGBA'); bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im); return bg.convert('RGB').point(lambda v: 255 if v > 242 else v)  # 生成画像のうっすら灰色の地だけ純白に（形は触らない）
def bands(g, axis_len, ink):
    out, s = [], None
    for i in range(axis_len):
        if ink(i) and s is None: s = i
        if not ink(i) and s is not None: out.append([s, i]); s = None
    if s is not None: out.append([s, axis_len])
    m = []  # 小さな隙間(<3%)は同じ塊として結合
    for b in out:
        if m and b[0] - m[-1][1] < axis_len * .03: m[-1][1] = b[1]
        else: m.append(b)
    return [b for b in m if b[1] - b[0] > axis_len * .02]
def trim(im, pad):
    g = im.convert('L').point(lambda v: 255 if v < 235 else 0); bb = g.getbbox()
    c = im.crop(bb); W, H = c.size; p = int(max(W, H) * pad)
    o = Image.new('RGB', (W + 2*p, H + 2*p), 'white'); o.paste(c, (p, p)); return o
def run(n):
    im = white(f'gen/{n}.png'); g = im.convert('L').point(lambda v: 255 if v < 235 else 0)
    W, H = im.size; px = g.load()
    rows = bands(g, H, lambda y: any(px[x, y] for x in range(0, W, 2)))
    assert len(rows) >= 2, f'{n}: bands={rows}'
    top = im.crop((0, rows[0][0], W, rows[0][1])); bot = im.crop((0, rows[-1][0], W, rows[-1][1]))
    os.makedirs('out', exist_ok=True)
    lock = trim(top, .04); lock.save(f'out/{n}-lockup.png')
    ic = trim(bot, .06); s = max(ic.size); sq = Image.new('RGB', (s, s), 'white'); sq.paste(ic, ((s-ic.size[0])//2, (s-ic.size[1])//2))
    sq.resize((512, 512), Image.LANCZOS).save(f'out/{n}-icon.png')
    for z in (16, 32, 180): sq.resize((z, z), Image.LANCZOS).save(f'out/{n}-{z}.png')
    og = Image.new('RGB', (1200, 630), 'white'); l = lock.copy(); l.thumbnail((1040, 420), Image.LANCZOS)
    og.paste(l, ((1200-l.size[0])//2, (630-l.size[1])//2)); og.save(f'out/{n}-og.jpg', quality=90)
    print(n, 'ok', lock.size, ic.size)
for n in sys.argv[1:]: run(n)
