import unittest

from PIL import Image

from v2.motion import blink, camera, parallax, sprite_transition


class MotionTests(unittest.TestCase):
    def setUp(self):
        self.image = Image.new("L", (8, 4))
        self.image.putdata(range(32))
        self.identity = (1, 0.5, 0.5)

    def test_camera_clamps_time_and_crop_to_source(self):
        end = (2, 3, -1)
        self.assertEqual(camera(self.image, -1, self.identity, end).tobytes(), self.image.tobytes())
        zoomed = camera(self.image, 2, self.identity, end)
        self.assertEqual(zoomed.size, self.image.size)
        self.assertEqual(list(zoomed.tobytes()[:8]), [4, 4, 5, 5, 6, 6, 7, 7])
        self.assertEqual(zoomed.getpixel((7, 3)), 15)

    def test_camera_eases_progress_and_respects_minimum_zoom(self):
        end = (3, 0.5, 0.5)
        quarter = camera(self.image, 0.25, self.identity, end)
        eased_pose = (1.3125, 0.5, 0.5)
        linear_pose = (1.5, 0.5, 0.5)
        self.assertEqual(quarter.tobytes(), camera(self.image, 1, self.identity, eased_pose).tobytes())
        self.assertNotEqual(quarter.tobytes(), camera(self.image, 1, self.identity, linear_pose).tobytes())
        self.assertEqual(camera(self.image, 1, end, (0.5, 0, 1)).tobytes(), self.image.tobytes())

    def test_parallax_composites_static_background_and_moving_foreground(self):
        foreground = Image.new("RGBA", self.image.size)
        foreground.putpixel((4, 1), (255, 0, 0, 255))
        layers = [(self.image, 0), (foreground, 1)]
        result = parallax(layers, 1, self.identity, (2, 1, 0))
        self.assertEqual(result.getpixel((0, 2)), (255, 0, 0, 255))
        self.assertEqual(result.getpixel((4, 1)), (12, 12, 12, 255))
        self.assertEqual(result.getpixel((7, 3)), (31, 31, 31, 255))
        with self.assertRaises(ValueError):
            parallax([(self.image, 0), (Image.new("L", (2, 2)), 1)], 1, self.identity, self.identity)

    def test_sprite_winds_up_then_advances_and_stops(self):
        start, end = (20, 30), (120, 10)
        self.assertEqual(sprite_transition(-1, start, end), start)
        self.assertEqual(sprite_transition(0.22, start, end), (8, 32))
        self.assertEqual(sprite_transition(0.61, start, end), (64, 21))
        self.assertEqual(sprite_transition(2, start, end), end)
        self.assertEqual(sprite_transition(0.5, start, end, anticipation=0), (70, 20))

    def test_blink_has_repeatable_period_and_phase(self):
        self.assertEqual([i for i in range(24) if blink(i, 10, 2, 3)], [3, 4, 13, 14, 23])
        self.assertFalse(blink(0, duration=0))
        with self.assertRaises(ValueError):
            blink(0, period=2, duration=3)


if __name__ == "__main__":
    unittest.main()
