"""生徒が 一括ダウンロード する html_nyumon.zip を 作る。
python make_zip.py   （この フォルダで 実行。ファイルを 足したり 直したり したら 毎回）
zip の 中は HTML入門/ フォルダ 1つ。README.md・make_zip.py・JavaScript入門/make_js.py・zip 自身は 入れない。"""
import os, zipfile
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "html_nyumon.zip")
SKIP = {"README.md", "make_zip.py", "html_nyumon.zip", os.path.join("JavaScript入門", "make_js.py")}
files = []
for root, dirs, names in os.walk(HERE):
    dirs.sort()
    for n in sorted(names):
        rel = os.path.relpath(os.path.join(root, n), HERE)
        if rel in SKIP or n.startswith("."):
            continue
        files.append(rel)
with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for rel in files:
        info = zipfile.ZipInfo("HTML入門/" + rel.replace(os.sep, "/"), (2026, 12, 10, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        with open(os.path.join(HERE, rel), "rb") as f:
            z.writestr(info, f.read())
print(len(files), "files ->", OUT)
