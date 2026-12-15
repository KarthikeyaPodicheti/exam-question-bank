# M2 crash notes — all units (one-day pass)

Goal: see every topic once, then drill closed-book. Log every miss in
`progress/m2-progress.md`. **Study order today: III → II → I → IV**, then close
Unit V. There is already a full Unit V sheet in `notes/m2-unit5-laplace.md`.

Legend: CF = complementary function, PI = particular integral, IF = integrating
factor.

---

## UNIT III — Higher-order linear ODEs  (highest weight — do first)

Form: `f(D) y = X`, where D = d/dx. Solution = **CF + PI**.

### CF — solve f(D) = 0
- Distinct real roots m₁, m₂: `C₁e^{m₁x} + C₂e^{m₂x}`
- Repeated root m: `(C₁ + C₂x) e^{mx}`
- Complex α ± iβ: `e^{αx}(C₁ cos βx + C₂ sin βx)`

### PI = (1/f(D))·X — pick by the form of X
- **X = e^{ax}**: replace D → a (if f(a) ≠ 0).
- **X = sin ax / cos ax**: replace D² → −a².
- **X = xⁿ (polynomial)**: expand 1/f(D) as a power series / divide, apply to xⁿ.
- **X = e^{ax}·V(x)**: shift `D → D + a`, then handle V.
- **RESONANCE (failure case)**: if f(a)=0 (or D²+a²=0), multiply by x. Repeat if it
  fails again. This is the #1 exam trap.

### Variation of parameters — when X is not a standard form
Given CF `y = C₁y₁ + C₂y₂`:
- `W = y₁y₂′ − y₂y₁′`
- `u = ∫ (−y₂·X)/W dx`, `v = ∫ (y₁·X)/W dx`
- PI = `u·y₁ + v·y₂`

### Euler–Cauchy — `a x²y″ + b xy′ + c y = X`
Sub `x = e^z`, θ = d/dz: `xy′ = θy`, `x²y″ = θ(θ−1)y`. Solve in z, back-substitute.

### LCR circuit
`L q″ + R q′ + q/C = E(t)` — a standard higher-order linear ODE.

### Drill Unit III (closed book)
1. Solve `(D² + 4D + 3)y = e^{−x}` (resonance — watch it)
2. Solve `(D² − 4D + 4)y = x²`
3. Solve `(D² + 1)y = sec x` by variation of parameters
4. Solve `x²y″ − 2xy′ − 4y = x⁴` (Euler–Cauchy)

---

## UNIT II — First-order ODEs

### 1. Exact — `M dx + N dy = 0`
Test: `∂M/∂y = ∂N/∂x`. Then solve `∫M dx + ∫(N-terms free of x) dy = c`.

### 2. Integrating factor (makes non-exact exact)
- If `(M_y − N_x)/N = f(x)` → `IF = e^{∫f dx}`
- If `(N_x − M_y)/M = g(y)` → `IF = e^{∫g dy}`

### 3. Linear — `dy/dx + P y = Q`
`IF = e^{∫P dx}`, solution `y·IF = ∫Q·IF dx`.

### 4. Bernoulli — `dy/dx + P y = Q yⁿ`
Divide by yⁿ, substitute `v = y^{1−n}` → becomes linear.

### 5. Riccati — given one solution y₁
Sub `y = y₁ + 1/u` → linear in u.

### 6. Clairaut — `y = p x + f(p)`
General solution: `y = c x + f(c)`. Singular: differentiate and eliminate p.

### 7. Orthogonal trajectories
Replace `dy/dx → −dx/dy`, then re-solve.

### 8. LCR application
`L di/dt + R i = E sin t` (linear in i).

### Drill Unit II
1. Solve `dy/dx + y tan x = sec x` (linear)
2. Solve `x dy/dx + y = x³y⁶` (Bernoulli, n = 6)
3. Solve `(x² − 4xy − 2y²)dx + (y² − 4xy − 2x²)dy = 0` (exact/IF)
4. Orthogonal trajectories of `x² + y² = a²`
5. Clairaut: general + singular solution of `y = px + p²`

---

## UNIT I — Convergence of series

### Tests (know when to reach for each)
- **nth-term (necessary):** if aₙ ↛ 0, diverges. (Never proves convergence alone.)
- **Comparison / p-series:** `Σ 1/nᵖ` converges iff `p > 1`.
- **D'Alembert Ratio:** `L = lim |aₙ₊₁/aₙ|`; L<1 conv, L>1 div, L=1 fail.
  → factorials, terms with `aⁿ`.
