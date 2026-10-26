# Independent review: mismatch windows and entire-trajectory reduction

Review date: 2026-10-26. Review type: independent AI analytic review.

Reviewed proof: `mismatch-window-and-entire-reduction.md`.

Reviewed SHA256: `8c5f0959266902d3adda1f6c2a4b2085b13971bc08a3d63b0810c6df0150be99`.

Verdict: **PASS for the stated conditional entry, occupation, and entire-trajectory results.** The proof does not establish the all-data Liouville hypothesis or a new general-data coefficient endpoint. External independent PDE review remains a separate status.

## 1. Model and quantifiers

The note uses physical normalized time, with

\[
u_t=\Delta u-\alpha\lambda\operatorname{div}(u\nabla v)
       +\lambda u(1-u),\qquad v=(I-\Delta)^{-1}u.
\]

Its parameters are fixed \(d\ge1\), \(\lambda>0\), and \(\alpha\in[0,1]\). The domain is the whole space or one fixed flat torus. The trajectory has BUC initial density and a common positive lower bound and finite upper bound \(a\le u\le M\), enlarged harmlessly so that \(a\le1\le M\). The endpoint \(\alpha=1\) retains these bounds as hypotheses. This is stated correctly.

There are three different uses of bounds:

- The explicit entry time depends on the density floor and the existing local-basin radius, independently of the finite upper bound.
- The occupation-time lower bound additionally uses \(M-a\) as a pointwise ceiling for mismatch.
- The translated compactness argument uses common trajectory bounds and fixed growth rate. It does not assert compactness uniformly as growth tends to infinity.

These dependencies are preserved through the statements.

## 2. Exact logarithmic equation and whole-space comparison

Independent division of the density equation by \(u\), using \(\Delta v=v-u\), gives

\[
h_t=\Delta h+|\nabla h|^2-\alpha\lambda\nabla v\cdot\nabla h
       +\lambda(1-e^h)+\alpha\lambda(u-v),\qquad h=\log u.
\]

The logarithmic restoring coefficient
\(A(h)=(e^h-1)/h=\int_0^1e^{\theta h}\,d\theta\) is at least \(a\) on the actual solution range. Treating \(\alpha\lambda\nabla v-\nabla h\) as the given drift yields the linear input estimate in Proposition 1. The positive quadratic gradient term is retained in this drift; it is not dropped from the lower-barrier argument.

On any positive-time strip the drift is bounded: the resolvent gradient has an integrable kernel, parabolic smoothing bounds \(\nabla u\), and division by \(u\ge a\) bounds \(\nabla h\). The bounded whole-space parabolic comparison principle therefore applies. An unbounded spatial domain does not require attainment of a supremum. The BUC continuity explicitly stated in the final version permits passage to a start time of zero.

One pitfall was checked: the lower linear relation \(1-e^{-r}\ge ar\) is not valid for all arbitrary barrier heights \(r\). The final proof does not use that false unrestricted relation; its linear argument evaluates \(A(h)\) only on the true solution range.

## 3. Two nonlinear barriers and the explicit time

The two restoring functions are

\[
F_+(r)=-\lambda(e^r-1),\qquad
F_-(r)=-\lambda(1-e^{-r}).
\]

Both are decreasing for \(r\ge0\). Their displayed free solutions satisfy their ODEs and initial values exactly. If \(P=\alpha\lambda\int\eta\ge0\), monotonicity gives

\[
(p_\pm+P)'=F_\pm(p_\pm)+P'
                  \ge F_\pm(p_\pm+P)+P'.
\]

Thus \(p_++P\) and \(-p_--P\) give valid upper and lower logarithmic barriers. This argument keeps the nonlinear restoring term and introduces no factor \(a^{-1}\) in the waiting-time scale.

The upper free branch satisfies
\(p_+(T)\le-\log(1-e^{-\lambda T})\), so the final threshold can be independent of \(M\). Write \(D=\sqrt{1+\delta}-1>0\), \(\sigma=\log(1+\delta)\), and

\[
T=\lambda^{-1}\log\left(2+\frac1{aD}\right),
\qquad b=\frac\sigma{2\lambda}.
\]

Independent algebra gives

\[
e^{-\lambda T}=\frac{aD}{1+2aD},
\quad
D-(a^{-1}-1)e^{-\lambda T}
  =\frac{aD(1+2D)}{1+2aD}>0,
\]

and

\[
\frac D{1+D}-e^{-\lambda T}
 =\frac{D(1-a+aD)}{(1+D)(1+2aD)}>0.
\]

Both free logarithmic branches are consequently strictly less than \(\sigma/2\). A window integral at most \(b\) supplies input at most \(\alpha\sigma/2\le\sigma/2\). This proves strict entry into the existing radius-\(\delta\) attraction ball, including \(\alpha=1\) under the assumed bounds.

The homogeneous logistic example verifies that, with fixed \(\delta\), a waiting-time guarantee must have at least logarithmic growth in \(1/a\). Its first entry time is exactly the expression stated in the proof. This checks the claimed order, not optimality of the numerical prefactor or additive constant.

The weighted linear criterion uses its own alternative time \(T_{\rm lin}\). The final text correctly avoids asserting that either waiting time or input estimate universally dominates the other.

## 4. Time scaling

All formulas above use physical time. With reaction time \(\tau=\lambda t\), the window length is \(\lambda T\), and its mismatch budget becomes

