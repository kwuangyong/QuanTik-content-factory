"""The original QuanTik pixel-art host and its four animated sprite poses."""

from PIL import Image, ImageDraw


# These landmarks are measured on the four frames in the checked-in 1254 px sheet.
# Standing and pointing share a face. Walking cells have the same face a row below.
POSES = ("idle", "point", "walk_left", "walk_right")
FACE_ORIGINS = ((0, 0), (596, 0), (0, 634), (596, 634))
SKIN = "#F3BA99"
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
            face_dx = FACE_ORIGINS[idx][0] - gx - x0
            face_dy = FACE_ORIGINS[idx][1] - gy - y0
            logical_height = 96
            logical_size = (round(logical_height * sprite.width / sprite.height), logical_height)
            anchor = (326 + face_dx) / sprite.width
            for blink in (False, True):
                for mouth in (0, 1, 2, 3):
                    frame = sprite.copy()
                    d = ImageDraw.Draw(frame)
                    if blink:
                        for left, right in ((308, 335), (358, 379)):
                            d.rectangle((left + face_dx, 114 + face_dy, right + face_dx,
                                         131 + face_dy), fill=SKIN)
                            d.line((left + face_dx + 2, 124 + face_dy, right + face_dx - 2,
                                    124 + face_dy), fill=FACE_INK, width=5)
                    if mouth:
                        d.rectangle((328 + face_dx, 150 + face_dy, 359 + face_dx, 164 + face_dy), fill=SKIN)
                        radius_x = (0, 8, 11, 8)[mouth]
                        radius_y = (0, 3, 5, 8)[mouth]
                        x, y = 343 + face_dx, 155 + face_dy
                        d.ellipse((x - radius_x, y - radius_y, x + radius_x, y + radius_y), fill=FACE_INK)
                    self.frames[pose, blink, mouth] = (frame.resize(logical_size, Image.Resampling.NEAREST), anchor)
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
