# Question bank for M-II — friend's PDF (all 5 units)

Source: `uploads/m2-question-bank-friend.pdf` (Turkish/Indian "Department of H&S"
question bank). Text extracted with stdlib `tools/_pdf.py` →
`uploads/m2-question-bank-friend.txt`.

**Why this matters:** this bank has **all five units**, including **Unit I
(series)** and **Unit IV (special functions)** — the two units the M24 QB was
missing. It matches your BS202HS (M21) syllabus, unlike the M24 bank.

**Caveat:** the actual mathematical expressions in the PDF are embedded as images,
so the text extract captured the question *stems* but not the formulas cleanly.
For exact expressions, open the PDF. Stems below are from the extract.

---

## UNIT-I (24 questions + definitions) — Series

- Q1–Q7: "Test the convergence of the series" (several with i/ii/iii sub-parts).
- Q8: **Define Absolute & Conditional Convergence.**
- Q9: Examine Absolute or Conditional Convergence of (i)/(ii).
- Q10–Q24: "Test the convergence of" a range of series (positive-term, ratio,
  root, Raabe, log-test style).
- Fragments confirm terms like `n!`, `x^n`, products `4.7.10...(3n+1)/1.2.3...n`.
- **Also:** "Test the convergence of … xn" style power series with `!`.

## UNIT-II (30 questions) — First-order ODEs

- Q1–Q17: "Solve" first-order ODEs (readable stems include terms `dy/dx`,
  `x cos y`, `tan`, `sec`, `log`, `e^x`, `y^2`, `xy`, etc.).
- Q18: Solve … is a solution.
- Q19: Find general solution of the equation … is a particular solution.
- Q20–Q22: **Find the general solution and singular solution** (Clairaut-type).
- Q23–Q27: **Find orthogonal trajectories** where 'C'/'a' is the parameter.
- Q28–Q29: **Show that the family of curves … is self orthogonal.**
- Q30: Show that the differential equation for the current `i` in a circuit with
  inductance `L` and resistance `R` in series, acted on by emf `E sin t`,
  satisfies `L di/dt + R i = E sin t`.

## UNIT-III (14 questions) — Higher-order ODEs

- Q1–Q6: Solve higher-order linear ODEs; "Obtain particular integral of …".
- Q7–Q8: **Solve … using method of variation of parameters.**
- Q9: Find general solution.
- Q10–Q14: Cauchy–Euler type (`x² d²y/dx²`, `D` operators), with `sin(log x)`,
  `log x`, `xe^x`, `sec`, `tan`, etc.

## UNIT-IV (12 questions) — Special functions

- Q1–Q5, Q7: **Evaluate** Gamma/Beta integrals; "Show that …".
- Q6: Show a Beta-function identity (`β(m,n) = …`).
- Q8: **Show that erf(x) + erfc(x) = 1.**
- Q10: Express a polynomial (`4x³ − 2x² …`) in Legendre polynomials.
- Q11: Find the **power series solution** of a differential equation about x = 0.
- Q12: Find the power series solution of `… − 4x… + 2y = 0` about x = 0.

## UNIT-V (12 questions) — Laplace transforms

- Q1: Find L of (i)/(ii)/(iii) — includes `sin 2t cos 3t`, `sinh t cos t`,
  `2 cos 3t`, and `e^t[6 sin 4t …]` type.
- Q2–Q5: Find L of various functions (incl. `t`, `e^t sin t` forms).
- Q6–Q7: **Find inverse Laplace Transform** (partial-fraction forms).
- Q8–Q10: **Apply Convolution theorem** to evaluate (e.g. `s/((s²+a²)(s²+b²))`,
  `1/((s²+1)(s²+4))`, `s/((s²+4)(s²+9))`).
- Q11–Q12: **Solve ODE using Laplace Transform** (with initial conditions).

---

## Verdict

**Helpful — yes.** It is a complete, syllabus-matching question bank for all five
units, and it fills exactly the gap (Units I and IV) that the M24 bank left.
Use it as your **practice-question source** for M2.

Still to do: for the exact expressions, view the PDF directly (the formulas are
images). If you can screenshot the pages, I'll transcribe clean formulas into a
proper `qb-m2-friend.md`.
