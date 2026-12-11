"""Rasteriza Natural Earth 110m en máscaras equirectangulares para el globo.
Uso: python rasterizar.py ../datos/ne_110m_admin_0_countries.geojson ../planos/globo/texturas
Necesita: pip install pillow
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

src, out = Path(sys.argv[1]), Path(sys.argv[2])
W, H = 4096, 2048
data = json.loads(src.read_text(encoding="utf-8"))

def px(lon, lat):
    return ((lon + 180) / 360 * W, (90 - lat) / 180 * H)

land = Image.new("L", (W, H), 0)
eu = Image.new("L", (W, H), 0)
borders = Image.new("L", (W, H), 0)
dl, de, db = ImageDraw.Draw(land), ImageDraw.Draw(eu), ImageDraw.Draw(borders)

for f in data["features"]:
    p = f["properties"]
    g = f["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    is_eu = p.get("CONTINENT") == "Europe" and p.get("ADM0_A3") != "RUS"
    for poly in polys:
        for k, ring in enumerate(poly):
            pts = [px(lon, lat) for lon, lat in ring]
            fill = 255 if k == 0 else 0
            dl.polygon(pts, fill=fill)
            if is_eu:
                de.polygon(pts, fill=fill)
            db.line(pts + [pts[0]], fill=255, width=2)

# Europa: solo la parte europea (hasta los Urales, sin territorios de ultramar)
x0, _ = px(-32, 0); x1, _ = px(60, 0); _, y0 = px(0, 82); _, y1 = px(0, 33)
clip = Image.new("L", (W, H), 0)
ImageDraw.Draw(clip).rectangle([x0, y0, x1, y1], fill=255)
eu = Image.composite(eu, Image.new("L", (W, H), 0), clip)

land = land.filter(ImageFilter.GaussianBlur(1.2))
eu = eu.filter(ImageFilter.GaussianBlur(1.2))
borders = Image.composite(borders, Image.new("L", (W, H), 0), land.point(lambda v: 255 if v > 128 else 0))
out.mkdir(parents=True, exist_ok=True)
land.save(out / "tierra.png")
eu.save(out / "europa.png")
borders.save(out / "fronteras.png")
print("ok", W, H)
