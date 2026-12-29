"""Shared defaults for QuanTik's long-form film template."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
FILM = Path(".claude/skills/phim-pixel")
ART = Path(".claude/skills/hibit-pixel")
SHANNON = Path("episodes/claude-shannon")
BROWN = Path("episodes/brownian-motion")
REFERENCES = {
    "claude-shannon": [
        FILM / "tham-khao/bang-khung.jpg", FILM / "tham-khao/claude-shannon-480p.mp4",
        SHANNON / "canh.py", SHANNON / "nen/ro_le.png", SHANNON / "nen/me_cung.png",
    ],
    "brownian-motion": [
        Path("docs/content/scripts/brownian-motion.md"), BROWN / "canh.py",
        BROWN / "hibit/canh_3d.py", BROWN / "nen/ban_brown.png",
        BROWN / "nen/coi_da.png", BROWN / "nen/san_paris.png",
    ],
}
TOOLS = [FILM / "SKILL.md", FILM / "phong-cach.md", ART / "SKILL.md",
         ART / "assets/canh_mau.py", ART / "scripts/render.py", ART / "scripts/xuat.py",
         ART / "scripts/ghep.py", FILM / "scripts/tao_phim.py"]


def preflight(root=ROOT):
    files = TOOLS + [p for paths in REFERENCES.values() for p in paths]
    missing = [str(p) for p in files if not (root / p).is_file() or not (root / p).stat().st_size]
    if missing:
        raise FileNotFoundError("Missing long-form resources: " + ", ".join(missing))
    return {"skills": ["phim-pixel", "hibit-pixel"],
            "references": {k: list(map(str, v)) for k, v in REFERENCES.items()},
            "canvas": [640, 360], "output": [1920, 1080], "fps": 30,
            "review": ["Shannon • câu hỏi, phản ứng, mở và khép cảnh",
                       "Hạt bụi • từ vật thật đến mô phỏng rồi đến công thức",
                       "Đối chiếu hành động với lời và kiểm tra nguồn hình"]}


def check_cut(video, outdir):
    from .review import review
    info = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(video)]))
    streams = info["streams"]
    visual = next((s for s in streams if s["codec_type"] == "video"), None)
    audio = next((s for s in streams if s["codec_type"] == "audio"), None)
    if not visual or not audio:
        raise ValueError("Cần cả hình và tiếng cho bản duyệt dài")
    from fractions import Fraction
    issues = []
    if (visual["width"], visual["height"]) != (1920, 1080):
        issues.append("Kiểm tra độ phân giải 1920×1080")
    if visual["avg_frame_rate"] != "30/1" and (
            visual["avg_frame_rate"] == "0/0" or Fraction(visual["avg_frame_rate"]) != 30):
        issues.append("Kiểm tra tốc độ 30 fps")
    try:
        if abs(float(visual["duration"]) - float(audio["duration"])) >= .2:
            issues.append("Hình và tiếng lệch thời lượng từ 0,2 giây")
    except (KeyError, ValueError):
        issues.append("Chưa xác nhận được thời lượng từng luồng")
    report = review(video, outdir)
    result = {**preflight(), "technical_issues": issues, "human_review": "pending",
              "still_windows": report["still_windows"], "repeated_visuals": report["repeated_visuals"]}
    (outdir / "longform.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    subs.add_parser("check")
    new = subs.add_parser("new")
    new.add_argument("slug")
    new.add_argument("title")
    qa = subs.add_parser("review")
    qa.add_argument("video", type=Path)
    qa.add_argument("outdir", type=Path)
    args = parser.parse_args()
    result = preflight()
    if args.command == "new":
        return subprocess.call([sys.executable, str(ROOT / FILM / "scripts/tao_phim.py"),
                                args.slug, args.title], cwd=ROOT)
    if args.command == "review":
        result = check_cut(args.video, args.outdir)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return int(bool(result.get("technical_issues")))


if __name__ == "__main__":
    raise SystemExit(main())
