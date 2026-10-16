# Shifted positive-test comparison boxes

The shifted positive test yields stricter eventual comparison rectangles for
the one-dimensional normalized logistic Keller–Segel model. The scalar result
applies to every growth rate `lambda > 0`, global bounded classical solutions,
and `u_0 in BUC(R)` with positive infimum. It supplies the density and signal
rectangle on which a subsequent joint-entropy certificate can be sought.

The data contain rational test parameters and seven strict scalar feedback
stages. The replay computes all calibration constants from those data with
standard-library rational interval arithmetic.

| Endpoint alpha | Final density floor a | Final signal ceiling V | Final density ceiling M |
| --- | --- | --- | --- |
| `913/1000` | `534356721/1000000000` | `2610928161/2500000000` | `29432891599/5000000000` |
| `183/200` | `207603377/400000000` | `10446822749/10000000000` | `30888663247/5000000000` |

The exact compatibility margin extends each rectangle to every positive alpha
below its listed endpoint. Each record has its own square parameters and
shifted test.

## Reproduce the rational interval replay

From the repository root:

```sh
python verification/continuum-20261016/shifted-floor/replay_shifted_floor.py verification/continuum-20261016/shifted-floor/shifted-0913-descriptor.json --self-test --output verification/continuum-20261016/shifted-floor/shifted-0913-receipt.json
python verification/continuum-20261016/shifted-floor/replay_shifted_floor.py verification/continuum-20261016/shifted-floor/shifted-0915-descriptor.json --self-test --output verification/continuum-20261016/shifted-floor/shifted-0915-receipt.json
```

The output files are deterministic. Every receipt binds the descriptor and
replay source with SHA-256. No numerical library or network access is needed.
The descriptor fixes `S, P, R, A, B`, the initial floor, the seven stages, and
the final rectangle. The replay fixes 160-bit outward dyadic rounding and 160
positive Taylor terms.

For each exponential `exp(x)` with `0 <= x <= 40`, the positive partial sum is
a lower bound. The first omitted term divided by
`1 - x/(162)` is an upper bound for the omitted tail. This follows because all
subsequent consecutive term ratios are at most `x/(162)`. Rational interval
arithmetic encloses the partial sum and this tail, including every rounding
operation. Negative exponentials use reciprocal intervals. Integer square
roots enclose the discriminant's square root, with the squared endpoint
inequalities checked exactly.

The closed formulas compute intervals for the true boundary coefficient `C`
and norm `N`. The comparison then uses the lower endpoint of `C` and upper
endpoint of `N`. Since the signal is positive, both replacements decrease the
claimed capacity lower bound. Square remainders, initial entry, compatibility,
and every scalar comparison margin are evaluated as exact rational numbers.

The ten rejection controls cover negative and zero tests, an invalid shift,
an injected boundary coefficient, a negative square remainder, an invalid
initial floor, failed signal and density stages, and mismatched or invalid
terminal boxes. Elementary interval controls check square-root enclosure,
rigorous bounds on `exp(1)`, and reciprocal enclosure.

The smallest certified signal margins exceed `10^-9`; the smallest density
comparison margins exceed `10^-8`. The computed interval widths are below
`3e-47` for `C` and `5e-45` for `N`. Decimal summaries describe the exact
rational receipts.

## Historical zero-dual support

The archived `alpha=183/200` zero-dual certificate has a positive support point
at density

`44092622677/85000000000`.

The new floor is `207603377/400000000`, and the exact difference is positive:

`new a - old support minimum = 46189871/170000000000`.

The archived maximum supported signal also exceeds the new ceiling:

`old support maximum - new V = 252413/10000000000`.

The support-containment replay reads the archived dual and the new descriptor,
checks all positive support points using exact fractions, and records the two
excluded points. Run it with the repository-relative path to the archived
dual:

```sh
python verification/continuum-20261016/shifted-floor/audit_shifted_scope.py counterexamples/positive-potential-0915/dual.json verification/continuum-20261016/shifted-floor/shifted-0915-descriptor.json --output verification/continuum-20261016/shifted-floor/shifted-0915-scope-comparison.json
```

The historical zero bound applies to rectangles containing that support. The
new rectangle excludes two of its positive support points, so its continuous
entropy optimum remains a separate optimization question.

Arithmetic status: rational-interval certified scalar comparison rectangles.
The separate joint-entropy acceptance rules and existing coefficient records
retain their established scope. Analytic independent review is recorded with
the [associated theorem](../../../theory/shifted-floor-calibration.md).
