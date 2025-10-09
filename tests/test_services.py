import unittest

from services import convert_bold


class TestConvertBold(unittest.TestCase):
    def test_single_bold_word(self):
        self.assertEqual(convert_bold("**foo**"), "<b>foo</b>")

    def test_multiple_bold_words(self):
        text = "Q: What **rule** does a **queue** follow?"
        expected = "Q: What <b>rule</b> does a <b>queue</b> follow?"
        self.assertEqual(convert_bold(text), expected)

    def test_contiguous_bold_phrase(self):
        text = "Q: What does **enqueue (item)** do?"
        expected = "Q: What does <b>enqueue (item)</b> do?"
        self.assertEqual(convert_bold(text), expected)


if __name__ == "__main__":
    unittest.main()
