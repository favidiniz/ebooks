import sys, numpy as np
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
a = np.asarray(Image.open(src).convert('RGB')).astype(np.float32) / 255
# white balance: pull down red/orange, lift blue
a[..., 0] *= 0.82; a[..., 1] *= 0.95; a[..., 2] = np.clip(a[..., 2] * 1.22 + 0.03, 0, 1)
# desaturate
g = a @ np.array([.299, .587, .114], np.float32)
a = g[..., None] + (a - g[..., None]) * 0.58
# cream highlights, deep neutral shadows
a = np.clip(a, 0, 1) ** 1.04
hi = np.clip((g - .55) / .45, 0, 1)[..., None]
cream = np.array([0.98, 0.95, 0.89], np.float32)
a = a * (1 - hi * .18) + cream * a.max(axis=2, keepdims=True) * hi * .18
Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(dst, quality=93)
