import unittest
from statease import Dataset, Mean


class TestMean(unittest.TestCase):

    def test_mean(self):
        data = Dataset([10, 20, 30, 40, 50])
        result = Mean(data).compute()

        self.assertEqual(result, 30)


if __name__ == "__main__":
    unittest.main()