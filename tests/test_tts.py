import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "tts.py"
spec = importlib.util.spec_from_file_location("whiteboard_tts", SCRIPT)
ttsmod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ttsmod)


class TtsBoardTests(unittest.TestCase):
    def test_extracts_board_page_text_in_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "board.json").write_text(json.dumps({"pages": [
                {"type": "title", "lines": [{"text": "शुरुआत"}]},
                {"type": "question", "question": {"text": "भारत की राजधानी?"}, "options": [{"text": "दिल्ली"}]},
                {"type": "notes", "heading": "व्याख्या", "notes": [{"text": "नई दिल्ली"}]},
                {"type": "outro", "lines": [{"text": "धन्यवाद"}]}
            ]}, ensure_ascii=False), encoding="utf-8")
            result = ttsmod.board_text(root)
            self.assertLess(result.index("शुरुआत"), result.index("भारत की राजधानी?"))
            self.assertLess(result.index("भारत की राजधानी?"), result.index("नई दिल्ली"))
            self.assertIn("धन्यवाद", result)

    def test_empty_board_has_empty_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "board.json").write_text('{"pages":[]}', encoding="utf-8")
            self.assertEqual(ttsmod.board_text(root), "")

    def test_voice_set_is_both_model_voices(self):
        self.assertEqual(ttsmod.VOICES, ("satvik", "charvi"))


if __name__ == "__main__":
    unittest.main()
