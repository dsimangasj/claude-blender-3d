"""Transcribe una pista de voz con marcas de tiempo por palabra.
Uso: python transcribir.py voz16k.wav transcripcion.json
Antes, pasa tu grabación a WAV mono de 16 kHz:  ffmpeg -i voz.m4a -ac 1 -ar 16000 voz16k.wav
Necesita: pip install faster-whisper numpy  (la primera vez descarga el modelo, ~3 GB)
"""
import json, sys
from faster_whisper import WhisperModel

audio, out = sys.argv[1], sys.argv[2]
try:
    model = WhisperModel("large-v3", device="cpu", compute_type="int8")
except Exception as e:  # sin CUDA: CPU
    print("CPU:", e)
    model = WhisperModel("medium", device="cpu", compute_type="int8")
import wave, numpy as np
w = wave.open(audio); pcm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
segs, info = model.transcribe(pcm, language="es", word_timestamps=True, vad_filter=False, beam_size=5)
data = []
for s in segs:
    data.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                 "words": [{"start": w.start, "end": w.end, "word": w.word.strip()} for w in s.words]})
    print(f"[{s.start:6.2f} - {s.end:6.2f}] {s.text.strip()}")
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
