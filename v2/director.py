"""Check a storyboard before rendering. All times are absolute seconds."""
import argparse
import json
import math
from pathlib import Path
import sys


def _number(value):
    return type(value) in (int, float) and -sys.float_info.max <= value <= sys.float_info.max


def _camera(value):
    if not isinstance(value, list) or len(value) != 3 or not all(map(_number, value)):
        return False
    zoom, x, y = value
    return zoom >= 1 and 0 <= x <= 1 and 0 <= y <= 1


def _words(value):
    return " ".join(value.casefold().split()) if isinstance(value, str) else ""


def validate(plan):
    """Return actionable errors. An empty list means the plan passes."""
    shots = plan.get("shots") if isinstance(plan, dict) else None
    if not isinstance(shots, list) or not shots:
        return ["shots must be a nonempty array"]
    errors = []
    previous_end = 0
    previous_setup = previous_action = None
    for index, shot in enumerate(shots, 1):
        label = f"shot {index}: "
        if not isinstance(shot, dict):
            errors.append(label + "expected an object")
            previous_end = previous_setup = previous_action = None
            continue
        start, end, cue = (shot.get(key) for key in ("start", "end", "cue"))
        if not (_number(start) and _number(end) and 0 <= start < end):
            errors.append(label + "require 0 <= start < end in seconds")
        else:
            if previous_end is not None and not math.isclose(
                start, previous_end, rel_tol=0, abs_tol=1e-6
            ):
                errors.append(label + f"expected start at {previous_end}s")
            if not _number(cue) or not start <= cue < end:
                errors.append(label + "cue must fall within [start, end)")
        previous_end = end if _number(end) else None

        for key in ("pose", "action", "voice"):
            if (key != "voice" or key in shot) and not _words(shot.get(key)):
                errors.append(label + key + " must be a nonempty string")
        action = _words(shot.get("action"))
        if action and action == previous_action:
            errors.append(label + "repeated action, describe the next beat")
        previous_action = action
        setup = [_words(shot.get("pose"))]
        for key in ("camera_start", "camera_end"):
            value = shot.get(key)
            if not _camera(value):
                errors.append(label + key + " requires [zoom >= 1, cx in 0..1, cy in 0..1]")
            else:
                setup.append(value)
        if len(setup) == 3 and setup == previous_setup:
            errors.append(label + "repeated pose and camera, vary the staging or merge shots")
        previous_setup = setup
    if "duration" in plan:
        duration = plan["duration"]
        if not _number(duration) or duration <= 0:
            errors.append("duration must be positive seconds")
        elif previous_end is not None and not math.isclose(
            previous_end, duration, rel_tol=0, abs_tol=1e-6
        ):
            errors.append("final end must match duration")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path, metavar="PLAN")
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    errors = validate(plan)
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    shots = plan["shots"]
    print(f"OK: {len(shots)} shots, {shots[-1]['end']}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
