#!/usr/bin/env python3
"""Audiolibro en formato dúo (2 voces: narradora+Lira / Darián+hombres), pocas peticiones largas.
Uso: narrar_duo.py capitulo.guion.md salida_dir [desde_bloque hasta_bloque]
Env: TTS_MODEL, CHUNK (caracteres por petición)."""
import sys, os, re, json, base64, hashlib, subprocess, urllib.request, time
sys.path.insert(0, os.path.dirname(__file__))
from narrar import parse

MODELS = os.environ.get("TTS_MODELS", "gemini-3.1-flash-tts-preview,gemini-2.5-pro-preview-tts,gemini-3.8-flash-tts,gemini-2.5-flash-preview-tts").split(",")
CHUNK = int(os.environ.get("CHUNK", "6000"))
ELLA, EL = "Sulafat", "Algenib"
MEN = {"B": "el capitán Brann, voz ronca y brutal de cincuenta años",
       "O": "Lord Osric, viejo cortesano, voz untuosa y afilada",
       "H": "Halvard, caballero sereno y sobrio",
       "S": "un soldado",
       "T": "Teo, joven de veintitrés años"}
NOTE = ("Audiolibro de romance oscuro, leído en español latinoamericano neutro. "
        "Ella es la narradora: voz femenina cálida, íntima y expresiva, con pausas dramáticas; también interpreta a Lira, "
        "una muchacha de veintidós años, pobre, orgullosa e insolente, con una voz más joven y claramente distinta de la narración. "
        "Él interpreta al príncipe Darián, de voz grave, profunda, fría y burlona, y también a los demás hombres, cambiando la voz según se indica. "
        "Las indicaciones entre corchetes son de actuación y nunca se leen en voz alta.\n\n")

def lines(items):
    out = []
    for spk, emo, text in items:
        if spk in ("PARA",): continue
        if spk == "BREAK": out.append(None); continue
        t = text.replace("\n\n", " ")
        if spk == "N": out.append(f"Ella: {t}")
        elif spk == "L": out.append(f"Ella: [como Lira{', ' + emo if emo else ''}] {t}")
        elif spk == "D": out.append(f"Él: [{emo or 'frío'}] {t}")
        else: out.append(f"Él: [como {MEN[spk]}{'; ' + emo if emo else ''}] {t}")
    return out

def chunks(ls):
    blocks, cur, n = [], [], 0
    for l in ls:
        if l is None:
            if cur: blocks.append((cur, True)); cur, n = [], 0
            continue
        if n + len(l) > CHUNK and cur:
            blocks.append((cur, False)); cur, n = [], 0
        cur.append(l); n += len(l)
    if cur: blocks.append((cur, True))
    return blocks

def tts(text, fn):
    if os.path.exists(fn): return fn
    body = {"contents":[{"parts":[{"text": NOTE + text}]}],
            "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"multiSpeakerVoiceConfig":{"speakerVoiceConfigs":[
                {"speaker":"Ella","voiceConfig":{"prebuiltVoiceConfig":{"voiceName":ELLA}}},
                {"speaker":"Él","voiceConfig":{"prebuiltVoiceConfig":{"voiceName":EL}}}]}}}}
    t0 = time.time(); r = None
    while MODELS:
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODELS[0]}:generateContent",
            data=json.dumps(body).encode(), headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
        try: r = json.load(urllib.request.urlopen(req, timeout=900)); break
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]
            if e.code == 429: print(f"  cuota agotada en {MODELS.pop(0)}", flush=True); continue
            if e.code >= 500: print(f"  error {e.code}, reintento", flush=True); time.sleep(20); continue
            raise SystemExit(f"HTTP {e.code}: {msg}")
    if r is None: raise SystemExit("CUOTA: todos los modelos agotados")
    d = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    raw = fn + ".raw"; open(raw, "wb").write(d)
    if d[:4] == b"RIFF": os.rename(raw, fn)
    else: subprocess.run(["ffmpeg","-loglevel","error","-y","-f","s16le","-ar","24000","-ac","1","-i",raw,fn], check=True); os.remove(raw)
    print(f"  {os.path.basename(fn)} en {time.time()-t0:.0f}s, modelo={MODELS[0]}", flush=True)
    return fn

if __name__ == "__main__":
    src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    items, _ = parse(src)
    bl = chunks(lines(items))
    a = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    b = int(sys.argv[4]) if len(sys.argv) > 4 else len(bl)
    print(f"{len(bl)} bloques; tamaños: {[sum(len(x) for x in c) for c, _ in bl]}", flush=True)
    for i in range(a, b + 1):
        c, _ = bl[i-1]
        open(os.path.join(outdir, f"bloque{i:02d}.txt"), "w").write("\n".join(c))
        tts("\n".join(c), os.path.join(outdir, f"bloque{i:02d}.wav"))
