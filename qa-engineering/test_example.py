import unittest
from example import validate

class TraceabilityTests(unittest.TestCase):
    def setUp(self):
        self.case = {"id": "T1", "requirement": "R1", "expected": "Request rejected", "status": "NOT_EXECUTED"}

    def test_valid_design(self):
        self.assertEqual(validate(["R1"], [self.case]), [])

    def test_missing_coverage(self):
        self.assertIn("uncovered requirements", validate(["R1", "R2"], [self.case]))

    def test_false_execution_claim(self):
        self.case["status"] = "PASSED"
        self.assertIn("execution evidence required", validate(["R1"], [self.case]))

    def test_duplicate(self):
        self.assertIn("missing or duplicate test ID", validate(["R1"], [self.case, self.case]))

    def test_unknown_requirement(self):
        self.case["requirement"] = "R2"
        self.assertIn("unknown requirement", validate(["R1"], [self.case]))

    def test_missing_expected(self):
        self.case["expected"] = ""
        self.assertIn("missing expected result", validate(["R1"], [self.case]))

if __name__ == "__main__":
    unittest.main()
