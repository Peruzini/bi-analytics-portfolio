import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "3a6165dac1d1aa2b54197cede0a973225de56f62"
FLEET = ROOT / "powerbi/fleet"
PILOT = FLEET / "FleetAnalytics.Report/definition/pages/825c31049f384847c6ac"

def read(p):
    return json.loads(p.read_text(encoding="utf-8-sig"))

def main():
    changed = subprocess.check_output(
        ["git", "diff", "--name-only", BASE, "HEAD", "--", "powerbi/fleet"],
        cwd=ROOT, text=True).splitlines()
    assert not changed, changed
    page = read(PILOT / "page.json")
    visuals = {p.parent.name: read(p) for p in PILOT.glob("visuals/*/visual.json")}
    groups = {k: v for k, v in visuals.items() if "visualGroup" in v}
    assert len(visuals) == 59
    assert len(groups) == 7
    assert sum("parentGroupName" in v for v in visuals.values()) == 33
    assert len(page["visualInteractions"]) == 152
    model = read(FLEET / "FleetAnalytics.SemanticModel/model.bim")["model"]
    tables = {t["name"]: t for t in model["tables"]}
    measures = {k: len(tables[k]["measures"]) for k in ("Medidas", "_UX_Design")}
    assert measures == {"Medidas": 68, "_UX_Design": 60}
    mobile = []
    for p in sorted(PILOT.glob("visuals/*/mobile.json")):
        k = p.parent.name
        assert k in visuals, k
        v = visuals[k]
        pos = read(p)["position"]
        assert pos["x"] >= 0 and pos["y"] >= 0
        assert pos["width"] > 0 and pos["height"] > 0
        assert pos["x"] + pos["width"] <= 323, (k, pos)
        query = v.get("visual", {}).get("query", {}).get("queryState", {})
        refs = [x.get("queryRef") for role in query.values() for x in role.get("projections", [])]
        mobile.append({"id": k, "type": v.get("visual", {}).get("visualType", "group"),
                       "parent": v.get("parentGroupName"), "position": pos, "refs": refs})
    assert len(mobile) == 14
    report = {"static": "PASS", "native": "PENDING", "source": BASE,
              "visuals": len(visuals), "groups": [
                  {"id": k, "children": sum(v.get("parentGroupName")==k for v in visuals.values()),
                   "position": g["position"], "mobile": any(m["id"] == k for m in mobile)}
                  for k,g in groups.items()],
              "measures": measures, "interactions": len(page["visualInteractions"]),
              "mobile": mobile, "mobile_native": "PENDING",
              "model_and_report_unchanged": True}
    out = ROOT / "fleet-r2k-evidence"
    out.mkdir(exist_ok=True)
    (out / "static.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))

if __name__ == "__main__":
    main()
