import unittest

from app import make_greeting


class TestMakeGreeting(unittest.TestCase):
    def test_regular_name(self) -> None:
        self.assertEqual(
            make_greeting("Sam"),
            "Hallo, Sam! Welkom bij STAGE_2026.",
        )

    def test_whitespace_name_falls_back_to_default(self) -> None:
        self.assertEqual(
            make_greeting("   "),
            "Hallo, vriend! Welkom bij STAGE_2026.",
        )


if __name__ == "__main__":
    unittest.main()
