# Exact coefficient improvements: 15 October 2026

`arithmetic.json` is the frozen checker's reconstruction of the selected endpoints $1563/2000$ and $403/500$. It contains 22 continuous-domain checks over 392 complete-cover rectangles.

`all-d-07815-review.json` and `d-le-4-0806-review.json` record independent reconstruction with `Fraction`. The accompanying program uses the Legendre recurrence and its own polynomial and Bernstein routines. It checks the reported cover, all exact leaf bounds, and coefficient, checker and contract hashes.

Run from the repository root:

```sh
python -m checker certificates/all-d-07815 certificates/d-le-4-0806 --output verification/alpha-search-20261015/fresh.json
python verification/alpha-search-20261015/independent_receipt_review.py certificates/all-d-07815 --repo . --report verification/alpha-search-20261015/fresh.json --out verification/alpha-search-20261015/fresh-all-review.json
python verification/alpha-search-20261015/independent_receipt_review.py certificates/d-le-4-0806 --repo . --report verification/alpha-search-20261015/fresh.json --out verification/alpha-search-20261015/fresh-four-review.json
```

The [AI review record](../../docs/reviews/alpha-search-20261015.md) states reviewer identities, shared sources and analytic scope. The [proof supplement](../../theory/alpha-search-20261015.md) gives the endpoint argument.
