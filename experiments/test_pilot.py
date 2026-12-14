"""Tests for the synthetic cleaning and verification experiment."""
import unittest
from copy import deepcopy

from run_pilot import (
    VARIANTS, analyst, check_independently, clean, equal, evaluate, tasks
)
from final_evaluation import summary_by_split


class TestPilot(unittest.TestCase):
    def test_task_split_and_number_of_rows(self):
        data = tasks()
        self.assertEqual(len(data), 20)
        self.assertEqual(sum(t["split"] == "dev" for t in data), 5)
        self.assertEqual(sum(t["split"] == "test" for t in data), 15)
        self.assertTrue(all(len(t["rows"]) == 12 for t in data))

    def test_dataset_is_reproducible(self):
        self.assertEqual(tasks(), tasks())

    def test_cleaning_does_not_change_input(self):
        original = tasks()[0]["rows"]
        snapshot = deepcopy(original)
        cleaned, changes = clean(original, True, True)
        self.assertEqual(original, snapshot)
        self.assertGreater(changes, 0)
        self.assertIsNot(cleaned[0], original[0])

    def test_full_clean_matches_checker(self):
        for task in tasks():
            cleaned, _ = clean(task["rows"], True, True)
            self.assertTrue(equal(
                analyst(task, cleaned),
                check_independently(task, task["rows"])
            ), task["id"])

    def test_checker_has_no_reference_access(self):
        task = tasks()[7]
        before = check_independently(task, task["rows"])
        task["expected"] = -9999
        self.assertEqual(before, check_independently(task, task["rows"]))

    def test_all_conditions_produce_task_results(self):
        records = [evaluate(task, variant) for task in tasks() for variant in VARIANTS]
        self.assertEqual(len(records), 160)
        self.assertEqual(len({r["variant"] for r in records}), 8)

    def test_checker_flags_unreliable_answers(self):
        checked = [evaluate(task, VARIANTS[4]) for task in tasks()]
        self.assertEqual(sum(r["flagged"] for r in checked), 19)
        self.assertEqual(sum(r["unflagged_error"] for r in checked), 0)

    def test_cleaning_fixes_formatting_cases(self):
        for task in tasks():
            self.assertTrue(evaluate(task, VARIANTS[3])["accepted_correct"], task["id"])

    def test_repair(self):
        for task in tasks():
            self.assertTrue(evaluate(task, VARIANTS[6])["accepted_correct"], task["id"])

    def test_summary_counts(self):
        predictions = [evaluate(t, v) for t in tasks() for v in VARIANTS]
        all_rows = summary_by_split(predictions, "all")
        self.assertEqual(len(all_rows), 8)
        self.assertTrue(all(row["n_tasks"] == 20 for row in all_rows))
        self.assertEqual(all_rows[0]["accepted_correct"], 1)
        self.assertEqual(all_rows[3]["accepted_correct"], 20)
        self.assertEqual(all_rows[4]["flagged"], 19)


if __name__ == "__main__":
    unittest.main()
