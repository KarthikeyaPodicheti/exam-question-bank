# 1PC509AD Data Science — Complete Crash Pack (all 5 units)

Written to be *finished now* and *revised only* on 19 Dec. Every Part A answer is
writable in 2–3 lines under exam pressure. Every Part B answer has the exact
sequence to reproduce, plus R code.

Paper: **Sat 19 Dec 2026, 2–5 pm**, SEE 60 marks. Part A 20 (2×10, two per unit),
Part B 40 (5 × 8). Attempt **all 10 Part A**, then **5 Part B** — one per unit is
the safe pattern.

---

# UNIT I — Data Science, process, linear algebra

## A. Part A answers (2 marks each)

**1. Define Data Science.**
Data Science is the interdisciplinary field that uses scientific methods,
algorithms, statistics and computing to extract knowledge and insights from
structured and unstructured data, and to turn those insights into decisions.

**2. Five real-world applications.**
Fraud detection in banking, recommendation systems (Amazon/Netflix), medical
image diagnosis, demand forecasting in retail, traffic and route optimisation,
sentiment analysis on social media.

**3. Data Scientist vs Data Engineer.**
Data Engineer builds and maintains the pipelines, warehouses and ETL that make
data available, clean and reliable. Data Scientist consumes that data to model,
test hypotheses and produce insights/predictions. Engineer → plumbing, Scientist
→ analysis.

**4. Bayes' Theorem.**
P(A|B) = P(B|A)·P(A) / P(B). P(A) = prior, P(B|A) = likelihood, P(B) = evidence
(marginal), P(A|B) = posterior.

**5. Contribution in healthcare / finance.**
Healthcare: predicting disease risk from records, reading scans, drug response.
Finance: credit scoring, fraud detection, algorithmic trading, risk modelling.

**6. Life cycle of the Data Science process.**
Problem definition → data collection → data cleaning/preparation → exploratory
data analysis → modelling → model evaluation → deployment → monitoring.

**7. Data Cleaning vs Data Preparation.**
Cleaning fixes defects in the data (missing values, duplicates, outliers, wrong
types, inconsistent formats). Preparation shapes it for modelling (joining,
aggregation, encoding, scaling, feature creation, train/test split). Cleaning is
a subset of the wider preparation stage.

**8. Importance of EDA before modelling.**
EDA reveals distributions, outliers, missingness and relationships, checks
assumptions, suggests which features and model family to use, and prevents
garbage-in-garbage-out. If you skip it you fit a model to problems you never saw.

**9. Correlation and its three types.**
Correlation measures the strength and direction of a linear association between
two variables, r ∈ [−1, 1]. Three types: **positive** (both rise together),
**negative** (one rises, other falls), **zero/no** correlation (no linear
relationship).

**10. Eigen value and eigen vector formulas.**
For square matrix A, a scalar λ and non-zero vector v satisfying **A·v = λ·v**.
Found from the characteristic equation **det(A − λI) = 0**; then solve
(A − λI)v = 0 for each λ.

## B. Part B model answers

### Q. Complete Data Science process, all eight stages, with an example (8)

1. **Problem definition** — state the business question and success metric.
   *Example: reduce customer churn by 10%.*
2. **Data collection** — pull from databases, logs, APIs, surveys, sensors.
   *CRM records, app logs, support tickets.*
3. **Data cleaning** — remove duplicates, fix missing values, correct types,
   handle outliers. *Drop blank rows, impute missing age with median.*
4. **Exploratory data analysis** — summarise, visualise, find correlations,
   test hypotheses. *Plot churn rate by tenure; churn is high in first 3 months.*
5. **Modelling** — choose and train an algorithm (regression, classification,
   clustering). *Fit logistic regression for churn probability.*
6. **Model evaluation** — accuracy, precision, recall, R², RMSE; validate on
   held-out data. *Recall 0.82 on the test set.*
7. **Deployment** — put the model behind an API/dashboard so it is used.
8. **Monitoring and maintenance** — watch drift, retrain on new data.

Close with one line: the process is **iterative**, not a straight line — a bad
EDA sends you back to collection, a bad evaluation sends you back to modelling.

### Q. Gradient descent and optimisation (8)

Idea: we have a cost function J(θ) measuring error. We want the θ that minimises
it. Gradient descent walks downhill using the slope.

Update rule: **θ := θ − α · ∂J/∂θ**, where α is the learning rate.

- α too large → overshoot/diverge.
- α too small → very slow convergence.
- Repeat until J stops decreasing (or a fixed number of iterations).

Worked mini-example: minimise J(θ) = (θ − 3)². Then dJ/dθ = 2(θ − 3).
Start θ = 0, α = 0.1: θ₁ = 0 − 0.1(−6) = 0.6; θ₂ = 0.6 − 0.1(−4.8) = 1.08;
θ₃ = 1.464 … converging to 3. Variants: batch (all data per step), stochastic
(one row per step), mini-batch.

### Q. Eigen values and eigen vectors for A = [[2, 1], [1, 2]] (8)

Characteristic equation: det(A − λI) = 0
→ (2 − λ)(2 − λ) − 1 = 0 → λ² − 4λ + 3 = 0 → (λ − 3)(λ − 1) = 0
→ **λ₁ = 3, λ₂ = 1**.

For λ = 3: (A − 3I)v = 0 → [−1, 1; 1, −1]·[x, y] = 0 → −x + y = 0 → y = x
→ **v₁ = [1, 1]**.
For λ = 1: (A − I)v = 0 → [1, 1; 1, 1]·[x, y] = 0 → x + y = 0 → y = −x
→ **v₂ = [1, −1]**.

Unit vectors: v₁ = (1/√2)[1, 1], v₂ = (1/√2)[1, −1]. Check: A·[1,1]ᵀ = [3,3]ᵀ = 3·[1,1]ᵀ ✓.
Since A is symmetric, the eigen vectors are orthogonal. Note: SVD generalises
this to non-square matrices — A = UΣVᵀ, singular values = √eigenvalues of AᵀA.

