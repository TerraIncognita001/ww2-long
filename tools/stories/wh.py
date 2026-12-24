import sys
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
for f in sys.argv[1:]:
    print("##",f)
    segs,_=m.transcribe(f,word_timestamps=True,language="en")
    for s in segs:
        print(f"{s.start:6.2f}-{s.end:6.2f} {s.text}")
        print("   "," ".join(f"{w.word.strip()}@{w.start:.2f}" for w in s.words))
