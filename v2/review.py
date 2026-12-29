"""Sample a video for likely still and repeated visual content.

Usage: python -m v2.review VIDEO OUTDIR
The bottom quarter is excluded from comparisons to reduce subtitle influence.
Findings are heuristics for human review, not judgments of creative quality.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageStat


def signature(image: Image.Image) -> Image.Image:
    """Compare coarse luminance above the usual subtitle region."""
    image = image.convert('L')
    image = image.crop((0, 0, image.width, max(1, round(image.height * .75))))
    return image.resize((64, 36), Image.Resampling.LANCZOS)


def distance(a: Image.Image, b: Image.Image) -> float:
    return ImageStat.Stat(ImageChops.difference(a, b)).mean[0]


def analyze(images: list[Image.Image], interval: float = 1.0,
            threshold: float = 3.0, min_still_seconds: float = 2.0) -> dict:
    sigs = [signature(image) for image in images]
    still = []
    start = None
    for i in range(1, len(sigs) + 1):
        similar = i < len(sigs) and distance(sigs[i - 1], sigs[i]) <= threshold
        if similar and start is None:
            start = i - 1
        elif not similar and start is not None:
            end = i - 1
            if (end - start) * interval >= min_still_seconds:
                still.append({'start_seconds': round(start * interval, 3),
                              'end_seconds': round(end * interval, 3)})
            start = None
    # Match separated frames, retaining only the closest earlier representative.
    repeated = []
    for i in range(len(sigs)):
        candidates = [(distance(sigs[i], sigs[j]), j) for j in range(max(0, i - 300), i)
                      if (i - j) * interval >= 5]
        if candidates:
            score, j = min(candidates)
            if score <= threshold:
                # Suppress consecutive reports for the same repeated sequence.
                if repeated and i == repeated[-1]['_last_i'] + 1 and j == repeated[-1]['_last_j'] + 1:
                    repeated[-1]['end_seconds'] = round(i * interval, 3)
                    repeated[-1]['_last_i'], repeated[-1]['_last_j'] = i, j
                else:
                    repeated.append({'start_seconds': round(i * interval, 3),
                                     'end_seconds': round(i * interval, 3),
                                     'matches_seconds': round(j * interval, 3),
                                     'difference': round(score, 2), '_last_i': i, '_last_j': j})
    for item in repeated:
        del item['_last_i'], item['_last_j']
    return {'still_windows': still, 'repeated_visuals': repeated}


def review(video: Path, outdir: Path, interval: float = 1.0) -> dict:
    if interval <= 0:
        raise ValueError('interval must be positive')
    if not video.is_file():
        raise FileNotFoundError(video)
    outdir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run(['ffmpeg', '-v', 'error', '-i', str(video), '-vf',
                        f'fps=1/{interval},scale=320:-2', '-vsync', '0', str(Path(temp) / '%06d.png')],
                       check=True, capture_output=True)
        paths = sorted(Path(temp).glob('*.png'))
        if not paths:
            raise ValueError('video produced no sampled frames')
        images = []
        for path in paths:
            with Image.open(path) as im:
                images.append(im.convert('RGB'))
        results = analyze(images, interval)
        # Limit sheet size for long videos while representing the full timeline.
        indices = list(range(len(images))) if len(images) <= 100 else sorted({round(i * (len(images)-1) / 99) for i in range(100)})
        width, height, cols = 200, 132, 5
        sheet = Image.new('RGB', (cols * width, ((len(indices) + cols - 1) // cols) * height), 'white')
        draw = ImageDraw.Draw(sheet)
        for pos, i in enumerate(indices):
            thumb = images[i].copy()
            thumb.thumbnail((width - 8, height - 24))
            x, y = (pos % cols) * width, (pos // cols) * height
            sheet.paste(thumb, (x + (width - thumb.width) // 2, y))
            draw.text((x + 4, y + height - 19), f'{i * interval:.1f}s', fill='black')
        sheet.save(outdir / 'contact_sheet.jpg', quality=85)
        report = {'video': str(video), 'sample_interval_seconds': interval,
                  'sample_count': len(images), 'comparison': 'grayscale, top 75% of frame',
                  'threshold_mean_pixel_difference': 3.0,
                  'note': 'Heuristic candidates for human review; subtitles outside the excluded region may affect results.',
                  **results, 'contact_sheet': 'contact_sheet.jpg'}
        (outdir / 'review.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
        return report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video', type=Path)
    parser.add_argument('outdir', type=Path)
    parser.add_argument('--interval', type=float, default=1.0, help='sampling interval in seconds (default: 1)')
    args = parser.parse_args()
    try:
        report = review(args.video, args.outdir, args.interval)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f'review failed: {exc}\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
