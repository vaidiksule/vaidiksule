"""Redraw the dot portrait in assets/hero.svg.  usage: python scripts/portrait.py photo.png x y w
Crops the photo at (x, y), w wide, drops the background and draws it as dots.
The outline below is placed by hand for the current photo, so a new photo needs a new one."""
import re, sys
import cv2, numpy as np
W, H, S = 146, 157, 3.38              # dots across, dots down, size on the card
K = 3


def cutout(im):
    big = cv2.resize(im, None, fx=K, fy=K, interpolation=cv2.INTER_CUBIC)
    m = np.full(big.shape[:2], cv2.GC_BGD, np.uint8)
    E = lambda c, a, v: cv2.ellipse(m, (c[0]*K, c[1]*K), (a[0]*K, a[1]*K), 0, 0, 360, v, -1)
    P = lambda pts, v: cv2.fillPoly(m, [np.array(pts, np.int32)*K], v)
    E((270, 305), (84, 96), cv2.GC_PR_BGD); E((271, 300), (73, 84), cv2.GC_PR_FGD)
    P([(105, 722), (125, 440), (215, 375), (330, 350), (430, 400), (500, 600), (520, 722)], cv2.GC_PR_FGD)
    E((264, 322), (44, 54), cv2.GC_FGD); E((270, 262), (52, 30), cv2.GC_FGD)
    P([(165, 700), (165, 450), (230, 400), (320, 390), (395, 430), (420, 700)], cv2.GC_FGD)
    cv2.grabCut(big, m, None, np.zeros((1, 65)), np.zeros((1, 65)), 6, cv2.GC_INIT_WITH_MASK)
    fg = np.isin(m, (1, 3)).astype(np.uint8)
    disc = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))
    fg = cv2.erode(cv2.morphologyEx(cv2.morphologyEx(fg, cv2.MORPH_CLOSE, disc(9)), cv2.MORPH_OPEN, disc(37)), disc(9))
    return big, cv2.GaussianBlur(fg.astype(np.float32), (0, 0), 2)


def dots(im, x, y, w, amount=.75, gamma=1.45, lo=.03, hi=.7):
    h = round(w * H / W)
    big, fg = cutout(im)
    g = cv2.cvtColor(big, cv2.COLOR_BGR2GRAY)
    g = cv2.bilateralFilter(g, 7, 12, 5).astype(np.float32) / 255
    crop = lambda a: cv2.resize(a[y*K:(y+h)*K, x*K:(x+w)*K], (W, H), interpolation=cv2.INTER_AREA)
    g, a = crop(g), crop(fg)
    g = g + amount * (g - cv2.GaussianBlur(g, (0, 0), 2.2))
    yy, xx = np.mgrid[0:H, 0:W]
    g = np.clip((g - lo) / (hi - lo), 0, 1) ** gamma
    px, py = xx/W*w + x, yy/H*h + y
    head = 1 / (1 + np.exp((((px-268)/76)**2 + ((py-292)/92)**2 - 1) * 9))
    g *= .3 + .7 * head                                                # the shirt stays quieter than the face
    edge = np.clip(np.minimum(np.minimum(xx, W-1-xx) / 14, (H-1-yy) / 40), 0, 1)
    return np.where(a > .5, g, 0) * edge


def svg(g):
    r, out = np.round(np.sqrt(g) * 8).astype(int), []
    for j in range(H):
        s = ''
        for v in range(1, 9):
            q = np.where(r[j] == v)[0]
            if len(q):
                s += f'<path stroke-width="{v*.12:.2f}" d="M{q[0]} {j}h0' + ''.join(f'm{b-a} 0h0' for a, b in zip(q, q[1:])) + '"/>'
        if s: out.append(f'<g class="r" style="animation-delay:{j*9}ms">{s}</g>')
    return ''.join(out)


if __name__ == '__main__':
    g = dots(cv2.imread(sys.argv[1]), *map(int, sys.argv[2:5]))
    t = open('assets/hero.svg').read()
    t, k = re.subn(r'<g transform="translate\(684 6\) scale\([\d.]+\)"([^>]*)>.*?</g>(?=</g>\n)',
                   lambda m: f'<g transform="translate(684 6) scale({S})"{m[1]}>' + svg(g), t, count=1, flags=re.S)
    assert k == 1
    open('assets/hero.svg', 'w').write(t)
