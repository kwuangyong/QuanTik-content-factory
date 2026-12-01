"""Mascot "Tưởng" (xem brand/mascot.md): sprite pixel, nhép miệng theo giọng đọc, cuốn sổ hai cột.

Dùng chung cho style mascot-notebook (qua Scene.mascot trong render.py) và renderer tập 02.
"""
from __future__ import annotations

import math
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

import cream as C
import frames as F
from core import BRAND

NAME_TAG = "TƯỞNG · bạn mê quant"
SPRITE = BRAND / "assets/mascot/pixel-host.png"
VOICE_DELAY = 0.15          # assemble.py đặt giọng đọc sau đầu cảnh 0,15 s
MAX_GROUND = 1316           # chân mascot phải nằm trên thanh phụ đề (y 1326..1488)

# Điểm mốc đo trên bốn khung của sprite 1254 px. Đứng và chỉ dùng chung mặt; hai ô đi bộ có cùng mặt ở hàng dưới.
POSES = ("idle", "point", "walk_left", "walk_right")
FACE_ORIGINS = ((0, 0), (596, 0), (0, 634), (596, 634))
SKIN = "#F3BA99"
FACE_INK = "#55372D"


class PixelHost:
    def __init__(self, path=SPRITE):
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


@lru_cache(maxsize=1)
def host():
    return PixelHost()


class VoiceEnergy:
    """Năng lượng giọng đọc theo thời gian (RMS cửa sổ 1/30 s) để chớp mắt và nhép miệng."""

    def __init__(self, wav_path, fps=30):
        self.fps = fps
        self.samples = None
        if wav_path and Path(wav_path).exists():
            with wave.open(str(wav_path), "rb") as wav:
                self.samples = np.frombuffer(wav.readframes(wav.getnframes()), dtype="<i2").astype(float)
                self.rate = wav.getframerate()

    def at(self, t):
        if self.samples is None:   # không có giọng (bản xem nhanh im lặng): giả lập nhịp nói
            return 14 if int(t * 7) % 3 else 3
        if t < VOICE_DELAY:
            return 0
        start = round((t - VOICE_DELAY) * self.rate)
        clip = self.samples[start:start + round(self.rate / self.fps)]
        return min(25, round(float(np.sqrt(np.mean(np.square(clip)))) / 170)) if len(clip) else 0


def draw_scene(img, cfg, t, frame_number, energy):
    """Vẽ mascot theo cấu hình của cảnh: x_from, x_to, ground, height, gesture (bool hoặc [t0, t1]), tag (x, y)."""
    ground = cfg["ground"]
    if ground > MAX_GROUND:
        raise ValueError(f"mascot chạm thanh phụ đề: ground {ground} > {MAX_GROUND}")
    g = cfg.get("gesture", True)
    if isinstance(g, (list, tuple)):
        g = g[0] <= t < g[1]
    host().draw(img, frame_number, t, energy, x_from=cfg["x_from"], x_to=cfg.get("x_to", cfg["x_from"]),
                ground=ground, height=cfg["height"], gesture=bool(g))
    if cfg.get("tag"):
        x, y = cfg["tag"]
        C.chip(img, (x, y), NAME_TAG, C.ROSE, 22)


# ---------------------------------------------------------------- cuốn sổ hai cột
def _ease(x):
    return F.ease_out(x)


def notebook(img, box, left, right, a_left=1.0, a_right=0.0, strike=0.0, left_label="TƯỞNG THẾ",
             right_label="TEST RỒI", size=44, name="notebook"):
    """Sổ hai cột. a_left / a_right (0..1): mức gõ chữ từng cột. strike (0..1): nét gạch tay qua cột trái.

    Chữ nằm ở Scene.texts của cảnh để QA quét số và cụm cấm; hàm này chỉ vẽ.
    """
    x0, y0, x1, y1 = box
    C.card(img, box, fill=C.PAPER, radius=30, width=5)
    d = ImageDraw.Draw(img)
    mid = (x0 + x1) // 2
    # giấy kẻ dòng và lề đỏ
    for y in range(y0 + 150, y1 - 24, 52):
        d.line((x0 + 22, y, x1 - 22, y), fill=C.SOFT, width=2)
    d.line((mid, y0 + 24, mid, y1 - 24), fill=C.ROSE, width=4)
    for i in range(7):                       # lỗ gáy
        cy = y0 + 70 + i * ((y1 - y0 - 140) // 6)
        d.ellipse((x0 - 10, cy - 11, x0 + 12, cy + 11), fill=C.CREAM, outline=C.INK, width=3)
    C.chip(img, (x0 + 34, y0 + 28), left_label, C.ROSE, 28)
    C.chip(img, (mid + 34, y0 + 28), right_label, C.TEAL, 28)
    pad = 34
    lbox = (x0 + pad, y0 + 130, mid - pad, y1 - 30)
    rbox = (mid + pad, y0 + 130, x1 - pad, y1 - 30)
    for text, bx, a, col, label in ((left, lbox, a_left, C.INK, f"{name}-left"),
                                    (right, rbox, a_right, C.TEAL, f"{name}-right")):
        n = round(len(text) * min(1.0, max(0.0, a)))
        if n:
            C.txt(img, text[:n], bx, size, col, valign="top", label=label, min_size=size)
    if strike > 0:
        ly = y0 + 130 + int(size * 0.62)
        n_lines = max(1, len(F.wrap(left, F.font("sans-bold", size), lbox[2] - lbox[0], d)))
        for k in range(n_lines):
            y = ly + k * int(size * 1.18)
            if k > strike * n_lines:
                break
            frac = min(1.0, strike * n_lines - k)
            xs = [lbox[0] + (lbox[2] - lbox[0]) * frac * i / 24 for i in range(25)]
            pts = [(x, y + 5 * math.sin(i * 1.3 + k)) for i, x in enumerate(xs)]
            d.line(pts, fill=C.ROSE, width=8, joint="curve")
