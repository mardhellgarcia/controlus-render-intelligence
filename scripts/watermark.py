#!/usr/bin/env python3
"""Aplica assinatura discreta ao final do render, sem rede e sem IA."""
import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

TEXT = "Controlus Render Intelligence"

def font_at(size):
    for name in ("DejaVuSans.ttf", "LiberationSans-Regular.ttf", "Arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()

def apply(source, output, placement="footer"):
    source, output = Path(source), Path(output)
    if source.resolve() == output.resolve() or output.exists():
        raise ValueError("Escolha um novo caminho PNG para preservar todos os originais.")
    if output.suffix.lower() != ".png":
        raise ValueError("O destino precisa ser PNG.")
    with Image.open(source) as raw:
        if raw.width * raw.height > 64_000_000 or min(raw.size) < 100:
            raise ValueError("Dimensões fora dos limites: 100 px por lado, até 64 megapixels.")
        if getattr(raw, "n_frames", 1) != 1:
            raise ValueError("Apenas imagens estáticas.")
        oriented = ImageOps.exif_transpose(raw)
        base = oriented.convert("RGBA" if "A" in oriented.getbands() or "transparency" in oriented.info else "RGB")
        icc = raw.info.get("icc_profile")
    w, h = base.size
    size = max(9, min(round(w * .012), round(h * .020), 44))
    pad = max(5, round(min(w,h)*.009))
    font = font_at(size)
    bbox = ImageDraw.Draw(base).textbbox((0,0),TEXT,font=font)
    while bbox[2]-bbox[0] + 2*pad > w and size>7:
        size -= 1
        font=font_at(size)
        bbox=ImageDraw.Draw(base).textbbox((0,0),TEXT,font=font)
    tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
    if tw+2*pad>w:
        raise ValueError("Imagem estreita demais para uma assinatura legível.")
    if placement == "footer":
        strip=max(round(h*.027),th+2*pad)
        final=Image.new(base.mode,(w,h+strip),(249,249,247,255) if base.mode=="RGBA" else (249,249,247))
        final.paste(base,(0,0))
        draw=ImageDraw.Draw(final)
        draw.text((w-pad-tw-bbox[0],h+(strip-th)//2-bbox[1]),TEXT,font=font,fill=(107,111,110))
    elif placement == "overlay":
        final=base.copy()
        # Aplique sobre área previamente identificada como livre; dimensões preservadas.
        draw=ImageDraw.Draw(final)
        x,y=w-pad-tw-bbox[0],h-pad-th-bbox[1]
        draw.rounded_rectangle((w-2*pad-tw,h-2*pad-th,w,h),radius=pad//2,fill=(245,245,245))
        draw.text((x,y),TEXT,font=font,fill=(107,111,110))
    else:
        raise ValueError("Modo inválido.")
    output.parent.mkdir(parents=True,exist_ok=True)
    # Sem EXIF ou localização. ICC é preservado quando presente.
    options={"icc_profile":icc} if icc else {}
    with output.open("xb") as f:
        final.save(f,format="PNG",**options)
    return final.size

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source"); p.add_argument("output")
    p.add_argument("--placement",choices=["footer","overlay"],default="footer")
    a=p.parse_args()
    try:
        print("Assinatura aplicada:",apply(a.source,a.output,a.placement))
    except (ValueError,OSError) as e:
        p.error(str(e))

if __name__=="__main__":
    main()
