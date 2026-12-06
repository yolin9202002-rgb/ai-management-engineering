import copy
import importlib
import json
import os
from pathlib import Path
import unittest


implementation = os.environ.get("LAB_IMPLEMENTATION", "improved")
if implementation not in {"baseline", "improved"}:
    raise ValueError("LAB_IMPLEMENTATION must be baseline or improved")
lab = importlib.import_module(f"{implementation}.register")
fixture = json.loads((Path(__file__).resolve().parents[1] / "fixtures/events.json").read_text(encoding="utf-8"))


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.register = copy.deepcopy(fixture["register"])
        self.event = copy.deepcopy(fixture["new_event"])

    def run_entry(self, entry, events, register=None, in_window=True):
        return entry(events, self.register if register is None else register, in_window=in_window)

    def test_T01_scheduled_valid(self):
        result, summary = self.run_entry(lab.scheduled, [self.event])
        self.assertEqual(result, self.register + [self.event])
        self.assertEqual(summary, {"added": 1, "duplicates": 0})

    def test_T02_manual_outside_window(self):
        result, summary = self.run_entry(lab.manual, [self.event], in_window=False)
        self.assertEqual(result, self.register + [self.event])
        self.assertEqual(summary, {"added": 1, "duplicates": 0})

    def test_T03_identical_repeat(self):
        result, summary = self.run_entry(lab.scheduled, [self.register[0].copy()])
        self.assertEqual(result, self.register)
        self.assertEqual(summary, {"added": 0, "duplicates": 1})

    def test_T04_conflicting_id(self):
        event = dict(self.register[0], completed_on="2025-03-01")
        with self.assertRaisesRegex(ValueError, "^event_conflict$"):
            self.run_entry(lab.scheduled, [event])
        self.assertEqual(self.register, fixture["register"])

    def test_T05_unknown_equipment_or_invalid_date(self):
        for event in (dict(self.event, equipment_id="UNKNOWN"), dict(self.event, completed_on="2025-02-29")):
            with self.subTest(event=event), self.assertRaisesRegex(ValueError, "^invalid_event$"):
                self.run_entry(lab.scheduled, [event])

    def test_T06_atomic_mixed_batch(self):
        events = [self.event, dict(self.event, event_id="E-003", completed_on="bad")]
        before = copy.deepcopy((events, self.register))
        with self.assertRaisesRegex(ValueError, "^invalid_event$"):
            self.run_entry(lab.scheduled, events)
        self.assertEqual((events, self.register), before)

    def test_T07_empty_batch(self):
        result, summary = self.run_entry(lab.scheduled, [])
        self.assertEqual(result, self.register)
        self.assertEqual(summary, {"added": 0, "duplicates": 0})

    def test_T08_entry_equivalence_and_no_mutation(self):
        events = [self.event]
        before = copy.deepcopy((events, self.register))
        self.assertEqual(self.run_entry(lab.scheduled, events), self.run_entry(lab.manual, events))
        self.assertEqual((events, self.register), before)

    def test_batch_duplicates_and_order_and_counts(self):
        third = dict(self.event, event_id="E-003")
        events = [self.event, self.event.copy(), third, self.register[0].copy()]
        result, summary = self.run_entry(lab.manual, events)
        self.assertEqual(result, self.register + [self.event, third])
        self.assertEqual(summary, {"added": 2, "duplicates": 2})

    def test_batch_conflict_is_atomic(self):
        events = [self.event, dict(self.event, completed_on="2025-02-21")]
        before = copy.deepcopy((events, self.register))
        with self.assertRaisesRegex(ValueError, "^event_conflict$"):
            self.run_entry(lab.manual, events)
        self.assertEqual((events, self.register), before)

    def test_invalid_event_shapes(self):
        bad = [dict(self.event, extra="x"), {"event_id": "x"}, dict(self.event, event_id=" "),
               dict(self.event, completed_on="2025-2-20"), dict(self.event, completed_on="0000-01-01"),
               dict(self.event, equipment_id=[]), None]
        for event in bad:
            with self.subTest(event=event), self.assertRaisesRegex(ValueError, "^invalid_event$"):
                self.run_entry(lab.scheduled, [event])

    def test_invalid_initial_register(self):
        invalid = [[self.register[0], self.register[0].copy()], [dict(self.event, completed_on="bad")], None]
        for register in invalid:
            with self.subTest(register=register), self.assertRaisesRegex(ValueError, "^invalid_register$"):
                lab.scheduled([], register, in_window=True)

    def test_invalid_batch(self):
        with self.assertRaisesRegex(ValueError, "^invalid_batch$"):
            self.run_entry(lab.scheduled, None)

    def test_result_owns_mutable_objects(self):
        events = [self.event]
        result, summary = self.run_entry(lab.scheduled, events)
        self.assertIsNot(result, self.register)
        self.assertIsNot(result[0], self.register[0])
        self.assertIsNot(result[1], self.event)
        result[0]["event_id"] = "changed"
        result[1]["event_id"] = "changed"
        self.assertEqual(self.register, fixture["register"])
        self.assertEqual(self.event, fixture["new_event"])
        self.assertEqual(summary, {"added": 1, "duplicates": 0})

    def test_input_unchanged_on_failure_for_both_entries(self):
        for entry in (lab.scheduled, lab.manual):
            events = [self.event, dict(self.event, equipment_id="UNKNOWN")]
            before = copy.deepcopy((events, self.register))
            with self.subTest(entry=entry.__name__), self.assertRaises(ValueError):
                self.run_entry(entry, events)
            self.assertEqual((events, self.register), before)


if __name__ == "__main__":
    unittest.main()
