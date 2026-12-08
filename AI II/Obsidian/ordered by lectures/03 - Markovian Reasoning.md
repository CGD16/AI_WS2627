## Markov
* $(X_t)_{t \in S}$: stochastic process
* **Markov property** ($n$-th order):
  $$P(X_t \mid X_0, \dots, X_{t-1}) = P(X_t \mid X_{t-n}, \dots, X_{t-1})$$
  *(Randnotiz links: Nur die Vergangenheit so weit in die order ist)*
* 1. Order Markov property is called **Markov chain**
* **Stationary:** the laws of physics don't change
* **HMM (Hidden Markov Model):**
  * Stochastic process of hidden variables ($X_t$: state variable) and evidence ($E_t$: Evidenz zum Zeitpunkt $t$)
  * HMM is stationary
  * **Sensor Markov property:**
    $$P(E_t \mid X_{0:t}, E_{1:t-1}) = P(E_t \mid X_t)$$
* *(Oben links: $P(\Omega) = 1$, $P(\bigcup_i A_i) = \dots = \sum_i P(A_i)$)*

## Lecture 10

* **Full joint probability distribution:**
  $$P(X_{0:t}, E_{1:t}) = P(X_0) \cdot \left(\prod_k P(X_k \mid X_{k-1}) \cdot P(E_k \mid X_k)\right)$$

### Inference

* **Filtering:** Model update — $P(X_t \mid E_{1:t} = e) = F\left(e_t, P(X_{t-1} \mid E_{1:t-1} = e)\right)$
* **Prediction:** looking into the future
* **Smoothing:** looking into the past
* **Explanation:** …

#### Filtering: $P(X_t \mid E_{1:t} = e)$

$$F\left(e_t, P(X_{t-1} \mid E_{1:t-1} = e)\right) = \alpha \left(O_t \cdot T^T \cdot P(X_{t-1} \mid E_{1:t-1} = e)\right)$$

$$\left(= \alpha \left(P(E_t = e_t \mid X_t) \cdot \left(\sum_{x \in \operatorname{Dom}(X)} P(X_t \mid X_{t-1} = x) \cdot P(X_{t-1} = x \mid E_{1:t-1} = e)\right)\right)\right)$$

* $O_t$ / $P(E_t = e_t \mid X_t)$: sensor model
* $T$ / $P(X_t \mid X_{t-1} = x)$: transition model (normalize transition matrix first)
* $P(X_{t-1} = x \mid E_{1:t-1} = e)$: recursive call

#### Prediction: $P(X_{t+k} \mid E_{1:t} = e)$

* We do the same as filtering, but we will run out of evidence
* $\implies$
  $$P(X_{t+k+1} \mid E_{1:t} = e) = \sum_{x \in \operatorname{Dom}(X)} \underbrace{P(X_{t+k+1} \mid X_{t+k} = x)}_{\text{transition model}} \cdot \underbrace{P(X_{t+k} = x \mid E_{1:t} = e)}_{\text{recursive call}} = T^T \cdot P(X_{t+k} \mid E_{1:t} = e) \quad (\text{HMM})$$

#### Smoothing / Hindsight: $P(X_{t-k} \mid E_{1:t} = e)$

$$\left(= \alpha \left(f_{1:t-k} \times b_{t-(k-1):t}\right)\right)$$

$$= \sum_{x \in \operatorname{Dom}(X)} \underbrace{P(E_{t-k} = e_{t-k} \mid X_{t-k} = x)}_{\text{sensor model}} \cdot \underbrace{P(E_{t-(k-1):t} = e \mid X_{t-k} = x)}_{= b_{t-(k-1):t}} \cdot \underbrace{P(X_{t-k} = x \mid X_{t-(k+1)})}_{\text{transition model}}$$

* $b_{t-k:t} = P(E_{t-k:t} = e \mid X_{t-(k+1)}) = T \cdot O_{t-k} \cdot b_{t-(k-1):t}$
* $$P(X_{t-k} \mid E_{1:t} = e) = \alpha \Big(\underbrace{\operatorname{Forward}(e_{1:t-k}, f_{1:t-(k+1)})}_{f_{1:t-k}} \times \underbrace{\operatorname{Backward}(e_{t-(k-1)}, b_{t-(k-1):t})}_{b_{t-(k-1):t}}\Big)$$

#### Most Likely Explanation

$$\max_{x_{1:t-1}, x_t} P(x_{1:t-1}, x_t \mid E_{1:t} = e)$$

$$= \alpha \Big(\underbrace{P(E_t = e_t \mid x_t)}_{\text{sensor model}} \cdot \max_{x_{t-1}} \Big(\underbrace{P(x_t \mid X_{t-1} = x_{t-1})}_{\text{transition model}} \cdot \max_{x_{1:t-2}} \big(P(x_{1:t-2}, X_{t-1} = x_{t-1} \mid E_{1:t-1} = e)\big)\Big)\Big)$$

*(Hinweis am Rand: $\approx n_{1:t-1}(x_{t-1})$ — Smoothing: most likely sequence of most likely states; diff to max over all sequences of states)*

* **DBN:** Bayesian network is dynamic if it has a time structure
* **HMM:** Hidden Markov Model

## Lecture 11

* **Markov decision process (MDP):** $\langle S, A, T, s_0, R \rangle$
  * *(Unterpunkt: uncertainty)*
* **Policy $\pi$:** given a state, what is the best action
  * **Optimal policy:** maximizes expected rewards


*(Oben links: „Merke: Utility is the long term reward“)*

* **Discounted reward:** reward goes down
* **Optimal policy:** $\pi_{s_0}^* := \arg\max_\pi U^\pi(s_0)$, wobei $U^\pi(s_0) := EU(S_{s_0}^\pi)$
* **Utility:**
  $$U(s) = \sum_{t=0}^{\infty} \gamma^t R(s_t)$$
* $\pi^*(s) = \arg\max_a \left(\sum_{s'} P(s' \mid s, a) \cdot U(s')\right)$ *($\arg\max$: to choose the action)*
* **Bellman equation:** *"expected sum of rewards + $\gamma \cdot$ exp. reward sum after best action"*
  $$U(s) = R(s) + \gamma \cdot \max_a \sum_{s'} U(s') \cdot P(s' \mid s, a)$$
* **Policy iteration** $\rightarrow$ **Value iteration** *(Randnotiz: faster)*

## Lecture 12

* **POMDP:** partially observable Markov decision process
* **Belief state:** da wir nicht glauben, dass wir … *(teilweise unleserlich am Rand)*
  $$b' = \alpha \left(P(E = e \mid s') \cdot \left(\sum_s P(s' \mid s = s, A = a) \cdot b(s)\right)\right)$$
  $$P(e \mid a, b) = \sum_{s'} P(e \mid s') \cdot \sum_s P(s' \mid s, a) \, b(s)$$
  *(Beschriftungen darunter: $e$: evidence, $a$: action, $b$: belief state)*
* **Reward function for belief state:**
  $$\rho(b) := \sum_s b(s) \cdot R(s)$$
* **POMDP plan utility** *(value iteration alg.)*:
  $$\alpha_p(s) = R(s) + \gamma \left(\sum_{s'} P(s' \mid s, a) \left(\sum_e P(e \mid s') \cdot \alpha_{p,e}(s')\right)\right)$$
* **DDN:** dynamic decision networks

