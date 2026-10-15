# Project information checklist

The README is the entry point for the mathematical problem, project goal,
current results, history, reproduction commands and contribution paths. The
following metadata completes the repository's external description as the
project develops. Status checked on 2026-10-15.

## GitHub About

The repository currently has no About description, homepage or topics.
Suggested description:

> Reproducible AI-assisted research on logistic Keller–Segel stability, with exact certificates, proof audits, and a PR history.

Suggested topics:

```text
keller-segel
chemotaxis
partial-differential-equations
stability
exact-arithmetic
computer-assisted-proofs
reproducible-research
ai-assisted-research
```

These are proposed metadata, not settings applied by this documentation PR.
A homepage can point to a future paper or project page when one exists.

## Authorship, AI assistance and citation

[ATTRIBUTION.md](../ATTRIBUTION.md) preserves the manuscripts' author metadata
and describes material AI assistance and reconstruction. An individual review
records its reviewer identity and shared tools. Future contributions should
add the assistance actually used and the checks actually performed.

Until a formal citation record is agreed, identify the repository title,
repository URL, release or commit SHA, and the milestone being used. Cite the
original papers for literature results.

For a future `CITATION.cff`, confirm the citation authors and order, preferred
names, any ORCID identifiers supplied by those authors, and the intended
citable release. Add a manuscript URL or DOI once available. These decisions
remain with the maintainers; no publication author list or DOI is invented here.

## License and access

The code and mathematical text currently have no selected license; see
[NOTICE.md](../NOTICE.md). The owners need to decide the permissions for code
and manuscripts and whether they should use separate licenses. Repository
visibility is private. Licensing and visibility are separate owner decisions.

## Continuing maintenance

| Information | Source to maintain |
| --- | --- |
| Current coefficient endpoints, scope and arithmetic bindings | [Result registry](../results/registry.json); regenerate the README table with `python tools/project_status.py` |
| Analytic reviews and corrections | Dated records in [docs/reviews/](reviews/), linked from the README |
| Original research chronology and source bytes | [History index](../history/index.json) and preserved milestones |
| New versions | Versioned release notes, referring to the exact code and proof snapshot |
| Next research questions | [Roadmap](roadmap.md) and focused issues or PRs |

Keep the README concise enough to orient a new reader. Put detailed proofs,
archival evidence and acceptance rules in their linked documents.
