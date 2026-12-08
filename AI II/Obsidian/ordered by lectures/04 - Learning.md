### Learning from Observations
Statistical Learning
Reinforcement Learning
Knowledge in Learning



## Lecture 13

### Machine Learning / Learning Agents

* **Supervised learning:** $f : A \rightarrow B$ target function — we know a set of pairs
* **Reinforcement learning:** reward for action, goal is to act to maximize the total reward
* **Occam's razor:** Maximize a combination of consistency and simplicity
* **IID:** independent and identically distributed
* If clueless: $1\text{ bit}$ of information when answering, with $\langle 0{,}5, 0{,}5 \rangle$
  $$I(\langle P_1, \dots, P_n \rangle) := \sum_{i=1}^n -P_i \cdot \log_2(P_i) \quad (\text{entropy})$$
  *(Kasten rechts: „Entropy: Amount of information“)*


## Lecture 14

* **Inductive learning:** learning from examples
* **Choosing relevant attributes first**
* **Information gain:**
  $$\operatorname{Gain}(A) := I(P(C)) - \sum_{a} P(A = a) \cdot I(P(C \mid A = a))$$
  * $I(P(C))$: initial probability distribution
  * $\sum_{a} P(A = a) \cdot I(P(C \mid A = a))$: expected number of bits after attribute test
* **Conditional information gain:** *(wobei $b$: attribute tests)*
  $$\operatorname{Gain}(A \mid b) := I(P(C \mid b)) - \sum_{a} P(A = a \mid b) \cdot I(P(C \mid a, b))$$
* **Overfitting / underfitting**
* **Cross validation:** gegen Overfitting

## Lecture 15

* **Empirical loss:**
  $$\operatorname{EmpLoss}_L(h) := \frac{1}{N} \left(\sum L(y, h(x))\right)$$
  *(Rechts daneben: $\hat{h}^* := \arg\min_h \operatorname{EmpLoss}_L(h)$ — estimated best hypothesis)*
* **Absolute value loss:** $L_1(y, \hat{y}) := |y - \hat{y}|$
* **Squared error loss:** $L_2(y, \hat{y}) := (y - \hat{y})^2$
* **0/1 loss:** $L_{0/1}(y, \hat{y}) := 0 \text{ if } y = \hat{y}, \text{ else } 1$
* **Generalization loss:**
  $$\operatorname{GenLoss}_L(h) := \sum L(y, h(x)) \cdot P(x, y)$$
  * $L(y, h(x))$: value of the loss function with current hypothesis
  * $P(x, y)$: probability of that pair
* **Error rate:**
  $$\operatorname{err}(h) := \operatorname{GenLoss}_{L_{0/1}}(h)$$
  *(the probability that $h$ misclassifies a new example)*
* **PAC** *(Probably Approximately Correct)*: wie gut ein Lernsystem aus endlich vielen Beispielen lernen kann

## Lecture 16

* **Loss function:** generalization of error rate
* **Regularization:** trying to find the hypothesis that best fits the data while keeping it simple
* **Support vector machines:** find the best boundary that separates different classes of data *(costs/loss)*
* **Non-linear separator:**
  $$\arg\max_\alpha \left(\sum_j \alpha_j - \frac{1}{2} \left(\sum_{j, k} \alpha_j \alpha_k y_j y_k k(x_j, x_k)\right)\right)$$
  *($k$ is a kernel function)*
* **Mercer's theorem:** every positive definite function $k$ on $X$ is a kernel function on $X$ for some feature space $F$
* **Feed-forward:** acyclic
* **RNN** *(recurrent neural network)*: has cycles

## Lecture 17

* **SVM (Support Vector Machine):**
  $$\alpha = \arg\max \left(\sum_j \alpha_j - \frac{1}{2} \left(\sum_{j,k} \alpha_j \alpha_k y_j y_k (x_j \cdot x_k)\right)\right)$$
  *(Randnotiz links: „Gegenteil“)*
* **Perceptron learning:** weight adjustment for classification *(Randnotiz rechts: Skizze / Hinweis)*
* **Backpropagation:** $\Delta_j \leftarrow g'(in_j) \cdot (\text{Err}_j)$ *(schwer leserlich)*
* **Learning agent** $\simeq$ performance element + learning element *(updates performance element)*
* **Statistical learning:** goal to learn correct probability distribution of a random variable

### Full Bayesian Learning

* Hypothesis has posterior probability:
  $$P(h \mid d) = \alpha \cdot \underbrace{P(d \mid h)}_{\text{likelihood}} \cdot \underbrace{P(h)}_{\text{hypothesis prior}}$$
