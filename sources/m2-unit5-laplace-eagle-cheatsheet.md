# Unit V — Laplace: Eagle-eye map + Formula sheet + Cheat sheet

Built 11 Dec 2026 from `m2-unit5-laplace.md`, the L1–L5 print notes, and the
marked drills in `progress/m2-progress.md`.
Purpose: one page you can read in 5 minutes before a mock, and re-read the
morning of 19 Dec.

---

# PART 1 — EAGLE-EYE: what you actually know

Three layers. Study the bottom layer first, ignore the top until it's clean.

## Layer 1 — SOLID (proved by marked drills, don't re-learn)

| Skill | Evidence |
|---|---|
| Standard table, ordinary trig (sin/cos → s²+a²) | fixed 9 Dec, drilled clean |
| Hyperbolic split (sinh/cosh → s²−a²) | fixed 9 Dec |
| First shift — shifting **every** s, incl. numerator | fixed 9 Dec |
| Negative `a` sign (e^{−5t} → s+5) | fixed 9 Dec |
| Multiply by t mechanics + quotient rule | L3 |
| `1/(s+a) → e^{−at}` inversion, all signs | **4/4 clean, 11 Dec** |
| Type A partial fractions, cover-up, roots | **10/10 on Q1, 11 Dec** |
| Type B decomposition form (`A/s + B/s² + C/(s+2)` etc.) | **fixed, 10/12 Q3** |
| Root substitution: one root kills all but one term | closed 11 Dec |
| ODE derivative formulas `sY − y(0)`, `s²Y − s·y(0) − y′(0)` | L6 taught |

## Layer 2 — SHAKY (can do it, still loses marks under time)

1. **`−F′(s)` vs `F′(s)`.** You box the derivative and forget the minus.
   → Always write a separate line `−F′ = …` and box *that*.
2. **Power must go UP when differentiating `1/(s−a)`.** `d/ds[1/(s−5)] = −1/(s−5)²`.
   You wrote `−1/(s−5)`.
3. **Inverse table for `1/s` and `1/s²`.** `1/s → 1`, `1/s² → t`.
   You wrote `e` and `t²`. This is the single most repeated slip on Type B.
4. **Fraction arithmetic at the last coefficient.** You froze on
   `1 = 25/16 + 5B − 1/4`. Fix: compare `s²` coefficients instead of substituting.
5. **Answer-line legibility.** You write the setup perfectly then write garbage on
   the last line. Slow down on that one line only.

## Layer 3 — NOT YET DRILLED (real gaps, not impostors)

- **Type C — unfactorable quadratic → complete the square.**
  Taught in notes (Trap D), **never drilled**. This is a 2-mark Part-A certainty.
- **Convolution theorem + the 5 quotable pairs.** Not practised at all.
  A repeated 8-mark Part-B question (`s²/((s²+a²)(s²+b²))` was on your Jan-2025 paper).
- **`L{f(t)/t}` = ∫ₛ^∞ F(u)du.** Formula known, never used.
- **Divide-by-t and integral property back-drills.** Low risk, 2 marks.
- **Resonance in Laplace-ODE form** (`Y = 2/(s²+4)²` → `t` appears). Seen once, not drilled.

## Honest status line

Unit V is **~70% done**. The mechanics are in; what's missing is Type C,
convolution, and the two "divide by t" properties. Do not call Unit V closed
until Type C and one convolution sum are marked clean.
Separately: today's plan slot was Unit III, and Unit III (12 hrs, highest weight)
has not started. That is the bigger risk than anything left in Unit V.

---

# PART 2 — FORMULA SHEET

## A. Standard transform pairs (the 8 + 4 extensions)

```
f(t)                 F(s)
1                    1/s
t^n                  n!/s^(n+1)                 (n = 0,1,2,…)
e^(at)               1/(s−a)
sin at               a/(s²+a²)
cos at               s/(s²+a²)
sinh at              a/(s²−a²)
cosh at              s/(s²−a²)
t^n·e^(at)           n!/(s−a)^(n+1)

1/s                  →  1
1/s²                 →  t
1/s^(n+1)            →  t^n / n!
1/(s−a)^(n+1)        →  (t^n/n!)·e^(at)
1/(s+a)              →  e^(−at)
1/(s+a)²             →  t·e^(−at)
1/(s²+a²)            →  sin(at)/a
1/(s²−a²)            →  sinh(at)/a
```

## B. Properties

```
1. LINEARITY      L{af + bg} = a·F(s) + b·G(s)

2. FIRST SHIFT    L{e^(at)·f(t)} = F(s − a)
                  → transform normally, then replace EVERY s by (s−a),
                    including s in the numerator and in constants.

3. MULTIPLY BY t  L{t·f(t)}   = −F′(s)
                  L{t^n f(t)} = (−1)^n · F^(n)(s)

4. DIVIDE BY t    L{f(t)/t}   = ∫ₛ^∞ F(u) du          (limit must exist)

5. DERIVATIVE     L{y′}  = s·Y(s) − y(0)
                  L{y″}  = s²·Y(s) − s·y(0) − y′(0)
                  L{y‴}  = s³Y − s²y(0) − s·y′(0) − y″(0)

6. INTEGRAL       L{∫₀^t f(u) du} = F(s)/s

7. CONVOLUTION    L⁻¹{F(s)·G(s)} = ∫₀^t f(t−τ)·g(τ) dτ
                  (and L{f ∗ g} = F(s)·G(s))
```

