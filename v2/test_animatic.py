import json
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from .animatic import render
from .review import review


class PipelineTest(unittest.TestCase):
    def test_render_review(self):
        plan = json.loads(Path(__file__).with_name("example.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            Image.new("RGB", (160, 90), "navy").save(root / "background.png")
            for shot in plan["shots"]:
                Image.new("RGB", (20, 24), "orange").save(root / (shot["pose"]+".png"))
                shot.update(origin=[30, 70], target=[110, 65])
            render(plan, root, root / "proof.mp4")
            self.assertEqual(review(root / "proof.mp4", root)["sample_count"], 6)