* **Bayesian predictors:**
  $$P(X \mid d) = \sum_i P(X \mid d, h_i) \cdot P(h_i \mid d) = \sum_i P(X \mid h_i) \cdot P(h_i \mid d)$$
* **MAP:** Maximum A Posteriori
* **MDL:** minimum description length learning
* **ML learning:** Maximum Likelihood learning

## Lecture 18

* **Perceptron update rule:**
  $$w_{j,k} \leftarrow w_{j,k} + \alpha \cdot (y_k - h_w(x_k)) \cdot g'(in_k) \cdot x_j$$
* **Log likelihood:** $L(d \mid h) := \log_2(P(d \mid h))$

### Reinforcement Learning

* Feedback
* Performance measure (reward)
* Is unsupervised learning

* **Utility-based agent:** learns a utility function on states and uses it to select actions that maximize the expected outcome utility
* **Q-learning agent:** learns an action-utility function, or Q-function, giving the expected utility of taking a given action in a given state
* **Reflex agent:** learns a policy that maps directly from states to actions
* **Direct utility estimation:** calculates over trials
* **Passive ADP (Adaptive Dynamic Programming):** learns policy

### Active Reinforcement Learning

* An active agent must decide the actions themselves, while a passive agent has a fixed policy that determines its behavior
* **Greedy ADP:** seldom converges to the optimal solution
* **Inductive learning:** aus konkreten Beispielen allgemeine Regeln lernen



## Lecture 19

* **Explanation-based learning (EBL)**
* **Relevance-based learning (RBL)**
* **Knowledge-based inductive learning (KBIL)**
  * *(Rechts oben: „Fish on the stick“; „Brazilian Fernando, Portuges“; „Learning by proxy“)*

* **Deduction** $\simeq$ knowledge extension *(Randnotiz links: „good“)*
  $$\frac{\text{rains} \Rightarrow \text{wet-street}, \quad \text{rains}}{\text{wet-street}} \quad \text{(D)}$$
* **Abduction** $\simeq$ explanation *(Randnotiz links: „unsure“)*
  $$\frac{\text{rains} \Rightarrow \text{wet-street}, \quad \text{wet-street}}{\text{rains}} \quad \text{(A)}$$
* **Induction** $\simeq$ learns general rules from examples
  $$\frac{\text{wet-street}, \quad \text{rains}}{\text{rains} \Rightarrow \text{wet-street}} \quad \text{(I)}$$

* **Knowledge-based inductive learning (KBIL):** explains constraints by the KB / constraints
  * $\text{Background} \wedge \text{Hypothesis} \wedge \text{Descriptions} \models \text{Classifications}$
* **Inductive logic programming (ILP)**

## Lecture 20

* **Top-down:** general rule into examples
* **Bottom-up:** examples into hypotheses
* **Inverse resolution:** $\text{Background} \wedge \text{Hypothesis} \wedge \text{Descriptions}$ / proof backwards to find hypothesis
* **Horn clause:** höchstens ein positives Literal *(e.g. $\neg A \vee \neg B \vee C \iff A \wedge B \rightarrow C$)*

## Lecture 21

* **Natural language:** communication that has evolved naturally in humans
* **Natural language utterance:**
  * **Abstraction** *(different utterances mean the same thing)* — e.g. *car; automobile* *(Skizze mit Pfeilen mehrerer Knoten auf einen Knoten)*
  * **Ambiguity** *(different problems / one utterance means different things)* — e.g. *bank* *(Skizze mit Pfeilen von einem Knoten auf mehrere Knoten)*
  * **Composition** *(understanding of three things: how it contributes to overall meaning)* — e.g. *Every student sleeps* $\rightsquigarrow \forall x.\,\text{student}(x) \Rightarrow \text{sleep}(x)$ *(Skizze mit Pfeilen)*
* We need world knowledge, context, grammar, lexicon to understand sentences *(Rechts daneben: „“Ever is smeared all over““)*
* Lots of problems of understanding meaning in language without some other knowledge

## Lecture 22

* **Perplexity:**
  $$\operatorname{Perplexity}(c_{1:N}) := P(c_{1:N})^{-\left(\frac{1}{N}\right)}$$
  *(how surprising is the next word)*

## Lecture 23

