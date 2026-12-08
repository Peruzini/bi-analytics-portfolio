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
    allowed_copy = ["powerbi/fleet/FleetAnalytics.SemanticModel/model.bim"]
    prefix = "powerbi/fleet/FleetAnalytics.Report/definition/pages/825c31049f384847c6ac/visuals/"
    b1 = "3ba6ef1a205fe180c8286a31170a59f1cc77a3f8"
    assert all(p in allowed_copy or (p.startswith(prefix) and p.endswith(("/mobile.json", "/visual.json"))) for p in changed), changed
    for name in changed:
        if name.startswith(prefix) and name.endswith("/visual.json"):
            original = json.loads(subprocess.check_output(["git", "show", f"{b1}:{name}"], cwd=ROOT).decode("utf-8-sig"))
            current = read(ROOT / name)
            original["position"].pop("tabOrder", None)
            current["position"].pop("tabOrder", None)
            assert current == original, name
        else:
            original = subprocess.check_output(["git", "show", f"{b1}:{name}"], cwd=ROOT)
            assert subprocess.check_output(["git", "show", f"HEAD:{name}"], cwd=ROOT) == original, name
    page = read(PILOT / "page.json")
    visuals = {p.parent.name: read(p) for p in PILOT.glob("visuals/*/visual.json")}
    groups = {k: v for k, v in visuals.items() if "visualGroup" in v}
    root_order = ['a103f000000000000000', 'a103a100000000000003', 'a103a100000000000004', 'a103a100000000000005', 'a103a100000000000006', 'f1e7a9d8c0b24a739001', 'f1e7a9d8c0b24a739002', 'a103a1b0000000000001', 'd97c9b4796fa198fc28c', 'ca08750d692249f52488', 'b2050100000000000001', '18ff10cbb80f8a8cb511', 'a103a100000000000007', 'a103e700000000000001', 'a103a1b0000000000006', 'a103d100000000000000', 'a103d300000000000010', 'a103d300000000000020', 'a103d300000000000030', 'a103d300000000000040', 'a103a1b0000000000007', '8f9e4799e28920ec4893', 'b2050100000000000005', 'a103a1b0000000000008', 'a103eb00000000000000', 'b2050100000000000006']
    child_order = {'a103f000000000000000': ['a103f000000000000001', 'a103a1b0000000000002', 'a103a1b0000000000003', 'a103a1b0000000000004', 'a103a1b0000000000005', 'a103a100000000000002', 'a103f000000000000002'], 'a103d100000000000000': ['a103d100000000000001', 'b2050100000000000003', 'a103a2a0000000000001', 'a103d100000000000002', 'a103a2a0000000000002', 'a103d200000000000002', 'a103d200000000000001'], 'a103d300000000000010': ['a103d300000000000012', 'a103a100000000000001', 'a103a2a0000000000003', 'a103d300000000000011'], 'a103d300000000000020': ['a103d300000000000022', 'cdd9e76529dc81b1b4ef', 'a103a2a0000000000004', 'a103d300000000000021'], 'a103d300000000000030': ['a103d300000000000032', 'b2050100000000000002', 'a103a2a0000000000005', 'a103d300000000000031'], 'a103d300000000000040': ['a103d300000000000042', 'b2050100000000000004', 'a103a2a0000000000006', 'a103d300000000000041'], 'a103eb00000000000000': ['a103eb00000000000002', '3ce9f418142478f499b7', 'a103eb00000000000001']}
    for parent, expected in [(None, root_order), *child_order.items()]:
        siblings = [v for v in visuals.values() if v.get("parentGroupName") == parent]
        assert len(siblings) == len(expected)
        assert sorted([v["position"]["tabOrder"] for v in siblings], reverse=True) == list(range(len(expected)*1000, 0, -1000))
        assert [v["name"] for v in sorted(siblings, key=lambda v: v["position"]["tabOrder"], reverse=True)] == expected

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
    assert len(mobile) == 34
    ordered = sorted(mobile, key=lambda m: m["position"]["y"])
    assert all(a["position"]["y"] + a["position"]["height"] <= b["position"]["y"] for a,b in zip(ordered, ordered[1:]))
    assert [m["position"]["tabOrder"] for m in ordered] == list(range(1000, 35000, 1000))
    required = ["f1e7a9d8c0b24a739001","f1e7a9d8c0b24a739002","a103a1b0000000000001","d97c9b4796fa198fc28c","ca08750d692249f52488","b2050100000000000001","18ff10cbb80f8a8cb511","a103a100000000000007","a103e700000000000001","a103a1b0000000000006","a103d100000000000001","b2050100000000000003","a103a2a0000000000001","a103d100000000000002","a103a2a0000000000002","a103d300000000000012","a103a100000000000001","a103a2a0000000000003","a103d300000000000022","cdd9e76529dc81b1b4ef","a103a2a0000000000004","a103d300000000000032","b2050100000000000002","a103a2a0000000000005","a103d300000000000042","b2050100000000000004","a103a2a0000000000006","a103a1b0000000000007","8f9e4799e28920ec4893","b2050100000000000005","a103a1b0000000000008","a103eb00000000000002","3ce9f418142478f499b7","b2050100000000000006"]
    assert [m["id"] for m in ordered] == required
    assert all(m["position"]["width"] == 307 and m["position"]["x"] == 8 for m in ordered)
    assert all(m["position"]["height"] >= 72 for m in mobile)
    assert all(m["position"]["height"] >= 116 for m in mobile if m["type"] == "slicer")
    table_id = "3ce9f418142478f499b7"
    table = visuals[table_id]
    columns = table["visual"]["query"]["queryState"]["Values"]["projections"]
    desktop_widths = table["visual"]["objects"]["columnWidth"]
    mobile_widths = read(PILOT / "visuals" / table_id / "mobile.json")["objects"]["columnWidth"]
    assert len(columns) == len(mobile_widths) == 7
    assert [c["queryRef"] for c in columns] == [c["selector"]["metadata"] for c in mobile_widths]
    get_width = lambda c: int(c["properties"]["value"]["expr"]["Literal"]["Value"][:-1])
    assert sum(map(get_width, desktop_widths)) == 1148
    assert sum(map(get_width, mobile_widths)) == 652
    assert sum(map(get_width, mobile_widths[:3])) == 290
    report = {"static": "PASS", "native": "PENDING", "source": BASE,
              "visuals": len(visuals), "groups": [
                  {"id": k, "children": sum(v.get("parentGroupName")==k for v in visuals.values()),
                   "position": g["position"], "mobile": any(m["id"] == k for m in mobile)}
                  for k,g in groups.items()],
              "measures": measures, "interactions": len(page["visualInteractions"]),
              "mobile": mobile, "mobile_native": "PENDING",
              "desktop_geometry_and_measures_unchanged": True, "allowed_copy_change": allowed_copy, "changed": changed, "keyboard_native": "PENDING"}
    out = ROOT / "fleet-r2k-evidence"
    out.mkdir(exist_ok=True)
    (out / "static.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False))

if __name__ == "__main__":
    main()
