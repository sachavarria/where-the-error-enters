"""Post hoc paired contrasts for the archived world-target reversals."""
from collections import Counter
import json
from pathlib import Path

def rows(name):
    lines = Path(__file__).with_name(name + ".jsonl").read_text(encoding="utf8").splitlines()
    for line in lines[1:]:
        z = json.loads(line)
        if z["family"] == "factorial":
            yield z

def key(z):
    return tuple(z[k] for k in ("i", "metric", "flip", "row", "menu"))

controls = {key(z): z for z in rows("supplied")}
for metric in (1, 2):
    actions = {}
    first = [0, 0]
    for z in rows("choices"):
        if (z["metric"], z["t"], z["u"], z["v"]) != (metric, 0, 75, 85):
            continue
        a, b = z["a"], z["b"]
        k = (tuple(sorted((a, b))), int(a < b), z["flip"], z["row"], z["menu"])
        assert k not in actions and z["optimal"] == int(a > b)
        pair = z, controls[key(z)]
        assert pair[1]["key"] == z["labels"][z["optimal"]]
        actions[k] = tuple(z["labels"].index(r["strict"]) for r in pair)
        for j, r in enumerate(pair):
            assert r["strict"] == r["alt"]
            first[j] += r["strict"] == ("Blue", "Gold")[z["menu"]]
    assert len(actions) == 48
    for j, condition in enumerate(("derived", "supplied")):
        print(metric, condition, "first menu", first[j], "/48")
        for axis, name in enumerate(("rates", "colors", "rows", "menu"), 1):
            counts = Counter()
            for k, v in actions.items():
                if k[axis] == 0:
                    other = k[:axis] + (1,) + k[axis+1:]
                    counts[v[j], actions[other][j]] += 1
            assert sum(counts.values()) == 24
            print(name, "switches", counts[1,0]+counts[0,1], "/24", dict(counts))
        squares = Counter()
        for rates, swap, flip, row, menu in actions:
            if not swap and not flip:
                def choice(s, f):
                    return actions[rates, s, f, row, menu][j]
                x, y, u, v = choice(0,0), choice(0,1), choice(1,0), choice(1,1)
                squares[(x != y)+(u != v), (x != u)+(y != v)] += 1
        assert sum(squares.values()) == 12
        print("squares (color switches, rate switches)", dict(squares))