### Q. Vector operations, distance, dot product, normalisation (8)

For a = [a₁…aₙ], b = [b₁…bₙ]:

- Magnitude (L2 norm): ‖a‖ = √(Σaᵢ²). For a = [1,2,3]: ‖a‖ = √14 ≈ 3.742.
- Dot product: a·b = Σaᵢbᵢ. For b = [4,6,3]: a·b = 4 + 12 + 9 = 25.
- Euclidean distance: d = ‖a − b‖ = √(Σ(aᵢ − bᵢ)²) = √((1−4)² + (2−6)² + (3−3)²)
  = √(9 + 16 + 0) = **5**.
- Manhattan distance: Σ|aᵢ − bᵢ| = 3 + 4 + 0 = 7.
- Cosine similarity: (a·b)/(‖a‖‖b‖). ‖b‖ = √(16+36+9) = √61 ≈ 7.810
  → 25/(3.742 × 7.810) ≈ 0.855.
- Normalisation: â = a/‖a‖ = [0.267, 0.535, 0.802]. Min-max scaling:
  x' = (x − min)/(max − min).

Why it matters: distances are what KNN and K-means actually compute; dot products
drive regression and neural nets; normalisation stops large-scale features from
dominating.

### Q. Types of correlation with examples (8)

- **Positive** — r > 0: height and weight; study hours and marks.
- **Negative** — r < 0: car age and resale price; exercise and resting heart rate.
- **Zero / none** — r ≈ 0: shoe size and IQ.
- **Linear vs non-linear** — a perfect U-shape can give r = 0 while being fully
  dependent; always plot.
- **Pearson** r measures linear association; **Spearman** measures monotonic
  association using ranks (robust to outliers and non-linearity).

Formula: r = Σ(xᵢ − x̄)(yᵢ − ȳ) / √[Σ(xᵢ − x̄)² · Σ(yᵢ − ȳ)²].

### Q. Probability / Bayes worked example

Box: 3 red, 2 blue, draw two **without replacement**.
P(both red) = (3/5)(2/4) = 6/20 = 0.3.
P(second red) = 0.3 + (2/5)(3/4) = 0.3 + 0.3 = 0.6 (law of total probability).
P(first red | second red) = P(both red)/P(second red) = 0.3/0.6 = 0.5 (Bayes).

---

# UNIT II — Descriptive statistics, EDA, inference

## A. Part A answers

**1. Mean, Median, Mode formulas.**
Mean x̄ = (1/n)Σxᵢ. Median = middle value of the sorted data (average of the two
middle values if n is even). Mode = the value with the highest frequency.

**2. Range, Variance, Standard Deviation.**
Range = max − min. Sample variance s² = Σ(xᵢ − x̄)²/(n − 1). Standard deviation
s = √s². (Population versions divide by n.)

**3. Squared and cubed deviations.**
Squared deviation (xᵢ − x̄)² measures spread and is always ≥ 0; its average is
variance. Cubed deviation (xᵢ − x̄)³ keeps its sign, so positive values cancel
negative ones — its average m₃ drives **skewness**. Example with x̄ = 5:
x = 8 gives +27, x = 2 gives −27.

**4. Covariance from sample data.**
cov(x, y) = Σ(xᵢ − x̄)(yᵢ − ȳ)/(n − 1). Positive → move together, negative →
opposite, ~0 → no linear relation. It is scale-dependent, hence correlation.

**5. Steps to compute a correlation line.**
Plot scatter → compute r → slope b = r·(s_y/s_x) → intercept a = ȳ − b·x̄ →
line ŷ = a + b·x → check residuals.

**6. Skewness vs Kurtosis.**
Skewness measures **asymmetry** (tail on one side): right-skewed means mean >
median. Kurtosis measures **tail heaviness / peakedness**: leptokurtic (high peak,
fat tails), platykurtic (flat), mesokurtic (normal, excess kurtosis = 0).

**7. Mean–median relation in skewed data.**
Symmetric: mean ≈ median. Right/positively skewed: mean > median > mode
(pulled by the long right tail). Left/negatively skewed: mean < median < mode.
Rule of thumb: mode ≈ 3·median − 2·mean.

**8. SD vs Variance usefulness.**
Variance is in squared units, mathematically convenient (adds, splits into
components) but hard to interpret. SD is in the original units, so it is what you
report ("marks vary by ±8"). Use variance for algebra, SD for communication.

**9. Normal distribution in real-world modelling.**
Bell-shaped, symmetric, mean = median = mode, 68–95–99.7% within 1–2–3 SD.
Used for measurement error, heights, IQ scores, quality control limits, and as the
assumption behind t-tests and confidence intervals.

**10. A dataset that is Gaussian, and why.**
Heights of 1000 adult men: mean 170 cm, SD 6 cm. Most cluster near the mean,
symmetric, tails thin out — matches the 68–95–99.7 rule (≈68% between 164 and
176). Sums/averages of many independent small effects tend to be normal
(central limit theorem).

## B. Part B model answers

### Q. Data preparation in full (8)

1. **Data collection / loading** — `read.csv`, DB query.
2. **Profiling** — `str()`, `summary()`, `dim()`, `head()`.
3. **Missing values** — detect `is.na()`, `colSums(is.na(df))`; options: drop rows
   (`na.omit`), drop columns, impute mean/median/mode, or model-based imputation.
4. **Outliers** — IQR rule: below Q1 − 1.5·IQR or above Q3 + 1.5·IQR; boxplot;
   z-score |z| > 3. Handle by removing, capping (winsorising) or transforming.
5. **Duplicates** — `duplicated()`, `df[!duplicated(df), ]`.
6. **Transformation** — log/sqrt for skewed data, scaling (`scale`), normalisation,
   type conversion (`as.factor`, `as.numeric`).
