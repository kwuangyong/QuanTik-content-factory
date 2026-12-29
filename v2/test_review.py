import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from PIL import Image, ImageDraw
from v2.review import analyze, review


class ReviewTest(unittest.TestCase):
    def test_subtitle_changes_do_not_hide_still(self):
        frames = []
        for i in range(4):
            image = Image.new('RGB', (160, 100), 'navy')
            ImageDraw.Draw(image).rectangle((0, 80, i * 30, 99), fill='white')
            frames.append(image)
        self.assertEqual(analyze(frames)['still_windows'], [{'start_seconds': 0.0, 'end_seconds': 3.0}])

    def test_short_repeat(self):
        frames = [Image.new("L", (80, 50), i) for i in [10, 30, 50, 70, 90, 10]]
        self.assertEqual(analyze(frames)["repeated_visuals"][0]["matches_seconds"], 0)

    def test_real_mp4_and_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for i in range(8):
                im = Image.new('RGB', (160, 100), 'red' if i < 4 else 'blue')
                ImageDraw.Draw(im).text((5, 85), str(i), fill='white')
                im.save(root / f'{i:03}.png')
            video = root / 'test.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-framerate', '1', '-i', str(root / '%03d.png'),
                            '-c:v', 'mpeg4', '-pix_fmt', 'yuv420p', str(video)], check=True)
            result = review(video, root / 'out')
            self.assertEqual(result['sample_count'], 8)
            self.assertTrue(result['still_windows'])
            self.assertEqual(json.loads((root / 'out/review.json').read_text()), result)
            with Image.open(root / 'out/contact_sheet.jpg') as sheet:
                self.assertGreater(sheet.width, 0)


if __name__ == '__main__':
    unittest.main()
