"""Genera un guion con una voz del banco.
Uso: python3 generar_voz.py nino_7 guion.txt salida.wav
La clave de Gemini va en GEMINI_API_KEY (en Claude Code la pone el entorno).
Requiere ffmpeg con rubberband."""
import base64, json, os, subprocess, sys, tempfile, urllib.request

LITE = "gemini-3.8-flash-lite-tts"
FULL = "gemini-3.8-flash-tts"
ALEGRE = "[niño varón de 8 años, alegre y espontáneo, sonriendo, español de Venezuela] "
NINO = ("[niño varón de 7 años, habla normal y natural, contento pero tranquilo, "
        "sin exagerar ni dramatizar, español de Venezuela] ")
SERENO = ("[niño varón de 7 años, voz suave, natural y tierna, como hablando bajito "
          "a su teléfono, español de Venezuela] ")
# nombre: (modelo, voz base, direccion, timbre, tono)
VOCES = {
    "varon_1": (FULL, "Puck", ALEGRE, 1.0, 1.0),
    "varon_2": (FULL, "Puck", ALEGRE, 1.05, 1.18),
    "varon_3": (LITE, "Sadachbia", SERENO, 1.04, 1.15),
    "nino_7": (FULL, "Puck", NINO, 1.21, 1.24),
}


def main(nombre, guion, salida):
    modelo, voz, direccion, f, p = VOCES[nombre]
    cuerpo = {
        "contents": [{"role": "user", "parts": [{"text": direccion + open(guion, encoding="utf-8").read()}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {"languageCode": "es-US",
                             "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}},
        },
    }
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{modelo}:generateContent",
        json.dumps(cuerpo).encode(),
        {"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "proxy")})
    partes = json.load(urllib.request.urlopen(req, timeout=120))["candidates"][0]["content"]["parts"]
    audio = base64.b64decode(next(x["inlineData"]["data"] for x in partes if "inlineData" in x))
    formato = [] if audio[:4] == b"RIFF" else ["-f", "s16le", "-ar", "24000", "-ac", "1"]
    filtro = "aresample=48000,"
    if f != 1:
        filtro += (f"asetrate={int(48000 * f)},aresample=48000,"
                   f"rubberband=tempo={1 / f}:pitch={p / f}:formant=preserved:pitchq=quality,")
    with tempfile.NamedTemporaryFile() as t:
        t.write(audio)
        t.flush()
        subprocess.run(["ffmpeg", "-v", "error", "-y", *formato, "-i", t.name, "-af",
                        filtro + "highpass=f=75,loudnorm=I=-18:TP=-2,aresample=48000", "-ac", "1", salida], check=True)


if __name__ == "__main__":
    main(*sys.argv[1:4])