7. **Feature engineering** — new ratios, date parts, binning, one-hot encoding,
   interaction terms.
8. **Split and document** — train/test split, record every step so it is
   reproducible.

Part (b): data 12, 15, 18, 20, 22, 25, 30 → n = 7, sum = 142, **mean = 20.29**.
Sorted already; median = 4th value = **20**. All values appear once →
**no mode** (or say "all values are modes"). Note mean > median → mild right skew.

### Q. EDA in detail + summarisation (8)

EDA = systematically exploring data before modelling, using summary statistics
and plots, to understand structure, spot problems and form hypotheses.

Central tendency — mean (symmetric numeric data), median (skewed data or with
outliers; income, house prices), mode (categorical data; most-sold size).

Dispersion — range (quick, crude), IQR (robust spread; report with median),
variance/SD (standard spread for symmetric data), coefficient of variation
(SD/mean, compares spread across different units).

Shape — skewness, kurtosis, histogram.

Relationships — scatter plots, correlation matrix, `pairs()`, cross-tabs for
categorical variables.

Code: `summary(df)`, `str(df)`, `hist(df$x)`, `boxplot(df$x)`, `pairs(df)`,
`cor(df)`, `table(df$cat)`.

### Q. Hypothesis testing in full (8)

**(a)** H₀ = null hypothesis (no effect / no difference, the default).
H₁ = alternative (what you want to show). Type I error α: rejecting H₀ when it is
true (false alarm, "producer's risk"). Type II error β: failing to reject a false
H₀ (missed detection); power = 1 − β.

**(b) Confidence intervals.** A 95% CI for the mean is x̄ ± t·(s/√n). If the CI
for a difference excludes 0, reject H₀. CI is better than a bare p-value because
it also shows the size of the effect.

**(c) p-values.** p = probability of data at least as extreme as observed, if H₀
were true. Reject H₀ if p < α (usually 0.05).

**A/B test example.** Old page converts 100/1000 = 10%; new page 130/1000 = 13%.
Pooled p̂ = 0.115, SE = √(0.115 × 0.885 × 2/1000) = 0.01427, z = 0.03/0.01427 =
**2.10**, so **p ≈ 0.036 < 0.05** → reject H₀, the new page is better. The 95% CI
for the lift is 0.03 ± 1.96 × 0.01425 = **0.2% to 5.8%**. Decision: ship it, but
confirm the sample was random and the run long enough.

### Q. Worked numbers on x = [2, 3, 5, 7, 12]

n = 5, Σx = 29, **mean = 5.8**. Sorted; median = **5**. No repeated value → no mode.

Deviations: −3.8, −2.8, −0.8, 1.2, 6.2.
Σ(x − x̄)² = 14.44 + 7.84 + 0.64 + 1.44 + 38.44 = **62.8**.
Sample variance s² = 62.8/4 = **15.7**; s = **3.962**.
Population variance 62.8/5 = 12.56.

**Skewness.** m₂ = 62.8/5 = 12.56. m₃ = Σ(x − x̄)³ /5 =
(−54.872 − 21.952 − 0.512 + 1.728 + 238.328)/5 = 162.72/5 = 32.544.
Skewness = m₃/m₂^{3/2} = 32.544/44.513 = **+0.731 → positively (right) skewed**,
consistent with mean 5.8 > median 5.

**Kurtosis.** m₄ = (−3.8)⁴ + (−2.8)⁴ + (−0.8)⁴ + (1.2)⁴ + (6.2)⁴
= 208.51 + 61.47 + 0.41 + 2.07 + 1477.63 = 1750.10; m₄/5 = 350.02.
Kurtosis = m₄/m₂² = 350.02/157.75 = **2.22**; excess = 2.22 − 3 = **−0.78 →
platykurtic** (flatter than normal, lighter tails).

**Covariance and correlation.** Take y = [4, 5, 9, 10, 20], ȳ = 9.6.
Σ(x − x̄)(y − ȳ) = 21.28 + 12.88 + 0.48 + 0.48 + 64.48 = 99.6
→ cov = 99.6/4 = **24.9**. Σ(y − ȳ)² = 161.2 → s_y² = 40.3, s_y = 6.348.
r = 24.9/(3.962 × 6.348) = **0.99** → very strong positive linear relation.

R one-liners: `mean(x)`, `median(x)`, `var(x)`, `sd(x)`, `cov(x, y)`, `cor(x, y)`,
`IQR(x)`, `summary(x)`. Skew/kurtosis need `library(e1071)`:
`skewness(x)`, `kurtosis(x)`.

### Q. Data cleaning code (8)

```r
df <- read.csv("data.csv", stringsAsFactors = FALSE)
str(df); summary(df)                  # profile
colSums(is.na(df))                    # count missing per column
df <- na.omit(df)                     # remove rows with NA
df$age[is.na(df$age)] <- median(df$age, na.rm = TRUE)   # replace
df <- df[!duplicated(df), ]           # remove duplicates
names(df)[names(df) == "old"] <- "new"                  # rename
df$salary[df$salary < 0] <- NA        # impossible values
q <- quantile(df$salary, c(.25, .75), na.rm = TRUE)
iqr <- q[2] - q[1]
df <- subset(df, salary > q[1] - 1.5*iqr & salary < q[2] + 1.5*iqr)  # outliers
df$salary <- as.numeric(df$salary)    # type fix
```

---

# UNIT III — R programming

## A. Part A answers

**1. Variable types, operators, data types, R objects.**
Data types: numeric, integer, character, logical, complex, raw. Operators:
arithmetic `+ - * / ^ %% %/%`, relational `== != < > <= >=`, logical `& | !`,
assignment `<-`, special `%in%`, `%*%` (matrix multiply). R objects: vector, list,
matrix, array, factor, data frame.

