# Keller–Segel: two refined coefficient ranges and a nonlocal-entropy test

## Proved statements

For the global bounded classical solution class on R^d, with bounded uniformly continuous initial densities bounded away from zero, uniform exponential stabilization holds under either condition:

- chi/mu <= 781/1000 in every dimension;
- chi/mu <= 161/200 in dimensions 1 through 4.

Both conditions allow every positive growth rate lambda. The decay constants may depend on dimension, coefficients and initial datum. `refined_stabilization.pdf` (8 pages) and its amsart source contain the analytic proof and every integer coefficient.

`normalized_nonlocal_entropy_growth.pdf` (3 pages) proves an independent statement. For each fixed positive p, a particular smooth positive periodic profile makes the nonlocal entropy divided by total mass initially increase on sufficiently long circles. The leading positive coefficient is an exact rational. This tests a candidate Lyapunov functional, not the convergence of PDE solutions.

## Reproduce the exact acceptance checks

Requires Python 3 and SymPy:

```sh
python verify_all.py
python verify_shape_moments.py
```

`verify_all.py` reconstructs both witnesses from the fixed JSON integer arrays. It checks normalization, all continuous-domain polynomial inequalities, the trace-square algebra, and the eventual-comparison bounds. `bernstein.py` implements rational Bernstein subdivision. The certificate JSON files record accepted rational subrectangles and coefficient lower bounds. No optimizer or floating-point input is used for acceptance.

The optional `check_growth_numerically.py` additionally requires NumPy. It checks the positive long-wave derivative using a Fourier discretization. Its output is diagnostic; the analytic asymptotic theorem and the exact rational moments provide the proof.

## Compile

```sh
latexmk -pdf refined_stabilization.tex
latexmk -pdf normalized_nonlocal_entropy_growth.tex
```

The sources use standard amsart and Latin Modern packages. The included PDFs have been rendered and inspected. Prior manuscripts and certificates were preserved.
