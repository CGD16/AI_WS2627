we are dealing with propositional logic, natural logic (FOL), description logic

exam questions: 
- predicate functions
- give a n-ary-model (Definition 9.5.6 & Example 5.8)
	- auf Notationen achten
- logical system: satisfy ... memorize the definitions, (!!! some vs every model) and (dis-)prove

## 1. Propositional Logic
### Basic connectives

| Symbol  | Name        | Meaning      |
| :------ | :---------- | :----------- |
| `¬P`    | Negation    | NOT P        |
| `P ∧ Q` | Conjunction | P AND Q      |
| `P ∨ Q` | Disjunction | P OR Q       |
| `P ⇒ Q` | Implication | If P, then Q |
| `P ⇔ Q` | Equivalence | P iff Q      |
| `⊤`     | True        | Always true  |
| `⊥`     | False       | Always false |
- propositions: $\neg P, P \land Q, P \lor Q, P \implies Q, \top, \perp$
### Truth conditions

| Formula               | True when                         |
| --------------------- | --------------------------------- |
| $\neg P$              | P is false                        |
| $P \land Q$           | Both P and Q are true             |
| $P \lor Q$            | At least one is true              |
| $P \Rightarrow Q$     | P is false or Q is true           |
| $P \Leftrightarrow Q$ | P and Q have the same truth value |
**Important:** An implication $P \Rightarrow Q$ is only false when $P = T$ and $Q = F$.

### Negation ($\neg A$)

| $I_\varphi(A)$ | $I_\varphi(\neg A)$ |
| :---: | :---: |
| $\text{F}$ | $\text{T}$ |
| $\text{T}$ | $\text{F}$ |

### Konjunktion ($A \land B$)

| $I_\varphi(A) \setminus I_\varphi(B)$ | $\text{F}$ | $\text{T}$ |
| :---: | :---: | :---: |
| **$\text{F}$** | $\text{F}$ | $\text{F}$ |
| **$\text{T}$** | $\text{F}$ | $\text{T}$ |

### Disjunktion ($A \lor B$)

| $I_\varphi(A) \setminus I_\varphi(B)$ | $\text{F}$ | $\text{T}$ |
| :---: | :---: | :---: |
| **$\text{F}$** | $\text{F}$ | $\text{T}$ |
| **$\text{T}$** | $\text{T}$ | $\text{T}$ |

### Implikation ($A \Rightarrow B$)

| $I_\varphi(A) \setminus I_\varphi(B)$ | $\text{F}$ | $\text{T}$ |
| :---: | :---: | :---: |
| **$\text{F}$** | $\text{T}$ | $\text{T}$ |
| **$\text{T}$** | $\text{F}$ | $\text{T}$ |


