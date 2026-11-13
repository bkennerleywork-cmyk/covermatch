"""Rebuild every product under your brand and package upload-ready folders + zips.

    python3 kdp/make_release.py "Your Shop Name"

Output: kdp/release/
"""
import os
import shutil
import subprocess
import sys
import zipfile

PLACEHOLDER = "Serene Lines Studio"
brand = sys.argv[1] if len(sys.argv) > 1 else PLACEHOLDER
ROOT = os.path.dirname(os.path.abspath(__file__))
REL = os.path.join(ROOT, "release")
ELF = os.path.join(ROOT, "elf-magic-25-days")
MAN = os.path.join(ROOT, "mandala-coloring-book")


def run(cwd, *args):
    subprocess.run([sys.executable, *args], cwd=cwd, check=True)


def copy_md(src, dst):
    with open(src) as f:
        text = f.read().replace(PLACEHOLDER, brand)
    with open(dst, "w") as f:
        f.write(text)


def zipdir(folder):
    z = folder + ".zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for base, _, files in os.walk(folder):
            for fn in sorted(files):
                p = os.path.join(base, fn)
                zf.write(p, os.path.relpath(p, os.path.dirname(folder)))
    return z


print(f"Building under brand: {brand}")
run(ELF, "build.py", brand)
run(MAN, "build_book.py", brand)

shutil.rmtree(REL, ignore_errors=True)

# Etsy / Gumroad / Shopify printable
e = os.path.join(REL, "1-etsy-25-days-of-elf-magic")
os.makedirs(os.path.join(e, "files-buyers-download"))
os.makedirs(os.path.join(e, "listing-photos"))
for fn in ("25-days-of-elf-magic-US-Letter.pdf", "25-days-of-elf-magic-A4.pdf"):
    shutil.copy(os.path.join(ELF, "output", fn), os.path.join(e, "files-buyers-download", fn))
subprocess.run(["pdftoppm", "-r", "200", "-png", "-f", "1", "-l", "1", "-singlefile",
                os.path.join(ELF, "output", "25-days-of-elf-magic-US-Letter.pdf"),
                os.path.join(ELF, "listing-images", "00-cover")], check=True)
for fn in sorted(os.listdir(os.path.join(ELF, "listing-images"))):
    shutil.copy(os.path.join(ELF, "listing-images", fn), os.path.join(e, "listing-photos", fn))
copy_md(os.path.join(ELF, "LISTING.md"), os.path.join(e, "LISTING.md"))

# Amazon KDP paperback
k = os.path.join(REL, "2-amazon-kdp-mandala-serenity")
os.makedirs(k)
for fn in ("interior.pdf", "cover.pdf"):
    shutil.copy(os.path.join(MAN, "output", fn), os.path.join(k, fn))
subprocess.run(["pdftoppm", "-r", "100", "-png", "-singlefile", os.path.join(MAN, "output", "cover.pdf"),
                os.path.join(k, "cover-preview")], check=True)
copy_md(os.path.join(MAN, "KDP_LISTING.md"), os.path.join(k, "KDP_LISTING.md"))

copy_md(os.path.join(ROOT, "START-HERE.md"), os.path.join(REL, "START-HERE.md"))
for d in (e, k):
    print("zip:", zipdir(d))
print("Done ->", REL)
