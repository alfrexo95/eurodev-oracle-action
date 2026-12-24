import unittest

from eurodev import is_eu_location


class EULocationTests(unittest.TestCase):
    def test_none_location_is_not_european(self):
        self.assertFalse(is_eu_location(None))

    def test_blank_location_is_not_european(self):
        self.assertFalse(is_eu_location("   "))

    def test_eu_country_is_case_insensitive_and_trimmed(self):
        self.assertTrue(is_eu_location("  Germany  "))

    def test_europe_keyword_is_case_insensitive(self):
        self.assertTrue(is_eu_location("Eastern Europe"))

    def test_non_european_location_is_rejected(self):
        self.assertFalse(is_eu_location("Havana, Cuba"))


if __name__ == "__main__":
    unittest.main()
