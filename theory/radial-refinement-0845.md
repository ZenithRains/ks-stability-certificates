# Radial refinement to alpha 169/200 in dimensions at most three

Research date: 2026-10-15. The record increases the three-dimensional endpoint from $21/25=0.84$ to $169/200=0.845$, an increment of $1/200$. It uses the established [radial-kernel contract](../docs/contract-radial.md).

For the normalized logistic Keller–Segel system on $\mathbb R^d$, $1\le d\le3$, every $\lambda>0$, and every $0<\alpha\le169/200$, the analytic criterion gives uniform exponential stabilization for global bounded classical solutions with $u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$:

$$\|u(t)-1\|_\infty+\|v(t)-1\|_{W^{1,\infty}}\le Ce^{-\omega t},\qquad t\ge1.$$

The [fixed coefficient record](../certificates-radial/d-le-3-0845/coefficients.json) uses a degree-sixteen rational dual polynomial and exponent $\beta=4$. Exact pole cancellation and factorial moments give the signal bound $\mathcal Q_\alpha\ge Kv^2$, with $K=1791/2000$. At the endpoint, the exact dual norm satisfies $K<1-\alpha/2+1/J$. The strict comparison rectangle is

$$a=\frac{181863}{500000},\qquad V=\frac{223359}{200000},\qquad M=\frac{223441}{50000}.$$

The comparison margins are

| Exact quantity | Positive margin |
| --- | --- |
| $K-\alpha$ | $101/2000$ |
| $K-V^{-1}$ | $35969/446718000$ |
| $K-\alpha/[1-(1-\alpha)a]$ | $2784377/188724494000$ |
| $M-(1-\alpha a)/(1-\alpha)$ | $1557/15500000$ |

The new fixed $C^2$ density entropy and signal multiplier use the established Legendre recipe. Both density branches satisfy $h(1)=h'(1)=0$ and $h''(1)=1$. Their certified margins are $h''\ge10^{-6}$, $G'\ge10^{-6}$ and joint quadratic dissipation at least $10^{-6}[(u-1)^2+(v-1)^2]$. The translated weighted entropy argument supplies the stated exponential decay; affine signal comparison and multiplier scaling cover every smaller positive alpha.

The [fresh arithmetic receipt](../verification/continuation-20261015/d3-0845-arithmetic.json) records all 11 continuous-domain checks, 228 certified leaves and maximum subdivision depth 14. Its archived cover matches complete recomputation. It binds the coefficient bytes, own and shared checker sources, and the mathematical contract. Collaborating AI agents derived and reviewed the mechanism separately; external PDE review has status `pending`.

Reproduce the complete acceptance check with

```bash
python -m checker_radial certificates-radial/d-le-3-0845 \
  --output verification/continuation-20261015/d3-0845-arithmetic.json
```
