import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None


@unittest.skipUnless(Image, "Optional capture tests require Pillow")
class CaptureTests(unittest.TestCase):
    def test_reports_each_file_even_if_one_is_unreadable(self):
        helper = Path(__file__).resolve().parents[1] / "scripts" / "check_captures.py"
        with TemporaryDirectory() as temp:
            directory = Path(temp)
            still = Image.new("RGB", (6, 4), "white")
            still.save(directory / "uniform.jpg")
            still.putpixel((2, 1), (0, 0, 0))
            still.save(directory / "detail.png")
            Image.new("RGBA", (3, 3), (10, 20, 30, 0)).save(directory / "clear.png")
            still.save(directory / "sequence.gif", save_all=True,
                       append_images=[Image.new("RGB", still.size, "black")])
            names = ["uniform.jpg", "missing.png", "detail.png", "clear.png", "sequence.gif"]
            run = subprocess.run([sys.executable, str(helper), *names], cwd=directory,
                                 capture_output=True, text=True)
        self.assertEqual(run.returncode, 1)
        results = json.loads(run.stdout)
        self.assertEqual([row["file"] for row in results], names)
        self.assertEqual([row["status"] for row in results],
                         ["single_color", "unreadable", "varying_pixels",
                          "fully_transparent", "multiple_frames_unchecked"])
        self.assertEqual(results[0]["size_px"], [6, 4])


if __name__ == "__main__":
    unittest.main()
