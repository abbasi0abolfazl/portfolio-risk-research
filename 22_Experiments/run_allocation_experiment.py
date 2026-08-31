#!/usr/bin/env python3
"""Dependency-free runner for Experiment 001.

Input CSV: date column followed by adjusted-price columns. This is a
transparent research baseline, not a production risk engine.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from typing import Iterable, Sequence


def dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def mean(xs: Sequence[float]) -> float:
    return sum(xs) / len(xs) if xs else 0.0


def covariance(rows: list[list[float]]) -> list[list[float]]:
    n, k = len(rows), len(rows[0])
    mus = [mean([r[j] for r in rows]) for j in range(k)]
    denom = max(n - 1, 1)
    return [[sum((r[i] - mus[i]) * (r[j] - mus[j]) for r in rows) / denom for j in range(k)] for i in range(k)]


def solve(a: list[list[float]], b: list[float]) -> list[float]:
    """Gaussian elimination for small matrices, sufficient for a smoke test."""
    n = len(b)
    m = [row[:] + [b[i]] for i, row in enumerate(a)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(m[r][col]))
        if abs(m[pivot][col]) < 1e-12:
            raise ValueError("singular covariance matrix")
        m[col], m[pivot] = m[pivot], m[col]
        scale = m[col][col]
        m[col] = [x / scale for x in m[col]]
        for r in range(n):
            if r != col:
                factor = m[r][col]
                m[r] = [x - factor * y for x, y in zip(m[r], m[col])]
    return [m[i][-1] for i in range(n)]


def normalize(xs: Sequence[float]) -> list[float]:
    ys = [max(0.0, x) for x in xs]
    total = sum(ys)
    return [y / total for y in ys] if total > 1e-12 else [1.0 / len(ys)] * len(ys)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def vols(cov: list[list[float]]) -> list[float]:
    return [math.sqrt(max(cov[i][i], 1e-16)) for i in range(len(cov))]


def mvo_weights(rows: list[list[float]], risk_aversion: float) -> list[float]:
    cov = covariance(rows)
    mu = [mean([r[j] for r in rows]) for j in range(len(rows[0]))]
    try:
        raw = solve(cov, [x / max(risk_aversion, 1e-9) for x in mu])
    except ValueError:
        raw = [1.0] * len(mu)
    return normalize(raw)


def inverse_vol_weights(cov: list[list[float]]) -> list[float]:
    return normalize([1.0 / v for v in vols(cov)])


def risk_parity_weights(cov: list[list[float]], iterations: int = 300) -> list[float]:
    """Approximate equal risk contribution by multiplicative updates."""
    n, target = len(cov), 1.0 / len(cov)
    w = [target] * n
    for _ in range(iterations):
        sigma = math.sqrt(max(dot(w, [dot(cov[i], w) for i in range(n)]), 1e-16))
        marginal = [dot(cov[i], w) for i in range(n)]
        contributions = [max(w[i] * marginal[i] / sigma, 1e-16) for i in range(n)]
        w = normalize([w[i] * (target / (contributions[i] / sigma)) ** 0.25 for i in range(n)])
    return w


def correlation(cov: list[list[float]], i: int, j: int) -> float:
    return cov[i][j] / max(math.sqrt(cov[i][i] * cov[j][j]), 1e-16)


def hrp_weights(rows: list[list[float]]) -> list[float]:
    """Single-linkage ordering plus recursive inverse-variance allocation."""
    cov, clusters = covariance(rows), [[i] for i in range(len(rows[0]))]
    while len(clusters) > 1:
        best = None
        for x in range(len(clusters)):
            for y in range(x + 1, len(clusters)):
                distance = min(1.0 - abs(correlation(cov, i, j)) for i in clusters[x] for j in clusters[y])
                if best is None or distance < best[0]:
                    best = (distance, x, y)
        _, x, y = best
        clusters[x] += clusters[y]
        del clusters[y]
    order = clusters[0]
    weights = [0.0] * len(cov)
    active = [(order, 1.0)]
    while active:
        next_active = []
        for cluster, allocation in active:
            if len(cluster) == 1:
                weights[cluster[0]] = allocation
                continue
            cut, left, right = len(cluster) // 2, cluster[: len(cluster) // 2], cluster[len(cluster) // 2 :]
            def cluster_var(c: list[int]) -> float:
                sub = [[cov[i][j] for j in c] for i in c]
                inv = inverse_vol_weights(sub)
                return max(dot(inv, [dot(sub[i], inv) for i in range(len(c))]), 1e-16)
            lv, rv = cluster_var(left), cluster_var(right)
            alpha = 1.0 - lv / (lv + rv)
            next_active.append((left, allocation * alpha))
            next_active.append((right, allocation * (1.0 - alpha)))
        active = next_active
    return normalize(weights)


def read_prices(path: Path) -> tuple[list[str], list[str], list[list[float]]]:
    with path.open(newline="", encoding="utf-8") as fh:
        records = list(csv.reader(fh))
    if len(records) < 3 or len(records[0]) < 3:
        raise ValueError("CSV needs date plus at least two assets and two rows")
    names, dates, prices = records[0][1:], [], []
    for row in records[1:]:
        if len(row) != len(names) + 1:
            raise ValueError("inconsistent CSV row width")
        dates.append(row[0])
        prices.append([float(x) for x in row[1:]])
    returns = [[prices[t][j] / prices[t - 1][j] - 1.0 for j in range(len(names))] for t in range(1, len(prices))]
    return names, dates[1:], returns


def max_drawdown(returns: Iterable[float]) -> float:
    wealth, peak, worst = 1.0, 1.0, 0.0
    for r in returns:
        wealth *= 1.0 + r
        peak = max(peak, wealth)
        worst = min(worst, wealth / peak - 1.0)
    return worst


def summarize(returns: list[float], turnovers: list[float], annualization: int, alpha: float) -> dict:
    if not returns:
        return {"observations": 0}
    avg = mean(returns)
    variance = mean([(r - avg) ** 2 for r in returns])
    cutoff = max(1, math.ceil(len(returns) * (1.0 - alpha)))
    es = mean(sorted(returns)[:cutoff])
    vol = math.sqrt(variance) * math.sqrt(annualization)
    ann_return = None
    if all(1.0 + r > 0.0 for r in returns):
        ann_return = math.prod(1.0 + r for r in returns) ** (annualization / len(returns)) - 1.0
    return {"observations": len(returns), "annualized_return": ann_return, "annualized_volatility": vol, "sharpe_zero_rf": ann_return / vol if ann_return is not None and vol else None, "expected_shortfall": es, "maximum_drawdown": max_drawdown(returns), "average_turnover": mean(turnovers)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the allocation robustness experiment")
    parser.add_argument("prices", type=Path, help="CSV with date plus price columns")
    parser.add_argument("--config", type=Path, required=True, help="JSON config")
    parser.add_argument("--output", type=Path, required=True, help="JSON output path")
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    names, dates, returns = read_prices(args.prices)
    window, rebalance = int(config.get("window", 20)), int(config.get("rebalance_period", 5))
    cost = float(config.get("transaction_cost_bps", 0.0)) / 10000.0
    impact_cost = float(config.get("impact_cost_bps", 0.0)) / 10000.0
    annualization = int(config.get("annualization", 252))
    alpha, risk_aversion = float(config.get("expected_shortfall_alpha", 0.95)), float(config.get("risk_aversion", 10.0))
    all_results = {}
    for method in config.get("methods", ["mvo", "hrp", "risk_parity"]):
        realized, turnovers, previous = [], [], [0.0] * len(returns[0])
        for start in range(window, len(returns), rebalance):
            train, cov = returns[start - window : start], covariance(returns[start - window : start])
            if method == "mvo": weights = mvo_weights(train, risk_aversion)
            elif method == "hrp": weights = hrp_weights(train)
            elif method == "risk_parity": weights = risk_parity_weights(cov)
            else: raise ValueError(f"unknown method: {method}")
            turnover = sum(abs(a - b) for a, b in zip(weights, previous))
            implementation_cost = cost * turnover + impact_cost * turnover * turnover
            for offset, row in enumerate(returns[start : min(start + rebalance, len(returns))]):
                # Turnover is incurred once when the new weights are implemented,
                # not once for every subsequent holding-period return.
                realized.append(dot(row, weights) - (implementation_cost if offset == 0 else 0.0))
                turnovers.append(turnover)
            previous = weights
        all_results[method] = summarize(realized, turnovers, annualization, alpha)
    result = {
        "status": "completed",
        "verification_status": "unverified",
        "input": str(args.prices),
        "input_sha256": sha256(args.prices),
        "config": config,
        "config_sha256": sha256(args.config),
        "runner_sha256": sha256(Path(__file__)),
        "assets": names,
        "date_start": dates[0] if dates else None,
        "date_end": dates[-1] if dates else None,
        "results": all_results,
        "note": "Synthetic or user-supplied data results require independent review; this runner does not establish investment performance.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