## C. Inverse — the three types

```
TYPE A — distinct linear factors
   (s+3)/((s−1)(s+2))  =  A/(s−1) + B/(s+2)
   A = [(s+3)/(s+2)] at s=1   (cover up, substitute root)
   → answer  (4/3)e^(t) − (1/3)e^(−2t)

TYPE B — repeated linear factor
   1/(s²(s+1))  =  A/s + B/s² + C/(s+1)
   Two roots (s=0, s=−1) give only TWO coefficients.
   The third comes from comparing s² coefficients in the cleared line.

TYPE C — unfactorable quadratic
   s² + bs + c = (s+p)² + q²      then match numerator:
   (s+p)/((s+p)²+q²)  →  e^(−pt)·cos qt
        q/((s+p)²+q²) →  e^(−pt)·sin qt
```

## D. Convolution results — quote, don't derive (saves 10 min)

```
1/((s²+a²)(s²+b²))      ( a·sin at − b·sin bt ) / ( ab(a²−b²) )

s/((s²+a²)(s²+b²))      ( cos at − cos bt ) / ( b² − a² )

s²/((s²+a²)(s²+b²))     ( a·sin at − b·sin bt ) / ( a² − b² )

s/(s²+a²)²              t·sin(at) / (2a)

1/(s²+a²)²              ( sin at − a·t·cos at ) / (2a³)
```

Pattern: **`s²` numerator → sines; `s` alone → cosines.**

## E. Trig identities you need BEFORE transforming

```
2·sin A·cos B = sin(A+B) + sin(A−B)
2·cos A·cos B = cos(A−B) + cos(A+B)
2·sin A·sin B = cos(A−B) − cos(A+B)
sin²θ = (1 − cos 2θ)/2
cos²θ = (1 + cos 2θ)/2
```

## F. Solving an ODE by Laplace — 5 steps

```
1. L both sides, using the derivative formulas
2. Substitute the initial conditions
3. Solve algebraically for Y(s) alone
4. Split Y(s) — partial fractions, or complete the square
5. Invert each piece, then CHECK y(0)
```

---

# PART 3 — CHEAT SHEET (decision tree + traps)

## Given f(t) → find F(s)

```
Is it a product of sin/cos?      → product-to-sum FIRST
Is it sin² or cos²?              → half-angle FIRST
Is there t in front?             → L{t·f} = −F′   (minus! and power goes up)
Is there e^(at) in front?        → shift EVERY s
Is it divided by t?              → ∫ₛ^∞ F(u) du
Is it a plain polynomial/trig/exp? → table, done
```

## Given F(s) → find f(t)

```
Denominator degree ≤ numerator?      → divide first
All factors linear and distinct?     → TYPE A, cover-up
Any factor repeated?                 → TYPE B, extra term, te^(−at)
Quadratic that won't factor?         → TYPE C, complete the square
Two quadratics multiplied?           → convolution
Just 1/s or 1/s²?                    → 1 or t   (NOT e, NOT t²)
```

## The 6 traps that have actually cost you marks

1. **Denominator sign for ordinary trig.** sin/cos → `s² + a²`.
   Only sinh/cosh get `s² − a²`. Mnemonic: sin²+cos²=1 (plus).
2. **`−F′(s)`, not `F′(s)`.** Box the final answered line, never the derivative.
3. **`1/(s+a) → e^(−at)`.** Rewrite the bracket as `(s − a)` first; the exponent
   is `a` **with its sign**. `1/(s+2) = 1/(s−(−2)) ⇒ e^(−2t)`.
4. **Product of cos in the numerator under shift.** cosh numerator is `s² + a²`;
   cos numerator is `s² − a²`. You flipped these once.
5. **Substituting a root into a non-surviving term.** `s = r` kills every term
   containing that factor. Each coefficient needs a *different* root; the last
   one comes from comparing coefficients.
6. **Don't split a product into chained denominators.**
   Wrong: `A/s + B/((s+1)(s+2))`. Right: `A/(s+1) + B/(s+2) + C/(s+2)²`.

## 60-second pre-submit check

```
[ ] products converted before transforming?
[ ] every s shifted, numerator included?
[ ] −F′ and a boxed final answer?
[ ] unfactorable quadratic → completed square?
[ ] repeated factor → extra term present?
[ ] (s²+a²)² anywhere → expect t in the answer
[ ] each coefficient from a different root?
[ ] 1/s → 1 and 1/s² → t, not exponentials?
[ ] ODE answer satisfies y(0)?
```

## What Unit V is worth on 19 Dec

- **Part A:** 2 compulsory 2-mark questions. Expect one direct transform
  (`L{sin 2t cos 3t}`) and one inverse (`L⁻¹{(s+3)/(s²+6s+25)}`). **4 marks.**
- **Part B:** Unit V supplies roughly **1–2 of the 7 eight-mark questions**,
  usually one convolution and/or one ODE by Laplace. **8–16 marks.**
- You need 5 of 7 Part-B. Unit V is the cheapest source of those. Never skip it
  in favour of Unit III — do Unit III *and* keep Unit V.
