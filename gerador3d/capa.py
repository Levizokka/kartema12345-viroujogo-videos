"""Capa (thumbnail) própria para cada vídeo.

Uso:
  python3 capa.py VIDEO.mp4 SEGUNDO "TEXTO DA CAPA" [--tag "PARTE 1"] [--cor "#e8213f"] [--zoom 1.15] [--foco 0.45] [--sem-video]

Faz duas coisas:
  1. VIDEO_capa.jpg (1080x1920): o quadro do SEGUNDO escolhido (o momento mais forte da história,
     NUNCA a abertura), ampliado, com a legenda de baixo escondida por um degradê, texto GRANDE
     (3-6 palavras) no centro-baixo e uma etiqueta colorida no topo. É o cover_url do Instagram.
  2. Põe essa capa como os 3 primeiros quadros (0,1 s) do próprio mp4 (áudio atrasado 0,1 s),
     para o TikTok e o Facebook mostrarem a capa no perfil/feed (eles usam o 1º quadro).
     Use --sem-video para só gerar o jpg. Se o vídeo já tiver capa (arquivo .capa ao lado), não
     coloca de novo.
Também aceita uma imagem pronta no lugar do mp4 (--img quadro.jpg --saida X_capa.jpg).
"""
import sys, os, subprocess, argparse, tempfile, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
FONTES = ["/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf",
          "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc",
          "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]


def fonte(px):
    for f in FONTES:
        if os.path.exists(f):
            return ImageFont.truetype(f, px)
    return ImageFont.load_default()


def quebra(d, texto, f, maxw):
    linhas, cur = [], ""
    for w in texto.split():
        t = (cur + " " + w).strip()
        if cur and d.textlength(t, font=f) > maxw:
            linhas.append(cur); cur = w
        else:
            cur = t
    if cur: linhas.append(cur)
    return linhas


def compor(img, texto, tag=None, cor="#e8213f", zoom=1.15, foco=0.45):
    img = img.convert("RGB").resize((W, H))
    # zoom no centro dos personagens (foco = altura relativa do centro)
    if zoom > 1:
        cw, ch = int(W / zoom), int(H / zoom)
        cy = int(H * foco); y0 = max(0, min(H - ch, cy - ch // 2)); x0 = (W - cw) // 2
        img = img.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.LANCZOS)
    # contraste/saturação um pouco maiores
    from PIL import ImageEnhance
    img = ImageEnhance.Color(img).enhance(1.25); img = ImageEnhance.Contrast(img).enhance(1.08)
    # degradê escuro embaixo (esconde a legenda do vídeo)
    grad = Image.new("L", (1, H), 0)
    for y in range(H):
        k = max(0.0, (y - H * 0.58) / (H * 0.10)); grad.putpixel((0, y), int(255 * min(1.0, k)))
    sombra = Image.new("RGB", (W, H), (12, 6, 20))
    img = Image.composite(sombra, img, grad.resize((W, H)))
    d = ImageDraw.Draw(img)
    texto = texto.upper().strip()
    # texto grande: tenta 170px e diminui até caber em 3 linhas
    for px in range(180, 90, -8):
        f = fonte(px); linhas = quebra(d, texto, f, W - 110)
        if len(linhas) <= 3: break
    lh = int(px * 1.08); total = lh * len(linhas)
    y = int(H * 0.835) - total // 2  # centro-baixo, dentro do recorte 3:4 do perfil
    cores = ["#ffffff", "#ffe14d"]
    for i, ln in enumerate(linhas):
        w = d.textlength(ln, font=f); x = (W - w) / 2
        d.text((x, y), ln, font=f, fill=cores[1] if i == len(linhas) - 1 else cores[0],
               stroke_width=max(8, px // 14), stroke_fill="#000000")
        y += lh
    if tag:
        ft = fonte(84); tw = d.textlength(tag.upper(), font=ft); bw, bh = tw + 90, 130
        bx, by = (W - bw) / 2, 150
        d.rounded_rectangle((bx + 8, by + 10, bx + bw + 8, by + bh + 10), 30, fill="#00000066")
        d.rounded_rectangle((bx, by, bx + bw, by + bh), 30, fill=cor, outline="#ffffff", width=7)
        d.text((W / 2, by + bh / 2 + 4), tag.upper(), font=ft, fill="#ffffff", anchor="mm",
               stroke_width=5, stroke_fill="#000000")
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video", nargs="?"); ap.add_argument("segundo", nargs="?", type=float)
    ap.add_argument("texto", nargs="?")
    ap.add_argument("--img"); ap.add_argument("--saida"); ap.add_argument("--tag")
    ap.add_argument("--cor", default="#e8213f"); ap.add_argument("--zoom", type=float, default=1.15)
    ap.add_argument("--foco", type=float, default=0.45); ap.add_argument("--sem-video", action="store_true")
    ap.add_argument("--texto-capa", dest="texto2")
    a = ap.parse_args(); texto = a.texto or a.texto2
    tmp = tempfile.mkdtemp()
    if a.img:
        src = a.img
    else:
        src = f"{tmp}/q.png"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a.segundo), "-i", a.video, "-frames:v", "1", src], check=True)
    out = a.saida or (os.path.splitext(a.video)[0] + "_capa.jpg")
    compor(Image.open(src), texto, a.tag, a.cor, a.zoom, a.foco).save(out, quality=92)
    print("capa:", out)
    if a.video and not a.sem_video:
        marca = a.video + ".capa"
        if os.path.exists(marca):
            print("vídeo já tem capa, não mexi"); return
        fps = "30"
        cap = f"{tmp}/capa.mp4"; novo = f"{tmp}/novo.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", out, "-frames:v", "3", "-r", fps,
                        "-vf", "scale=1080:1920,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", cap], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", cap, "-i", a.video, "-filter_complex",
                        "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v];[1:a]adelay=100|100[a]",
                        "-map", "[v]", "-map", "[a]", "-r", fps, "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", novo], check=True)
        shutil.move(novo, a.video); open(marca, "w").write(texto)
        print("capa colocada no 1º quadro de", a.video)
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
