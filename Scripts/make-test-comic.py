import sys, zipfile
from PIL import Image
out, src = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
with zipfile.ZipFile(out, "w", zipfile.ZIP_STORED) as z:
    for i in range(1, 6):
        tmp = f"/tmp/uitest-page-{i}.jpg"
        # Each page gets its own colours (same layout), so turning a page is visible in the recording.
        r, g, b = im.split()
        chans = [(r, g, b), (g, b, r), (b, r, g), (r, b, g), (b, g, r)][i - 1]
        Image.merge("RGB", chans).save(tmp, quality=88)
        z.write(tmp, f"page{i:02d}.jpg")
