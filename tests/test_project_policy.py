"""Regression tests for metadata and retained-history acceptance attacks.

These fixtures exercise policy only. They are deliberately not PDE witnesses
and never invoke the arithmetic checker or candidate Python code.
"""

import copy
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from tools.pr_policy import violations
from tools.project_status import CONTRACT, validate


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value))


def read_json(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ProjectPolicyTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        root = Path(self.temporary.name)
        self.base, self.candidate = root / "base", root / "candidate"
        (self.base / "docs").mkdir(parents=True)
        (self.base / "docs/contract.md").write_text("Fixed mathematical contract.\n")
        (self.base / "docs/errata.md").write_text("Preserved correction.\n")
        (self.base / "docs/review.md").write_text("PDE review is pending.\n")
        (self.base / "theory").mkdir()
        (self.base / "theory/original.tex").write_text("Original imported proof.\n")
        write_json(self.base / "archive/import-manifest.json", {"files": [{
            "path": "theory/original.tex", "sha256": digest(self.base / "theory/original.tex")
        }]})
        records, items = [], []
        contract_hash = digest(self.base / "docs/contract.md")
        for name, track, alpha in (("baseline-all", "all", "781/1000"), ("baseline-four", "4", "161/200")):
            path = f"certificates/{name}/coefficients.json"
            write_json(self.base / path, {"alpha": alpha, "dimension_bound": track})
            record = {
                "id": name, "track": track, "alpha_max": alpha, "coefficient_path": path,
                "coefficients_sha256": digest(self.base / path), "contract_id": CONTRACT,
                "lambda_range": "lambda > 0", "initial_data": "BUC(R^d), positive spatial infimum",
                "solution_class": "global bounded classical solution", "arithmetic_status": "algebra-certified",
                "pde_review_status": "pending", "pde_review_record": "docs/review.md",
                "receipt_path": "verification/retained.json",
            }
            records.append(record)
            items.append({
                "certificate": name, "contract_id": CONTRACT, "status": "algebra-certified",
                "pde_reviewed": False, "dimension_bound": track, "alpha_max": alpha,
                "coefficients_sha256": record["coefficients_sha256"], "contract_sha256": contract_hash,
            })
        write_json(self.base / "results/registry.json", {
            "schema_version": 1, "contract_id": CONTRACT, "contract_sha256": contract_hash,
            "selected": {"all": "baseline-all", "4": "baseline-four"}, "results": records,
        })
        self.report = {"contract_id": CONTRACT, "status": "algebra-certified", "pde_reviewed": False,
                       "failures": [], "certificates": items}
        write_json(self.base / "verification/retained.json", self.report)
        self.fresh_report = root / "trusted-fresh.json"
        write_json(self.fresh_report, self.report)
        shutil.copytree(self.base, self.candidate)

    def registry(self):
        return read_json(self.candidate / "results/registry.json")

    def test_unchanged_baseline_matches_fresh_report(self):
        self.assertEqual(violations(self.base, self.candidate), [])
        self.assertEqual(len(validate(self.candidate, self.fresh_report)), 2)

    def test_fake_witness_path_cannot_borrow_a_forged_receipt(self):
        registry = self.registry()
        record = registry["results"][0]
        record["coefficient_path"] = "search/fake.json"
        record["alpha_max"] = "999/1000"
        write_json(self.candidate / "search/fake.json", {"alpha": "999/1000", "dimension_bound": "all"})
        record["coefficients_sha256"] = digest(self.candidate / "search/fake.json")
        receipt = copy.deepcopy(self.report)
        receipt["certificates"][0].update(alpha_max="999/1000", coefficients_sha256=record["coefficients_sha256"])
        write_json(self.candidate / "results/registry.json", registry)
        write_json(self.candidate / "verification/retained.json", receipt)
        with self.assertRaisesRegex(ValueError, "coefficient_path must be"):
            validate(self.candidate)

    def test_forged_retained_receipt_disagrees_with_real_fresh_result(self):
        registry = self.registry()
        record = registry["results"][0]
        record["alpha_max"] = "999/1000"
        coefficient_path = self.candidate / record["coefficient_path"]
        write_json(coefficient_path, {"alpha": "999/1000", "dimension_bound": "all"})
        record["coefficients_sha256"] = digest(coefficient_path)
        forged = copy.deepcopy(self.report)
        forged["certificates"][0].update(alpha_max="999/1000", coefficients_sha256=record["coefficients_sha256"])
        write_json(self.candidate / "results/registry.json", registry)
        write_json(self.candidate / "verification/retained.json", forged)
        # Retained receipts alone assert metadata consistency, never a new check.
        self.assertEqual(len(validate(self.candidate)), 2)
        with self.assertRaisesRegex(ValueError, "fresh report scope mismatch"):
            validate(self.candidate, self.fresh_report)

    def test_fresh_item_status_and_contract_hash_are_checked(self):
        for field, value, message in (("status", "not-certified", "not algebra-certified"),
                                      ("contract_sha256", "0" * 64, "contract mismatch")):
            with self.subTest(field=field):
                fresh = copy.deepcopy(self.report)
                fresh["certificates"][0][field] = value
                write_json(self.fresh_report, fresh)
                with self.assertRaisesRegex(ValueError, message):
                    validate(self.candidate, self.fresh_report)

    def test_invalid_record_id_is_rejected(self):
        registry = self.registry()
        registry["results"][0]["id"] = "../fake"
        write_json(self.candidate / "results/registry.json", registry)
        with self.assertRaisesRegex(ValueError, "invalid result ID"):
            validate(self.candidate)

    def test_existing_review_status_or_record_removal_requires_review(self):
        original = self.registry()
        promoted = copy.deepcopy(original)
        promoted["results"][0]["pde_review_status"] = "reviewed"
        write_json(self.candidate / "results/registry.json", promoted)
        self.assertTrue(any("retained result baseline-all" in item for item in violations(self.base, self.candidate)))
        removed = copy.deepcopy(original)
        removed["results"].pop(0)
        write_json(self.candidate / "results/registry.json", removed)
        self.assertTrue(any("retained result baseline-all" in item for item in violations(self.base, self.candidate)))

    def test_new_record_must_be_pending_but_selected_result_can_change(self):
        registry = self.registry()
        record = copy.deepcopy(registry["results"][0])
        record.update(id="new-all", coefficient_path="certificates/new-all/coefficients.json")
        registry["results"].append(record)
        registry["selected"]["all"] = "new-all"
        write_json(self.candidate / "results/registry.json", registry)
        self.assertEqual(violations(self.base, self.candidate), [])
        record["pde_review_status"] = "reviewed"
        write_json(self.candidate / "results/registry.json", registry)
        self.assertTrue(any("new result new-all must have PDE review pending" in item
                            for item in violations(self.base, self.candidate)))

    def test_rewriting_import_and_its_manifest_does_not_rewrite_history(self):
        source = self.candidate / "theory/original.tex"
        source.write_text("Replaced proof and assumptions.\n")
        manifest = read_json(self.candidate / "archive/import-manifest.json")
        manifest["files"][0]["sha256"] = digest(source)
        write_json(self.candidate / "archive/import-manifest.json", manifest)
        rejected = violations(self.base, self.candidate)
        self.assertTrue(any("theory/original.tex" in item for item in rejected))
        self.assertTrue(any("archive/import-manifest.json" in item for item in rejected))

    def test_existing_witness_and_errata_remain_protected(self):
        (self.candidate / "docs/errata.md").write_text("Deleted the correction.\n")
        write_json(self.candidate / "certificates/baseline-all/coefficients.json", {"alpha": "1/2"})
        rejected = violations(self.base, self.candidate)
        self.assertIn("docs/errata.md", rejected)
        self.assertTrue(any("certificates/baseline-all/coefficients.json" in item for item in rejected))

    def test_rewriting_a_milestone_and_its_manifest_is_rejected(self):
        for root in (self.base, self.candidate):
            source = root / "milestones/00-test/source/proof.tex"
            source.parent.mkdir(parents=True)
            source.write_text("Original historical proof.\n")
            write_json(root / "history/index.json", {"milestones": [{
                "id": "00-test", "pde_review_status": "pending",
                "source_files": [{"path": "milestones/00-test/source/proof.tex", "sha256": digest(source)}]
            }]})
        source = self.candidate / "milestones/00-test/source/proof.tex"
        source.write_text("Replaced proof.\n")
        index = read_json(self.candidate / "history/index.json")
        index["milestones"][0]["source_files"][0]["sha256"] = digest(source)
        write_json(self.candidate / "history/index.json", index)
        rejected = violations(self.base, self.candidate)
        self.assertTrue(any("retained milestone changed" in p for p in rejected))
        self.assertTrue(any("retained historical source changed" in p for p in rejected))

    def test_history_can_append_but_cannot_self_promote_pde_review(self):
        for root in (self.base, self.candidate):
            write_json(root / "history/index.json", {"milestones": []})
        record = {"id": "00-new", "pde_review_status": "pending"}
        write_json(self.candidate / "history/index.json", {"milestones": [record]})
        self.assertEqual(violations(self.base, self.candidate), [])
        record["pde_review_status"] = "reviewed"
        write_json(self.candidate / "history/index.json", {"milestones": [record]})
        self.assertTrue(any("new milestone must have PDE review pending" in p
                            for p in violations(self.base, self.candidate)))


if __name__ == "__main__":
    unittest.main()
