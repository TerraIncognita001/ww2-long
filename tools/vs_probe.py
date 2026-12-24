"""exit 0 = VoiceStudio speaks; 2 = it answers HTTP 500 (broken); 1 = no answer / busy. Its /health says ok even without CUDA."""
import time, urllib.error, urllib.request, uuid, sys
b = uuid.uuid4().hex
f = {"text": "The war is over.", "language": "en", "engine": "voxcpm2", "seed": 7, "num_step": 10, "instruct": "A calm male narrator"}
d = "".join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n' for k, v in f.items()) + f"--{b}--\r\n"
r = urllib.request.Request("http://localhost:3900/generate", data=d.encode(), method="POST", headers={"Content-Type": f"multipart/form-data; boundary={b}"})
def log(x): print(time.strftime("%H:%M:%S"), x.encode("ascii", "replace").decode(), flush=True)
try:
    n = len(urllib.request.urlopen(r, timeout=600).read()); log(f"ok {n}"); sys.exit(0 if n > 5000 else 1)
except urllib.error.HTTPError as e:
    log(f"HTTP {e.code} " + e.read().decode("utf-8", "replace")[:700]); sys.exit(2 if e.code == 500 else 1)
except Exception as e:
    log(f"{type(e).__name__} {e}"[:200]); sys.exit(1)