**2. Vector operations on (10, 20, 30, 40).**
`v <- c(10,20,30,40)`; `v + 5` → 15 25 35 45; `v * 2`; `v[2]` → 20;
`v[c(1,3)]`; `sum(v)` = 100; `length(v)` = 4; `v > 20` → FALSE FALSE TRUE TRUE.

**3. Steps to install R.**
Download from CRAN → choose the build for your OS → run the installer →
accept defaults → finish → open RGui/RStudio → verify with
`R.version.string`. Install a package with
`install.packages("ggplot2")`, load with `library(ggplot2)`.

**4. Matrix creation and operations.**
`m <- matrix(1:6, nrow = 2, byrow = TRUE)`; `t(m)` transpose;
`m %*% t(m)` multiplication (`*` is element-wise); `solve(m2)` inverse.

**5. How to create a vector in R.**
`c()`: `x <- c(1, 2, 3)`; sequences `1:10`, `seq(0, 1, by = 0.1)`;
repetition `rep(5, 3)`; named `c(a = 1, b = 2)`.

**6. Basic statistical measures.**
`mean(x)`, `median(x)`, mode via `names(sort(table(x), decreasing = TRUE))[1]`,
`sd(x)`, `IQR(x)`, `summary(x)`.

**7. Mathematical functions.**
`sqrt(16)`=4, `abs(-7)`=7, `log(exp(1))`=1, `log10(100)`=2, `exp(1)`≈2.718,
`sin(pi/2)`=1, `cos(0)`=1, `tan(pi/4)`=1. Also `round`, `ceiling`, `floor`.

**8. Descriptive statistics on a dataset.**
`summary(mtcars)`, `mean(mtcars$mpg)`, `sd(mtcars$mpg)`, `table(mtcars$cyl)`.
Interpretation: mpg averages ≈20.1 with SD ≈6.0, so most cars fall 14–26 mpg;
cyl is most commonly 8.

**9. Check class of a variable.**
`class(x)` returns "numeric"/"character"/"data.frame"; `typeof(x)` gives the
internal storage type; `is.numeric(x)` etc. return logicals.

**10. Display structure of an object.**
`str(x)` — shows type, dimensions and the first few values of each element.

## B. Part B model answers

### Q. R objects, three types, with examples (8)

An R object is any entity R stores in memory and names with `<-`. Everything in
R is an object, and R is **case-sensitive**.

- **Vector** — 1-D collection of the same type.
  `v <- c(10, 20, 30)`; `class(v)` → "numeric".
- **List** — ordered collection that can mix types.
  `l <- list(name = "Ram", marks = c(80, 90), pass = TRUE)`; access `l$name`
  or `l[["marks"]]`; `l[2]` returns a *list*, `l[[2]]` returns the *content*.
- **Matrix** — 2-D, single type. `m <- matrix(1:6, nrow = 2, byrow = TRUE)`.
- **Array** — n-D. `a <- array(1:12, dim = c(3, 2, 2))`.
- **Factor** — categorical variable stored as integer codes with labels.
  `f <- factor(c("low","high","low"))`.
- **Data frame** — table of columns that may have different types; the workhorse
  of data analysis. `df <- data.frame(id = 1:3, name = c("A","B","C"))`.

**List operations (needed for LAQ 2):**
```r
l <- list(a = 1:3, b = "text", c = TRUE)
l$a                  # index by name
l[[2]]               # content of second element
l[1]                 # sub-list
length(l); str(l)
l$d <- 4:6           # add / update
l$b <- NULL          # remove
l2 <- c(l, list(e = 5))       # concatenate
rep(list(1), 3)               # repeat
mod <- modifyList(l, list(a = 9:11))   # merge / update
```

### Q. Arrays in R (8)

**(a)** An array is a multi-dimensional, **homogeneous** data structure created
with `array(data, dim = c(...))`. Purpose: to hold data indexed by 2, 3 or more
dimensions (e.g. subjects × variables × time).

**(b)**
```r
a <- array(1:18, dim = c(3, 3, 2))
dim(a)              # 3 3 2
a[1, , 1]           # first row of first slice
a[, , 2]            # second slice
apply(a, c(1, 2), sum)     # sums across slices
a * 2; a + 10
```

**(c) Indexing.** `a[i, j, k]` — one index per dimension; a blank index means
"all". `a[, , 1]` = whole first slice; `a[1, ]` = first row of a matrix;
`dimnames(a) <- list(c("r1","r2","r3"), c("c1","c2","c3"), c("S1","S2"))` lets
you index by name. Logical indexing `a[a > 10]` and `drop = FALSE` to keep the
structure are also valid.

### Q. Matrices in R (8)

**(a)** A matrix is a 2-D, homogeneous array created with
`matrix(data, nrow, ncol, byrow)`. It has `nrow`, `ncol`, `dim`, `dimnames`;
the type is checked with `is.matrix()`. R stores it **column-wise** by default,
which is why `byrow = TRUE` matters.

**(b)**
```r
A <- matrix(c(1,2,3,4), nrow = 2, byrow = TRUE)
B <- matrix(c(5,6,7,8), nrow = 2, byrow = TRUE)
A + B                 # addition
A * B                 # element-wise
A %*% B               # matrix multiplication
t(A)                  # transpose
solve(A)              # inverse
det(A)                # determinant
diag(A)               # diagonal
```

**(c) Real-life uses.** Covariance/correlation matrices in statistics; rotation
and transformation of coordinates in graphics and robotics; design matrices in
regression (`XᵀX`); transition matrices in Markov chains / page ranking;
distance matrices in clustering.

### Q. Visualisation suite in R (8) — memorise this block

