"""Make every web image for the site from the source photos (run from the repo root).
Sources: Downloads/stephanie_cv (photos, build cutouts, assets) and stephanie_montage graphics."""
import os, json
from PIL import Image, ImageOps
CV = "C:/Users/inkha/Downloads/stephanie_cv/"
OUT = "assets/img/"
def save(im, path, w=None, h=None, q=82):
    if w and im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    if h and im.height > h: im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    im.save(path, quality=q, method=6) if path.endswith(".webp") else im.save(path, quality=q, optimize=True, progressive=True)
    return im.size
# hero: square crop of the cleaned sunset photo, and her cutout at the same place
bg = Image.open(CV + "build/sunset_clean.jpg").convert("RGB")
X0, Y0, S = 0, 1450, 4335
crop = bg.crop((X0, Y0, X0 + S, Y0 + S)); print("hero_bg", save(crop, OUT + "hero_bg.webp", w=2000, q=80))
cut = Image.open(CV + "build/cut_sunset.png"); cx1, cy1 = 1482, 2216
pos = {"left": (cx1 - X0) / S * 100, "top": (cy1 - Y0) / S * 100, "width": cut.width / S * 100, "height": cut.height / S * 100}
print("hero cut", save(cut, OUT + "hero_her.webp", h=2000, q=85), {k: round(v, 3) for k, v in pos.items()})
json.dump(pos, open("build_tools/hero_pos.json", "w"), indent=1)
print("dribble", save(Image.open(CV + "build/cut_dribble.png"), OUT + "her_dribble.webp", h=1100, q=85))
# gallery
G = [("sunset", "build/sunset_clean.jpg", "training", "Training under a Newcastle sunset"),
     ("trophy", "photos/trophy_55143620195.jpg", "honours", "BUCS Northern Conference Finals champions"),
     ("dribble", "photos/dribble_55687882714.jpg", "match", "Driving forward with the captain armband"),
     ("pass", "photos/pass_55687706831.jpg", "match", "Switching play for Northumbria"),
     ("strike", "photos/match_55642761160.jpg", "match", "Striking from distance"),
     ("carry", "photos/match_55642482128.jpg", "match", "Carrying the ball past pressure"),
     ("scan", "photos/match_55642338181.jpg", "match", "Scanning before receiving"),
     ("close", "photos/match_55642754360.jpg", "match", "Close control in tight spaces"),
     ("run", "photos/match_55642754515.jpg", "match", "Breaking forward with the ball"),
     ("shot", "photos/match_55642759200.jpg", "match", "Arriving to shoot"),
     ("drive", "photos/match_55642761030.jpg", "match", "Leading from midfield"),
     ("vision", "photos/match_55642756435.jpg", "match", "Head up, picking the pass"),
     ("passing", "photos/match_55686714832.jpg", "match", "Playing out from the middle"),
     ("press", "photos/match_55687823318.jpg", "match", "Pressing to win it back"),
     ("touch", "photos/volley_55529143090.jpg", "training", "First touch in training")]
gal = []
for key, src, cat, cap in G:
    im = ImageOps.exif_transpose(Image.open(CV + src)).convert("RGB")
    full = save(im, OUT + f"gallery/{key}.webp", w=2000 if im.width >= im.height else None, h=2000 if im.height > im.width else None, q=80)
    th = save(im, OUT + f"gallery/{key}_s.webp", w=900 if im.width >= im.height else None, h=1100 if im.height > im.width else None, q=74)
    gal.append({"key": key, "cat": cat, "caption": cap, "w": full[0], "h": full[1]})
json.dump(gal, open("build_tools/gallery.json", "w"), indent=1)
# logos and flags
for n in ["logo_palo_verde.png", "logo_albion.png", "logo_lvsa.png", "i2i_logo_white.png", "nu_logo_white.png", "flag_mx.svg", "flag_us.svg"]:
    src = CV + "assets/" + n
    dst = OUT + "logos/" + n.replace(".png", ".webp") if n.endswith(".png") else OUT + "logos/" + n
    if n.endswith(".png"): save(Image.open(src).convert("RGBA"), dst, h=400, q=90)
    else: open(dst, "wb").write(open(src, "rb").read())
# social share image from the title slide
ts = Image.open("C:/Users/inkha/Downloads/stephanie_montage/graphics/title_slide_4k.png").convert("RGB")
w = ts.width; h = round(w / 1.905); y = (ts.height - h) // 2
save(ts.crop((0, y, w, y + h)).resize((1200, 630), Image.LANCZOS), OUT + "og.jpg", q=85)
# CV files and preview
for f in ["Stephanie_Reyes_CV.pdf", "Stephanie_Reyes_CV.jpg"]: open("assets/docs/" + f, "wb").write(open(CV + f, "rb").read())
print("cv preview", save(Image.open(CV + "Stephanie_Reyes_CV.jpg").convert("RGB"), OUT + "cv_preview.webp", w=1400, q=85))
print("done", len(gal), "gallery images")
