## 1. Random variables and probability distributions
* **Sample space ($\Omega$):** set of all possible outcomes.
  * For three Boolean variables: $\Omega = \{0,1\}^3$, containing $2^3 = 8$ outcomes.
* **Random variable (RV):** a function that assigns a value to each sample.
  * If a sample is a triple $e = (e_1, e_2, e_3)$, then $X(e) = e_1$, $Y(e) = e_2$, $Z(e) = e_3$.
* **Event:** a set of outcomes, e.g. $X = 0$, $X \neq 0$, or $X + Y = 2$.
* **Probability distribution:** assigns probabilities to the possible values of an RV.

### Basic probability rules
$$0 \leq P(A) \leq 1, \qquad P(\Omega) = 1$$
For mutually exclusive events $A_i$ that cover the sample space:
$$\sum_i P(A_i) = 1$$
#### Marginalization (sum out variables):
$$P(X = x) = \sum_y P(X = x, Y = y)$$
$$P(Y = y) = \sum_x P(X = x, Y = y)$$
For three variables:
$$P(X = x, Y = y) = \sum_z P(X = x, Y = y, Z = z)$$
**Example:** If a joint table contains $P(X=0, Y=0) = a$, $P(X=0, Y=1) = b$, and $P(X=0, Y=2) = c$, then
$$P(X = 0) = a + b + c.$$
**Exam traps:**
* A joint distribution over all possible value combinations sums to $1$ as a whole. A row or column generally does not.
* To obtain a marginal, sum over every value of the variable that is not specified.
* Do not confuse $P(X = x, Y = y)$ with $P(X = x)$.

-----------------------------------------
## 2. Joint, conditional, and normalized distributions
### Joint probability
$$P(X = x, Y = y)$$
is the probability that **both** events occur.
For independent variables, the joint distribution factorizes:
$$P(X = x, Y = y) = P(X = x) \cdot P(Y = y).$$
### Conditional probability
$$P(A \mid B) = \frac{P(A \cap B)}{P(B)} \qquad (P(B) > 0)$$
The condition $B$ restricts the relevant probability space. The numerator must satisfy both $A$ and $B$; the denominator includes all outcomes satisfying $B$.
For random variables:
$$P(X = x \mid Y = y) = \frac{P(X = x, Y = y)}{P(Y = y)}.$$
**Example:** Suppose the joint table has $P(X=0, Y=1) = b$, $P(X=1, Y=1) = e$, and $P(X=2, Y=1) = h$. Then
$$P(X = 0 \mid Y = 1) = \frac{b}{b + e + h}.$$
### Conditional distribution from a joint table

If $J_{xy} = P(X = x, Y = y)$, then a row-normalized table gives $P(Y = y \mid X = x)$:
$$P(Y = y \mid X = x) = \frac{J[x][y]}{\sum_{y'} J[x][y']}.$$
Each row sums to $1$ after normalization.
**Example:** For a fixed $x$, divide every entry in row $x$ by that row's sum.

### Normalization
For nonnegative values $a_i$, their normalized distribution is
$$\alpha a_i = \frac{a_i}{\sum_j a_j}$$
provided the sum is positive.
**Example:** Normalize $(2, 3, 5)$: the result is $(0.2, 0.3, 0.5)$.

**Exam traps:**
* The denominator is the probability of the **condition**, not the probability of the target event.
* $P(X \mid Y)$ and $P(Y \mid X)$ are generally different.
* A conditional distribution $P(Y \mid X = x)$ is normalized for each fixed $x$.
* Normalization is impossible if the normalizing sum is zero.

------------
## 3. Working with probability tables
For a joint table $J_{xy} = P(X = x, Y = y)$:

| Desired quantity | Calculation |
| --- | --- |
| $P(X = x)$ | Sum row $x$: $\sum_y J_{xy}$ |
| $P(Y = y)$ | Sum column $y$: $\sum_x J_{xy}$ |
| $P(X = x, Y = y)$ | Read the corresponding cell |
| $P(X = x \mid Y = y)$ | $\frac{J[x][y]}{\sum_{x'} J[x'][y]}$ |
| $P(Y = y \mid X = x)$ | $\frac{J[x][y]}{\sum_{y'} J[x][y']}$ |

For an event described by a condition, add the probabilities of all table entries that satisfy it.
**Example:** For $X, Y \in \{0, 1, 2\}$,
$$P(X + Y = 2) = P(0, 2) + P(1, 1) + P(2, 0) = c + e + g.$$
For a conditional event, first identify the entries satisfying the condition in the denominator, then retain only those that also satisfy the target event in the numerator.
**Example:**
$$P(X + Y = 2 \mid X \neq 0) = \frac{g}{d + g + h}.$$
**Exam traps:**
* Translate the event into allowed value combinations before adding entries.
* In $P(A \mid B)$, the denominator is the full event $B$, not just the entries also satisfying $A$.
* If the table groups values together (e.g. $X \neq 0$), it may not contain enough detail to answer a more specific question (e.g. $P(X > Y)$).
* If information is insufficient, state that explicitly and explain which distinction is missing.

