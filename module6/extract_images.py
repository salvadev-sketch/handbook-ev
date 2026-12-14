"""Recreate the images used by the task files from the Book 1 source (images are not committed).
Name pPAGE_K = K-th image on that PDF page, ordered top-to-bottom then left-to-right. Needs pymupdf."""
import io, re, sys, glob, os
import pymupdf
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1]
doc = pymupdf.open(os.path.join(here, '..', 'sources', 'Book1_EV_Hybrid_Technician_Notes.pdf'))
names = set()
for f in glob.glob(os.path.join(here, 'task*.md')):
    names |= set(re.findall(r'img:(p\d+_\w+)', open(f, encoding='utf-8').read()))
def get(page, k):
    info = sorted(doc[page - 1].get_image_info(xrefs=True), key=lambda i: (i['bbox'][1], i['bbox'][0]))
    return Image.open(io.BytesIO(doc.extract_image(info[k]['xref'])['image'])).convert('RGB')
for n in sorted(names):
    if n == 'p602_c':   # p602 updater figure with the source heading and caption trimmed off
        im = get(602, 0).crop((0, 27, 714, 519))
    else:
        page, k = n[1:].split('_'); im = get(int(page), int(k))
    im.save(os.path.join(out, n + '.png'))
print(len(names), 'images extracted')
