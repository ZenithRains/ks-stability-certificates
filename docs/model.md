# Model and scope

The physical system on $\mathbb R^d$ is

$$
 n_t=\Delta n-\chi\nabla\cdot(n\nabla c)+\lambda n-\mu n^2,
 \qquad (I-\Delta)c=n.
$$

Set $u=\mu n/\lambda$, $v=\mu c/\lambda$ and $\alpha=\chi/\mu$.
In the original space and time variables, the normalized density equation is

$$
 u_t=\Delta u-\alpha\lambda\nabla\cdot(u\nabla v)+\lambda u(1-u),
 \qquad v=(I-\Delta)^{-1}u.
$$

The research target is uniform exponential stabilization throughout
$0<\alpha<1$ and $\lambda>0$ for global bounded classical solutions with
$u_0\in BUC(\mathbb R^d)$ and $\inf u_0>0$. Each milestone states its sufficient
conditions. Historical mechanisms use their archived verification programs;
the final two joint-entropy witnesses use the [frozen contract](contract.md).

The general-data track uses the initial-data class above and the uniform norm
for the density deviation. Entry and spatial-scale results specify their own
conditions and can include initial densities with zeros. Literature statements
record their spatial domains and boundary conditions.

Original proofs are preserved in each milestone's `source/` directory. The
frozen contract requires a positive lower bound for the entropy's second
derivative, satisfied by the accepted witnesses. The
[AI review, Section 6](reviews/pde-20261015.md#6-对-e001-的精确澄清) supplies
the quadratic entropy comparison from the full joint criterion.
