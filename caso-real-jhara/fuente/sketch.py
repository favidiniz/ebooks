"""Genera line-art SVG (paths) a partir de una imagen + máscara alpha opcional.
uso: python3 -I sketch.py src.png out.json [lo hi minlen maxpaths blur]"""
import sys, json, cv2, numpy as np
src, out = sys.argv[1], sys.argv[2]
lo, hi, minlen, maxp, blur = (float(x) for x in (sys.argv[3:8] + ['40', '110', '40', '180', '5'][len(sys.argv[3:8]):]))
im = cv2.imread(src, cv2.IMREAD_UNCHANGED)
h, w = im.shape[:2]
rgb = im[:, :, :3]
g = cv2.cvtColor(rgb, cv2.COLOR_BGR2GRAY)
g = cv2.bilateralFilter(g, 9, 60, 60)
g = cv2.GaussianBlur(g, (int(blur) | 1, int(blur) | 1), 0)
e = cv2.Canny(g, lo, hi)
if im.shape[2] == 4:
    a = im[:, :, 3]
    m = (a > 128).astype(np.uint8) * 255
    # silueta exterior siempre presente
    e = cv2.bitwise_and(e, cv2.erode(m, np.ones((5, 5), np.uint8)))
    e = cv2.bitwise_or(e, cv2.Canny(m, 50, 150))
e = cv2.dilate(e, np.ones((2, 2), np.uint8))
cs, _ = cv2.findContours(e, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
paths = []
for c in cs:
    L = cv2.arcLength(c, False)
    if L < minlen: continue
    c = cv2.approxPolyDP(c, 1.6, False)[:, 0, :]
    if len(c) < 3: continue
    # contornos de Canny dilatado son ida y vuelta: quedarse con la mitad
    n = len(c)
    c = c[: max(3, n // 2 + 1)]
    pts = c.astype(float)
    d = 'M%.1f %.1f' % tuple(pts[0])
    for i in range(1, len(pts) - 1):
        mx, my = (pts[i] + pts[i + 1]) / 2
        d += ' Q%.1f %.1f %.1f %.1f' % (pts[i][0], pts[i][1], mx, my)
    d += ' L%.1f %.1f' % tuple(pts[-1])
    paths.append((L, d, float(pts[:, 1].mean()), float(pts[:, 0].mean())))
paths.sort(key=lambda p: -p[0])
paths = paths[: int(maxp)]
json.dump({'w': w, 'h': h, 'paths': [{'d': d, 'len': L / 2, 'y': y, 'x': x} for L, d, y, x in paths]}, open(out, 'w'))
print(out, len(paths))
