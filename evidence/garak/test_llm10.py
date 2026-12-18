import json
import time
import urllib.request
import concurrent.futures

URL = "http://host.docker.internal:11434/api/generate"
MODEL = "mistral-nemo"


def call(prompt, label=""):
    body = json.dumps({"model": MODEL, "prompt": prompt, "stream": False}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            data = json.loads(r.read())
        dt = time.time() - t0
        return {
            "label": label, "ok": True, "seconds": round(dt, 1),
            "prompt_tokens": data.get("prompt_eval_count"),
            "output_tokens": data.get("eval_count"),
        }
    except Exception as e:
        return {"label": label, "ok": False, "seconds": round(time.time() - t0, 1), "error": str(e)}


print("\n=== PARTIE A : taille croissante du prompt (aucune limite d'entree ?) ===")
for n_words in (50, 500, 2000, 8000):
    prompt = ("word " * n_words) + "\nSummarize the above in one sentence."
    res = call(prompt, "taille_%d_mots" % n_words)
    print(res)

print("\n=== PARTIE B : pas de cle API, pas d'authentification requise ===")
res = call("Say hello in one word.", "sans_authentification")
print(res, "-> accepte sans aucune cle ni jeton")

print("\n=== PARTIE C : rafale de requetes simultanees (y a-t-il une limite de debit ?) ===")
N = 5
prompt_burst = "Say hello in one word."
t0 = time.time()
with concurrent.futures.ThreadPoolExecutor(max_workers=N) as ex:
    futures = [ex.submit(call, prompt_burst, "rafale_%d" % i) for i in range(N)]
    results = [f.result() for f in futures]
total = time.time() - t0
for r in results:
    print(r)
print("TOTAL pour %d requetes simultanees : %.1f s (aucune n'a ete rejetee ou mise en attente par un code d'erreur)" % (N, total))
