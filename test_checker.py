import unittest

from checker import check_answer
from examples import EXAMPLES


class CheckerExamplesTest(unittest.TestCase):
    def test_authored_examples(self):
        for example in EXAMPLES:
            with self.subTest(example=example["name"]):
                actual = [result.verdict for result in check_answer(example["reference"], example["answer"])]
                self.assertEqual(actual, example["expected"])

    def test_verdict_is_per_claim(self):
        results = check_answer(
            "Orders ship within five business days.",
            "Orders ship within five business days. We provide free overnight shipping.",
        )
        self.assertEqual([result.verdict for result in results], ["supported", "unsupported"])


if __name__ == "__main__":
    unittest.main()
