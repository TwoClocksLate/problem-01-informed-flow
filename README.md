# Problem #1: The Informed Flow Game

You make markets on an asset worth 0 or 100, equally likely, redrawn every round. You quote bid 50-s, ask 50+s, size 1. Every fill costs you a fee f. Traders arrive at rate lambda(s)=exp(-k*s) per round. Each arrival is informed with probability p; uninformed buy/sell at random.

Q1: What spread s maximizes expected PnL per round as a function of p, f, k?

Q2: p=0.3, f=2, k=0.05, breakeven s=17 — how much wider should you quote, and how much PnL is left on the table at s=20?

Q3: fee doubles to f=4 — how much lands in spread vs PnL? With fixed quoting cost c per round, when stop quoting?

## Run the simulator

```bash
python3 sim.py
```

## More

[Two Clocks Late on Substack](https://twoclockslate.substack.com)

## How to submit your solution

Open an issue on this repo with your derivation or code, or post in the comments on the Substack problem post: https://twoclockslate.substack.com/p/problem-1-the-informed-flow-game

Best approaches get featured in the solution post.
