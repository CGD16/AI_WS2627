### Agent and Environments
- An agent is anything that perceives its environment via sensors (a means of sensing environment)
- acts on it with actuators (a means of changing environment)

### Four Main Approaches to AI

* **Symbolic AI:** using symbols to represent data (cannot express sth with certainty) (good inference)
* **Statistical AI:** there is a likelihood that (e.g. Peter can fly) (inference is bad)!
* **Subsymbolic AI:** like a brain: neurons (start calculations; sequence)
* **Embodied AI:** using sensors and actuators to represent a body that can do stuff.

* **Agent:** receives percepts and makes actions
* **Rational:** agent that maximizes performance (success)
* **Autonomous:** it functions without prior knowledge

### Classification for environment
* **Fully observable:** if the agent has all information about the environment at any time
* **Partially observable:** if it's not fully observable (e.g. our world, like we don't know what's going on in NY)
* **Deterministic:** if the next state is determined by the state now and the action of the agent, else **stochastic**
* **Episodic:** atomic episodes: just one action then the next (e.g. chess) (chess: e.g. you don't know what the opponent does)
	* the next episode does not depend on the previous ones*, else **sequential**
	* **Episodic:** Wenn aktuelle Entscheidung einen
	* **Sequential:** … Einfluss auf spätere Entscheidungen hat (oder Situationen)
* **Dynamic:** environment can change without an action of the agent, else **static** (e.g. chess)
* **Semidynamic:** if the performance measure changes but not the environment
* **Discrete:** actions are countably many, else **continuous**
* **Single-agent** and **multiagent**
* **Belief state:** states that the world may be in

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