```r
# Histogram
hist(mtcars$mpg, breaks = 10, col = "skyblue", main = "MPG distribution",
     xlab = "mpg")

# Box plot
boxplot(mpg ~ cyl, data = mtcars, col = "orange", main = "MPG by cylinder")

# Bar plot
counts <- table(mtcars$cyl)
barplot(counts, col = "green", main = "Cylinder counts", xlab = "cyl")

# Pie chart
pie(counts, labels = names(counts), main = "Cylinder share")

# Stem and leaf
stem(mtcars$mpg)

# Strip chart
stripchart(mtcars$mpg ~ mtcars$cyl, vertical = TRUE, method = "jitter",
           pch = 19)

# Frequency polygon
h <- hist(mtcars$mpg, plot = FALSE)
plot(h$mids, h$counts, type = "l", lwd = 2, xlab = "mpg", ylab = "Frequency")

# Scatter + regression line (bonus)
plot(mtcars$wt, mtcars$mpg, pch = 19)
abline(lm(mpg ~ wt, data = mtcars), col = "red")
```

### Q. Data frame manipulation (8)

```r
df <- data.frame(id = 1:4, name = c("A","B","C","D"),
                 marks = c(45, 67, 89, 52), city = c("Hyd","Del","Hyd","Pune"))
df$marks                # column
df[, "marks"]           # column by name
df[2, ]                 # row
df[df$marks > 60, ]     # filter
df[order(df$marks), ]   # sort ascending
df[order(-df$marks), ]  # descending
df$grade <- ifelse(df$marks >= 60, "Pass", "Fail")   # add
df$city <- NULL         # remove column
df2 <- rbind(df, data.frame(id = 5, name = "E", marks = 75, city = "Hyd"))
df$marks[df$id == 1] <- 50                          # update
subset(df, city == "Hyd" & marks > 60)
```

### Q. Univariate analysis on mtcars + file formats (8)

Univariate = one variable at a time:
```r
data(mtcars)
str(mtcars); summary(mtcars$mpg)
mean(mtcars$mpg); median(mtcars$mpg); sd(mtcars$mpg); range(mtcars$mpg)
hist(mtcars$mpg); boxplot(mtcars$mpg); stem(mtcars$mpg)
table(mtcars$cyl); prop.table(table(mtcars$cyl))
```
Expect: mean ≈ 20.1, median ≈ 19.2, SD ≈ 6.0, range 10.4–33.9; slightly
right-skewed; 8-cylinder cars dominate (14 of 32).

File formats: **CSV** (`read.csv`/`write.csv`) — plain text, portable, good for
sharing, no types. **Excel** (`readxl::read_excel`) — business-friendly, messy.
**TSV** — tab separated, same idea as CSV. **RDS** (`saveRDS`/`readRDS`) — native
single object, compressed, keeps types; best for R-only pipelines. **RData**
(`save`/`load`) — multiple objects. **JSON** (`jsonlite::fromJSON`) — nested,
web APIs. **Databases** (DBI/RMySQL) — large, live data.

### Q. Control structures and functions (8)

```r
# if-else
if (x > 0) { print("positive") } else if (x == 0) { print("zero") } else { print("negative") }

# for
for (i in 1:5) print(i^2)

# while
i <- 1; while (i <= 5) { print(i); i <- i + 1 }

# repeat + break
i <- 1; repeat { if (i > 5) break; print(i); i <- i + 1 }

# function
sq <- function(x) { x^2 }
sq(4)          # 16

# apply family
apply(mtcars[, 1:4], 2, mean)     # column means
sapply(1:5, function(x) x^2)      # returns vector
lapply(mtcars[, 1:4], mean)       # returns list
```

### Q. Install R and RStudio, describe the interface (8)

1. Go to **cran.r-project.org** → Download R for your OS → run installer →
   default options → finish.
2. Go to **posit.co/download/rstudio-desktop** → download the free Desktop
   version → install → launch; RStudio finds R automatically.
3. Verify: `R.version.string` in the console; `install.packages("tidyverse")`.

RStudio panes: **Source/editor** (write and save scripts), **Console** (run
commands immediately), **Environment/History** (objects in memory, command
history), **Files/Plots/Packages/Help** (browse files, view graphs, install
packages, read documentation). Console prompt `>` means ready; `+` means
incomplete command — press Esc to cancel.

---

# UNIT IV — Predictive modelling (regression)

## A. Part A answers

**1. Define linear regression.**
A supervised technique that models a continuous target as a linear combination
of input variables, to predict values and quantify each feature's effect.

**2. Simple vs multiple.**
Simple: one predictor, y = β₀ + β₁x + ε. Multiple: two or more predictors,
y = β₀ + β₁x₁ + … + βₖxₖ + ε. Multiple also lets you hold other variables
constant while reading one coefficient.

**3. Simple linear regression formula.**
ŷ = β₀ + β₁x, with β₁ = Σ(x − x̄)(y − ȳ)/Σ(x − x̄)² and β₀ = ȳ − β₁x̄.

**4. Slope and intercept meaning.**
Slope β₁: change in y for a one-unit increase in x. Intercept β₀: predicted y
when x = 0 — often not meaningful if x = 0 is outside the data range.

**5. Interpreting multiple regression coefficients.**
Each βᵢ is the expected change in y for a one-unit change in xᵢ **holding all
other predictors fixed**. Sign gives direction, magnitude gives effect size
(depends on units), p-value says whether it is distinguishable from zero.

**6. Logistic regression purpose + example.**
Used for **binary** outcomes: it models the probability of belonging to a class.
Example: predicting whether a loan applicant defaults (yes/no) from income,
credit score and existing debt.

**7. Logistic regression equation.**
p = 1/(1 + e^−(β₀ + β₁x₁ + … + βₖxₖ)); equivalently
log(p/(1 − p)) = β₀ + Σβᵢxᵢ. p = probability of the event, p/(1 − p) = odds,
left side = log-odds (logit). Coefficients are changes in log-odds; e^β is the
odds ratio.

**8. Two regression evaluation metrics.**
R² = 1 − SS_res/SS_tot (share of variance explained); RMSE = √(mean squared
error), in target units, punishes big errors. Also MAE and adjusted R².

