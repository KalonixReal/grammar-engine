"""Small sentence-level validation fixture, not M2/ERRANT."""
import argparse
import json
from pathlib import Path

CASES = json.loads(Path(__file__).with_name("dev_cases.json").read_text(encoding="utf-8-sig"))

def score(predictions):
    if set(predictions) != {c["id"] for c in CASES}:
        raise ValueError("Output IDs must match the fixture exactly")
    clean = [c for c in CASES if c["input"] in c["acceptable"]]
    errors = [c for c in CASES if c["input"] not in c["acceptable"]]
    exact = lambda c: predictions[c["id"]] in c["acceptable"]
    false_alerts = sum(predictions[c["id"]] != c["input"] for c in clean)
    corrected = sum(exact(c) for c in errors)
    return {"scope":"16 hand-authored development examples; exact sentence match only; no AI model evaluated by built-in modes",
            "total":len(CASES), "clean":len(clean), "error_cases":len(errors),
            "fully_corrected":corrected,"false_alerts":false_alerts,
            "correction_rate":corrected/len(errors),"clean_false_alert_rate":false_alerts/len(clean),
            "exact_accuracy":sum(exact(c) for c in CASES)/len(CASES)}
def main():
    ap=argparse.ArgumentParser()
    g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--identity",action="store_true"); g.add_argument("--self-test",action="store_true"); g.add_argument("--predictions",type=Path)
    args=ap.parse_args()
    if args.identity:
        data=score({c["id"]:c["input"] for c in CASES})
        assert data["fully_corrected"]==0 and data["false_alerts"]==0
    elif args.self_test:
        data=score({c["id"]:c["acceptable"][0] for c in CASES})
        assert data["exact_accuracy"]==1 and data["false_alerts"]==0
        data["scope"] += "; perfect references supplied solely to verify scoring"
        try: score({})
        except ValueError: pass
        else: raise AssertionError("Missing IDs accepted")
    else:
        data=score(json.loads(args.predictions.read_text(encoding="utf-8-sig")))
        data["scope"]="User-supplied predictions on visible development fixtures; not external GEC benchmark or blind model evaluation."
    print(json.dumps(data,indent=2))
if __name__=="__main__": main()
