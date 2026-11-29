"""CW 032 compositor: moving stills / maps / counters / quote cards (all frames move; nothing holds > 3 s).
shot opts: bg=key|None, move=(z0,z1,cx0,cy0,cx1,cy1), fit='cover'|'contain', dim=0..1, layers=[...]
layer: {'k':'text','s':str,'x':,'y':,'size':,'font':'osw|bold|anton|mono','col':'#hex','t0':,'anim':'fade|rise|type','a':'l|c|r','w':maxwidth}
       {'k':'rect','x','y','w','h','col','t0','alpha'} {'k':'num','from','to','t0','t1','x','y','size','fmt'}
       {'k':'pin','city','map','t0','col','label'} {'k':'arc','a','b','map','t0','t1','col'}  (map coords from maps.json)
"""
import json, math, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
EP = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 1920, 1080, 30
FONTS = {"osw": "Oswald-Medium.ttf", "bold": "Oswald-Bold.ttf", "anton": "Anton.ttf", "mono": "PlexMono.ttf"}
_fc, _ic, MAPS = {}, {}, json.load(open(f"{EP}/img/maps.json")) if os.path.exists(f"{EP}/img/maps.json") else {}
def font(k, s):
    key = (k, s)
    if key not in _fc: _fc[key] = ImageFont.truetype(f"{EP}/fonts/{FONTS[k]}", s)
    return _fc[key]
def ease(t): t = min(1, max(0, t)); return t * t * t * (t * (t * 6 - 15) + 10)
def hexc(c, a=255): c = c.lstrip("#"); return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), a)
def load(path, key):
    if key not in _ic:
        im = cv2.imread(path, cv2.IMREAD_COLOR)
        if im is None: raise SystemExit("missing image " + path)
        _ic[key] = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
    return _ic[key]
def camera(img, mv, p, fit="cover"):
    """crop window (zoom z, centre cx,cy in 0..1 of the image) -> W x H frame, subpixel."""
    ih, iw = img.shape[:2]
    z0, z1, cx0, cy0, cx1, cy1 = mv; e = ease(p)
    z = z0 + (z1 - z0) * e; cx = cx0 + (cx1 - cx0) * e; cy = cy0 + (cy1 - cy0) * e
    sc = (max if fit == "cover" else min)(W / iw, H / ih) * z
    # affine: output pixel -> source
    M = np.array([[sc, 0, W / 2 - cx * iw * sc], [0, sc, H / 2 - cy * ih * sc]], np.float32)
    if fit == "contain" and z <= 1.0001:
        pass
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_AREA if sc < 0.7 else cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
def wrap(draw, s, f, maxw):
    res = []
    for part in s.split("\n"):
        out, cur = [], ""
        for w in part.split(" "):
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=f) > maxw and cur: out.append(cur); cur = w
            else: cur = t
        res += out + [cur]
    return res
