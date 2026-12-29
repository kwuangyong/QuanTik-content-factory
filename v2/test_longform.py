import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from . import longform as lf


class LongFilm(unittest.TestCase):
    def test_missing_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(FileNotFoundError, 'ban_brown'):
                lf.preflight(Path(tmp))

    def test_scaffold(self):
        import shutil
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for relative in lf.TOOLS + sum(lf.REFERENCES.values(), []):
                dest = root / relative
                dest.parent.mkdir(exist_ok=True, parents=True)
                dest.write_text('fixture')
            shutil.copytree(lf.ROOT / lf.FILM / "mau", root / lf.FILM / "mau")
            script = lf.FILM / "scripts/tao_phim.py"
            shutil.copyfile(lf.ROOT / script, root / script)
            shutil.copyfile(lf.ROOT / lf.ART / "assets/canh_mau.py", root / lf.ART / "assets/canh_mau.py")
            (root / "v2").mkdir()
            shutil.copyfile(lf.ROOT / "v2/longform.py", root / "v2/longform.py")
            command = [sys.executable, "-m", "v2.longform", "new", "test-film", "Thử nghiệm"]
            subprocess.run(command, cwd=root, check=True, capture_output=True)
            episode = root / "episodes/test-film"
            profile = json.loads((episode / "studio.json").read_text())
            self.assertEqual(set(profile["references"]), {"claude-shannon", "brownian-motion"})
            self.assertEqual(profile["skills"], ["phim-pixel", "hibit-pixel"])
            self.assertIn("brownian-motion/nen", (episode / "nen_phim.py").read_text())
            self.assertTrue((episode / "hibit/canh_3d.py").is_file())
            self.assertNotEqual(subprocess.run(command, cwd=root, capture_output=True).returncode, 0)

    def test_audio_and_visual_review(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            video = root / "preview.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "color=navy:s=1920x1080:r=30:d=2", "-f", "lavfi", "-i",
                            "anullsrc=r=48000:cl=stereo", "-t", "2", "-threads", "2",
                            "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", str(video)],
                           check=True)
            with patch.object(lf, "preflight", return_value={}):
                report = lf.check_cut(video, root)
            self.assertEqual(report["technical_issues"], [])
            self.assertEqual(report["human_review"], "pending")
            self.assertTrue((root / "longform.json").is_file())
            silent = root / "silent.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-c:v",
                            "copy", "-an", str(silent)], check=True)
            with self.assertRaisesRegex(ValueError, "tiếng"):
                lf.check_cut(silent, root)