**9. R² vs adjusted R².**
R² always rises when you add a predictor, even a useless one. Adjusted R²
penalises for the number of predictors:
1 − (1 − R²)(n − 1)/(n − k − 1). Use adjusted R² to compare models with
different numbers of predictors.

**10. (extra) What is overfitting?**
The model memorises training noise: excellent training error, poor test error.
Fixed with more data, cross-validation, regularisation (ridge/lasso), simpler
models.

## B. Part B model answers

### Q. Simple linear regression, assumptions, example (8)

Model ŷ = β₀ + β₁x + ε. Fit by **ordinary least squares** — choose β to minimise
Σ(yᵢ − ŷᵢ)².

Assumptions (**LINE**):
- **L**inearity — the relationship is linear in the parameters.
- **I**ndependence of errors — no autocorrelation.
- **N**ormality of errors — residuals ≈ normal (needed for tests/CIs).
- **E**qual variance (homoscedasticity) of errors.
Plus: no serious measurement error, and no extreme leverage points.

```r
model <- lm(mpg ~ wt, data = mtcars)
summary(model)
# Coefficients:
# (Intercept)  37.285       wt  -5.344
# Interpretation: each extra 1000 lb cuts mileage by about 5.34 mpg.
# R-squared ≈ 0.753
```
Show `plot(model)` diagnostics in words: residuals-vs-fitted (look for a
pattern), normal Q-Q (points near the line), scale-location (equal spread),
residuals-vs-leverage (influential points).

### Q. Multiple linear regression (8)

ŷ = β₀ + β₁x₁ + β₂x₂ + … . Used when an outcome depends on several factors — for
example predicting house price from area, bedrooms, location and age; or salary
from experience, education and department.

```r
fit <- lm(mpg ~ wt + hp + cyl, data = mtcars)
summary(fit)              # coefficients, p-values, R², adj R², F-statistic
confint(fit)              # 95% CIs
```
Read the output in four steps: (1) overall F-test p-value — is the model useful
at all; (2) adjusted R² — how much variance it explains; (3) each coefficient's
estimate and p-value; (4) residual diagnostics. Multicollinearity check:
`car::vif(fit)` — VIF > 10 is a problem.

### Q. Linear vs logistic regression (8)

| | Linear | Logistic |
|---|---|---|
| Target | continuous | binary (0/1) |
| Output | any real value | probability 0–1 |
| Link | identity | logit |
| Fitted by | OLS (minimise SSE) | maximum likelihood |
| Evaluation | R², RMSE, MAE | accuracy, precision, recall, AUC |
| Example | predict mpg from weight | predict default from income |

Why not linear for a binary target: predictions escape [0,1], and the
constant-variance assumption fails. Logistic maps the linear combination through
the sigmoid, giving valid probabilities.

### Q. Logistic regression in R, simulation, interpret output (8)

```r
set.seed(123)
n <- 200
x <- rnorm(n)
lin <- -1 + 2*x
p <- 1/(1 + exp(-lin))
y <- rbinom(n, 1, p)
d <- data.frame(x = x, y = y)

m <- glm(y ~ x, data = d, family = binomial)
summary(m)
exp(coef(m))                          # odds ratios
prob <- predict(m, type = "response") # probabilities
pred <- ifelse(prob > 0.5, 1, 0)
table(Predicted = pred, Actual = d$y)
mean(pred == d$y)                     # accuracy
```
Interpretation: intercept −1 → baseline log-odds; slope ≈ 2 → each unit of x
raises log-odds by 2, i.e. multiplies odds by e² ≈ 7.4. Null deviance vs
residual deviance shows how much the predictor improved the fit; AIC compares
models.

### Q. Model evaluation: R², RMSE, MAE (8)

```r
pred <- predict(model, mtcars)
actual <- mtcars$mpg
r2   <- 1 - sum((actual - pred)^2)/sum((actual - mean(actual))^2)
rmse <- sqrt(mean((actual - pred)^2))
mae  <- mean(abs(actual - pred))
```
- R²: fraction of variance explained, 0–1, higher better; can go negative on
  test data if the model is worse than predicting the mean.
- RMSE: same units as y, squares the error → sensitive to large misses.
- MAE: average absolute error, robust, easy to explain to a business user.
Always report these on a **held-out** set, never on training data.

### Q. Predicting new values / simulation to validate (8)

```r
train <- mtcars[1:24, ]; test <- mtcars[25:32, ]
m <- lm(mpg ~ wt + hp, data = train)
newd <- data.frame(wt = c(2.5, 3.5), hp = c(110, 180))
predict(m, newdata = newd)                     # point predictions
predict(m, newdata = newd, interval = "confidence")   # CI of the mean
predict(m, newdata = newd, interval = "prediction")   # CI of a single car
rmse <- sqrt(mean((test$mpg - predict(m, test))^2))
```
Simulation validation: generate data from a known model
(`y <- 3 + 2*x + rnorm(n, 0, 1)`), fit, and check that the recovered
coefficients are close to 3 and 2. Repeat many times to see the sampling
distribution — this verifies the method itself, not just one dataset.

### Q. Stepwise regression (8)

Automatic selection of predictors by adding or removing variables according to a
criterion (AIC):

```r
full <- lm(mpg ~ ., data = mtcars)
step(full, direction = "both")      # AIC-based stepwise
step(full, direction = "backward")
step(lm(mpg ~ 1, data = mtcars), scope = ~ ., direction = "forward")
```
Forward: start empty, add the best variable each step. Backward: start with all,
drop the least useful. Both: alternate. Importance: it produces a simpler,
interpretable, less overfit model — but it can overfit the sample, ignores
domain knowledge, and gives unstable selections with correlated predictors.

### Q. Overfitting (8)

