#!/usr/bin/env python3
"""Convierte un capítulo-guion (con etiquetas de voz) en texto limpio y audiolibro con voces.

Uso: narrar.py capitulo-01.guion.md salida_dir
Etiquetas: un párrafo de diálogo empieza con {X} o {X:emoción}—... donde X es el personaje.
"""
import sys, re, json, base64, hashlib, os, time, subprocess, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

MODEL = os.environ.get("TTS_MODEL", "gemini-3.8-flash-tts")
BASE = "Lee lo siguiente en español latinoamericano neutro, "
VOICES = {
  "N": ("Sulafat", "como la narradora de un audiolibro de romance oscuro: voz femenina cálida, íntima y expresiva, ritmo natural, con pausas dramáticas"),
  "D": ("Algenib", "con la voz masculina grave, profunda, fría y segura de un príncipe cruel y arrogante de treinta años"),
  "L": ("Leda", "con la voz femenina joven de una muchacha de veintidós años de barrio pobre, orgullosa e insolente"),
  "B": ("Orus", "con la voz masculina ronca y brutal de un capitán de la guardia de cincuenta años"),
  "H": ("Iapetus", "con la voz masculina serena y sobria de un caballero leal de unos treinta y cinco años"),
  "O": ("Rasalgethi", "con la voz masculina de un viejo cortesano de sesenta años, untuosa y afilada"),
  "S": ("Fenrir", "con la voz masculina de un soldado"),
  "F": ("Schedar", "con la voz masculina de un comerciante gordo y asustado"),
  "P": ("Puck", "con la voz de un niño de nueve años, serio y desconfiado"),
  "I": ("Zephyr", "con la voz de una niña de seis años"),
  "G": ("Gacrux", "con la voz de una cocinera mayor, gruñona"),
  "T": ("Puck", "con la voz masculina de un joven de veintitrés años"),
}
ATTRIB = re.compile(r"^(dijo|repitió|contestó|respondió|preguntó|susurró|gritó|añadió|insistió)( (él|ella|Lira|Darián|Brann|Halvard|Osric|Teo))?[.,]?$", re.I)

def clean(s):
    return re.sub(r"\*", "", s).strip()

def parse(path):
    paras = open(path, encoding="utf-8").read().split("\n\n")
    items, md = [], []
    for p in paras:
        p = p.strip()
        if not p: continue
        if p == "---":
            items.append(("BREAK", None, None)); md.append("---"); continue
        if p.startswith("#"):
            md.append(p)
            items.append(("N", None, p.lstrip("# ").strip() + "."))
            items.append(("PARA", None, None)); continue
        m = re.match(r"^\{([A-Z])(?::([^}]*))?\}(—.*)$", p, re.S)
        if not m:
            if p.startswith("—"): raise SystemExit("Diálogo sin etiqueta: " + p[:80])
            md.append(p); items.append(("N", None, clean(p))); items.append(("PARA", None, None)); continue
        spk, emo, body = m.group(1), m.group(2), m.group(3)
        md.append(body)
        parts = body.split("—")[1:]
        for i, part in enumerate(parts):
            t = clean(part).lstrip(".,; ").strip() if i else clean(part)
            if not t: continue
            if i % 2 == 0:
                items.append((spk, emo, t))
            else:
                if ATTRIB.match(t): continue
                t = t[0].upper() + t[1:]
                items.append(("N", None, t))
        items.append(("PARA", None, None))
    return items, "\n\n".join(md) + "\n"

def merge(items):
    """Une párrafos consecutivos del narrador para reducir peticiones."""
    out = []
    for it in items:
        if it[0] == "N" and out and out[-1][0] == "N" and len(out[-1][2]) + len(it[2]) < 1400:
            out[-1] = ("N", None, out[-1][2] + "\n\n" + it[2]); continue
        if it[0] == "PARA" and out and out[-1][0] == "N" and len(out[-1][2]) < 1400:
            # pausa interna del narrador: la absorbe el salto de párrafo
            out.append(("SOFT", None, None)); continue
        out.append(it)
    # quita SOFT entre dos N que luego se unieron
    res = []
    for it in out:
        if it[0] == "N" and len(res) >= 2 and res[-1][0] == "SOFT" and res[-2][0] == "N" and len(res[-2][2]) + len(it[2]) < 1400:
            res.pop(); res[-1] = ("N", None, res[-1][2] + "\n\n" + it[2]); continue
        res.append(it)
    return [("PARA",None,None) if it[0]=="SOFT" else it for it in res]

