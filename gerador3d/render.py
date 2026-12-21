import sys, os, json, base64, asyncio, subprocess, shutil
import numpy as np, soundfile as sf
from playwright.async_api import async_playwright

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
TTS_DIR = os.environ.get("TTS_DIR", "/home/claude/tts")
_K = None

def tts(text, voice, speed, path):
    global _K
    key = f"{voice}|{speed}|{text}"
    if os.path.exists(path) and os.path.exists(path + ".txt") and open(path + ".txt").read() == key:
        return sf.read(path, dtype="float32")
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro(f"{TTS_DIR}/kokoro.onnx", f"{TTS_DIR}/voices.bin")
    s, sr = _K.create(text, voice=voice, speed=speed, lang="pt-br")
    sf.write(path, s, sr); open(path + ".txt", "w").write(key)
    return s, sr

def envelope(s, sr):
    hop = sr // FPS; n = len(s) // hop + 1
    e = np.array([np.sqrt(np.mean(s[i*hop:(i+1)*hop] ** 2)) if i*hop < len(s) else 0 for i in range(n)])
    e = np.convolve(e, np.ones(2) / 2, mode="same")
    m = e.max() if e.max() > 0 else 1
    return np.clip(e / m * 1.3, 0, 1)

def music(path, dur, sr, seed=0):
    t = np.arange(int(sr * dur)) / sr; out = np.zeros_like(t)
    note = lambda m: 440 * 2 ** ((m - 69) / 12)
    prog = [[[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]], [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]], [[62, 65, 69], [58, 62, 65], [60, 64, 67], [57, 61, 64]]][seed % 3]
    bar = 2.2
    for i in range(int(dur / bar) + 1):
        s0 = int(i * bar * sr)
        if s0 >= len(t): break
        s1 = min(len(t), int((i + 1) * bar * sr)); tt = t[s0:s1] - t[s0]
        env = np.minimum(1, tt / 0.4) * np.exp(-tt * 0.35)
        ch = prog[i % 4]
        for m in ch:
            f = note(m); out[s0:s1] += 0.045 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
        out[s0:s1] += 0.06 * np.exp(-tt * 3) * np.sin(2 * np.pi * note(ch[0] - 12) * tt)
        arp = ch + [ch[0] + 12]
        for k in range(8):
            a0 = s0 + int(k * bar / 8 * sr)
            if a0 >= len(t): break
            a1 = min(len(t), a0 + int(0.45 * sr)); ta = t[a0:a1] - t[a0]
            out[a0:a1] += 0.03 * np.exp(-ta * 7) * np.sin(2 * np.pi * note(arp[k % 4] + 12) * ta)
            if k % 2 == 0:
                n0 = min(len(t), a0 + int(0.05 * sr)); out[a0:n0] += 0.012 * np.random.RandomState(k + i).randn(n0 - a0)
    fade = np.minimum(1, np.minimum(t / 0.8, (dur - t) / 2.0))
    sf.write(path, np.clip(out * fade, -1, 1).astype(np.float32), sr)