Symptoms: training R² near 1, test error much worse; coefficients unstable.
Causes: too many parameters vs observations, noise treated as signal, leaking
test data into training.
Fixes: more data; k-fold cross-validation; simpler models; regularisation
(ridge = L2 shrinks coefficients, lasso = L1 also selects);
`trainControl`/`cv.glmnet`; hold-out validation.
Diagnostic: compare training vs test RMSE; learning curves.

---

# UNIT V — Classification, clustering, time series, databases

## A. Part A answers

**1. Define classification.**
A supervised learning task that assigns inputs to one of a set of **discrete,
known** classes, learned from labelled examples (spam/not-spam, disease/no
disease).

**2. Performance measures for classification.**
Accuracy, precision, recall (sensitivity), specificity, F1-score, confusion
matrix, ROC curve and AUC. For imbalanced data, prefer precision/recall/F1 over
accuracy.

**3. Define KNN.**
A lazy, instance-based classifier: to classify a new point, find its k nearest
training points (usually Euclidean distance) and take the majority class
(mean for regression). No training phase; k odd avoids ties; features must be
scaled.

**4. Time series analysis.**
Analysis of data recorded in time order, to describe trend, seasonality and
cyclical/irregular components, and to forecast future values. Methods: moving
average, decomposition, exponential smoothing (Holt-Winters), ARIMA.

**5. Social Network Analysis.**
Study of social structures as graphs — nodes (people) and edges (relationships).
Measures: degree (connections), betweenness (bridge position), closeness
(reach), clustering coefficient (how cliquish), community detection. Used for
influencer finding, fraud rings, recommendation.

**6. What is logistic regression?** (repeat of Unit IV — same answer.)
A binary classification model that estimates class probability via the sigmoid of
a linear combination: p = 1/(1 + e^−z), z = β₀ + Σβᵢxᵢ.

**7. Define clustering.**
An **unsupervised** task that groups objects so that items in a group (cluster)
are more similar to each other than to items in other groups, without labels.

**8. K-Means briefly.**
Choose k; place k centroids (often random points); assign each point to the
nearest centroid; recompute each centroid as the mean of its points; repeat until
assignments stop changing. Minimises within-cluster sum of squares.

**9. Types of correlation used in classification evaluation.**
Correlation between predicted and actual labels (Matthews correlation
coefficient, a balanced measure for binary tasks), point-biserial correlation
between a binary and a continuous variable, and feature–target correlation used
for feature selection.

**10. Purpose of reading data from MySQL in R.**
To analyse live, large, centrally maintained operational data without exporting
CSV files — data stays consistent, is filtered with SQL before loading, and can
be written back. Uses the `RMySQL`/`RMariaDB` package.

## B. Part B model answers

### Q. Classification performance measures + confusion matrix in R (8)

Confusion matrix for binary:

- TP: predicted 1, actual 1
- FP: predicted 1, actual 0 (Type I)
- FN: predicted 0, actual 1 (Type II)
- TN: predicted 0, actual 0

Formulas:
- Accuracy = (TP + TN)/(TP + TN + FP + FN)
- Precision = TP/(TP + FP) — of those flagged, how many were right
- Recall/Sensitivity = TP/(TP + FN) — of the real positives, how many were
  caught
- Specificity = TN/(TN + FP)
- F1 = 2·(P·R)/(P + R)

Worked example: TP = 40, FP = 10, FN = 5, TN = 45.
Accuracy = 85/100 = 0.85. Precision = 40/50 = 0.80. Recall = 40/45 = 0.889.
F1 = 2(0.8×0.889)/(0.8+0.889) = 0.842.

```r
cm <- table(Predicted = pred, Actual = actual)
cm
accuracy  <- sum(diag(cm))/sum(cm)
precision <- cm["1","1"]/sum(cm["1",])
recall    <- cm["1","1"]/sum(cm[,"1"])
f1        <- 2*precision*recall/(precision + recall)

library(caret)
confusionMatrix(factor(pred), factor(actual))   # everything at once

library(pROC)                                   # ROC + AUC
roc_obj <- roc(actual, prob)
auc(roc_obj); plot(roc_obj)
```
Trade-off line: lowering the threshold raises recall and lowers precision —
choose by cost of a miss vs cost of a false alarm.

### Q. KNN algorithm and implementation (8)

Algorithm: (1) choose k; (2) compute the distance from the query point to every
training point; (3) take the k closest; (4) majority vote (or mean); (5) assign
that class.

```r
library(class)
data(iris)
set.seed(123)
idx   <- sample(1:nrow(iris), 0.7*nrow(iris))
train <- iris[idx, ]; test <- iris[-idx, ]

tr_x <- scale(train[, 1:4])
te_x <- scale(test[, 1:4],
              center = attr(tr_x, "scaled:center"),
              scale  = attr(tr_x, "scaled:scale"))

pred <- knn(train = tr_x, test = te_x, cl = train$Species, k = 3)
table(Predicted = pred, Actual = test$Species)
mean(pred == test$Species)
```
Points to state: scaling is mandatory (otherwise the largest-range feature
dominates); small k = noisy/overfit, large k = over-smoothed; KNN is slow at
prediction and degrades in high dimensions (curse of dimensionality).

### Q. K-Means clustering with R implementation (8)

Algorithm: (1) pick k; (2) initialise k centroids; (3) assign each point to the
nearest centroid; (4) recompute centroids as cluster means; (5) repeat steps 3–4
until membership is stable; (6) report clusters and WCSS.

```r
df <- iris[, 1:4]
set.seed(123)

wss <- sapply(1:10, function(k) kmeans(df, k, nstart = 25)$tot.withinss)
plot(1:10, wss, type = "b", xlab = "k", ylab = "Within-cluster SS")  # elbow

km <- kmeans(df, centers = 3, nstart = 25)
km$centers; km$size; km$cluster
table(km$cluster, iris$Species)

plot(df$Sepal.Length, df$Petal.Length, col = km$cluster, pch = 19)
points(km$centers[, 1], km$centers[, 2], pch = 4, cex = 2, lwd = 2)
```
Choose k by the elbow in WCSS or silhouette width; `nstart` restarts avoid bad
local minima. Weakness: you must pick k, sensitive to outliers and initial
centroids, assumes spherical clusters.

