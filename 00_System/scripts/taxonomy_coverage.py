#!/usr/bin/env python3
"""Audit navigable nodes required by the vault's core taxonomy."""
from __future__ import annotations
import json, re, sys
from collections import defaultdict
from pathlib import Path

EXCLUDED = {".git", ".obsidian", "work", "outputs", ".agents", ".agent", ".gemini"}
SYSTEM = {"README.md", "Research-State.md", "Research-Agent.md", "Research Backlog.md", "Knowledge Gaps.md", "Source Ledger.md", "Concept.md", "Commercial-Idea.md", "AGENTS.md", "GEMINI.md"}
ALIAS = re.compile(r"aliases:\s*\[([^]]*)\]")
REQUIRED = {
 "portfolio": ["Investment Objectives", "Portfolio Optimization", "Portfolio Rebalancing", "Portfolio Monitoring", "Portfolio Constraints", "Tax-Aware Portfolio Management"],
 "risk": ["Market Risk", "Credit Risk", "Liquidity Risk", "Operational Risk", "Model Risk", "Systemic Risk", "Value at Risk", "Expected Shortfall", "Stress Testing", "Climate Risk", "ESG Risk", "Legal Risk", "Technology Risk", "Geopolitical Risk"],
 "allocation": ["Strategic Asset Allocation", "Tactical Asset Allocation", "Dynamic Asset Allocation", "Risk Parity", "HRP", "Robust Optimization", "Black-Litterman", "Entropy Pooling"],
 "quant": ["Probability", "Statistics", "Bayesian Statistics", "Time Series", "Econometrics", "Financial Econometrics", "Optimization", "Convex Optimization", "Non-convex Optimization", "Linear Algebra", "Stochastic Processes", "Monte Carlo", "Numerical Methods", "Information Theory", "Control Theory", "Game Theory", "Causal Inference"],
 "assets": ["Equities", "Fixed Income", "Government Bonds", "Corporate Bonds", "Commodities", "Gold", "Oil", "Foreign Exchange", "Cryptoassets", "Stablecoins", "ETFs", "Mutual Funds", "REITs", "Real Estate", "Hedge Funds", "Private Equity", "Venture Capital", "Private Credit", "Structured Products", "Alternative Investments"],
 "derivatives": ["Forwards", "Futures", "Options", "Swaps", "CDS", "Delta Hedging", "Gamma Hedging", "Vega Hedging", "Duration Hedging", "Tail Hedging", "Dynamic Hedging", "Portfolio Insurance", "Protective Put", "Basis Risk", "Margin"],
 "behavioral": ["Prospect Theory", "Loss Aversion", "Anchoring", "Herding", "Overconfidence", "Mental Accounting", "Disposition Effect", "Narrative Economics", "Reflexivity", "Investor Attention"],
 "implementation": ["Transaction Costs", "Turnover", "Slippage", "Market Impact", "Execution Algorithms", "Portfolio Drift", "Minimum Trade Sizes"],
 "factors": ["Value Factor", "Momentum Factor", "Quality Factor", "Size Factor", "Low Volatility Factor", "Profitability Factor", "Investment Factor", "Carry Factor", "Liquidity Factor", "Defensive Factor"],
 "performance": ["Sharpe Ratio", "Sortino Ratio", "Calmar Ratio", "Omega Ratio", "Information Ratio", "Maximum Drawdown", "Tracking Error", "Active Share", "Brinson Attribution", "Factor Attribution", "Risk Attribution", "Performance Contribution"],
 "risk_models": ["Covariance Matrix", "Factor Risk Model", "PCA", "Shrinkage Estimation", "GARCH", "Stochastic Volatility", "Copula", "Extreme Value Theory", "Scenario Analysis", "Stress Testing", "Dynamic Covariance"],
 "iran": ["Iran Funds", "Iran Market Data Pipeline", "Iran Fintech Ecosystem", "Iran Equities", "Iran Fixed Income", "Iran Commodity Markets", "Iran Gold Markets", "Iran Derivatives", "Iran FX-Related Markets"], }
def main(root_arg):
 root=Path(root_arg).resolve(); found=set()
 for p in root.rglob("*.md"):
  if set(p.parts)&EXCLUDED or p.name in SYSTEM: continue
  found.add(p.stem.casefold()); m=ALIAS.search(p.read_text(encoding="utf-8"))
  if m: found.update(x.strip().casefold() for x in m.group(1).split(",") if x.strip())
 missing=defaultdict(list); total=covered=0
 for domain,names in REQUIRED.items():
  for name in names:
   total+=1
   if name.casefold() in found: covered+=1
   else: missing[domain].append(name)
 print(json.dumps({"required":total,"covered":covered,"missing":dict(missing)},ensure_ascii=False,indent=2))
if __name__=="__main__": main(sys.argv[1] if len(sys.argv)>1 else ".")