### **Formulas in Mathematical Notation**
$$
I_\varphi : \left\{
	\begin{array}{lcl|l}
		P & \mapsto & \varphi(P) & \\
		\neg A & \mapsto & \begin{cases} T & \text{iff } I_\varphi(A) = F \\ F & \text{othw.} \end{cases} & 1 - I_\varphi(A) \\
		A \land B & \mapsto & & I_\varphi(A) \cdot I_\varphi(B) \\
		A \lor B & \mapsto & & \min(1, I_\varphi(A) + I_\varphi(B)) \\
		A \Rightarrow B & \mapsto & & 1 \text{ iff } I_\varphi(A) \leq I_\varphi(B) \\
		A \Leftrightarrow B & \mapsto & \begin{cases} T & \text{iff } I_\varphi(A) = I_\varphi(B) \\ F & \text{othw.} \end{cases} & 
	\end{array}
\right.
$$

### Important equivalences

| Equivalence     | Formula                                            |
| --------------- | -------------------------------------------------- |
| Implication     | $P \Rightarrow Q \equiv \neg P \lor Q$             |
| Double negation | $\neg \neg P \equiv P$                             |
| De Morgan       | $\neg (P \land Q) \equiv \neg P \lor \neg Q$       |
| De Morgan       | $\neg (P \lor Q) \equiv \neg P \land \neg Q$       |
| Contraposition  | $P \Rightarrow Q \equiv \neg Q \Rightarrow \neg P$ |
| Commutativity   | $P \land Q \equiv Q \land P$                       |
| Commutativity   | $P \lor Q \equiv Q \lor P$                         |
|                 |                                                    |
// using de Morgan to transform a formula into a NNF or transform CNF to DNF and DNF to CNF


### Validity and satisfiability

| Property          | Definition                          |                                  |
| ----------------- | ----------------------------------- | -------------------------------- |
| true              | $\phi(A) = T$                       |                                  |
| falsifies         | $\phi(A) = F$                       |                                  |
| Satisfiable       | True under at least one assignment  | sometimes true + sometimes false |
| Valid (tautology) | True under every assignment         | always true                      |
| Falsifiable       | False under at least one assignment | sometimes true + sometimes false |
| Unsatisfiable     | False under every assignment        | always false                     |

**Important relationships:**
* Valid $\Rightarrow$ satisfiable. 
* Unsatisfiable $\Leftrightarrow$ its negation is valid. 
* A formula can be satisfiable but not valid. 
* A formula can be falsifiable but not unsatisfiable.

**How to solve:**
* **To prove validity:** show that all assignments satisfy the formula. 
* **To disprove validity:** provide one falsifying assignment (counterexample). 
* **To prove satisfiability:** provide one satisfying assignment. 
* **To prove unsatisfiability:** show that no assignment satisfies the formula.

**Assignment 7.3**
For example, assume we want to model whether you are late for work. We might use the following propositional variables with a specific intended meaning:
- `L`: you are late for work 
- `0`: you oversleep
- `AB`: your alarm clock is broken
- `T`: there is a lot of traffic on your way to work 
$\phi: \{L, O, AB, T\} \rightarrow D_0 = \{0, 1\} = \{F, T\}$
- another Example
	- if in the exam any problem ask you to give an assignment to the propositional variables
		- a function from variables to Boolean are ...
			- ... $\phi(0) = T$
			- ... $\phi(AB) = T$
			- ... $\phi(L) = T$
			- ... $\phi(T) = F$
		- function as truth tables are sufficient as well 
		- $\phi(P) = T \text{ for } P \in \{0,AB,L\}$
		  otherwise // $\phi(P) = F \text{ for } P \in \{T\}$
- another example
	- $$
\begin{aligned}
I_\varphi((O \lor I) \Rightarrow L) &= \begin{cases} 
1 & \text{iff } I_\varphi(O \lor I) \leq I_\varphi(L) \\ 
0 & \text{otherwise} 
\end{cases} \\
&= \begin{cases} 
1 & \text{iff } \min(1, I_\varphi(O) + I_\varphi(I)) \leq I_\varphi(L) \\ 
0 & \text{otherwise} 
\end{cases} \\
&= \begin{cases} 
1 & \text{iff } \min(1, 1 + 0) \leq 1 \\ 
0  
\end{cases} \\
&= 1
\end{aligned}
$$

### CNF and DNF
#### Conjunctive Normal Form (CNF) 
* AND of OR-clauses. 
* **Example:** $(P \lor Q) \land (\neg P \lor R)$. 

#### Disjunctive Normal Form (DNF) 
* OR of AND-terms. 
* **Example:** $(P \land Q) \lor (\neg P \land R)$. 

#### Useful transformations
1. Eliminate implications: $P \Rightarrow Q \equiv \neg P \lor Q$. 
2. Apply De Morgan's laws. 
3. Remove double negations. 4. Distribute connectives: 
	* **CNF:** distribute $\lor$ over $\land$. 
	* **DNF:** distribute $\land$ over $\lor$. 
	
Alternative:** A DNF can be constructed from satisfying assignments; a CNF can be constructed from falsifying assignments.

## 2. First-Order Logic (Predicate Logic)
First-order logic extends propositional logic by introducing **objects, predicates, functions and quantifiers**.
First-order logic $<\Sigma^f,\Sigma^p>$ consists of a set of function constants / k-ary functions ($\Sigma^{f}$) and predicates ($\Sigma^{p}$)  
.... tbd ...

### Basic components

| Component  | Meaning                          | Example                |
| ---------- | -------------------------------- | ---------------------- |
| Constant   | Names an object                  | $\text{alice}$         |
| Variable   | Represents an arbitrary object   | $x, y, z$              |
| Function   | Maps objects to objects          | $\text{mother}(x)$     |
| Predicate  | Describes a property or relation | $\text{Person}(x)$     |
| Quantifier | Specifies how many objects       | $\forall x, \exists x$ |
### Arity  xx
The arity specifies how many arguments a symbol takes.

| Symbol           | Arity | Example  |
| ---------------- | ----- | -------- |
| Constant         | $0$   | $a$      |
| Unary function   | $1$   | $f(x)$   |
| Binary function  | $2$   | $f(x,y)$ |
| Unary predicate  | $1$   | $P(x)$   |
| Binary predicate | $2$   | $R(x,y)$ |
### Quantifiers

| Symbol      | Name        | Meaning             |
| ----------- | ----------- | ------------------- |
| $\forall x$ | Universal   | For all $x$         |
| $\exists x$ | Existential | There exists an $x$ |
**Examples:**
* Every person is an animal:
  $\forall x.\ \text{Person}(x) \Rightarrow \text{Animal}(x)$
* Some person owns an animal: 
  $\exists x. \exists y.\ \text{Person}(x) \land \text{Animal}(y) \land \text{Owns}(x, y)$x
* No person is owned:
  $\forall x.\ \text{Person}(x) \Rightarrow \neg \exists y.\ \text{Owns}(y, x)$
### Negation of quantifiers

| Formula | Equivalent |
| --- | --- |
| $\neg \forall x. P(x)$ | $\exists x. \neg P(x)$ |
| $\neg \exists x. P(x)$ | $\forall x. \neg P(x)$ |
**Remember:** Negating a quantifier switches it:
* $\forall \leftrightarrow \exists$
* Negate the expression inside.
### Free and bound variables
* **Bound variable:** Occurs within the scope of its quantifier.
* **Free variable:** Not bound by any quantifier.
Example:
$\forall x. P(x, y)$
* $x$: bound variable
* $y$: free variable
A formula without free variables is called a **closed formula (sentence)**.

### First-Order Signatures and Models
A signature specifies the available symbols:
* Constant symbols
* Function symbols and their arities
* Predicate symbols and their arities

A first-order model is written as:
$\mathcal{M} = \langle D, I \rangle$
- $D$: A domain that has a variable assignment $\phi: V_i \rightarrow D_i$ 
- $I$: An interpretation-function that receives a variable of a domain
- Slide 403 - 406
	- 405-406 von GPT besser erklären lassen (was wird eingegeben)
	- 406:
		- j: John m: Mary but what are J, M
		- predicate are relations??

| Component | Meaning                       |
| --------- | ----------------------------- |
| $D$       | Non-empty universe/domain     |
| $I$       | Interpretation of all symbols |
Interpretations:
* Constants map to elements of $D$.
* Functions map tuples of domain elements to domain elements.
* Predicates represent relations over the domain.

Example:
$D = \mathbb{Z}$
$I(\text{plus})(x, y) = x + y$
$I(\text{less}) = \{(x, y) \mid x < y\}$
An assignment $\varphi$ maps variables to elements of the domain.

## 3. Natural Deduction
Natural Deduction is a proof system used to demonstrate that a formula logically follows from assumptions.
A proof consists of:
1. Assumptions.
2. Application of inference rules.
3. A conclusion.
### Main inference rules

| Rule | Introduction | Elimination |
| --- | --- | --- |
| Conjunction $\land$ | $\land I$ | $\land E$ |
| Disjunction $\lor$ | $\lor I$ | $\lor E$ |
| Implication $\Rightarrow$ | $\Rightarrow I$ | $\Rightarrow E$ |
| Negation $\neg$ | $\neg I$ | — |
| Universal $\forall$ | $\forall I$ | $\forall E$ |
| Existential $\exists$ | $\exists I$ | $\exists E$ |
### Important rules explained (Sequent-Style Rules for Natural Deduction) and Fitch??
### Important rules xx

#### Structural rules & Axioms
* $\text{Ax}$ (Axiom), $\text{weaken}$ (Weakening), $\text{TND}$ (Tertium non datur):
  $\dfrac{}{\Gamma, \mathbf{A} \vdash \mathbf{A}} \; {\text{Ax}} \qquad \dfrac{\Gamma \vdash \mathbf{B}}{\Gamma, \mathbf{A} \vdash \mathbf{B}} \; {\text{weaken}} \qquad \dfrac{}{\Gamma \vdash \mathbf{A} \lor \neg \mathbf{A}} \; {\text{TND}}$

#### Conjunction
* $\land I$: If you have $P$ and $Q$, conclude $P \land Q$.
  $\dfrac{\Gamma \vdash \mathbf{A} \quad \Gamma \vdash \mathbf{B}}{\Gamma \vdash \mathbf{A} \land \mathbf{B}} \; {\land I}$

* $\land E$: From $P \land Q$, conclude either $P$ or $Q$.
  $\dfrac{\Gamma \vdash \mathbf{A} \land \mathbf{B}}{\Gamma \vdash \mathbf{A}} \; {\land E_l} \qquad \dfrac{\Gamma \vdash \mathbf{A} \land \mathbf{B}}{\Gamma \vdash \mathbf{B}} \; {\land E_r}$

#### Disjunction
* $\lor I$: From $P$, conclude $P \lor Q$.
  $\dfrac{\Gamma \vdash \mathbf{A}}{\Gamma \vdash \mathbf{A} \lor \mathbf{B}} \; {\lor I_l} \qquad \dfrac{\Gamma \vdash \mathbf{B}}{\Gamma \vdash \mathbf{A} \lor \mathbf{B}} \; {\lor I_r}$

* $\lor E$: Use case distinction. If both cases $P$ and $Q$ lead to $R$, then $P \lor Q$ leads to $R$.
  $\dfrac{\Gamma \vdash \mathbf{A} \lor \mathbf{B} \quad \Gamma, \mathbf{A} \vdash \mathbf{C} \quad \Gamma, \mathbf{B} \vdash \mathbf{C}}{\Gamma \vdash \mathbf{C}} \; {\lor E}$

#### Implication
* $\Rightarrow I$: Assume $P$, derive $Q$, then conclude $P \Rightarrow Q$. Discharge the assumption.
  $\dfrac{\Gamma, \mathbf{A} \vdash \mathbf{B}}{\Gamma \vdash \mathbf{A} \Rightarrow \mathbf{B}} \; {{\Rightarrow}I}$

* $\Rightarrow E$ (Modus Ponens): From $P \Rightarrow Q$ and $P$, conclude $Q$.
  $\dfrac{\Gamma \vdash \mathbf{A} \Rightarrow \mathbf{B} \quad \Gamma \vdash \mathbf{A}}{\Gamma \vdash \mathbf{B}} \; {{\Rightarrow}E}$

#### Negation
* $\neg I$ (and $\neg E$): Assume $P$, derive a contradiction $\bot$ (here $F$), conclude $\neg P$.
  $\dfrac{\Gamma, \mathbf{A} \vdash F}{\Gamma \vdash \neg \mathbf{A}} \; {\neg I} \qquad \dfrac{\Gamma \vdash \neg\neg \mathbf{A}}{\Gamma \vdash \mathbf{A}} \; {\neg E}$

* $\text{false}I$ ($FI$, and $FE$): From $P$ and $\neg P$, derive $\bot$ (here $F$).
  ${FI} \; \dfrac{\Gamma \vdash \neg \mathbf{A} \quad \Gamma \vdash \mathbf{A}}{\Gamma \vdash F} \qquad {FE} \; \dfrac{\Gamma \vdash F}{\Gamma \vdash \mathbf{A}}$

#### Universal quantifier
* $\forall E$: From $\forall x. P(x)$, conclude $P(c)$ for any term $c$.
* $\forall I$: From $P(c)$, conclude $\forall x. P(x)$, provided $c$ is arbitrary and does not depend on an undischarged assumption.
#### Existential quantifier
* $\exists I$: From $P(c)$, conclude $\exists x. P(x)$.
* $\exists E$: Introduce a fresh constant $c$ for the existential witness, derive the desired conclusion, and ensure $c$ does not occur in the conclusion or other undischarged assumptions.
### General proof strategy

| Goal                    | Strategy                               |
| ----------------------- | -------------------------------------- |
| Prove $P \Rightarrow Q$ | Assume $P$, derive $Q$                 |
| Prove $\neg P$          | Assume $P$, derive contradiction       |
| Prove $P \land Q$       | Prove both separately                  |
| Prove $P \lor Q$        | Prove either side                      |
| Use $P \Rightarrow Q$   | Derive $P$, then apply $\Rightarrow E$ |
| Prove $\forall x. P(x)$ | Choose arbitrary $c$, prove $P(c)$     |
| Prove $\exists x. P(x)$ | Find a witness $c$, prove $P(c)$       |
**Exam tip:** Always mark assumptions and clearly indicate which assumptions are discharged by introduction rules.


## 4. Tableau Calculus (Wichtig für Klausur)
Tableau Calculus is a proof method that systematically decomposes formulas into simpler formulas. It is commonly used to prove validity or find counterexamples.
### Basic procedure 
- To prove that $A$ is **valid**: 
	1. Start with $A^F$ (assume that $A$ is false). 
	2. Apply the tableau rules until all branches are saturated. 
	3. Check whether all branches close. 

- To prove that $A$ is **satisfiable**: 
	1.  Start with $A^T$ (assume that $A$ is true)
	2. Apply the tableau rules until all branches are saturated. 
	3. Check whether at least one branch is closed ($\perp$) and **at least one branch is open**. 

| Result                   | Meaning                                  |
| ------------------------ | ---------------------------------------- |
| All branches closed      | $A$ is valid                             |
| At least one open branch | $A$ is not valid                         |
| Open branch              | Provides a falsifying assignment for $A$ |
6A branch closes if it contains a contradiction, e.g.: $P^T,\ P^F$
### Propositional tableau rules (can be transformed into Search Problem - Slide 349)
The following table shows how formulas are decomposed. 

| Formula           | Truth value | Decomposition           |
| ----------------- | ----------- | ----------------------- |
| $P \land Q$       | T           | Same branch: $P^T, Q^T$ |
| $P \land Q$       | F           | Split: $P^F / Q^F$      |
| $P \lor Q$        | T           | Split: $P^T / Q^T$      |
| $P \lor Q$        | F           | Same branch: $P^F, Q^F$ |
| $P \Rightarrow Q$ | T           | Split: $P^F / Q^T$      |
| $P \Rightarrow Q$ | F           | Same branch: $P^T, Q^F$ |
| $\neg P$          | T           | $P^F$                   |
| $\neg P$          | F           | $P^T$                   |

**Important:** 
* Same branch = both conditions must hold. 
* Split branches = alternative possibilities. 
* Slide 353 - Analytical Tableaux

### Soundness
- is basically looking to every formulae in isolation and do a induction prove over the satisfiable tablau.
- transforming satisfiable tablau into a satisfiable tablau 

### First-Order tableau rules 
In addition to propositional rules, quantifiers must be handled. 

| Formula           | Truth value | Rule                                       |
| ----------------- | ----------- | ------------------------------------------ |
| $\forall x. P(x)$ | T           | Replace $x$ with an arbitrary term         |
| $\forall x. P(x)$ | F           | Replace $x$ with a fresh variable/constant |
| $\exists x. P(x)$ | T           | Replace $x$ with a fresh variable/constant |
| $\exists x. P(x)$ | F           | Replace $x$ with an arbitrary term         |

**Key distinction:** 
* Universal quantifier: may need to be applied to every relevant term. 
* Existential quantifier: introduce a fresh witness when true. 
* For a false universal or a true existential, a fresh counterexample/witness is introduced. 
### Saturated tableaux 
A tableau is saturated when no applicable tableau rule remains. 
How to interpret the result: 
* All branches closed: the initial formula is valid (if the root was $A^F$). 
* Open branches: each open branch provides a counterexample. 
* Collect the atomic formulas on an open branch to construct its assignment. 
If the root is $A^T$, open branches instead provide satisfying assignments for $A$.  

## 5. Unification
Unification is the process of finding substitutions that make two terms identical.
A **substitution** replaces variables with terms.

Example:
$A = f(X, g(Y, X))$
$B = f(Y, Z)$

To unify:
1. Match corresponding arguments.
2. From the first arguments: $X = Y$.
3. Substitute $Y$ for $X$ in the second arguments.
4. Obtain $Z = g(Y, Y)$.

The resulting substitution is:

$\sigma = \{X \mapsto Y, Z \mapsto g(Y, Y)\}$

### Most General Unifier (MGU)
An MGU is a unifier that makes the fewest necessary restrictions.
* **MGU:** Most general substitution that makes two terms identical.
* **Unifier:** Any substitution that makes two terms identical.
* A non-MGU contains additional restrictions.

Example:
$\sigma = \{X \mapsto Y, Z \mapsto g(Y, Y)\}$
A more specific unifier is:
$\sigma' = \{X \mapsto a, Y \mapsto a, Z \mapsto g(a, a)\}$

The second substitution is not most general because it unnecessarily replaces $Y$ with a specific constant.

### Unification rules

| Situation                  | Action                        |
| -------------------------- | ----------------------------- |
| Same variable              | No substitution needed        |
| Variable vs. term          | Substitute variable with term |
| Same function symbol       | Unify corresponding arguments |
| Different function symbols | Unification fails             |
| Different constants        | Unification fails             |
| Occurs check fails         | Unification fails             |
**Occurs check:** A variable cannot be substituted with a term containing that same variable.
Example:
$X = f(X)$
This cannot be unified (in standard finite-term unification).

## 6. Resolution Calculus
Resolution is a proof technique based on contradiction. It is particularly useful in propositional and first-order logic.
#### Basic resolution rule
Given two clauses containing complementary literals:
$(A \lor P),\quad (B \lor \neg P)$
Resolve them by removing $P$ and $\neg P$:
$A \lor B$

Example:
$(P \lor Q),\quad (\neg P \lor R)$
Result:
$Q \lor R$

- $\square$ 


#### Resolution in First-Order Logic
First-order resolution additionally requires unification.

Example:
$P(X) \lor Q(X)$
$\neg P(a) \lor R(a)$
First unify:
$\sigma = \{X \mapsto a\}$$
Then resolve:
$Q(a) \lor R(a)$
#### General proof procedure
To prove that $A$ is valid using resolution:
1. Negate the formula: $\neg A$.
2. Convert the formula into a suitable normal form.
3. Eliminate existential quantifiers using Skolemization.
4. Convert into clauses (CNF).
5. Apply resolution repeatedly.
6. Try to derive the empty clause.
$\square$
The empty clause represents a contradiction.

| Result | Meaning |
| --- | --- |
| Empty clause derived | Negation is unsatisfiable; original formula is valid |
| No empty clause derived | No proof of validity obtained |
#### Skolemization
Skolemization removes existential quantifiers by replacing existential variables with:
* **Skolem constants:** If no preceding universal variables exist.
* **Skolem functions:** If existential variables depend on preceding universal variables.
Examples:
- $\exists x. P(x) \quad \Rightarrow \quad P(a)$
- $\forall x. \exists y. R(x, y) \quad \Rightarrow \quad \forall x. R(x, f(x))$
The Skolem function represents a witness that may depend on $x$.
**Important:** Skolemization preserves satisfiability, not necessarily logical equivalence.

## 7. Logical Systems and Derivation Relations
A logical system can be described by $\langle \mathcal{L}, \mathcal{M}, \models \rangle$

| Component     | Meaning                   | Examples                                                                             |
| ------------- | ------------------------- | ------------------------------------------------------------------------------------ |
| $\mathcal{L}$ | Language: set of formulas | {$p, p \land q, p \implies q, \dots$ }                                               |
| $\mathcal{M}$ | Set of models             | $\{\phi_{1}, \phi_{2}, \dots \} \text{ mit } \phi_1 = \{p \mapsto T, q \mapsto F \}$ |
| $\models$     | Satisfaction relation     | $\phi_1 \models p \text{ (wahr), aber } \phi_1 \not \models p \land q$               |
- $\mathcal{L}$
	- **Meaning:** $\mathcal{L}$ is the collection of all allowed, well-formed statements (formulas)
	- **Example:** This contains all valid formulas of propositional logic 
	  that is, individual variables like $p$ and $q$, as well as compound propositions like $A = p \lor q$
- $\mathcal{M}$ - The Models (Set of all conceivable Situations)
	- **Meaning:** A model $M$ is a concrete "world" or situation that determines what currently holds and what does not.
	- **Example:** In propositional logic (Example 0.2), a model is simply a **truth assignment** ($\varphi$). For instance, a concrete model $M_1$ specifies: $p$ is true, $q$ is _false_. Another model $M_2$ specifies: $p$ is false, $q$ is false
- $\vDash$ - The Satisfaction Relation ("Makes True")
	- **Meaning:** The symbol $\vDash$ connects a model $M$ with a proposition $A$.  
	- $M \vDash A$ is read as: **"In situation $M$, the statement $A$ is true"** (or: $M$ satisfies $A$).  
	- $M \nvDash A$ means: **"In situation $M$, $A$ is false"**


### Satisfaction
$M \models A$
Means model $M$ satisfies formula $A$.
### Semantic entailment
$\Gamma \models A$
Means every model satisfying all formulas in $\Gamma$ also satisfies $A$.
Wenn A wahr ist, muss B ebenfalls wahr sein.
Das heißt:
- A darf manchmal falsch sein.
- B darf manchmal falsch sein.
- Aber: A darf niemals wahr und B gleichzeitig falsch sein

| A     | B     | Erlaubt? |
| ----- | ----- | -------- |
| True  | True  | Ja       |
| True  | False | Nein     |
| False | True  | Ja       |
| False | False | Ja       |

### Syntactic derivation
$\Gamma \vdash A$
Means $A$ can be formally derived from assumptions $\Gamma$.
### Properties of derivation relations

| Property           | Definition                                                                     |
| ------------------ | ------------------------------------------------------------------------------ |
| Proof-reflexivity  | If $A \in \Gamma$, then $\Gamma \vdash A$.                                     |
| Monotonicity       | If $\Gamma \vdash A$, then $\Gamma \cup \Delta \vdash A$.                      |
| Proof-transitivity | If $\Gamma \vdash A$ and $\Gamma \cup \{A\} \vdash B$, then $\Gamma \vdash B$. |
These properties describe how assumptions and derivations behave.

## 8. Important Relationships and Exam Checklist
### Logical relationships

| Statement | Equivalent statement |
| --- | --- |
| $A$ is valid | $\neg A$ is unsatisfiable |
| $A$ is unsatisfiable | $\neg A$ is valid |
| $A$ is satisfiable | At least one model/assignment satisfies $A$ |
| $A$ is not valid | There exists a counterexample |
| $A$ is a theorem | $\vdash A$ |
| $A$ follows from $\Gamma$ | $\Gamma \vdash A$ (syntactically) |
### Which method should I use?

| Task                                             | Method                       |
| ------------------------------------------------ | ---------------------------- |
| Evaluate a formula                               | Truth table                  |
| Find satisfying assignments                      | Truth table or tableau       |
| Disprove validity                                | Counterexample               |
| Prove validity                                   | Natural deduction or tableau |
| Prove a formula using assumptions                | Natural deduction            |
| Find a counterexample systematically             | Tableau                      |
| Make two terms identical                         | Unification                  |
| Prove first-order validity through contradiction | Resolution                   |
| Describe objects and relationships               | First-order logic            |
| Construct a mathematical interpretation          | First-order model            |
### Common exam mistakes
* **Implication:** Remember that $P \Rightarrow Q$ is false only when $P = T, Q = F$.
* **Quantifiers:** Do not confuse $\forall$ (all) with $\exists$ (at least one).
* **Free variables:** A formula with free variables is not a closed sentence.
* **Natural Deduction:** Always discharge assumptions correctly.
* **Tableaux:** One open branch is sufficient to disprove validity.
* **Tableaux:** An open branch under $A^F$ represents a falsifying assignment.
* **Unification:** Do not make unnecessary substitutions when finding an MGU.
* **Resolution:** Deriving the empty clause proves that the original negated formula is unsatisfiable.
* **Skolemization:** Existential witnesses may depend on preceding universal variables.


TBD:
- Resolution (Unit Resolution)
- DPLL slide 382
- First order Predicate Logic
	- free and bound variables (Slides 403, 404) 


