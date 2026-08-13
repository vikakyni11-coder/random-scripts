import re
import unittest

from common import randoms


class RandomsTest(unittest.TestCase):
    def test_hex_length(self):
        self.assertEqual(len(randoms.random_hex(10)), 10)

    def test_hex_charset(self):
        self.assertTrue(re.fullmatch(r"[0-9a-f]+", randoms.random_hex(16)))

    def test_string_length_and_pool(self):
        value = randoms.random_string(20)
        self.assertEqual(len(value), 20)
        self.assertTrue(value.isalnum())

    def test_ip_format(self):
        parts = randoms.random_ip().split(".")
        self.assertEqual(len(parts), 4)
        self.assertTrue(all(0 <= int(part) <= 255 for part in parts))

    def test_mac_format(self):
        self.assertRegex(randoms.random_mac(),
                         r"^([0-9a-f]{2}:){5}[0-9a-f]{2}$")

    def test_uptime_shape(self):
        days, hours, minutes, secs = randoms.random_uptime()
        self.assertTrue(days >= 0 and 0 <= hours < 24)
        self.assertTrue(0 <= minutes < 60 and 0 <= secs < 60)

    def test_face_not_empty(self):
        self.assertTrue(randoms.random_face())

    def test_deterministic_with_seed(self):
        self.assertEqual(randoms.random_string(8, seed=1),
                         randoms.random_string(8, seed=1))


if __name__ == "__main__":
    unittest.main()