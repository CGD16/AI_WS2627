
### Quantifying Uncertainty
### Probabilistic Reasoning - Bayesian Networks
### Making simple Decisions Rationally
**Core idea:** decision theory = probability (what do I believe?) + utility (what do I want?).
#### 0. Probability Basics You Need

| Rule                           | Formula                                             |
| :----------------------------- | :-------------------------------------------------- |
| **Conditional probability**    | $P(A \mid B) = \frac{P(A, B)}{P(B)}$                |
| **Product rule**               | $P(A, B) = P(A \mid B) \cdot P(B)$                  |
| **Total probability**          | $P(B) = \sum_{a} P(B \mid a) \cdot P(a)$            |
| **Bayes' rule**                | $P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)}$ |
| **Expected value**             | $E(X) = \sum_{x} P(X = x) \cdot x$                  |
| **Conditional expected value** | $E(X \mid e) = \sum_{x} P(X = x \mid e) \cdot x$    |

---
#### 1. Introduction
#### Key terms
- **Decision theory:** how a utility-based agent chooses among actions based on how desirable their outcomes are
- **Utility function:** $U:S \rightarrow \mathbb{R}$, assigns a real number to each state
- **Episodic decision theory:** only immediate outcomes matter; no explicit time
- **Sequential decision theory:** utility depends on a sequence of decisions
#### Environment properties

| Property         | Meaning                                           | Opposite             |
| :--------------- | :------------------------------------------------ | :------------------- |
| Fully observable | Sensors give the complete state                   | Partially observable |
| Deterministic    | Current state and action determine the next state | Stochastic           |
| Episodic         | Episodes do not depend on each other              | Sequential           |