### Q. K-Means vs hierarchical clustering (8)

| | K-Means | Hierarchical |
|---|---|---|
| Type | partitional | agglomerative (tree/dendrogram) |
| k | fixed in advance | choose after seeing the tree |
| Output | flat clusters | dendrogram, cut at any level |
| Speed | fast, O(n·k·i) | slow, O(n²) or worse |
| Determinism | random start | deterministic |
| Assumes | spherical, similar size | any distance metric |
| Best for | large data | small data, unknown k |

```r
hc <- hclust(dist(scale(iris[, 1:4])), method = "ward.D2")
plot(hc)
rect.hclust(hc, k = 3, border = "red")
cutree(hc, k = 3)
```

### Q. Time series analysis in R (8)

Components: **trend** (long-term direction), **seasonality** (fixed period
pattern), **cyclical** (longer irregular swings), **irregular** (noise).

```r
library(forecast)
tsd <- ts(AirPassengers, start = c(1949, 1), frequency = 12)
plot(tsd)

dec <- decompose(tsd)          # additive by default
plot(dec)                      # trend, seasonal, random panels

fit <- HoltWinters(tsd)        # exponential smoothing with seasonality
plot(fit)
fc <- forecast(fit, h = 12); plot(fc)

ar  <- auto.arima(tsd)         # ARIMA(p,d,q)
summary(ar); checkresiduals(ar)
plot(forecast(ar, h = 12))

acf(tsd)                       # autocorrelation
ma  <- filter(tsd, rep(1/12, 12), sides = 2)   # 12-month moving average
```
Read the output: AirPassengers shows a clear upward trend plus a summer peak —
decomposition separates them; forecast the seasonal component 12 months ahead.
Multiplicative version: `decompose(tsd, type = "multiplicative")`.

### Q. Social network analysis in R (8)

```r
library(igraph)
g <- graph_from_literal(A - B, A - C, B - C, C - D, D - E)
plot(g, vertex.color = "lightblue", vertex.size = 30)

degree(g)            # number of connections
degree(g, mode = "in")     # for directed graphs
betweenness(g)       # how often a node lies on shortest paths
closeness(g)         # how close to all others
transitivity(g)      # clustering coefficient (triangle density)
components(g)$no    # number of connected components
commun <- cluster_fast_greedy(g); membership(commun)
```
Interpretation: high degree = popular/local hub; high betweenness = broker or
bridge (critical for information flow); high clustering coefficient = tight
clique. Applications: influence campaigns, community detection, fraud rings.

### Q. Read MySQL data in R (8)

```r
install.packages("RMySQL")
library(RMySQL)

con <- dbConnect(MySQL(),
                 user = "root", password = "pass",
                 dbname = "college", host = "localhost", port = 3306)

dbListTables(con)                       # tables in the schema
dbListFields(con, "students")            # columns
res  <- dbSendQuery(con, "SELECT dept, AVG(marks) FROM students GROUP BY dept")
df   <- fetch(res, n = -1); dbClearResult(res)
df <- dbGetQuery(con, "SELECT * FROM students WHERE marks > 60")

dbWriteTable(con, "top_students", df, overwrite = TRUE)  # write back
dbDisconnect(con)
```
Why it matters: query-side filtering means you never load a million rows into
RAM, the data is always current, and R can join SQL results locally.

### Q. Read MongoDB data in R (8)

```r
install.packages("mongolite")
library(mongolite)

m <- mongo(collection = "students", db = "college",
           url = "mongodb://localhost:27017")

m$insert(data.frame(name = c("A", "B"), marks = c(80, 90)))
m$count()
df  <- m$find('{}')                               # all documents
df2 <- m$find('{"marks": {"$gt": 60}}')           # filtered query
df3 <- m$find(fields = '{"_id": 0, "name": 1}')   # projection
m$update('{"name": "A"}', '{"$set": {"marks": 85}}')
m$remove('{"name": "B"}')
```
Then treat `df` as a normal data frame: `str(df)`, `summary(df)`, `plot(df)`.
MySQL is relational/tabular with a fixed schema; MongoDB is document-based and
schema-less — so JSON nesting may need flattening in R.

### Q. End-to-end classification workflow (8)

1. Load and inspect: `str`, `summary`, `table(target)`.
2. Clean: missing values, duplicates, outliers, type conversion.
3. EDA: distributions, class balance, correlations, plots.
4. Feature engineering + **scaling** for distance-based models.
5. Split: 70/30 train/test (`sample`), or k-fold CV.
6. Train model(s): `glm(..., family = binomial)`, `knn`, `randomForest`.
7. Predict and threshold.
8. Evaluate: confusion matrix, accuracy, precision, recall, F1, AUC.
9. Compare models, pick one, retrain on all data.
10. Deploy and monitor for drift.

Wording that earns marks: "the split must happen **before** any cleaning that
uses the target", "report metrics on the test set only", "accuracy is misleading
when classes are imbalanced".

---

# Exam-day play (19 Dec, 2–5 pm)

You have just finished Maths-II. Do not re-learn anything.

- **13:30–14:00** — re-read this pack's Part A answers only (20 marks, fast).
- **14:00–14:15** — memorise the R block for the unit you plan to attempt.
- **In the hall:** Part A first, all 10, 2–3 lines each, 2 minutes each.
- **Part B:** attempt **all five units**, start with Unit III (code you know cold),
  then IV, V, then I, II.
- **If a Part B asks for code you cannot recall:** write the algorithm in numbered
  steps, then the function names, then a skeleton with comments. Structure earns
  partial marks.

**Never leave a Part B blank.** An algorithm + formula + one example line is worth
3–4 marks on its own.
