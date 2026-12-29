import cv2, numpy as np
# Premium label photo
im = cv2.imread('reel/label.jpg'); g = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
reg = np.zeros(im.shape[:2], np.uint8); reg[1170:1430, 750:1045] = 1
txt = ((g[..., 2] > 70) & (g[..., 1] > 60)).astype(np.uint8) * reg   # gold pixels
m = cv2.dilate(txt, np.ones((9, 9), np.uint8))
out = cv2.inpaint(im, m * 255, 7, cv2.INPAINT_TELEA)
cv2.imwrite('ene27/label-reel1-sin-anos.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 94])
cv2.imwrite('/tmp/claude-0/s/473072857870/i1.jpg', out[1050:1550, 600:1150])
# Therapy label photo
im = cv2.imread('reel2/label.jpg'); s = 1 / 0.5265
H, W = im.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]
c = (721 + 0.64 * (xx / s - 421)) * s
band = ((np.abs(yy - c) < 17 * s) & (xx > 398 * s) & (xx < 570 * s)).astype(np.uint8)
gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
txt = (gray < 150).astype(np.uint8) * band
m = cv2.dilate(txt, np.ones((7, 7), np.uint8))
out = cv2.inpaint(im, m * 255, 7, cv2.INPAINT_TELEA)
cv2.imwrite('ene27/label-reel2-sin-anos.jpg', out, [cv2.IMWRITE_JPEG_QUALITY, 94])
cv2.imwrite('/tmp/claude-0/s/473072857870/i2.jpg', out[1200:1750, 700:1150])