---
## 4. Independence and conditional independence
### Stochastic independence
$X$ and $Y$ are independent iff
$$P(X = x, Y = y) = P(X = x) P(Y = y)$$
for every possible pair $(x, y)$. Equivalent event form:
$$P(A \cap B) = P(A) P(B).$$
For a joint table, compute the row and column marginals and check whether each cell equals their product.
**Example:** If $P(X = 0) = 0.4$ and $P(Y = 1) = 0.3$, independence requires $P(X = 0, Y = 1) = 0.4 \cdot 0.3 = 0.12$.

### Conditional independence
$Y$ and $Z$ are conditionally independent given $X$ iff, for every $(x, y, z)$,
$$P(Y = y, Z = z \mid X = x) = P(Y = y \mid X = x) P(Z = z \mid X = x).$$
**Interpretation:** once $X$ is known, learning $Y$ gives no additional information about $Z$, and vice versa. An equivalent factorization is
$$P(X, Y, Z) = P(X) P(Y \mid X) P(Z \mid X)$$
when the relevant conditional probabilities are defined.
**Important special case:** If $X$ is constant (for example, $P(X = 0) = 1$), then $X$ is independent of every other variable. This does **not** automatically imply that $Y$ and $Z$ are independent.

**Exam traps:**
* Independence is not the same as mutual exclusivity.
* Checking only one cell is not generally enough; the factorization must hold for all combinations (subject to any redundant equation implied by normalization).
* Conditional independence is tested **within each value of the conditioning variable**. Do not test ordinary independence instead.
* If a variable is constant, use that fact: its independence from other variables is automatic.

---
## 5. Bayes' rule and marginalization

### Law of total probability
If $B$ and $\neg B$ partition the sample space:
$$P(A) = P(A \mid B) P(B) + P(A \mid \neg B) P(\neg B).$$
More generally, for a partition $B_1, \dots, B_n$:
$$P(A) = \sum_i P(A \mid B_i) P(B_i).$$
### Bayes' rule
$$P(B \mid A) = \frac{P(A \mid B) P(B)}{P(A)}$$
Combining with total probability:
$$P(B \mid A) = \frac{P(A \mid B) P(B)}{P(A \mid B) P(B) + P(A \mid \neg B) P(\neg B)}.$$
* **Prior ($P(B)$):** belief before observing evidence.
* **Likelihood ($P(A \mid B)$):** probability of the evidence if the hypothesis is true.
* **Evidence ($P(A)$):** overall probability of observing the evidence.
* **Posterior ($P(B \mid A)$):** updated belief after observing the evidence.

**Example — medical test (values from the exercises):**
* Prevalence: $P(D^+) = 0.001$.
* Sensitivity: $P(T^+ \mid D^+) = 0.99$.
* False-positive rate: $P(T^+ \mid D^-) = 0.01$.
* Therefore:
$$P(T^+) = 0.99(0.001) + 0.01(0.999) = 0.01098.$$
After a positive result:
$$P(D^+ \mid T^+) = \frac{0.99 \cdot 0.001}{0.01098} = \frac{11}{122} \approx 0.0902.$$
Despite a 99%-accurate test, the posterior probability is only about **9.0%**, because the disease is rare and false positives arise from the much larger healthy population.

**Exam traps:**
* Do not confuse $P(T^+ \mid D^+)$ with $P(D^+ \mid T^+)$. Bayes' rule is needed to reverse the condition.
* Include **both** true-positive and false-positive contributions in $P(T^+)$.
* Use complements correctly: $P(D^-) = 1 - P(D^+)$.
* A high test accuracy does not by itself imply a high posterior probability; the prior/base rate matters.

---

## 6. Expected value
For a discrete random variable $X$:
$$\mathbb{E}[X] = \sum_x x \, P(X = x).$$
For a function of two variables:
$$\mathbb{E}[f(X, Y)] = \sum_x \sum_y f(x, y) P(X = x, Y = y).$$
**Example:** If $J[x][y] = P(X = x, Y = y)$, then
$$\mathbb{E}[X + Y] = \sum_x \sum_y (x + y) J[x][y].$$
This is exactly the pattern of a Python loop that accumulates `(x + y) * J[x][y]`.

**Exam traps:**
* Multiply each outcome value by its probability; do not merely sum the probabilities.
* Use the **joint** distribution when summing over pairs.
* The probabilities used in an expectation must cover the relevant outcomes and sum to $1$.

---

