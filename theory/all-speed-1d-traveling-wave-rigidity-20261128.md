# All-Speed One-Dimensional Traveling-Wave Rigidity at Zero Diffusion and Large Growth (2026-11-28)

- **Claim type:** Analytical PDE rigidity theorems for positive classical periodic traveling waves $u(x, \tau) = U(x - c\tau)$ of arbitrary wave speed $c \in \mathbb{R}$ in one spatial dimension, covering every $0 < \alpha < 1$ and every period $L > 0$: (i) exact exclusion at zero density diffusion ($\lambda = \infty$) via a monotone flux, (ii) an exact $\lambda$- and $L$-independent viscous speed bound for every finite $\lambda > 0$, and (iii) exclusion at all sufficiently large finite $\lambda > \Lambda(\alpha, a)$ for waves sharing a prescribed positive density floor $\min U \ge a > 0$.
- **Scope:** Positive classical $L$-periodic traveling-wave solutions on $\mathbb{T}_L = \mathbb{R}/L\mathbb{Z}$ (and bounded positive waves on $\mathbb{R}$ at zero diffusion). The finite-$\lambda$ threshold $\Lambda(\alpha, a)$ in Theorem 3 is non-explicit (obtained by compactness); explicit thresholds for steady states and slow waves appear in a separate branch (`research/dynamics-beyond-static-20261128`). Time-dependent non-translating periodic solutions (breathers) and large-$\lambda$ families with $\min U \to 0$ remain open.
- **Review status:** `pde_reviewed: false` (algebraic flux and viscous integral identities checked in exact rational arithmetic; external human PDE review pending).

---

## 1. Traveling-wave equations and self-contained preliminaries

In reaction time $\tau = \lambda t$ with $\varepsilon := \lambda^{-1} \ge 0$ and $\beta := 1 - \alpha \in (0, 1)$, a periodic traveling wave $u(x, \tau) = U(x - c\tau)$ ($U > 0$, $V = BU = (I - \partial_x^2)^{-1} U$, $W := V'$) satisfies
$$-c U' = \varepsilon U'' - \alpha (U V')' + U(1 - U), \qquad V'' = V - U. \tag{1}$$
Setting $R := c - \alpha W$ and $H := \log U$ (for $U > 0$), dividing eq. (1) by $U$ yields
$$R H' + \varepsilon(H'' + (H')^2) = \beta U + \alpha V - 1 = V - 1 - \beta V'', \tag{2}$$
where we used $U = V - V''$ and $\beta + \alpha = 1$.

**Lemma 1 (Amplitude ceiling, signal gap, and uniform $C^{0,\gamma}$ Hölder bound).**
Let $0 < \alpha < 1$, $\varepsilon > 0$, $L > 0$, $c \in \mathbb{R}$, and let $U > 0$ be any classical $L$-periodic solution of eq. (1) with $0 < a \le U \le M$.
1. **Amplitude ceiling and signal gap:** $\max U \le 1/\beta$ and $\|U - 1\|_\infty \le \frac{\alpha}{\beta}\|V - 1\|_\infty$. If $U$ is nonconstant, then $\|U - 1\|_\infty \ge \beta$ and
   $$\|V - 1\|_\infty \ge \frac{\beta^2}{\alpha}. \tag{3}$$
2. **Uniform Hölder regularity:** If $M > a$, then $H = \log U$ lifted periodically to $\mathbb{R}$ satisfies
   $$|H(x) - H(y)| \le A |x - y|^\gamma \qquad \forall x, y \in \mathbb{R}, \tag{4}$$
   with $\gamma := \min\!\big(\frac{1}{2}, \frac{\beta a}{2\alpha(M - a)}\big)$ and $A := \frac{2^{1-\gamma}\alpha(M - a)}{\beta a}$, independent of $\varepsilon$, $L$, and $c$.

