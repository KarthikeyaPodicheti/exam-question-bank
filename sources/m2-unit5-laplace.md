# Unit V — Laplace Transforms (readable)

**Provenance note — read this first.**

The question bank I used is titled "M24 Mathematics-II QB", but the Laplace unit
is identical in both regulations:

- Your BS202HS (M21) Unit V: Laplace transforms, inverse LT, properties of LT
  and inverse LT, convolution theorem (without proof), solution of ODEs.
- M24 QB Unit V: the same list.

Proof that the bank fits your paper — your **January-2025 BS202HS paper** has
questions taken straight from it:

- Part A (i) "Find L{sin 2t cos 3t}" = QB short answer 6. Identical.
- Q9 convolution of s^2/((s^2+a^2)(s^2+b^2)) = QB long answer 7. Identical.
- Part A (j) inverse of (s+3)/(s^2+6s+25) = QB's (s+1)/(s^2+6s+25). Same question.

The bank is valid for your Unit V. It is **not** valid for your Unit I (series)
or Unit IV (special functions), because those units don't exist in the M24
version. Nothing on this sheet touches them.

---

## 1. The 8 standard pairs

```
f(t)                    F(s)

1                       1 / s
t^n                     n! / s^(n+1)
e^(at)                  1 / (s - a)
sin(at)                 a / (s^2 + a^2)
cos(at)                 s / (s^2 + a^2)
sinh(at)                a / (s^2 - a^2)
cosh(at)                s / (s^2 - a^2)
t^n · e^(at)            n! / (s - a)^(n+1)
```

Learn these cold. Every other question is built from them.

---

## 2. The 7 properties

```
1. LINEARITY
   L{ a·f + b·g }  =  a·L{f} + b·L{g}
   Just split the expression and transform each piece.

2. FIRST SHIFT
   L{ e^(at) · f(t) }  =  F(s - a)
   Take the normal answer, then replace every "s" with "(s - a)".
   Every s. Including the ones in the numerator and in constants.

3. MULTIPLY BY t
   L{ t · f(t) }  =  -F'(s)
   Differentiate the answer, then put a minus sign in front.
   Memory hook: "t in front, minus derivative behind."

4. DIVIDE BY t
   L{ f(t) / t }  =  integral of F(u) du  from s to infinity
   The numerator's degree drops, so use the improper integral.

5. DERIVATIVES
   L{ y'  }  =  s·Y(s) - y(0)
   L{ y'' }  =  s^2·Y(s) - s·y(0) - y'(0)
   Mind the sign on y(0). It is minus, and s multiplies it.

6. INTEGRAL
   L{ integral of f from 0 to t }  =  F(s) / s
   The mirror image of property 5 - divides by s instead of multiplying.

7. CONVOLUTION
   Inverse of F(s)·G(s)  =  integral of f(t - tau)·g(tau) dtau, 0 to t
   Use it when the denominator is a product of two quadratics.
```

---

## 3. The four traps, worked out

### Trap A — products of sin and cos

Products are not in the table. Convert first.

```
FORMULA:   2·sin A·cos B  =  sin(A + B) + sin(A - B)

QUESTION:  Find L{ sin(2t)·cos(3t) }

STEP 1:    sin(2t)·cos(3t)
         = (1/2)·[ sin(5t) + sin(-t) ]
         = (1/2)·[ sin(5t) - sin(t) ]

STEP 2:    L = (1/2) · [ 5/(s^2 + 25)  -  1/(s^2 + 1) ]
```

Never transform a product directly.

---

### Trap B — shift applies to everything

```
QUESTION:  Find L{ e^(-t)·sin(2t) }

STEP 1:    normal answer for sin(2t) is  2/(s^2 + 4)
STEP 2:    shift, s becomes (s + 1), because a = -1

ANSWER:    2 / ( (s+1)^2 + 4 )
```

```
QUESTION:  Find L{ e^(3t)·( 3·sin(4t) - 4·cos(4t) ) }

STEP 1:    transform the bracket as usual
           3·sin(4t)  ->  12/(s^2 + 16)
           4·cos(4t)  ->  4s/(s^2 + 16)

           bracket    =  (12 - 4s) / (s^2 + 16)

STEP 2:    shift, s becomes (s - 3)

           12 - 4(s - 3)     24 - 4s
ANSWER:   ---------------  =  ---------------
           (s - 3)^2 + 16    (s - 3)^2 + 16
```

The common mistake: shifting the denominator but leaving the `s` in the
numerator alone. Shift both.

---

### Trap C — multiply by t means differentiate

```
QUESTION:  Find L{ t·sin^2(3t) }

STEP 1:    remove the square,  sin^2(θ) = (1 - cos 2θ)/2

           sin^2(3t) = (1 - cos 6t)/2

           F(s) = 1/(2s)  -  s/( 2(s^2 + 36) )

STEP 2:    apply  L{ t·f(t) } = -F'(s)

           d/ds [ 1/(2s) ]          = -1/(2s^2)
             so with the minus      = +1/(2s^2)

           d/ds [ s/(2(s^2+36)) ]   =  (36 - s^2)/(2(s^2+36)^2)
             so with the minus      =  (s^2 - 36)/(2(s^2+36)^2)

ANSWER:    1/(2s^2)  +  (s^2 - 36) / ( 2(s^2+36)^2 )
```