## 7. Transition models and distributions over time
A transition model $T$ describes a one-step state change:
$$T[i][j] = P(\text{next state} = j \mid \text{current state} = i).$$
Each row of $T$ is a conditional distribution and therefore sums to $1$.
If the current-state distribution is $S_i$, the next-state distribution is
$$S_{\text{next}}[j] = \sum_i S[i] T[i][j]$$
or, using row-vector notation,
$$S_{\text{next}} = S T.$$
**Example:** If the system is currently in state $i$ with probability $S_i$, the probability of ending in state $j$ is the sum of the probabilities of all possible starting states $i$, weighted by their transition probabilities to $j$.
**Exam traps:**
* $T_{ij}$ means from $i$ to $j$; do not reverse the indices.
* Sum over all possible previous states $i$ to obtain the probability of a fixed next state $j$.
* The transition matrix is row-stochastic under the convention used in the exercises.
* Keep the vector orientation consistent: the exercise uses a row vector $S \cdot T$.


## 8. Python patterns to recognize

Assume ordinary Python lists and the conventions stated in each task.

| Code pattern                          | Probability operation                             |
| ------------------------------------- | ------------------------------------------------- |
| `sum(J[x])`                           | Marginal $P(X = x)$                               |
| `sum(J[x][y] for x in range(len(J)))` | Marginal $P(Y = y)$                               |
| `J[x][y] / sum(J[x])`                 | $P(Y = y \mid X = x)$                             |
| `J[x][y] / sum(J[i][y] for i in ...)` | $P(X = x \mid Y = y)$                             |
| `a[i] / sum(a)`                       | Normalize a nonnegative vector                    |
| `x[i] * y[j]`                         | Joint distribution of independent variables       |
| `sum(PX[x] * C[x][y] for x in ...)`   | Marginal $P(Y = y)$ from $P(X)$ and $P(Y \mid X)$ |
| `sum((x+y) * J[x][y] ...)`            | $\mathbb{E}[X + Y]$                               |
| `sum(S[i] * T[i][j] ...)`             | One-step state transition                         |

### Essential code examples

#### 1. Marginal distribution of $X$ from a joint table

```python
PX = [sum(J[x]) for x in range(len(J))]
```

#### 2. Conditional distribution $P(Y \mid X = x)$

```python
def conditional_y_given_x(J, x):
    row_sum = sum(J[x])
    return [v / row_sum for v in J[x]]
```

#### 3. Marginal distribution of $Y$ from $P(X)$ and $P(Y \mid X)$

```python
def marginal_y(C, PX):
    return [
        sum(PX[x] * C[x][y] for x in range(len(C)))
        for y in range(len(C[0]))
    ]
```

#### 4. Joint distribution of independent variables

```python
J = [[PX[x] * PY[y] for y in range(len(PY))]
     for x in range(len(PX))]
```

#### 5. Check independence

```python
PX = [sum(row) for row in J]
PY = [sum(J[x][y] for x in range(len(J)))
      for y in range(len(J[0]))]

independent = all(
    abs(J[x][y] - PX[x] * PY[y]) < 1e-9
    for x in range(len(J))
    for y in range(len(J[0]))
)
```

**Numerical pitfall:** The source exercises explicitly warn that direct floating-point equality (`J[x][y] == PX[x] * PY[y]`) can fail due to rounding. Use a tolerance rather than exact equality.
**Important input distinction:**
* A joint table ($J_{xy} = P(X = x, Y = y)$) contains enough information to sum probabilities of joint events such as $P(X + Y = s)$.
* A conditional table ($C_{xy} = P(Y = y \mid X = x)$) alone does not generally determine joint-event probabilities. You also need $P(X = x)$, since
$$P(X = x, Y = y) = P(Y = y \mid X = x) P(X = x).$$
**Exam trap:** Always identify what the input data represents before interpreting code. The same array operation can mean different things depending on whether the array stores a joint or conditional distribution.

---

## 9. Fast exam checklist

1. **Identify the representation:** joint $P(X, Y)$, conditional $P(Y \mid X)$, or marginal $P(X)$?
2. **Translate the event:** list all value combinations that satisfy it.
3. **Marginal?** Sum out every unspecified variable.
4. **Conditional?** Use intersection in the numerator and the condition alone in the denominator.
5. **Independence?** Compare joint probabilities with products of marginals.
6. **Bayes?** Write prior, likelihood, and evidence explicitly before substituting.
7. **Python?** Track loop indices and determine whether the code sums, normalizes, multiplies, or weights by outcomes.
8. **Enough information?** If the table merges outcomes needed to distinguish a condition, explain why the requested probability cannot be determined.
9. **Sanity check:** probabilities lie in $[0, 1]$; complete distributions sum to $1$; conditional distributions sum to $1$ for each fixed condition.
