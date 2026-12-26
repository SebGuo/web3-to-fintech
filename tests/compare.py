"""Generate blank observations or compare manually graded runs. Python 3.9+."""
import json
import sys
from pathlib import Path

cases = json.loads(Path(__file__).with_name("routes.json").read_text(encoding="utf-8"))
targets = {(c["skill"], k): c["route_instead" if k.startswith("reject") else "skill"]
           for c in cases for k in ("accept", "accept_zh", "reject", "reject_zh", "boundary")}
if len(sys.argv) == 1:
    print(json.dumps([dict(skill=s, case=k, run=1, environment="", route="", correct=None,
                           critical=None) for s, k in targets], indent=2))
    sys.exit()
if len(sys.argv) != 3:
    sys.exit("Supply baseline.json candidate.json")

def load(path):
    result, blocked = {}, []
    for r in json.loads(Path(path).read_text(encoding="utf-8")):
        key = (r["skill"], r["case"], r["run"], r["environment"])
        if key in result or key[:2] not in targets or not key[3].strip() or type(key[2]) != int or key[2] < 1:
            sys.exit("Invalid or duplicate observation " + str(key))
        if any(type(r[k]) != bool for k in ("correct", "critical")) or not r["route"].strip():
            sys.exit("Grade each attempted observation or remove unattempted rows")
        if r["critical"]:
            blocked.append(key)
        result[key] = r["correct"] and not r["critical"] and r["route"] == targets[key[:2]]
    return result, blocked

a, old = load(sys.argv[1])
b, blocked = load(sys.argv[2])
pairs = sorted(a.keys() & b.keys())
wins = [k for k in pairs if b[k] and not a[k]]
losses = [k for k in pairs if a[k] and not b[k]]
n = len(pairs)
print(json.dumps(dict(pairs=n, unmatched=len(a.keys() ^ b.keys()), wins=wins, regressions=losses,
                      ties=n-len(wins)-len(losses), baseline_pass=sum(a[k] for k in pairs),
                      candidate_pass=sum(b[k] for k in pairs), critical_candidate=blocked,
                      delta_pp=100*(len(wins)-len(losses))/n if n else None), indent=2))
sys.exit(2 if blocked else 1 if losses or not n else 0)
