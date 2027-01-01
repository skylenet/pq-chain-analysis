"""Collect every #7165 run into one TSV: card, run id, block, from, to, call, expected, got, detail."""
import json, glob
rows = []
for f in sorted(glob.glob("/tmp/s7165/runs/*.out.jsonl")):
    if "trunc" in f:
        continue
    for l in open(f):
        r = json.loads(l)
        rows.append([r.get("card", ""), r["id"], str(r.get("block", "")), r.get("from", "") or "", r.get("to", ""), r["data"][:10],
                     "override" if r.get("override") else "", r["expect"], r["got"], r["detail"].replace("\t", " ").replace("\n", " ")[:600]])
with open("/tmp/s7165/record/runs.tsv", "w") as o:
    o.write("card\trun\tblock\tfrom\tto\tselector\tstate\texpected\tgot\tdetail\n")
    for x in rows:
        o.write("\t".join(x) + "\n")
print(len(rows), "runs;", sum(1 for x in rows if x[7] not in ("any", x[8])), "not as expected")