- **Cauchy nth-root:** `L = lim |aₙ|^{1/n}`; same rule. → whole term to power n.
- **Raabe:** `R = lim n(aₙ/aₙ₊₁ − 1)`; R>1 conv, R<1 div. → when Ratio = 1.
- **Logarithmic test:** → when Raabe = 1.
- **Leibnitz (alternating):** terms decrease and → 0 ⇒ converges.

### Absolute vs conditional
- `Σ|aₙ|` converges ⇒ **absolutely** convergent (hence convergent).
- Converges but `Σ|aₙ|` diverges ⇒ **conditionally** convergent.

### Drill Unit I
1. Test `Σ (2n² + 5)/(4n³ + 1)`
2. Test `Σ n! / nⁿ` (ratio)
3. Test `Σ (n²+1)^{1/n} · …` style (root) — or `Σ (1 − 1/n)^{n²}` (root: → e^{−n})
4. Test `Σ cos nπ/(n² + 1)` — absolute?
5. State Leibnitz's test.

---

## UNIT IV — Special functions (definitions + light use)

- **Gamma:** `Γ(n) = ∫₀^∞ x^{n−1}e^{−x}dx`; `Γ(n+1) = nΓ(n)`; `Γ(1/2) = √π`;
  `Γ(n+1) = n!` for integer n.
- **Beta:** `B(m,n) = ∫₀¹ x^{m−1}(1−x)^{n−1}dx`; symmetric.
- **Relation:** `B(m,n) = Γ(m)Γ(n) / Γ(m+n)`.
- **Trig form:** `∫₀^{π/2} sin^m θ cos^n θ dθ = ½ · B((m+1)/2, (n+1)/2)`.
- **Error function:** `erf(x) = (2/√π)∫₀^x e^{−t²}dt`; `erfc(x) = 1 − erf(x)`.
- **Legendre equation:** `(1−x²)y″ − 2xy′ + n(n+1)y = 0`.
- **Rodrigues:** `Pn(x) = 1/(2ⁿ n!) · dⁿ/dxⁿ (x²−1)ⁿ`.
- **Orthogonality:** `∫₋₁¹ Pm Pn dx = 0` (m≠n), `= 2/(2n+1)` (m=n).
- **First polynomials:** P₀=1, P₁=x, P₂=(3x²−1)/2, P₃=(5x³−3x)/2.

### Drill Unit IV
1. Evaluate `∫₀^∞ x⁶ e^{−2x} dx` (Gamma)
2. Evaluate `∫₀^{π/2} sin³θ cos^{5/2}θ dθ` (Beta)
3. Show `erf(x) + erfc(x) = 1`
4. Express `x³ + 5x² + 12` in Legendre polynomials

---

## UNIT V — remaining bits (rest is in `notes/m2-unit5-laplace.md`)

### Type C inverse — unfactorable quadratic → complete the square
`s² + bs + c = (s+p)² + q²`, then match numerator:
- `(s+p)/((s+p)²+q²) → e^{−pt} cos qt`
- `q/((s+p)²+q²) → e^{−pt} sin qt`

### Convolution
`L⁻¹{F(s)G(s)} = ∫₀ᵗ f(t−τ) g(τ) dτ`.
Quotable pairs:
- `1/((s²+a²)(s²+b²)) = (a sin at − b sin bt)/(ab(a²−b²))`
- `s/((s²+a²)(s²+b²)) = (cos at − cos bt)/(b²−a²)`
- `s²/((s²+a²)(s²+b²)) = (a sin at − b sin bt)/(a²−b²)`

### Solving an ODE by Laplace — 5 steps
1. Take L of both sides.
2. Sub initial conditions.
3. Rearrange so Y(s) alone.
4. Split (partial fractions / complete square).
5. Inverse each piece; check y(0).

### Drill Unit V
1. `L⁻¹{ (s+1)/(s²+6s+25) }` (Type C)
2. `L⁻¹{ s/((s²+4)(s²+9)) }` (convolution)
3. Solve `y″ + 2y′ − 3y = 3, y(0)=4, y′(0)=−7` by Laplace

---

## End-of-day
- Do a **timed 20-min Part-A mock** (2 short Qs per unit).
- Update the formula sheet and the weak-topics log in `progress/m2-progress.md`.
