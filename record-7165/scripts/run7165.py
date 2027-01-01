"""Run the #7165 eth_call list: python3 -I run7165.py RUNS.json OUT.jsonl [--now]
Each run: {id, card, block, to, from, sig+args | data, expect: ok|revert, override?, note}.
One request at a time, gas 30M, in the :09/:24/:39/:54 windows unless --now."""
import json, sys, time, subprocess, urllib.request
U = "http://127.0.0.1:8645"
runs = json.load(open(sys.argv[1])); out = sys.argv[2]
done = set()
try:
    done = {json.loads(l)["id"] for l in open(out)}
except FileNotFoundError:
    pass
def window():
    return time.gmtime().tm_min in (9, 10, 11, 24, 25, 26, 39, 40, 41, 54, 55, 56)
def enc(sig, args):
    return subprocess.check_output(["cast", "calldata", sig, *[str(a) for a in args]], text=True).strip()
def reason(d):
    if not d or d == "0x":
        return "(no data)"
    if d.startswith("0x08c379a0"):
        try:
            return "Error: " + subprocess.check_output(["cast", "abi-decode", "--input", "f(string)", "0x" + d[10:]], text=True).strip()
        except Exception:
            return d
    return d[:140]
for r in runs:
    if r["id"] in done:
        continue
    while "--now" not in sys.argv and not window():
        time.sleep(15)
    data = r.get("data") or enc(r["sig"], r.get("args", []))
    tx = {"to": r["to"], "data": data, "gas": hex(30_000_000)}
    if r.get("from"):
        tx["from"] = r["from"]
    if r.get("value"):
        tx["value"] = hex(int(r["value"]))
    params = [tx, hex(r["block"])] + ([r["override"]] if r.get("override") else [])
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": params}).encode()
    res = json.load(urllib.request.urlopen(urllib.request.Request(U, body, {"Content-Type": "application/json"}), timeout=120))
    if "error" in res:
        got, detail = "revert", reason((res["error"].get("data") if isinstance(res["error"].get("data"), str) else "") or "") + " | " + str(res["error"].get("message"))[:120]
    else:
        got, detail = "ok", res["result"]
    rec = {**{k: r[k] for k in ("id", "card", "block", "to", "from", "expect", "note") if k in r}, "data": data, "got": got, "detail": detail,
           "override": bool(r.get("override")), "pass": r["expect"] in ("any", got)}
    open(out, "a").write(json.dumps(rec) + "\n")
    print(("PASS" if rec["pass"] else "FAIL"), r["id"], got, detail[:160], flush=True)
