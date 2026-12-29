"""Pixel-aligned camera, compositing, and sprite timing for QuanTik."""

from collections.abc import Sequence

from PIL import Image


def _ease(progress: float) -> float:
    t = min(1.0, max(0.0, progress))
    return t * t * (3.0 - 2.0 * t)


def camera(
    image: Image.Image,
    progress: float,
    start: tuple[float, float, float],
    end: tuple[float, float, float],
) -> Image.Image:
    """Ease between (zoom, center_x, center_y) poses on the normalized canvas.

    Zoom bottoms out at 1 and the crop stays within the source. The output
    keeps the source dimensions and uses nearest-neighbor sampling.
    """
    eased = _ease(progress)
    zoom, center_x, center_y = (
        first + (last - first) * eased for first, last in zip(start, end)
    )
    zoom = max(1.0, zoom)
    width, height = image.size
    crop_width = max(1, round(width / zoom))
    crop_height = max(1, round(height / zoom))
    left = round(min(width - crop_width, max(0, width * center_x - crop_width / 2)))
    top = round(min(height - crop_height, max(0, height * center_y - crop_height / 2)))
    return image.crop((left, top, left + crop_width, top + crop_height)).resize(
        image.size, Image.Resampling.NEAREST
    )


def parallax(
    layers: Sequence[tuple[Image.Image, float]],
    progress: float,
    start: tuple[float, float, float],
    end: tuple[float, float, float],
) -> Image.Image:
    """Composite equally sized (image, depth) layers in back-to-front order.

    Depth zero is static, one matches the camera, and larger values amplify
    its motion. Foreground layers can use alpha transparency.
    """
    if not layers:
        raise ValueError("parallax requires at least one layer")
    size = layers[0][0].size
    result = Image.new("RGBA", size)
    base = (1.0, 0.5, 0.5)
    for layer, depth in layers:
        if layer.size != size:
            raise ValueError("parallax layers must share the same canvas size")
        layer_start = tuple(
            anchor + (value - anchor) * depth for anchor, value in zip(base, start)
        )
        layer_end = tuple(
            anchor + (value - anchor) * depth for anchor, value in zip(base, end)
        )
        frame = camera(layer.convert("RGBA"), progress, layer_start, layer_end)
        result.alpha_composite(frame)
    return result


def sprite_transition(
    progress: float,
    start: tuple[int, int],
    end: tuple[int, int],
    anticipation: float = 0.12,
) -> tuple[int, int]:
    """Move back by a fraction of the travel, then ease to the destination."""
    windup_end = 0.22
    if anticipation and progress < windup_end:
        displacement = -anticipation * _ease(progress / windup_end)
    elif anticipation:
        travel = _ease((progress - windup_end) / (1 - windup_end))
        displacement = -anticipation + (1 + anticipation) * travel
    else:
        displacement = _ease(progress)
    x, y = start
    return round(x + (end[0] - x) * displacement), round(y + (end[1] - y) * displacement)


def blink(frame: int, period: int = 48, duration: int = 3, phase: int = 0) -> bool:
    """Return true for closed-eye frames; phase delays the first blink."""
    if not 0 <= duration <= period or period <= 0:
        raise ValueError("blink duration must be between zero and the positive period")
    return frame >= phase and (frame - phase) % period < duration