---

### Trap D — inverse: complete the square

```
QUESTION:  Find inverse Laplace of  (s+1) / (s^2 + 6s + 25)

STEP 1:    the denominator will not factor.
           Complete the square:
             s^2 + 6s + 25  =  (s + 3)^2 + 16

STEP 2:    make the numerator match (s + 3)
             s + 1  =  (s + 3) - 2

STEP 3:    split into two standard pieces
             (s+3)/((s+3)^2 + 16)  ->  e^(-3t)·cos(4t)
                 2/((s+3)^2 + 16)  ->  (2/4)·e^(-3t)·sin(4t)

ANSWER:    e^(-3t) · [ cos(4t) - (1/2)·sin(4t) ]
```

Rule: any unfactorable `s^2 + bs + c` in a denominator means complete the
square immediately. Don't waste time trying to factor it.

---

## 4. Inverse by partial fractions

Use this when the denominator **does** factor nicely.

```
QUESTION:  Find inverse Laplace of  (s+3) / ( (s-1)(s+2) )

STEP 1:    split
             (s+3)/((s-1)(s+2))  =  A/(s-1) + B/(s+2)

STEP 2:    cover (s-1), put s = 1
             A = (1+3)/(1+2) = 4/3

STEP 3:    cover (s+2), put s = -2
             B = (-2+3)/(-2-1) = -1/3

ANSWER:    (4/3)·e^(t)  -  (1/3)·e^(-2t)
```

Variants:

```
distinct real roots      A/(s-a) + B/(s-b)
repeated root            A/(s-a) + B/(s-a)^2
unfactorable quadratic   complete the square instead (Trap D)
```

---

## 5. Convolution results worth memorising

You can derive any of these by integrating, but quoting the answer saves
10 minutes in the exam.

```
INVERSE                        ANSWER

1/((s^2+a^2)(s^2+b^2))         ( a·sin(at) - b·sin(bt) ) / ( ab(a^2-b^2) )

s/((s^2+a^2)(s^2+b^2))         ( cos(at) - cos(bt) ) / ( b^2 - a^2 )

s^2/((s^2+a^2)(s^2+b^2))       ( a·sin(at) - b·sin(bt) ) / ( a^2 - b^2 )

s/(s^2+a^2)^2                  t·sin(at) / (2a)

1/(s^2+a^2)^2                  ( sin(at) - at·cos(at) ) / (2a^3)
```

Note the pattern: **s^2 in the numerator gives sines, s alone gives cosines.**

---

## 6. Solving an ODE by Laplace — always the same 5 steps

```
1. Take Laplace of both sides
   L{ y'  } = sY - y(0)
   L{ y'' } = s^2·Y - s·y(0) - y'(0)

2. Substitute the given initial conditions

3. Rearrange algebraically until Y(s) is alone on the left

4. Break Y(s) into pieces (partial fractions, or complete the square)

5. Take the inverse of each piece
```

### Worked example

```
SOLVE:  y'' + 2y' - 3y = 3,   y(0) = 4,   y'(0) = -7

STEP 1-2:
   (s^2·Y - 4s + 7) + 2(sY - 4) - 3Y = 3/s

STEP 3, collect Y:
   Y(s^2 + 2s - 3) = 3/s + 4s + 1
   Y = ( 4s^2 + s + 3 ) / ( s(s+3)(s-1) )

STEP 4, partial fractions:
   Y = A/s + B/(s+3) + C/(s-1)

   s = 0    ->  A = 3 / ((3)(-1)) = -1
   s = -3   ->  B = (4·9 - 3 + 3) / ((-3)(-4)) = 36/12 = 3
   s = 1    ->  C = (4 + 1 + 3) / ((1)(4)) = 8/4 = 2

STEP 5:
   y = -1 + 3·e^(-3t) + 2·e^(t)

CHECK at t = 0:   -1 + 3 + 2 = 4   ✓ matches y(0) = 4
```

### Resonance — the one case that catches people

When the right-hand side has the same frequency as the system, the denominator
gets squared.

```
SOLVE:  y'' + 4y = sin(2t),   y(0) = 0,   y'(0) = 0

   Y = 2 / (s^2 + 4)^2

   y = ( sin(2t) - 2t·cos(2t) ) / 8
```

The giveaway in the exam: the denominator ends up as `(s^2 + a^2)^2`.
That means `t` will appear in the answer. It is not a mistake.

---

## 7. Exam-time checklist

```
[ ] Did I convert products of sin/cos BEFORE transforming?
[ ] Did I shift EVERY s, including in the numerator and in constants?
[ ] Is the denominator an unfactorable quadratic? -> complete the square
[ ] Did I keep the 1/2 from the product-to-sum formula?
[ ] Is there a repeated factor in the denominator? -> need an extra term
[ ] Does the denominator look like (s^2 + a^2)^2? -> expect t in the answer
[ ] For an ODE: did I apply -s·y(0) and -y'(0) correctly?
[ ] After solving an ODE: does my answer satisfy y(0)? Check it.
```