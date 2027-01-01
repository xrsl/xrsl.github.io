"""Tests for notes.py: run with `just test`."""

import tempfile
import unittest
from pathlib import Path

import notes


class NotesTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.posts = Path(tmp.name)

    def write(self, slug, date="2027-01-01", words=150, extra="", body=""):
        front = f"date: {date}\n" if date else ""
        text = f"---\n{front}categories: [Agents]\n{extra}---\n\n# Title {slug}\n\n"
        text += "word " * words + "\n" + body
        (self.posts / f"{slug}.md").write_text(text, encoding="utf-8")

    def test_drafts_are_ignored(self):
        self.write("hidden", extra="draft: true\n")
        self.assertEqual(notes.load(self.posts), [])
        self.assertEqual(notes.render([]), "First notes coming soon.")

    def test_draft_with_comment_is_ignored(self):
        self.write("hidden", extra="draft: true # wip\n")
        self.assertEqual(notes.load(self.posts), [])

    def test_html_terminal_does_not_count(self):
        self.write("code", body="\n<pre>" + "x " * 300 + "</pre>\n")
        self.assertEqual(notes.problems(notes.load(self.posts)), [])

    def test_indented_code_does_not_count(self):
        prompt = "x " * 300
        self.write("code", body=f"\n1.  Paste:\n\n    ```text\n    {prompt}\n    ```\n")
        self.assertEqual(notes.problems(notes.load(self.posts)), [])

    def test_order(self):
        self.write("c")
        self.write("b")
        self.write("a", date="2027-01-02")
        self.assertEqual([n.slug for n in notes.load(self.posts)], ["a", "b", "c"])

    def test_code_does_not_count(self):
        self.write("code", body="\n```text\n" + "x " * 300 + "\n```\n")
        self.assertEqual(notes.load(self.posts)[0].words, 150)

    def test_word_limits(self):
        for words, faults in ((99, 1), (100, 0), (200, 0), (201, 1)):
            with self.subTest(words=words):
                self.write("note", words=words)
                self.assertEqual(len(notes.problems(notes.load(self.posts))), faults)

    def test_missing_date_names_file(self):
        self.write("no-date", date=None)
        self.write("dated")
        found = notes.problems(notes.load(self.posts))
        self.assertEqual(len(found), 1)
        self.assertIn("no-date.md", found[0])

    def test_latest_is_three(self):
        for n in range(5):
            self.write(f"n{n}", date=f"2027-01-0{n + 1}")
        out = notes.render(notes.load(self.posts))
        self.assertEqual(out.count("](notes/posts/"), 3)
        self.assertIn("[Title n4](notes/posts/n4.md)", out)


if __name__ == "__main__":
    unittest.main()