def draw_layers(frame, layers, t, mapname=None, mv=None, p=0):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for L in layers:
        k = L["k"]; t0 = L.get("t0", 0); lt = t - t0
        if lt < 0: continue
        al = ease(lt / 0.45)
        if k == "rect":
            c = hexc(L["col"], int(255 * L.get("alpha", 1) * al)); d.rectangle([L["x"], L["y"], L["x"] + L["w"] * (ease(lt / L["grow"]) if L.get("grow") else 1), L["y"] + L["h"]], fill=c)
        elif k in ("text", "num"):
            if k == "num":
                v = L["from"] + (L["to"] - L["from"]) * ease(lt / max(0.1, L["t1"] - t0)); s = L.get("fmt", "{:,.0f}").format(v)
            else: s = L["s"]
            f = font(L.get("font", "bold"), L.get("size", 60)); col = hexc(L.get("col", "#ECE7DC"), int(255 * al))
            an = L.get("anim", "fade"); x, y = L["x"], L["y"]
            if an == "rise": y += int(26 * (1 - ease(lt / 0.55)))
            if an == "type": s = s[: int(len(s) * min(1, lt / L.get("dur", 1.2)))]; col = hexc(L.get("col", "#ECE7DC"))
            lines = wrap(d, s, f, L.get("w", 1700)) if k == "text" else [s]
            lh = int(L.get("size", 60) * 1.12); a = L.get("a", "l")
            for i, ln in enumerate(lines):
                tw = d.textlength(ln, font=f); xx = x - (tw / 2 if a == "c" else tw if a == "r" else 0)
                if L.get("shadow", True): d.text((xx + 3, y + i * lh + 3), ln, font=f, fill=(0, 0, 0, int(200 * al)))
                d.text((xx, y + i * lh), ln, font=f, fill=col)
        elif k in ("pin", "arc"):
            M = MAPS[L["map"]]; sx = W / M["w"]
            def tp(c):  # map px -> screen px through the camera
                px, py = M["cities"][c]["x"], M["cities"][c]["y"]
                z0, z1, cx0, cy0, cx1, cy1 = mv; e = ease(p); z = z0 + (z1 - z0) * e; cx = cx0 + (cx1 - cx0) * e; cy = cy0 + (cy1 - cy0) * e
                sc = sx * z; return W / 2 + (px / M["w"] - cx) * M["w"] * sc, H / 2 + (py / M["h"] - cy) * M["h"] * sc
            col = hexc(L.get("col", "#D3212D"))
            if k == "pin":
                x, y = tp(L["city"]); r = 14 + 6 * math.sin(lt * 4); a2 = int(255 * al)
                d.ellipse([x - 30 - 10 * (lt % 1.2), y - 30 - 10 * (lt % 1.2), x + 30 + 10 * (lt % 1.2), y + 30 + 10 * (lt % 1.2)], outline=hexc(L.get("col", "#D3212D"), int(160 * (1 - (lt % 1.2) / 1.2))), width=3)
                d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=col, outline=(255, 255, 255, a2), width=3)
                lab = L.get("label") or M["cities"][L["city"]]["label"]; f = font("bold", 34)
                tw = d.textlength(lab, font=f); lx = x + 28 if L.get("side", "r") == "r" else x - 28 - tw
                d.rectangle([lx - 8, y - 24, lx + tw + 8, y + 18], fill=(0, 0, 0, int(170 * al))); d.text((lx, y - 22), lab, font=f, fill=(236, 231, 220, a2))
            else:
                (x0, y0), (x1, y1) = tp(L["a"]), tp(L["b"]); pr = ease(lt / max(0.2, L["t1"] - t0)); n = 60
                mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - abs(x1 - x0) * 0.18 - 40
                pts = [((1 - u) ** 2 * x0 + 2 * (1 - u) * u * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * my + u * u * y1) for u in [i / n * pr for i in range(n + 1)]]
                d.line(pts, fill=col, width=7)
                d.ellipse([pts[-1][0] - 12, pts[-1][1] - 12, pts[-1][0] + 12, pts[-1][1] + 12], fill=(255, 255, 255, 255))
    base = Image.fromarray(frame).convert("RGBA"); base.alpha_composite(ov); return np.asarray(base.convert("RGB"))
def vignette():
    y, x = np.mgrid[0:H, 0:W]; r = ((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2
    return (1 - 0.35 * np.clip(r - 0.35, 0, 1))[..., None].astype(np.float32)
VIG = None
def render_pic(opts, d, out, imgs):
    global VIG
    if VIG is None: VIG = vignette()
    n = max(1, int(round(d * FPS))); bgk = opts.get("bg"); mv = opts.get("move", (1.0, 1.08, 0.5, 0.5, 0.5, 0.5)); fit = opts.get("fit", "cover")
    img = load(imgs[bgk], bgk) if bgk else np.zeros((H, W, 3), np.uint8)
    blur = None
    if fit == "contain":  # sharp image over blurred dark fill
        bl = cv2.GaussianBlur(cv2.resize(img, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), 6); bl = cv2.resize(bl, (W, H)); blur = (bl * 0.35).astype(np.float32)
    pr = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS), out], stdin=subprocess.PIPE)
    for i in range(n):
        p = i / max(1, n - 1); t = i / FPS
        if fit == "contain":
            ih, iw = img.shape[:2]; z0, z1, cx0, cy0, cx1, cy1 = mv; e = ease(p); z = z0 + (z1 - z0) * e
            sc = min(W * 0.9 / iw, H * 0.92 / ih) * z; cx = cx0 + (cx1 - cx0) * e; cy = cy0 + (cy1 - cy0) * e
            M = np.array([[sc, 0, W / 2 - cx * iw * sc], [0, sc, H / 2 - cy * ih * sc]], np.float32)
            fg = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
            m = cv2.warpAffine(np.full((ih, iw), 255, np.uint8), M, (W, H), flags=cv2.INTER_LINEAR)[..., None] / 255.0
            fr = (fg * m + blur * (1 - m)).astype(np.float32)
        else:
            fr = camera(img, mv, p, "cover").astype(np.float32)
        dim = opts.get("dim", 0.0)
        if dim: fr *= (1 - dim)
        if opts.get("lift"): fr = np.clip(fr * opts["lift"], 0, 255)
        fr = np.clip(fr * VIG, 0, 255).astype(np.uint8)
        if opts.get("layers"): fr = draw_layers(fr, opts["layers"], t, opts.get("map"), mv, p)
        if i < 6: fr = (fr * (0.25 + 0.75 * i / 6)).astype(np.uint8) if opts.get("fadein") else fr
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
