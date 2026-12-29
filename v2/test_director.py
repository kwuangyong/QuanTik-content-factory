import json
from pathlib import Path
import unittest

from v2.director import validate


class DirectorTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(Path(__file__).with_name("example.json").read_text(encoding="utf-8"))
        self.shots = self.plan["shots"]

    def test_example(self):
        self.assertEqual(validate(self.plan), [])

    def test_timing(self):
        for key, value in (("start", 1.9), ("start", 2.1), ("cue", 3.5),
                           ("cue", 0), ("end", 2), ("end", float("inf"))):
            with self.subTest(key=key, value=value):
                self.assertTrue(validate({"shots": [self.shots[0], dict(self.shots[1], **{key: value})]}))
        self.plan["duration"] = 7
        self.assertTrue(validate(self.plan))

    def test_invalid_input(self):
        for value in (None, [], {}, {"shots": [False]}, {"shots": [{}]}):
            self.assertTrue(validate(value))
        for key, value in (("voice", " "), ("action", 1), ("pose", None),
                           ("camera_end", [1, 2, 0]), ("camera_start", [True, 0, 0]),
                           ("camera_end", [0.8, 0, 0]), ("camera_start", [1, 0])):
            with self.subTest(key=key):
                self.assertTrue(validate({"shots": [dict(self.shots[0], **{key: value})]}))

    def test_repetition(self):
        first, second = self.shots[:2]
        second["action"] = " " + first["action"].upper()
        self.assertEqual(len(validate(self.plan)), 1)
        for key in ("pose", "camera_start", "camera_end"):
            second[key] = first[key]
        self.assertEqual(len(validate(self.plan)), 2)
