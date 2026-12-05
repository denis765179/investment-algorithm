"""Seeded generator of medium 0/1 knapsack instances (stock picking / capital budgeting).

Same command + same seed => byte-identical files.

Usage (from the project root):
    python3 scripts/generate_instances.py              # the 3 default medium instances
    python3 scripts/generate_instances.py --n 500 --kind weak --fraction 0.4 \
        --seed 7 --name medium-custom --out data/medium

Correlation kinds (cost = knapsack "weight", profit = knapsack "value"):
    uncorrelated  profit is random and independent of cost (hardest to reason about)
    weak          profit = cost * a random return rate of 2%..20% (realistic mix of stocks)
    strong        profit ~ cost * 10% with tiny noise (all lots look alike -> greedy
                  methods struggle, exact methods are tested properly)
"""
import argparse
import json
import random
from pathlib import Path

KINDS = ("uncorrelated", "weak", "strong")

# name, n_items, kind, capacity fraction of total cost, seed
DEFAULTS = [
    ("medium-01", 100, "weak", 0.50, 101),
    ("medium-02", 300, "uncorrelated", 0.30, 202),
    ("medium-03", 1000, "strong", 0.40, 303),
]


def generate(name, n, kind, fraction, seed):
    if kind not in KINDS:
        raise ValueError(f"kind must be one of {KINDS}")
    if not 0 < fraction < 1:
        raise ValueError("fraction must be strictly between 0 and 1")

    rng = random.Random(seed)  # private generator: never touches global state
    items = []
    for i in range(n):
        cost = rng.randint(50, 1000)  # whole euros, one lot
        if kind == "uncorrelated":
            profit = rng.randint(10, 500)
        elif kind == "weak":
            profit = round(cost * rng.uniform(0.02, 0.20))
        else:  # strong
            profit = round(cost * 0.10) + rng.randint(-2, 2)
        items.append({"id": i, "weight": cost, "value": max(1, profit)})

    total = sum(it["weight"] for it in items)
    return {
        "name": name,
        "capacity": int(total * fraction),  # always < total, so "take all" is never the answer
        "items": items,
        "meta": {"seed": seed, "kind": kind, "capacity_fraction": fraction},
    }


def write_instance(inst, out_dir):
    """JSON with one item per line, matching the hand-made files."""
    out_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        "{",
        f'  "name": {json.dumps(inst["name"])},',
        f'  "capacity": {inst["capacity"]},',
        '  "items": [',
    ]
    rows = [
        f'    {{"id": {it["id"]}, "weight": {it["weight"]}, "value": {it["value"]}}}'
        for it in inst["items"]
    ]
    lines.append(",\n".join(rows))
    lines.append("  ],")
    lines.append(f'  "meta": {json.dumps(inst["meta"])}')
    lines.append("}")
    path = out_dir / f'{inst["name"]}.json'
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--name")
    ap.add_argument("--n", type=int)
    ap.add_argument("--kind", choices=KINDS)
    ap.add_argument("--fraction", type=float)
    ap.add_argument("--seed", type=int)
    ap.add_argument("--out", default="data/medium")
    args = ap.parse_args()

    out_dir = Path(args.out)
    custom = [args.name, args.n, args.kind, args.fraction, args.seed]
    if any(v is not None for v in custom):
        if any(v is None for v in custom):
            ap.error("custom mode needs all of --name --n --kind --fraction --seed")
        jobs = [tuple(custom)]
    else:
        jobs = DEFAULTS

    for name, n, kind, fraction, seed in jobs:
        inst = generate(name, n, kind, fraction, seed)
        path = write_instance(inst, out_dir)
        total = sum(it["weight"] for it in inst["items"])
        print(f"{path}: {n} items, capacity {inst['capacity']} ({fraction:.0%} of {total}), {kind}, seed {seed}")


if __name__ == "__main__":
    main()