\[
\int_{\lambda s}^{\lambda(s+T)}
 \|u(\tau/\lambda)-v(\tau/\lambda)\|_\infty\,d\tau
 \le \sigma/2.
\]

The logarithmic input coefficient is then \(\alpha\), not \(\alpha\lambda\). This conversion confirms the factors of \(\lambda\) in the physical-time statement. The local-basin exponential rate is also used in physical time consistently.

## 5. Occupation-time necessity

Failure of uniform convergence excludes entry into the local basin at every finite time. The contrapositive of the entry theorem therefore forces \(\int_s^{s+T}\eta>b\) for every start time \(s\ge0\), not merely along a sequence of windows.

Since \(0\le\eta\le H=M-a\), setting \(\eta_0=b/(2T)\) gives

\[
\int_s^{s+T}\eta
\le \eta_0T+H\,|\{r\in[s,s+T]:\eta(r)>\eta_0\}|.
\]

The strict occupation lower bound follows. It counts times of large global resolvent mismatch. It does not identify those times with growth of a selected entropy, fix the spatial location of mismatch, or bound the duration of one connected growth episode. The note states these distinctions.

## 6. Backward entire-time test

For an entire bounded positive solution, a sequence of low-budget windows tending to negative infinity puts the solution into the same local basin at increasingly early times. Applying the uniform local decay estimate to any fixed later time and sending those entry times backward proves that the solution equals one.

The contrapositive means that a nonconstant entire solution has no low-budget window sufficiently far in the past. Tiling complete windows before a fixed \(S_0<\min\{S,0\}\) then proves the lower backward average. A single entry at a finite time does not imply that the entire solution was constant; the proof correctly uses arbitrarily early entries.

## 7. Compactness and the nontrivial witness

From every late window select a time with \(\eta>\eta_0\), followed by a spatial point where the mismatch is at least \(\eta_0/2\). Center both time and space at that pair. This preserves a pointwise witness rather than relying on continuity of a whole-space supremum under local convergence.

At fixed \(d,\lambda,\alpha,a,M\), bounded flux in the mild heat formulation gives positive-time parabolic Hölder control. Elliptic regularity for \(v\), followed by the expanded parabolic equation for \(u\), permits a standard bootstrap and local smooth compactness. The constants are invariant under translations. Since the selected times tend to infinity, every fixed negative-time cylinder eventually lies inside the original forward interval.

Passing the nonlocal relation to the limit requires a separate check. The final proof supplies it: truncate the integrable resolvent kernel, pass to the limit on the bounded convolution region, and bound the remaining tail uniformly by the common density ceiling. This establishes \(V=BU\), rather than only the local elliptic equation. Local convergence then preserves the origin mismatch witness. Since \(B\) fixes spatial constants, the limiting entire trajectory is spatially nonconstant at time zero.

No assertion is made that all global-norm window inequalities survive the same translated limit. That stronger assertion is unnecessary for the stated reduction.

## 8. Conditional Liouville closure and uniform entry

The sufficient closure is valid: uniqueness of the bounded positive entire trajectory in the fixed class rules out the preceding witnessed limit. It therefore implies uniform convergence and subsequent exponential convergence for every forward trajectory in that class.

The claimed uniform first-entry time follows by the same compactness argument. If entry times were unbounded, choose whole forward trajectories avoiding the basin on increasingly long initial intervals. Each length-\(T\) window contained in such an interval has the budget obstruction, regardless of eventual convergence afterward. Late selected witnesses give a nonconstant entire limit, contradicting the Liouville hypothesis. Uniform bounds on the whole forward trajectories are needed here and are part of the stated class.

This verifies the reduction; it does not verify its Liouville hypothesis.

## 9. Earlier work and arithmetic scope

The source of milestone 12 / PR #13 was read directly at
<https://github.com/ZenithRains/ks-stability-certificates/blob/main/milestones/12-finite-time-entry/source/finite_time_entry.tex>.
It already proves logistic entry from a sufficiently small initial Lipschitz seminorm, with the permitted seminorm independent of the finite initial amplitude. Its scalar restoring mechanism is an explicit predecessor. The final note correctly identifies the present additions as arbitrary-window mismatch input, occupation necessity, the backward-time test, and the spatially witnessed entire reduction. The upper-amplitude-independent feature itself is not claimed as a first occurrence.

The new local radius through \(\alpha=1\) is a dependency on PR #66. PR #67 observes signal deviation from equilibrium at one time; this note instead observes density minus elliptic average over a time window. These are distinct sufficient conditions.

The accompanying standard-library checker was inspected. It verifies seven denominator-cleared polynomial identities and binds its receipt to the reviewed proof. The comparison, monotone-barrier construction, occupation quantifiers, and compactness are analytic claims assessed above; the polynomial receipt does not substitute for those arguments.

Checker SHA256: `69e145add02f800050f7378ac65c6ee9e1f3bc72f46492d25de1f914c22f5134`.

## 10. Publication content check

The companion literature files `time-window-literature-audit.md` and `source-index.json` contain the scientific model, public primary-source bibliographic information, theorem locations, and retrieval references. They contain no private conversation excerpts, credentials, optimizer dumps, or personal profile data. Their six principal source entries are well-formed. Their non-discovery statement is limited to the inspected sources and is not presented as an exhaustive priority determination.
