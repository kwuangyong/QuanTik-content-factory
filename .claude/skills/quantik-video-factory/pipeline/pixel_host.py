"""QuanTik Outfit 01 pixel-art host and its four animated sprite poses."""

from PIL import Image, ImageDraw


# Coordinates below are relative to each trimmed Outfit 01 sprite.
# left pupil, right pupil, eye height, mouth center x/y, body pivot x
LANDMARKS = ((85,105,52,93,69,74), (97,117,51,104,68,78),
             (138,156,51,146,70,125), (150,168,51,156,70,130))
POSES = ("idle", "point", "walk_left", "walk_right")
SKIN = "#FFCCA2"
FACE_INK = "#55372D"


class PixelHost:
    def __init__(self, path):
        sheet = Image.open(path).convert("RGBA")
        half_width, half_height = sheet.width // 2, sheet.height // 2
        self.frames = {}
        for idx, pose in enumerate(POSES):
            gx, gy = idx % 2 * half_width, idx // 2 * half_height
            quadrant = sheet.crop((gx, gy, gx + half_width, gy + half_height))
            x0, y0, x1, y1 = quadrant.getchannel("A").point(lambda a: 255 if a > 150 else 0).getbbox()
            sprite = quadrant.crop((x0, y0, x1, y1))
            left, right, eye_y, x, y, pivot = LANDMARKS[idx]
            anchor = pivot / sprite.width
            for blink in (False, True):
                for mouth in (0, 1, 2, 3):
                    frame = sprite.copy()
                    d = ImageDraw.Draw(frame)
                    if blink:
                        for cx, radius in ((left, 5), (right, 3)):
                            d.rectangle((cx-radius, eye_y-1, cx+radius, eye_y+4), fill=SKIN)
                            d.line((cx-radius, eye_y+2, cx+radius, eye_y+2), fill=FACE_INK, width=2)
                    if mouth:
                        d.rectangle((x-7, y-2, x+6, y+2), fill=SKIN)
                        ry = (0, 1, 2, 3)[mouth]
                        d.ellipse((x-4, y-ry, x+4, y+ry), fill=FACE_INK)
                    self.frames[pose, blink, mouth] = (frame, anchor)
        self.counts = {key: 0 for key in (*POSES, "blink", "speaking")}

    def draw(self, im, frame_number, t, energy, *, x_from, x_to, ground, height, gesture=True):
        progress = min(1, max(0, t - .10) / .64)
        step = int(t * 10) % 4
        if progress < 1 and x_from != x_to:
            pose = ("walk_left", "idle", "walk_right", "idle")[step]
        else:
            pose = "point" if gesture else "idle"
        blink = (frame_number + 51) % 74 in (0, 1, 2)
        mouth = sum(energy >= level for level in (2, 7, 13))
        frame, anchor = self.frames[pose, blink, mouth]
        width = round(frame.width * height / frame.height)
        scaled = frame.resize((width, height), Image.Resampling.NEAREST)
        x = round((x_from + (x_to - x_from) * progress) / 3) * 3
        bob = 3 if pose.startswith("walk") else 0
        im.paste(scaled, (round(x - width * anchor), ground - height - bob), scaled)
        self.counts[pose] += 1
        self.counts["blink"] += int(blink)
        self.counts["speaking"] += int(mouth > 0)