* **n-grams:** $n-1$ Markov chain
* $$\arg\max_{c \in \{\text{spam}, \text{ham}\}} P(c \mid m) = \arg\max_{c \in \{\text{spam}, \text{ham}\}} \left(P(m \mid c) \cdot P(c)\right)$$
* *(Kasten rechts unten:)*
  * **Precision:** $\dfrac{\#(\text{TP})}{\#(\text{TP}) + \#(\text{FP})}$
  * **Recall:** $\dfrac{\#(\text{TP})}{\#(\text{TP}) + \#(\text{FN})}$


* **Relevance** is most important with information retrieval (IR)
* **F1 score (harmonic mean):**
  $$\frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$
* Beispiel: $d = \text{"to be or not to be"}$
  * `be` in $d = 2$
  * $V = [\text{to}, \text{be}, \text{or}, \text{not}] \implies d \simeq (2, 2, 1, 1)$
  * $V = [\text{not}] \implies d \simeq (1)$
* **Euclidean dot product formula:**
  $$A \cdot B = \|A\|_2 \|B\|_2 \cos\theta \quad (\theta \text{ is angle between } A \text{ and } B)$$
* **Cosine similarity of $A$ and $B$:**
  $$\cos\theta = \frac{A \cdot B}{\|A\|_2 \|B\|_2}$$

## Lecture 24

* *(Normalized)* **term frequency:** $\operatorname{tf}(t, d)$ is raw term frequency divided by $|d|$ *(how common in this document)*
* **Inverse document frequency** *(weighting factor)*:
  $$\operatorname{idf}(t, D) = \log_{10}\left(\frac{N}{|\{d \in D : t \in d\}|}\right)$$
* **tf-idf:**
  $$\operatorname{tfidf}(t, d, D) := \operatorname{tf}(t, d) \cdot \operatorname{idf}(t, D) \quad (\text{how rare is a word in all documents})$$
  *(Randnotiz unten: we widely use $\operatorname{tf}$ as well)*

* **PageRank (PR):**
  $$\operatorname{PR}(A) = 1 - d + d \left(\frac{\operatorname{PR}(S_1)}{C(S_1)} + \dots + \frac{\operatorname{PR}(S_n)}{C(S_n)}\right)$$
  * $A$ is hyperlinked from $S_1 \dots S_n$
  * $S_1, \dots, S_n$: web pages

* **Information extraction (IE):** Informationen herausheben *(z. B. Person trägt Namen, Position Kandidatin …)*
* **Grammar:** z. B. `Det`: Determiner, `N`: Noun
* **Over-generating:** if it accepts strings outside of $L_n$
* **Under-generating:** if there are strings (false negatives) that $L(G)$ does not accept
* $L(G)$: formal language; $L_n$: natural language *(Sprache z. B. nicht genau definiert, „Beratung“ mehrdeutig etc.)*

## Lecture 25

*(Randnotiz links: „2 NLP questions“, „1 problem for each week“)*

* **Word embeddings:** mappings from words into a real vector space
* **One-hot vector:** if all components are $0$ except for one $1$
* **Softmax function:** normalizes a vector into a probability distribution
  $$\sigma(z)_i := \frac{e^{z_i}}{\sum_{k=1}^K e^{z_k}} \quad \text{for } i \in \{z_1, \dots, z_k\}$$
* **RNN:** Recurrent Neural Network
  * `input` $\rightarrow$ `[encoder]` $\xrightarrow{h}$ `[decoder]` $\rightarrow$ `output`

## Lecture 27

* **Backpropagation through time (BPTT):** unrolls an RNN *(Randnotiz oben: back(tracks))*
* **Machine translation (MT):** `Peter liebt Maria` $\rightarrow$ `Peter cares Maria` *(Skizze mit Pfeilen nach unten, rechts: Deutsch $\rightarrow$ Spanisch)*
* **Sequence-to-sequence:** encode and decode
* **LSTM (Long Short-Term Memory):** *(spezielle Variante eines RNN)* — weil RNN nicht über lange Sequenzen sich Sachen merken kann
* **Decode:** take probs and feed it back
* **Beam search:** *(it does get rid of wrong meanings sometimes)*
  * vervollständigt statt einem nodes wie greedy search, checkt es mehrere Möglichkeiten parallel statt nur immer das wahrscheinlichste
* **Transformer:** self-attention $\rightarrow$ … *(teilweise unleserlich)* $\rightarrow$ concatenation
  * gets around vanishing gradient problem
* **Vanishing gradient:** the longer you pass around things, the smaller the gradient gets
* Transformers lead to **Large Language Models**

## Lecture 28

* **Large Language Models:** predict most likely next word (a couple of words)
* **Byte Pair Encoding (BPE):** learns vocab of tokens
* **Positional encoding $PE_i(w)$:** retains the position of a word in the sequence
  $$PE_i(w) = E(w) + p_i$$
  * $E(w)$: normal embedding
  * $p_i$: position