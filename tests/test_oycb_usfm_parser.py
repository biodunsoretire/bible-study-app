import importlib.util
import pathlib
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "scripts" / "build_offline_library.py"
SPEC = importlib.util.spec_from_file_location("build_offline_library", SCRIPT)
BUILDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILDER)


class OycbUsfmPoetryContinuationTests(unittest.TestCase):
    def test_poetry_line_markers_do_not_truncate_verse_text(self):
        source = r"""\id PSA
\c 68
\q1
\v 18 Ìwọ ti gòkè sí ibi gíga
\q1 ìwọ ti di ìgbèkùn ní ìgbèkùn lọ;
\q1 ìwọ ti gba ẹ̀bùn fún ènìyàn:
\q1 nítòótọ́, fún àwọn ọlọ̀tẹ̀ pẹ̀lú,
\q1 kí Olúwa Ọlọ́run lè máa bá wọn gbé.
\v 19 Olùbùkún ni Olúwa, Ọlọ́run Olùgbàlà wa."""
        book, chapters, _ = BUILDER.parse_oycb_usfm(source)
        self.assertEqual(book, "PSA")
        rows = chapters["68"]
        verse18 = next(row["text"] for row in rows if row["verse"] == 18)
        verse19 = next(row["text"] for row in rows if row["verse"] == 19)
        self.assertIn("ìwọ ti di ìgbèkùn ní ìgbèkùn lọ", verse18)
        self.assertIn("ìwọ ti gba ẹ̀bùn fún ènìyàn", verse18)
        self.assertIn("kí Olúwa Ọlọ́run lè máa bá wọn gbé", verse18)
        self.assertTrue(verse19.startswith("Olùbùkún ni Olúwa"))
        self.assertNotIn(" ,", verse19)


if __name__ == "__main__":
    unittest.main()
