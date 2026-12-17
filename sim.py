"""Problem #1: The Informed Flow Game (corrected Dec 17, 2026).

Asset worth V in {0, 100}, equally likely, redrawn each round.
You post bid 50-s / ask 50+s, size 1, and pay fee f per fill.
Traders arrive at rate lambda(s) = exp(-k*s) per round -- wider quotes
mean less flow, informed and uninformed alike. Each arrival is informed
with prob p (knows V, trades only if profitable) and uninformed with
prob 1-p (buys or sells 50/50 regardless).

Per arrival, E[PnL] = s - 50p - f   (Glosten-Milgrom with a fee)
Per round,   E[PnL] = exp(-k*s) * (s - 50p - f)

Interior optimum: s* = 50p + f + 1/k,  E[PnL]* = exp(-k*s*) / k.
The fee passes through into the spread one-for-one; flow decay adds a
markup of 1/k on top of the adverse-selection breakeven 50p + f.

NOTE on the earlier draft: if only *uninformed* flow decays with s,
EV is still increasing in s (informed losses shrink as you widen), so
s=50 wins and there is no interior optimum. Decay must apply to total
arrival rate for the problem to have teeth. Verified numerically below.
"""
import math, random

def ev_closed(p, f, s, k):
    return math.exp(-k*s) * (s - 50*p - f)

def optimal_spread(p, f, k):
    return 50*p + f + 1.0/k

def simulate(p, f, s, k, rounds=400_000, seed=1):
    rng = random.Random(seed)
    total = 0.0; fills = 0
    lam = math.exp(-k*s)
    for _ in range(rounds):
        # Poisson arrivals with mean lam (lam <= 1 here)
        n, L, prod = 0, math.exp(-lam), 1.0
        while True:
            prod *= rng.random()
            if prod <= L: break
            n += 1
        for _ in range(n):
            V = 100 if rng.random() < 0.5 else 0
            if rng.random() < p:  # informed
                if V == 100 and s < 50: total += s-50-f; fills += 1
                elif V == 0 and s < 50: total += s-50-f; fills += 1
            else:  # uninformed, either side
                total += s-f if rng.random() < 0.5 else s-f
                fills += 1
    return total/rounds, fills/rounds

if __name__ == "__main__":
    p, f, k = 0.3, 2, 0.05
    s_star = optimal_spread(p, f, k)
    print(f"p={p} f={f} k={k}: breakeven s={50*p+f:.1f}, optimal s*={s_star:.1f}")
    for s in (17, 20, 27, 37, 50):
        print(f"  s={s}: EV/round closed={ev_closed(p,f,s,k):.3f}")
    print("sim at s*=37:", simulate(p, f, 37, k),
          "closed:", round(ev_closed(p, f, 37, k), 3))
    print("sim at s=20:", simulate(p, f, 20, k),
          "closed:", round(ev_closed(p, f, 20, k), 3))
