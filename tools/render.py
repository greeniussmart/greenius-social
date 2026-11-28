"""Greenius render: python3 tools/render.py spec.json OUT_DIR
spec.json = [{"name":"ig1_tema","format":"ig"|"li"|"story" (story 1080x1920, sigurne zone za IG sučelje),"eyebrow":"SEZONA GRIJANJA",
  "line1":"Doma je toplo.","line2":"Prije vas.","h1size":104,"sub":"...",
  "cards":[["Naslov","podnaslov","Vrijednost",true]], "button":"Izračunajte cijenu →",
  "note":"sitni tekst ispod kartica", "layout":"top"|"bottom"}]
Stil: web greenius.hr (serif Lora naslovi, Inter tekst, sage #5AA874, krem #F3EFE6, tamno zelena podloga)."""
import json, subprocess, sys, pathlib, html
HERE = pathlib.Path(__file__).resolve().parent
LOGO = (HERE / "logo.png").as_uri()
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:%(w)dpx;height:%(h)dpx;overflow:hidden;font-family:'Inter',sans-serif;color:#F3EFE6;
background:radial-gradient(120%% 80%% at 15%% 0%%,#2C4F39 0%%,#233B2D 38%%,#172820 70%%,#0F1A14 100%%)}
.wrap{position:absolute;inset:0;padding:84px;display:flex;flex-direction:column}
.logo{height:46px;width:auto}.top{display:flex;justify-content:space-between;align-items:center}
.web{font-size:24px;letter-spacing:.04em;color:rgba(243,239,230,.65)}
.eyebrow{font-size:24px;letter-spacing:.22em;color:#5AA874;font-weight:500;display:flex;align-items:center;gap:16px}
.eyebrow i{width:14px;height:14px;border-radius:50%%;background:#40B93A;display:inline-block}
h1{font-family:'Lora',serif;font-weight:400;line-height:1.06;letter-spacing:-.01em;margin-top:28px}
h1 span{color:#5AA874}.sub{font-size:32px;line-height:1.45;color:rgba(243,239,230,.68);margin-top:28px;max-width:88%%}
.cards{display:flex;flex-direction:column;gap:18px}
.card{border:1.5px solid rgba(243,239,230,.14);background:rgba(23,40,32,.72);border-radius:26px;padding:26px 32px;display:flex;justify-content:space-between;align-items:center;gap:24px}
.card b{display:block;font-weight:500;font-size:32px}.card small{display:block;font-size:24px;color:rgba(243,239,230,.6);margin-top:6px}
.st{font-family:'Lora',serif;font-size:40px;text-align:right;white-space:nowrap}.st.g{color:#5AA874}
.btn{align-self:flex-start;background:#5AA874;color:#0F1A14;font-weight:500;font-size:30px;border-radius:999px;padding:22px 44px;margin-top:48px}
.grow{flex:1}"""
e = html.escape
def render(p, out):
    fmt = p.get("format", "ig")
    w, h = {"ig": (1080, 1350), "li": (1200, 1200), "story": (1080, 1920)}[fmt]
    cards = "".join(f"<div class='card'><div><b>{e(c[0])}</b><small>{e(c[1])}</small></div><div class='st{' g' if len(c)>3 and c[3] else ''}'>{e(c[2])}</div></div>" for c in p.get("cards", []))
    head = (f"<div class='eyebrow'><i></i>{e(p.get('eyebrow',''))}</div>" if p.get("eyebrow") else "") + \
           f"<h1 style='font-size:{p.get('h1size',104)}px'>{e(p['line1'])}<br><span>{e(p['line2'])}</span></h1>" + \
           (f"<div class='sub'>{e(p['sub'])}</div>" if p.get("sub") else "") + \
           (f"<div class='btn'>{e(p['button'])}</div>" if p.get("button") else "")
    tail = (f"<div class='cards'>{cards}</div>" if cards else "") + \
           (f"<div class='web' style='margin-top:22px'>{e(p['note'])}</div>" if p.get("note") else "")
    if p.get("layout") == "bottom":
        body = f"<div class='grow'></div>{head}<div style='height:48px'></div>{tail}"
    else:
        body = f"<div style='height:90px'></div>{head}<div class='grow'></div>{tail}"
    pad = "padding:260px 84px 380px 84px" if fmt == "story" else ""
    doc = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS % dict(w=w,h=h)}</style></head><body><div class='wrap' style='{pad}'><div class='top'><img class='logo' src='{LOGO}'><div class='web'>greenius.hr</div></div>{body}</div></body></html>"
    hp = out / f"{p['name']}.html"; hp.write_text(doc, encoding="utf-8")
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    f"--window-size={w},{h}", f"--screenshot={out / (p['name'] + '.png')}", hp.as_uri()], check=True, capture_output=True)
    hp.unlink()
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
    for p in json.load(open(sys.argv[1], encoding="utf-8")):
        render(p, out); print("ok", p["name"])
