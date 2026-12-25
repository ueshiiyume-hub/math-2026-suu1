"""撮った画像を1枚に並べる。使い方：python sheet.py <フォルダ> <先頭の文字 L・P・v> <列> <出力.png> [ページ 例 0-12]"""
import sys, glob, os
from PIL import Image
d, m, cols, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
a, b = map(int, sys.argv[5].split('-')) if len(sys.argv) > 5 else (0, 999)
F = [f for f in sorted(glob.glob(f'{d}/{m}*.png')) if m == 'v' or a <= int(os.path.basename(f)[1:4]) <= b]
w = 2560 // cols - 6; im = Image.open(F[0]); h = w * im.height // im.width
S = Image.new('RGB', ((w + 6) * cols, (h + 6) * -(-len(F) // cols)), 'gray')
for i, f in enumerate(F): S.paste(Image.open(f).convert('RGB').resize((w, h)), ((w + 6) * (i % cols), (h + 6) * (i // cols)))
S.save(out); print(len(F), S.size)