def tts(spk, emo, text, cache):
    voice, style = VOICES[spk]
    if emo: style += f", en tono {emo}"
    prompt = f"{BASE}{style}: {text}"
    key = hashlib.sha1((MODEL + voice + prompt).encode()).hexdigest()
    fn = os.path.join(cache, key + ".wav")
    if os.path.exists(fn): return fn
    body = {"contents":[{"parts":[{"text":prompt}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
    for attempt in range(40):
        try:
            req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent", data=json.dumps(body).encode(), headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
            r = json.load(urllib.request.urlopen(req, timeout=300))
            d = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            raw = fn + ".raw"
            open(raw, "wb").write(d)
            if d[:4] == b"RIFF": os.rename(raw, fn)
            else:
                subprocess.run(["ffmpeg","-loglevel","error","-y","-f","s16le","-ar","24000","-ac","1","-i",raw,fn], check=True); os.remove(raw)
            return fn
        except Exception as e:
            code = getattr(e, "code", None)
            print(f"  reintento {attempt+1} ({code or e}) [{spk}] {text[:40]!r}", flush=True)
            time.sleep(min(45, 4 * 2 ** attempt))
    raise SystemExit("Falló TTS: " + text[:80])

def silence(path, secs):
    if not os.path.exists(path):
        subprocess.run(["ffmpeg","-loglevel","error","-y","-f","lavfi","-i","anullsrc=r=24000:cl=mono","-t",str(secs),"-c:a","pcm_s16le",path], check=True)
    return path

def main():
    src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    cache = os.environ.get("TTS_CACHE", os.path.join(outdir, "cache")); os.makedirs(cache, exist_ok=True)
    items, md = parse(src)
    base = os.path.basename(src).replace(".guion.md", "")
    open(os.path.join(os.path.dirname(src), base + ".md"), "w", encoding="utf-8").write(md)
    items = merge(items)
    speech = [it for it in items if it[0] not in ("PARA","BREAK")]
    print(f"{len(speech)} fragmentos de voz", flush=True)
    if os.environ.get("DRY"): 
        for it in items[:60]: print(it)
        return
    with ThreadPoolExecutor(int(os.environ.get("JOBS","8"))) as ex:
        futs = {id(it): ex.submit(tts, it[0], it[1], it[2], cache) for it in speech}
        done = 0
        for f in futs.values(): f.result(); done += 1; print(f"  {done}/{len(speech)}", flush=True) if done % 20 == 0 else None
    s_short = silence(os.path.join(cache, "s025.wav"), 0.25)
    s_para = silence(os.path.join(cache, "s060.wav"), 0.6)
    s_break = silence(os.path.join(cache, "s180.wav"), 1.8)
    parts, cur = [], []
    for it in items:
        if it[0] == "BREAK":
            parts.append(cur); cur = []; continue
        if it[0] == "PARA":
            if cur and cur[-1] == s_short: cur[-1] = s_para
            elif cur: cur.append(s_para)
            continue
        cur += [futs[id(it)].result(), s_short]
    parts.append(cur)
    lists = []
    for i, seq in enumerate(parts, 1):
        lst = os.path.join(outdir, f"parte{i:02d}.txt")
        open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in seq))
        out = os.path.join(outdir, f"{base}-parte{i:02d}.mp3")
        subprocess.run(["ffmpeg","-loglevel","error","-y","-f","concat","-safe","0","-i",lst,"-ar","24000","-ac","1","-c:a","libmp3lame","-b:a","64k",out], check=True)
        lists.append(out)
    full = os.path.join(outdir, f"{base}-completo.mp3")
    allseq = []
    for i, seq in enumerate(parts):
        allseq += seq + ([s_break] if i < len(parts)-1 else [])
    lst = os.path.join(outdir, "completo.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in allseq))
    subprocess.run(["ffmpeg","-loglevel","error","-y","-f","concat","-safe","0","-i",lst,"-ar","24000","-ac","1","-c:a","libmp3lame","-b:a","64k",full], check=True)
    print("listo:", full, *lists, sep="\n")

if __name__ == "__main__":
    main()