**Proof.** Item (1) follows from evaluating eq. (2) at extrema of $U$ (giving $\max U \le 1/\beta$ and $\|U - 1\|_\infty \le (\alpha/\beta)\|V - 1\|_\infty$) and pairing eq. (1) with $q = U - 1$ over $\mathbb{T}_L$: since $\langle (-c q') q\rangle = 0$, the exact quadratic–cubic balance
$$0 = -\varepsilon\langle (q')^2\rangle - \beta\langle q^2\rangle - \alpha\langle q Bq\rangle - \left(1 - \frac{\alpha}{2}\right)\langle q^3\rangle - \frac{\alpha}{2}\langle q^2 Bq\rangle$$
gives $\|q\|_\infty \ge \min_{s \ge 0}\{\varepsilon s + \beta + \alpha/(1 + s)\} \ge \beta$ whenever $q \not\equiv 0$, hence eq. (3).

For item (2), consider $\Phi(x, y) := H(x) - H(y) - A|x - y|^\gamma$ on $\mathbb{R} \times \mathbb{R}$. By periodicity in $(x, y) \mapsto (x + L, y + L)$ and coercivity $A|x - y|^\gamma \to \infty$, $\Phi$ attains its global supremum at some $(x_0, y_0)$. If $\Phi(x_0, y_0) > 0$, then $r := |x_0 - y_0| > 0$, $H'(x_0) = H'(y_0) = A\gamma r^{\gamma - 1}\operatorname{sgn}(x_0 - y_0)$, and $H''(x_0) \le H''(y_0)$, so both $\varepsilon((H')^2)$ and $c H'$ cancel upon subtracting eq. (2) at $y_0$ from $x_0$:
$$\beta a A r^\gamma < \beta(U(x_0) - U(y_0)) \le \alpha|V(x_0) - V(y_0)| + \alpha|V'(x_0) - V'(y_0)|\,A\gamma r^{\gamma - 1}.$$
Because $\|V'\|_\infty \le \frac{1}{2}(M - a)$ and $\|V''\|_\infty = \|V - U\|_\infty \le M - a$, we have $|V(x_0) - V(y_0)| \le (M - a)(r/2)^\gamma$ and $|V'(x_0) - V'(y_0)| \le (M - a)r$, yielding $\beta a A r^\gamma < \frac{1}{2}\beta a A r^\gamma + \frac{1}{2}\beta a A r^\gamma$, a contradiction. $\square$

---

## 2. All-speed rigidity at zero density diffusion ($\varepsilon = 0$)

At $\varepsilon = 0$, eq. (1) takes the conservative form
$$(R U)' = U(U - 1), \qquad R = c - \alpha W, \qquad W = V', \qquad W' = V - U. \tag{5}$$
Whenever $R \neq 0$, eq. (5) is equivalent for $C^1$ positive $U$ to $R(\log U)' = V - 1 - \beta V'' = \beta(U - 1) + \alpha(V - 1)$.

**Theorem 1 (Zero-diffusion rigidity for all speeds $c \in \mathbb{R}$).**
Let $0 < \alpha < 1$ and $c \in \mathbb{R}$.
1. Every positive $C^1$ periodic solution of eq. (5) on any circle $\mathbb{T}_L$ ($L > 0$) is $U \equiv V \equiv 1$ (more generally, any continuous positive periodic distributional solution on $\mathbb{T}_L$ lifts to a bounded uniformly continuous solution on $\mathbb{R}$ and is covered by part 2).
2. Every continuous uniformly bounded solution $(U, V)$ of eq. (5) in $\mathcal{D}'(\mathbb{R})$ with $0 < a \le U \le M$ that is uniformly continuous on $\mathbb{R}$ (with $V = BU$) satisfies $U \equiv V \equiv 1$.

**Proof.** Let $c \in \mathbb{R}$. We first establish a pointwise identity at every zero of $R$, which simultaneously resolves $c = 0$ and prepares the $c \neq 0$ analysis.

**Step 1: Pointwise identity at zeros of $R$ and immediate resolution of $c = 0$.**
Because $V = BU$ with $a \le U \le M$ continuous, $V \in C^2(\mathbb{R})$ and $R = c - \alpha V' \in C^1(\mathbb{R})$ with $R' = -\alpha V'' = -\alpha(V - U)$. Since $RU \in C(\mathbb{R})$ has continuous distributional derivative $(RU)' = U(U - 1) \in C(\mathbb{R})$ in $\mathcal{D}'(\mathbb{R})$, $RU$ belongs to $C^1(\mathbb{R})$ with classical derivative $(RU)'(x) = U(x)(U(x) - 1)$ everywhere. At any point $x_0 \in \mathbb{R}$ where $R(x_0) = 0$, the difference quotient
$$U(x_0)\big(U(x_0) - 1\big) = (RU)'(x_0) = \lim_{h \to 0}\frac{R(x_0 + h)U(x_0 + h) - 0}{h} = R'(x_0)U(x_0)$$
gives (upon dividing by $U(x_0) \ge a > 0$)
$$R'(x_0) = U(x_0) - 1, \qquad\text{equivalently}\qquad \beta U(x_0) + \alpha V(x_0) = 1, \qquad V''(x_0) = \frac{V(x_0) - 1}{\beta}. \tag{6}$$
If $c = 0$, choose $z_k \in \mathbb{R}$ with $V(z_k) \to \sup_{\mathbb{R}} V$. By uniform continuity and boundedness of $U$, Arzelà–Ascoli yields a translated subsequence $(U(\cdot + z_k), V(\cdot + z_k))$ converging locally uniformly to a continuous bounded solution $(\tilde U, \tilde V)$ of eq. (5) at $c = 0$ with $\tilde V = B\tilde U \in C^2(\mathbb{R})$ attaining its global maximum at $0$, so $\tilde V'(0) = 0$ (hence $\tilde R(0) = 0$) and $\tilde V''(0) \le 0$. By eq. (6), $\tilde V(0) = 1 + \beta\tilde V''(0) \le 1$, so $\sup_{\mathbb{R}} V \le 1$. Repeating with a minimizing sequence for $\inf_{\mathbb{R}} V$ gives $\inf_{\mathbb{R}} V \ge 1$. Hence $V \equiv 1$ and $U = V - V'' \equiv 1$.

Assume therefore $c \neq 0$; by reflection $x \mapsto -x$ (which sends $c \mapsto -c$, $W \mapsto -W$, $R \mapsto -R$), we may assume $c > 0$.

**Step 2: Exclusion of $R \le 0$ and positive lower bound $\inf_{\mathbb{R}} R > 0$.**
We first show that any continuous bounded solution $(U, V)$ of eq. (5) on $\mathbb{R}$ with $a \le U \le M$ cannot have $R(x) \le 0$ at any point:
- *No negative interval:* Suppose $R < 0$ on a maximal open interval $(x_1, x_2)$. Throughout $(x_1, x_2)$, $V' = (c - R)/\alpha > c/\alpha > 0$. Because $a \le V \le M$, the interval length is at most $\alpha(M - a)/c < \infty$, so both endpoints $x_1, x_2$ are finite with $R(x_1) = R(x_2) = 0$, $R'(x_1) \le 0$, and $R'(x_2) \ge 0$. From $R' = -\alpha V''$ and eq. (6), $R'(x_1) \le 0 \implies V''(x_1) \ge 0 \implies V(x_1) \ge 1$, while $R'(x_2) \ge 0 \implies V''(x_2) \le 0 \implies V(x_2) \le 1$. Yet $V' > c/\alpha > 0$ on $(x_1, x_2)$ forces $V(x_2) > V(x_1) \ge 1$, a contradiction.
- *No tangency zero:* Thus $R \ge 0$ everywhere. Suppose $R(x_0) = 0$. Then $x_0$ is a minimum of $R$, so $R'(x_0) = 0$, and eq. (6) gives $U(x_0) = V(x_0) = 1$. Since $V'(x_0) = c/\alpha > 0$, there exists $\delta > 0$ such that $V(x) < 1$ for all $x \in (x_0 - \delta, x_0)$. No zero of $R$ can lie in $(x_0 - \delta, x_0)$ (since any zero of $R \ge 0$ would again force $R' = 0$ and $V = 1$). Hence $R(x) > 0$ throughout $(x_0 - \delta, x_0)$, where $U = (RU)/R \in C^1((x_0 - \delta, x_0))$ and
  $$\frac{d}{dx}\!\left(\log U(x) - \frac{\beta}{\alpha}\log R(x)\right) = \frac{V(x) - 1}{R(x)} < 0 \qquad \forall x \in (x_0 - \delta, x_0). \tag{7}$$
  Integrating from $x_0 - \delta/2$ to $x \uparrow x_0$ keeps $\log U(x) - \frac{\beta}{\alpha}\log R(x)$ bounded above, contradicting $\log U(x) \to 0$ and $-\frac{\beta}{\alpha}\log R(x) \to +\infty$ as $x \uparrow x_0$.

Hence $R(x) > 0$ everywhere for every continuous solution $(U, V)$ of eq. (5) with $a \le U \le M$. For a uniformly continuous solution $(U, V)$ on $\mathbb{R}$, if $\inf_{\mathbb{R}} R = 0$, choose $z_k \in \mathbb{R}$ with $R(z_k) \to 0$; by Arzelà–Ascoli, a translated subsequence $(U(\cdot + z_k), V(\cdot + z_k))$ converges locally uniformly to a continuous bounded solution $(\tilde U, \tilde V)$ of eq. (5) with $\tilde R(0) = 0$, contradicting what was just proved. Therefore $r_0 := \inf_{\mathbb{R}} R > 0$.

**Step 3: Exact monotone flux.**
Since $R \ge r_0 > 0$, eq. (5) implies $U \in C^1(\mathbb{R})$. Let $h(U) := U - 1 - \log U$ and define the bounded flux
$$\mathcal{J}(x) := h(U(x)) - \big(V(x) - 1\big)\log\!\left(\frac{R(x)}{c}\right). \tag{8}$$
Differentiating $\mathcal{J}$ using $h(U)' = (U - 1)(\log U)' = (U - 1)(\beta(U - 1) + \alpha(V - 1))/R$ and $R'/R = \alpha(U - V)/R$ gives the exact cancellation of the cross term $\alpha(U - 1)(V - 1) + \alpha(V - 1)(V - U) = \alpha(V - 1)^2$:
$$\mathcal{J}'(x) = \frac{\beta\big(U(x) - 1\big)^2 + \alpha\big(V(x) - 1\big)^2}{R(x)} - W(x)\log\!\left(1 - \frac{\alpha W(x)}{c}\right). \tag{9}$$
For every $W$ with $1 - \alpha W/c = R/c > 0$, the second term $-W\log(1 - \alpha W/c)$ is nonnegative (vanishing only at $W = 0$). Hence $\mathcal{J}'(x) \ge 0$ everywhere.
- On $\mathbb{T}_L$, periodicity forces $\int_{\mathbb{T}_L} \mathcal{J}'(x)\,dx = 0$, so $U \equiv V \equiv 1$.
- On $\mathbb{R}$, boundedness of $\mathcal{J}$ and $R \le c + \alpha\|W\|_\infty$ imply $(U - 1)^2 + (V - 1)^2 \in L^1(\mathbb{R})$. By uniform continuity of $U$ and $V$, we have $(U(x), V(x)) \to (1, 1)$ as $x \to \pm\infty$, and hence $W = K' * (U - 1) \to 0$ as $x \to \pm\infty$ by dominated convergence against $K' \in L^1(\mathbb{R})$. Thus $\lim_{x \to \pm\infty}\mathcal{J}(x) = 0$. Monotonicity $\mathcal{J}' \ge 0$ forces $\mathcal{J} \equiv 0$, hence $\mathcal{J}' \equiv 0$ and $U \equiv V \equiv 1$. $\square$

---

## 3. Exact viscous wave-speed bound and all-speed large-$\lambda$ rigidity

**Theorem 2 (Exact viscous wave-speed identity and uniform speed bound).**
Let $0 < \alpha < 1$, $\lambda > 0$, $L > 0$, and let $U > 0$ be any classical $L$-periodic traveling-wave solution of eq. (1) with speed $c \in \mathbb{R}$. With $W := V'$,
$$c \int_{\mathbb{T}_L} \big(W^2 + (W')^2\big)\,dx = \left(1 + \frac{\alpha}{2}\right)\int_{\mathbb{T}_L} W^3\,dx + (1 + \alpha)\int_{\mathbb{T}_L} W (W')^2\,dx. \tag{10}$$
In particular, if $U$ is nonconstant with $0 < a \le U \le M$, then using the ceiling $\max U \le 1/\beta$ from Lemma 1(1),
$$|c| \le (1 + \alpha)\|V'\|_\infty \le \frac{(1 + \alpha)(\min(M, 1/\beta) - a)}{2} < \frac{1 + \alpha}{2\beta}. \tag{11}$$

**Proof.** Multiply eq. (1) by $W = V'$ and integrate over $\mathbb{T}_L$, substituting $U = V - W'$:
- Left-hand side: $-c\int U' W = c\int U W' = c\int (V - W') W' = -c\int (W^2 + (W')^2)$.
- Diffusion: $\varepsilon\int U'' W = -\varepsilon\int U' W' = -\varepsilon\int U'(V - U) = -\varepsilon\int U' V = +\varepsilon\int U W = \varepsilon\int (V - W') W = 0$.
- Chemotaxis: $-\alpha\int (UW)' W = \alpha\int U W W' = \alpha\int (V - W') W W' = -\frac{\alpha}{2}\int W^3 - \alpha\int W(W')^2$.
- Logistic reaction: $\int U(1 - U) W = \int (V - W') W - \int (V^2 - 2VW' + (W')^2) W = 2\int V W W' - \int W(W')^2 = -\int W^3 - \int W(W')^2$.

Collecting all terms and multiplying by $-1$ proves eq. (10). Since $W$ is not identically zero for nonconstant $U$ and $1 + \alpha/2 < 1 + \alpha$, triangle inequality yields $|c|\int(W^2 + (W')^2) \le (1 + \alpha)\|W\|_\infty\int(W^2 + (W')^2)$, giving eq. (11). $\square$

---

**Theorem 3 (All-speed 1D large-$\lambda$ traveling-wave rigidity with a common floor).**
Fix $0 < \alpha < 1$ and $a \in (0, 1)$. There exists $\Lambda(\alpha, a) > 0$ (independent of both the period $L > 0$ and the wave speed $c \in \mathbb{R}$) such that for every $\lambda > \Lambda(\alpha, a)$, every $L > 0$, and every $c \in \mathbb{R}$, the only positive classical $L$-periodic traveling-wave solution of eq. (1) satisfying $\min U \ge a$ is the constant equilibrium $U \equiv 1$.

**Proof.** Suppose for contradiction that there exists a sequence of nonconstant positive classical periodic traveling waves $(U_n, V_n, c_n, L_n)$ of eq. (1) with $\min U_n \ge a$ and $\lambda_n = \varepsilon_n^{-1} \to \infty$. By Lemma 1, $a \le U_n \le M := 1/\beta$, $\|V_n - 1\|_\infty \ge \delta := \beta^2/\alpha$, and $H_n = \log U_n$ satisfies the uniform Hölder bound $|H_n(x) - H_n(y)| \le A|x - y|^\gamma$ on $\mathbb{R}$. By Theorem 2, $|c_n| \le (1 + \alpha)(M - a)/2$.

Translate each wave so that $x = 0$ realizes a signal extremum $|V_n(0) - 1| = \|V_n - 1\|_\infty \ge \delta$. Passing to a subsequence via Arzelà–Ascoli, $c_n \to c_* \in \mathbb{R}$ and $(U_n, V_n, V_n', V_n'') \to (U, V, V', V'')$ locally uniformly on $\mathbb{R}$, where $a \le U \le M$, $H = \log U$ satisfies $|H(x) - H(y)| \le A|x - y|^\gamma$ (hence $U$ is uniformly continuous on $\mathbb{R}$), $V = BU$ (by dominated convergence against $\frac{1}{2}e^{-|z|}$), and $|V(0) - 1| \ge \delta > 0$ (so $U$ is nonconstant). Testing eq. (1) against $\phi \in C_c^\infty(\mathbb{R})$ and integrating the diffusion term by parts twice ($\varepsilon_n \int U_n \phi'' \to 0$) shows that $(U, V)$ solves eq. (5) in $\mathcal{D}'(\mathbb{R})$ with speed $c_* \in \mathbb{R}$.

By Theorem 1(2) (which covers both $c_* = 0$ and $c_* \neq 0$), $U \equiv V \equiv 1$, contradicting $|V(0) - 1| \ge \delta > 0$. $\square$

---

## 4. Exact algebraic verification

```bash
.venv/bin/python -I verification/spacetime-and-rigidity-20261128/verify_spacetime_and_rigidity.py --output /tmp/spacetime_receipt.json
```