async def run(name, mode):
    story = json.load(open(f"{HERE}/historias/{name}.json"))
    od = f"{HERE}/out/{name}"; os.makedirs(od, exist_ok=True)
    cast = story["elenco"]; narr = story.get("narrador", {"voz": "pf_dora", "vel": 1.0})
    voices, durs, envs = [], [], []
    n = len(story["cenas"])
    for i, sh in enumerate(story["cenas"]):
        who = cast.get(sh.get("fala"), narr) if sh.get("fala") else narr
        s, sr = tts(sh["texto"], who.get("voz", "pf_dora"), who.get("vel", 1.0), f"{od}/v{i}.wav")
        voices.append((s, sr)); envs.append(envelope(s, sr))
        durs.append(len(s) / sr + (2.6 if i == n - 1 else 0.4) + sh.get("pausa", 0))
    async with async_playwright() as p:
        st = {}
        async def abrir():
            # 21/12: depois de ~15-20 cenas no mesmo Chrome o WebGL (swiftshader) começa a acumular quadros
            # (tela cinza/branca com legendas fantasmas). Por isso o navegador é reaberto a cada RESTART cenas.
            if st.get("b"): await st["b"].close()
            st["b"] = await p.chromium.launch(executable_path=shutil.which("google-chrome") or None,
                                    args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
            st["pg"] = await st["b"].new_page(viewport={"width": 1080, "height": 1920})
            st["pg"].on("pageerror", lambda e: print("ERRO JS:", e))
            await st["pg"].goto("http://localhost:8765/engine.html")
            await st["pg"].wait_for_function("window.__ready===true", timeout=120000)
            await st["pg"].evaluate("s=>window.setup(s)", story)
        await abrir()
        RESTART = int(os.environ.get("RESTART", "10")); feitas = 0
        async def grab(i, t, amp):
            pg = st["pg"]
            u = await pg.evaluate("a=>window.frame(a[0],a[1],a[2],a[3],a[4])", [i, t, durs[i], amp, i == n - 1])
            return base64.b64decode(u.split(",", 1)[1])
        if mode == "still":
            from PIL import Image
            import io
            tiles = []
            for i in range(n):
                t = durs[i] * 0.55; e = envs[i]
                jpg = await grab(i, t, float(e[min(len(e) - 1, int(t * FPS))]))
                open(f"{od}/s{i}.jpg", "wb").write(jpg); tiles.append(Image.open(io.BytesIO(jpg)).resize((270, 480)))
            cols = min(5, len(tiles)); rows = (len(tiles) + cols - 1) // cols
            sheet = Image.new("RGB", (270 * cols, 480 * rows), "black")
            for k, im in enumerate(tiles): sheet.paste(im, ((k % cols) * 270, (k // cols) * 480))
            sheet.save(f"{HERE}/out/prev_{name}.jpg", quality=90)
            await st["b"].close(); return
        files = []
        PART = os.environ.get("PART")
        for i in range(n):
            if PART and i % int(PART.split("/")[1]) != int(PART.split("/")[0]): continue
            if os.path.exists(f"{od}/c{i}.mp4"):
                files.append(f"c{i}.mp4"); continue
            if feitas and feitas % RESTART == 0: await abrir()
            feitas += 1
            tmp = f"{od}/c{i}.tmp.mp4"
            pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", str(FPS), "-i", "-",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
            nf = int(round(durs[i] * FPS)); e = envs[i]
            for k in range(nf):
                t = k / FPS; ti = int(max(0, t - 0.12) * FPS)
                amp = float(e[ti]) if ti < len(e) and t >= 0.12 else 0.0
                pr.stdin.write(await grab(i, t, amp))
            pr.stdin.close()
            if pr.wait() == 0:
                os.replace(tmp, f"{od}/c{i}.mp4"); files.append(f"c{i}.mp4")
            print(f"cena {i+1}/{n} ok", flush=True)
        await st["b"].close()
    if PART: print("parte pronta", PART); return
    open(f"{od}/lista.txt", "w").write("".join(f"file '{f}'\n" for f in files))
    sr = voices[0][1]; total = sum(int(round(d * FPS)) for d in durs) / FPS
    vo = np.zeros(int(total * sr) + sr); pos = 0.0
    for (s, _), d in zip(voices, durs):
        st = int((pos + 0.12) * sr); vo[st:st + len(s)] += s; pos += int(round(d * FPS)) / FPS
    sf.write(f"{od}/voz.wav", vo.astype(np.float32), sr)
    music(f"{od}/musica.wav", total + 1, sr, seed=len(name))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{od}/lista.txt", "-c", "copy", f"{od}/junto.mp4"], check=True)
    final = f"{HERE}/out/{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{od}/junto.mp4", "-i", f"{od}/voz.wav", "-i", f"{od}/musica.wav",
                    "-filter_complex", "[1:a]volume=1.6[v];[2:a]volume=0.5[m];[v][m]amix=inputs=2:duration=first:normalize=0[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", final + ".tmp.mp4"], check=True)
    os.replace(final + ".tmp.mp4", final)
    # CAPA (20/12, pedido do Levi: capas todas iguais). "capa": {"cena": N, "t": 0.5, "texto": "3-6 PALAVRAS", "tag": "...", "zoom": 1.0}
    cp = story.get("capa")
    if cp:
        ini = sum(int(round(d * FPS)) for d in durs[:cp["cena"]]) / FPS
        seg = ini + durs[cp["cena"]] * cp.get("t", 0.6)
        cmd = ["python3", f"{HERE}/capa.py", final, f"{seg:.2f}", cp["texto"], "--zoom", str(cp.get("zoom", 1.0)), "--foco", str(cp.get("foco", 0.45))]
        if cp.get("tag"): cmd += ["--tag", cp["tag"]]
        if cp.get("cor"): cmd += ["--cor", cp["cor"]]
        if os.path.exists(final + ".capa"): os.remove(final + ".capa")
        subprocess.run(cmd, check=True)
    else:
        print("AVISO: história sem 'capa' no json; gere com capa.py antes de pôr na fila")
    print("pronto:", final)

if __name__ == "__main__":
    asyncio.run(run(sys.argv[2], sys.argv[1]))
