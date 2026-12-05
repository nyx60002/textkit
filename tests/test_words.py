import unittest

from textkit import word_count


class TestWordCount(unittest.TestCase):
    def test_simple_sentence(self):
        self.assertEqual(word_count("오픈소스 소프트웨어 강좌"), 3)

    def test_single_word(self):
        self.assertEqual(word_count("Git"), 1)

    def test_repeated_spaces_count_as_one_separator(self):
        self.assertEqual(word_count("오픈소스   소프트웨어"), 2)

    def test_tabs_and_newlines_are_separators(self):
        self.assertEqual(word_count("one\ttwo\nthree"), 3)

    def test_empty_and_whitespace_only_strings(self):
        self.assertEqual(word_count(""), 0)
        self.assertEqual(word_count("   \n\t  "), 0)

    def test_leading_and_trailing_whitespace(self):
        self.assertEqual(word_count("  hello world  "), 2)


if __name__ == "__main__":
    unittest.main()
