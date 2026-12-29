import sys, cv2, numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = np.array(Image.open(src).convert('RGBA'))
a = im[..., 3]
m = (a > 20).astype(np.uint8)
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))
o = cv2.morphologyEx(m, cv2.MORPH_OPEN, k)
n, lab, st, _ = cv2.connectedComponentsWithStats(o)
big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
keep = cv2.dilate((lab == big).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
im[..., 3] = (a * keep).astype(np.uint8)
ys, xs = np.where(im[..., 3] > 20)
im = im[ys.min():ys.max()+1, xs.min():xs.max()+1]
Image.fromarray(im).save(dst)
print(dst, im.shape[1], im.shape[0])
