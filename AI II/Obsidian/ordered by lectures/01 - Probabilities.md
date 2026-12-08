## Lecture 4
* **Bayes' Theorem:**  $$P(A \mid B) = \frac{P(B \mid A) \cdot P(A)}{P(B)} \quad \left(= \frac{P(A \wedge B)}{P(B)}\right)$$
* **Independent** iff $P(A \wedge B) = P(A) \cdot P(B)$ (also if $P(B) \neq 0 \implies P(A \mid B) = P(A)$)
* **Conditional Independence** iff $P(A \wedge B \mid C) = P(A \mid C) \cdot P(B \mid C)$ (weak form of independence)

## Lecture 5
* **Product rule:** $P(X, Y) = P(X \mid Y) \cdot P(Y)$
* **Chain rule:**
  $P(x_1, \dots, x_n) = P(x_1 \mid x_2, \dots, x_n) \cdot P(x_2 \mid x_3, \dots, x_n) \cdot \dots \cdot P(x_{n-1} \mid x_n) \cdot P(x_n)$
* **Marginalization:** Add up over one variable to get to the answer (state value)
* **Normalization:**
  $$(\alpha(v))_i = \frac{w_i}{\sum_{j=1}^k w_j}$$
  *(we can just say "$\alpha$" instead of writing a fraction)*
* **Naive Bayes** *(Skizze rechts/unten: Bayesian Network, ggf. als Bild/Canvas einfügen – u. a. mit „Hygienic“, „Cavities“, „conditionally independent“)*

## Lecture 6
### d-Separation
* **Kette (Chain):** $\text{Regen} \rightarrow \text{Nasse Straße} \rightarrow \text{Verkehrsunfall}$
  * $\implies$ Regen und Verkehrsunfall sind unabhängig gegeben Nasse Straße
* **Gabel (Common Cause):** $\text{Regen} \rightarrow \text{Straße}$ und $\text{Regen} \rightarrow \text{Schirm}$
  * $\implies$ Straße und Schirm sind unabhängig gegeben Regen
* **Collider (V-Struktur):** $\text{Einbruch} \rightarrow \text{Alarm} \leftarrow \text{Erdbeben}$
  * $\implies$ Einbruch und Erdbeben sind unabhängig, aber wenn Alarm ausgelöst und kein Erdbeben, dann wird Einbruch wahrscheinlicher

* Variable ordering to avoid cyclic graphs ($1 \text{ of } 3$ and so on)
* Order causes before effects

## Lecture 7
* **Decision theory:** give ourselves a utility function and maximize the expected utility
* **Utility function:**
  $$EU(a) := \sum_{x_1, \dots, x_n} P(X_1 = x_1, \dots, X_n = x_n \mid A = a) \cdot U(x_1, \dots, x_n)$$
  * $a$: action
  * $P(X_1 = x_1, \dots, X_n = x_n \mid A = a)$: world is in a state given the action
  * $U(x_1, \dots, x_n)$: utility of the state
* We want to maximize that $EU \implies \text{MEU}$ (Maximum Expected Utility)

## Lecture 8

**Axiome / Eigenschaften der Präferenz- und Nutzenfunktion:**
* Orderability
* Transitivity
* Continuity
* Substitutability
* Monotonicity
* Decomposability

* **Utility function:** Money is well suited for utility, or micromorts or QALYs *(not really cause rich and poor)*
* **Preferentially independent:** two things that don't depend on more
* **Utility independent:** chicken and pasta don't depend on porcelain plate or plastic

## Lecture 9
* **VPI:** Value of perfect information
  * Random variable $F$, $e := \text{evidence}$
  $$VPI_{E_i = e_i}(F) := \left( \sum_f P(F = f \mid E_i = e_i) \cdot EU(\alpha_f \mid E_i = e_i, F = f) \right) - EU(\alpha \mid E_i = e_i)$$
  * $P(F = f \mid E_i = e_i)$: $F$ is the actual value $f$ given evidence $e_i$ (weighting factor / die Wahrscheinlichkeit)
  * $EU(\alpha_f \mid E_i = e_i, F = f)$: Expected value of exact case (Der Wert mit Info)
  * $EU(\alpha \mid E_i = e_i)$: Expected value of average case (Der Wert ohne Info)

* **Kleine Aufgabe:**
  * Gegeben: $F = \text{gut } (0{,}6)$, $F = \text{sauer } (0{,}4)$
  * Aktion $A$: $10$ (bei gut), $2$ (bei sauer)
  * Aktion $B$: $6$ (bei gut), $5$ (bei sauer)
  * $EU(A)_0 = 0{,}6 \cdot 10 + 0{,}4 \cdot 2 = 6{,}8$
  * $EU(B)_0 = 0{,}6 \cdot 6 + 0{,}4 \cdot 5 = 5{,}6$
  * $EU_m = 0{,}6 \cdot 10 + 0{,}4 \cdot 5 = 8$
  * $VPI = 8 - 6{,}8 = 1{,}2$

