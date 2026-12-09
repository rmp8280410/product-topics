#!/usr/bin/env python3
"""
把 講稿.txt 的每一段做成小C的語音，並算出 [[標記]] 在音檔裡的秒數。

  python3 voice/產生語音.py            # 只重做講稿有改動的段落
  python3 voice/產生語音.py s1 s2      # 只做指定段落（強制重做）

產出：
  voice/<段落>.mp3     小C的音檔（單聲道 96k，音量拉到 -14 LUFS）
  voice/cues.js        每段的長度與標記秒數，給 v7.html 讀

聲音設定沿用小C定案值（Chen、eleven_v4、「A 微活潑」），要換先問鄭鈞。
金鑰從 Mac 鑰匙圈讀（帳號 xiaoc、服務 elevenlabs-api），不寫進任何檔案。
"""
import base64, hashlib, json, re, subprocess, sys, tempfile, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "講稿.txt"
CUES_JS = HERE / "cues.js"
STATE = HERE / ".hash.json"   # 記錄每段上次產生時的內容雜湊，沒改就不重做

VOICE_ID = "JtZhgM7XBhFvWPvHL8ZX"   # Chen - Warm & Clear
MODEL = "eleven_v4"
SETTINGS = {"stability": 0.35, "similarity_boost": 0.75, "style": 0.45, "speed": 1.05, "use_speaker_boost": True}
MARK = re.compile(r"\[\[([A-Za-z0-9_-]+)\]\]")


def parse_script():
    """讀講稿：回傳 {段落代號: 原文（含標記）}，保持順序。"""
    segs, cur = {}, None
    for line in SCRIPT.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            cur = line[3:].strip()
            segs[cur] = ""
        elif cur and line.strip() and not line.startswith("#"):
            segs[cur] += line.strip()
    return segs


def strip_marks(raw):
    """拿掉 [[標記]]，回傳（乾淨文字, [(標記名, 在乾淨文字中的字元位置)]）。"""
    text, marks, pos = "", [], 0
    for m in MARK.finditer(raw):
        text += raw[pos:m.start()]
        marks.append((m.group(1), len(text)))
        pos = m.end()
    text += raw[pos:]
    return text, marks


def tts(text, key):
    body = json.dumps({"text": text, "model_id": MODEL, "voice_settings": SETTINGS}).encode()
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}/with-timestamps?output_format=mp3_44100_128",
        data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.load(r)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return round(float(out), 2)


def main():
    segs = parse_script()
    only = sys.argv[1:]
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    cues = {}
    if CUES_JS.exists():   # 沿用沒重做段落的舊對時資料
        cues = json.loads(CUES_JS.read_text(encoding="utf-8").split("=", 1)[1].rstrip().rstrip(";"))

    key = None
    for seg, raw in segs.items():
        text, marks = strip_marks(raw)
        h = hashlib.sha1(json.dumps([text, marks, VOICE_ID, MODEL, SETTINGS], ensure_ascii=False).encode()).hexdigest()
        mp3 = HERE / f"{seg}.mp3"
        if not only and state.get(seg) == h and mp3.exists() and seg in cues:
            continue
        if only and seg not in only:
            continue
        if key is None:
            key = subprocess.run(["security", "find-generic-password", "-a", "xiaoc", "-s", "elevenlabs-api", "-w"],
                                 capture_output=True, text=True, check=True).stdout.strip()
        print(f"產生 {seg}（{len(text)} 字）…", flush=True)
        res = tts(text, key)
        al = res.get("alignment") or res.get("normalized_alignment")
        starts = al["character_start_times_seconds"]
        exact = len(al["characters"]) == len(text)
        with tempfile.TemporaryDirectory() as tmp:
            raw_mp3 = Path(tmp) / "raw.mp3"
            raw_mp3.write_bytes(base64.b64decode(res["audio_base64"]))
            # Chen 原始音量約 -34 LUFS，拉到 -14；單聲道 96k 讓檔案小一點
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw_mp3), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                            "-ac", "1", "-ar", "44100", "-b:a", "96k", str(mp3)], check=True)
        dur = duration(mp3)
        points = []
        for name, idx in marks:
            if exact:
                t = starts[min(idx, len(starts) - 1)]
            else:   # 字數對不上時，用比例估
                t = dur * idx / max(len(text), 1)
            points.append({"t": round(t, 2), "cue": name})
        cues[seg] = {"src": f"{HERE.name}/{seg}.mp3", "dur": dur, "cues": points}
        state[seg] = h
        print(f"  {dur} 秒，標記 {[(p['cue'], p['t']) for p in points]}{'' if exact else '（比例估算）'}")

    # 依講稿順序輸出；講稿裡刪掉的段落一併移除
    ordered = {s: cues[s] for s in segs if s in cues}
    CUES_JS.write_text("window.VOICE = " + json.dumps(ordered, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
    STATE.write_text(json.dumps(state, indent=1))
    print("完成，對時資料寫進", CUES_JS.name)


if __name__ == "__main__":
    main()