#### Expected utility (EU)
- With evidence $e$ and result state $R_a$ of action $a$:
	- $EU(a|e) = \sum_{s'} P(R_a=s'|a,e) \cdot U(s')$
- With state variables X₁…Xₙ: 
	- $EU(a) = \sum P(x_1, \dots ,x_n | A=a) · U(x_1, \dots, x_n)$
#### MEU principle
- An action is **rational** if it maximizes expected utility. A utility-based agent is rational iff it always chooses a rational action.
	- An agent can be rational **without ever computing** probabilities or utilities (e.g. a perfect lookup table for tic-tac-toe).
	- Deterministic, fully observable case: 
		- $EU(a) = U(T(S(s,e), a))$, with sensor model $S$ and transition model $T$.
	- MEU solves AI only "in principle"
		- making it computable is the hard part.
#### Utility-based vs. goal-based agents
- Goals are fixed and only say reached / not reached. Utilities express degrees of desirability and can trade off conflicting goals
---
## 2. Decision Networks
A **decision network** is a Bayesian network with two additional node types.

| Node                   | Shape     | Stores                                            |
| ---------------------- | --------- | ------------------------------------------------- |
| Chance node            | Oval      | P(node \| parents)                                |
| Action (decision) node | Rectangle | No probability table; the agent chooses the value |
| Utility (value) node   | Diamond   | Utility function over its parents                 |

| Frage                                                | Variable                   | Art          | Form     |
| ---------------------------------------------------- | -------------------------- | ------------ | -------- |
| Was **entscheide** ich?                              | M (Schirm)                 | Entscheidung | Rechteck |
| Was **bewerte** ich?                                 | U (Nutzen)                 | Nutzen       | Raute    |
| Was passiert **ohne mein Zutun**?<br>(kein Einfluss) | W (Wetter), F (Vorhersage) | Zufall       | Oval     |

- It is a deterministic node that calculates a utility function, whose arguments are the
variables with edges into $U$
### General algorithm
1. Set the evidence variables.
2. For each possible action (or combination of actions):
   - compute the posterior of the utility node's chance parents (normal Bayesian inference),
   - compute the expected utility.
1. Return the action(s) with the highest value (argmax).
The number of summands grows exponentially with the number of variables.
### Worked example: umbrella

Variables: W (rain), F (forecast says rain), M (take umbrella), U (utility).
```
        W

      /   \

     v     v

    F       U

     \      ^

      v    /

        M
```

Umbrella M  
Utility U  
Weather W  
Forecast F
dann habe ich mir überlegt, in welcher Beziehung sie zueinander stehen... Was verursacht was genau?
- it (Umbrella) is useful to do so if it rains (U -> M)
- when you go back home, but it is annoying to carry around if it does not  
    even rain (W -> U)
- You decide based on whether the weather forecast predicts rain (F -> U)
- the weather forecast predicts rain (W -> F)

| Dein Pfeil | Richtig   | Warum                                                                                                                         |
| :--------- | :-------- | :---------------------------------------------------------------------------------------------------------------------------- |
| U → M      | **M → U** | Der Nutzen ist die _Folge_ der Entscheidung. Von der Raute geht nie ein Pfeil weg.                                            |
| F → U      | **F → M** | „You **decide** based on…“ spricht über die Entscheidung. Die Vorhersage macht dich weder nass noch lässt sie dich schleppen. |

**Merke:** „X is useful“ heißt X → U. „You decide based on Y“ heißt Y → Entscheidung.



Tables: $P(W), P(F|W), U(W,M)$. **No table for M.**
*The numbers below are invented for practice.*
P(rain)=0.3, P(F=rain|rain)=0.8, P(F=rain|dry)=0.1

| U    | take | leave |
| :--- | :--- | :---- |
| rain | 70   | 0     |
| dry  | 80   | 100   |
- Example:
- Forecast says rain
	- P(F=rain) = 0.8·0.3 + 0.1·0.7 = 0.31
	- P(rain|F=rain) = 0.24/0.31 = 0.774
	- EU(take) = 0.774·70 + 0.226·80 = **72.3**
	- EU(leave) = 0.226·100 = 22.6
	- Decision: **take**

- Forecast says dry
	- P(F=dry) = 0.69
	- P(rain|F=dry) = 0.2·0.3/0.69 = 0.087
	- EU(take) = 0.087·70 + 0.913·80 = 79.1
	- EU(leave) = 0.913·100 = **91.3**
	- Decision: **leave**

---
## 3. Preferences and Utilities
- Utility cannot be measured directly, but preferences can be observed
### Notation
- A ≻ B: A is preferred over B
- A ∼ B: indifference
- A ⪰ B: B is not preferred over A
### Lotteries
$[p₁,S₁; …; pₙ,Sₙ]$: outcome Sᵢ occurs with probability pᵢ (Σpᵢ = 1). Lotteries can themselves be outcomes of other lotteries.

### Axioms of rational preferences
| Axiom            | Formula                                                 | In words                                      |
| ---------------- | ------------------------------------------------------- | --------------------------------------------- |
| Orderability     | A≻B ∨ B≻A ∨ A∼B                                         | You can always compare                        |
| Transitivity     | A≻B ∧ B≻C ⇒ A≻C                                         | Preferences chain                             |
| Continuity       | A≻B≻C ⇒ ∃p [p,A; 1−p,C] ∼ B                             | Some mix of best and worst equals the middle  |
| Substitutability | A∼B ⇒ [p,A; 1−p,C] ∼ [p,B; 1−p,C]                       | Equals can be swapped                         |
| Monotonicity     | A≻B ⇒ (p>q ⇔ [p,A; 1−p,B] ≻ [q,A; 1−q,B])               | A higher chance of the better prize is better |
| Decomposability  | [p,A; 1−p,[q,B; 1−q,C]] ∼ [p,A; (1−p)q,B; (1−p)(1−q),C] | Compound lotteries can be flattened           |

### Money pump (why intransitivity is irrational)

Suppose A≻B, B≻C and C≻A. An agent holding C pays to get B, then pays to get A, then pays to get C. It is back where it started with less money, and this can repeat forever.
### Ramsey's theorem (Ramsey 1931; von Neumann and Morgenstern 1944)

For rational preferences there **exists** a real-valued U with:
1. U(A) ≥ U(B) ⇔ A ⪰ B
2. U([p₁,S₁; …; pₙ,Sₙ]) = Σᵢ pᵢ · U(Sᵢ)
	- It guarantees existence, **not uniqueness**.
	- U' = k₁·U + k₂ with **k₁ > 0** gives the same behaviour.
	- With deterministic prizes only, you can determine just an ordering: a **value function / ordinal utility function**.
---
## 4. Utilities in Practice
### Assessing utilities: standard lottery

Compare state A with L_p = [p, best prize; 1−p, worst catastrophe]. Adjust p until A ∼ L_p. Then **U(A) = p** (normalized: best = 1, worst = 0).
### Units
- **Micromort:** a one-in-a-million chance of death.
- **QALY:** quality-adjusted life year; useful for medical decisions with substantial risk.
### Value of a micromort (lecture example)

370 km of driving ≈ 1 micromort; 150,000 km ≈ 400 micromorts. A car that halves the risk saves about 200. People pay about €10,000 more for it, so about €50 per micromort by this calculation.

*Note: the script states €25, which does not follow from its own numbers (10,000 / 200 = 50). Ask your lecturer if this matters.*
This reasoning only holds for small risks.
### Money is not utility
- **EMV(L):** expected monetary value of a lottery.
- Usually U(L) < U(EMV(L)): people are **risk-averse**.
- With large debts, people tend to be **risk-seeking**.
- The empirical curve is roughly logarithmic for positive amounts.

| Attitude     | Curve shape | Relation         |
| ------------ | ----------- | ---------------- |
| Risk-averse  | concave     | U(L) < U(EMV(L)) |
| Risk-neutral | linear      | U(L) = U(EMV(L)) |
| Risk-seeking | convex      | U(L) > U(EMV(L)) |

---
## 5. Multi-Attribute Utility
U(X₁,…,Xₙ) depends on several attributes, e.g. airport site: deaths, noise, cost. With domain size k, the worst case needs **kⁿ** parameters. We exploit structure.
### Strict dominance

B strictly dominates A if every possible outcome of B is at least as good as every possible outcome of A on all attributes. Then **A can be ignored**. It rarely occurs in practice.
### Stochastic dominance

X₁ dominates X₂ iff (higher values are better):
- for all t: P(X₁ ≥ t) ≥ P(X₂ ≥ t), and
- for some t: P(X₁ ≥ t) > P(X₂ ≥ t).

If U is monotone in the attribute and all else is equal, choose the dominating action. If one action dominates on all attributes, the other can be discarded (the standard argument assumes suitable independence between attributes).
**How to check:** compute cumulative probabilities from the best value downwards and compare them row by row. For costs, "lower is better", so compare P(cost ≤ t).

| Value | P(a) | P(b) | P(a ≥ value) | P(b ≥ value) |
| ----- | ---- | ---- | ------------ | ------------ |
| 3     | 0.5  | 0.2  | 0.5          | 0.2          |
| 2     | 0.3  | 0.4  | 0.8          | 0.6          |
| 1     | 0.2  | 0.4  | 1.0          | 1.0          |

Here a dominates b.
### Preference structure without uncertainty
- X₁ and X₂ are **preferentially independent** of X₃ if the preference between ⟨x₁,x₂,x₃⟩ and ⟨x₁',x₂',x₃⟩ does not depend on x₃.
- **Leontief:** if every pair is independent of its complement, every subset is (**mutual preferential independence, MPI**).
- **Debreu:** MPI ⇒ additive value function **V(S) = Σᵢ Vᵢ(Xᵢ(S))**.
- Example: V = −noise·10⁴ − cost − deaths·10¹²
### Preference structure with uncertainty

- **X is utility independent of Y:** preferences over lotteries on X do not depend on the values of Y.

- **Mutual utility independence (MUI):** every subset is utility independent of its complement.

- MUI ⇒ **multiplicative** utility function. For three attributes (Uᵢ = Uᵢ(xᵢ), kᵢ = constants):

  

U = k₁U₁ + k₂U₂ + k₃U₃ + k₁k₂U₁U₂ + k₂k₃U₂U₃ + k₃k₁U₃U₁ + k₁k₂k₃U₁U₂U₃

  

*The script shows a shortened formula without the constants.*

  

### Improving decision networks

Exploit utility structure, remove dominated actions, use dominance between attributes, apply variable elimination, and (for sequential problems) policy iteration.

  

---

  

## 6. The Value of Information

  

**Idea:** how much does expected utility rise if we learn a variable before deciding?

  

### Formula (value of perfect information)

- α = best action given evidence e

- α_f = best action given e and F = f

  

**VPI_e(F) = [ Σ_f P(F=f|e) · EU(α_f | e, F=f) ] − EU(α | e)**

  

### Properties

  

| Property | Statement |

|---|---|

| Non-negative | VPI_E(F) ≥ 0, in expectation, not necessarily afterwards |

| Non-additive | In general VPI_E(F,G) ≠ VPI_E(F) + VPI_E(G) |

| Order-independent | VPI_E(F,G) = VPI_E(F) + VPI_E,F(G) = VPI_E(G) + VPI_E,G(F) |

  

### Example: umbrella (numbers from section 2)

- Without forecast: EU(take) = 77, EU(leave) = 70, so best = 77

- With forecast: 0.31·72.26 + 0.69·91.30 = 85.4

- **VPI(F) = 8.4**

- With perfect knowledge of the weather: 0.3·70 + 0.7·100 = 91, so **VPI(W) = 14**

  

### Example: oil drilling rights

n blocks, exactly one has oil worth k; each block costs k/n. A survey tells us about block 3.

  

| Survey result | Probability | Action | Expected profit |

|---|---|---|---|

| Oil in block 3 | 1/n | Buy block 3 | k − k/n |

| No oil in block 3 | (n−1)/n | Buy another block | k/(n−1) − k/n |

  

Without the survey the expected profit is 0. With it: **k/n**. So pay at most k/n.

  

### Qualitative behaviour (two actions)

*The script leaves these answers to the lecture; these are the standard textbook answers.*

  

| Case | Situation | VPI |

|---|---|---|

| a | One action is clearly better | About zero |

| b | Means close, distributions wide | High |

| c | Means close, distributions narrow | Small |

  

Information is valuable if it is likely to **change the decision** and the change **matters**.

  

### Information-gathering agent

1. Integrate the percept into the decision network.

2. Pick the variable E_j with maximal VPI(E_j)/Cost(E_j).

3. If VPI(E_j) > Cost(E_j), request E_j.

4. Otherwise take the best action.

  

It is **myopic**: it considers one variable at a time, like greedy search. This is not always optimal but works well in practice.

  

---

  

## 7. Exam Recipes

  

**"Draw a decision network"**

1. Find the decision (rectangle), the utility (diamond) and the uncertain variables (ovals).

2. Draw causal arrows between chance nodes.

3. Connect everything that directly affects utility to the diamond.

4. Draw arrows into the decision from what is **known** when deciding.

5. State the table or function for every node.

  

**"Which action should be chosen?"**

Write the EU formula → compute posteriors → compute EU for every action → compare → state the decision.

  

**"What is the information worth?"**

Best EU without it → for each value f: P(f) and best EU → weighted sum → subtract.

  

**"Is this preference rational?"**

Look for a violated axiom, name it, and give a short argument (e.g. money pump).

  

---

  

## 8. Common Pitfalls

- Giving a decision node a probability table

- Confusing P(W|F) with P(F|W)

- Forgetting to normalize in Bayes' rule

- Choosing one action for all evidence values

- Forgetting the weights P(f) in VPI

- Writing k₁ ≠ 0 instead of k₁ > 0

- Mixing up preferential independence (certain outcomes) and utility independence (lotteries)

  

---

  

## 9. Self-Test

  

1. State the MEU principle.

2. Name the three node types of a decision network.

3. A lottery gives 1000 € or 0 €, each with 0.5. You prefer 400 € for sure. What is your risk attitude?

4. Why can VPI not be negative?

5. U(A)=10, U(B)=4. What is U([0.25,A; 0.75,B])?

  

<details>

<summary>Answers</summary>

  

1. Choose the action with maximal expected utility.

2. Chance, decision and utility nodes.

3. Risk-averse: you prefer less than the EMV of 500 € for certain over the lottery.

4. You can always ignore the information, so on average you cannot do worse.

5. 0.25·10 + 0.75·4 = 5.5

  

</details>



### Temporal Probability
### Making Complex Decision



