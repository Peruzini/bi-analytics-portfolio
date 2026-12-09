import json, subprocess
from pathlib import Path
R=Path(__file__).resolve().parents[1]
BASE="0f289d3e94973a6aef986349df39ce16f5a398bb"
prefix="powerbi/fleet/FleetAnalytics.Report/definition/pages/2faaefc8084617f504c2/"
P=R/prefix
def git(*args):return subprocess.check_output(["git","-C",str(R),*args])
def read(p):return json.loads(p.read_text(encoding="utf-8-sig"))
def old(p):return json.loads(git("show",f"{BASE}:{p}").decode("utf-8-sig"))
def main():
    changed=git("diff","--name-only",BASE,"HEAD","--","powerbi/fleet").decode().splitlines()
    assert changed and all(x.startswith(prefix) for x in changed),changed
    old_paths=git("ls-tree","-r","--name-only",BASE,"--",prefix).decode().splitlines()
    orig={Path(p).parent.name:old(p) for p in old_paths if p.endswith("/visual.json")}
    visual={p.parent.name:read(p) for p in P.glob("visuals/*/visual.json")}
    assert len(visual)==52 and len(orig)==15
    for k,v in orig.items():
        assert k in visual,k
        expected=v["visual"].get("query")
        if k=="d3e10000000000000001":
            import copy
            expected=copy.deepcopy(expected)
            pilot=read(R/"powerbi/fleet/FleetAnalytics.Report/definition/pages/825c31049f384847c6ac/visuals/8f9e4799e28920ec4893/visual.json")["visual"]["query"]
            expected["queryState"]["Category"]=pilot["queryState"]["Category"]
            expected["sortDefinition"]=pilot["sortDefinition"]
        assert expected==visual[k]["visual"].get("query"),k
        assert v["visual"].get("syncGroup")==visual[k]["visual"].get("syncGroup"),k
        assert v["visual"].get("drillFilterOtherVisuals")==visual[k]["visual"].get("drillFilterOtherVisuals"),k
    p=read(P/"page.json");b=old(prefix+"page.json")
    assert p["width"]==1440 and p["height"]==1332
    assert p["visualInteractions"][:88]==b["visualInteractions"]
    assert len(p["visualInteractions"])==92
    assert len({(x["source"],x["target"]) for x in p["visualInteractions"]})==92
    groups={k:v for k,v in visual.items() if "visualGroup" in v}
    assert len(groups)==6
    assert sum("parentGroupName" in v for v in visual.values())==26
    for parent in [None,*groups]:
        members=[v for v in visual.values() if v.get("parentGroupName")==parent]
        assert sorted(v["position"]["tabOrder"] for v in members)==list(range(1000,(len(members)+1)*1000,1000))
    for k,v in visual.items():
        a=v["position"]
        b=groups[v["parentGroupName"]]["position"] if v.get("parentGroupName") else p
        assert a["x"]>=0 and a["y"]>=0 and a["x"]+a["width"]<=b["width"] and a["y"]+a["height"]<=b["height"],(k,a)
    mobile=sorted([read(x)["position"] for x in P.glob("visuals/*/mobile.json")],key=lambda x:x["y"])
    assert len(mobile)==30
    assert all(x["width"]==307 and x["height"]>=72 for x in mobile)
    assert all(a["y"]+a["height"]+8==b["y"] for a,b in zip(mobile,mobile[1:]))
    table=visual["135b820eb782888d48d0"]["visual"]
    widths=table["objects"]["columnWidth"];refs=[x["queryRef"] for x in table["query"]["queryState"]["Values"]["projections"]]
    assert [x["selector"]["metadata"] for x in widths]==refs
    assert sum(int(x["properties"]["value"]["expr"]["Literal"]["Value"][:-1]) for x in widths)==1148
    print(json.dumps({"static":"PASS","visuals":52,"groups":6,"children":26,"preserved_queries":14,"equivalent_month_axis":1,"interactions":92,"mobile":30},ensure_ascii=False))
if __name__=="__main__":main()
