## 1. Probability foundations

### 1.1 Events, random variables, and notation

- A **random variable (RV)** represents an uncertain property and has a **domain** of possible values.
  - Boolean example: $A\in\{\text{true},\text{false}\}$.
  - Multi-valued example: $\text{Weather}\in\{\text{sunny},\text{cloudy},\text{rainy}\}$.
- Lowercase notation often abbreviates an event: $a$ means $A=\text{true}$; $\neg a$ means $A=\text{false}$.
- $P(a,b)$ means the **joint probability** that both events hold.
- $P(a\mid b)$ means the **conditional probability** of $a$, given that $b$ is known.
- A probability distribution is normalized: the probabilities of all mutually exclusive and exhaustive outcomes sum to $1$.

**Example:** For a six-sided die, $P(\text{even})=3/6=1/2$, and $P(\text{even},\text{greater than 3})=2/6=1/3$.

### 1.2 Core probability rules

| Concept | Formula | Meaning |
| --- | --- | --- |
| Complement | $P(\neg A)=1-P(A)$ | Probability that $A$ does not occur |
| Conditional probability | $P(A\mid B)=\frac{P(A,B)}{P(B)}$ | Restrict the sample space to cases where $B$ holds |
| Product rule | $P(A,B)=P(A\mid B)P(B)$ | Build a joint probability |
| Chain rule | $P(A,B,C)=P(A\mid B,C)P(B\mid C)P(C)$ | Factorize a joint distribution |
| Marginalization | $P(A)=\sum_b P(A,b)$ | Sum over all values of an unobserved variable |
| Addition rule | $P(A\lor B)=P(A)+P(B)-P(A,B)$ | Correct for overlap between events |

For continuous variables, sums are replaced by integrals; the supplied material mainly uses discrete variables.

**Example — marginalization:** A device can be in standby or active. If $P(\text{Active},\text{Connected})=0.3$ and $P(\text{Active},\neg \text{Connected})=0.2$, then
$$P(\text{Active})=0.3+0.2=0.5.$$

**Example — product rule:** If $P(\text{Cloudy})=0.4$ and $P(\text{Rain}\mid \text{Cloudy})=0.5$, then
$$P(\text{Rain},\text{Cloudy})=0.5\cdot 0.4=0.2.$$

**Typical pitfalls**
- $P(A\mid B)$ is not the same as $P(B\mid A)$.
- Do not add conditional probabilities such as $P(A\mid B)+P(A\mid\neg B)$ to obtain $P(A)$. They need to be weighted by $P(B)$ and $P(\neg B)$.
- $P(A,B)=P(A)P(B)$ is **not** generally true; it requires independence.
- For $P(A\lor B)$, subtract the overlap $P(A,B)$. Simply adding the probabilities double-counts cases where both occur.
- Check that the conditioning event has non-zero probability.

### 1.3 Bayes' rule

Bayes' rule reverses a conditional probability by combining the likelihood with the prior probability:

$$\boxed{P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}}$$

- **Prior** $P(A)$: belief before observing $B$.
- **Likelihood** $P(B\mid A)$: probability of the evidence if $A$ is true.
- **Evidence** $P(B)$: overall probability of observing $B$.
- **Posterior** $P(A\mid B)$: updated belief after observing $B$.

The denominator is often computed by marginalization:
$$P(B)=P(B\mid A)P(A)+P(B\mid\neg A)P(\neg A).$$

**Example — equipment alert:** 2% of machines have a fault. A sensor triggers for 90% of faulty machines and for 5% of healthy machines. After an alert,
$$P(\text{Fault}\mid \text{Alert})=\frac{0.90\cdot 0.02}{0.90\cdot 0.02+0.05\cdot 0.98} \approx 0.269.$$
Even with a fairly accurate sensor, the posterior is about 26.9% because faults are rare.

**Conditional Bayes' rule**
$$P(A\mid B,C)=\frac{P(B\mid A,C)P(A\mid C)}{P(B\mid C)}.$$
It is the same idea, but all probabilities are conditioned on known context $C$.

**Typical pitfalls**
- Identify which probability is the prior, likelihood, and evidence before substituting.
- A false-positive rate is $P(+\mid\neg \text{Disease})$, not $P(\neg \text{Disease}\mid+)$.
- Do not omit the false-positive contribution from $P(+)$.
- A high test/sensor accuracy does not automatically imply a high posterior when the underlying event is rare.

### 1.4 Independence

