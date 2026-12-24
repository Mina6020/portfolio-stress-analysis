"""Illustrative portfolio scenario analysis using user supplied CSV files.
Positions CSV columns: asset,weight
Scenarios CSV columns: scenario,asset,return
Weights and returns are decimal fractions. Without arguments, use fictional inputs.
"""
import argparse
import csv
from collections import defaultdict

DEFAULT_WEIGHTS = {"Equity": 0.60, "Bonds": 0.30, "Cash": 0.10}
DEFAULT_SCENARIOS = {
    "Equity selloff": {"Equity": -0.20, "Bonds": 0.04, "Cash": 0.02},
    "Rate shock": {"Equity": -0.10, "Bonds": -0.12, "Cash": 0.03},
    "Recovery": {"Equity": 0.15, "Bonds": 0.03, "Cash": 0.02},
}

def read_weights(path):
    weights = {}
    with open(path, newline="", encoding="utf-8-sig") as stream:
        for row in csv.DictReader(stream):
            asset = row["asset"].strip()
            if not asset or asset in weights:
                raise ValueError("Missing or duplicate asset")
            weights[asset] = float(row["weight"])
    return weights

def read_scenarios(path):
    scenarios = defaultdict(dict)
    with open(path, newline="", encoding="utf-8-sig") as stream:
        for row in csv.DictReader(stream):
            name, asset = row["scenario"].strip(), row["asset"].strip()
            if not name or not asset or asset in scenarios[name]:
                raise ValueError("Missing or duplicate scenario asset")
            scenarios[name][asset] = float(row["return"])
    return scenarios

def analyze(weights, scenarios):
    if not weights or any(w < 0 for w in weights.values()) or abs(sum(weights.values()) - 1) > 1e-8:
        raise ValueError("Long only weights must sum to 1")
    if not scenarios:
        raise ValueError("At least one scenario is required")
    results = {}
    for name, returns in scenarios.items():
        if set(returns) != set(weights):
            raise ValueError(f"Asset mismatch in {name}")
        if any(r < -1 for r in returns.values()):
            raise ValueError("Asset returns cannot fall below -100%")
        contributions = {asset: weights[asset] * returns[asset] for asset in weights}
        results[name] = (sum(contributions.values()), contributions)
    return results

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--positions")
    parser.add_argument("--scenarios")
    args = parser.parse_args()
    weights = read_weights(args.positions) if args.positions else DEFAULT_WEIGHTS
    scenarios = read_scenarios(args.scenarios) if args.scenarios else DEFAULT_SCENARIOS
    results = analyze(weights, scenarios)
    for name, (total, contributions) in results.items():
        print(f"{name}: {total:.2%}")
        for asset, contribution in contributions.items():
            print(f"  {asset}: {contribution:+.2%}")
    worst = min(results, key=lambda name: results[name][0])
    print(f"Worst supplied scenario: {worst}")

if __name__ == "__main__":
    main()
