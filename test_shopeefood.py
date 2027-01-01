import unittest
from shopeefood import hitung_total


class TestShopeeFood(unittest.TestCase):

    def test_tanpa_diskon(self):
        self.assertEqual(
            hitung_total(20000, 2, 10000), 50000
        )

    def test_dengan_diskon(self):
        self.assertEqual(
            hitung_total(20000, 2, 10000, 5000), 45000
        )

    def test_diskon_berlebihan(self):
        self.assertEqual(
            hitung_total(20000, 1, 5000, 30000), 0
        )


if __name__ == "__main__":
    unittest.main()