**Stochastic (marginal) independence**
$$A\perp B \quad\Longleftrightarrow\quad P(A,B)=P(A)P(B).$$
Knowing $A$ does not change the probability of $B$.

**Conditional independence**
$$A\perp B\mid C \quad\Longleftrightarrow\quad P(A,B\mid C)=P(A\mid C)P(B\mid C).$$
Once $C$ is known, learning $A$ gives no additional information about $B$.

- Conditional independence does **not** imply marginal independence, and vice versa.
- A shared cause can make two variables dependent marginally even if they become independent once that cause is known.
- Conditioning can also create dependencies in some network structures; do not infer independence from visual distance alone.

**Example:** Two students' results may be dependent overall because both are affected by how difficult the test is. If test difficulty is known, their results may reasonably be modeled as conditionally independent—provided there is no further link between the students.

**Typical pitfalls**
- Always state what is being conditioned on.
- Independence is a property of the probability distribution, not merely of two variables having different names.
- “No direct arrow between two nodes” alone is not enough to conclude independence in every network.

---

## 2. Bayesian networks

### 2.1 Definition and purpose

A **Bayesian network (BN)** is a directed acyclic graph (DAG) that represents a joint probability distribution compactly.

- **Node:** a random variable.
- **Directed edge $X\to Y$:** $X$ is a parent of $Y$; the probability model for $Y$ may depend on $X$.
- **Parents** $\text{Parents}(X)$: nodes with arrows into $X$.
- **CPT (conditional probability table):** specifies $P(X\mid \text{Parents}(X))$.
- The graph encodes conditional-independence assumptions and supports efficient probabilistic reasoning.

The defining local property is:

$$X\perp \text{NonDescendants}(X)\mid \text{Parents}(X).$$

In words: a node is conditionally independent of its non-descendants once its parents are known.

An edge is not automatically a causal claim in every BN. In a causal model, arrows can represent causes; in a general probabilistic BN, they encode the chosen dependency factorization.

### 2.2 Joint distribution factorization

For variables $X_1,\ldots,X_n$ in a BN:

$$\boxed{P(X_1,\ldots,X_n)=\prod_{i=1}^{n}P(X_i\mid \text{Parents}(X_i))}$$

A node without parents contributes its prior $P(X_i)$.

**Example:** Suppose $\text{Power}$ and $\text{Network}$ are independent causes of $\text{Alarm}$, and $\text{Alarm}$ can cause a notification $N$:
$$\text{Power}\to \text{Alarm}\leftarrow \text{Network},\qquad \text{Alarm}\to N.$$
Then
$$P(\text{Power},\text{Network},\text{Alarm},N) = P(\text{Power})P(\text{Network})P(\text{Alarm}\mid \text{Power},\text{Network})P(N\mid \text{Alarm}).$$

### 2.3 Designing a Bayesian network

A practical construction procedure:

1. **Define variables and domains** precisely.
2. Identify plausible **causal/dependency relationships**.
3. Choose an ordering with causes before effects when building a causal network.
4. Add an edge from each relevant parent to its child.
5. Specify each node's CPT using only its parents.
6. Check whether the graph captures the stated dependencies without unnecessary edges.

**Example:** A room becomes warm because of a heater or sunlight. Let $H$ = heater on, $S$ = sunlight, $W$ = room warm. A suitable graph is:
$$H\to W\leftarrow S.$$
The CPT for $W$ has the form $P(W\mid H,S)$.

**Causal vs. diagnostic direction**
- **Causal reasoning:** cause $\to$ effect, e.g. $\text{Smoke}\to \text{Alarm}$.
- **Diagnostic reasoning:** evidence/effect $\to$ suspected cause, e.g. $\text{Alarm}\to \text{Smoke}$, when reasoning backward from an observation.
- Diagnostic reasoning does not mean the physical causal direction has reversed; it describes the direction of inference.

### 2.4 CPT size and redundancy

For a node $X$ with $k$ Boolean parents:
- There are $2^k$ parent configurations.
- If $X$ is Boolean, a full table lists two outcomes per configuration: $2^{k+1}$ entries.
- Because probabilities for $X=\text{true}$ and $X=\text{false}$ sum to $1$, only **one independent number per parent configuration** is needed: $2^k$.

For a node with $m$ possible values and parents with domain sizes $d_1,\ldots,d_k$, the number of independent parameters is:
$$(m-1)\prod_{i=1}^{k}d_i.$$

**Example:** A Boolean node with three Boolean parents has $2^3=8$ parent configurations. It needs 8 independent probabilities (
..............